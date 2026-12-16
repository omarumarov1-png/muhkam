from author import Course
c = Course("b2plus", "b2plus-1")

c.T("b2plus-being", "'To Be' in Depth: huwa, qiegħed, kien and Participles",
    "present: no verb or huwa / hija / huma · location: qiegħed / qiegħda / qegħdin · past and future: kien, ikun · state: participle (miftuħ, magħluq)",
    "Spanish splits 'to be' into ser and estar; Maltese works differently. In the present, there is often no verb at all: id-dar kbira (the house is big). "
    "A pronoun can act as the link, especially in formal or longer sentences: Malta hija gżira, il-problema hija l-prezz. "
    "For where someone or something is, qiegħed (m.), qiegħda (f.) and qegħdin (pl.) are common: qiegħed id-dar (he's at home). Its short form qed marks the progressive: qed jaqra (he's reading). "
    "A resulting state uses a participle: il-bieb miftuħ (the door is open), il-ħanut magħluq (the shop is closed). "
    "Past and future use the verb kien / ikun: kien għajjien (he was tired), ikun hawn għada (he'll be here tomorrow).",
    "Huwa as a link is the pronoun 'he': in il-ktieb huwa tiegħi, 'the book, it is mine'.",
    [("A", "Fejn qiegħed Pawlu?", "Where's Paul?"),
     ("B", "Qiegħed fl-uffiċċju, imma qed ikellem lill-kap.", "He's in the office, but he's talking to the boss."),
     ("A", "Il-bieb tal-uffiċċju magħluq?", "Is the office door closed?"),
     ("B", "Iva. Ikun lest f'għaxar minuti.", "Yes. He'll be done in ten minutes.")])

c.L(1, "Adjectives in Context", "Aġġettivi fil-kuntest", [
    ("Dan il-ktieb tajjeb ħafna.", "This book is very good."),
    ("Il-kafè llum mhux tajjeb daqs ta' ilbieraħ.", "The coffee today isn't as good as yesterday's."),
    ("Ħuk dejjem daqshekk kwiet?", "Is your brother always so quiet?"),
    ("Le, illum biss qiegħed kwiet għax għajjien.", "No, he's only quiet today because he's tired."),
], topic="b2plus-being")
c.L(2, "States and Traits", "Stati u karattru", [
    ("Marija persuna ferħana min-natura tagħha.", "Marija is a cheerful person by nature."),
    ("Illum, madankollu, tidher għajjiena.", "Today, however, she seems tired."),
    ("Ir-raġel ta' ħdejna dejjem inkwetat.", "The man next door is always worried."),
    ("Jien m'iniex inkwetat; biss għajjien.", "I'm not worried; just tired."),
])
c.L(3, "Appearance and Change", "Kif jidher u kif inbidel", [
    ("Kemm kbirt! L-aħħar darba kont tifel żgħir.", "How you've grown! Last time you were a small boy."),
    ("In-nanna tidher iżgħar minn sninha.", "Grandma looks younger than her age."),
    ("Il-belt inbidlet ħafna minn meta kont hawn.", "The city has changed a lot since I was here."),
    ("Il-ħajt li kien abjad issa sar griż.", "The wall that was white has now turned grey."),
])
c.L(4, "Location: qiegħed", "Fejn qiegħed", [
    ("Il-ktieb qiegħed fuq il-mejda.", "The book is on the table."),
    ("Ommi qiegħda l-kċina.", "My mother is in the kitchen."),
    ("It-tfal qegħdin il-ġnien.", "The children are in the garden."),
    ("Fejn qiegħda l-istazzjon tal-karozzi tal-linja?", "Where is the bus station?"),
])
c.L(5, "Origin, Material and Ownership", "Minn fejn, minn xiex, ta' min", [
    ("Dan l-inbid huwa minn Għawdex.", "This wine is from Gozo."),
    ("Il-gallariji Maltin huma tal-injam.", "Maltese balconies are made of wood."),
    ("Id-dar il-kbira hija tal-familja Vella.", "The big house belongs to the Vella family."),
    ("Il-ħitan tal-Imdina huma tal-ġebla.", "Mdina's walls are made of stone."),
])
c.L(6, "The Progressive: qed", "Qed nagħmel", [
    ("X'qed tagħmel? Qed insajjar.", "What are you doing? I'm cooking."),
    ("It-tfal qed jilagħbu barra.", "The children are playing outside."),
    ("Qed nistennew il-karozza tal-linja għal nofs siegħa.", "We've been waiting for the bus for half an hour."),
    ("Kont qed norqod meta daqq it-telefon.", "I was sleeping when the phone rang."),
])
c.L(7, "Resulting States: Participles", "Il-bieb miftuħ", [
    ("Il-bieb miftuħ; min ħallieh hekk?", "The door is open; who left it like that?"),
    ("Il-ħwienet magħluqa nhar ta' Ħadd.", "The shops are closed on Sunday."),
    ("L-ittra diġà miktuba; irrid biss nibgħat.", "The letter is already written; I only need to send it."),
    ("Il-kmamar diġà imnaddfa għall-mistednin.", "The rooms are already cleaned for the guests."),
])
c.L(8, "Emotional States", "Kif inħossni", [
    ("Illum qiegħed ferħan ħafna.", "Today I'm very happy."),
    ("Kienet irrabjata għax ħadd ma ċempel.", "She was angry because nobody called."),
    ("Ninsab inkwetat dwar l-eżami ta' għada.", "I'm worried about tomorrow's exam."),
    ("Kulħadd kien sorpriż bl-aħbar.", "Everyone was surprised by the news."),
])
c.L(9, "Events and Time", "Avvenimenti u ħin", [
    ("Il-festa se tkun nhar is-Sibt fil-pjazza.", "The party will be on Saturday in the square."),
    ("Il-kunċert kien fit-teatru l-qadim.", "The concert was at the old theatre."),
    ("Illum it-Tnejn, l-għaxra ta' Marzu.", "Today is Monday, the tenth of March."),
    ("Is-sagħtejn diġà; irridu nitilqu.", "It's already two o'clock; we have to leave."),
])
c.L(10, "Review: 'To Be' in Maltese", "Reviżjoni: kien, qiegħed, huwa", [
    ("Il-Belt Valletta hija l-kapitali ta' Malta.", "Valletta is the capital of Malta."),
    ("Illum il-Belt qiegħda mimlija turisti.", "Today Valletta is full of tourists."),
    ("Il-mużew magħluq għax-xogħlijiet.", "The museum is closed for works."),
    ("Għada jkun miftuħ mill-ġdid.", "Tomorrow it will be open again."),
])

