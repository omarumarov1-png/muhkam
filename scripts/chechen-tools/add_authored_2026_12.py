#!/usr/bin/env python3
"""Add the hand-written lessons (data/chechen-research/authored/lessons_2026_12.json)
to the level files. Every word form in them is attested (attest.py) and simple
copula sentences pass the noun-class check (agreement.py). Also fixes the
plural class of бераш (д-, per Wiktionary and Tatoeba "Бераш муха ду?") in kept
sentences, then merges lessons left with < 4 sentences and renumbers."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import modernize_2026_12 as M

ROOT = Path(__file__).resolve().parents[2]
FIX = {"Цуьнан бераш школехь бу.": "Цуьнан бераш школехь ду.", "Хьан бераш школехь буй?": "Хьан бераш школехь дуй?",
       "Хьан бераш муха бу?": "Хьан бераш муха ду?", "Бераш мичахь бу? — Уьш ловзуш бу.": "Бераш мичахь ду? — Уьш ловзуш ду.",
       "Бераш хӀун деш бу?": "Бераш хӀун деш ду?"}
new = json.load(open(ROOT / "data/chechen-research/authored/lessons_2026_12.json"))
for lv in M.LEVELS:
    p = ROOT / f"data/chechen-src/{lv}.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    for l in d["lessons"]:
        for it in l.get("items", []) + l.get("paragraphs", []):
            it["ce"] = FIX.get(it["ce"], it["ce"])
    reg = [l for l in d["lessons"] if "items" in l]
    rd = [l for l in d["lessons"] if "items" not in l]
    for l in new:
        if l["level"] == lv:
            reg.append({"title": l["title"], "titleNative": l["titleNative"], "authored": "2026-12",
                        "items": [{"ce": c, "en": e} for c, e in l["items"]]})
    d["lessons"] = reg + rd
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
M.merge_short()
