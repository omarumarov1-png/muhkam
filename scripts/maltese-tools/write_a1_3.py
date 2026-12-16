from author import Course
c = Course("a1", "a1-3")

c.L(41, "Saying No with Verbs", "Ma nafx", [
    ("Ma nafx.", "I don't know."),
    ("Ma niekolx il-laħam.", "I don't eat meat."),
    ("Hi ma tixrobx il-kafè.", "She doesn't drink coffee."),
    ("Huma ma jgħixux Malta.", "They don't live in Malta."),
], topic="a1-negation")
c.L(42, "Saying No Without a Verb", "Mhux", [
    ("Mhux tabib, hu għalliem.", "He's not a doctor, he's a teacher."),
    ("Mhix id-dar.", "She's not at home."),
    ("Il-ħanut mhux miftuħ.", "The shop isn't open."),
    ("Mhux kiesaħ illum.", "It's not cold today."),
])
c.L(43, "I Don't Have", "M'għandix", [
    ("M'għandix karozza.", "I don't have a car."),
    ("M'għandux ħin.", "He doesn't have time."),
    ("M'għandhiex ġuħ.", "She isn't hungry."),
    ("M'għandniex flus illum.", "We don't have money today."),
])
c.L(44, "Time Words First", "Illum, għada", [
    ("Illum ma naħdimx.", "Today I'm not working."),
    ("Għada mmur Għawdex.", "Tomorrow I'm going to Gozo."),
    ("Kull filgħodu nimxi.", "Every morning I walk."),
    ("Il-Ħadd nieklu flimkien.", "On Sunday we eat together."),
])
c.L(45, "Yes/No Questions", "Iva jew le?", [
    ("Titkellem bl-Ingliż?", "Do you speak English?"),
    ("Għandek aħwa?", "Do you have brothers and sisters?"),
    ("Il-ħanut miftuħ?", "Is the shop open?"),
    ("Tħobb il-ħut?", "Do you like fish?"),
])
c.L(46, "Answering Questions", "Inwieġbu", [
    ("Iva, nitkellem ftit.", "Yes, I speak a little."),
    ("Le, m'għandix aħwa.", "No, I don't have brothers or sisters."),
    ("Iva, miftuħ sal-ħamsa.", "Yes, it's open until five."),
    ("Le, ma nħobbx il-ħut.", "No, I don't like fish."),
])
c.L(47, "Never, Nothing, Nobody", "Qatt, xejn, ħadd", [
    ("Qatt ma nixrob il-birra.", "I never drink beer."),
    ("Ma nara xejn.", "I can't see anything."),
    ("Ħadd ma jaf.", "Nobody knows."),
    ("Ma jiġi ħadd illum.", "Nobody is coming today."),
])
c.L(48, "Common Negative Phrases", "Mhux problema", [
    ("Mhux problema.", "No problem."),
    ("Mhux hekk.", "That's not how it is."),
    ("Ma jimpurtax.", "It doesn't matter."),
    ("Mhux issa, wara.", "Not now, later."),
])
c.L(49, "Everyday Word Order", "L-ordni tal-kliem", [
    ("Marija tixrob it-te filgħodu.", "Marija drinks tea in the morning."),
    ("Filgħodu Marija tixrob it-te.", "In the morning Marija drinks tea."),
    ("It-te, Marija tixorbu filgħodu.", "Tea, Marija drinks in the morning."),
    ("Kollha korretti!", "All correct!"),
])
c.L(50, "Review: Saying No", "Reviżjoni: le", [
    ("Le, grazzi.", "No, thank you."),
    ("Ma rridx, grazzi.", "I don't want it, thanks."),
    ("Mhux tiegħi.", "It's not mine."),
    ("Ma nistax illum.", "I can't today."),
])

