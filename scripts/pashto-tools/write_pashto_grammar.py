# -*- coding: utf-8 -*-
"""Plain-language grammar topics for the Pashto course.

Pashto sources are thin, so this follows the strictest rule of the project:
every Pashto word used in a topic's pattern, explanation or fact must
already occur in the course's own sentences (checked below; the script
refuses to write otherwise), and each topic's dialogue is the first four
sentences of the lesson that drills it (already voiced). The descriptions
follow standard Pashto grammar (Tegey & Robson, "A Reference Grammar of
Pashto"; Wikipedia "Pashto grammar"), limited to what those lessons show.

Run from the repo root:
  python3 scripts/pashto-tools/write_pashto_grammar.py
  python3 scripts/build-pashto-course.py
"""
import glob, json, re, sys, unicodedata

SRC = "data/pashto-src"

# (home file, id, title, lesson titles (first = dialogue source), pattern, explanation, fact)
TOPICS = [
    ("a1-more-2.json", "ps-a1-present", "I Go, I Read: verb endings",
     ["Daily Actions", "Where Are You Going?"],
     "زه ځم · ته ځې · هغه ځي · موږ ځو",
     "The verb comes at the END of a Pashto sentence, and its ending shows who is doing it: زه ښوونځي ته ځم (I go to school), "
     "ته بازار ته ځې؟ (do you go to the market?), هغوی ښار ته ځي (they go to the city), موږ کور ته ځو (we go home). "
     "The same endings appear on every verb: لولم (I read), خورم (I eat), غواړم (I want).",
     "ته after a place means 'to': کور ته = to the house. On its own at the start of a sentence, ته means 'you'."),
    ("a1-more-4.json", "ps-a1-tobe", "Am, Is, Are", ["Yes and No"],
     "زه ناروغ یم · ته ناروغ یې · دا غر دی · هوا سوړه ده",
     "'To be' comes last too: یم (I am), یې (you are), یو (we are), دي (they are). For he / she / it there are two words: "
     "دی for a masculine word (دا غر دی, this is a mountain) and ده for a feminine one (هوا سوړه ده, the weather is cold).",
     "Every Pashto noun is masculine or feminine, and the describing word often changes to match: هوا سوړه ده but دا لرې دی."),
    ("a1-more-4.json", "ps-a1-questions", "Asking Questions", ["Question Practice"],
     "څه · څوک · چېرته · کله · کوم · څنګه",
     "Question words sit where the answer would go, usually just before the verb: دا چېرته دی؟ (where is this?), ته کله ځې؟ (when do you go?). "
     "The words are څه (what), څوک (who), چېرته (where), کله (when), کوم (which) and څنګه (how). "
     "A yes / no question needs no special word: ته ناروغ یې؟ is 'are you sick?' just by the rising voice and the question mark.",
     "Answer with هو (yes) or نه (no)."),
    ("a1-more-4.json", "ps-a1-negation", "Saying No: نه", ["Yes and No"],
     "نه غواړم · نه ځم · نه دی",
     "Put نه right before the verb: زه مرسته نه غواړم (I do not want help), زه پیسې نه لرم (I do not have money), دا غر نه دی (this is not a mountain). "
     "نه on its own is also the answer 'no'.",
     "In a command, 'don't' is مه instead: مه ځه! (don't go!)."),
    ("a2.json", "ps-a2-was", "Was and Were", ["Grammar: Was and Were", "Yesterday", "More Past Tense"],
     "زه … وم · ته … وې · هغه … و · هغه … وه · موږ … وو",
     "The past of 'to be': وم (I was), وې (you were), وو (we / they were). For he / she / it the word follows the gender again: "
     "و for masculine (زما نیکه ښوونکی و, my grandfather was a teacher) and وه for feminine (زما انا ښوونکې وه, my grandmother was a teacher).",
     "Look at the noun too: ښوونکی (a man teacher) and ښوونکې (a woman teacher) differ only in the last letter."),
    ("a2.json", "ps-a2-going", "Was Going: the ongoing past", ["A Trip (Imperfective Past)"],
     "زه تلم · ته تلې · موږ تلو · هغوی تلل",
     "For an action that was going on in the past, Pashto uses a past verb with the same kind of endings: پرون زه ښار ته تلم (yesterday I was going to the city), "
     "موږ کور ته تلو (we were going home), هغوی ښوونځي ته تلل (they were going to school). "
     "For he / she the ending shows the gender: زما ملګری بازار ته تلۀ (my friend, a man, was going) but زما مور بازار ته تله (my mother was going).",
     "Pashto treats a past action that went on for a while differently from one that was finished; this lesson practises the 'going on' kind."),
    ("a2.json", "ps-a2-future", "Will: به", ["Talking About the Future", "More Future"],
     "زه به ځم · ته به څه کوې؟",
     "To talk about the future, add the small word به to an ordinary present sentence, usually right after the person: "
     "زه به سبا ښوونځي ته ځم (I will go to school tomorrow), موږ به کور ته ځو (we will go home). Nothing else changes.",
     "With نه the order is به … نه + verb: زه به سبا کار نه کوم (I will not work tomorrow)."),
    ("a2.json", "ps-a2-comparison", "Bigger, the Biggest: تر", ["Comparisons", "Review: Comparisons", "The Best"],
     "تر ستا کور لوی · تر ټولو لوی",
     "Pashto has no -er ending. Put تر ('than') before the thing you compare with: زما کور تر ستا کور ډېر لوی دی (my house is much bigger than your house). "
     "For 'the most', compare with everything, تر ټولو: دا کتاب تر ټولو ارزان دی (this book is the cheapest).",
     "ډېر ('much, very') often comes before the describing word to make the comparison stronger."),
    ("a2.json", "ps-a2-possession", "Mine, Yours, Whose: زما، ستا، د", ["Whose Is It?", "My Possessions Review"],
     "زما · ستا · زموږ · د چا",
     "زما means my / mine, ستا your / yours and زموږ our / ours: دا کتاب زما دی (this book is mine), دا کور زموږ دی (this house is ours). "
     "د means 'of' and goes BEFORE the owner: د چا کتاب = whose book (literally 'of whom book').",
     "The owner comes first and the thing owned second, the opposite of English 'the book of …'."),
    ("a2.json", "ps-a2-want", "I Want: غواړم", ["Talking About Wants"],
     "زه … غواړم · ته … غواړې · هغه … غواړي",
     "غواړم means 'I want', and like any verb it comes at the end and changes its ending for the person: "
     "زه یو نوی موټر غواړم (I want a new car), ته څه غواړې؟ (what do you want?), موږ ارزانه جامې غواړو (we want cheap clothes).",
     "یو before a noun means 'a / one': یو نوی موټر = a new car."),
    ("b1.json", "ps-b1-because-but", "Because and But", ["Because", "But", "Review: Because, Opinions, Important"],
     "… ځکه چې … · … اما …",
     "ځکه چې means 'because' and comes before the reason, as in English: زه خوشحاله یم، ځکه چې زما کورنۍ ښه ده (I am happy because my family is good). "
     "اما means 'but': زما کور کوچنی دی، اما ښه دی (my house is small, but it is good).",
     "A comma usually comes before ځکه چې and اما, which helps you see where the second half starts."),
    ("b1.json", "ps-b1-can", "I Can: کولای شم", ["Can (Ability)", "Review: Can and Because", "Review: To See, Can"],
     "کولای شم · کولای شې · کولای شي · کولای شو",
     "'Can' is کولای plus a short verb that carries the person: زه دا کولای شم (I can do this), ته دا کولای شې؟ (can you do this?), "
     "موږ دا کولای شو (we can do this). The thing you can do comes before it: زه دا کار کولای شم (I can do this work).",
     "Notice the endings -م, -ې, -ي, -و again: they are the same person endings as in ځم, ځې, ځي, ځو."),
    ("b1plus.json", "ps-b1p-commands", "Come! Go! Don't!", ["Commands", "More Commands"],
     "راځه! · ځه! · مه ځه!",
     "To tell one person to do something, use the command form: ځه! (go!), راځه! (come!). Add a place before it: کور ته ځه! (go home!), دلته راځه! (come here!). "
     "To say 'don't', put مه in front: مه ځه! (don't go!), دلته مه راځه! (don't come here!).",
     "ځه and راځه are a pair: ځه is going away from the speaker, راځه is coming towards the speaker."),
]


