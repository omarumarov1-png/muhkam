#!/usr/bin/env python3
"""Give the Arabic course's themed lessons ("Job Interviews", "At the Gym", ...)
a grammar note.

234 of 584 regular lessons had no topicId, so they showed no grammar panel,
no "Did you notice?" card and nothing in the guidebook. Each such lesson is
linked to the grammar topic its own sentences use most, judged by regexes on
the fully vowelled text (which tell e.g. the future سَيَذْهَبُ from سَيَّارَة).

Rules:
  * only topics of the lesson's level or below (a2 < b1 < b2 < c1);
  * a topic needs >= 2 of the lesson's sentences; hits are weighted by how
    rare the topic's form is across the course, so everyday plurals don't win
    over a lesson full of relative clauses;
  * links are marked "topicAuto": true. The app ignores those when it groups
    lessons into chapters, so chapter structure and names stay as they were.

    python3 scripts/arabic-tools/link_topics.py [--dry]
"""
import collections
import json
import math
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "data" / "courses.json"
LEVELS = ["a2", "b1", "b2", "c1"]
C = r"[ء-ي]"            # one Arabic letter
H = r"[ً-ْ]"            # one harakah
C3 = r"[\u0621-\u0628\u062A-\u064A]"  # a root letter: no taa marbuta (الْأَزْمَة is not الْأَفْعَل)
B = r"(?:^|(?<=\s))"              # word start
E = r"(?=$|\s|[.,!?؟،:؛])"        # word end
STRIP = re.compile(r"[ً-ْٰـ]")


def bare(s):
    return STRIP.sub("", s)