c.T("a1-questions", "Question Words: min, x', fejn, meta ...",
    "min (who) · x' / xiex (what) · fejn (where) · meta (when) · għaliex (why) · kif (how) · kemm (how much / how many) · liema (which)",
    "Question words go at the start of the question: Min hu? (Who is he?), Fejn toqgħod? (Where do you live?), Meta tiġi? (When are you coming?). "
    "'What' is x' joined to the next word: X'jismek? (What's your name?), X'tixtieq? (What would you like?), X'inhu dan? (What is this?). "
    "Għaliex means 'why'; the answer usually starts with għax (because). Kemm asks 'how much' or 'how many': Kemm jiswa? (How much is it?). "
    "Liema means 'which': Liema karozza? (Which car?).",
    "Kif int? (How are you?) is the everyday greeting; to a woman many people say Kif inti?",
    [("A", "Fejn hu l-bank, jekk jogħġbok?", "Where is the bank, please?"),
     ("B", "Hemm, ħdejn il-knisja.", "There, next to the church."),
     ("A", "Meta jiftaħ?", "When does it open?"),
     ("B", "Fit-tmienja u nofs.", "At half past eight.")])

c.L(51, "Who and What", "Min u x'", [
    ("Min hi dik?", "Who is she?"),
    ("Hi oħt Pawlu.", "She's Pawlu's sister."),
    ("X'inhu dan?", "What is this?"),
    ("Dan pastizz.", "This is a pastizz."),
], topic="a1-questions")
c.L(52, "Where", "Fejn", [
    ("Fejn int?", "Where are you?"),
    ("Jien id-dar.", "I'm at home."),
    ("Fejn sejjer?", "Where are you going?"),
    ("Sejjer il-ħanut.", "I'm going to the shop."),
])
c.L(53, "When", "Meta", [
    ("Meta tiġi?", "When are you coming?"),
    ("Niġi għada.", "I'm coming tomorrow."),
    ("Meta jagħlaq il-ħanut?", "When does the shop close?"),
    ("Jagħlaq fis-sebgħa.", "It closes at seven."),
])
c.L(54, "Why", "Għaliex", [
    ("Għaliex int għajjien?", "Why are you tired?"),
    ("Għax naħdem ħafna.", "Because I work a lot."),
    ("Għaliex ma tiġix?", "Why aren't you coming?"),
    ("Għax m'għandix ħin.", "Because I don't have time."),
])
c.L(55, "How", "Kif", [
    ("Kif int?", "How are you?"),
    ("Kif tgħid dan bil-Malti?", "How do you say this in Maltese?"),
    ("Ngħidu \"grazzi\".", "We say \"grazzi\"."),
    ("Kif tmur il-Belt?", "How do you get to Valletta?"),
])
c.L(56, "How Much and How Many", "Kemm", [
    ("Kemm jiswa l-ħobż?", "How much is the bread?"),
    ("Kemm għandek tfal?", "How many children do you have?"),
    ("Kemm-il darba?", "How many times?"),
    ("Kemm hawn nies?", "How many people are here?"),
])
c.L(57, "Which", "Liema", [
    ("Liema karozza hi tiegħek?", "Which car is yours?"),
    ("Dik il-ħamra.", "The red one."),
    ("Liema ktieb trid?", "Which book do you want?"),
    ("Dan, grazzi.", "This one, thanks."),
])
c.L(58, "Asking for Directions", "Fejn hu?", [
    ("Skużani, fejn hi l-pjazza?", "Excuse me, where is the square?"),
    ("Imxi dritt.", "Go straight on."),
    ("Dur fuq il-lemin.", "Turn right."),
    ("Hija 'l hemm, ħdejn il-bank.", "It's over there, next to the bank."),
])
c.L(59, "Everyday Questions", "Mistoqsijiet ta' kuljum", [
    ("X'ħin hu?", "What time is it?"),
    ("X'tixtieq tixrob?", "What would you like to drink?"),
    ("Fejn hi t-tojlit?", "Where is the toilet?"),
    ("Meta tibda l-lezzjoni?", "When does the lesson start?"),
])
c.L(60, "Review: Question Words", "Reviżjoni: il-mistoqsijiet", [
    ("Min, x', fejn, meta?", "Who, what, where, when?"),
    ("Għaliex, kif, kemm, liema?", "Why, how, how much, which?"),
    ("Fejn toqgħod u x'taħdem?", "Where do you live and what do you do?"),
    ("Mistoqsija tajba!", "Good question!"),
])

