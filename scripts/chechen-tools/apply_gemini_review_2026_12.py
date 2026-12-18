#!/usr/bin/env python3
"""Apply the 2026-12-19 Gemini review (gemini-3.8-flash) of authored Chechen sentences.
Each change below was accepted only after a corpus check (Leipzig che + Tatoeba):
  - мала 'drink' takes an ergative subject: "Ас шура молу" is attested verbatim.
  - уллехь as a postposition takes the genitive (ламан уллехь, гӀалан уллехь ...).
  - догӀа догӀу 'it rains' is the attested collocation.
  - дуьжу = 'lies down / goes to bed' (Gemini), so the English is corrected.
  - plural 'go': доьлху (attested with plural subjects).
  - кӀирнахь 'in a week' attested.
Rejected Gemini fixes: доу -> дуу, йоу -> юу (corpus: доу 58 / дуу 4, йоу 69 / юу 5).
Dropped as disputed and unresolvable from sources: шот class (Wiktionary д, Gemini й),
"малх бу" sunny (Gemini's малх кхетта бу is not attested)."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
FIX = {
    "Тахана догӀа ду.": "Тахана догӀа догӀу.",
    "Цициг шура молу.": "Цициго шура молу.",
    "Бер шура молу.": "Бера шура молу.",
    "Со хи молу.": "Ас хи молу.",
    "Со шура молу.": "Ас шура молу.",
    "Со чай молу.": "Ас чай молу.",
    "Хьо чай молу.": "Ахь чай молу.",
    "Ӏуьйранна со шура молу.": "Ӏуьйранна ас шура молу.",
    "Сан цӀа маьждиг уллехь ду.": "Сан цӀа маьждиган уллехь ду.",
    "Кхаара дийнахь бераш школе доьду.": "Кхаара дийнахь бераш школе доьлху.",
    "КӀира чохь ворхӀ де ду.": "КӀирнахь ворхӀ де ду.",
}
EN = {"Бер дуьжу.": "The child goes to bed.", "Буса бер дуьжу.": "At night the child goes to bed."}
DROP = {"Селхана шот дара.", "Тахана малх бу.", "Шот дийнахь со цӀахь ву."}
n = 0
for lv in ["a1", "a2", "b1", "b1plus"]:
    p = ROOT / f"data/chechen-src/{lv}.json"; d = json.loads(p.read_text())
    for l in d["lessons"]:
        if "items" not in l: continue
        new = []
        for it in l["items"]:
            if it["ce"] in DROP: n += 1; continue
            if it["ce"] in FIX: it["ce"] = FIX[it["ce"]]; n += 1
            if it["ce"] in EN: it["en"] = EN[it["ce"]]; n += 1
            new.append(it)
        l["items"] = new
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print("changed", n)
