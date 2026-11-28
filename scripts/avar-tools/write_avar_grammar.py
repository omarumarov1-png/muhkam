# -*- coding: utf-8 -*-
"""One guarded grammar topic for Avar: the pronouns and the two words for 'we'.

Built only from the 'Pronouns Review' lesson: every Avar word below must
occur in the course's own sentences, and the palochka must be Cyrillic.
Run from the repo root, then: python3 scripts/build-avar-course.py
"""
import json, re, sys

PATH = "data/avar-src/a1.json"
TID = "av-a1-pronouns"
TOPIC = {
    "title": "I, You, We, They: and two kinds of 'we'",
    "pattern": "Дун · Мун · Нилъ / Ниж · Нуж · Эл",
    "explanation": "The pronouns are Дун (I), Мун (you, one person), Нуж (you, several people) and Эл (they). "
                   "Avar has TWO words for 'we': Нилъ means 'we, including you' and Ниж means 'we, but not you'. "
                   "The 'to be' word after them still follows the class system: Дун вуго said by a man, Мун йиго to a woman, "
                   "and руго for any plural (Нилъ руго, Нуж руго, Эл руго).",
    "fact": "Many languages of the Caucasus split 'we' like this, and so does Chechen (тхо / вай).",
}
LINES = ["Дун вуго.", "Мун йиго.", "Нилъ руго.", "Ниж руго."]


def tokens(s):
    return [w for w in re.findall(r"[^\W\d_]+", s) if any("Ѐ" <= ch <= "ӿ" for ch in w)]


text = open(PATH, encoding="utf-8").read()
data = json.loads(text)
items = {it["av"]: it["en"] for l in data["lessons"] for it in l.get("items", [])}
import glob
allitems = [it["av"] for p in glob.glob("data/avar-src/*.json") for l in json.load(open(p))["lessons"] for it in l.get("items", [])]
vocab = {w.lower() for s in allitems for w in tokens(s)} | {"тхо", "вай"}  # Chechen words in the fact, from the Chechen course
unknown = sorted({w for s in TOPIC.values() for w in tokens(s) if len(w) > 1 and w.lower() not in vocab})
if unknown:
    sys.exit(f"Avar words not in the course: {unknown}")
if any(re.search(r"[Ѐ-ӿ][Il1]|[Il1][Ѐ-ӿ]", s) for s in TOPIC.values()):
    sys.exit("Latin I / digit 1 next to Cyrillic")
for s in LINES:
    assert s in items, s
data.setdefault("grammarTopics", {})[TID] = dict(TOPIC, dialogue=[{"sp": "AB"[i % 2], "native": s, "en": items[s]} for i, s in enumerate(LINES)])
lesson = next(l for l in data["lessons"] if l["title"] == "Pronouns Review")
lesson["topicId"] = TID
out = json.dumps(data, ensure_ascii=False, indent=2) + ("\n" if text.endswith("\n") else "")
open(PATH, "w", encoding="utf-8").write(out)
print("1 topic, 1 lesson linked")
