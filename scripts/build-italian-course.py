#!/usr/bin/env python3
"""Compile lean Italian lesson authoring data into Muhkam's baked exercise schema (same shape as the Spanish course:
per level 100 lessons x 4 sentences -> 13 exercises each, plus 10 reading lessons).

Input:  data/italian-src/*.json -- { "level", "lessons": [...], "grammarTopics"? }
          regular:  { number, title, titleNative?, topicId?, items: [{it, en}] }
          reading:  { number, title, titleNative?, context?, paragraphs: [{it, en}], questions: [{question, options, answerIndex}] }
Output: data/courses-italian.json

Italian (ISO 639-1 "it"), modern standard Italian. Sentences are written in scripts/italian-tools/text/*.txt and compiled by
scripts/italian-tools/compile.py, which checks every word against the kaikki.org Italian Wiktionary dump, article forms and
gender, accents, duplicates and punctuation.
Audio: Microsoft's Italian neural voices Isabella, Elsa, Diego and Giuseppe via edge-tts.
"""
import json
import random
import re
import sys
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "data" / "italian-src"
OUT_PATH = ROOT / "data" / "courses-italian.json"

random.seed(20261225)  # deterministic distractor shuffling across runs

LEVEL_ORDER = ["a1", "a2", "b1", "b1plus", "b2", "b2plus", "c1", "c2"]
LEVEL_META = {
    "a1": dict(cefr="A1", label="Foundations", labelNative="A1"),
    "a2": dict(cefr="A2", label="Building Blocks", labelNative="A2"),
    "b1": dict(cefr="B1", label="Everyday Fluency", labelNative="B1"),
    "b1plus": dict(cefr="B1+", label="Expanding Range", labelNative="B1+"),
    "b2": dict(cefr="B2", label="Complex Structures", labelNative="B2"),
    "b2plus": dict(cefr="B2+", label="Precision & Nuance", labelNative="B2+"),
    "c1": dict(cefr="C1", label="Advanced", labelNative="C1"),
    "c2": dict(cefr="C2", label="Mastery", labelNative="C2"),
}

STOPWORDS = set("""
a an the is are was were be been being to of in on at for with and or but not no
i you he she it we they my your his her its our their this that these those
do does did have has had will would can could should shall may might must
so as if then than too very just also here there up down out off over under
me him them us who what when where why how which
""".split())


def content_word(tok):
    return re.sub(r"[^A-Za-z']", "", tok)


def pick_blank(en_text):
    words = en_text.split()
    candidates = [w for w in words if len(content_word(w)) >= 4 and content_word(w).lower() not in STOPWORDS]
    if not candidates:
        return None, None
    target = random.choice(candidates)
    clean = content_word(target)
    toks = en_text.split(" ")
    i = toks.index(target)
    toks[i] = target.replace(clean, "___", 1)
    blanked = " ".join(toks)
    return clean, blanked


def load_source():
    levels = defaultdict(list)
    grammar_topics = {}
    files = sorted(SRC_DIR.glob("*.json"))
    if not files:
        sys.exit(f"No source files found in {SRC_DIR}")
    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        level = data["level"]
        levels[level].extend(data["lessons"])
        grammar_topics.update(data.get("grammarTopics", {}))
    return levels, grammar_topics


def build_pools(levels):
    en_pool_by_level = defaultdict(list)
    word_pool = defaultdict(set)
    for level, lessons in levels.items():
        for lesson in lessons:
            for item in lesson.get("items", []):
                en_pool_by_level[level].append(item["en"])
                for w in item["en"].split():
                    cw = content_word(w)
                    if len(cw) >= 4 and cw.lower() not in STOPWORDS:
                        word_pool[level].add(cw)
            for p in lesson.get("paragraphs", []):
                en_pool_by_level[level].append(p["en"])
    return en_pool_by_level, {k: sorted(v) for k, v in word_pool.items()}


def sample_distractors(correct, level, en_pool_by_level, n=3):
    pool = [t for t in en_pool_by_level.get(level, []) if t != correct]
    if len(pool) < n:
        wide = [t for lvl in en_pool_by_level.values() for t in lvl if t != correct]
        pool = wide if len(wide) >= n else pool
    pool = list(dict.fromkeys(pool))
    if len(pool) <= n:
        return pool
    return random.sample(pool, n)