c.T("a1-modals", "Can, Want, Must: nista', irrid, għandi",
    "nista' + verb (I can) · irrid + verb (I want) · għandi + verb (I should) · nixtieq (I'd like) · negative: ma nistax, ma rridx",
    "Maltese joins two verbs directly, both in the present: Nista' niġi (I can come), Irrid niekol (I want to eat). Both verbs change for the person: Tista' tiġi? (Can you come?), Irid jiekol (He wants to eat). "
    "The main helpers are nista' (I can), irrid (I want, also 'I must'), għandi + verb (I should: Għandi mmur, I should go) and nixtieq (I'd like, the polite word for ordering and asking). "
    "To ask permission: Nista' nidħol? (May I come in?). The negatives are ma nistax and ma rridx.",
    "Nixtieq is the polite way to ask in a shop or café: Nixtieq kafè is softer than Irrid kafè.",
    [("A", "Tista' tiġi għada?", "Can you come tomorrow?"),
     ("B", "Le, ma nistax. Irrid naħdem.", "No, I can't. I have to work."),
     ("A", "U nhar is-Sibt?", "And on Saturday?"),
     ("B", "Is-Sibt iva!", "Saturday, yes!")])

c.L(61, "I Can", "Nista'", [
    ("Nista' ngħum.", "I can swim."),
    ("Tista' tgħinni?", "Can you help me?"),
    ("Hi tista' ssuq.", "She can drive."),
    ("Ma nistax niġi llum.", "I can't come today."),
], topic="a1-modals")
c.L(62, "I Must", "Irrid", [
    ("Irrid immur ix-xogħol.", "I have to go to work."),
    ("Irridu nixtru l-ħalib.", "We have to buy milk."),
    ("Għandi mmur id-dar.", "I should go home."),
    ("Għandek tistrieħ.", "You should rest."),
])
c.L(63, "I Want", "Irrid", [
    ("Irrid niekol.", "I want to eat."),
    ("Trid tixrob xi ħaġa?", "Do you want to drink something?"),
    ("It-tfal iridu jilagħbu.", "The children want to play."),
    ("Ma rridx norqod.", "I don't want to sleep."),
])
c.L(64, "I'd Like", "Nixtieq", [
    ("Nixtieq ilma, jekk jogħġbok.", "I'd like water, please."),
    ("Nixtieq nara l-Mdina.", "I'd like to see Mdina."),
    ("X'tixtieq tiekol?", "What would you like to eat?"),
    ("Nixtieq ħobża, grazzi.", "I'd like a loaf, thanks."),
])
c.L(65, "May I?", "Nista'?", [
    ("Nista' nidħol?", "May I come in?"),
    ("Nista' noqgħod hawn?", "May I sit here?"),
    ("Iva, ejja.", "Yes, come."),
    ("Hawn ma tistax tpejjep.", "You can't smoke here."),
])
c.L(66, "Two Helpers Together", "Żewġ verbi", [
    ("Irrid nitgħallem insuq.", "I want to learn to drive."),
    ("Nixtieq nitgħallem ngħum.", "I'd like to learn to swim."),
    ("Irrid nibda naħdem kmieni.", "I have to start working early."),
    ("Tista' tibda għada.", "You can start tomorrow."),
])
c.L(67, "Saying No with Helpers", "Ma nistax", [
    ("Ma nistax norqod.", "I can't sleep."),
    ("Ma tistax tidħol.", "You can't come in."),
    ("Ma jridx jiekol.", "He doesn't want to eat."),
    ("Ma rridux nitilqu.", "We don't want to leave."),
])
c.L(68, "Asking About Abilities", "Taf?", [
    ("Taf tgħum?", "Can you swim?"),
    ("Taf issuq?", "Can you drive?"),
    ("Taf titkellem bil-Malti?", "Can you speak Maltese?"),
    ("Iva, naf ftit.", "Yes, I know a little."),
])
c.L(69, "Talking About Duties", "Id-dmirijiet", [
    ("Kuljum irrid insajjar.", "Every day I have to cook."),
    ("It-tfal iridu jmorru l-iskola.", "The children have to go to school."),
    ("Għandna nnaddfu d-dar.", "We should clean the house."),
    ("Il-Ħadd ma rridx naħdem.", "On Sunday I don't have to work."),
])
c.L(70, "Review: Helper Verbs", "Reviżjoni: nista', irrid", [
    ("Nista', irrid, nixtieq.", "I can, I want, I'd like."),
    ("Nista' nħallas?", "Can I pay?"),
    ("Trid tiġi miegħi?", "Do you want to come with me?"),
    ("Iva, nixtieq ħafna!", "Yes, I'd love to!"),
])

