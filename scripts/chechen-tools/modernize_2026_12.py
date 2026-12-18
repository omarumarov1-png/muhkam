#!/usr/bin/env python3
"""Bring the Chechen course to the shape of the app's model courses (2026-12).

Before: 64 lessons of very uneven size (1-13 sentences -> 2-32 exercises),
sentences repeated across lessons, one reading, ASCII "I"/"1" used instead
of the palochka (Ӏ) in some native titles.

After (data/chechen-src/<level>.json, one file per level):
  * every regular lesson has 4 sentences (a lesson's leftover 1-3 sentences
    join its last part, so a few have 5-7), split parts are titled "X 1", "X 2";
  * each sentence is taught once (first occurrence kept; later duplicates dropped);
  * the conversations become reading lessons with comprehension questions
    (English questions about the English translation -- no new Chechen written);
  * ~30 sentences added from Tatoeba (native contributors astru, zama) and
    Wiktionary usage examples, spelling normalised (palochka, Cyrillic е);
  * palochka lookalikes fixed in every native string.

The old per-source files are moved to data/chechen-research/src-before-2026-12/.
"""
import json, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data" / "chechen-src"
OLD = ROOT / "data" / "chechen-research" / "src-before-2026-12"
LEVELS = ["a1", "a2", "b1", "b1plus"]

PAL = re.compile(r"(?<=[А-Яа-яЁёӀӏ])[I1l]|[I1l](?=[А-Яа-яЁёӀӏ])")


def fix(s):
    return PAL.sub("Ӏ", s) if isinstance(s, str) else s


def fix_all(o):
    if isinstance(o, dict):
        return {k: fix_all(v) for k, v in o.items()}
    if isinstance(o, list):
        return [fix_all(v) for v in o]
    return fix(o)


# (level, title, titleNative, items) -- every item checked by hand against
# its source; spelling normalised to the course's orthography (ӏ -> Ӏ, Latin e -> е).
NEW_LESSONS = [
    ("a1", "Greetings & Wishes", "Марша вогӀийла", [
        ("Доккха баркалла!", "Thank you very much!"),            # Tatoeba 3176165 astru
        ("Марша Ӏайла!", "Goodbye!"),                           # Tatoeba 3176172 astru
        ("Ӏуьйре дика йойла!", "Good morning!"),                 # Tatoeba 5952881 astru
        ("Де дика дойла!", "Good afternoon!"),                   # Tatoeba 5952885 astru
        ("Суьйре дика йойла!", "Good evening!"),                 # Tatoeba 5952894 astru
        ("Буьйса декъала йойла!", "Good night!"),                # Tatoeba 5952879 astru
        ("Маршалла ду хьоьга!", "Greetings to you!"),            # Tatoeba 11347490 zama
        ("Маршалла ду шуьга!", "Greetings to you all!"),         # Tatoeba 11347492 zama
    ]),
    ("a1", "Everyday Questions", "ХӀора дийнан хаттарш", [
        ("ХӀаъ, со кхета. Баркалла.", "Yes, I understand. Thank you."),       # Tatoeba 3183666 astru
        ("Мас шо ду хьан?", "How old are you?"),                               # Tatoeba 5952877 astru
        ("Мичахь болх беш ву хьо?", "Where do you work? (to a man)"),          # Tatoeba 6321260 astru
        ("Билетан хӀун мах бу?", "How much does the ticket cost?"),            # Tatoeba 6321282 astru
        ("Могуш дуй шу?", "Are you all in good health?"),                      # Tatoeba 11347753 zama
        ("Бераш муха ду?", "How are the children?"),                           # Tatoeba 11348523 zama
        ("ХӀан-хӀа, суна английн мотт ца хаа.", "No, I don't know English."),   # Tatoeba 3183255 astru
        ("Суна ца лаьа школе ваха.", "I don't want to go to school. (male speaker)"),  # Tatoeba 13705679 ninefi
    ]),
    ("a2", "Sentences from the Dictionary", "Дошамера предложенеш", [
        ("Аса книга йоьшур ю.", "I will read the book."),                        # Wiktionary
        ("Со Нохчийчохь вина.", "I was born in Chechnya. (male speaker)"),     # Wiktionary
        ("Цициг шура молуш ду.", "The cat is drinking milk."),                  # Wiktionary
        ("Иза хаза а хьекхалехь а ву.", "He is handsome and smart."),           # Wiktionary
        ("Воккхачу стага худар доу.", "The old man eats porridge."),            # Wiktionary
        ("Цхьаммо аьлира соьга тахана ло догӀур.", "Someone told me that it is going to snow today."),  # Wiktionary
        ("Хьо чӀогӀа оьшу суна.", "I really need you."),                        # Wiktionary
        ("Суна хьо еза.", "I love you."),                                       # Tatoeba 6321268 astru
    ]),
]