def compile_regular_lesson(level, lesson, en_pool_by_level, word_pool):
    items = lesson["items"]
    exercises = []
    for i, item in enumerate(items):
        ka, en = item["it"], item["en"]

        distractors = sample_distractors(en, level, en_pool_by_level)
        options = [en] + distractors
        random.shuffle(options)
        mc = {
            "type": "multiple-choice",
            # Must match course.lang ("it") exactly -- app.js gates
            # transliteration display and audio lookup on
            # `ex.direction === course.lang + "-en"`.
            "direction": "it-en",
            "prompt": ka,
            "options": options,
            "answerIndex": options.index(en),
        }
        exercises.append(mc)

        tokens = ka.split()
        bank = tokens[:]
        random.shuffle(bank)
        exercises.append({
            "type": "word-bank",
            "direction": "en-it",
            "prompt": en,
            "bank": bank,
            "answer": tokens,
        })

        if i % 3 == 0:
            d2 = sample_distractors(en, level, en_pool_by_level)
            opts2 = [en] + d2
            random.shuffle(opts2)
            exercises.append({
                "type": "listening",
                "native": ka,
                "options": opts2,
                "answerIndex": opts2.index(en),
            })
        elif i % 3 == 1:
            exercises.append({"type": "listening-tap", "native": ka, "answer": tokens})

        if i % 4 == 3:
            blank_word, blanked_en = pick_blank(en)
            if blank_word:
                wrongs = [w for w in random.sample(word_pool[level], min(12, len(word_pool[level])))
                          if w.lower() != blank_word.lower()][:3]
                if len(wrongs) == 3:
                    opts = [blank_word] + wrongs
                    random.shuffle(opts)
                    exercises.append({
                        "type": "fill-blank",
                        "native": ka,
                        "blankedEn": blanked_en,
                        "answer": blank_word,
                        "options": opts,
                    })

    for start in range(0, len(items) - 3, 4):
        chunk = items[start:start + 4]
        exercises.append({
            "type": "matching",
            "pairs": [{"native": c["it"], "en": c["en"]} for c in chunk],
        })

    out = {
        "id": f"it-{level}-{lesson['number']}",
        "number": lesson["number"],
        "title": lesson["title"],
        "description": lesson.get("description", lesson["title"]),
        "exercises": exercises,
    }
    if lesson.get("titleNative"):
        out["titleNative"] = lesson["titleNative"]
    if lesson.get("topicId"):
        out["topicId"] = lesson["topicId"]
    return out


def compile_reading_lesson(level, lesson):
    return {
        "id": f"it-{level}-{lesson['number']}-reading",
        "number": lesson["number"],
        "title": lesson["title"],
        "titleNative": lesson.get("titleNative", ""),
        "description": lesson.get("context", lesson["title"]),
        "readingPassage": {
            "context": lesson.get("context", lesson["title"]),
            "paragraphs": [{"native": p["it"], "en": p["en"]} for p in lesson["paragraphs"]],
        },
        "exercises": [
            {
                "type": "comprehension",
                "question": q["question"],
                "options": q["options"],
                "answerIndex": q["answerIndex"],
            }
            for q in lesson["questions"]
        ],
    }


UI_STRINGS = {"wordHoard": "Vocabolario", "review": "Ripasso", "revision": "Pratica"}


def main():
    levels, grammar_topics = load_source()
    en_pool_by_level, word_pool = build_pools(levels)
    if min(len(v) for v in word_pool.values()) < 15:
        sys.exit("Not enough English content words collected to build fill-blank distractors")

    out_levels = []
    total_lessons = 0
    total_exercises = 0
    total_sentences = 0
    for level_id in LEVEL_ORDER:
        lessons = sorted(levels.get(level_id, []), key=lambda l: l["number"])
        compiled = []
        for lesson in lessons:
            if "paragraphs" in lesson:
                cl = compile_reading_lesson(level_id, lesson)
                total_sentences += len(lesson["paragraphs"])
            else:
                cl = compile_regular_lesson(level_id, lesson, en_pool_by_level, word_pool)
                total_sentences += len(lesson["items"])
            total_exercises += len(cl["exercises"])
            compiled.append(cl)
        total_lessons += len(compiled)
        if not compiled:
            continue
        meta = LEVEL_META[level_id]
        out_levels.append({
            "id": level_id,
            "cefr": meta["cefr"],
            "label": meta["label"],
            "labelNative": meta["labelNative"],
            "lessons": compiled,
        })

    course = {
        "id": "italian",
        "title": "Italian, Start to Fluent",
        "subtitle": "Italiano: real sentences from everyday life to literary mastery, with native-quality audio",
        "dir": "ltr",
        "lang": "it",
        "languageName": "Italian",
        "fontNative": "'Noto Sans', sans-serif",
        "flag": "🇮🇹",
        "heroEyebrow": "Italiano · A1 → C2",
        "heroNative": "Dalle basi alla padronanza",
        "heroLedeSuffix": "Modern standard Italian from the first ciao to proverbs and Dante, with a natural voice for every line.",
        "uiStrings": UI_STRINGS,
        "grammarTopics": grammar_topics,
        "levels": out_levels,
    }

    OUT_PATH.write_text(json.dumps({"course": course}, ensure_ascii=False, indent=2), encoding="utf-8")
    json.loads(OUT_PATH.read_text(encoding="utf-8"))  # round-trip validate

    print(f"Levels: {len(out_levels)}  Lessons: {total_lessons}  Exercises: {total_exercises}  Sentences: {total_sentences}")
    for lv in out_levels:
        print(f"  {lv['id']:8s} {len(lv['lessons']):4d} lessons")


if __name__ == "__main__":
    main()
