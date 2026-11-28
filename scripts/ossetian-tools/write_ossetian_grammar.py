# -*- coding: utf-8 -*-
"""Grammar topics for the Ossetian (Iron) B1 conversation lessons.

Same guard as the Pashto writer: every Ossetian word used in a topic's
pattern, explanation or fact must already occur in the course's own
sentences, or the script refuses to write. Dialogues are real lesson
sentences (already voiced), chosen by hand to skip the few items whose
English translation doesn't match. Grammar: standard Iron Ossetian
(Abaev; Wikipedia "Ossetian language"), limited to what the lessons show.
Also links four lessons to topics that already exist.

Run from the repo root:
  python3 scripts/ossetian-tools/write_ossetian_grammar.py
  python3 scripts/build-ossetian-course.py
"""
import glob, json, re, sys, unicodedata

SRC = "data/ossetian-src"
HOME = "b1-real-conversations.json"

NEW = [
    ("os-b1-questions", "Question Words", ["Everyday Questions"],
     "Цы? · Чи? · Кӕм? · Кӕдӕм? · Кӕд? · Кӕцы?",
     "The question words are Цы (what), Чи (who), Кӕм (where, at which place), Кӕдӕм (where to), Кӕд (when) and Кӕцы (which one). "
     "Ossetian separates 'where' and 'where to': Кӕм? asks about a place, Кӕдӕм? about a direction.",
     "Чи у? is 'who is it?' and Чи стут? is 'who are you (several people)?': the 'to be' word after the question changes with the person.",
     ["Цы?", "Кӕм?", "Кӕдӕм?", "Кӕд?"]),
    ("os-b1-future", "I Will: -дзын-", ["What Will Happen"],
     "ацӕудзынӕн · кӕндзынӕн · фӕлӕудзыстам",
     "The future is made by putting -дзын- (or -дзыс-) between the verb and its personal ending: "
     "Ӕз тӕккӕ ацӕудзынӕн (I'll go now), Теннисӕй хъазгӕ кӕндзынӕн (I will play tennis), Мах ам фӕлӕудзыстам (we'll wait here). "
     "Нӕ before the verb makes it negative: Нӕ уын зӕгъдзынӕн (I won't tell you).",
     "Listen for the 'dz' sound: when you hear -дзын- inside a verb, it is about the future.",
     ["Ӕз тӕккӕ ацӕудзынӕн.", "Мах ам фӕлӕудзыстам.", "Нӕ уын зӕгъдзынӕн.", "Сахаты фӕстӕ фӕуыдзынӕн."]),
    ("os-b1-past", "What Happened: two kinds of past", ["More About the Past", "What Happened"],
     "сарӕзтон · бахордтон · уыдтӕн · фембӕлдтӕн",
     "In the past, 'I' has two different endings. Verbs that act on something (fix it, eat the borsch, break a glass) end in -он: "
     "Ӕз ӕй сарӕзтон (I fixed it), Борщ бахордтон (I've eaten the borsch), Агувзӕ асастон (I broke a glass). "
     "Verbs that don't act on anything end in -ӕн: Куысты уыдтӕн (I was at work), Хнон Марийӕйыл фембӕлдтӕн (I met Mary yesterday).",
     "For he / she the same split shows up as -та (балхӕдта, bought) versus -ди (сыстади, stood up).",
     ["Ӕз ӕй сарӕзтон.", "Агувзӕ асастон.", "Куысты уыдтӕн.", "Уи сыстади."]),
    ("os-b1-commands", "Get Up! Sit Down! Commands", ["Commands & Requests", "Requests & Everyday Needs"],
     "Сыст! · Ӕрбад! · Бадут! · Радт мын",
     "To tell one person to do something, use the bare verb, often with a little prefix that adds direction: Сыст! (get up!), Ӕрбад! (sit down!), "
     "Байхъус! (listen!), Райс! (take it!). Speaking to several people, or politely, add -ут: Бадут! (sit!). "
     "мын after the verb means 'to me': Радт мын ӕндӕр (give me another one), Зӕгъ ма мын (tell me).",
     "табуафси means 'please': Томмӕ фӕдзурут, табуафси (please call Tom).",
     ["Сыст!", "Ӕрбад!", "Байхъус!", "Райс!"]),
    ("os-b1-this", "This Is, These Are", ["This & That"],
     "Ай … у · Адон … сты",
     "Ай means 'this' and Адон 'these'. 'Is' is у and 'are' is сты, and they usually come at the end: Ай кружка у (this is a cup), "
     "Ай фӕрӕт у (this is an ax), Адон Томӕн сты (these are for Tom).",
     "у and сты are the same 'to be' words you met with the pronouns: дӕн (I am), дӕ (you are), у (he / she / it is).",
     ["Ай кружка у.", "Ай фӕрӕт у.", "Адон Томӕн сты.", "Ай мӕнӕн уыди?"]),
]
EXISTING_LINKS = {
    "Who People Are": "a1-pronouns-copula",
    "Likes & Everyday Talk": "a2-present-full",
    "Everyday Actions & Habits": "a2-present-full",
    "Having & Owning Things": "b1-conv-possession",
}


