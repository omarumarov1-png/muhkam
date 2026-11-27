# -*- coding: utf-8 -*-
"""Attach plain-language grammar topics to the Urdu course.

Each topic is linked to the lessons that drill it (by exact lesson title).
Its dialogue is NOT invented: it is the first four items of the topic's
first lesson, which already exist in the course (and already have audio).
Grammar claims follow standard Hindustani grammar (Wikipedia "Hindustani
grammar"; Schmidt, "Urdu: An Essential Grammar") and every pattern below
is visible in the linked lessons' own sentences.

Run from the repo root:  python3 scripts/urdu-tools/write_urdu_grammar.py
then:                    python3 scripts/build-urdu-course.py
"""
import json, os, sys, unicodedata

SRC = "data/urdu-src"

TOPICS = [
    # ---------------- A1 ----------------
    ("a1", "ur-a1-hona", "To Be: am, is, are", ["I Am, You Are, He Is"],
     "میں … ہوں · تم … ہو · وہ … ہے · ہم / آپ … ہیں",
     "In Urdu the verb comes at the END of the sentence, so 'I am fine' is literally 'I fine am': میں ٹھیک ہوں۔ "
     "The word for am / is / are changes with the person: میں ہوں (I am), تم ہو (you are, to a friend), "
     "آپ ہیں (you are, polite), وہ ہے (he, she or it is), ہم ہیں (we are), وہ ہیں (they are).",
     "وہ can mean he, she, it or that. Only the verb and the situation tell you which, so وہ خوش ہے can be 'he is happy' or 'she is happy'."),
    ("a1", "ur-a1-questions", "Asking Questions", ["Asking Questions"],
     "کیا · کون · کہاں · کب · کیسے · کتنا",
     "Question words do not jump to the start of the sentence as in English; they sit where the answer would go, usually just before the verb: "
     "گھر کہاں ہے؟ is literally 'house where is?'. The question words are کیا (what), کون (who), کہاں (where), کب (when), کیسے (how) and کتنا (how much). "
     "For a yes / no question, put کیا at the very start: کیا آپ ٹھیک ہیں؟ (Are you fine?)",
     "The same word کیا means 'what' inside a sentence but works like a spoken question mark at the start of one."),
    ("a1", "ur-a1-this-that", "This and That", ["This and That"],
     "یہ (this, near) · وہ (that, far)",
     "یہ points to something near you and وہ to something farther away. Both also mean 'he / she': یہ for a person who is here with you, وہ for someone who isn't. "
     "With plural nouns they mean 'these' and 'those': یہ لوگ (these people), وہ لوگ (those people).",
     "So the same two words cover English this, that, these, those, he, she and they."),
    ("a1", "ur-a1-postpositions", "In, On, Under: words that come after", ["Where Is It?"],
     "میز پر (on the table) · کرسی کے نیچے (under the chair) · باغ کے پاس (near the garden)",
     "English puts 'in, on, under' BEFORE the noun; Urdu puts them AFTER it, which is why they are called postpositions: "
     "میز پر is literally 'table on'. The short ones are میں (in), پر (on) and سے (from). Longer ones start with کے: کے نیچے (under), کے پاس (near), کے اوپر (above).",
     "میں means both 'I' and 'in'. Its place in the sentence tells them apart: at the start it is usually 'I', right after a noun it is 'in'."),
    ("a1", "ur-a1-continuous", "Right Now: the -ing form", ["Right Now"],
     "کھا رہا ہوں · کھا رہی ہے · کھا رہے ہیں",
     "To say what is happening right now, take the verb's stem (کھا, eat), add رہا, رہی or رہے, then am / is / are: "
     "میں کھانا کھا رہا ہوں (I am eating food). رہا is for a man or boy, رہی for a woman or girl, رہے for several people or the polite آپ.",
     "A woman says میں کھا رہی ہوں and a man says میں کھا رہا ہوں: in Urdu your own gender shows up in your verbs."),
    ("a1", "ur-a1-habitual", "Every Day: the habit form", ["My Daily Routine", "What Do You Do?"],
     "جاتا ہوں · جاتی ہوں · جاتے ہیں",
     "For things you do regularly, add تا (man), تی (woman) or تے (plural or polite) to the verb stem, then am / is / are: "
     "میں چائے پیتا ہوں (I drink tea, as a habit). Compare with the -ing form: میں چائے پی رہا ہوں is 'I am drinking tea right now'.",
     "With نہیں ('not') the final ہے / ہوں is usually dropped: میں اسکول نہیں جاتا (I don't go to school)."),
    ("a1", "ur-a1-possessive", "My, Your, His: words that agree", ["Mine and Yours"],
     "میرا / میری / میرے · تمہارا · اس کا · ہمارا",
     "Possessive words change to match the THING owned, not the owner: میرا قلم (my pen, masculine), میری کتاب (my book, feminine), "
     "میرے دوست (my friends, plural). So a woman says میرا بھائی (my brother) just like a man does. For 'his / her' Urdu uses اس کا / اس کی / اس کے.",
     "اس کا is literally 'of him / of her': the same words serve for both, so اس کا گھر can be his house or her house."),
    ("a1", "ur-a1-adjectives", "Describing Words", ["Good, Big, New", "Big and Small"],
     "بڑا گھر · بڑی گاڑی · بڑے کمرے",
     "Describing words that end in ا change their ending to match the noun: ا for masculine (بڑا گھر, big house), ی for feminine (نئی کتاب, new book) "
     "and ے for plural (اچھے لوگ, good people). Describing words that don't end in ا, like خوش (happy) or لال (red), never change.",
     "Every Urdu noun is masculine or feminine, even objects: گھر (house) is masculine, کتاب (book) is feminine. You learn it with the word."),
    ("a1", "ur-a1-negation", "Saying No", ["Saying No"],
     "نہیں (not) · نہ / مت (don't, in a request)",
     "Put نہیں right before the verb: یہ اچھا نہیں ہے (this is not good), وہ گھر میں نہیں ہے (he isn't at home). "
     "In the habit form the final ہے / ہوں is usually left out: میں اسکول نہیں جاتا. To ask someone not to do something, use نہ (gentle) or مت (firmer) before the verb.",
     "نہیں alone also answers 'no' to a question, the opposite of ہاں (yes)."),
    ("a1", "ur-a1-likes", "I Like: 'to me it is pleasing'", ["Likes and Dislikes"],
     "مجھے … پسند ہے · اسے … پسند ہے · ہمیں … پسند ہے",
     "Urdu doesn't say 'I like tea'; it says 'to me tea is pleasing': مجھے چائے پسند ہے. The person who likes goes into the 'to …' form: "
     "مجھے (to me), تمہیں (to you), اسے (to him / her), ہمیں (to us). The thing that is liked is the subject, so the verb ہے agrees with it.",
     "The same 'to me' pattern is used for needing and knowing: مجھے معلوم ہے (I know, literally 'to me it is known')."),
    # ---------------- A2 ----------------
    ("a2", "ur-a2-was", "Was and Were", ["It Was"],
     "تھا · تھی · تھے · تھیں",
     "The past of am / is / are has four forms, chosen by gender and number, not by person: تھا (one man or masculine thing), تھی (one woman or feminine thing), "
     "تھے (several, or polite), تھیں (several women). So میں تھا = I was (said by a man), وہ تھی = she was, ہم تھے = we were.",
     "Unlike ہوں / ہو / ہے, the past form does not change for I / you / he: only for man / woman / many."),
    ("a2", "ur-a2-simple-past", "I Went, I Came", ["I Went, I Came"],
     "گیا / گئی / گئے / گئیں · آیا / آئی / آئے",
     "The simple past is the verb stem plus an ending that matches the subject: ا (man), ی (woman), ے (plural), یں (several women). "
     "آنا (to come) gives آیا, آئی, آئے. جانا (to go) is irregular: گیا, گئی, گئے, گئیں. No 'was' is needed: میں کل اسکول گیا = I went to school yesterday.",
     "This form is for verbs WITHOUT an object (go, come, sit). Verbs with an object, like eat or read, use a different past: see 'I Read the Book'."),
    ("a2", "ur-a2-used-to", "I Used To", ["I Used to Go"],
     "جاتا تھا · جاتی تھی · جاتے تھے",
     "Take the habit form you already know (جاتا ہوں, I go regularly) and swap ہوں / ہے for تھا / تھی / تھے: "
     "میں روز اسکول جاتا تھا = I used to go to school every day. It describes repeated actions or states in the past.",
     "English needs 'used to' or 'would'; Urdu just puts the everyday form into the past."),
    ("a2", "ur-a2-ne", "I Read the Book: the نے past", ["I Read the Book", "What Did You Do?", "I Bought", "We Ate at the Restaurant", "My Mother Cooked"],
     "میں نے کتاب پڑھی · اس نے خط لکھا",
     "When a verb has an object (eat something, read something, buy something) and the action is finished, the doer gets نے after it "
     "and the verb agrees with the OBJECT instead of the doer: میں نے کتاب پڑھی (book is feminine, so پڑھی), اس نے خط لکھا (letter is masculine, so لکھا). "
     "Some pronouns change before نے: وہ becomes اس / انہوں.",
     "This is the trickiest idea in beginner Urdu, and Hindi works exactly the same way. Look at the object to choose the ending, never at the person."),
    ("a2", "ur-a2-future", "I Will", ["I Will Go", "Tomorrow's Plans", "Tomorrow's Weather", "Trip Plans"],
     "جاؤں گا · جائے گی · جائیں گے",
     "The future is a short verb form plus گا (man), گی (woman) or گے (plural or polite): میں جاؤں گا (I will go), وہ آئے گی (she will come), "
     "ہم کھیلیں گے (we will play). The short form changes with the person: میں جاؤں, تم جاؤ, وہ جائے, ہم جائیں.",
     "That short form without گا is used for 'let's' and 'should I?': ہم چلیں؟ (shall we go?)."),
    ("a2", "ur-a2-commands", "Please Do This: asking and telling", ["Please Do This", "Let's Go"],
     "کرو (to a friend) · کریں / کیجیے (polite) · چلیں (let's go)",
     "To tell a friend to do something, add و to the stem: بیٹھو (sit), پڑھو (read). To ask politely, use یں or the extra-polite یے: بیٹھیں, بیٹھیے. "
     "For 'let's', use the we-form ending in یں, often after چلو (come on): چلو بازار چلیں (let's go to the market).",
     "Match the request to the person: the polite form goes with آپ, the friendly form with تم."),
    ("a2", "ur-a2-can", "I Can, May I?", ["I Can", "May I?"],
     "بول سکتا ہوں · کیا میں … سکتا ہوں؟",
     "Put سکتا / سکتی / سکتے after the verb's stem: میں اردو بول سکتا ہوں = I can speak Urdu. To ask permission, start with کیا میں: "
     "کیا میں اندر آ سکتا ہوں؟ = May I come in?",
     "The main verb never changes here: only سکنا carries the gender, number and tense."),
    ("a2", "ur-a2-want", "I Want", ["I Want"],
     "پینا چاہتا ہوں · جانا چاہتی ہے",
     "To want to DO something, use the verb's dictionary form (ending in نا) and then چاہتا / چاہتی / چاہتے + am / is / are: "
     "میں چائے پینا چاہتا ہوں = I want to drink tea. To need or want a THING, Urdu often says 'to me … is needed': مجھے مدد چاہیے.",
     "The dictionary form of every Urdu verb ends in نا: جانا (to go), پینا (to drink), چاہنا (to want)."),
    ("a2", "ur-a2-if-because", "If, Then, Because", ["Because", "If, Then", "Because I..."],
     "اگر … تو … · کیونکہ",
     "'If … then …' is اگر … تو …: اگر وقت ہے تو ہم بازار جائیں گے (if there's time, we'll go to the market). Unlike English, the تو ('then') is normally said. "
     "'Because' is کیونکہ and comes before the reason, as in English.",
     "تو here is not 'you' (that is تم / تو in other places): between two halves of a sentence it means 'then'."),
    ("a2", "ur-a2-comparison", "Bigger, Biggest", ["Bigger, Smaller", "The Best"],
     "اس سے بڑا (bigger than this) · سب سے بڑا (the biggest)",
     "Urdu has no -er / -est endings. To compare, put سے ('from, than') after the thing you compare with: یہ گھر اس گھر سے بڑا ہے = this house is bigger than that house. "
     "For 'the most', compare with everything, سب سے: یہ سب سے بڑا گھر ہے = this is the biggest house.",
     "سے is one of the busiest little words in Urdu: from, than, with, and since."),
    ("a2", "ur-a2-apna", "My Own: اپنا", ["My Own"],
     "اپنا / اپنی / اپنے",
     "When the owner is the same person who is doing the action, Urdu uses اپنا instead of میرا, تمہارا or اس کا: "
     "میں اپنا کام کرتا ہوں (I do my own work), اس نے اپنی کتاب پڑھی (she read her own book). Like میرا, it agrees with the thing owned.",
     "This removes confusion: اس نے اس کی کتاب پڑھی means she read SOMEONE ELSE'S book."),
    # ---------------- B1 ----------------
    ("b1", "ur-b1-relative", "The One Who …: جو … وہ", ["The One Who...", "What I Want", "The Place Where", "The Friend Who Helped Me", "What I Know", "The Man I Met", "Whoever, Whatever", "Review: Relative Clauses"],
     "جو … وہ … · جہاں … وہاں …",
     "Urdu builds 'the one who …' in two matching halves: جو (who / which) opens the description, and وہ (that one) points back to it: "
     "جو لڑکی کتاب پڑھ رہی ہے وہ میری بہن ہے = the girl who is reading a book, she is my sister. Places work the same way with جہاں … وہاں (where … there).",
     "The two halves are like a question and its answer: 'which girl is reading? that one is my sister'."),
    ("b1", "ur-b1-passive", "It Is Done: the passive", ["It Is Read", "It Was Made", "It Will Be Done", "How Is It Made?", "Grown in the Fields", "It Is Said", "It Was Sold", "Review: Passive Voice"],
     "بولی جاتی ہے · بنایا گیا · کیا جائے گا",
     "To say something IS DONE (without saying by whom), use the past form of the verb plus جانا ('to go') in any tense: "
     "یہاں اردو بولی جاتی ہے = Urdu is spoken here, یہ بنایا گیا = this was made. The ending agrees with the thing that is done to.",
     "Everyday Urdu often avoids the passive and just says 'they do it' instead; you'll see both in this unit."),
    ("b1", "ur-b1-reported", "He Said That …: کہ", ["He Said That...", "I Think That...", "Someone Told Me", "I Wonder If", "I Believe", "It Seems That", "I Hope That", "Review: Reported Speech"],
     "اس نے کہا کہ … · مجھے یقین ہے کہ …",
     "کہ means 'that' and joins what someone said, thought or hoped: اس نے کہا کہ وہ کل آئے گا = he said that he will come tomorrow. "
     "After کہ Urdu usually keeps the speaker's tense, so 'will come' stays future even though the saying is in the past.",
     "کہ ('that') and کہا ('said') look alike; کہ is always the joining word."),
    ("b1", "ur-b1-long-postpositions", "Without, After, Before, For", ["Without", "After", "Before", "Until", "With", "For", "In Order To", "Review: Postpositions"],
     "کے بغیر · کے بعد · سے پہلے · تک · کے ساتھ · کے لیے",
     "Longer postpositions usually begin with کے and still come AFTER the noun: پانی کے بغیر (without water), کھانے کے بعد (after the meal), "
     "تمہارے ساتھ (with you), میرے لیے (for me). A noun ending in ا changes to ے in front of them: کھانا becomes کھانے کے بعد.",
     "'Before' is the odd one out: it takes سے, not کے: کھانے سے پہلے (before the meal)."),
    # ---------------- B1+ ----------------
    ("b1plus", "ur-b1p-when", "When …, Then …", ["When... Then...", "When It Happened", "Whenever", "Since", "Until", "As Soon As", "If, When", "Review: When Clauses"],
     "جب … تو … · جیسے ہی …",
     "Time clauses also come in matching halves: جب (when) opens the first half and تو or تب (then) opens the second: "
     "جب بارش ہوتی ہے تو میں گھر میں رہتا ہوں = when it rains, I stay at home. جیسے ہی means 'as soon as'.",
     "It is the same two-part pattern as جو … وہ: Urdu likes to point back to the first half."),
    ("b1plus", "ur-b1p-compound", "Ate It Up: helper verbs", ["Ate It Up", "Wrote It Down", "Went Away", "Took It Away", "It Got Done", "Did It For You", "Took It", "Review: Compound Verbs"],
     "کھا لیا · لکھ دیا · چلا گیا",
     "Urdu often adds a second verb to the stem to give a feeling of completeness or direction. The meaning of the main verb stays the same: "
     "لینا ('take') when the action is for yourself (کھا لیا, ate it up), دینا ('give') when it's for someone else (لکھ دیا, wrote it down for them), "
     "جانا ('go') for change or going away (چلا گیا, went away).",
     "Native speakers use these all the time; without them a sentence can sound flat or unfinished."),
    # ---------------- B2 ----------------
    ("b2", "ur-b2-kaash", "If Only: کاش", ["If Only", "I Wish", "Regret", "Hopeful Wishes"],
     "کاش … ہوتا",
     "کاش means 'if only' or 'I wish'. For a wish that isn't true, the verb takes the تا / تی / تے form with no ہے or تھا: "
     "کاش زندگی آسان ہوتی = if only life were easy.",
     "The same unreal form appears in 'if I were …' sentences in the next unit."),
    ("b2", "ur-b2-unreal-if", "If I Were …", ["If I Were", "What Would You Do?", "Hypothetical Past", "Review: Kaash and Agar"],
     "اگر … ہوتا تو … کرتا",
     "For something imaginary or that didn't happen, both halves use the تا / تی / تے form without ہے or تھا: "
     "اگر میں امیر ہوتا تو غریبوں کی مدد کرتا = if I were rich, I would help the poor. The same form covers 'if I had been … I would have …'.",
     "One form does the work of English 'were', 'would' and 'would have'; context tells you whether it's about now or the past."),
    ("b2", "ur-b2-connectors", "Therefore, Although, So That", ["Therefore", "Because of This", "Since / As", "So That", "Although", "Even If", "Otherwise", "Review: Connectors"],
     "اس لیے · چونکہ · تاکہ · اگرچہ · ورنہ",
     "These words link ideas: اس لیے (therefore), چونکہ (since, as), تاکہ (so that), اگرچہ (although), چاہے (even if), ورنہ (otherwise). "
     "تاکہ is followed by the short future-type form: تاکہ وہ سمجھے (so that he understands).",
     "اگرچہ ('although') is built from اگر ('if') plus چہ: many connectors are small words glued together."),
]

