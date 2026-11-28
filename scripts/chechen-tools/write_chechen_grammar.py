# -*- coding: utf-8 -*-
"""Link Chechen lessons to their grammar topics and add two small topics.

Chechen is the thinnest-sourced course, so this adds as little new text as
possible: most lessons are linked (by title) to the ten topics that already
exist, and the two new topics only describe what their own lessons show.
Guard: every Chechen word in a new topic must already occur in the course's
sentences, and the palochka must be the Cyrillic letter Ӏ (U+04C0/U+04CF),
never a Latin I or the digit 1. Dialogues are real lesson sentences.

Run from the repo root:
  python3 scripts/chechen-tools/write_chechen_grammar.py
  python3 scripts/build-chechen-course.py
"""
import glob, json, re, sys

SRC = "data/chechen-src"

NEW = [
    ("a2.json", "ce-a2-amma", "But: амма", ["But (Coordination with амма)"],
     "[first half], амма [second half]",
     "амма means 'but' and joins two halves of a sentence, just as in English: Иза хаза ю, амма деза ю (it is beautiful, but heavy). "
     "Each half keeps its own 'to be' word at the end, so the class agreement (ву / ю / ду, or вац / яц / дац for 'is not') shows up twice: "
     "Ахьмад дика ву, амма доккха вац (Ahmad is good, but not big).",
     "A comma is written before амма, which makes the two halves easy to see.",
     ["Иза хаза ю, амма деза ю.", "Ахьмад дика ву, амма доккха вац.", "Иза дика ду, амма доца ду.", "Хи довха ду, амма дуьзна дац."]),
    ("b1-wikibooks.json", "ce-b1-deza", "I Need To: Ас … деза", ["More Verbs (with деза, \"need to\")"],
     "Ас [verb] деза",
     "To say 'I need to do something', Chechen puts ас first (the form of 'I' used for someone who does an action), then the verb in its "
     "dictionary form, and деза at the end: Ас дан деза (I need to do), Ас хатта деза (I need to ask), Ас латта деза (I need to stand).",
     "The same word деза also means 'to like, to love' when the person is in the 'to me' form: Суна бепиг дар дукха деза (I really like making bread).",
     ["Ас дан деза.", "Ас дала деза.", "Ас хатта деза.", "Ас латта деза."]),
]
LINKS = {
    "Basic Questions": "a1-copula",
    "This & That": "a1-copula",
    "Conversation: Meeting Someone": "a1-copula",
    "Adjectives & Descriptions": "a1-copula",
    "Whose Is It? (Genitive Possession)": "a1-pronouns",
    "Conversation: Introducing Family": "a1-pronouns",
    "Conversation: Talking About Family": "a2-reflexive-possession",
    "Existence & Location": "b1-live-locative",
    "Conversation: At Home": "b1-dative-experiencer",
    "WH-Question Practice: маса & мел": "b1plus-wh-quantity",
    "Conversation: Asking About the Class": "b1plus-wh-quantity",
}


def tokens(s):
    return [w for w in re.findall(r"[^\W\d_]+", s) if any("Ѐ" <= ch <= "ӿ" for ch in w)]


def palochka_ok(s):
    # a Latin I / l or a digit 1 glued to Cyrillic letters is the classic lookalike bug
    return not re.search(r"[Ѐ-ӿ][Il1]|[Il1][Ѐ-ӿ]", s)


def main():
    files = {p: json.load(open(p, encoding="utf-8")) for p in sorted(glob.glob(f"{SRC}/*.json"))}
    lessons, items, defined = {}, {}, set()
    for d in files.values():
        defined |= set(d.get("grammarTopics", {}))
        for l in d["lessons"]:
            if "items" in l:
                lessons.setdefault(l["title"], l)
                for it in l["items"]:
                    items[it["ce"]] = it["en"]
    vocab = {w.lower() for s in items for w in tokens(s)}
    linked = 0
    for home, tid, title, titles, pattern, expl, fact, lines in NEW:
        unknown = sorted({w for s in (pattern, expl, fact, title) for w in tokens(s) if len(w) > 1 and w.lower() not in vocab})
        if unknown:
            sys.exit(f"{tid}: Chechen words not in the course: {unknown}")
        for s in (pattern, expl, fact, title, *lines):
            if not palochka_ok(s):
                sys.exit(f"{tid}: Latin I / digit 1 next to Cyrillic in {s!r}")
        for s in lines:
            if s not in items:
                sys.exit(f"{tid}: {s!r} is not a course sentence")
        files[f"{SRC}/{home}"].setdefault("grammarTopics", {})[tid] = {"title": title, "pattern": pattern, "explanation": expl, "fact": fact,
            "dialogue": [{"sp": "AB"[i % 2], "native": s, "en": items[s]} for i, s in enumerate(lines)]}
        defined.add(tid)
        for t in titles:
            if not lessons[t].get("topicId") or lessons[t]["topicId"] not in defined:
                lessons[t]["topicId"] = tid
                linked += 1
    for t, tid in LINKS.items():
        if t not in lessons or tid not in defined:
            sys.exit(f"link {t!r} -> {tid}: missing")
        if not lessons[t].get("topicId") or lessons[t]["topicId"] not in defined:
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