def tokens(s):
    return [w for w in re.findall(r"[^\W\d_]+", s) if any("Ѐ" <= ch <= "ӿ" for ch in w)]


def main():
    files = {p: json.load(open(p, encoding="utf-8")) for p in sorted(glob.glob(f"{SRC}/*.json"))}
    lessons, items = {}, {}
    defined = set()
    for d in files.values():
        defined |= set(d.get("grammarTopics", {}))
        for l in d["lessons"]:
            if "items" in l:
                lessons.setdefault(l["title"], l)
                for it in l["items"]:
                    items[it["os"]] = it["en"]
    vocab = {w.lower() for s in items for w in tokens(s)}
    for d in files.values():
        for l in d["lessons"]:
            vocab |= {w.lower() for w in tokens(l.get("titleNative", ""))}
    home = files[f"{SRC}/{HOME}"]
    linked = 0
    for tid, title, titles, pattern, expl, fact, lines in NEW:
        # pieces written with a hyphen (-дзын-, -ут) are word parts, checked as substrings instead
        frags = {m.group(1) for s in (pattern, expl, fact) for m in re.finditer(r"-([^\W\d_]+)-?|([^\W\d_]+)-", s) if m.group(1)}
        bad_frags = sorted(f for f in frags if any("\u0400" <= ch <= "\u04FF" for ch in f) and not any(f in s for s in items))
        if bad_frags:
            sys.exit(f"{tid}: word parts never seen in the course: {bad_frags}")
        unknown = sorted({w for s in (pattern, expl, fact) for w in tokens(s) if len(w) > 1 and w.lower() not in vocab and w not in frags})
        if unknown:
            sys.exit(f"{tid}: Ossetian words not in the course: {unknown}")
        for s in (pattern, expl, fact):
            if any(ch in s for ch in "æÆ"):
                sys.exit(f"{tid}: Latin æ, use Cyrillic ӕ")
            if any(unicodedata.category(ch) == "Cf" for ch in s):
                sys.exit(f"{tid}: invisible character")
        for s in lines:
            if s not in items:
                sys.exit(f"{tid}: {s!r} is not a course sentence")
        for t in titles:
            if t not in lessons:
                sys.exit(f"{tid}: lesson {t!r} not found")
        home.setdefault("grammarTopics", {})[tid] = {"title": title, "pattern": pattern, "explanation": expl, "fact": fact,
            "dialogue": [{"sp": "AB"[i % 2], "native": s, "en": items[s]} for i, s in enumerate(lines)]}
        defined.add(tid)
        for t in titles:
            if not lessons[t].get("topicId") or lessons[t]["topicId"] not in defined:
                lessons[t]["topicId"] = tid
                linked += 1
    for t, tid in EXISTING_LINKS.items():
        assert tid in defined, tid
        if not lessons[t].get("topicId"):
            lessons[t]["topicId"] = tid
            linked += 1
    for p, d in files.items():
        raw = open(p, encoding="utf-8").read()
        if json.loads(raw) == d:
            continue
        out = json.dumps(d, ensure_ascii=False, indent=2)
        if raw.endswith("\n"):
            out += "\n"
        open(p, "w", encoding="utf-8").write(out)
    print(f"{len(NEW)} topics, {linked} lessons linked")


if __name__ == "__main__":
    main()