c.T("a1-numbers", "Numbers, Time and Age",
    "1 wieħed/waħda · 2 tnejn (żewġ before a noun) · 3 tlieta · 4 erbgħa · 5 ħamsa · 6 sitta · 7 sebgħa · 8 tmienja · 9 disgħa · 10 għaxra · 11 ħdax · 12 tnax · 20 għoxrin · 100 mija",
    "Counting on its own: wieħed, tnejn, tlieta, erbgħa, ħamsa, sitta, sebgħa, tmienja, disgħa, għaxra. "
    "Before a noun the numbers 2 to 10 get shorter and the noun is plural: żewġ kotba (2 books), tliet snin (3 years), ħames ewro (5 euros), għaxar minuti (10 minutes). "
    "From 11 up the noun is singular: ħdax-il sena (11 years), għoxrin sena (20 years). "
    "Time uses the article: is-siegħa (one o'clock), is-sagħtejn (two o'clock), it-tlieta (three o'clock), it-tlieta u nofs (half past three). "
    "Age uses għandi: Għandi tletin sena (I'm thirty).",
    "Wieħed is masculine and waħda feminine: ktieb wieħed, karozza waħda.",
    [("A", "X'ħin hu?", "What time is it?"),
     ("B", "Il-ħamsa u kwart.", "A quarter past five."),
     ("A", "Mela, ħa mmorru!", "Then let's go!")])

c.L(71, "Counting from One to Ten", "Wieħed sa għaxra", [
    ("Wieħed, tnejn, tlieta.", "One, two, three."),
    ("Erbgħa, ħamsa, sitta.", "Four, five, six."),
    ("Sebgħa, tmienja, disgħa, għaxra.", "Seven, eight, nine, ten."),
    ("Għandi żewġ qtates.", "I have two cats."),
], topic="a1-numbers")
c.L(72, "Bigger Numbers", "Numri akbar", [
    ("Ħdax, tnax, għoxrin.", "Eleven, twelve, twenty."),
    ("Fil-klassi hawn għoxrin student.", "There are twenty students in the class."),
    ("Il-ktieb jiswa tletin ewro.", "The book costs thirty euros."),
    ("Mija u elf.", "A hundred and a thousand."),
])
c.L(73, "Telling the Time", "X'ħin hu?", [
    ("Is-siegħa.", "It's one o'clock."),
    ("Is-sagħtejn u nofs.", "It's half past two."),
    ("It-tlieta u kwart.", "It's a quarter past three."),
    ("Is-sitta nieqes kwart.", "It's a quarter to six."),
])
c.L(74, "Schedules", "Il-ħinijiet", [
    ("Il-ħanut jiftaħ fit-tmienja.", "The shop opens at eight."),
    ("Il-karozza tal-linja titlaq fid-disgħa.", "The bus leaves at nine."),
    ("Nibda naħdem fid-disgħa u nofs.", "I start work at half past nine."),
    ("Nieklu fis-siegħa.", "We have lunch at one o'clock."),
])
c.L(75, "Days of the Week", "Il-ġranet tal-ġimgħa", [
    ("Illum it-Tnejn.", "Today is Monday."),
    ("Il-Ġimgħa mmur il-baħar.", "On Friday I go to the beach."),
    ("Is-Sibt u l-Ħadd ma naħdimx.", "On Saturday and Sunday I don't work."),
    ("Liema jum hu llum?", "What day is it today?"),
])
c.save()
