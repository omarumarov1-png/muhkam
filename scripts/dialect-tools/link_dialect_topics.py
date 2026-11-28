# -*- coding: utf-8 -*-
"""Link Syrian and Emirati lessons to the grammar topics they already have.

Both courses name their lessons after the grammar they drill ("I Must Go",
"I Didn't See", "You Shouldn't ...", "Seeing, Because, And"), and the
matching topics already exist with explanations and voiced dialogues, but
most lessons were never linked. This links every unlinked lesson whose
TITLE names one of those constructions. No grammar text is added or
changed, so nothing new about either dialect is claimed.

Rules are tried in order (most specific first); a rule only fires if its
topic exists in that course. Run from the repo root, then rebuild:
  python3 scripts/dialect-tools/link_dialect_topics.py
  python3 scripts/build-syrian-course.py && python3 scripts/build-emirati-course.py
"""
import glob, json, re

RULES = [
    (r"Dense Chain", ["c2-chain"]),
    (r", Because, (?:And|But|So)\b", ["c1-chain"]),
    (r"Shouldn't|Mustn't|Lazim Ma", ["b2plus-lazim-ma"]),
    (r"\bMust\b|Lazim", ["b1plus-lazim"]),
    (r"Didn't|Wasn't|Weren't", ["a2-past-negation"]),
    (r"There Is|There Isn't|There Was|There Wasn't", ["a1-fi-mafi"]),
    (r"\bHave\b|Possession", ["b1-3and", "b1-3ind"]),
    (r"Because", ["b1-lian"]),
    (r"\bNot\b|Don't|Doesn't|Negation|Isn't|Aren't", ["NEG"]),
    (r"Want", ["a1-biddi"]),
    (r"\bWent\b|Go(?:ing)? Tomorrow|Raah", ["a2-past-raah", "a2-past-katab"]),
    (r"\bSaw\b|Shaaf|Wrote|Did You|Past Tense|Yesterday", ["a2-past-shaaf", "a2-past-katab"]),
    (r"Days of the Week|Days and Past", ["a2-days-past"]),
    (r"\bI See\b|We See|They See|\bLove\b|\bDrink\b|Present", ["a1-present-shaf", "a1-present-shirib"]),
    (r"Hello|Greeting|How Are You|Thank You|Morning|Peace", ["a1-greetings"]),
]
LEVEL_ORDER = ["a1", "a2", "b1", "b1plus", "b2", "b2plus", "c1", "c2"]


def neg_topic(topics, level):
    # Emirati has a beginner negation topic as well as the B2 one
    if "a1-negation" in topics and LEVEL_ORDER.index(level) < LEVEL_ORDER.index("b2"):
        return "a1-negation"
    return "b2-ma" if "b2-ma" in topics else None


def run(course):
    files = {p: json.load(open(p, encoding="utf-8")) for p in sorted(glob.glob(f"data/{course}-src/*.json"))}
    topics = {}
    for d in files.values():
        topics.update(d.get("grammarTopics", {}))
    linked, by = 0, {}
    for d in files.values():
        level = d["level"]
        for l in d["lessons"]:
            if l.get("topicId") or "items" not in l:
                continue
            for rx, cands in RULES:
                if not re.search(rx, l["title"]):
                    continue
                tid = neg_topic(topics, level) if cands == ["NEG"] else next((c for c in cands if c in topics), None)
                if tid:
                    l["topicId"] = tid
                    linked += 1
                    by[tid] = by.get(tid, 0) + 1
                break
    for p, d in files.items():
        with open(p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write("\n")
    print(course, "linked", linked, by)


if __name__ == "__main__":
    for c in ("syrian", "emirati"):
        run(c)
