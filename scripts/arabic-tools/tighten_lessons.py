#!/usr/bin/env python3
"""Tighten the Modern Standard Arabic course (data/courses.json).

Only removes or re-picks from material already in the course; no new Arabic
text is written, so every sentence stays covered by the bundled audio.

1. Listening: each lesson listened to every sentence twice (6 "listening"
   exercises for 3 sentences) plus 4 "listen and build". Keep one listening
   exercise per sentence, at most 3 per lesson, and at most 2 listen-and-build,
   preferring sentences the listening exercises didn't already use. Dropped
   ones are marked "retired" (kept in place so saved progress ids stay valid).
2. Duplicate options: a multiple-choice/listening question that shows the
   same English option twice gets the duplicate replaced by another sentence
   of the same lesson.
3. Fill-in-the-blank distractors were random words of any kind ("Gary",
   "Bogota", "Poverty" for a verb blank). Re-pick them from the course's own
   fill-blank answers with the same part of speech in context (spaCy tag), so
   the learner has to read the Arabic instead of spotting the only verb.

Run with a Python that has spaCy + en_core_web_sm:
    python scripts/arabic-tools/tighten_lessons.py [--dry]
"""
import collections
import hashlib
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data" / "courses.json"
MAX_LISTEN, MAX_TAP = 3, 2


def seeded(*parts):
    return random.Random(hashlib.sha1("|".join(parts).encode()).hexdigest())


def spread_pick(items, n):
    """n items spread evenly through the list (first, middle, last...)."""
    if len(items) <= n:
        return list(items)
    if n == 1:
        return [items[0]]
    step = (len(items) - 1) / (n - 1)
    return [items[round(i * step)] for i in range(n)]


def tighten_listening(lesson, stats):
    exs = lesson["exercises"]
    listen = [e for e in exs if e["type"] == "listening" and not e.get("retired")]
    taps = [e for e in exs if e["type"] == "listening-tap" and not e.get("retired")]
    if not listen and not taps:
        return
    first_by_sentence = {}
    for e in listen:
        first_by_sentence.setdefault(e["native"], e)
    keep_listen = spread_pick(list(first_by_sentence.values()), MAX_LISTEN)
    heard = {e["native"] for e in keep_listen}
    tap_unique = {}
    for e in taps:
        tap_unique.setdefault(e["native"], e)
    fresh = [e for e in tap_unique.values() if e["native"] not in heard]
    rest = [e for e in tap_unique.values() if e["native"] in heard]
    keep_tap = (spread_pick(fresh, MAX_TAP) + rest)[:MAX_TAP]
    keep = {id(e) for e in keep_listen + keep_tap}
    # Retire instead of delete: progress stores exercises as `lesson:index`
    # (SRS, mistakes), so every exercise keeps its slot; the app skips retired ones.
    n = 0
    for e in exs:
        if e["type"] in ("listening", "listening-tap") and id(e) not in keep and not e.get("retired"):
            e["retired"] = True
            n += 1
    stats["exercises retired"] += n
    stats["lessons tightened"] += n > 0


def fix_duplicate_options(lesson, stats):
    pool = []
    for e in lesson["exercises"]:
        if e["type"] in ("multiple-choice", "listening") and e.get("options"):
            pool.append(e["options"][e["answerIndex"]])
        if e["type"] == "word-bank" and e.get("direction", "").startswith("en"):
            pool.append(e["prompt"])
        if e["type"] == "matching":
            pool += [p["en"] for p in e["pairs"]]
    pool = list(dict.fromkeys(pool))
    for e in lesson["exercises"]:
        if e["type"] not in ("multiple-choice", "listening") or not e.get("options") or e.get("retired"):
            continue
        if e.get("direction", "ar-en").startswith("en"):
            continue  # options are Arabic there; none found duplicated, leave alone
        opts = e["options"]
        if len(set(opts)) == len(opts):
            continue
        rng = seeded(lesson["id"], json.dumps(opts, ensure_ascii=False))
        seen = set()
        for i, o in enumerate(opts):
            if o in seen and i != e["answerIndex"]:
                spare = [p for p in pool if p not in opts]
                if not spare:
                    continue
                opts[i] = rng.choice(spare)
                stats["duplicate options replaced"] += 1
            seen.add(opts[i])


def retag_fill_blanks(course, stats, nlp):
    items = []
    for lv in course["levels"]:
        for lesson in lv["lessons"]:
            for e in lesson.get("exercises", []):
                if e["type"] == "fill-blank":
                    items.append((lv["id"], lesson["id"], e))
    filled = [e["blankedEn"].replace("___", e["answer"], 1) for _, _, e in items]
    tags = []
    for (_, _, e), doc in zip(items, nlp.pipe(filled)):
        start = e["blankedEn"].index("___")
        tok = next((t for t in doc if t.idx == start), None)
        tags.append(tok.tag_ if tok is not None else "?")
    by_tag = collections.defaultdict(lambda: collections.defaultdict(list))
    for (lv, _, e), tag in zip(items, tags):
        if e["answer"] not in by_tag[tag][lv]:
            by_tag[tag][lv].append(e["answer"])
    level_order = [lv["id"] for lv in course["levels"]]
    for (lv, lid, e), tag in zip(items, tags):
        ans = e["answer"]
        sentence_words = {w.strip(".,!?;:'\"").lower() for w in e["blankedEn"].split()}
        # same level first, then neighbouring levels outward
        i = level_order.index(lv)
        order = sorted(level_order, key=lambda x: abs(level_order.index(x) - i))
        cands = []
        for l2 in order:
            for w in by_tag[tag][l2]:
                if w.lower() == ans.lower() or w.lower() in sentence_words or w in cands:
                    continue
                if w[:1].isupper() != ans[:1].isupper():
                    continue  # keep capitalisation consistent with the blank's position
                cands.append(w)
            if len(cands) >= 12:
                break
        if len(cands) < 3:
            stats["fill-blank kept (too few same-kind words)"] += 1
            continue
        rng = seeded(lid, e["blankedEn"])
        new = [ans] + rng.sample(cands[:12], 3)
        if new != e["options"]:
            e["options"] = new
            stats["fill-blank distractors re-picked"] += 1


def main():
    dry = "--dry" in sys.argv
    raw = SRC.read_text()
    data = json.loads(raw)
    assert json.dumps(data, ensure_ascii=False, indent=2) == raw, "layout changed; refusing to rewrite"
    course = data["course"]
    stats = collections.Counter()
    for lv in course["levels"]:
        for lesson in lv["lessons"]:
            if lesson.get("readingPassage") or not lesson.get("exercises"):
                continue
            tighten_listening(lesson, stats)
            fix_duplicate_options(lesson, stats)
    import spacy
    retag_fill_blanks(course, stats, spacy.load("en_core_web_sm"))
    for k, v in stats.items():
        print(f"{v:6d}  {k}")
    if not dry:
        SRC.write_text(json.dumps(data, ensure_ascii=False, indent=2))
        print("wrote", SRC)


if __name__ == "__main__":
    main()