c.T("b2plus-perfects", "Compound Time: kont għamilt, se nkun għamilt, ikun għamel",
    "pluperfect: kont + perfect · future perfect: se nkun + perfect · would have: kont + perfect after kieku · probability: ikun + perfect",
    "Maltese builds Spanish-style compound tenses from 'to be' plus a perfect verb. "
    "Pluperfect: meta wasalt, kienu telqu (when I arrived, they had left). "
    "Future perfect: sa Ġunju se nkun spiċċajt (by June I'll have finished). "
    "Would have: kieku ġejt, kont rajtu (if you had come, you would have seen him). "
    "Probability about the past uses ikun / tkun + perfect: ikun nesa (he must have forgotten), tkun waslet (she has probably arrived).",
    "The ikun + perfect construction is very common in speech for guesses: Fejn hu? — Ikun telaq. (He's probably left.)",
    [("A", "Għaliex Marija ma ġietx?", "Why didn't Marija come?"),
     ("B", "Tkun insiet. Kienet għajjiena ħafna.", "She must have forgotten. She was very tired."),
     ("A", "Jew forsi kienet diġà ħarġet meta ċempilt.", "Or maybe she had already gone out when I called.")])

c.L(11, "Will Have Done", "Se nkun lest", [
    ("Sa tmiem is-sena se nkun ħallast id-djun kollha.", "By the end of the year I'll have paid off all the debts."),
    ("Meta tasal, aħna se nkunu lestejna l-ikel.", "When you arrive, we'll have finished preparing the food."),
    ("Sal-2030, il-belt se tkun inbidlet għal kollox.", "By 2030, the city will have changed completely."),
    ("Sa għada filgħodu, ix-xita se tkun waqfet.", "By tomorrow morning, the rain will have stopped."),
], topic="b2plus-perfects")
c.L(12, "Would Have Done", "Kont għamilt", [
    ("Kieku kont naf, kont ġejt kmieni.", "If I had known, I would have come early."),
    ("Kieku ma kienx hemm it-traffiku, konna wasalna fil-ħin.", "If there hadn't been the traffic, we would have arrived on time."),
    ("Jien kont għedtlu l-verità.", "I would have told him the truth."),
    ("Hi kienet aċċettat l-offerta, imma ma kellhiex il-ħin.", "She would have accepted the offer, but she didn't have the time."),
])
c.L(13, "Perfects in Sequence", "Wara xulxin", [
    ("Meta wasalt l-istazzjon, il-ferrovija kienet diġà telqet.", "When I got to the station, the train had already left."),
    ("Illum diġà kilt; għada se nkun kilt qabel ma toħroġ.", "Today I've already eaten; tomorrow I'll have eaten before you go out."),
    ("Kieku stennejt, kont tara lil Marija.", "If you had waited, you would have seen Marija."),
    ("Kull darba li niġi, int tkun diġà ħriġt.", "Every time I come, you've already gone out."),
])
c.L(14, "Perfects in Storytelling", "Ngħidu storja", [
    ("Dak il-lejl, ix-xita kienet ilha tagħmel sigħat.", "That night, the rain had been falling for hours."),
    ("Ħadd ma kien induna li l-bieb kien miftuħ.", "Nobody had noticed that the door was open."),
    ("Meta l-pulizija waslu, il-ħalliel kien diġà ħarab.", "When the police arrived, the thief had already escaped."),
    ("Iżda kien ħalla warajh il-kappell tiegħu.", "But he had left his hat behind."),
])
c.L(15, "Deadlines and the Future Perfect", "Sa meta?", [
    ("Sa nhar il-Ġimgħa se nkunu bgħatna r-rapport.", "By Friday we'll have sent the report."),
    ("Il-klijent se jkun irċieva l-prodott sa tmiem ix-xahar.", "The client will have received the product by the end of the month."),
    ("Jekk ma nibdewx illum, ma nkunux lestejna fil-ħin.", "If we don't start today, we won't have finished on time."),
    ("Sa dik id-data, it-tim kollu se jkun ħa t-taħriġ.", "By that date, the whole team will have received the training."),
])
c.L(16, "Regrets", "Kieku biss", [
    ("Kieku kont aktar paċenzjuż, ma konniex niġġieldu.", "If I had been more patient, we wouldn't have argued."),
    ("Kont ngħid il-verità, kieku kelli ċ-ċans.", "I would have told the truth, if I'd had the chance."),
    ("Kieku ma tlaqtx dak ix-xogħol, illum kont inkun maniġer.", "If I hadn't left that job, today I'd be a manager."),
    ("Iżda ma nistax nerġa' lura.", "But I can't go back."),
])
c.L(17, "Perfects with Wishes", "Xewqat tal-passat", [
    ("Nixtieq li kont tgħallimt il-pjanu meta kont żgħir.", "I wish I had learned the piano when I was small."),
    ("Kemm nixtieq li ma kontx għedt dak il-kliem!", "How I wish I hadn't said those words!"),
    ("Nittama li l-pakkett wasal sew.", "I hope the parcel has arrived safely."),
    ("Ma naħsibx li qatt raw xi ħaġa simili.", "I don't think they have ever seen anything similar."),
])
c.L(18, "Guessing About the Past", "Ikun ġara", [
    ("Il-bieb magħluq; ikunu telqu.", "The door is closed; they must have left."),
    ("Ma wieġbet xejn; tkun qed torqod.", "She didn't answer at all; she must be sleeping."),
    ("Ikun nesa, ma jkunx għamilha apposta.", "He must have forgotten, he won't have done it on purpose."),
    ("Ix-xemx tidher; tkun waqfet ix-xita.", "The sun is out; the rain must have stopped."),
])
c.L(19, "Perfects in Formal Writing", "Fil-kitba formali", [
    ("Il-kumitat kien diġà ddeċieda qabel il-laqgħa.", "The committee had already decided before the meeting."),
    ("Sa dik id-data, l-applikazzjonijiet kollha se jkunu ġew eżaminati.", "By that date, all applications will have been examined."),
    ("Kieku r-regoli ġew segwiti, l-inċident ma kienx iseħħ.", "Had the rules been followed, the incident would not have occurred."),
    ("Ir-rapport ikun ġie ppubblikat sa tmiem is-sena.", "The report will have been published by the end of the year."),
])
c.L(20, "Review: Compound Time", "Reviżjoni: il-ħinijiet komposti", [
    ("Meta bdejt nitgħallem il-Malti, kont diġà għext hawn sentejn.", "When I started learning Maltese, I had already lived here two years."),
    ("Kieku bdejt qabel, issa kont inkun nitkellem aħjar.", "If I had started earlier, now I'd be speaking better."),
    ("Sa sena oħra se nkun lestejt il-kors kollu.", "In another year I'll have finished the whole course."),
    ("U nkun tgħallimt ħafna mill-iżbalji tiegħi.", "And I'll have learned a lot from my mistakes."),
])

