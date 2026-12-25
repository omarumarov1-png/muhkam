"""Compact Italian lesson text (scripts/italian-tools/text/<level>*.txt) -> data/italian-src/<level>.json, with checks.

  %T id | Title | pattern | explanation | fact      grammar topic, followed by "A: it = en" dialogue lines
  ## Title | Titolo | topicId                       lesson, followed by exactly 4 "it = en" lines
  %R Title | Titolo | context                       reading, followed by "it = en" lines and "? q | *right | w | w | w"

  python3 compile.py            checks and writes every level that has text; exits 1 on any problem
"""
import glob, json, os, random, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "data", "italian-src")
IDX = json.load(open(os.environ.get("IT_INDEX", os.path.join(HERE, "index.json")), encoding="utf-8"))
W, V, G = set(IDX["words"]), set(IDX["verbs"]), IDX["gender"]
ALLOW = set(open(os.path.join(HERE, "allow.txt"), encoding="utf-8").read().split()) if os.path.exists(os.path.join(HERE, "allow.txt")) else set()
LEVELS = ["a1", "a2", "b1", "b1plus", "b2", "b2plus", "c1", "c2"]
ELI = {"l","un","dell","all","dall","nell","sull","coll","d","c","m","t","s","v","n","gl","quell","quest","bell","sant","com","dov","cos","qual","nient","mezz","quand","ognun","anch","senz","buon","nessun","ciascun","alcun","tutt","quant","cent","trent","sott","grand","pover","po","mo","be","va","fa","sta","da","di","to","ven","diciott","vent","quarant","cinquant","sessant","settant","ottant","novant","quattr","ch"}
CL = ["mi","ti","si","ci","vi","lo","la","li","le","ne","gli"]
COMBO = [a + b for a in ("me","te","se","ce","ve","glie") for b in ("lo","la","li","le","ne")] + ["cisi", "visi"]
def known(w):
    if w in W or w in ALLOW or w.isdigit(): return True
    for c in sorted(COMBO + CL, key=len, reverse=True):
        if w.endswith(c) and len(w) > len(c) + 1:
            b = w[:-len(c)]
            if b in V or b + "e" in V or b + "re" in V or b in ("da","di","fa","sta","va"): return True
            if len(c) > 1 and b.endswith(c[0]) and b[:-1] in ("da","di","fa","sta","va"): return True   # dammi, dillo, fallo
    return False
def toks(s): return re.findall(r"[a-zàèéìíòóùúîê]+'?|\d+", s.lower().replace("’", "'"))
def raw(s): return re.findall(r"[A-Za-zÀ-ÿ]+'?|\d+", s.replace("’", "'"))
def unknown(s):
    out = []
    for r in raw(s):
        l = r.lower()
        if l.endswith("'"):
            if l[:-1] in ELI or l[:-1] in W or l[:-1] in ALLOW: continue
            out.append(r); continue
        if known(l) or r in NAMES: continue
        out.append(r)
    return out
NAMES = set(open(os.path.join(HERE, "names.txt"), encoding="utf-8").read().split()) if os.path.exists(os.path.join(HERE, "names.txt")) else set()
LOLIKE = re.compile(r"^(s[bcdfghlmnpqrtvz]|z|gn|ps|pn|x|y|i[aeou])"); VOW = re.compile(r"^h?[aeiouàèéìòù]")
def articles(s):
    p = []; t = toks(s)
    for a, b in zip(t, t[1:]):
        if not b[0].isalpha() or b in ("e", "o", "a", "ed"): continue
        if a == "uno" and b in ("resta","prezioso","di","ci","che","dei","degli","delle","dopo","non","si","alla","per","solo","poi","ha","è","era","dice","alla"): continue
        if a == "dai" and b in ("un","una","uno","non","ragazzi","retta") or (a == "al" and b == "di"): continue
        if a == "quello" and b in ("blu","rosso","giallo","verde","nero","bianco","grigio","rosa"): continue
        if a in ("il","un","del","al","dal","nel","sul","quel","bel","i","dei","ai","dai","nei","sui","quei") and LOLIKE.match(b) and not (a in ("un",) and VOW.match(b)): p.append(f"{a} {b}")
        elif a in ("il","del","al","dal","nel","sul","quel","i","dei","ai","dai","nei","sui","quei") and VOW.match(b): p.append(f"{a} {b}")
        elif a in ("lo","uno","dello","allo","dallo","nello","sullo","quello") and b in G and (b not in V or a in ("uno","dello","dallo","nello","sullo")) and not VOW.match(b) and not LOLIKE.match(b): p.append(f"{a} {b}")
        elif a in ("gli","degli","agli","negli","dagli","sugli","quegli") and b in G and b not in V and not (LOLIKE.match(b) or VOW.match(b)): p.append(f"{a} {b}")
        elif a in ("una","della","alla","dalla","nella","sulla","quella") and VOW.match(b) and b in G and not re.match("i[aeou]", b): p.append(f"{a} {b}")
        g = G.get(b)
        if g in ("m", "f") and b not in GOK:
            if g == "f" and a in ("il","un","del","al","dal","nel","sul","uno","questo","quel"): p.append(f"gender {a} {b}")
            if g == "m" and a == "la" and b not in V: p.append(f"gender {a} {b}")
            if g == "m" and a in ("una","della","alla","dalla","nella","sulla","questa","quella","un'"): p.append(f"gender {a} {b}")
    return p
