#!/usr/bin/env python3
"""Grammar-practice lessons for Ossetian (2026-12): native Tatoeba sentences
(candidates.json, contributors with Ossetian as native language) that show one of
the course's grammar topics with NEW vocabulary, grouped one construction per
lesson and linked by topicId. English by Claude (claude_en_practice_2026_12.tsv),
Russian used as a guide. Idempotent: earlier practice lessons are removed first."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; R = ROOT / "data/ossetian-research"; SRC = ROOT / "data/ossetian-src"
CONSTRUCTS = [
 ("Practice: Don't! (ма + verb)", "Ма …!", "os-b1-commands", r"^(ма|мауал) "),
 ("Practice: Must (хъуамӕ)", "хъуамӕ", "b1-hquama-phrases", r"хъуамӕ"),
 ("Practice: Questions", "Цы? Кӕм? Кӕд?", "os-b1-questions", r"\?"),
 ("Practice: Want & Need (фӕнды / хъӕуы)", "фӕнды / хъӕуы", "b1-need-want", r"фӕнды|хъӕуы"),
 ("Practice: I Will (-дзын-)", "-дзын-", "os-b1-future", r"дз(ын|ыст|ӕн)"),
 ("Practice: Saying No (нӕ, ницы, никуы)", "нӕ / ницы", "a2-present-2sg-negation", r"(^| )(нӕ|нӕу|нӕй|ницы|никуы|ничи)( |[.!?]|$)"),
 ("Practice: What Happened (past)", "уыдтӕн · ацыдис", "os-b1-past", r"."),
]
def tidy(s): return re.sub(r"\s+([.,!?])", r"\1", re.sub(r"\s+", " ", s)).strip()
cands = {x["id"]: x for x in json.load(open(R / "candidates.json"))}
groups = {}
for line in open(R / "claude_en_practice_2026_12.tsv"):
    if not line.strip(): continue
    i, en = line.rstrip("\n").split("\t", 1); os_ = tidy(cands[i]["os"])
    for t, tn, tid, rx in CONSTRUCTS:
        if re.search(rx, os_.lower()): break
    L = "b1" if len(os_.split()) <= 5 else "b1plus"
    groups.setdefault((L, t, tn, tid), []).append({"os": os_, "en": en, "src": "tatoeba-native"})
for key in [k for k in groups if len(groups[k]) < 4]:
    near = [k for k in groups if k[1:] == key[1:] and k[0] != key[0] and len(groups[k]) >= 4]
    if near: groups[near[0]].extend(groups.pop(key))
have = set()
for lv in ["a1", "a2", "b1", "b1plus"]:
    for l in json.load(open(SRC / f"{lv}.json"))["lessons"]:
        if l.get("source") != "practice-2026-12": have |= {it["os"] for it in l.get("items", [])}
for lv in ["b1", "b1plus"]:
    p = SRC / f"{lv}.json"; d = json.load(open(p))
    les = [l for l in d["lessons"] if l.get("source") != "practice-2026-12"]
    reg = [l for l in les if "items" in l]; rd = [l for l in les if "items" not in l]
    for (L, t, tn, tid), items in groups.items():
        if L != lv: continue
        items = [it for it in items if it["os"] not in have]
        parts = [items[k:k + 4] for k in range(0, len(items), 4)]
        if len(parts) > 1 and len(parts[-1]) < 4: last = parts.pop(); parts[-1] += last
        for n, part in enumerate(parts, 1):
            s = f" {n}" if len(parts) > 1 else ""
            reg.append({"title": t + s, "titleNative": tn + s, "topicId": tid, "source": "practice-2026-12", "items": part})
    d["lessons"] = [{**l, "number": n} for n, l in enumerate(reg + rd, 1)]
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lv, len(d["lessons"]))
