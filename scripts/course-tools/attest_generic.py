#!/usr/bin/env python3
"""Word-form attestation for thin-source languages.
attest_generic.py <corpus files/kaikki jsonl ...> -- <sentences file: one sentence per line>
Prints every sentence with tokens that occur in no corpus (MISS) or only once (rare).
kaikki .jsonl files contribute headwords, inflected forms and example sentences."""
import json, re, sys, collections
PAL = str.maketrans({"I": "Ӏ", "l": "Ӏ", "1": "Ӏ", "ӏ": "Ӏ", "|": "Ӏ"})
def norm(s):
    s = re.sub(r"(?<=[А-Яа-яЁёӀ])[Il1|ӏ]|[Il1|ӏ](?=[А-Яа-яЁёӀ])", "Ӏ", s)
    return s.replace("ӏ", "Ӏ").lower()
def toks(s):
    return [t for t in re.split(r"[^\wӀ-]+", norm(s)) if t and not t.isdigit()]
def lexicon(paths):
    f = collections.Counter()
    for p in paths:
        if p.endswith(".jsonl"):
            for l in open(p, encoding="utf-8"):
                d = json.loads(l)
                f.update(toks(d.get("word", "")))
                for x in d.get("forms", []): f.update(toks(x.get("form", "")))
                for s in d.get("senses", []):
                    for e in s.get("examples", []): f.update(toks(e.get("text", "")))
        else:
            for l in open(p, encoding="utf-8", errors="ignore"):
                f.update(toks(l.split("\t")[-1]))
    return f
if __name__ == "__main__":
    a = sys.argv[1:]; i = a.index("--")
    f = lexicon(a[:i])
    for s in open(a[i + 1], encoding="utf-8"):
        s = s.strip()
        if not s: continue
        miss = [t for t in toks(s) if f[t] == 0]; rare = [t for t in toks(s) if f[t] == 1]
        print(("OK   " if not miss else "MISS ") + s + (f"  | miss {miss}" if miss else "") + (f"  | rare {rare}" if rare else ""))
