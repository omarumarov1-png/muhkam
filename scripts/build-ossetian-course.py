#!/usr/bin/env python3
"""Compile lean Ossetian (Iron dialect) lesson authoring data into
Muhkam's baked exercise schema.

Input:  data/ossetian-src/*.json -- each file: { "level": "<levelId>", "lessons": [...] }
        A lesson is either:
          regular:  { number, title, titleNative?, topicId?, items: [{os, en}] }
          reading:  { number, title, titleNative?, context?, paragraphs: [{os, en}],
                      questions: [{question, options, answerIndex}] }
        Optionally a file may also carry { "grammarTopics": { id: {title,pattern,explanation,fact,dialogue} } }.
Output: data/courses-ossetian.json -- full course document, same shape as data/courses.json.

Ossetian (Iron dialect) uses Cyrillic script plus one extra vowel
letter (ӕ/Ӕ, U+04D5/U+04D4) and marks ejective consonants as digraphs
with the ordinary hard sign (Ъ/ъ) -- гъ, дж, дз, къ, пъ, тъ, хъ, цъ, чъ
-- rather than a lookalike-prone special letter like Chechen/Avar's
palochka, so there is no equivalent ASCII-substitution encoding trap
here. Confirmed directly against facebook/mms-tts-oss's tokenizer:
it recognizes both ӕ and ъ; the only gaps are ш/щ/я/ь/ё, native
vocabulary essentially never uses them (checked: ~2 of 854 dictionary
entries), so content is authored directly in real orthography with no
transliteration step, same as Chechen/Avar.
"""
import json
import random
import re
import sys
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "data" / "ossetian-src"
OUT_PATH = ROOT / "data" / "courses-ossetian.json"

random.seed(20260729)  # deterministic distractor shuffling across runs

LEVEL_ORDER = ["a1", "a2", "b1", "b1plus", "b2", "b2plus", "c1", "c2"]
LEVEL_META = {
    "a1": dict(cefr="A1", label="Foundations", labelNative="Иу"),
    "a2": dict(cefr="A2", label="Building Blocks", labelNative="Дыууӕ"),
    "b1": dict(cefr="B1", label="Everyday Fluency", labelNative="Ӕртӕ"),
    "b1plus": dict(cefr="B1+", label="Expanding Range", labelNative="Цыппар"),
    "b2": dict(cefr="B2", label="Complex Structures", labelNative="Фондз"),
    "b2plus": dict(cefr="B2+", label="Precision & Nuance", labelNative="Ӕхсӕз"),
    "c1": dict(cefr="C1", label="Advanced", labelNative="Авд"),
    "c2": dict(cefr="C2", label="Mastery", labelNative="Аст"),
}

STOPWORDS = set("""
a an the is are was were be been being to of in on at for with and or but not no
i you he she it we they my your his her its our their this that these those
do does did have has had will would can could should shall may might must
so as if then than too very just also here there up down out off over under
me him them us who what when where why how which
""".split())


def content_word(tok):
    w = re.sub(r"[^A-Za-z']", "", tok)
    return w


