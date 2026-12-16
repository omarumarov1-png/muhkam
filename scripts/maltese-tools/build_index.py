"""Build mt_forms.json (every surface form in the Maltese Wiktionary dump -> [lemma, pos, tags]) and mt_lemmas.json (lemma -> glosses).
Usage: python3 build_index.py kaikki.org-dictionary-Maltese.jsonl <outdir>"""
import json, sys, collections, re
src, outdir = sys.argv[1], sys.argv[2]
forms = collections.defaultdict(list); lemmas = collections.defaultdict(list)
OK = re.compile(r"^[A-Za-zĊĠĦŻċġħżÀÈÌÒÙàèìòù'’-]+$")
for line in open(src, encoding="utf-8"):
    e = json.loads(line); w = e.get("word", ""); p = e.get("pos")
    if p == "character" or not OK.match(w.replace(" ", "").replace(",", "")): continue
    gl = [g for s in e.get("senses", []) for g in (s.get("glosses") or [])]
    tags = [t for s in e.get("senses", []) for t in (s.get("tags") or [])]
    lemmas[w].append({"pos": p, "glosses": gl[:6], "formOf": [x.get("word") for s in e.get("senses", []) for x in (s.get("form_of") or [])][:3]})
    if " " in w: continue  # multi-word entry: kept in lemmas only; mtlib treats its words as attested
    forms[w.lower()].append([w, p, ["lemma"] + tags[:3]])
    for f in e.get("forms") or []:
        for part in f.get("form", "").split(" / "):
            part = part.strip()
            if part and OK.match(part): forms[part.lower()].append([w, p, f.get("tags", [])[:4]])
json.dump(forms, open(outdir + "/mt_forms.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump(lemmas, open(outdir + "/mt_lemmas.json", "w", encoding="utf-8"), ensure_ascii=False)
print("surface forms:", len(forms), "lemmas:", len(lemmas))
