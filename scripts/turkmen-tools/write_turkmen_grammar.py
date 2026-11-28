# -*- coding: utf-8 -*-
"""Three plain-language grammar topics for the 4-lesson Turkmen course.

Every pattern is visible in the course's own 28 sentences, and the topic
dialogues are those sentences (already voiced). Grammar: standard Turkmen
(Wikipedia "Turkmen language"; Clark, "Turkmen Reference Grammar").
Edits data/turkmen-src/a1.json textually to keep its one-item-per-line layout.
Run from the repo root, then: python3 scripts/build-turkmen-course.py
"""
import json, re

PATH = "data/turkmen-src/a1.json"
TOPICS = {
    "tk-a1-be": {
        "title": "This Is …: no word for 'is'",
        "pattern": "Bu kitap · Ol oglan · Men gowy",
        "explanation": "Turkmen usually leaves out am / is / are. Bu kitap is literally 'this book' and means 'this is a book'; "
                       "Ol oglan means 'that is a boy' or 'he is a boy'; Men gowy means 'I am fine'. "
                       "The little words to know: Men (I), Sen (you), Ol (he, she, it or that), Bu (this).",
        "fact": "Ol is used for both 'he' and 'she': Turkmen, like Turkish and Tatar, has no gender in its pronouns.",
        "lines": ["Bu gyz.", "Ol oglan.", "Ol gowy oglan.", "Meniň dostum ýaş."],
    },
    "tk-a1-possessive": {
        "title": "My and Your: an ending on the noun",
        "pattern": "meniň adym · meniň dostum · adyň",
        "explanation": "To say 'my', Turkmen adds an ending to the noun itself: ad (name) → adym (my name), dost (friend) → dostum, "
                       "eje (mother) → ejem. The word meniň ('my') usually comes in front as well, so possession is shown twice: meniň adym. "
                       "'Your' is the ending -ň: adyň (your name). The vowel in the ending (-ym, -im, -um, -üm) follows the vowels of the word.",
        "fact": "Words ending in a vowel just add -m: maşgala (family) → maşgalam (my family).",
        "lines": ["Meniň adym...", "Adyň näme?", "Bu meniň ejem.", "Bu meniň kakam."],
    },
    "tk-a1-bar": {
        "title": "I Have, There Is: bar",
        "pattern": "Meniň agam bar · Öýde bir kitap bar",
        "explanation": "Turkmen has no verb 'to have'. It says 'my brother exists' instead: Meniň agam bar = I have an elder brother. "
                       "The same word bar means 'there is': Öýde bir kitap bar = there is one book in the house (öý = house, -de = in).",
        "fact": "The opposite of bar is ýok: 'there isn't' or 'I don't have'.",
        "lines": ["Meniň agam bar.", "Meniň uýam bar.", "Meniň bir dostum bar.", "Öýde bir kitap bar."],
    },
}
LINKS = {"Greetings": "tk-a1-possessive", "Names": "tk-a1-be", "Family": "tk-a1-possessive", "Numbers 1-10": "tk-a1-bar"}

text = open(PATH, encoding="utf-8").read()
data = json.loads(text)
en = {it["tk"]: it["en"] for l in data["lessons"] for it in l.get("items", [])}
gt = {}
for tid, t in TOPICS.items():
    for s in t["lines"]:
        assert s in en, f"{tid}: {s!r} is not a course sentence"
    gt[tid] = {k: t[k] for k in ("title", "pattern", "explanation", "fact")}
    gt[tid]["dialogue"] = [{"sp": "AB"[i % 2], "native": s, "en": en[s]} for i, s in enumerate(t["lines"])]
if '"grammarTopics"' not in text:
    block = json.dumps(gt, ensure_ascii=False, indent=2).replace("\n", "\n  ")
    text = text.replace('  "level": "a1",\n', '  "level": "a1",\n  "grammarTopics": ' + block + ",\n", 1)
for title, tid in LINKS.items():
    pat = re.compile(r'("title": "' + re.escape(title) + r'",\n(\s*)"titleNative": "[^"]*",\n)')
    assert pat.search(text), title
    text = pat.sub(lambda m: m.group(1) + m.group(2) + f'"topicId": "{tid}",\n', text, count=1)
json.loads(text)
open(PATH, "w", encoding="utf-8").write(text)
print("topics", len(gt), "lessons linked", len(LINKS))
