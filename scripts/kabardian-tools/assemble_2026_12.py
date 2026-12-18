#!/usr/bin/env python3
"""Assemble data/kabardian-src/ from the research files.
- first build (Tatoeba + authored A1), kept as is: src-2026-12-first/
- authored/b_2026_12.json (Gemini-reviewed), wiktionary_2026_12.json (Wiktionary
  examples, native text + Wiktionary English), paradigms_2026_12.json (Wiktionary
  conjugation tables)
- corpus/: anzorq/kbd-ru (HF; human Kabardian-Russian pairs from school textbooks
  and dictionaries), English by Claude from the Russian (claude_en_*.tsv)."""
import json, re, glob, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; R = ROOT / "data/kabardian-research"; OUT = ROOT / "data/kabardian-src"
TOPICS = [
 ("Family", "Унагъуэ", r"mother|father|\bmum\b|\bdad\b|grand|brother|sister|family|daughter-in-law|son\b|surname|name is|neighbour"),
 ("School and Study", "Еджэныр", r"school|study|studied|pupil|lesson|teacher|poem|book|read|write|wrote|library|language|maths|excursion"),
 ("Animals and Birds", "ПсэущхьэхэмрэКъуалэбзухэмрэ", r"fox|wolf|bear|goat|calf|lamb|horse|dog|kitten|cat\b|bird|eagle|owl|woodpecker|cuckoo|swallow|starling|magpie|jackdaw|crane|lark|bee|chick|herd"),
 ("Nature and Weather", "Дунейр", r"rain|snow|sun|sky|cloud|wind|thunder|weather|river|spring\b|stream|forest|tree|lake|fog|winter|autumn|summer|blossom|leaves|seed"),
 ("Home and Garden", "Унэмрэ хадэмрэ", r"house|home|garden|door|gate|apple|table|kitchen|paint|umbrella|comb|saddle|hammer|knife|axe|tongs"),
 ("Work and Village", "Лэжьыгъэ", r"work|worker|factory|tractor|plough|field|farm|blacksmith|shop|village|town|road|street|driver|doctor|artist|machine|elevator"),
 ("Places", "ЩӀыпӀэхэр", r"Istanbul|Ankara|Nalchik|Baksan|Maykop|Moscow|Berlin|India|Stalingrad"),
]
# Construction-first ("Practice" lessons linked to grammar topics by topicId).
CONSTRUCTS = [
 ("Practice: Saying No (-къым)", "-къым", "kbd-negation", r"къым[.!?]?$|къым\b"),
 ("Practice: Questions", "Сыт? Хэт? Дапщэ?", "kbd-questions", r"\?"),
 ("Practice: If… (-мэ)", "-мэ", "kbd-conditional", r"[а-яӀ]{2,}мэ\b"),
 ("Practice: Want & Must (хуейщ)", "хуейщ", "kbd-want", r"хуей"),
 ("Practice: What Will Happen (-нщ / -нущ)", "-нщ / -нущ", "kbd-future", r"(нущ|нщ|нухэщ)[.!]?$"),
 ("Practice: What Happened (-щ)", "-ащ", "kbd-past", r"(ащ|ахэщ)[.!]?$"),
]
# The English must show the same construction, so a free translation never lands in the wrong drill.
EN_CHECK = {"kbd-negation": r"n't|\bnot\b|\bno\b|never|nobody|nothing|none|no one",
            "kbd-conditional": r"\bif\b|would", "kbd-want": r"must|need|want|should|have to|supposed",
            "kbd-future": r"\bwill\b|'ll\b|shall|going to", "kbd-past": r".", "kbd-questions": r"\?"}
def construct(k, en):
    low = k.replace("I", "Ӏ").replace("l", "Ӏ").replace("ӏ", "Ӏ").lower().strip()
    for t, tn, tid, rx in CONSTRUCTS:
        if re.search(rx, low) and re.search(EN_CHECK[tid], en.lower()): return t, tn, tid
    return None
def topic(en):
    for t, tn, rx in TOPICS:
        if re.search(rx, en, re.I): return t, tn
    return "Everyday Sentences", ""
TN_FIX = {"ПсэущхьэхэмрэКъуалэбзухэмрэ": ""}
def chunk(title, tn, items, out, tid=None):
    parts = [items[k:k + 4] for k in range(0, len(items), 4)]
    if len(parts) > 1 and len(parts[-1]) < 4: last = parts.pop(); parts[-1] += last
    tn = TN_FIX.get(tn, tn)
    for n, p in enumerate(parts, 1):
        s = f" {n}" if len(parts) > 1 else ""
        les = {"title": title + s, "titleNative": (tn + s) if tn else "", "items": p}
        if tid: les["topicId"] = tid
        out.append(les)
def norm(s): return re.sub(r"[.!?\s]+$", "", s.replace("I", "Ӏ").replace("l", "Ӏ").replace("ӏ", "Ӏ")).lower()
def main():
    lv = collections.defaultdict(list); have = set()
    for f in sorted((R / "src-2026-12-first").glob("*.json")):
        d = json.load(open(f))
        for l in d["lessons"]:
            lv[d["level"]].append({k: v for k, v in l.items() if k != "number"})
            have |= {norm(i["kbd"]) for i in l["items"]}
    for f, src in [("b_2026_12.json", "authored-2026-12"), ("wiktionary_2026_12.json", "wiktionary"), ("paradigms_2026_12.json", "wiktionary-paradigm")]:
        for l in json.load(open(R / "authored" / f)):
            its = [{"kbd": a, "en": b, "src": src} for a, b in l["items"] if norm(a) not in have]
            have |= {norm(i["kbd"]) for i in its}
            if its: lv[l["level"]].append({"title": l["title"], "titleNative": l["titleNative"], "items": its})
    rows = json.load(open(R / "corpus/kbdru_short.json")); groups = collections.OrderedDict()
    for p in sorted(glob.glob(str(R / "corpus/claude_en_*.tsv"))):
        for line in open(p):
            if not line.strip(): continue
            i, e = line.rstrip("\n").split("\t", 1); k = rows[int(i)][0].strip()
            k = k.replace("I", "Ӏ") if re.search(r"[А-Яа-яЁё]I|I[А-Яа-яЁё]|^I", k) else k
            if norm(k) in have: continue
            have.add(norm(k)); n = len(k.split())
            L = "a2" if n <= 3 else "b1" if n == 4 else "b1plus"
            key = construct(k, e) or (*topic(e), None)
            groups.setdefault((L, *key), []).append({"kbd": k, "en": e, "src": "kbd-ru-corpus"})
    order = {"a2": 0, "b1": 1, "b1plus": 2}
    for key in [k for k in groups if len(groups[k]) < 4]:
        near = sorted((k for k in groups if k[1:] == key[1:] and k[0] != key[0] and len(groups[k]) >= 4), key=lambda k: abs(order[k[0]] - order[key[0]]))
        if near: groups[near[0]].extend(groups.pop(key))
    for (L, t, tn, tid), items in groups.items(): chunk(t, tn, items, lv[L], tid)
    for f in OUT.glob("*.json"): f.unlink()
    for L in ["a1", "a2", "b1", "b1plus"]:
        ls = lv[L]
        doc = {"level": L, "lessons": [{"number": n, **l} for n, l in enumerate(ls, 1)]}
        if L == "a2" and (R / "authored/grammar_2026_12.json").exists():
            doc["grammarTopics"] = json.load(open(R / "authored/grammar_2026_12.json"))
        (OUT / f"{L}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
        print(L, len(ls), sum(len(l["items"]) for l in ls))
main()