ARABIC_LOOKALIKES = {"ي": "Arabic Yeh", "ك": "Arabic Kaf", "ه": "Arabic Heh"}


def check_text(s, where):
    for ch, name in ARABIC_LOOKALIKES.items():
        if ch in s:
            sys.exit(f"{where}: contains {name} ({ch!r}); use the Urdu letter")
    for ch in s:
        if unicodedata.category(ch) == "Cf" and ch not in "‌‍":
            sys.exit(f"{where}: invisible character U+{ord(ch):04X}")


def main():
    files = {}
    for level in sorted({t[0] for t in TOPICS}):
        path = os.path.join(SRC, f"{level}.json")
        files[level] = (path, json.load(open(path, encoding="utf-8")))
    linked = 0
    for level, tid, title, lesson_titles, pattern, expl, fact in TOPICS:
        path, data = files[level]
        by_title = {l["title"]: l for l in data["lessons"]}
        missing = [t for t in lesson_titles if t not in by_title]
        if missing:
            sys.exit(f"{tid}: lessons not found in {path}: {missing}")
        for part in (pattern, expl, fact, title):
            check_text(part, tid)
        first = by_title[lesson_titles[0]]
        dialogue = [{"sp": "AB"[i % 2], "native": it["urdu"], "en": it["en"]} for i, it in enumerate(first["items"][:4])]
        data.setdefault("grammarTopics", {})[tid] = {"title": title, "pattern": pattern, "explanation": expl, "fact": fact, "dialogue": dialogue}
        for t in lesson_titles:
            by_title[t]["topicId"] = tid
            linked += 1
    for level, (path, data) in files.items():
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
    print(f"{len(TOPICS)} topics, {linked} lessons linked")


if __name__ == "__main__":
    main()