GOK = set("meno più po' altro".split()) | (set(open(os.path.join(HERE, "gender_ok.txt"), encoding="utf-8").read().split()) if os.path.exists(os.path.join(HERE, "gender_ok.txt")) else set())
BADACC = re.compile(r"\b(perchè|poichè|affinchè|benchè|finchè|sicchè|nè|sè|ventitrè|qual'è|pò|fà|stà|sà|quì|quà|E'|un pò|perche|piu|cosi|gia|puo|citta|e'|sù)(?![\wà-ù'])", re.I)
UNA = re.compile(r"\b(un'(?=[a-zàèéìòù]+))([a-zàèéìòù]+)", re.I)
def main():
    prob, seen, total = [], {}, 0
    for lv in LEVELS:
        files = sorted(glob.glob(os.path.join(HERE, "text", lv + "-*.txt")))
        if not files: continue
        les, reads, topics, cur, used = [], [], {}, None, set()
        for f in files:
            for ln, line in enumerate(open(f, encoding="utf-8"), 1):
                line = line.rstrip("\n").strip(); at = f"{os.path.basename(f)}:{ln}"
                if not line: continue
                if line.startswith("%T "):
                    x = [y.strip() for y in line[3:].split(" | ")]
                    if len(x) != 5: prob.append(f"{at}: topic has {len(x)} parts"); x = (x + [""] * 5)[:5]
                    cur = {"title": x[1], "pattern": x[2], "explanation": x[3], "fact": x[4], "dialogue": []}; topics[f"{lv}-{x[0]}"] = cur; continue
                if line.startswith("## "):
                    x = [y.strip() for y in line[3:].split(" | ")]
                    cur = {"title": x[0], "titleNative": x[1] if len(x) > 1 else "", "items": []}
                    if len(x) > 2: cur["topicId"] = f"{lv}-{x[2]}"; used.add(f"{lv}-{x[2]}")
                    if unknown(cur["titleNative"]): prob.append(f"{at}: title unknown {unknown(cur['titleNative'])}")
                    les.append(cur); continue
                if line.startswith("%R "):
                    x = [y.strip() for y in line[3:].split(" | ")]
                    cur = {"title": x[0], "titleNative": x[1], "context": x[2], "paragraphs": [], "questions": []}
                    if unknown(x[1]): prob.append(f"{at}: title unknown {unknown(x[1])}")
                    reads.append(cur); continue
                if line.startswith("? "):
                    x = [y.strip() for y in line[2:].split(" | ")]
                    o = x[1:]; r = [y for y in o if y.startswith("*")]
                    if len(o) != 4 or len(r) != 1 or len(set(o)) != 4: prob.append(f"{at}: bad question"); continue
                    o2 = [y.lstrip("*") for y in o]; random.Random(x[0]).shuffle(o2)
                    cur["questions"].append({"question": x[0], "options": o2, "answerIndex": o2.index(r[0][1:])}); continue
                sp = None; m = re.match(r"^([A-Z]): (.*)$", line)
                if m and "dialogue" in cur: sp, line = m[1], m[2]
                if line.count(" = ") != 1: prob.append(f"{at}: needs one ' = '"); continue
                it, en = [y.strip() for y in line.split(" = ")]
                u = unknown(it)
                if u: prob.append(f"{at}: unknown {u} in «{it}»")
                for a in articles(it): prob.append(f"{at}: article «{a}» in «{it}»")
                for m2 in UNA.finditer(it):
                    if G.get(m2[2].lower()) == "m": prob.append(f"{at}: un' + masculine in «{it}»")
                if BADACC.search(it): prob.append(f"{at}: accent {BADACC.search(it)[0]} in «{it}»")
                if it[-1] not in ".?!…»\"" or en[-1] not in ".?!…'\"": prob.append(f"{at}: end punctuation «{it}» / «{en}»")
                if (it[-1] == "?") != (en[-1] == "?"): prob.append(f"{at}: question mark mismatch «{it}» / «{en}»")
                if sp: cur["dialogue"].append({"sp": sp, "native": it, "en": en}); continue
                if it in seen and "items" in cur: prob.append(f"{at}: duplicate of {seen[it]} «{it}»")
                seen.setdefault(it, at); total += 1
                (cur["items"] if "items" in cur else cur["paragraphs"]).append({"it": it, "en": en})
        for i, l in enumerate(les, 1):
            l["number"] = i
            if len(l["items"]) != 4: prob.append(f"{lv} L{i} {l['title']}: {len(l['items'])} items")
            if len({x['en'] for x in l['items']}) != 4: prob.append(f"{lv} L{i}: repeated English")
        for i, r in enumerate(reads, 101):
            r["number"] = i
            if len(r["paragraphs"]) < 5 or len(r["questions"]) < 3: prob.append(f"{lv} R{i} {r['title']}: {len(r['paragraphs'])} par {len(r['questions'])} q")
        for t, d in topics.items():
            if not d["dialogue"]: prob.append(f"{t}: no dialogue")
            if t not in used: prob.append(f"{t}: topic not linked to a lesson")
        for t in used - set(topics): prob.append(f"{lv}: missing topic {t}")
        tt = collections.Counter(l["title"] for l in les + reads); prob += [f"{lv}: repeated title {k}" for k, v in tt.items() if v > 1]
        print(f"{lv}: {len(les)} lessons, {len(reads)} readings, {len(topics)} topics")
        os.makedirs(SRC, exist_ok=True)
        json.dump({"level": lv, "lessons": les + reads, "grammarTopics": topics}, open(os.path.join(SRC, lv + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(total, "sentences,", len(prob), "problems")
    for p in prob[:int(os.environ.get("MAXP", "70"))]: print("  " + p)
    sys.exit(1 if prob else 0)
main()
