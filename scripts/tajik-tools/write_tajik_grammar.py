# -*- coding: utf-8 -*-
"""Add plain-language grammar topics to the Tajik course and link them.

Tajik lessons are numbered sentence sets ("Sentences 1-25"), not themed
lessons, so a topic is linked to every sentence-set lesson whose own
sentences use that construction most (at least MIN_HITS times). Topic
dialogues are four existing course sentences that show the construction
(they already have audio); nothing is invented. The constructions are
standard Tajik grammar (Perry, "A Tajik Persian Reference Grammar";
Wikipedia "Tajik grammar"), and each regex below only counts forms that
actually occur in the course.

Run from the repo root:  python3 scripts/tajik-tools/write_tajik_grammar.py
(the Tajik course has no separate source folder: data/courses-tajik.json
is edited in place, exercises untouched).
"""
import json, re, sys, unicodedata

PATH = "data/courses-tajik.json"
MIN_HITS = 3

NEW_TOPICS = {
    "tj-perfect": {
        "title": "Have Done: the perfect (-ам, -аст)",
        "regex": r"\w+(?:та|(?<!ан)да)(?:ам|аст|ем|ед|анд|ӣ)\b",
        "pattern": "дидаам · рафтааст · кардаем",
        "explanation": "To say something HAS happened (and still matters now), take the verb's past form, add -а, then a short personal ending: "
                       "дида + ам = дидаам (I have seen), рафта + аст = рафтааст (he / she has gone), карда + ем = кардаем (we have done). "
                       "The endings are -ам (I), -ӣ (you), -аст (he / she), -ем (we), -ед (you, polite or plural), -анд (they).",
        "fact": "The same form is also used for things you didn't see yourself but found out: доштааст can mean 'apparently she has had'. Context tells you which.",
    },
    "tj-progressive": {
        "title": "Right Now: the истода form",
        "regex": r"(?:^|\s)истода",
        "pattern": "кор карда истодаам · хӯрда истодаем · истода буд",
        "explanation": "For an action happening right at this moment, Tajik puts the verb's -а form, then истода, then the personal ending: "
                       "кор карда истодаам = I am working (right now), шом хӯрда истодаем = we are having dinner. "
                       "Put буд after it for the past: хӯрда истода буд = he was eating.",
        "fact": "истодан literally means 'to stand', so the sentence is a picture: 'standing, having done work'. The everyday ме- form (кор мекунам) means 'I work' in general.",
    },
    "tj-modals": {
        "title": "Can, Must, Want",
        "regex": r"\b(?:бояд|метавон\w*|наметавон\w*|мехоҳ\w*|намехоҳ\w*)",
        "example": r"\b(?:метавон(?:ам|ӣ|ад|ем|ед|анд)|бояд|мехоҳ(?:ам|ӣ|ад|ем|ед|анд))\s+(?:\w+\s+){0,2}(?:би|на)?\w+(?:ам|ӣ|ад|ем|ед|анд)\b",
        "pattern": "метавонам равам · бояд хонад · мехоҳам шавам",
        "explanation": "метавонам (I can), бояд (must) and мехоҳам (I want) are followed by a second verb in its short 'wish' form: "
                       "the present form WITHOUT ме-, still with its personal ending: метавонам бо автобус равам (I can go by bus), "
                       "вай бояд бисёр китоб хонад (she has to read a lot of books), мехоҳам машҳур шавам (I want to be famous). "
                       "бояд itself never changes.",
        "fact": "'I can't find' is said the other way round: ёфта наметавонам, the -а form of the verb plus наметавонам.",
    },
    "tj-ki": {
        "title": "ки: that, who, which",
        "regex": r"\bки\b",
        "pattern": "фикр мекунам, ки … · ҷое, ки … · чизеро, ки …",
        "explanation": "The little word ки joins two parts of a sentence. After verbs of saying, thinking and knowing it means 'that': "
                       "фикр мекунам, ки онҳо дуздида шудаанд (I think that they've been stolen). After a noun it means 'who / which / where'; "
                       "the noun then usually gets -е: ҷое, ки … (a place where …), одаме, ки … (a person who …).",
        "fact": "A comma is written before ки, which makes long sentences easy to split into their two halves.",
    },
    "tj-passive": {
        "title": "It Is Done: the passive with шудан",
        "regex": r"\b(?:карда|дода|сохта|дида|навишта|гуфта|фиристода|бурда|оварда|баста|кушода|дуздида|сӯхта|ёфта|хӯрда|шуста|пухта|харида|фурӯхта|интихоб карда)\s+(?:шуд\w*|мешав\w*|намешав\w*)",
        "pattern": "тоза карда шуд · ворид карда мешаванд · сохта шудаанд",
        "explanation": "To say something IS DONE (without saying who does it), use the verb's -а form plus шудан ('to become') in any tense: "
                       "идора тоза карда шуд (the office was cleaned), афлесунҳо ворид карда мешаванд (oranges are imported), "
                       "сохта шудаанд (they have been made).",
        "fact": "Without the -а verb, шудан just means 'to become': хаста шуд = he got tired.",
    },
    "tj-past-continuous": {
        "title": "Used To / Was Doing: ме- in the past",
        "regex": r"\bме(?:кард|рафт|дод|дид|гуфт|хонд|омад|донист|тавонист|хост|бурд|омӯхт|навишт|хӯрд|нишаст|борид|пухт|зист|кашид|пурсид|фаҳмид|шунид|бохт|хобид)(?:ам|ӣ|ем|ед|анд)?\b",
        "pattern": "мекардам · мерафт · медонистанд",
        "explanation": "Put ме- in front of a past verb to show an action that went on for a while or happened again and again in the past: "
                       "вай дар хоҷагӣ кор мекард (she worked / used to work on a farm), мо пиёда ба хона мерафтем (we were walking home).",
        "fact": "It is the same ме- as in the present (мекунам, I do): ме- always means 'ongoing or repeated'.",
    },
}


