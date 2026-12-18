#!/usr/bin/env python3
"""Assemble data/kumyk-src/ from the research files.
a1/a2: Tatoeba + authored lessons (authored/*.json, Gemini-reviewed where noted).
b1/b1plus: real sentences from Kumyk texts (Kumyk Wikipedia incubator, Yoldash
newspaper) -- corpus/cands.json, English by Claude in corpus/claude_en_*.tsv --
grouped by topic, plus the Tatoeba proverbs."""
import json, re, glob, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; R = ROOT / "data/kumyk-research"; OUT = ROOT / "data/kumyk-src"
TOPICS = [
 ("Language & Culture", "Тил ва маданият", r"language|Kumyk|tongue|poem|song|melod|music|theatre|play|book|newspaper|letter|write|read|culture|singer|writer|poet"),
 ("Family & People", "Агьлю", r"mother|father|son|daughter|brother|sister|family|child|parent|wife|husband|relative|grand|people|person|friend"),
 ("Village & City", "Юрт ва шагьар", r"village|city|street|road|house|home|market|shop|school|hospital|building|café|centre|club"),
 ("Nature & Seasons", "Табиат", r"weather|cold|warm|winter|spring|summer|snow|rain|sea|mountain|horse|dog|sparrow|grape|field|barley|land|nature|tree"),
 ("Work & Life", "Иш ва яшав", r"work|job|farm|harvest|duty|money|buy|sell|help|time|life|live"),
 ("History", "Тарих", r"histor|war|army|battle|ancient|century|king|medal|order|hero|soldier"),
]
# Construction-first ("Practice" lessons, linked to grammar topics by topicId):
# a corpus sentence showing one of these patterns practises it with new vocabulary.
CONSTRUCTS = [
 ("Practice: If… (-са / -се)", "-са / -се", "kum-conditional", r"\b(?!(?:пьеса|муса|алгъаса|иса)\b)\w+(са|се|сам|сем|санг|сенг|сакъ|сек|сагъыз|сегиз)\b"),
 ("Practice: Must & Need (тарыкъ / герек)", "тарыкъ / герек", "kum-necessity", r"\b(тарыкъ|герек|борчлубуз|борчлу)\b|\w(ма|ме)гъа тюш|ярамай"),
 ("Practice: Questions (-мы / -ми)", "-мы / -ми", "kum-questions", r"\?"),
 ("Practice: May It Be! (-сын / -син)", "-сын / -син", "kum-wish", r"\w(сын|син|сун|сюн)[!.]?$|\bболсун\b"),
 ("Practice: Saying No (-ма / -ме, ёкъ, тюгюл)", "ёкъ / тюгюл", "kum-negation", r"\w(май|мей|магъан|меген|мас|мес|майлар|мейлер|майгъан|мейген)\b|\b(ёкъ|тюгюл)\b"),
 ("Practice: What Happened (-гъан / -ген)", "-гъан / -ген", "kum-past", r"\w(гъан|ген|къан|кен)(\s+эди)?[.!»]?$"),
]
def construct(s):
    low = s.lower()
    for t, tn, tid, rx in CONSTRUCTS:
        if re.search(rx, low): return t, tn, tid
    return None
def tidy(s):
    return re.sub(r"\s+", " ", s.replace("\xad", "")).strip().rstrip("»").strip()
def topic(en):
    for t, tn, rx in TOPICS:
        if re.search(rx, en, re.I): return t, tn
    return "Everyday Sentences", ""
def chunk(title, tn, items, out, tid=None):
    parts = [items[k:k + 4] for k in range(0, len(items), 4)]
    if len(parts) > 1 and len(parts[-1]) < 4: last = parts.pop(); parts[-1] += last
    for n, p in enumerate(parts, 1):
        s = f" {n}" if len(parts) > 1 else ""
        les = {"title": title + s, "titleNative": (tn + s) if tn else "", "items": p}
        if tid: les["topicId"] = tid
        out.append(les)
def main():
    old = {lv: json.load(open(R / f"src-2026-12-first/{lv}.json")) for lv in ["a1", "a2", "b1"]}
    lv = collections.defaultdict(list)
    for L in ["a1", "a2"]:
        lv[L] += [{k: v for k, v in l.items() if k != "number"} for l in old[L]["lessons"]]
    have = {it["kum"] for L in lv for l in lv[L] for it in l["items"]}
    for f in ["b_2026_12.json", "c_2026_12.json", "d_2026_12.json"]:
        for l in json.load(open(R / "authored" / f)):
            its = [{"kum": a, "en": b, "src": "authored-2026-12"} for a, b in l["items"] if a not in have]
            have |= {i["kum"] for i in its}
            if its: lv[l["level"]].append({"title": l["title"], "titleNative": l["titleNative"], "items": its})
    cands = json.load(open(R / "corpus/cands.json")); en = {}
    for p in sorted(glob.glob(str(R / "corpus/claude_en_*.tsv"))):
        for line in open(p):
            if line.strip(): i, e = line.rstrip("\n").split("\t", 1); en[int(i)] = e
    letters = [i for i in en if 589 <= i <= 638]
    groups = collections.OrderedDict()
    for i in sorted(en):
        if i in letters: continue
        s = tidy(cands[i])
        if s in have: continue
        have.add(s); L = "b1" if len(s.split()) <= 6 else "b1plus"
        k = construct(s) or (*topic(en[i]), None)
        groups.setdefault((L, *k), []).append({"kum": s, "en": en[i], "src": "corpus"})
    chunk("Letters from the Front", "Фронтдан кагъызлар", [{"kum": cands[i].strip(), "en": en[i], "src": "corpus"} for i in sorted(letters)], lv["b1"])
    order = {"b1": 0, "b1plus": 1}
    for key in [k for k in groups if len(groups[k]) < 4]:
        near = [k for k in groups if k[1:] == key[1:] and k[0] != key[0] and len(groups[k]) >= 4]
        if near: groups[near[0]].extend(groups.pop(key))
    for (L, t, tn, tid), items in groups.items(): chunk(t, tn, items, lv[L], tid)
    prov = [l for l in old["b1"]["lessons"] if l["title"].startswith("Proverbs")]
    lv["b1plus"] += [{k: v for k, v in l.items() if k != "number"} for l in prov]
    for f in OUT.glob("*.json"): f.unlink()
    for L, ls in lv.items():
        doc = {"level": L, "lessons": [{"number": n, **l} for n, l in enumerate(ls, 1)]}
        if L == "b1" and (R / "authored/grammar_2026_12.json").exists():
            doc["grammarTopics"] = json.load(open(R / "authored/grammar_2026_12.json"))
        (OUT / f"{L}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
        if 0: (OUT / f"{L}.json").write_text(json.dumps({"level": L, "lessons": [{"number": n, **l} for n, l in enumerate(ls, 1)]}, ensure_ascii=False, indent=2) + "\n")
        print(L, len(ls), sum(len(l["items"]) for l in ls))
main()
