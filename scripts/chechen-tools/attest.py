#!/usr/bin/env python3
"""Strict attestation check for hand-written Chechen sentences.

Every word form must occur in an independent source: Wiktionary (kaikki.org
dump: headwords + inflection tables), the Leipzig Chechen corpora
(Wikipedia 2016/2021, community 2017), Tatoeba, or the course's own
non-machine-translated sources. The 281 "Glossika-style" sentences are
machine translations and are NOT used as evidence.

Usage: attest.py <file.json with [{ce,en}] or a .txt of lines>   -> prints unattested words
       noun classes: cls(word) from Wiktionary head templates
"""
import json, re, sys, glob, os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEIPZIG = os.environ.get("LEIPZIG", "")


def norm(w):
    w = re.sub(r"[I1l]", "ӏ", w)  # palochka lookalikes
    w = w.replace("Ӏ", "ӏ").lower().replace("ё", "е")
    return w.strip(".,!?;:«»\"“”()—–-…'’")


def toks(s):
    return [norm(t) for t in re.split(r"[\s,.!?;:«»\"“”()—–…]+", s) if norm(t)]


def build():
    freq = Counter()
    cls = {}
    for l in open(os.path.join(ROOT, "data/chechen-research/kaikki-che.jsonl")):
        d = json.loads(l)
        for t in toks(d.get("word", "")):
            freq[t] += 3
        for f in d.get("forms", []):
            for t in toks(f.get("form", "")):
                freq[t] += 3
        for s in d.get("senses", []):
            for e in s.get("examples", []):
                for t in toks(e.get("text", "")):
                    freq[t] += 1
        if d.get("pos") == "noun":
            M = {"v": "в", "y": "й", "j": "й", "b": "б", "d": "д"}
            for h in d.get("head_templates", []):
                c = str(h.get("args", {}).get("2", ""))
                if len(c) == 2 and all(ch in M for ch in c):
                    cls.setdefault(norm(d["word"]), (M[c[0]], M[c[1]]))
    for p in glob.glob(os.path.join(LEIPZIG, "*/*-sentences.txt")):
        for line in open(p, encoding="utf-8"):
            for t in toks(line.split("\t", 1)[-1]):
                freq[t] += 1
    for line in open(os.path.join(ROOT, "data/chechen-research/tatoeba/che.tsv")):
        for t in toks(line.split("\t")[2]):
            freq[t] += 1
    for p in glob.glob(os.path.join(ROOT, "data/chechen-research/src-before-2026-12/*.json")):
        if "glossika" in p:
            continue
        for l in json.load(open(p))["lessons"]:
            for it in l.get("items", []) + l.get("paragraphs", []):
                for t in toks(it["ce"]):
                    freq[t] += 1
    return freq, cls


if __name__ == "__main__":
    freq, cls = build()
    src = sys.argv[1]
    if src.endswith(".json"):
        lines = [x["ce"] for x in json.load(open(src))]
    else:
        lines = [l.strip() for l in open(src) if l.strip()]
    bad = 0
    for s in lines:
        miss = [t for t in toks(s) if freq[t] == 0]
        if miss:
            bad += 1
            print("UNATTESTED", miss, "|", s)
    print(f"{len(lines)} sentences, {bad} with unattested words; lexicon {len(freq)} forms, {len(cls)} noun classes")