# The 12 topics that already existed (A1/A2 explained-grammar lessons) are
# linked too, by the forms that show them. Common constructions weigh less,
# so a lesson goes to its most distinctive grammar, not always "present".
EXISTING_REGEX = {
    "tj-a1-present": r"\bме\w+(?:ам|ӣ|ад|ем|ед|анд)\b",
    "tj-a1-plural": r"\w{3,}ҳо(?:ро|и|ям|ят|яш|ямон|ятон|яшон)?\b",
    "tj-a1-negation": r"\bна(?:ме)?\w+(?:ам|ӣ|ад|ем|ед|анд|д|т)\b",
    "tj-a1-tobe": r"\b(?:ҳастам|ҳастӣ|ҳастем|ҳастед|ҳастанд|нестам|нестӣ|нест)\b",
    "tj-a2-future": r"\bхоҳ(?:ам|ӣ|ад|ем|ед|анд)\s+(?:\w+)",
    "tj-a2-comparative": r"\w{3,}тар(?:ин)?\b",
    "tj-a2-conditional": r"\bагар\b",
}


def check(s, where):
    for ch in s:
        if unicodedata.category(ch) == "Cf":
            sys.exit(f"{where}: invisible character U+{ord(ch):04X}")
        if "LATIN" in unicodedata.name(ch, "") and ch.isalpha() and where.endswith("pattern"):
            sys.exit(f"{where}: Latin letter {ch!r} in a Tajik pattern")


def main():
    doc = json.load(open(PATH, encoding="utf-8"))
    c = doc["course"]
    lang = c["lang"]
    lessons = [l for lv in c["levels"] for l in lv["lessons"]]

    def pairs(l):
        return [(e["prompt"], e["options"][e["answerIndex"]]) for e in l.get("exercises", [])
                if e["type"] == "multiple-choice" and e.get("direction") == f"{lang}-en" and e.get("options")]

    regs = {tid: re.compile(t["regex"]) for tid, t in NEW_TOPICS.items()}
    link_regs = dict(regs)
    link_regs.update({tid: re.compile(rx) for tid, rx in EXISTING_REGEX.items() if tid in c["grammarTopics"]})
    all_pairs = [p for l in lessons for p in pairs(l)]
    freq = {tid: max(1, sum(1 for p in all_pairs if rx.search(p[0]))) for tid, rx in link_regs.items()}
    for tid, t in NEW_TOPICS.items():
        for k in ("title", "pattern", "explanation", "fact"):
            check(t[k], f"{tid}.{k}")
        # dialogue: 4 real course sentences showing it, from 4 different lessons, shortest first
        seen_lessons, lines = set(), []
        ex_rx = re.compile(t.get("example", t["regex"]))
        cands = sorted(((len(p[0]), l["id"], p) for l in lessons for p in pairs(l) if ex_rx.search(p[0])), key=lambda x: x[0])
        for _, lid, p in cands:
            if lid in seen_lessons or len(p[0]) > 80:
                continue
            seen_lessons.add(lid)
            lines.append({"sp": "AB"[len(lines) % 2], "native": p[0], "en": p[1]})
            if len(lines) == 4:
                break
        if len(lines) < 3:
            sys.exit(f"{tid}: only {len(lines)} example sentences found")
        c["grammarTopics"][tid] = {k: t[k] for k in ("title", "pattern", "explanation", "fact")} | {"dialogue": lines}

    linked = {}
    for l in lessons:
        if l.get("topicId") or l.get("readingPassage"):
            continue
        ps = pairs(l)
        hits = {tid: sum(1 for p in ps if rx.search(p[0])) for tid, rx in link_regs.items()}
        scores = {tid: (h / freq[tid] ** 0.5 if h >= MIN_HITS else 0) for tid, h in hits.items()}
        best = max(scores, key=scores.get)
        if scores[best] > 0:
            l["topicId"] = best
            linked[best] = linked.get(best, 0) + 1
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("new topics:", len(NEW_TOPICS), "| lessons linked:", linked, "| total", sum(linked.values()))


if __name__ == "__main__":
    main()
