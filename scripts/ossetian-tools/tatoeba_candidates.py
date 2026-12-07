# -*- coding: utf-8 -*-
"""Pick clean Ossetian sentences from Tatoeba (CC BY 2.0 FR) for the course expansion.

Tatoeba writes the vowel ӕ with the Latin letter æ; it is converted to Cyrillic ӕ/Ӕ
(the only form the course and its TTS use). Dropped: any other Latin letter, digits,
quotes, sentences already in the course, sentences outside 2-9 words, and sentences
with a word that occurs only once in the whole Tatoeba Ossetian corpus + course
(a one-off word is often a typo). Output: candidates with their Russian translation,
which is then translated into English by hand (scripts/ossetian-tools/tatoeba_en.json).
"""
import collections, glob, json, re

R = "data/ossetian-research/"
def fix(s):
    s = s.replace("æ", "ӕ").replace("Æ", "Ӕ").strip()
    s = re.sub(r"\s+", " ", s)
    return s
def words(s): return re.findall(r"[^\W\d_]+", s.lower())

oss = {}
for line in open(R + "oss_sentences_detailed.tsv", encoding="utf-8"):
    i, _, t, user = line.rstrip("\n").split("\t")[:4]
    oss[i] = (fix(t), user)
rus = json.load(open(R + "rus_needed.json", encoding="utf-8"))
links = collections.defaultdict(list)
for line in open(R + "oss-rus_links.tsv"):
    a, b = line.split()
    if b in rus: links[a].append(rus[b])

course = set(); course_words = collections.Counter()
for f in glob.glob("data/ossetian-src/*.json"):
    for l in json.load(open(f, encoding="utf-8"))["lessons"]:
        for it in l.get("items", []) + l.get("paragraphs", []):
            course.add(it["os"]); course_words.update(set(words(it["os"])))
corpus = collections.Counter(w for t, _ in oss.values() for w in set(words(t)))

out, seen = [], set()
for i, (t, user) in oss.items():
    if i not in links: continue
    if re.search(r"[A-Za-z0-9\"“”«»„()]", t): continue
    n = len(t.split())
    if not 2 <= n <= 9: continue
    if t[-1] not in ".?!": continue
    if t in course or t.lower() in seen: continue
    if any(corpus[w] + course_words[w] < 2 for w in words(t)): continue
    seen.add(t.lower())
    out.append({"id": i, "os": t, "ru": links[i][0], "n": n})
print(len(out), collections.Counter(min(o["n"], 9) for o in out))
json.dump(out, open(R + "candidates.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