# Conversations -> readings. Questions are about the English translation only.
READING_QUESTIONS = {
    5: [("How is the first speaker?", ["Fine, thank you", "Tired", "Ill", "Busy"], 0),
        ("Who is the second speaker?", ["The listener's brother", "A teacher", "A neighbour", "A doctor"], 0)],
    10: [("What is the speaker's name?", ["Ahmad", "Aslan", "Musa", "Ali"], 0),
         ("Who is being introduced?", ["The speaker's father", "The speaker's brother", "A teacher", "A friend"], 0),
         ("How is he?", ["He is well", "He is ill", "He is at work", "He is away"], 0)],
    15: [("What does the speaker say about the car?", ["It is beautiful but heavy", "It is old", "It is cheap", "It is small"], 0),
         ("Whose car is prettier?", ["Ahmad's", "The speaker's", "The father's", "The brother's"], 0),
         ("Whom does the brother love?", ["His own sister", "His teacher", "His friend", "His neighbour"], 0)],
    19: [("Where is he?", ["At home", "At school", "At work", "In the mountains"], 0),
         ("What does the speaker like?", ["Mountains", "The sea", "The city", "Snow"], 0),
         ("How many boys are in the room?", ["Three", "Two", "Ten", "Five"], 0),
         ("What does the speaker really like making?", ["Bread", "Tea", "Soup", "Cakes"], 0)],
    47: [("How many students are in the room?", ["Ten", "Three", "Five", "Twenty"], 0),
         ("Who is the man the speaker points to?", ["The speaker's teacher", "A student", "A brother", "A father"], 0),
         ("How much money does the student have?", ["A lot", "None", "A little", "Ten coins"], 0)],
}


def rot(q):
    """Put the right answer at a varied position (sources list it first)."""
    text, opts, ai = q
    k = (len(text) % 4)
    opts = opts[:]
    right = opts.pop(ai)
    opts.insert(k, right)
    return {"question": text, "options": opts, "answerIndex": k}


def main():
    files = sorted(SRC.glob("*.json"))
    if not files:
        raise SystemExit("no sources")
    lessons = {lv: [] for lv in LEVELS}
    topics = {}
    for f in files:
        d = fix_all(json.loads(f.read_text(encoding="utf-8")))
        topics.update(d.get("grammarTopics", {}))
        lessons[d["level"]].extend(d["lessons"])

    seen = set()
    out = {lv: [] for lv in LEVELS}
    readings = {lv: [] for lv in LEVELS}

    def add_regular(lv, title, tnat, items, topic=None):
        items = [it for it in items if it["ce"] not in seen]
        for it in items:
            seen.add(it["ce"])
        if not items:
            return
        parts = [items[i:i + 4] for i in range(0, len(items), 4)]
        if len(parts) > 1 and len(parts[-1]) < 4:
            parts[-2].extend(parts.pop())
        for n, part in enumerate(parts, 1):
            suffix = f" {n}" if len(parts) > 1 else ""
            les = {"title": title + suffix, "titleNative": (tnat or "") + suffix, "items": part}
            if topic:
                les["topicId"] = topic
            out[lv].append(les)

    for lv in LEVELS:
        for l in sorted(lessons[lv], key=lambda x: x["number"]):
            if "paragraphs" in l:
                r = dict(l)
                r.pop("number", None)
                readings[lv].append(r)
                continue
            add_regular(lv, l["title"], l.get("titleNative"), l["items"], l.get("topicId"))
            if l["number"] in READING_QUESTIONS:
                readings[lv].append({
                    "title": l["title"].replace("Conversation:", "Reading:"),
                    "titleNative": l.get("titleNative", ""),
                    "context": "A short conversation built from sentences taught in this level.",
                    "paragraphs": l["items"],
                    "questions": [rot(q) for q in READING_QUESTIONS[l["number"]]],
                })
        for nlv, title, tnat, items in NEW_LESSONS:
            if nlv == lv:
                add_regular(lv, title, tnat, [{"ce": c, "en": e} for c, e in items])

    used_all = {l.get("topicId") for lv in LEVELS for l in out[lv]}
    if set(topics) - used_all:
        raise SystemExit(f"topics no lesson uses: {set(topics) - used_all}")
    OLD.mkdir(parents=True, exist_ok=True)
    for f in files:
        shutil.move(str(f), OLD / f.name)
    for lv in LEVELS:
        num = 0
        les = []
        for l in out[lv]:
            num += 1
            les.append({"number": num, **l})
        for r in readings[lv]:
            num += 1
            les.append({"number": num, **r})
        used = {l.get("topicId") for l in out[lv]}
        lt = {k: v for k, v in topics.items() if k in used}
        doc = {"level": lv, "lessons": les}
        if lt:
            doc["grammarTopics"] = lt
        (SRC / f"{lv}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(lv, len(out[lv]), "lessons +", len(readings[lv]), "readings")


if __name__ == "__main__":
    main()


def merge_short():
    """Second pass (run after main): a lesson left with fewer than 4 sentences
    after de-duplication joins the previous regular lesson of its level."""
    for lv in LEVELS:
        p = SRC / f"{lv}.json"
        d = json.loads(p.read_text(encoding="utf-8"))
        les = []
        for l in d["lessons"]:
            prev = next((x for x in reversed(les) if "items" in x), None)
            if "items" in l and len(l["items"]) < 4 and prev is not None:
                prev["items"].extend(l["items"])
                continue
            les.append(l)
        for n, l in enumerate(les, 1):
            l["number"] = n
        d["lessons"] = les
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
