#!/usr/bin/env python3
"""Add one authored batch file (data/chechen-research/authored/<file>.json:
[{level,title,titleNative,items:[[ce,en],...]}]) to the level files, skipping
sentences already in the course, then merge short lessons and renumber."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import modernize_2026_12 as M
ROOT = Path(__file__).resolve().parents[2]
new = json.load(open(ROOT / "data/chechen-research/authored" / sys.argv[1]))
have = set()
for lv in M.LEVELS:
    for l in json.loads((ROOT / f"data/chechen-src/{lv}.json").read_text())["lessons"]:
        have |= {it["ce"] for it in l.get("items", [])}
for lv in M.LEVELS:
    p = ROOT / f"data/chechen-src/{lv}.json"; d = json.loads(p.read_text(encoding="utf-8"))
    reg = [l for l in d["lessons"] if "items" in l]; rd = [l for l in d["lessons"] if "items" not in l]
    for l in new:
        its = [{"ce": c, "en": e} for c, e in l["items"] if c not in have]
        if l["level"] == lv and its:
            reg.append({"title": l["title"], "titleNative": l["titleNative"], "authored": "2026-12", "items": its})
    d["lessons"] = reg + rd
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
M.merge_short()
