# -*- coding: utf-8 -*-
"""Voice the course sentences that have no recording yet, with the SAME local
Voicebox voice the course was built with (so dialogue lines don't switch voice).
Only adds files + manifest entries, never touches existing recordings.

  python3 scripts/course-tools/gen_missing_voicebox.py <course-id> [<course-id> ...]

Needs Voicebox running (http://localhost:17493).
"""
import hashlib, json, os, subprocess, sys, time, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_missing_audio import course_texts, ROOT  # noqa: E402

API = "http://localhost:17493"
VOICES = {  # course -> (profile id, engine, language, voice label, file prefix)
    "arabic":  ("e975228b-59d9-4599-a32b-3e801f172c22", "qwen", "ar", "designed-ar-msa-female", "ar_"),
    "emirati": ("6757dae2-d4e6-445b-b91b-eee2e963c91a", "qwen", "ar", "designed-ar-emirati-female", "afb_"),
    "syrian":  ("4d5b4032-ac3e-4069-9f3b-d4102797def2", "qwen", "ar", "designed-ar-syrian-female", "apc_"),
    "german":  ("de9c4e75-011f-411a-ad4d-63018b4f16c1", "qwen", "de", "designed-de-qwen-female", "de_"),
    "french":  ("a240d6e2-fae6-4b96-b106-eff7f9cc899c", "kokoro", "fr", "ff_siwis", "fr_"),
    "spanish": ("c21a823a-d3a4-4813-86d8-c44272b46f44", "kokoro", "es", "ef_dora", "es_"),
}


def call(path, payload=None, timeout=120):
    req = urllib.request.Request(API + path, data=json.dumps(payload).encode() if payload is not None else None,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def voice_one(text, prof, engine, lang, out_mp3):
    g = json.loads(call("/generate", {"profile_id": prof, "text": text, "engine": engine, "language": lang}))
    gid, t0 = g["id"], time.time()
    while True:
        raw = call(f"/generate/{gid}/status").decode()
        st = json.loads(raw.split("data:", 1)[-1].strip().splitlines()[0])
        if st.get("status") == "completed": break
        if st.get("status") in ("failed", "error"): raise RuntimeError(st.get("error") or "failed")
        if time.time() - t0 > 240: raise TimeoutError("stalled")
        time.sleep(0.7)
    wav = out_mp3 + ".wav"
    open(wav, "wb").write(call(f"/audio/{gid}", timeout=120))
    # 150 ms of silence on both edges: some players clip the first/last syllable otherwise
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "adelay=150:all=1,apad=pad_dur=0.15",
                    "-codec:a", "libmp3lame", "-qscale:a", "2", out_mp3], check=True)
    os.remove(wav)


def main():
    for cid in sys.argv[1:]:
        prof, engine, lang, label, pre = VOICES[cid]
        d = os.path.join(ROOT, "data", f"audio-{cid}"); mp = os.path.join(d, "manifest.json")
        man = json.load(open(mp, encoding="utf-8"))
        todo = sorted(t for t in course_texts(cid) if t not in man)
        print(f"{cid}: {len(todo)} to voice with {label}", flush=True)
        for i, t in enumerate(todo):
            name = pre + hashlib.sha1(t.encode("utf-8")).hexdigest()[:16] + ".mp3"
            for attempt in range(3):
                try:
                    voice_one(t, prof, engine, lang, os.path.join(d, name)); break
                except Exception as e:
                    print("  retry", attempt + 1, t[:40], e, flush=True); time.sleep(3)
            else:
                print("  FAILED", t, flush=True); continue
            man[t] = {"file": name, "voice": label}
            if i % 10 == 9 or i == len(todo) - 1:
                json.dump(man, open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
                print(f"  {i + 1}/{len(todo)}", flush=True)


if __name__ == "__main__":
    main()
