#!/usr/bin/env python3
"""Add example sentences from A. G. Matsiev's Chechen-Russian dictionary (via the
NM-development/nmd-ce-ru-171k-v0 corpus; native Chechen text) to the course.
English by Claude from the dictionary's Russian (matsiev/claude_en_*.tsv).
Grouped by topic into 4-sentence lessons; level by length (<=3 words a2, 4 b1, 5+ b1plus)."""
import json, re, sys, glob, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import modernize_2026_12 as M
ROOT = Path(__file__).resolve().parents[2]; R = ROOT / "data/chechen-research/matsiev"
TOPICS = [
 ("Health", "Могушалла", r"ill|sick|patient|doctor|health|fever|headache|wound|pain|ache|recover|better|eyesight|deaf|blood|medicine|tired"),
 ("Family and People", "Доьзал", r"mother|father|son|daughter|brother|sister|uncle|cousin|child|children|married|wife|husband|family|friend|old man|guest|people|years old|turned"),
 ("Weather and Nature", "Ӏалам", r"rain|snow|wind|sun|moon|frost|weather|cold|warm|hot|forest|tree|river|lake|water|mountain|fish|flower|cat|dog|horse|wolf|fox|snake|bird|swallow|ice|spring|summer|autumn|winter|drizzl"),
 ("Home", "ЦӀа", r"house|home|room|window|door|table|shelf|cupboard|floor|roof|lamp|sofa|suitcase|kitchen|bread|tea|milk|wine|food|cook|tasty|delicious|smell|eat|drink"),
 ("Work and Study", "Болх", r"work|job|factory|business|matter|lesson|pupil|student|teacher|book|letter|paper|read|write|engineer|earn|money|rouble|kopeck|busy|post"),
 ("Time and Road", "Хан", r"today|tomorrow|yesterday|evening|morning|day|week|year|time|late|soon|long ago|hour|road|train|car|bus|village|town|street|far|go|come|arrive"),
 ("Talking", "Къамел", r"say|said|talk|tell|told|word|speak|ask|answer|lie|truth|news|rumour|story|stories|agree|object|think|know|idea|opinion|understand|forget|remember"),
]
# Construction-first: a sentence showing one of the course's grammar patterns goes to a
# "Practice" lesson for that pattern (same structure, new vocabulary), linked by topicId.
CONSTRUCTS = [
 ("Practice: Saying No with ца", "ца", "ce-neg-ca", r"(^| )ца "),
 ("Practice: Don't! (ма + verb)", "ма", "ce-imperative-ma", r"^(цхьа ког а юха )?ма [а-яӀ]+.*!$|^[а-яӀ]+ ма [а-яӀ]+!$|^суна хьо бӀаьрга ма"),
 ("Practice: As If (санна)", "санна", "ce-as-if-sanna", r" санна( |$)"),
 ("Practice: суна / цунна + Feeling", "суна", "b1-dative-experiencer", r"^(суна|хьуна|цунна|тхуна|вайна|шуна|царна) "),
 ("Practice: Your Own (шен)", "шен", "a2-reflexive-possession", r"(^| )шен "),
 ("Practice: How Many? (маса / мел)", "маса", "b1plus-wh-quantity", r"(^| )(маса|мел) "),
 ("Practice: ву / ю / ду", "ву / ю / ду", "a1-copula", r"(^| )(ву|ю|ду|вац|яц|дац)[.?!]?$"),
]
def construct(ce):
    low = ce.lower()
    for t, tn, tid, rx in CONSTRUCTS:
        if re.search(rx, low): return t, tn, tid
    return None
def topic(en):
    for t, tn, rx in TOPICS:
        if re.search(rx, en, re.I): return t, tn
    return "Everyday Phrases", ""
def tidy(ce):
    ce = re.sub(r"\s+", " ", ce).strip().strip(".")
    ce = ce[0].upper() + ce[1:]
    return ce if ce[-1] in "?!" else ce + "."
cands = json.load(open(R / "cands.json"))
have = set()
for lv in M.LEVELS:
    for l in json.loads((ROOT / f"data/chechen-src/{lv}.json").read_text())["lessons"]:
        have |= {it["ce"] for it in l.get("items", [])}
groups = collections.OrderedDict()
for p in sorted(glob.glob(str(R / "claude_en_*.tsv"))):
    for line in open(p):
        if not line.strip(): continue
        i, en = line.rstrip("\n").split("\t", 1); ce = tidy(cands[int(i)][0])
        if ce in have: continue
        have.add(ce); n = len(ce.split())
        L = "a2" if n <= 3 else "b1" if n == 4 else "b1plus"
        k = construct(ce.rstrip(".")) or (*topic(en), None)
        groups.setdefault((L, *k), []).append({"ce": ce, "en": en, "src": "matsiev-dictionary"})
# A construct group too small for one lesson joins the same construct at a neighbouring level.
order = {lv: n for n, lv in enumerate(M.LEVELS)}
for key in [k for k in groups if len(groups[k]) < 4]:
    L, t, tn, tid = key
    near = sorted((k for k in groups if k[1:] == key[1:] and k[0] != L and len(groups[k]) >= 4),
                  key=lambda k: abs(order[k[0]] - order[L]))
    if near: groups[near[0]].extend(groups.pop(key))
for lv in M.LEVELS:
    p = ROOT / f"data/chechen-src/{lv}.json"; d = json.loads(p.read_text(encoding="utf-8"))
    reg = [l for l in d["lessons"] if "items" in l]; rd = [l for l in d["lessons"] if "items" not in l]
    for (L, t, tn, tid), items in groups.items():
        if L != lv: continue
        parts = [items[k:k + 4] for k in range(0, len(items), 4)]
        if len(parts) > 1 and len(parts[-1]) < 4: last = parts.pop(); parts[-1] += last
        for n, part in enumerate(parts, 1):
            s = f" {n}" if len(parts) > 1 else ""
            les = {"title": t + s, "titleNative": (tn + s) if tn else "", "source": "matsiev", "items": part}
            if tid: les["topicId"] = tid
            reg.append(les)
    d["lessons"] = reg + rd
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
M.merge_short()
