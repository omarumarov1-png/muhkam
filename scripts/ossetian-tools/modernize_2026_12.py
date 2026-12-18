#!/usr/bin/env python3
"""Ossetian, 2026-12 modernisation pass.

1. Drops dictionary-card items that are not real sentences a learner would
   say: "It is your plough", "That is a crypt", "It is my felt cloak" ...
   (the user's rule: whole natural sentences, no word-gloss drills). Kept:
   numbers, days, family, everyday nouns -- useful "This is X" sentences.
2. Re-chunks each run of same-titled lessons into lessons of 4 sentences
   (leftovers join the last part), regular lessons first, readings last,
   as in the model courses.
3. Adds titleNative for every lesson family; every Ossetian word in a
   title is attested in the course sentences, Wiktionary (kaikki) or the
   Leipzig Ossetian Wikipedia corpora -- otherwise the title is left empty.
"""
import json, re, sys, glob, os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data/ossetian-src"
LEVELS = ["a1", "a2", "b1", "b1plus"]
KEEP_POSS = {"Мӕ фырт у.", "Мӕ сиахс у.", "Дӕ уазӕг у.", "Мӕ хъӕу у.", "Мӕ горӕт у.", "Дӕ бӕстӕ у.",
             "Мӕ дзырдуат у.", "Мӕ пиала у.", "Дӕ куыдз у."}
DROP_NOUNS = set("""ад арц бар игӕр марг наз намыс сыкъа фарс фидар ӕнгуыр ӕлыг сауджын галуан гуыдыр
зӕппадз кӕрц ми сойджын фарн фӕлывд цатыр цуан цырт дӕлвӕз бел лӕсӕн моладзан мус старц сычъи фынк
фӕтӕг ӕвзыст саргъ ӕрхуы ностӕ мӕлдзыг уызын теуа гогыз голлаг паддзах сакъадах ӕнус""".split())
TEMPLATE = re.compile(r"^(Уый|Мӕ|Дӕ|Ай|Уыцы) (\S+) у\.$")

TITLES = {
    "Days & Time": "Бонтӕ ӕмӕ рӕстӕг", "Home & Things": "Хӕдзар", "Places & Travel": "Балц",
    "What Happened": "Цы ӕрцыди?", "Likes & Wishes": "Уарзын", "Knowing & Thinking": "Зонын",
    "Food & Drink": "Хӕринаг ӕмӕ нозт", "Nature & Weather": "Ӕрдз ӕмӕ боныхъӕд",
    "School & Languages": "Скъола ӕмӕ ӕвзӕгтӕ", "Commands & Requests": "Табуафси",
    "Greetings & Politeness": "Салам ӕмӕ арфӕ", "Family": "Бинонтӕ", "Everyday Talk": "Ныхас",
    "Colors & Describing": "Хуызтӕ", "Animals": "Цӕрӕгойтӕ", "Body & Health": "Буар",
    "Work & Money": "Куыст ӕмӕ ӕхца", "Can, Must & Need": "Мӕ хъӕуы", "People": "Адӕм",
    "Questions & Answers": "Фарстытӕ", "Feelings": "Зӕрдӕ", "Numbers": "Нымӕцтӕ",
    "Greetings & Wishes": "Арфӕ", "Getting to Know You": "Базонгӕ уӕм", "Love & Family": "Уарзт ӕмӕ бинонтӕ",
    "Plans & the Future": "Райсом", "Everyday Questions": "Фарстытӕ", "Everyday Actions & Habits": "Алы бон",
    "Likes & Everyday Talk": "Ныхас", "Who People Are": "Чи у?", "Requests & Everyday Needs": "Табуафси",
    "Having & Owning Things": "Мӕн ис", "This & That": "Ай ӕмӕ уый", "What Will Happen": "Райсом",
    "More About the Past": "Знон", "Conversations: Making Plans": "Ныхас", "Mixed Practice": "Ныхас",
}


def toks(s):
    return [t for t in re.split(r"[^\wӕӔ-]+", s.lower()) if t]


def lexicon(items):
    words = set()
    for it in items:
        words |= set(toks(it))
    kk = os.environ.get("KAIKKI_OSS")
    if kk:
        for l in open(kk):
            d = json.loads(l)
            words |= set(toks(d.get("word", "")))
            for f in d.get("forms", []):
                words |= set(toks(f.get("form", "")))
    for p in glob.glob(os.path.join(os.environ.get("LEIPZIG", ""), "oss*/*-sentences.txt")):
        for line in open(p, encoding="utf-8"):
            words |= set(toks(line.split("\t", 1)[-1].replace("æ", "ӕ").replace("Æ", "Ӕ")))
    return words


def keep(it):
    m = TEMPLATE.match(it["os"])
    if not m or "src" in it:
        return True
    if m.group(1) in ("Мӕ", "Дӕ"):
        return it["os"] in KEEP_POSS
    return m.group(2) not in DROP_NOUNS


def main():
    docs = {lv: json.loads((SRC / f"{lv}.json").read_text(encoding="utf-8")) for lv in LEVELS}
    all_text = [it["os"] for d in docs.values() for l in d["lessons"] for it in l.get("items", []) + l.get("paragraphs", [])]
    lex = lexicon(all_text)
    dropped = 0
    unattested = set()
    for lv, d in docs.items():
        reg, rd = [], []
        fam = []  # [(base title, titleNative, topicId, items)]
        for l in d["lessons"]:
            if "items" not in l:
                rd.append(l)
                continue
            items = [it for it in l["items"] if keep(it)]
            dropped += len(l["items"]) - len(items)
            base = re.sub(r"\s+\d+$", "", l["title"])
            if fam and fam[-1][0] == base and fam[-1][2] == l.get("topicId"):
                fam[-1][3].extend(items)
            else:
                fam.append([base, l.get("titleNative"), l.get("topicId"), items])
        for base, tnat, topic, items in fam:
            if not items:
                continue
            if not tnat:
                tnat = TITLES.get(base.replace("Grammar: ", ""), "")
                if tnat and not all(t in lex for t in toks(tnat)):
                    unattested.add(tnat)
                    tnat = ""
            parts = [items[i:i + 4] for i in range(0, len(items), 4)]
            if len(parts) > 1 and len(parts[-1]) < 4:
                parts[-2].extend(parts.pop())
            for n, part in enumerate(parts, 1):
                sfx = f" {n}" if len(parts) > 1 else ""
                les = {"title": base + sfx, "items": part}
                if tnat:
                    les["titleNative"] = tnat + sfx
                if topic:
                    les["topicId"] = topic
                reg.append(les)
        for r in rd:
            base = re.sub(r"\s+\d+$", "", r["title"]).replace("Reading: ", "")
            if not r.get("titleNative") and TITLES.get(base) and TITLES[base] not in unattested:
                r["titleNative"] = TITLES[base]
        out = []
        for n, l in enumerate(reg + rd, 1):
            l.pop("number", None)
            out.append({"number": n, **l})
        d["lessons"] = out
        (SRC / f"{lv}.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(lv, len(reg), "lessons +", len(rd), "readings")
    print("dropped", dropped, "| titles not attested (left empty):", sorted(unattested))


if __name__ == "__main__":
    main()