c.T("b2plus-nouns", "Making Nouns: Verbal Nouns, -zzjoni, -ment and -ija",
    "Semitic verbal nouns (kiteb → kitba, bena → bini) · Romance -zzjoni (organizza → organizzazzjoni) · -ment (żvilupp, ftehim) · abstract -ija / -ità (ħbiberija, responsabbiltà)",
    "Formal Maltese packs ideas into nouns. Semitic verbs have their own verbal nouns, often learned one by one: kiteb (wrote) → kitba (writing), bena (built) → bini (building), qara (read) → qari (reading), tgħallem (learned) → tagħlim (learning). "
    "Romance verbs make nouns in -zzjoni, matching English -tion: organizza → organizzazzjoni, ikkomunika → komunikazzjoni. "
    "Abstract nouns come from adjectives with -ija (ħabib → ħbiberija, sabiħ → sbuħija) or -ità (responsabbli → responsabbiltà). "
    "Compare: il-gvern iddeċieda li jibni (the government decided to build) and id-deċiżjoni tal-gvern dwar il-bini (the government's decision on the building).",
    "Many Semitic verbal nouns follow the pattern of the root with a different vowel shape, but there is no single rule — learn each with its verb.",
    [("A", "Rajt ir-rapport dwar l-organizzazzjoni l-ġdida?", "Did you see the report on the new organisation?"),
     ("B", "Iva. Jitkellem ħafna dwar l-iżvilupp u t-tagħlim.", "Yes. It talks a lot about development and learning."),
     ("A", "Imma ftit dwar l-implimentazzjoni.", "But little about implementation.")])

