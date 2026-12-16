"""Authoring helper for Muhkam Maltese source files (same shape as the Spanish course).
    from author import Course
    c = Course("a2", "a2")
    c.T("id", title, pattern, explanation, fact, [("A", mt, en), ...])
    c.L(1, "Title", "Titlu", [(mt, en)] * 4, topic="id")       # exactly 4 sentences, like Spanish
    c.R(101, "Title", "Titlu", context, [(mt, en)] * 5, [(q, [4 options], answerIndex)] * 3+)
    c.save()
save() refuses to write if any Maltese word fails the dictionary check (mtlib.known), a letter outside the Maltese
alphabet sneaks in, the article does not agree with its noun, or a sentence duplicates one in another source file."""
import json, os, sys, glob
import mtlib as m
SRC = os.path.expanduser("~/muhkam/data/maltese-src")
class Course:
    def __init__(self, level, name):
        self.level, self.path = level, os.path.join(SRC, name + ".json")
        self.lessons, self.topics, self.problems = [], {}, []
    def _check(self, where, mt):
        p = []; u = m.unknown(mt, p); b = m.bad_chars(mt)
        if u: self.problems.append(f"{where}: unknown {u} in «{mt}» {p if p else ''}")
        if b: self.problems.append(f"{where}: bad characters {b} in «{mt}»")
    def T(self, tid, title, pattern, explanation, fact, dialogue):
        assert dialogue, "every grammar topic needs a dialogue (app crashes otherwise)"
        for sp, mt, en in dialogue: self._check(f"topic {tid}", mt)
        self.topics[tid] = {"title": title, "pattern": pattern, "explanation": explanation, "fact": fact,
                            "dialogue": [{"sp": sp, "native": mt, "en": en} for sp, mt, en in dialogue]}
    def L(self, number, title, title_mt, items, topic=None):
        self._check(f"L{number} title", title_mt)
        if len(items) != 4: self.problems.append(f"L{number}: {len(items)} items (Spanish shape is 4)")
        for mt, en in items: self._check(f"L{number}", mt)
        les = {"number": number, "title": title, "titleNative": title_mt, "items": [{"mt": mt, "en": en} for mt, en in items]}
        if topic: les["topicId"] = topic
        self.lessons.append(les)
    def R(self, number, title, title_mt, context, paragraphs, questions):
        self._check(f"R{number} title", title_mt)
        for mt, en in paragraphs: self._check(f"R{number}", mt)
        for q in questions:
            if not (len(q[1]) == 4 and 0 <= q[2] < 4): self.problems.append(f"R{number}: bad question {q[0]}")
        self.lessons.append({"number": number, "title": title, "titleNative": title_mt, "context": context,
            "paragraphs": [{"mt": mt, "en": en} for mt, en in paragraphs],
            "questions": [{"question": q, "options": o, "answerIndex": a} for q, o, a in questions]})
    def save(self):
        nums = [l["number"] for l in self.lessons]
        if len(nums) != len(set(nums)): self.problems.append("duplicate lesson numbers")
        seen = {}
        for f in glob.glob(os.path.join(SRC, "*.json")):
            if os.path.abspath(f) == os.path.abspath(self.path): continue
            for l in json.load(open(f, encoding="utf-8"))["lessons"]:
                for it in l.get("items", []): seen[it["mt"]] = os.path.basename(f)
        mine = set()
        for l in self.lessons:
            for it in l.get("items", []):
                if it["mt"] in seen: self.problems.append(f"L{l['number']}: duplicate of {seen[it['mt']]}: «{it['mt']}»")
                if it["mt"] in mine: self.problems.append(f"L{l['number']}: duplicate inside file: «{it['mt']}»")
                mine.add(it["mt"])
        if self.problems:
            print("NOT SAVED —", len(self.problems), "problem(s):"); [print("  " + p) for p in self.problems]; sys.exit(1)
        if m.CORPUS_USED: print("corpus-attested (not in Wiktionary):", " ".join(sorted(m.CORPUS_USED)))
        os.makedirs(SRC, exist_ok=True)
        doc = {"level": self.level, "lessons": self.lessons}
        if self.topics: doc["grammarTopics"] = self.topics
        json.dump(doc, open(self.path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        n = sum(len(l.get("items", [])) for l in self.lessons)
        print(f"saved {os.path.basename(self.path)}: {len(self.lessons)} lessons, {n} sentences, {len(self.topics)} grammar notes")
