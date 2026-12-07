# -*- coding: utf-8 -*-
"""Ossetian expansion (2026-12, second part): new sources.

1. A1 "Conversation Phrases" — 88 everyday phrases from GATITOS
   (Google, CC BY 4.0, professional translators; google/smol on Hugging Face),
   cleaned and checked by hand: data/ossetian-research/gatitos_phrases.tsv.
   Appended to A1 as lessons 401+ so existing lesson ids do not change.
2. New level B1+ ("Expanding Range"): longer Tatoeba sentences by native
   speakers (CC BY 2.0 FR), reviewed one by one, English translated from the
   Ossetian (Russian only as a guide) -> data/ossetian-research/tatoeba_pairs_b1p.json.
3. B1+ readings from connected texts:
   * the Universal Declaration of Human Rights, official Ossetian translation
     (OHCHR, via the UDHR in Unicode project) - articles 1, 3, 6, 9, 12, 13, 17, 24, 26;
   * Ossetian Wikipedia (OPUS "wikimedia" os-ru, CC BY-SA): the Transkam road,
     the Caucasian wildcat;
   * five readings built from the level's own sentences.
   English is our translation of the Ossetian text.

Run from the repo root after restructure/fix_topics:
  python3 scripts/ossetian-tools/extend_2026_12.py && python3 scripts/build-ossetian-course.py
"""
import collections, importlib.util, json, random, re

random.seed(20261208)
spec = importlib.util.spec_from_file_location("rs", "scripts/ossetian-tools/restructure_2026_12.py")
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)
R = "data/ossetian-research/"

UDHR = [
    ("Human Rights: Born Free", "From the Universal Declaration of Human Rights (articles 1, 3, 6 and 9), in its official Ossetian translation.", [
        ("Адӕймӕгтӕ се ’ппӕт дӕр райгуырынц сӕрибарӕй ӕмӕ ӕмхуызонӕй сӕ барты.", "All people are born free and equal in their rights."),
        ("Уыдон ӕххӕст сты зонд ӕмӕ намысӕй, ӕмӕ кӕрӕдзийӕн хъуамӕ уой ӕфсымӕрты хуызӕн.", "They are endowed with reason and conscience, and they should be like brothers to one another."),
        ("Алы адӕймагӕн дӕр ис бар цӕрынӕн, сӕрибар ӕмӕ хи ӕдасдзинадӕн.", "Everyone has the right to life, freedom and personal safety."),
        ("Алы адӕймагӕн дӕр, кӕм фӕнды уӕд, ис барадон хъахъӕнынад.", "Everyone, wherever they are, has the protection of the law."),
        ("Хъуамӕ мачи уа ӕвӕндонӕй ахст кӕнӕ тард.", "No one may be arrested or sent away without reason."),
    ]),
    ("Human Rights: Freedom", "From the Universal Declaration of Human Rights (articles 13, 17 and 24), in its official Ossetian translation.", [
        ("Алы адӕймагӕн дӕр ис бар хибарӕй цӕуынӕн ӕмӕ йӕхицӕн цӕрӕнбынат ӕвзарынӕн кӕцыфӕнды паддзахады дӕр.", "Everyone has the right to move freely and to choose a place to live in any country."),
        ("Алы адӕймагӕн дӕр ис бар кӕцыфӕнды паддзахадӕй ацӕуынӕн, уыимӕ йӕхи паддзахадӕй дӕр, ӕмӕ фӕстӕмӕ йӕхи паддзахадмӕ сыздӕхынӕн.", "Everyone has the right to leave any country, including their own, and to return to their own country."),
        ("Алы адӕймагӕн дӕр ис бар, куыд йӕхӕдӕг, афтӕ иннӕтимӕ дӕр, мулкӕй пайда кӕнынӕн.", "Everyone has the right to own property, alone as well as together with others."),
        ("Хъуамӕ мачи уа ӕнӕбары йӕ мулкӕй хицӕнгонд.", "No one may be deprived of their property against their will."),
        ("Алы адӕймагӕн дӕр ис бар улӕфынӕн ӕмӕ йӕ рӕстӕг ӕрвитынӕн, уимӕ кусӕн бон ӕмбӕлгӕ къаддӕр кӕнынӕн ӕмӕ фидгӕ ӕрвылазон улӕфӕн рӕстӕгӕн.", "Everyone has the right to rest and free time, including a reasonably short working day and a paid holiday every year."),
    ]),
    ("Human Rights: Education and Privacy", "From the Universal Declaration of Human Rights (articles 26 and 12), in its official Ossetian translation.", [
        ("Алы адӕймагӕн дӕр ис ахуырады бар.", "Everyone has the right to education."),
        ("Ахуырад хъуамӕ уа лӕвар, ӕппынкъаддӕр райдайӕн ӕмӕ астӕуыккаг ахуыргӕнӕндӕтты.", "Education must be free, at least in primary and secondary schools."),
        ("Ӕнӕмӕнг хъуамӕ уа райдайӕн ахуырад.", "Primary education must be compulsory."),
        ("Мачи хъуамӕ уа хъыгдӕрд йӕхи ӕмӕ йӕ бинонты царды, йӕ корреспонденцийы сусӕгдзинӕдты, стӕй йӕ кады.", "No one may be disturbed in their own life or their family's, in the privacy of their letters, or in their honour."),
    ]),
]
WIKI = [
    ("The Transkam Road", "From the Ossetian Wikipedia: the Transkam, the road over the Caucasus through North Ossetia.", [
        ("Райдайы Алагирӕй, Ӕрыдоны былтыл хизы хуссарырдӕм, стӕй та Нарыдон ӕмӕ Захъхъайы дон-дон.", "It begins at Alagir, climbs south along the banks of the Ardon, and then follows the Nardon and Zakka rivers."),
        ("Иуӕй-иу хатт Транскамы хай ма хонынц Дзӕуджыхъӕуӕй Алагиры онг фӕндаг дӕр.", "Sometimes the road from Vladikavkaz to Alagir is also counted as part of the Transkam."),
        ("Транскамы фылдӕр хай цӕуы хохы сӕрты.", "Most of the Transkam runs across the mountains."),
    ]),
    ("The Caucasian Wildcat", "From the Ossetian Wikipedia: the wild forest cat of the Caucasus.", [
        ("Кавказаг хъӕддаг гӕды кӕны ӕхгӕд ӕмӕ хицӕнгонд цард, йӕхи хуызӕттимӕ ’мбӕлы ӕрмӕст къайкӕнынады рӕстӕджы.", "The Caucasian wildcat lives a hidden, solitary life and meets others of its kind only in the mating season."),
        ("Сӕ глобалон цӕрӕнбынаты ареал у ӕнӕхъӕн Кавказ ӕмӕ Чысыл Азийы.", "Their range covers the whole Caucasus and Asia Minor."),
        ("Гӕдытӕ ’взӕр нӕ ленк кӕнынц, фӕлӕ ’нӕ хъӕугӕдзинад донмӕ нӕ бауӕудзысты.", "The cats swim quite well, but they do not go into the water without need."),
    ]),
]