c.L(21, "Nouns in -zzjoni", "Nomi bħal organizzazzjoni", [
    ("L-organizzazzjoni tal-avveniment ħadet xhur.", "The organisation of the event took months."),
    ("Il-komunikazzjoni bejn id-dipartimenti hija essenzjali.", "Communication between departments is essential."),
    ("Il-preżentazzjoni tiegħek kienet ċara ħafna.", "Your presentation was very clear."),
    ("L-informazzjoni kollha tinsab fuq is-sit.", "All the information is on the website."),
], topic="b2plus-nouns")
c.L(22, "Semitic Verbal Nouns", "Nomi mill-verbi", [
    ("Il-kitba hija l-passjoni tiegħi.", "Writing is my passion."),
    ("Il-bini tal-pont ħa tliet snin.", "The building of the bridge took three years."),
    ("Il-qari jiftaħ moħħ il-bniedem.", "Reading opens a person's mind."),
    ("It-tagħlim tal-lingwi jibda mill-iskola primarja.", "Language teaching starts from primary school."),
])
c.L(23, "Abstract Nouns", "Nomi astratti", [
    ("Il-ħbiberija tagħna ilha għoxrin sena.", "Our friendship has lasted twenty years."),
    ("Is-sbuħija tal-gżira tattira ħafna turisti.", "The beauty of the island attracts many tourists."),
    ("Ir-responsabbiltà hija ta' kulħadd.", "The responsibility belongs to everyone."),
    ("Il-libertà mhix xi ħaġa li tingħata darba għal dejjem.", "Freedom isn't something given once and for all."),
])
c.L(24, "Formal vs Informal Phrasing", "Formali u informali", [
    ("Informali: Il-gvern se jibni sptar ġdid.", "Informal: The government will build a new hospital."),
    ("Formali: Il-bini ta' sptar ġdid huwa prijorità tal-gvern.", "Formal: The construction of a new hospital is a government priority."),
    ("Informali: Ma ġewx għax kienet ix-xita.", "Informal: They didn't come because it was raining."),
    ("Formali: In-nuqqas ta' attendenza kien minħabba l-maltemp.", "Formal: The absence was due to the bad weather."),
])
c.L(25, "Reading Formal Documents", "Dokumenti formali", [
    ("L-applikazzjoni għandha tiġi sottomessa sal-aħħar tax-xahar.", "The application must be submitted by the end of the month."),
    ("Id-dokumenti meħtieġa huma elenkati hawn taħt.", "The required documents are listed below."),
    ("Kull bidla fl-indirizz għandha tiġi rrappurtata lill-uffiċċju minnufih.", "Any change of address must be reported to the office immediately."),
    ("Għal aktar informazzjoni, ikkuntattja lill-uffiċċju.", "For more information, contact the office."),
])
c.save()
