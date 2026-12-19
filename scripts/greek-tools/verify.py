#!/usr/bin/env python3
"""Check every Greek word in an authored level against the Wiktionary (kaikki) forms index,
and flag Latin/Cyrillic lookalike letters inside Greek words. Usage: verify.py a1 [a2 ...]"""
import json, re, sys, unicodedata, importlib.util
from pathlib import Path
IDX = Path(sys.argv[1]) if sys.argv[1].endswith('.json') else None
args = sys.argv[2:] if IDX else sys.argv[1:]
forms = set(json.load(open(IDX or '/Users/omar/.claude/jobs/1504b39d/tmp/greek/forms.json')))
OK_EXTRA = set(json.load(open(Path(__file__).with_name('allow.json')))) if Path(__file__).with_name('allow.json').exists() else set()
bad = {}
for lv in args:
    spec = importlib.util.spec_from_file_location(lv, Path(__file__).with_name(f'{lv}.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    sents = [el for _,_,_,items in m.L for el,_ in items] + [el for r in m.READ for el,_ in r[3]] + [l[1] for t in m.TOPICS.values() for l in t['dialogue']]
    for s in sents:
        if re.search(r'[A-Za-zЀ-ӿ]', s): bad.setdefault('NON-GREEK LETTER', []).append(s)
        for w in re.findall(r"[Ͱ-Ͽἀ-῿']+", unicodedata.normalize('NFC', s)):
            w2 = w.strip("'").lower()
            if w2 and w2 not in forms and w2 not in OK_EXTRA:
                # enclitic rule: a proparoxytone gains a 2nd accent on the last syllable (όνομά μου) — drop it and re-check
                d = unicodedata.normalize('NFD', w2); acc = [i for i,c in enumerate(d) if c == '\u0301']
                if len(acc) == 2 and unicodedata.normalize('NFC', d[:acc[1]] + d[acc[1]+1:]) in forms: continue
                bad.setdefault(w2, []).append(s)
    print(lv, len(sents), 'sentences;', 'lessons', len(m.L), 'readings', len(m.READ))
for w, ss in sorted(bad.items()): print(f'  ? {w}  ← {ss[0]}')
