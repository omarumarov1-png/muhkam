#!/usr/bin/env python3
"""Pronoun + verb drills from the Wiktionary (kaikki) conjugation tables of
кӀуэн 'go', жэн 'run', лъэн 'jump'. Only 1sg/2sg/3sg/1pl/2pl cells are used (the
tables' 3pl cells are malformed). Wiktionary future cells are the -ну form; the
finite predicate adds -щ (cf. Wiktionary's own example 'къыхьынущ').
Latin lookalikes (a, y) in the tables are normalised to Cyrillic."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
PRON = [("Сэ", "I", "singular", 0), ("Уэ", "You", "singular", 1), ("Ар", "He", "singular", 2),
        ("Дэ", "We", "plural", 0), ("Фэ", "You (pl.)", "plural", 1)]
VERBS = {"кӏуэн": ("go", "went", "КӀуэн"), "жэн": ("run", "ran", "Жэн"), "лъэн": ("jump", "jumped", "Лъэн")}
TENSES = [("present", "affirmative", "Present"), ("past", "affirmative", "Past"),
          ("present", "negative", "Negative Present"), ("past", "negative", "Negative Past"), ("future", "affirmative", "Future")]
tables = {}
for line in open(sys.argv[1]):
    d = json.loads(line)
    if d["word"] in VERBS:
        tables[d["word"]] = [(f["form"].replace("a", "а").replace("y", "у"), set(f["tags"])) for f in d["forms"]]
def en(v, tense, pol, subj):
    base, past, _ = VERBS[v]; be = {"I": "am", "He": "is"}.get(subj, "are"); do = "does" if subj == "He" else "do"
    if tense == "present" and pol == "affirmative": return f"{subj} {be} {base}ing." if base != "run" else f"{subj} {be} running."
    if tense == "present": return f"{subj} {do} not {base}."
    if tense == "past" and pol == "affirmative": return f"{subj} {past}."
    if tense == "past": return f"{subj} did not {base}."
    return f"{subj} will {base}."
out = []
for v, (base, _, vn) in VERBS.items():
    for tense, pol, tl in TENSES:
        items = []
        for pr, subj, num, idx in PRON:
            cells = [f for f, t in tables[v] if tense in t and pol in t and num in t and "future" not in t - {tense}]
            cells = [f for f, t in tables[v] if {tense, pol, num} <= t]
            f = cells[idx]
            if tense == "future": f += "щ"
            items.append([f"{pr} {f}.", en(v, tense, pol, subj).replace("runing", "running")])
        out.append({"level": "a1" if tense == "present" and pol == "affirmative" else "a2",
                    "title": f"To {base.capitalize()}: {tl}", "titleNative": vn, "items": items})
p = ROOT / "data/kabardian-research/authored/paradigms_2026_12.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1)); print(len(out))
for l in out: print(l["title"], " | ".join(k for k, _ in l["items"]))
