# -*- coding: utf-8 -*-
"""Fix the Ossetian grammar topics after the 2026-12 rebuild.

* a2-present-2sg-negation wrongly taught нӕй as the present "is not";
  the course's own sentences show нӕу = "is not" and нӕй = "there isn't /
  is not here". Rewritten from those sentences.
* dialogue lines that were not real course sentences ("Ӕз... дӕн.",
  "Ды дзурыс, ӕз нӕй.", "Ды хоны?") replaced with course sentences;
* typo уынис -> уыныс; хъуамӕ topic rebuilt from the new B1 sentences.
Every Ossetian line in a dialogue must exist in the course (checked below).
"""
import json, glob

P = "data/ossetian-src/a1.json"
d = json.load(open(P, encoding="utf-8"))
gt = d["grammarTopics"]
sent = {}
for f in glob.glob("data/ossetian-src/*.json"):
    for l in json.load(open(f, encoding="utf-8"))["lessons"]:
        for it in l.get("items", []):
            sent[it["os"]] = it["en"]

def dlg(*lines):
    out = []
    for os_ in lines:
        assert os_ in sent, os_
        out.append({"sp": "A" if len(out) % 2 == 0 else "B", "native": os_, "en": sent[os_]})
    return out

t = gt["a1-pronouns-copula"]; t["dialogue"] = dlg("Чи стут?", "Ӕз ахуыргӕнӕг дӕн.")

t = gt["a2-present-2sg-negation"]
t["title"] = "Present Tense (You) & Saying \"Not\": нӕу and нӕй"
t["pattern"] = "[verb stem] + -ыс (you ~) · … нӕу (is not ~) · … нӕй (isn't here / there isn't)"
t["explanation"] = ("Regular verbs form the \"you\" (singular) present tense by dropping the ending -ын and adding -ыс: "
    "дзурын (to speak) → дзурыс (you speak), хӕрын (to eat) → хӕрыс (you eat). "
    "Ossetian has two different words for \"not\" with \"to be\". нӕу means \"is not\" and describes something: "
    "Раст нӕу (Wrong — literally \"it is not right\"), Кусын зын нӕу (Working is not hard), Мӕ бон нӕу … (I can't …). "
    "нӕй means \"is not here\" or \"there isn't\": Уый ам нӕй (He isn't here), Дӕумӕ билет нӕй (You don't have a ticket — literally \"at you there is no ticket\").")
t["fact"] = ("нӕу and нӕй are not simply нӕ (\"not\") stuck onto у (\"is\") — each is its own word. "
    "A good test: if you could say \"there is\" in English, the negative is нӕй; if you are saying what something is like, it is нӕу.")
t["dialogue"] = dlg("Уый ам нӕй.", "Раст нӕу.")

t = gt["a2-present-full"]; t["dialogue"] = dlg("Горӕттӕ уарзыс?", "Тынг уарзын горӕттӕ.")
t = gt["a2-possession"]; t["dialogue"] = dlg("Дӕ къухтӕ ныхсадтай?", "Мӕ телефон дзуры.")

t = gt["a2-past-copula"]
t["pattern"] = "уыдтӕн (I was) · уыдтӕ (you were) · уыди / уыдис (he/she/it was) · уыдыстут (you all were) · уыдысты (they were)"
t["explanation"] = ("\"To be\" has its own past-tense forms, built on the stem уыд-: Ахуыргӕнӕг уыдтӕн (I was a teacher), "
    "Раздӕр кӕм уыдтӕ? (Where were you before?), Фын уыди (It was a dream), Сымах уым уыдыстут? (Have you all been there?), "
    "Уыдон стонг уыдысты (They were hungry).")
t["fact"] = ("Both уыди and уыдис are used for \"he/she/it was\" — you will meet both spellings in real sentences. "
    "The \"we were\" form is not taught yet, because no example of it is in this course.")
t["dialogue"] = dlg("Хорз бон уыди?", "Фын уыди.")

t = gt["a2-verbs-more"]
t["explanation"] = t["explanation"].replace("уынын/уынис/уыны", "уынын/уыныс/уыны")

t = gt["a2-verbs-more-2"]; t["dialogue"] = dlg("Ӕз фидын.", "Мах хонӕм.")
t = gt["b1-need-want"]; t["dialogue"] = dlg("Цай кӕй хъӕуы?", "Дон мӕ хъӕуы.")

t = gt["b1-hquama-phrases"]
t["title"] = "Must and Should: хъуамӕ"
t["pattern"] = "хъуамӕ + [verb in its \"should\" form] (must / should ~)"
t["explanation"] = ("хъуамӕ means \"must\" or \"should\". The verb after it takes a special form: "
    "Ӕз хъуамӕ сахуыр кӕнон французаг ӕвзаг (I must learn French) — кӕнон, not кӕнын; "
    "Мах хъуамӕ размӕ цӕуӕм (We must move forward); "
    "Автобус ныр хъуамӕ ам уа (The bus should be here by now) — уа, not у.")
t["fact"] = ("You will also see the older spelling хъуама. Learn the forms after it as they come — "
    "кӕнон (I), цӕуӕм / кӕнӕм (we), уа (it) — rather than building new ones from a rule.")
t["dialogue"] = dlg("Мах хъуамӕ размӕ цӕуӕм.", "Ӕз уын хъуамӕ баххуыс кӕнон.")

for k, t in gt.items():
    for x in t.get("dialogue", []):
        if x["native"] not in sent:
            if k == "os-b1-future": x.update(native="Нӕ уын зӕгъдзынӕн.", en=sent.get("Нӕ уын зӕгъдзынӕн.", "I won't tell you."))
            elif k == "b1-conv-possession": x.update(native="Махӕн ис бынат.", en=sent["Махӕн ис бынат."])
            else: raise SystemExit(f"{k}: {x['native']} not in course")
bad = [(k, x["native"]) for k, t in gt.items() for x in t.get("dialogue", []) if x["native"] not in sent]
assert not bad, bad
json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=2); open(P, "a").write("\n")
print("topics ok:", len(gt))

# link topics whose own lessons were too small to survive the rebuild to the
# lesson that now holds their dialogue sentences
import re
files = {lv: json.load(open(f"data/ossetian-src/{lv}.json", encoding="utf-8")) for lv in ("a1", "a2", "b1")}
files["a1"]["grammarTopics"] = gt
linked = {l.get("topicId") for v in files.values() for l in v["lessons"]}
for k, t in gt.items():
    if k in linked:
        continue
    lines = {x["native"] for x in t.get("dialogue", [])}
    for v in files.values():
        hit = next((l for l in v["lessons"] if "items" in l and not l.get("topicId") and lines & {it["os"] for it in l["items"]}), None)
        if hit:
            hit["topicId"] = k
            print("linked", k, "->", hit["title"])
            break
for lv, v in files.items():
    with open(f"data/ossetian-src/{lv}.json", "w", encoding="utf-8") as fh:
        json.dump(v, fh, ensure_ascii=False, indent=2); fh.write("\n")
