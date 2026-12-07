# -*- coding: utf-8 -*-
"""Rebuild the Ossetian course in the Muhkam model shape (2026-12).

Result: A1, A2 and B1 with exactly 100 lessons each = 300 lessons
(90 regular lessons of 4-5 sentences + 10 readings per level).

Content sources:
  * the existing course sentences that survived clean_2026_12.py;
  * Tatoeba (https://tatoeba.org, CC BY 2.0 FR): sentences written by
    contributors who list Ossetian as their native language, cleaned by
    tatoeba_candidates.py and reviewed one by one; the English is our own
    translation of the Ossetian (Russian used only as a guide, sentences
    whose Russian disagrees were dropped) -> data/ossetian-research/tatoeba_pairs_all.json.

Lessons are grouped by theme ("Family 1, 2 ...") so the app's units,
guidebook and stories work; grammar-topic lessons keep their topic and are
spread between the themes. Readings are built only from the level's own
sentences; their questions ask what an Ossetian sentence of the text means.
New sentences have no bundled audio (listening exercises stay off for
Ossetian, as before). The old source files are moved to
data/ossetian-research/src-before-2026-12/.

Run from the repo root, after clean_2026_12.py:
  python3 scripts/ossetian-tools/restructure_2026_12.py
  python3 scripts/build-ossetian-course.py
"""
import collections, glob, json, os, random, re, shutil

random.seed(20261207)
SRC = "data/ossetian-src"
BACKUP = "data/ossetian-research/src-before-2026-12"
NEW = "data/ossetian-research/tatoeba_pairs_all.json"
LEVELS = ["a1", "a2", "b1"]
REGULAR, READINGS = 90, 10

THEMES = [
    ("Greetings & Politeness", r"\b(hello|hi|thank|thanks|sorry|please|goodbye|excuse me|welcome|good luck|congratulations|good day|see you)\b"),
    ("Numbers", r"^That is (one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|one hundred)\.$"),
    ("Days & Time", r"\b(today|tomorrow|yesterday|morning|evening|night|week|month|years?|hours?|minutes?|o'clock|monday|tuesday|wednesday|thursday|friday|saturday|sunday|early|late|midnight|century|clock|spring|summer|autumn|winter|day)\b"),
    ("Family", r"\b(mother|father|mom|dad|sister|brother|sons?|daughters?|wife|husband|family|grandfather|grandmother|son-in-law|daughter-in-law|baby|parents)\b"),
    ("Animals", r"\b(dogs?|cats?|horses?|birds?|cow|sheep|goat|pig|donkey|camel|eagles?|geese|goose|hens?|ram|lamb|rooster|duck|deer|mouse|mice|ant|pigeon|frog|hedgehog|elephant|wolf|fox|bear|turkey|animals?|hare|herd)\b"),
    ("Food & Drink", r"\b(eat|eats|eating|ate|food|drink|drinking|tea|coffee|water|milk|bread|meat|apples?|fruit|breakfast|dinner|cook|cooks|hungry|egg|cheese|honey|sugar|salt|rice|pear|fish|carrot|onion|wine|beer|walnut|cherry|plum|pie|borsch|meal|oranges?|tasty)\b"),
    ("Nature & Weather", r"\b(sun|sunny|moon|stars?|sky|rain|snow|snowing|wind|cold|warm|hot|weather|mountain|river|sea|lake|trees?|flowers?|rose|leaf|ice|fire|stone|forest|island|valley|sand|grass|foggy|freezing|dark|light|clay|gold|silver|copper|wool|cotton|coal|plain|village)\b"),
    ("Body & Health", r"\b(head|headache|eyes?|hands?|arm|nose|tooth|face|ear|throat|ill|sick|doctor|hurts?|fever|medicine|tired|sleep|sleeping|asleep|slept|sleepy|voice|legs)\b"),
    ("Home & Things", r"\b(house|home|room|door|window|kitchen|table|key|bag|pen|cup|lamp|soap|carpet|knife|picture|broom|glass|glasses|mirror|hat|phone|television|newspaper|letter|clothes|trousers|needle|pillow|iron|bottle|toys|apartment|courtyard|cart|axe|rope|plough|felt|nail|bathhouse|barn|saddle|ship|train|car)\b"),
    ("School & Languages", r"\b(school|teacher|students?|learn|learning|study|homework|lesson|english|french|japanese|language|speak|read|reading|write|draw|books?|math|poems|dictionary)\b"),
    ("Places & Travel", r"\b(go|going|went|come|coming|came|city|cities|town|country|street|bus|ticket|shop|market|road|bridge|australia|germany|argentina|berlin|latvia|cinema|movies|party|leave|leaving|visit|arrive|arrived|back)\b"),
    ("Work & Money", r"\b(work|works|working|job|money|buy|bought|sell|pay|paid|price|expensive|rich|poor|wage|taxi)\b"),
    ("Colors & Describing", r"\b(yellow|black|white|red|green|blue|big|small|little|tall|thin|thick|heavy|old|young|new|quiet|bright|open|empty|dry|far|narrow|wide|long|huge|beautiful|handsome|closed)\b"),
    ("Feelings", r"\b(happy|sad|angry|afraid|glad|scared?|scares|ashamed|upset|bored|brave|calm|serious|silly|surprising|amazing|wonderful)\b"),
    ("Likes & Wishes", r"\b(like|likes|liked|love|loves|want|wants|wanted|need|needs|wish|would)\b"),
    ("People", r"\b(man|woman|person|people|friends?|guest|boy|girl|king|lord|farmer|hunter|priest|shepherd|chinese|ossetian|everyone|nobody|someone|anyone)\b"),
    ("Knowing & Thinking", r"\b(know|knows|knew|known|think|thinks|thought|remember|remembers|forget|forgot|understand|understood|believe|mean|find out|learned)\b"),
    ("Can, Must & Need", r"\b(can|can't|could|must|should|need to|needs to|have to|has to|may|manage|able)\b"),
    ("Plans & the Future", r"\b(will|won't|shall|going to|tomorrow|later|soon|plan)\b"),
    ("What Happened", r"\b(was|were|did|didn't|had|been|happened|told|said|saw|seen|heard|gave|took|got|made|opened|broke|helped|sent|found|asked|ago)\b|\w+ed\b"),
    ("Questions & Answers", r"\?$|^(what|where|when|who|why|how|which|whose)\b"),
    ("Commands & Requests", r"^(don't|let's|let me|tell|give|take|wait|look|sit|answer|show|put|call|open|go|come|eat|hurry|pick|try|apologize|be)\b|!$"),
]
FALLBACK = "Mixed Practice"
THEME_ORDER = [t for t, _ in THEMES] + [FALLBACK]


