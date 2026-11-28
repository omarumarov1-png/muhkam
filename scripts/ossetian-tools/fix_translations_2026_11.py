# -*- coding: utf-8 -*-
"""English fixes for mistranslated Ossetian conversation items (review 2026-11-28).
Only the English side changes; the Ossetian text (and its audio) stays.
Run from the repo root, then: python3 scripts/build-ossetian-course.py
"""
import glob, json

FIX = {
    "Уи Австралиайӕ у.": "She is from Australia.",
    "Кинойы арӕх вӕйы.": "He often goes to the movies.",
    "Куыдз рӕййы.": "The dog barks.",
    "Сӕн уарзы.": "He likes wine.",
    "Знон тӕвддӕр уыди.": "It was hotter yesterday.",
    "Ай фаг уыдзӕнис.": "It will be enough.",
    "Цы зӕгъдзыстут?": "What will you say?",
    "Аргътӕ сыстырысты.": "Prices have gone up.",
    "Чи зоны.": "Who knows.",
    "Кӕй тыххӕй у?": "Who is it about?",
}
done = set()
for p in sorted(glob.glob("data/ossetian-src/*.json")):
    raw = open(p, encoding="utf-8").read()
    d = json.loads(raw)
    changed = False
    def walk(o):
        global changed
        if isinstance(o, dict):
            if o.get("os") in FIX and o.get("en") != FIX[o["os"]]:
                o["en"] = FIX[o["os"]]; done.add(o["os"]); return True
            return any([walk(v) for v in o.values()])
        if isinstance(o, list):
            return any([walk(v) for v in o])
        return False
    if walk(d):
        out = json.dumps(d, ensure_ascii=False, indent=2) + ("\n" if raw.endswith("\n") else "")
        open(p, "w", encoding="utf-8").write(out)
print(f"fixed {len(done)} of {len(FIX)}:", sorted(set(FIX) - done) or "all found")
