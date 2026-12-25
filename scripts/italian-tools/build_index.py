"""Stream the kaikki.org Italian Wiktionary dump (stdin, JSONL) into a compact word index:
   words = every surface form; gender = {noun: "m"/"f"/"mf"}; verbs = forms that can be verbs.
   curl -s https://kaikki.org/dictionary/Italian/kaikki.org-dictionary-Italian.jsonl | python3 -I build_index.py out.json"""
import sys, json
words, verbs, gender = set(), set(), {}
n = 0
for line in sys.stdin:
    try: d = json.loads(line)
    except ValueError: continue
    n += 1
    w = d.get("word", "").lower().replace("’", "'"); pos = d.get("pos")
    if not w or pos in ("character", "romanization"): continue
    forms = [w] + [f.get("form", "").lower().replace("’", "'") for f in d.get("forms", []) if "table-tags" not in f.get("tags", []) and "inflection-template" not in f.get("tags", [])]
    for f in forms:
        for t in f.split():
            words.add(t)
            if pos == "verb": verbs.add(t)
    if pos == "noun":
        tags = set()
        for s in d.get("senses", []): tags |= set(s.get("tags", []))
        g = ("m" if "masculine" in tags else "") + ("f" if "feminine" in tags else "")
        for h in d.get("head_templates", []):
            a = str(h.get("args", {}).get("1", ""))
            if a[:1] in ("m", "f") and a[:1] not in g: g += a[:1]
        if g: gender[w] = "".join(sorted(set(gender.get(w, "") + g)))
json.dump({"n": n, "words": sorted(words), "verbs": sorted(verbs), "gender": gender}, open(sys.argv[1], "w"), ensure_ascii=False)
print(n, "entries", len(words), "forms", len(verbs), "verb forms", len(gender), "nouns with gender")
