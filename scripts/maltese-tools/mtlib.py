"""Maltese helpers: tokenizer, dictionary verification, orthography checks.

Dictionary: kaikki.org Maltese Wiktionary dump -> `python3 build_index.py <jsonl> ../mt-dict` (mt_forms.json + mt_lemmas.json).
The dump holds ~80,000 entries including full verb conjugation tables (with negative -x forms) and possessive noun forms.
Content scripts import `author.Course`, which refuses to save unless every Maltese word passes `known()`.

Rules accepted on top of attested surface forms (all regular orthography, never new stems):
  * definite article / preposition+article written with a hyphen (il-, it-, fil-, tal-, mill-, għall-, lill-, bil-, sal-, mal-,
    bħall-, ġol-, dal-, fl-, bl-, l-) on a known word; the article consonant must agree with the word (sun letters
    ċ d n r s t x ż z assimilate: it-triq, ix-xemx; others keep l: il-kelb; before a vowel, għ or h: l-ilma, fl-, bl-)
  * apostrophe clitics x' (what), m' (ma before a vowel/h/għ), b', f' (bi/fi before a vowel), t' (ta before a vowel), on a known word
  * prosthetic i- that the spelling adds before a word-initial double consonant (dictionary rrid -> written irrid)
  * negative -x on an attested verb form (ma nafx), and documented ALLOW entries
"""
import json, os, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
DICT = os.environ.get("MT_DICT", os.path.join(HERE, "..", "mt-dict"))
_F = _L = None
JUNK = {"mt-conj-auto", "no-table-tags", "a-type", "i-type", "u-type"}
def forms():
    global _F
    if _F is None:
        _F = {k: v for k, v in json.load(open(os.path.join(DICT, "mt_forms.json"), encoding="utf-8")).items() if k not in JUNK}
        # words inside attested multi-word entries (jekk jogħġbok, għal kollox ...) are attested surface forms too
        for lem in lemmas():
            if " " in lem:
                for w in re.findall(r"[^\s,.!?]+", lem.lower().replace("’", "'")):
                    _F.setdefault(w, []).append([lem, "phrase-part", []])
    return _F
def lemmas():
    global _L
    if _L is None:
        _L = json.load(open(os.path.join(DICT, "mt_lemmas.json"), encoding="utf-8"))
    return _L

ALLOW = {}
def allow(word, why): ALLOW[word.lower()] = why
NAMES = set()
def names(*ws): NAMES.update(ws)
names("Malta", "Għawdex", "Valletta", "Ewropa", "Londra", "Ruma", "Sqallija", "Italja", "Franza", "Ingilterra", "Afrika",
      "Marija", "Ġorġ", "Pawlu", "Anna", "Mark", "Sara", "Luqa", "Ġużeppi", "Karmen", "Tereża", "Ninu", "Rita", "Toni",
      "Sliema", "Mdina", "Birgu", "Marsaxlokk", "Rabat", "Mosta", "Qawra", "Bormla", "Kemmuna", "Mellieħa", "Żejtun",
      "Ġunju", "Lulju", "Awwissu", "Settembru", "Ottubru", "Novembru", "Diċembru", "Jannar", "Frar", "Marzu", "April", "Mejju",
      "Il-Ħadd", "It-Tnejn", "It-Tlieta", "L-Erbgħa", "Il-Ħamis", "Il-Ġimgħa", "Is-Sibt")

SUN = set("ċdnrstxżz")
ART = {"il", "l"} | {"i" + c for c in SUN}
for p in ("fi", "mi", "ta", "għa", "bi", "li", "sa", "ma", "bħa", "ġo", "da"):
    ART |= {p + c for c in SUN}
BARE = {"l"} | SUN  # l-, t-, s- ... after a word ending in a vowel (wara l-kolazzjon, nifta' t-tieqa)
ART |= {"fil", "fl", "mill", "tal", "għall", "bil", "bl", "lill", "sal", "mal", "bħall", "ġol", "dal"}
APOS = {"x'", "m'", "b'", "f'", "t'"}
VOWELISH = re.compile(r"^(?:[aeiouàèìòù]|għ|h)", re.I)

TOK = re.compile(r"[A-Za-zĊĠĦŻċġħżàèìòùÀÈÌÒÙ'’]+(?:-[A-Za-zĊĠĦŻċġħżàèìòùÀÈÌÒÙ'’]+)*")
def norm(s): return s.replace("’", "'")
def tokens(s):
    out = []
    for t in TOK.findall(norm(s)):
        t = t.lstrip("'")  # a trailing apostrophe is part of the word (nista', ta', nibża')
        if t: out.append(t)
    return out

_C = None
CORPUS_MIN = 5
def corpus():
    """Word frequencies from real Maltese text: Maltese Wikipedia (all articles) + Tatoeba Maltese sentences (weight 5).
    Second attestation source for regular forms Wiktionary does not list (object suffixes: jogħġobni, qalli, inħobbok)."""
    global _C
    if _C is None: _C = json.load(open(os.path.join(DICT, "mt_corpus.json"), encoding="utf-8"))
    return _C
CORPUS_USED = set()
def attested(w):
    lw = w.lower()
    if lw in forms() or lw in ALLOW: return True
    if "-" not in lw and corpus().get(lw, 0) >= CORPUS_MIN:
        CORPUS_USED.add(lw); return True
    return False