def theme_of(en):
    for t, rx in THEMES:
        if re.search(rx, en, re.I):
            return t
    return FALLBACK


def W(s):
    return re.findall(r"[^\W\d_]+", s.lower())


def main():
    files = sorted(glob.glob(f"{SRC}/*.json"))
    grammar = {}
    old = {lv: [] for lv in LEVELS}
    for f in files:
        d = json.load(open(f, encoding="utf-8"))
        grammar.update(d.get("grammarTopics", {}))
        for l in d["lessons"]:
            if "items" in l and l["items"]:
                old[d["level"]].append(l)
    for lv in LEVELS:
        old[lv].sort(key=lambda l: l["number"])

    # ---- existing content: topic blocks + themed pool ----
    blocks, pool = {lv: [] for lv in LEVELS}, {lv: [] for lv in LEVELS}
    seen = set()
    for lv in LEVELS:
        for l in old[lv]:
            items = [it for it in l["items"] if it["os"] not in seen]
            seen |= {it["os"] for it in items}
            if l.get("topicId") and len(items) >= 4:
                blocks[lv].append({"title": re.sub(r"\s*\d+\s*$", "", l["title"]), "titleNative": l.get("titleNative"),
                                   "topicId": l["topicId"], "items": items})
            else:
                pool[lv].extend(items)

    # хъуамӕ "must" block for B1 from the new sentences (the old topic kept one example)
    new = [p for p in json.load(open(NEW, encoding="utf-8")) if p["os"] not in seen]
    must = [p for p in new if re.search(r"(?<![а-яӕ])хъуам[ӕа](?![а-яӕ])", p["os"].lower())]
    old_must = [it for it in pool["b1"] if re.search(r"(?<![а-яӕ])хъуам[ӕа](?![а-яӕ])", it["os"].lower())]
    pool["b1"] = [it for it in pool["b1"] if it not in old_must]
    blocks["b1"].append({"title": "Must and Should: хъуамӕ", "topicId": "b1-hquama-phrases",
                         "items": [{"os": it["os"], "en": it["en"]} for it in old_must + must]})
    new = [p for p in new if p not in must]

    # ---- distribute the new sentences to levels by length ----
    new.sort(key=lambda p: (len(p["os"].split()), len(p["os"])))
    have = {lv: sum(len(b["items"]) for b in blocks[lv]) + len(pool[lv]) for lv in LEVELS}
    need = {lv: REGULAR * 4 - have[lv] for lv in LEVELS}
    i = 0
    for lv in LEVELS:
        take = new[i:i + max(0, need[lv])]
        pool[lv].extend({"os": p["os"], "en": p["en"], "src": "tatoeba:" + p["tatoebaId"]} for p in take)
        i += len(take)
    spare = new[i:]
    print("have", have, "need", need, "spare", len(spare))

    out = {}
    for lv in LEVELS:
        by = collections.defaultdict(list)
        for it in pool[lv]:
            by[theme_of(it["en"])].append(it)
        # simpler sentences first inside a theme
        for t in by:
            by[t].sort(key=lambda it: (len(it["os"].split()), it["os"]))
        # every lesson has exactly 4 sentences; what is left over in a theme or a
        # grammar block joins the "Mixed Practice" family at the end
        rest = []
        units = []
        loose = by.get(FALLBACK, [])
        for t in THEME_ORDER:
            if t == FALLBACK:
                continue
            items = by.get(t, [])
            r = len(items) % 4
            if r >= 2 and len(loose) >= 4 - r:   # complete the theme's last lesson with unthemed sentences
                items = items + [loose.pop(0) for _ in range(4 - r)]
            n = len(items) // 4
            rest.extend(items[4 * n:])
            if n:
                units.append([{"title": f"{t} {k + 1}", "items": items[4 * k:4 * k + 4]} for k in range(n)])
        gunits = []
        for b in blocks[lv]:
            items = b["items"]
            n = len(items) // 4
            rest.extend({"os": it["os"], "en": it["en"]} for it in items[4 * n:])
            ls = []
            for k in range(n):
                l = {"title": f"{b['title']} {k + 1}" if n > 1 else b["title"], "items": items[4 * k:4 * k + 4], "topicId": b["topicId"]}
                if b.get("titleNative"):
                    l["titleNative"] = b["titleNative"]
                ls.append(l)
            if ls:
                gunits.append(ls)
        rest = loose + rest
        rest.sort(key=lambda it: (len(it["os"].split()), it["os"]))
        assert len(rest) % 4 == 0, len(rest)
        if rest:
            units.append([{"title": f"{FALLBACK} {k + 1}", "items": rest[4 * k:4 * k + 4]} for k in range(len(rest) // 4)])
        seq = []
        step = (len(units) + 1) / (len(gunits) + 1) if gunits else 0
        gi = 0
        for ui, u in enumerate(units):
            while gi < len(gunits) and ui >= round((gi + 1) * step) - 1 and gi * step <= ui:
                seq.extend(gunits[gi]); gi += 1
            seq.extend(u)
        while gi < len(gunits):
            seq.extend(gunits[gi]); gi += 1
        out[lv] = seq
        print(lv, "regular lessons", len(seq), "sentences", sum(len(l["items"]) for l in seq))

    # ---- readings: 5 sentences already learned (from the lessons before the
    # reading), one theme family per reading, + 3 "what does it mean?" questions
    readings = {}
    for lv in LEVELS:
        regs = out[lv]
        level_en = [it["en"] for l in regs for it in l["items"]]
        rs, used_sent, used_fam = [], set(), collections.Counter()
        for k in range(READINGS):
            before = regs[:9 * (k + 1)]
            fams = collections.defaultdict(list)
            for l in before:
                fam = l["title"] if "topicId" in l else re.sub(r"\s*\d+$", "", l["title"])
                fams[fam].extend(it for it in l["items"] if it["os"] not in used_sent)
            ok = [f for f in fams if len(fams[f]) >= 5]
            # prefer a family not used yet, then the one with most unused sentences
            fam = sorted(ok, key=lambda f: (used_fam[f], -len(fams[f])))[0]
            used_fam[fam] += 1
            cand = sorted(fams[fam], key=lambda it: (not 2 <= len(it["os"].split()) <= 9, random.random()))
            paras = cand[:5]
            used_sent |= {p["os"] for p in paras}
            qs = []
            for p in random.sample(paras, 3):
                pe = {x["en"] for x in paras}
                wrong = [e for e in dict.fromkeys(it["en"] for l in before for it in l["items"]) if e not in pe]
                opts = [p["en"]] + random.sample(wrong[-40:], 3)
                random.shuffle(opts)
                qs.append({"question": f"What does «{p['os']}» mean?", "options": opts, "answerIndex": opts.index(p["en"])})
            name = re.sub(r"^(Grammar|Conversations?): ", "", fam)
            rs.append({"title": f"Reading: {name}", "context": f"Five sentences you have already met ({name.lower()}). Read them, then answer.",
                       "paragraphs": [{"os": p["os"], "en": p["en"]} for p in paras], "questions": qs})
        readings[lv] = rs

    # ---- write the new source files (numbered 1..300, a reading after every 9 lessons) ----
    os.makedirs(BACKUP, exist_ok=True)
    for f in files:
        shutil.move(f, os.path.join(BACKUP, os.path.basename(f)))
    number = 0
    for lv in LEVELS:
        lessons = []
        regs, rds = out[lv], readings[lv]
        for k in range(10):
            for l in regs[k * 9:(k + 1) * 9]:
                number += 1
                lessons.append({"number": number, **l})
            number += 1
            lessons.append({"number": number, **rds[k]})
        for l in regs[90:]:
            number += 1
            lessons.append({"number": number, **l})
        data = {"level": lv, "lessons": lessons}
        if lv == "a1":
            data["grammarTopics"] = grammar
        with open(f"{SRC}/{lv}.json", "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        print(lv, "written", len(lessons), "lessons")


if __name__ == "__main__":
    main()
