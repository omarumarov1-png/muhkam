# -*- coding: utf-8 -*-
"""Voice every course sentence that has no recording yet. Never touches
existing recordings (the user's Voicebox audio, or anything else): it only
ADDS files and manifest entries for missing text.

  python3 scripts/course-tools/gen_missing_audio.py <course-id> edge <voice>   # e.g. tr-TR-EmelNeural
  python3 scripts/course-tools/gen_missing_audio.py <course-id> mms <code>     # e.g. tgk, che, oss, tuk-script_latin

Text collected = what the app speaks: target-language multiple-choice
prompts, listening "native" lines, built word-bank answers, grammar-topic
dialogue lines and reading paragraphs. Output: data/audio-<course>/<hash>.mp3
plus manifest.json {text: {file, voice}}. Incremental and resumable.
"""
import asyncio, hashlib, json, os, re, subprocess, sys, tempfile, warnings

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def course_texts(cid):
    src = open(os.path.join(ROOT, "app.js"), encoding="utf-8").read()
    f = re.search(r'id: "%s", file: "([^"]+)"' % re.escape(cid), src).group(1)
    c = json.load(open(os.path.join(ROOT, f), encoding="utf-8"))["course"]
    lang = c["lang"]
    out = set()
    for lv in c["levels"]:
        for l in lv["lessons"]:
            for e in l.get("exercises", []):
                if e["type"] == "multiple-choice" and e.get("direction") == f"{lang}-en" and e.get("prompt"):
                    out.add(e["prompt"])
                if e.get("native"):
                    out.add(e["native"])
                if e["type"] in ("word-bank", "listening-tap") and isinstance(e.get("answer"), list) and str(e.get("direction", "en-")).startswith("en-"):
                    out.add(" ".join(e["answer"]))
            for p in (l.get("readingPassage") or {}).get("paragraphs", []) if isinstance(l.get("readingPassage"), dict) else []:
                if p.get("native"):
                    out.add(p["native"])
    for t in (c.get("grammarTopics") or {}).values():
        for d in t.get("dialogue", []):
            if d.get("native"):
                out.add(d["native"])
    texts = {s.strip() for s in out if s and s.strip()}
    if lang == "zh":
        # Chinese: the app speaks the characters; voice the hanzi and let the
        # pinyin key point at the same file
        alias = {}
        for lv in c["levels"]:
            for l in lv["lessons"]:
                for e in l.get("exercises", []):
                    for py, hz in ((e.get("prompt"), e.get("promptHanzi")), (e.get("native"), e.get("nativeHanzi")),
                                   (" ".join(e["answer"]) if isinstance(e.get("answer"), list) else None, e.get("answerHanzi"))):
                        if py and hz:
                            alias[py.strip()] = hz.strip()
        texts = {alias.get(s, s) for s in texts} | set(alias.values())
        course_texts.alias = alias
    return texts


def main():
    cid, engine, voice = sys.argv[1], sys.argv[2], sys.argv[3]
    outdir = os.path.join(ROOT, "data", f"audio-{cid}")
    os.makedirs(outdir, exist_ok=True)
    mpath = os.path.join(outdir, "manifest.json")
    manifest = json.load(open(mpath, encoding="utf-8")) if os.path.exists(mpath) else {}
    todo = sorted(t for t in course_texts(cid) if t not in manifest)
    vlabel = voice if engine == "edge" else f"mms-{voice}"
    print(f"{cid}: {len(manifest)} recorded, {len(todo)} to voice with {vlabel}", flush=True)

    def fname(t):
        return hashlib.sha1(t.encode("utf-8")).hexdigest()[:16] + ".mp3"

    # files already on disk from an interrupted run are reused, not re-voiced
    for t in list(todo):
        f = os.path.join(outdir, fname(t))
        if os.path.exists(f) and os.path.getsize(f) > 500:
            manifest[t] = {"file": fname(t), "voice": vlabel}
            todo.remove(t)
    print(f"{cid}: reused {sum(1 for t in manifest if manifest[t]['voice'] == vlabel)} existing files, {len(todo)} left", flush=True)

    def save(every=10, n=[0]):
        n[0] += 1
        if n[0] % every == 0:
            json.dump(manifest, open(mpath, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    if engine == "edge":
        import edge_tts

        async def one(t, sem):
            async with sem:
                fn = fname(t)
                import re as _re
                for attempt in range(4):
                    # Hebrew voices sometimes return no audio for pointed text; the last tries send it without niqqud
                    say = _re.sub(r"[\u0591-\u05C7]", "", t) if attempt >= 2 and voice.startswith("he-") else t
                    try:
                        await asyncio.wait_for(edge_tts.Communicate(say, voice).save(os.path.join(outdir, fn)), 60)  # a stuck socket must not hang the run
                        if os.path.getsize(os.path.join(outdir, fn)) > 500:
                            manifest[t] = {"file": fn, "voice": vlabel}
                            save()
                            return
                    except Exception:
                        await asyncio.sleep(2 * (attempt + 1))
                print("FAILED", t, flush=True)

        async def run():
            sem = asyncio.Semaphore(3)
            await asyncio.gather(*(one(t, sem) for t in todo))
        asyncio.run(run())
    else:
        import torch, scipy.io.wavfile
        from transformers import VitsModel, AutoTokenizer
        model = VitsModel.from_pretrained(f"facebook/mms-tts-{voice}")
        tok = AutoTokenizer.from_pretrained(f"facebook/mms-tts-{voice}")
        torch.manual_seed(0)
        for i, t in enumerate(todo):
            inputs = tok(t.lower(), return_tensors="pt")
            if inputs["input_ids"].shape[-1] < 2:
                print("SKIP (no speakable letters)", t, flush=True)
                continue
            with torch.no_grad():
                wav = model(**inputs).waveform[0].numpy()
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
                scipy.io.wavfile.write(tmp.name, model.config.sampling_rate, wav)
            fn = fname(t)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp.name, "-b:a", "48k", os.path.join(outdir, fn)], check=True)
            os.unlink(tmp.name)
            manifest[t] = {"file": fn, "voice": vlabel}
            save()
            if i % 200 == 0:
                print(f"  {i}/{len(todo)}", flush=True)
    for py, hz in getattr(course_texts, "alias", {}).items():
        if hz in manifest and py not in manifest:
            manifest[py] = manifest[hz]
    json.dump(manifest, open(mpath, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    missing = [t for t in course_texts(cid) if t not in manifest]
    print(f"{cid}: done, manifest {len(manifest)}, still missing {len(missing)}", flush=True)


if __name__ == "__main__":
    main()