def is_verbform(w):
    return any(x[1] == "verb" for x in forms().get(w.lower(), []))

def known(w, problems=None, after_vowel=False):
    lw = w.lower()
    if after_vowel and "-" in lw:
        pre, rest = lw.split("-", 1)
        if pre in BARE and rest:
            if pre in SUN and rest.startswith(pre): return known(rest, problems)
            if pre == "l" and rest[:1] not in SUN: return known(rest, problems)
    if w in NAMES or (w[:1].isupper() and lw.capitalize() in NAMES): return True
    if "-" not in lw and attested(w): return True
    if lw.endswith("'") and attested(lw.rstrip("'")): return True
    if "-" in lw:
        pre, rest = lw.split("-", 1)
        if pre in ART:
            c = pre[-1]
            if c in SUN and not rest.startswith(c):
                if problems is not None: problems.append(f"article {pre}- does not match «{rest}»")
                return False
            if c == "l":
                if rest[:1] in SUN:
                    if problems is not None: problems.append(f"article {pre}- should assimilate before «{rest}»")
                    return False
                if pre in ("il", "fil", "bil") and VOWELISH.match(rest):
                    if problems is not None: problems.append(f"{pre}- before a vowel should be l-/fl-/bl-: «{rest}»")
                    return False
                if pre in ("l", "fl", "bl") and not VOWELISH.match(rest):
                    if problems is not None: problems.append(f"{pre}- before a consonant should be il-/fil-/bil-: «{rest}»")
                    return False
            return known(rest, problems)
        if pre in BARE:
            if problems is not None: problems.append(f"bare {pre}- needs a vowel-final word before it (else i{pre}-): «{lw}»")
            return False
        return lw in forms() or lw in ALLOW or all(known(p, problems) for p in lw.split("-"))
    for a in APOS:
        if lw.startswith(a) and len(lw) > 2: return known(lw[2:], problems)
    # prosthetic i- before an initial consonant cluster (nsajjar -> insajjar, rrid -> irrid); the bare form must be attested
    if len(lw) > 3 and lw[0] == "i" and lw[1] not in "aeiou" and lw[2] not in "aeiou" and attested(lw[1:]): return True
    if lw.endswith("x") and len(lw) > 3 and is_verbform(lw[:-1]): return True
    if lw.endswith("x") and len(lw) > 4 and lw[0] == "i" and lw[1] == lw[2] and is_verbform(lw[1:-1]): return True
    return False

def unknown(s, problems=None):
    out, prev = [], ""
    for w in tokens(s):
        if not known(w, problems, after_vowel=bool(re.search(r"[aeiouàèìòù']$", prev, re.I))): out.append(w)
        prev = w
    return out

MT_LETTERS = set("abċdefġghħijklmnopqrstuvwxżzàèìòù" + "abċdefġghħijklmnopqrstuvwxżzàèìòù".upper())
# Foreign proper names kept in their international spelling, as Maltese texts write them.
FOREIGN = {"Caravaggio", "Schengen"}
NAMES.update(FOREIGN)

def bad_chars(s):
    """Letters outside the Maltese alphabet (c and y only appear in unassimilated loans), decomposed ċ/ġ/ż/ħ, Cyrillic lookalikes."""
    out = []
    if unicodedata.normalize("NFC", s) != s: out.append("not NFC (combining dot?)")
    for w in re.findall(r"[^\W\d_]+", s):
        if w in FOREIGN: continue
        for ch in w:
            if ch not in MT_LETTERS: out.append(f"{w}:{ch!r}")
    return out

# Documented exceptions: standard words missing from Wiktionary and below the corpus floor (count = Maltese Wikipedia hits).
allow("kolazzjon", "breakfast; standard everyday word, Maltese Wikipedia 4x, not in the Wiktionary dump")
allow("idejja", "my hands; 1sg possessive of attested idejn (dual of id), Maltese Wikipedia 3x")
allow("qaltli", "she told me: qalet (attested) + -li 'to me' with the regular vowel drop (cf. corpus-attested qalli 'he told me'); Maltese Wikipedia 2x")
allow("merill", "blue rock thrush, Malta's national bird (Monticola solitarius); Maltese Wikipedia 4x")
allow("ironija", "irony; Maltese Wikipedia 7x, always with the article (l-ironija), so the bare-token count misses it")
FOREIGN.add("Mercer"); NAMES.add("Mercer")  # Ġużè Ellul Mercer, author of Leli ta' Ħaż-Żgħir; Maltese surname with c
allow("serjetà", "seriousness; Maltese Wikipedia 31x as bis-serjetà (seriously), bare form 3x")
allow("ħobżu", "his bread / livelihood; in Maltese Wikipedia's list of bread idioms (Ħobżu maħbuż, Tilef ħobżu)")
allow("jinxtarax", "can't be bought; in the proverb Iż-żmien għażiż u ma jinxtarax (en.wikiquote Maltese proverbs)")
allow("jiddisponi", "disposes; in the proverb Il-bniedem jipproponi u Alla jiddisponi (Maltese Wikipedia)")
allow("tatna", "she gave us; first line of L-Innu Malti, Lil din l-art ħelwa, l-Omm li tatna isimha (Maltese Wikipedia)")