# vowelled patterns: matched against the sentence as written
V = {
    "b1-future": B + r"[وَفَ]*(?:سَ[يتنأ][َُ]|سَوْفَ)",
    "a2-past-negation": B + r"[وَفَ]*لَمْ" + E,
    "b1-negation": B + r"[وَفَ]*(?:لَنْ" + E + r"|لَا\s+تَ" + C + r"ْ)",
    "b2-relative": B + r"[وَفَ]*(?:الَّذِي|الَّتِي|الَّذِينَ|اللَّوَاتِي|اللَّاتِي|اللَّذَانِ|اللَّتَانِ)" + E,
    "b2-indefinite-relative": B + r"[وَفَ]*(?:مَنْ|مَا)\s+[يتنأ][َُ]" + C + r".*?ْ" + E,
    "b2-real-conditional": B + r"[وَفَ]*إِذَا" + E,
    "c1-hypothetical-conditional": B + r"[وَفَ]*لَوْ(?:لَا)?" + E,
    "b1-comparative": B + r"أَ" + C + r"ْ" + C + r"َ" + C + r"[ُُ]?" + H + r"?\s+مِنْ" + E + r"(?!\s*فَضْلِ)|" + B + r"أَ" + C + C + r"ُّ\s+مِنْ" + E + r"(?!\s*فَضْلِ)",
    # الْأَكْبَرُ: three radicals then a case vowel and the word ends (الْأَطْفَالِ has an alif after the fatha)
    # colours share the أَفْعَل shape (الْأَخْضَرُ), so they are excluded
    "b1-superlative": B + r"[وَفَ]*(?!(?:الْ)?أَ(?:خْضَر|صْفَر|بْيَض|حْمَر|سْوَد|زْرَق|سْمَر|شْقَر|عْمَى|عْرَج|صَمّ|زْهَر))(?:الْأَ" + C + r"ْ" + C + r"َ" + C3 + H + r"?" + E + r"|الْأَ" + C + C + r"ُّ" + E + r")",
    "b2-passive-basic": B + r"[وَفَ]*(?:" + C + r"ُ" + C + r"ِ" + C + r"َ(?:تْ)?" + E + r"|[يت]ُ" + C + r"ْ" + C + r"َ" + C + r"ُ" + E + r")",
    # dual: oblique -ayni (not عَيْن/بَيْن/دَيْن), dual verbs يَفْعَلَانِ, and اثْنَانِ — plain -āni nouns are mostly مَكَانِ/زَمَانِ
    "a2-dual": B + r"[وَفَ]*(?:(?!(?:الْ)?(?:عَيْنِ|بَيْنِ|دَيْنِ|زَيْنِ|\S*تْشَيْنِ))" + C + r"\S*" + C + r"َيْنِ|[يت][َُ]\S*" + C + r"َانِ|اثْنَانِ|اثْنَتَانِ|اثْنَيْنِ|اثْنَتَيْنِ)" + E,
    "a2-imperative": B + r"[وَفَ]*ا[ُِ]" + C + r"ْ" + C + r"[َُِ]" + C + r"ْ" + E,
    "a2-kaana-sisters": B + r"[وَفَ]*(?:كَانَ|كَانَتْ|كَانُوا|لَيْسَ|لَيْسَتْ|أَصْبَحَ|أَصْبَحَتْ|صَارَ|مَا\s+زَالَ|لَا\s+يَزَالُ|ظَلَّ)" + E,
    "a2-inna-sisters": B + r"[وَفَ]*(?:إِنَّ|لَكِنَّ|كَأَنَّ|لَيْتَ|لَعَلَّ)",
    "b1-hedging": B + r"(?:أَعْتَقِدُ|أَظُنُّ|أَرَى|يَبْدُو|أَشْعُرُ|نَعْتَقِدُ|يَعْتَقِدُ|يَرَى)\s+أَنَّ",
    "b1-exception": B + r"[وَفَ]*(?:إِلَّا|سِوَى)" + E,
    "b1-exclamations": B + r"مَا\s+أَ" + C + r"ْ" + C + r"َ" + C + r"َ",
    "b2-purpose": B + r"[وَفَ]*(?:لِكَيْ|كَيْ|لِئَلَّا)" + E,
    "b2-time-clauses": B + r"[وَفَ]*(?:حِينَ|بَيْنَمَا|رَيْثَمَا|عِنْدَمَا|لَمَّا|رَيْثَ)" + E + r"|(?:بَعْدَ|قَبْلَ)\s+أَنْ",
    "c1-subjunctive": B + r"[وَفَ]*(?:أَنْ|لَنْ|كَيْ|لِكَيْ)\s+[يتنأ][َُ]\S*" + C + r"َ" + E,
    "c1-emphasis": B + r"[وَفَ]*لَقَدْ" + E,
    "c1-temporal-causal": B + r"[وَفَ]*(?:لِأَنَّ|بِسَبَبِ|نَتِيجَةً|بِمَا\s+أَنَّ|مُنْذُ|إِذْ)" + E,
    "c1-concessive-exceptive": r"(?:رَغْمَ|الرَّغْمِ|مَعَ\s+أَنَّ|إِلَّا\s+أَنَّ|بَيْدَ\s+أَنَّ)",
    "c1-verb-derivation": B + r"[وَفَ]*(?:اِسْتَ|يَسْتَ|تَسْتَ|نَسْتَ|أَسْتَ|مُسْتَ)" + C,
    "b2-equality": B + r"(?:بِقَدْرِ|بِنَفْسِ|كَمَا\s+|مِثْلَمَا)",
    "b1-nisba": B + C + r"\S*" + C + r"ِيّ",
    "a2-present-verbs": B + r"[وَفَ]*[يتنأ][َُ]" + C + r"\S*" + C + r"ُ" + E,
    "c1-reported-speech": B + r"[وَفَ]*(?:قَالَ|قَالَتْ|أَكَّدَ|أَكَّدَتْ|صَرَّحَ|أَعْلَنَ|أَعْلَنَتْ|أَفَادَ|ذَكَرَ|أَشَارَ)\s+(?:إِنَّ|أَنَّ|إِلَى\s+أَنَّ)",
}
# register vocabulary: matched on the text without harakat (case endings vary)
R = {
    "c1-media-register": r"(?:صرح|اعلن|أعلن|المتحدث|الحكومة|وزير|الوزارة|البرلمان|مؤتمر صحفي|بيان|الانتخابات|المعارضة)",
    "c1-legal-register": r"(?:القانون|المادة|العقد|المحكمة|القاضي|الدستور|يحق|بموجب|التشريع|الطرف الأول|الدعوى)",
    "c1-academic-register": r"(?:الدراسة|الدراسات|البحث|الباحثون|الباحثين|النتائج|العلمية|الفرضية|المنهج|العينة|التجربة)",
    "c1-diplomatic-register": r"(?:الدبلوماسي|العلاقات الدولية|السفير|السفارة|المفاوضات|الأمم المتحدة|الدولي|القمة|معاهدة|اتفاقية)",
}
PATS = {k: re.compile(v) for k, v in V.items()}
PATS.update({k: ("bare", re.compile(v)) for k, v in R.items()})


