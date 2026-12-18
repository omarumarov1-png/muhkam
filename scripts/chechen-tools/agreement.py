#!/usr/bin/env python3
"""Noun-class agreement check for simple Chechen copula sentences.

Chechen nouns belong to classes marked on the copula and on class-prefixed
adjectives: в (men), й (women and some things), б, д.  Copula: ву / ю / бу / ду,
negative вац / яц / бац / дац.  Noun classes come from Wiktionary (kaikki
head templates, e.g. "class yy" = singular й, plural й).

Pattern checked: [possessor] NOUN ... COPULA, where NOUN is the first noun with a
known class and the copula is the sentence's last word. Pronoun subjects
(со, хьо, иза, из, хӀара) are skipped: their class depends on the referent.
"""
import json, pickle, re, sys

COP = {"ву": "в", "ю": "й", "бу": "б", "ду": "д", "вац": "в", "яц": "й", "бац": "б", "дац": "д",
       "вуй": "в", "юй": "й", "буй": "б", "дуй": "д"}
ADJ = {  # class-prefixed adjectives: stem forms per class
    "доккха": "д", "воккха": "в", "йоккха": "й", "боккха": "б",
    "доца": "д", "йоца": "й", "боца": "б", "воца": "в",
    "деза": "д", "еза": "й", "веза": "в", "беза": "б",
    "довха": "д", "йовха": "й", "бовха": "б", "вовха": "в",
    "деха": "д", "еха": "й", "беха": "б", "веха": "в",
    "дуьзна": "д", "юьзна": "й", "буьзна": "б",
}
PRON = {"со", "хьо", "иза", "из", "хӏара", "уьш", "тхо", "вай", "шу", "хӏорш"}
POSS = {"сан", "хьан", "цуьнан", "тхан", "вайн", "шун", "церан", "шен"}


def norm(w):
    return re.sub(r"[I1l]", "ӏ", w).replace("Ӏ", "ӏ").lower().strip(".,!?;:«»\"")


def check(sentence, cls):
    w = [norm(t) for t in sentence.split() if norm(t)]
    if len(w) < 2 or w[-1] not in COP:
        return None
    if "," in sentence or " амма " in sentence or w[0] in PRON:
        return None
    cop = COP[w[-1]]
    i = 0
    if w[0] in POSS or (w[0].endswith("ан") and w[0][:1] and w[0] not in cls):
        i = 1
    if i >= len(w) - 1 or w[i] not in cls:
        return None
    noun = w[i]
    sg = cls[noun][0]
    issues = []
    if sg != cop:
        issues.append(f"{noun} is class {sg}-, copula {w[-1]}")
    for a in w[i + 1:-1]:
        if a in ADJ and ADJ[a] != sg:
            issues.append(f"adjective {a} should agree with {noun} ({sg}-)")
    return issues or None


if __name__ == "__main__":
    _, cls = pickle.load(open(sys.argv[1], "rb"))
    n = 0
    for path in sys.argv[2:]:
        d = json.load(open(path))
        for l in d["lessons"]:
            for it in l.get("items", []) + l.get("paragraphs", []):
                r = check(it["ce"], cls)
                if r:
                    n += 1
                    print(f"{path.split('/')[-1]} #{l['number']} {it['ce']}  ->  {'; '.join(r)}")
    print(n, "sentences with agreement problems")