GATITOS_THEMES = [
    ("Greetings & Wishes", r"\b(hello|good (morning|evening|afternoon)|goodbye|happy|luck|may|safe|well soon|congratulations|have a good|long time)\b"),
    ("Getting to Know You", r"\b(name|where|how old|who|work|live|from|busy|how are|how was|and you|you too)\b"),
    ("Love & Family", r"\b(love|miss|beautiful|heart|dear|sunshine|mother|father|sister|brother)\b"),
]


def chunk_family(items, title):
    return [{"title": f"{title} {k + 1}", "items": items[4 * k:4 * k + 4]} for k in range(len(items) // 4)]


def make_reading(title, context, paras, pool_en):
    wrong_pool = [e for e in dict.fromkeys(pool_en) if e not in {p[1] for p in paras}]
    qs = []
    for os_, en in random.sample(paras, 3):
        opts = [en] + random.sample(wrong_pool, 3)
        random.shuffle(opts)
        qs.append({"question": f"What does «{os_}» mean?", "options": opts, "answerIndex": opts.index(en)})
    return {"title": f"Reading: {title}", "context": context,
            "paragraphs": [{"os": o, "en": e} for o, e in paras], "questions": qs}


def main():
    course_os = set()
    srcs = {lv: json.load(open(f"data/ossetian-src/{lv}.json", encoding="utf-8")) for lv in ("a1", "a2", "b1")}
    for d in srcs.values():
        for l in d["lessons"]:
            course_os |= {it["os"] for it in l.get("items", [])}

    # ---- 1. A1 conversation phrases (lessons 401+) ----
    phrases = [dict(zip(("os", "en"), l.rstrip("\n").split("\t"))) for l in open(R + "gatitos_phrases.tsv", encoding="utf-8")]
    phrases = [dict(p, src="gatitos") for p in phrases if p["os"] not in course_os]
    by = collections.defaultdict(list)
    for p in phrases:
        t = next((t for t, rx in GATITOS_THEMES if re.search(rx, p["en"], re.I)), "Everyday Talk")
        by[t].append(p)
    loose, fams = [], []
    for t in [t for t, _ in GATITOS_THEMES]:
        items = by.get(t, [])
        n = len(items) // 4
        loose += items[4 * n:]
        fams.append((t, items[:4 * n]))
    rest = by.get("Everyday Talk", []) + loose
    rest = rest[:len(rest) // 4 * 4]
    fams.append(("Everyday Talk", rest))
    a1 = srcs["a1"]
    a1["lessons"] = [l for l in a1["lessons"] if l["number"] < 400]  # idempotent
    number = 400
    for t, items in fams:
        for l in chunk_family(items, t):
            number += 1
            a1["lessons"].append({"number": number, **l})
    print("A1 conversation lessons:", number - 400, "phrases used:", sum(len(i) for _, i in fams), "of", len(phrases))

    # ---- 2. B1+ level ----
    new = [p for p in json.load(open(R + "tatoeba_pairs_b1p.json", encoding="utf-8")) if p["os"] not in course_os]
    new.sort(key=lambda p: (len(p["os"].split()), p["os"]))
    by = collections.defaultdict(list)
    for p in new:
        by[rs.theme_of(p["en"])].append({"os": p["os"], "en": p["en"], "src": "tatoeba:" + p["tatoebaId"]})
    loose = by.get(rs.FALLBACK, [])
    units = []
    for t in rs.THEME_ORDER:
        if t == rs.FALLBACK:
            continue
        items = by.get(t, [])
        r = len(items) % 4
        if r >= 2 and len(loose) >= 4 - r:
            items = items + [loose.pop(0) for _ in range(4 - r)]
        n = len(items) // 4
        loose += items[4 * n:]
        if n:
            units.append(chunk_family(items[:4 * n], t))
    loose = loose[:len(loose) // 4 * 4]
    if loose:
        units.append(chunk_family(loose, rs.FALLBACK))
    regs = [l for u in units for l in u]
    pool_en = [it["en"] for l in regs for it in l["items"]]

    # readings: 3 UDHR + 2 Wikipedia + 5 from the level's own sentences (already met)
    readings = []
    texts = UDHR + WIKI
    slots = max(1, len(regs) // 10)
    used = set()
    for k in range(10):
        if k % 2 == 1 and texts:
            t, ctx, paras = texts.pop(0)
            readings.append(make_reading(t, ctx, paras, pool_en))
            continue
        before = regs[:slots * (k + 1)]
        fams = collections.defaultdict(list)
        for l in before:
            fams[re.sub(r"\s*\d+$", "", l["title"])] += [it for it in l["items"] if it["os"] not in used]
        fam = max((f for f in fams if len(fams[f]) >= 5), key=lambda f: len(fams[f]))
        paras = [(it["os"], it["en"]) for it in fams[fam][:5]]
        used |= {o for o, _ in paras}
        readings.append(make_reading(fam, f"Five sentences you have already met ({fam.lower()}). Read them, then answer.", paras, pool_en))
    while texts:  # any text left over goes at the end
        t, ctx, paras = texts.pop(0)
        readings.append(make_reading(t, ctx, paras, pool_en))

    lessons, number = [], 300
    for k in range(len(readings)):
        for l in regs[k * slots:(k + 1) * slots]:
            number += 1
            lessons.append({"number": number, **l})
        number += 1
        lessons.append({"number": number, **readings[k]})
    for l in regs[len(readings) * slots:]:
        number += 1
        lessons.append({"number": number, **l})
    b1p = {"level": "b1plus", "lessons": lessons}
    with open("data/ossetian-src/b1plus.json", "w", encoding="utf-8") as fh:
        json.dump(b1p, fh, ensure_ascii=False, indent=2); fh.write("\n")
    with open("data/ossetian-src/a1.json", "w", encoding="utf-8") as fh:
        json.dump(a1, fh, ensure_ascii=False, indent=2); fh.write("\n")
    print("B1+ regular", len(regs), "readings", len(readings), "total", len(lessons), "| sentences", sum(len(l["items"]) for l in regs), "of", len(new))


if __name__ == "__main__":
    main()