def hits(tid, s):
    p = PATS[tid]
    if isinstance(p, tuple):
        return bool(p[1].search(bare(s)))
    return bool(p.search(s))


def sentences(lesson):
    out = []
    for e in lesson.get("exercises", []):
        if e.get("retired"):
            continue
        t = e["type"]
        if t == "multiple-choice" and e.get("direction", "").startswith("ar"):
            out.append(e["prompt"])
        elif t == "word-bank":
            out.append(" ".join(e["answer"]))
        elif t in ("listening", "listening-tap", "fill-blank"):
            out.append(e["native"])
        elif t == "matching":
            out += [p["native"] for p in e["pairs"]]
    return list(dict.fromkeys(out))


def main():
    dry = "--dry" in sys.argv
    raw = SRC.read_text()
    data = json.loads(raw)
    assert json.dumps(data, ensure_ascii=False, indent=2) == raw, "layout changed; refusing to rewrite"
    course = data["course"]
    topics = [t for t in course["grammarTopics"] if t in PATS]
    lessons = [(lv["id"], x) for lv in course["levels"] for x in lv["lessons"] if not x.get("readingPassage")]
    # how common each form is across the course: rare forms weigh more
    df = collections.Counter()
    sents = {x["id"]: sentences(x) for _, x in lessons}
    for _, x in lessons:
        for t in topics:
            if any(hits(t, s) for s in sents[x["id"]]):
                df[t] += 1
    idf = {t: math.log(len(lessons) / (1 + df[t])) for t in topics}
    linked = collections.Counter()
    report = []
    for lv, x in lessons:
        if x.get("topicId") and not x.get("topicAuto"):
            continue
        rank = LEVELS.index(lv)
        best = None
        for t in topics:
            if LEVELS.index(t.split("-")[0]) > rank:
                continue
            if t == "a2-present-verbs" and lv not in ("a2", "b1"):
                continue   # a present-tense note is no help in a B2/C1 lesson
            n = sum(hits(t, s) for s in sents[x["id"]])
            if n < (4 if t == "a2-present-verbs" else 2):
                continue
            score = n * idf[t] * (0.01 if t == "a2-present-verbs" else 1)
            if not best or score > best[0]:
                best = (score, t, n)
        if best:
            if x.get("topicId") != best[1]:
                x["topicId"] = best[1]
                x["topicAuto"] = True
            linked[best[1]] += 1
            report.append((x["id"], x["title"], best[1], best[2]))
    for row in report:
        print("  ", *row)
    print(f"linked {len(report)} lessons over {len(linked)} topics; still none: "
          f"{sum(1 for _, x in lessons if not x.get('topicId'))}")
    print(dict(linked.most_common()))
    if not dry:
        SRC.write_text(json.dumps(data, ensure_ascii=False, indent=2))
        print("wrote", SRC)


if __name__ == "__main__":
    main()
