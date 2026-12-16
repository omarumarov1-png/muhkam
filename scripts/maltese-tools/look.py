"""Look up Maltese surface forms: python3 look.py word [word...] -> lemma, pos, tags, glosses."""
import sys, mtlib as m
F, L = m.forms(), m.lemmas()
for w in sys.argv[1:]:
    hits = F.get(w.lower(), [])
    print(f"{w} [corpus {m.corpus().get(w.lower(),0)}]: " + ("; ".join(f"{h[0]}({h[1]}) {','.join(h[2])}" for h in hits[:6]) or "— not attested"))
    for lem in dict.fromkeys(h[0] for h in hits[:3]):
        for e in L.get(lem, [])[:2]: print(f"     {lem} [{e['pos']}]: {' / '.join(e['glosses'][:3])}")
