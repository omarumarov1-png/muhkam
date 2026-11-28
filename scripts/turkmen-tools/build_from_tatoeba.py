# -*- coding: utf-8 -*-
"""Grow the Turkmen course to the Muhkam model shape from Tatoeba pairs.

Source: Tatoeba (https://tatoeba.org), CC BY 2.0 FR — Turkmen sentences
with a human English translation (data/turkmen-research/tatoeba_tuk_eng_pairs.json,
6,450 pairs, exported 2026-11-28). No sentence is invented or machine-translated.

Cleaning (conservative):
  * ñ / Ñ (a common keyboard substitute) -> ň / Ň; trailing full stop added;
  * drop sentences with digits, quotes, or letters outside the Turkmen
    Latin alphabet (c, q, v, x), and those over 9 words;
  * every word must occur in at least two different Tatoeba sentences
    (filters one-off typos);
  * no duplicate Turkmen sentence, none already in the course.
Leveling: A1 = 2-5 words, A2 = 6-9 words; 100 lessons x 4 sentences per
level, as in the model courses. Lessons are grouped by theme from the
English side ("Family 1, 2, ...") so the app's units, guidebook and
stories work. New sentences have no bundled audio (by the user's choice).

Run from the repo root:
  python3 scripts/turkmen-tools/build_from_tatoeba.py
  python3 scripts/build-turkmen-course.py
"""
import collections, json, re

PAIRS = "data/turkmen-research/tatoeba_tuk_eng_pairs.json"
PER_LESSON, LESSONS_PER_LEVEL = 4, 100
ALPHABET = set("abçdeäfghijžklmnňoöprsştuüwyýz")
THEMES = [  # (title, English regex) — first match wins
    ("Greetings and Politeness", r"\b(hello|hi|thank|thanks|sorry|please|goodbye|bye|welcome|excuse)\b"),
    ("Family", r"\b(mother|father|mom|dad|brother|sister|son|daughter|wife|husband|family|parents|child|children|baby|uncle|aunt|grandfather|grandmother|cousin)\b"),
    ("Food and Drink", r"\b(eat|ate|eating|food|drink|drank|tea|coffee|water|milk|bread|meat|apple|apples|fruit|breakfast|lunch|dinner|cook|cooking|hungry|thirsty|egg|eggs|soup|rice|cake|wine|beer|juice)\b"),
    ("Home", r"\b(house|home|room|door|window|kitchen|bed|table|chair|garden|roof|apartment)\b"),
    ("School and Study", r"\b(school|student|students|teacher|class|lesson|study|studies|studied|learn|learned|learning|book|books|read|reading|write|writing|homework|exam|university)\b"),
    ("Languages", r"\b(french|english|turkmen|russian|german|language|languages|speak|speaks|spoke|word|words)\b"),
    ("Work and Money", r"\b(work|works|worked|job|office|boss|money|dollars|buy|bought|sell|sold|pay|paid|price|shop|store|market|expensive|cheap)\b"),
    ("Time and Days", r"\b(today|tomorrow|yesterday|morning|evening|night|week|month|year|years|hour|hours|minute|minutes|time|monday|tuesday|wednesday|thursday|friday|saturday|sunday|early|late|always|never|often|sometimes|usually)\b"),
    ("Weather and Nature", r"\b(rain|raining|snow|snowing|sun|sunny|wind|cold|hot|warm|weather|winter|summer|spring|autumn|fall|tree|trees|flower|flowers|river|sea|mountain|forest|sky)\b"),
    ("Travel and Places", r"\b(go|goes|going|went|come|comes|came|city|town|village|country|car|bus|train|station|airport|road|street|travel|trip|boston|london|japan|america|ashgabat)\b"),
    ("Animals", r"\b(dog|dogs|cat|cats|horse|horses|bird|birds|fish|cow|sheep|camel|animal|animals)\b"),
    ("Feelings and Health", r"\b(happy|sad|angry|afraid|tired|sick|ill|bored|worried|love|loves|like|likes|hate|feel|feels|doctor|hospital|hurt|pain)\b"),
    ("People and Friends", r"\b(friend|friends|man|woman|boy|girl|people|person|neighbor|guest|tom|mary|john)\b"),
]
FALLBACK = "Everyday Sentences"


def clean(tk):
    s = tk.strip().replace("ñ", "ň").replace("Ñ", "Ň")
    s = re.sub(r"\s+", " ", s)
    if s and s[-1] not in ".?!":
        s += "."
    return s


def words(s):
    return re.findall(r"[^\W\d_]+", s.lower())


def main():
    pairs = json.load(open(PAIRS, encoding="utf-8"))
    existing = set()
    a1 = json.load(open("data/turkmen-src/a1.json", encoding="utf-8"))
    for l in a1["lessons"]:
        existing |= {it["tk"] for it in l.get("items", [])}
    cleaned = {}
    for tk, en in pairs.items():
        s = clean(tk)
        if re.search(r"[0-9\"“”«»]", s) or not (2 <= len(s.split()) <= 9):
            continue
        if any(ch.isalpha() and ch.lower() not in ALPHABET for ch in s):
            continue
        if s in existing or s in cleaned:
            continue
        cleaned[s] = en.strip()
    freq = collections.Counter(w for s in cleaned for w in set(words(s)))
    good = {s: en for s, en in cleaned.items() if all(freq[w] >= 2 for w in words(s))}
    print(f"pairs {len(pairs)} -> cleaned {len(cleaned)} -> every word seen twice {len(good)}")

    def theme(en):
        for title, rx in THEMES:
            if re.search(rx, en, re.I):
                return title
        return FALLBACK

    out = {}
    number = max(l["number"] for l in a1["lessons"])
    for level, lo, hi in (("a1", 2, 5), ("a2", 6, 9)):
        pool = sorted(((s, en) for s, en in good.items() if lo <= len(s.split()) <= hi), key=lambda x: (len(x[0]), x[0]))
        by = collections.defaultdict(list)
        for s, en in pool:
            by[theme(en)].append((s, en))
        # share the 100 lessons between themes in proportion to their size
        total = sum(len(v) for v in by.values())
        quota = {t: max(1, round(LESSONS_PER_LEVEL * len(v) / total)) for t, v in by.items()}
        while sum(quota.values()) > LESSONS_PER_LEVEL:
            quota[max(quota, key=quota.get)] -= 1
        while sum(quota.values()) < LESSONS_PER_LEVEL:
            t = max(by, key=lambda t: len(by[t]) / (quota[t] * PER_LESSON))
            quota[t] += 1
        lessons = []
        order = [t for t, _ in THEMES] + [FALLBACK]
        for t in order:
            if t not in by:
                continue
            items = by[t][: quota[t] * PER_LESSON]
            for i in range(0, len(items) - PER_LESSON + 1, PER_LESSON):
                number += 1
                lessons.append({"number": number, "title": f"{t} {i // PER_LESSON + 1}",
                                "items": [{"tk": s, "en": en} for s, en in items[i:i + PER_LESSON]]})
        out[level] = lessons
        print(level, len(lessons), "lessons", dict(collections.Counter(re.sub(r" \d+$", "", l["title"]) for l in lessons)))
    for level, lessons in out.items():
        path = f"data/turkmen-src/{level}-tatoeba.json"
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"level": level, "source": "Tatoeba (CC BY 2.0 FR)", "lessons": lessons}, f, ensure_ascii=False, indent=2)
            f.write("\n")


if __name__ == "__main__":
    main()