def pick_blank(en_text):
    words = en_text.split()
    if len(words) < 3:  # blanking a one- or two-word sentence leaves nothing to read
        return None, None
    candidates = [w for w in words if len(content_word(w)) >= 4 and content_word(w).lower() not in STOPWORDS]
    if not candidates:
        return None, None
    target = random.choice(candidates)
    clean = content_word(target)
    blanked = en_text.replace(target, "___", 1)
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
    word_pool = set()
    for level, lessons in levels.items():
        for lesson in lessons:
            for item in lesson.get("items", []):
                en_pool_by_level[level].append(item["en"])
                for w in item["en"].split():
                    cw = content_word(w)
                    if len(cw) >= 4 and cw.lower() not in STOPWORDS:
                        word_pool.add(cw)
            for p in lesson.get("paragraphs", []):
                en_pool_by_level[level].append(p["en"])
    return en_pool_by_level, list(word_pool)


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
        os_text, en = item["os"], item["en"]

        distractors = sample_distractors(en, level, en_pool_by_level)
        options = [en] + distractors
        random.shuffle(options)
        exercises.append({
            "type": "multiple-choice",
            "direction": "os-en",
            "prompt": os_text,
            "options": options,
            "answerIndex": options.index(en),
        })

        tokens = os_text.split()
        bank = tokens[:]
        random.shuffle(bank)
        exercises.append({
            "type": "word-bank",
            "direction": "en-os",
            "prompt": en,
            "bank": bank,
            "answer": tokens,
        })

        # No "listening"/"listening-tap" exercises for Ossetian -- these are
        # audio-first exercise types and the bundled TTS (mms-tts-oss)
        # audio quality wasn't good enough to build exercises around. The
        # audio manifest is kept and still powers the pronunciation-replay
        # button on other exercise types.

        # one fill-blank per 4 sentences: the 4th sentence, or the nearest
        # earlier one that has a content word long enough to blank out
        if i % 4 == 3 or (i == len(items) - 1 and len(items) % 4):
            group = items[i - (i % 4): i + 1]
            for cand in reversed(group):
                blank_word, blanked_en = pick_blank(cand["en"])
                if blank_word:
                    os_text_fb = cand["os"]
                    break
            else:
                blank_word = None
            if blank_word:
                wrongs = [w for w in random.sample(word_pool, min(12, len(word_pool)))
                          if w.lower() != blank_word.lower()][:3]
                if len(wrongs) == 3:
                    opts = [blank_word] + wrongs
                    random.shuffle(opts)
                    exercises.append({
                        "type": "fill-blank",
                        "native": os_text_fb,
                        "blankedEn": blanked_en,
                        "answer": blank_word,
                        "options": opts,
                    })

    for start in range(0, len(items) - 3, 4):
        chunk = items[start:start + 4]
        exercises.append({
            "type": "matching",
            "pairs": [{"native": c["os"], "en": c["en"]} for c in chunk],
        })

    out = {
        "id": f"os-{level}-{lesson['number']}",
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
        "id": f"os-{level}-{lesson['number']}-reading",
        "number": lesson["number"],
        "title": lesson["title"],
        "titleNative": lesson.get("titleNative", ""),
        "description": lesson.get("context", lesson["title"]),
        "readingPassage": {
            "context": lesson.get("context", lesson["title"]),
            "paragraphs": [{"native": p["os"], "en": p["en"]} for p in lesson["paragraphs"]],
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


def main():
    levels, grammar_topics = load_source()
    en_pool_by_level, word_pool = build_pools(levels)
    if len(word_pool) < 15:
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
        "id": "ossetian",
        "title": "Ossetian, Start to Fluent",
        "subtitle": "Modern Ossetian (Iron dialect) from absolute beginner to confident everyday use (A1-B1) -- 300 lessons of real sentences, grammar and readings",
        "dir": "ltr",
        "lang": "os",
        "languageName": "Ossetian",
        "fontNative": "'Noto Sans', 'Inter', sans-serif",
        "flag": "Ирон ӕвзаг",
        "heroEyebrow": "Ирон ӕвзаг · A1 → B1",
        "heroNative": "Ирон ӕвзаг",
        "heroLedeSuffix": "Real sentences from lesson one, built the same way as this app's other courses.",
        "uiStrings": {},
        "grammarTopics": grammar_topics,
        "levels": out_levels,
    }

    OUT_PATH.write_text(json.dumps({"course": course}, ensure_ascii=False, indent=2), encoding="utf-8")
    json.loads(OUT_PATH.read_text(encoding="utf-8"))

    print(f"Levels: {len(out_levels)}  Lessons: {total_lessons}  Exercises: {total_exercises}  Sentences: {total_sentences}")
    for lv in out_levels:
        print(f"  {lv['id']:8s} {len(lv['lessons']):4d} lessons")


if __name__ == "__main__":
    main()
