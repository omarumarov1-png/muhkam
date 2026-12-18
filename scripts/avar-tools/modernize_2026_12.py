#!/usr/bin/env python3
"""Avar, 2026-12 modernisation.
- Drops dictionary-card items ("There is a head", "There is an onion") outside the
  family/people/profession lessons, per the course rule: real sentences, no word drills.
- Adds native-speaker Tatoeba sentences (normalised palochka) whose Russian gloss
  Gemini turned into English and which Gemini did not flag as broken.
- Everything is re-chunked into 4-sentence lessons; levels by sentence length.
Old sources are moved to data/avar-research/src-before-2026-12/."""
import json, re, shutil, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data/avar-src"; RES = ROOT / "data/avar-research"
TOPICS = [  # (title, titleNative, regex on English)
 ("Family & People", "Хъизан", r"\b(mother|father|brother|sister|son|daughter|wife|husband|child|children|family|parents|grand|uncle|aunt|boy|girl|man|woman|people|friend)\b"),
 ("Food & Drink", "Квен", r"\b(eat|ate|eaten|drink|drank|food|bread|meat|water|tea|milk|apple|cook|hungry|thirsty|dinner|lunch|breakfast|soup|egg|cheese)\b"),
 ("Home & Places", "Рукъ", r"\b(home|house|room|door|window|city|town|village|street|school|shop|market|mountain|river|sea|road|country|here|there)\b"),
 ("Time & Days", "Заман", r"\b(today|tomorrow|yesterday|morning|evening|night|day|week|month|year|hour|time|now|late|early|always|never|often|soon)\b"),
 ("Going & Coming", "Нух", r"\b(go|goes|went|gone|come|came|coming|leave|left|arrive|return|walk|run|travel|stay)\b"),
 ("Knowing & Saying", "Лъай", r"\b(know|knew|think|understand|say|said|tell|told|speak|ask|answer|word|language|remember|forget|learn|read|write|book)\b"),
 ("Feelings", "РакӀ", r"\b(love|like|happy|sad|afraid|fear|angry|tired|sorry|glad|want|hope|worry|cry|laugh|beautiful)\b"),
 ("Work & Money", "ХӀалтӀи", r"\b(work|job|money|buy|bought|sell|pay|help|make|do|did|busy)\b"),
 ("Questions", "Суалал", r"\?$"),
]
def topic(en):
    for t, tn, rx in TOPICS:
        if re.search(rx, en, re.I): return t, tn
    return "Everyday Sentences", ""
def level(av):
    n = len(av.split())
    return "a1" if n <= 3 else "a2" if n == 4 else "b1" if n == 5 else "b1plus"
KEEP_CARDS = re.compile(r"Family|People|Profession|Numbers|Greet|Days|Pronoun|Grammar", re.I)
def main():
    files = sorted(SRC.glob("*.json")); topics = {}; lv = collections.defaultdict(list); have = set()
    for f in files:
        d = json.loads(f.read_text()); topics.update(d.get("grammarTopics", {}))
        for l in d["lessons"]:
            items = l["items"]
            if not KEEP_CARDS.search(l["title"]):
                items = [i for i in items if not re.match(r"^There (is|are) ", i["en"])]
            for i in items: have.add(i["av"])
            if items: lv[d["level"]].append({k: v for k, v in l.items() if k != "number"} | {"items": items})
    cands = json.load(open(RES / "tatoeba/candidates.json"))
    gem = {x["n"]: x for x in json.load(open(RES / "tatoeba/gemini_en.json"))}
    mine = {}
    for p in sorted((RES / "tatoeba").glob("claude_en_*.tsv")):
        for line in open(p):
            if line.strip(): i, e = line.rstrip("\n").split("\t", 1); mine[int(i)] = e
    groups = collections.defaultdict(list)
    for i, c in enumerate(cands):
        g = gem.get(i)
        if c["en"]: en = c["en"][0]                      # Tatoeba's own English
        elif i in mine: en = mine[i]                     # Claude, from the Russian
        elif g and g.get("ok") and g.get("en"): en = g["en"]  # Gemini, from the Russian
        else: continue
        av = re.sub(r"(?<=[А-Яа-яЁё])[Il1ӏ]|[Il1ӏ](?=[А-Яа-яЁё])", "Ӏ", c["av"]).strip()
        if av in have or not re.search(r"[.!?]$", av): continue
        have.add(av)
        t, tn = topic(en); groups[(level(av), t, tn)].append({"av": av, "en": en, "src": f"tatoeba:{c['id']}"})
    for (L, t, tn), items in sorted(groups.items()):
        lv[L].append({"title": t, "titleNative": tn, "items": items})
    for f in files: shutil.move(str(f), RES / "src-before-2026-12" / f.name)
    for L, lessons in lv.items():
        out = []
        for l in lessons:
            its = l["items"]; parts = [its[k:k + 4] for k in range(0, len(its), 4)]
            if len(parts) > 1 and len(parts[-1]) < 4: last = parts.pop(); parts[-1] += last
            for n, p in enumerate(parts, 1):
                sfx = f" {n}" if len(parts) > 1 else ""
                base = re.sub(r"\s+\d+$", "", l["title"])
                e = {"title": base + sfx, "titleNative": re.sub(r"\s+\d+$", "", l.get("titleNative", "")) + (sfx if l.get("titleNative") else ""), "items": p}
                if l.get("topicId"): e["topicId"] = l["topicId"]
                out.append(e)
        doc = {"level": L, "lessons": [{"number": n, **e} for n, e in enumerate(out, 1)]}
        doc["grammarTopics"] = {k: v for k, v in topics.items() if any(e.get("topicId") == k for e in out)}
        (SRC / f"{L}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
        print(L, len(out), "lessons", sum(len(e["items"]) for e in out), "sentences")
if __name__ == "__main__": main()