def tokens(s):
    # letters only: punctuation such as ؟ ، ۔ and digits sit in the same Unicode block
    return [w for w in re.findall(r"[^\W\d_]+", s) if any("\u0600" <= ch <= "\u06FF" or "\u0750" <= ch <= "\u077F" for ch in w)]


def main():
    files = {p: json.load(open(p, encoding="utf-8")) for p in sorted(glob.glob(f"{SRC}/*.json"))}
    lessons = {}
    for p, d in files.items():
        for l in d["lessons"]:
            if "items" in l:
                lessons.setdefault(l["title"], l)
    vocab = {w for l in lessons.values() for it in l["items"] for w in tokens(it["pashto"])}
    for p, d in files.items():  # titles and reading texts count as course text too
        for l in d["lessons"]:
            vocab.update(tokens(l.get("titleNative", "")))
            for para in l.get("paragraphs", []):
                vocab.update(tokens(para.get("pashto", "")))
    defined = set(t[1] for t in TOPICS)
    for d in files.values():
        defined |= set(d.get("grammarTopics", {}))
    linked = 0
    for home, tid, title, titles, pattern, expl, fact in TOPICS:
        missing = [t for t in titles if t not in lessons]
        if missing:
            sys.exit(f"{tid}: lessons not found: {missing}")
        unknown = sorted({w for s in (pattern, expl, fact, title) for w in tokens(s) if len(w) > 1 and w not in vocab})
        if unknown:
            sys.exit(f"{tid}: Pashto words not in the course: {unknown}")
        for s in (pattern, expl, fact):
            for ch in s:
                if unicodedata.category(ch) == "Cf" and ch != "‌":
                    sys.exit(f"{tid}: invisible U+{ord(ch):04X}")
        first = lessons[titles[0]]
        dialogue = [{"sp": "AB"[i % 2], "native": it["pashto"], "en": it["en"]} for i, it in enumerate(first["items"][:4])]
        files[f"{SRC}/{home}"].setdefault("grammarTopics", {})[tid] = {
            "title": title, "pattern": pattern, "explanation": expl, "fact": fact, "dialogue": dialogue}
        for t in titles:
            # an id that points at no topic (e.g. the planned "past-copula") counts as unlinked
            if not lessons[t].get("topicId") or lessons[t]["topicId"] not in defined:
                lessons[t]["topicId"] = tid
                linked += 1
    for p, d in files.items():
        raw = open(p, encoding="utf-8").read()
        if json.loads(raw) == d:
            continue  # nothing changed: leave the file exactly as it is
        out = json.dumps(d, ensure_ascii=False, indent=2)
        # keep the files' one-sentence-per-line layout
        if "{ \"pashto\":" in raw: out = re.sub(r'\{\n\s+"pashto": ("(?:[^"\\]|\\.)*"),\n\s+"en": ("(?:[^"\\]|\\.)*")\n\s+\}', r'{ "pashto": \1, "en": \2 }', out)
        if raw.endswith("\n"):
            out += "\n"
        if out != raw:
            open(p, "w", encoding="utf-8").write(out)
    print(f"{len(TOPICS)} topics, {linked} lessons linked")


if __name__ == "__main__":
    main()
