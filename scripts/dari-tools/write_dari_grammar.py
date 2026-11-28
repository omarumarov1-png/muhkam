# -*- coding: utf-8 -*-
"""Add four core grammar topics to the Dari course and link them.

The course already has 15 topics; these fill the most common gaps (the
object marker را, can / must / want + the ب- form, negation, and the
future with خواه-). Each topic is linked only to lessons that have no
topic yet and whose own sentences use the construction at least MIN_HITS
times; rarer constructions win over common ones. Dialogues are real
course sentences (already voiced). Grammar follows standard Persian /
Dari grammar (Wikipedia "Persian grammar", "Dari"; Thackston).

Run from the repo root:
  python3 scripts/dari-tools/write_dari_grammar.py
  python3 scripts/build-dari-course.py
"""
import glob, json, re, sys, unicodedata

SRC = "data/dari-src"
MIN_HITS = 3
ZW = "‌"  # zero-width non-joiner, as in می‌روم

TOPICS = {
    "prs-ra": {
        "home": "a1.json",
        "title": "The Thing You Act On: را",
        "regex": r"\sرا(?:\s|[.؟!،]|$)",
        "pattern": "من چای را دوست دارم · کتاب را خواندم",
        "explanation": "When the verb acts on a SPECIFIC thing (this tea, the book, my friend), Dari puts را right after that thing: "
                       "من چای را دوست دارم (I like tea), او رنگ آبی را دوست دارد (she likes the colour blue). "
                       "If the thing is general or new ('some apples'), there is no را: من سیب می" + ZW + "خرم (I buy apples).",
        "fact": "Because را marks the object, Dari can move words around for emphasis and still be clear about who does what to whom.",
    },
    "prs-modals": {
        "home": "a1.json",
        "title": "Can, Must, Want",
        "regex": r"(?:می" + ZW + r"?توان|باید|می" + ZW + r"?خواه)\S*",
        "example": r"(?:می" + ZW + r"توان\S*|باید|می" + ZW + r"خواه\S*)\s+(?:\S+\s+){0,2}ب\S+",
        "pattern": "می" + ZW + "خواهم سیب بخرم · باید دوا بخورم · می" + ZW + "توانم بروم",
        "explanation": "می" + ZW + "توانم (I can), باید (must) and می" + ZW + "خواهم (I want) are followed by a second verb in its 'wish' form, "
                       "which usually starts with ب- instead of می" + ZW + "-: من می" + ZW + "خواهم سیب بخرم (I want to buy apples), "
                       "باید دوا بخورم (I must take medicine). باید never changes; the second verb keeps its personal ending (-م I, -ی you, -د he / she…).",
        "fact": "To want a THING rather than an action, no second verb is needed: من قاشق می" + ZW + "خواهم (I want a spoon).",
    },
    "prs-negation": {
        "home": "a1.json",
        "title": "Saying Not: ن- and نمی-",
        "regex": r"(?:^|\s)(?:نمی" + ZW + r"\S+|ندار\S*|نیست\S*|نکن\S*|نکرد\S*|نشد\S*|نبود\S*|نرو\S*|نرفت\S*|نخور\S*|ندید\S*|نمی\S+)",
        "pattern": "می" + ZW + "روم → نمی" + ZW + "روم · دارم → ندارم · است → نیست",
        "explanation": "To make a verb negative, put ن- in front of it. With the everyday می" + ZW + "- form it becomes نمی" + ZW + "-: "
                       "می" + ZW + "روم (I go) → نمی" + ZW + "روم (I don't go). دارم (I have) → ندارم, رفتم (I went) → نرفتم. "
                       "'Is not' is a word of its own: نیست.",
        "fact": "In a command, the same ن- means 'don't': نروید (don't go).",
    },
    "prs-future": {
        "home": "b1.json",
        "min": 1,
        "title": "Will: the future with خواه-",
        "regex": r"(?:^|\s)خواه(?:م|ی|د|یم|ید|ند)\s+(?:بود|کرد|رفت|آمد|شد|داشت|خورد|دید|گفت|ماند|رسید|خرید|نوشت|خواند)",
        "pattern": "خواهم رفت · خواهد بود · خواهیم کرد",
        "explanation": "The formal future is خواه- with a personal ending, then the short past form of the verb: "
                       "ما فردا داوطلبی خواهیم کرد (we will volunteer tomorrow), هوای فردا چطور خواهد بود؟ (how will tomorrow's weather be?). "
                       "In everyday speech Dari usually just uses the present with a time word: فردا می" + ZW + "روم (I'll go tomorrow).",
        "fact": "The second verb never changes in the future: only خواه- carries the person (خواهم, خواهی, خواهد…).",
    },
}

LOOKALIKES = {"ي": "Arabic Yeh (use ی)", "ك": "Arabic Kaf (use ک)"}


def check(s, where):
    for ch, name in LOOKALIKES.items():
        if ch in s:
            sys.exit(f"{where}: {name}")
    for ch in s:
        if unicodedata.category(ch) == "Cf" and ch != ZW:
            sys.exit(f"{where}: invisible U+{ord(ch):04X}")


def main():
    files = {p: json.load(open(p, encoding="utf-8")) for p in sorted(glob.glob(f"{SRC}/*.json"))}
    lessons = [l for d in files.values() for l in d.get("lessons", []) if "items" in l]
    sents = [(it["dari"], it["en"], l) for l in lessons for it in l["items"]]
    regs = {k: re.compile(t["regex"]) for k, t in TOPICS.items()}
    freq = {k: max(1, sum(1 for s in sents if rx.search(s[0]))) for k, rx in regs.items()}
    for k, t in TOPICS.items():
        for f in ("title", "pattern", "explanation", "fact"):
            check(t[f], f"{k}.{f}")
        ex = re.compile(t.get("example", t["regex"]))
        seen, lines = set(), []
        for s in sorted((s for s in sents if ex.search(s[0])), key=lambda s: len(s[0])):
            if id(s[2]) in seen or len(s[0]) > 70:
                continue
            seen.add(id(s[2]))
            lines.append({"sp": "AB"[len(lines) % 2], "native": s[0], "en": s[1]})
            if len(lines) == 4:
                break
        if len(lines) < 3:
            sys.exit(f"{k}: only {len(lines)} examples")
        home = files[f"{SRC}/{t['home']}"]
        home.setdefault("grammarTopics", {})[k] = {f: t[f] for f in ("title", "pattern", "explanation", "fact")} | {"dialogue": lines}
    linked = {}
    for l in lessons:
        if l.get("topicId"):
            continue
        hits = {k: sum(1 for it in l["items"] if rx.search(it["dari"])) for k, rx in regs.items()}
        scores = {k: (h / freq[k] ** 0.5 if h >= TOPICS[k].get("min", MIN_HITS) else 0) for k, h in hits.items()}
        best = max(scores, key=scores.get)
        if scores[best] > 0:
            l["topicId"] = best
            linked[best] = linked.get(best, 0) + 1
    for p, d in files.items():
        with open(p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")
    print("linked:", linked, "total", sum(linked.values()))
    for k in TOPICS:
        print("==", k)
        for d in files[f"{SRC}/{TOPICS[k]['home']}"]["grammarTopics"][k]["dialogue"]:
            print("   ", d["native"], "=", d["en"])


if __name__ == "__main__":
    main()
