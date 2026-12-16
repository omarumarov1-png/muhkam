from author import Course
c = Course("b1plus", "b1plus-1")

c.T("b1plus-future", "The Future in Depth: se, ħa and jkun",
    "se / ħa + present · se jkun + past (will have done) · jkun + adjective (will be)",
    "Se (also sa, ser) and the spoken ħa both put an ordinary present verb into the future: se nibdew (we'll start), ħa nara (I'll see). "
    "For 'will be', Maltese uses the present of 'to be', jkun (he/it), tkun (she/you), nkun (I), nkunu (we), jkunu (they), often without se: "
    "għada nkun Għawdex (tomorrow I'll be in Gozo). Se jkun + a past verb gives 'will have done': sa Ġunju se nkun spiċċajt (by June I'll have finished). "
    "Forsi (maybe), żgur (surely) and probabbli (probably) colour a prediction.",
    "Ħa comes from the verb ħa 'he took' and is mostly spoken; in writing se is more usual.",
    [("A", "Meta se tispiċċa l-kors?", "When will you finish the course?"),
     ("B", "Sa Ġunju se nkun spiċċajt kollox.", "By June I'll have finished everything."),
     ("A", "U wara?", "And after that?"),
     ("B", "Forsi nfittex xogħol barra.", "Maybe I'll look for work abroad.")])

c.L(1, "Predictions About Tomorrow", "X'se jiġri għada", [
    ("Għada probabbli se tagħmel ix-xita.", "Tomorrow it will probably rain."),
    ("It-tim tagħna żgur se jirbaħ il-logħba.", "Our team will surely win the match."),
    ("Il-prezzijiet se jibqgħu jogħlew.", "Prices will keep going up."),
    ("Ma naħsibx li se jkun hemm ħafna nies.", "I don't think there will be many people."),
], topic="b1plus-future")
c.L(2, "Personal Plans and Promises", "Pjanijiet u wegħdiet", [
    ("Il-ġimgħa d-dieħla se nibda d-dieta.", "Next week I'll start the diet."),
    ("Se nkun hemm fil-ħin, tinkwetax.", "I'll be there on time, don't worry."),
    ("Ħa nara x'nista' nagħmel.", "I'll see what I can do."),
    ("Mhux se ninsa dak li għamilt għalija.", "I won't forget what you did for me."),
])
c.L(3, "Will Have Done", "Se nkun għamilt", [
    ("Sa Ġunju se nkun spiċċajt l-università.", "By June I'll have finished university."),
    ("Meta tasal, aħna se nkunu kilna.", "When you arrive, we'll have eaten."),
    ("Sas-sena d-dieħla se jkunu bnew il-pont.", "By next year they'll have built the bridge."),
    ("Sa filgħaxija se nkun lestejt ir-rapport.", "By the evening I'll have finished the report."),
])
c.L(4, "Probability and Speculation", "Probabbiltà", [
    ("Fejn hu Pawlu? Forsi jkun għadu fix-xogħol.", "Where is Paul? Maybe he's still at work."),
    ("Ikun fit-traffiku, żgur.", "He must be in the traffic, surely."),
    ("Probabbli tkun għajjiena wara l-vjaġġ.", "She's probably tired after the trip."),
    ("Ma nafx, forsi nesa.", "I don't know, maybe he forgot."),
])
c.L(5, "Future Consequences", "Konsegwenzi", [
    ("Jekk ma taqrax, ma tgħaddix mill-eżami.", "If you don't study, you won't pass the exam."),
    ("Jekk nitilqu tard, se nitilfu l-vapur.", "If we leave late, we'll miss the ferry."),
    ("Jekk tkompli tpejjep, se timrad.", "If you keep smoking, you'll get ill."),
    ("Jekk niffrankaw, sa sentejn nixtru dar.", "If we save, in two years we'll buy a house."),
])
c.L(6, "Career and Future Goals", "Il-karriera", [
    ("Fi ħames snin se jkolli kumpanija tiegħi.", "In five years I'll have my own company."),
    ("Se nkompli nistudja biex insir maniġer.", "I'll keep studying to become a manager."),
    ("Oħti se tibda taħdem bħala avukata.", "My sister will start working as a lawyer."),
    ("Ma nafx fejn se nkun għaxar snin oħra.", "I don't know where I'll be in ten years."),
])
c.L(7, "Weather and Seasons", "It-temp", [
    ("Il-ġimgħa d-dieħla se jagħmel il-kesħa.", "Next week it will be cold."),
    ("Ir-riħ se jkun qawwi fil-lejl.", "The wind will be strong at night."),
    ("Is-sajf li ġej se jkun sħun ħafna.", "The coming summer will be very hot."),
    ("Il-vapuri jistgħu ma jitilqux jekk il-baħar ikun imqalleb.", "The ferries may not leave if the sea is rough."),
])
c.L(8, "Future in Relationships", "Il-futur flimkien", [
    ("Is-sena d-dieħla se niżżewġu.", "Next year we're going to get married."),
    ("Se nixtru dar żgħira f'raħal kwiet.", "We'll buy a small house in a quiet village."),
    ("Forsi jkollna t-tfal wara ftit snin.", "Maybe we'll have children after a few years."),
    ("Dejjem se nkun miegħek.", "I'll always be with you."),
])
c.L(9, "Technology's Future", "It-teknoloġija tal-futur", [
    ("Il-karozzi se jsuqu waħedhom.", "Cars will drive themselves."),
    ("Ħafna xogħlijiet se jinbidlu.", "Many jobs will change."),
    ("It-tobba se jużaw il-kompjuters biex jagħrfu l-mard.", "Doctors will use computers to recognise illnesses."),
    ("Ħadd ma jaf eżattament x'se jiġri.", "Nobody knows exactly what will happen."),
])
c.L(10, "Review: The Future", "Reviżjoni: il-futur", [
    ("Għada nkun Għawdex il-ġurnata kollha.", "Tomorrow I'll be in Gozo all day."),
    ("Se nżur lin-nanna u nieklu flimkien.", "I'll visit grandma and we'll eat together."),
    ("Sa filgħaxija se nkun lura.", "By the evening I'll be back."),
    ("Jekk ikun hemm problema, ċempel.", "If there's a problem, call."),
])

c.T("b1plus-conditional", "Would: kieku and kont + Present",
    "kieku + kont + present (would) · nixtieq / jaqbel (polite) · kieku kont + past (would have)",
    "'Would' is made with kont (the past of 'to be') and an ordinary present verb: kont immur (I would go), kienet tgħin (she would help). "
    "Kieku introduces an unreal 'if': kieku kelli l-flus, kont nixtri dar (if I had the money, I would buy a house). "
    "For politeness Maltese mostly uses nixtieq (I'd like) and tista' (could you): nixtieq nibbukkja, tista' tgħinni? "
    "Kieku with a past verb looks back: kieku kont naf, kont niġi (if I had known, I would have come).",
    "Kieku alone also means 'if only' or 'otherwise': kieku! (if only!).",
    [("A", "X'kont tagħmel kieku tirbaħ il-lotterija?", "What would you do if you won the lottery?"),
     ("B", "Kieku nirbaħ, kont nixtri dar f'Għawdex.", "If I won, I'd buy a house in Gozo."),
     ("A", "U x-xogħol?", "And work?"),
     ("B", "Kont nieqaf naħdem, żgur!", "I'd stop working, for sure!")])

c.L(11, "Polite Requests", "Talbiet edukati", [
    ("Tista' tgħidli fejn hi l-istazzjon?", "Could you tell me where the station is?"),
    ("Nixtieq nibbukkja mejda għal tnejn.", "I'd like to book a table for two."),
    ("Ma jimpurtax jekk niftaħ it-tieqa?", "Would you mind if I opened the window?"),
    ("Ikun possibbli li nħallas bil-karta?", "Would it be possible to pay by card?"),
], topic="b1plus-conditional")
c.L(12, "Hypothetical Situations", "Kieku", [
    ("Kieku kelli aktar ħin, kont nitgħallem il-pjanu.", "If I had more time, I'd learn the piano."),
    ("Kieku kont sinjur, kont nivvjaġġa d-dinja kollha.", "If I were rich, I'd travel the whole world."),
    ("Kieku ma kienx hemm ix-xita, konna noħorġu.", "If it weren't raining, we'd go out."),
    ("X'kont tagħmel kieku kont fil-post tiegħi?", "What would you do if you were in my place?"),
])
c.L(13, "Giving Advice with 'would'", "Pariri", [
    ("Kieku kont int, kont nitkellem miegħu.", "If I were you, I'd talk to him."),
    ("Jien ma kontx naċċetta dik l-offerta.", "I wouldn't accept that offer."),
    ("Ikun aħjar kieku tistrieħ ftit.", "It would be better if you rested a little."),
    ("Kieku kont minnek, kont immur għand it-tabib.", "If I were you, I'd go to the doctor."),
])
c.L(14, "Reported Plans in the Past", "Kien qal li...", [
    ("Qalli li kien se jiġi, imma ma ġiex.", "He told me he would come, but he didn't."),
    ("Kienet wegħdet li se ċċempel.", "She had promised she would call."),
    ("Ħsibt li se tagħmel ix-xemx.", "I thought it would be sunny."),
    ("Kulħadd kien jaħseb li se nitilfu.", "Everyone thought we would lose."),
])
c.L(15, "Imagining a Different Life", "Ħajja oħra", [
    ("Kieku twelidt mitt sena ilu, kont inkun sajjied.", "If I had been born a hundred years ago, I'd be a fisherman."),
    ("Kieku kont ngħix fil-muntanji, kont nimxi kuljum.", "If I lived in the mountains, I'd walk every day."),
    ("Kieku ma kontx ġejt Malta, ma kontx niltaqa' miegħek.", "If I hadn't come to Malta, I wouldn't have met you."),
    ("Xi drabi naħseb kif kienet tkun ħajti.", "Sometimes I think about how my life would be."),
])
c.L(16, "Expressing Preferences Politely", "Preferenzi", [
    ("Nippreferi nibqa' d-dar illejla.", "I'd rather stay home tonight."),
    ("Kieku nista' nagħżel, nagħżel il-baħar.", "If I could choose, I'd choose the sea."),
    ("Għalija l-istess, kif tixtieq int.", "It's the same to me, as you wish."),
    ("Nixtieq aħjar kafè milli te.", "I'd rather have coffee than tea."),
])
c.L(17, "Speculating About the Past", "Forsi...", [
    ("Forsi kien ma semax it-telefon.", "Maybe he didn't hear the phone."),
    ("Kieku kien jaf, kien jgħidilna.", "If he had known, he would have told us."),
    ("Probabbli kienet għajjiena wisq biex tiġi.", "She was probably too tired to come."),
    ("Seta' kien żball.", "It could have been a mistake."),
])
c.L(18, "Making Suggestions", "Suġġerimenti", [
    ("X'taħseb kieku mmorru l-baħar?", "What do you think about going to the beach?"),
    ("Ma jkunx aħjar jekk nitilqu kmieni?", "Wouldn't it be better if we left early?"),
    ("Għaliex ma nippruvawx restorant ġdid?", "Why don't we try a new restaurant?"),
    ("Nistgħu nimxu minflok nieħdu l-karozza.", "We could walk instead of taking the car."),
])
c.L(19, "Wishes and Regrets", "Xewqat", [
    ("Kieku kont qrajt aktar meta kont żgħir!", "If only I had studied more when I was young!"),
    ("Nixtieq li kont naf nitkellem bl-Għarbi.", "I wish I could speak Arabic."),
    ("Kieku ma kontx għedt dak il-kliem.", "If only I hadn't said those words."),
    ("Kieku stajt, kont nerġa' lura fiż-żmien.", "If I could, I'd go back in time."),
])
c.L(20, "Review: Conditional", "Reviżjoni: kieku", [
    ("Kieku kelli ġimgħa oħra, kont inżur Għawdex.", "If I had another week, I'd visit Gozo."),
    ("Imma rrid immur lura għax-xogħol.", "But I have to go back to work."),
    ("Is-sena d-dieħla nixtieq nibqa' aktar.", "Next year I'd like to stay longer."),
    ("Kieku kien jiddependi minni, kont nibqa' għal dejjem.", "If it depended on me, I'd stay forever."),
])

c.T("b1plus-passive", "The Passive: ġie + Participle and in- Verbs",
    "ġie / ġiet / ġew + participle (mibni, miktub) · in-/t- verb forms (inbena, inkiteb, ttieħed)",
    "Maltese has two passives. The first uses ġie (came) with a participle: ġie mibni (it was built), ġiet magħżula (she was chosen), ġew arrestati (they were arrested). "
    "The second is a separate verb form with n- or t-: bena (he built) → inbena (it was built), kiteb → inkiteb (was written), ħa → ttieħed (was taken). "
    "Both are common in news and signs. 'By' is minn: il-ktieb inkiteb minn Dun Karm.",
    "Participles of three-letter roots usually follow the pattern m_ _i_: miktub (written), mibni (built), magħluq (closed), miftuħ (open).",
    [("A", "Meta nbniet il-Belt Valletta?", "When was Valletta built?"),
     ("B", "Bdiet tinbena fl-1566, wara l-Assedju.", "It began to be built in 1566, after the Siege."),
     ("A", "U min iddisinja l-belt?", "And who designed the city?"),
     ("B", "Ġiet iddisinjata minn inġinier Taljan.", "It was designed by an Italian engineer.")])

c.L(21, "Formal Passive with ġie", "Il-passiv b'ġie", [
    ("Il-proġett ġie approvat mill-gvern.", "The project was approved by the government."),
    ("Il-pulizija ġiet infurmata dwar l-inċident.", "The police were informed about the accident."),
    ("Il-ħabsin ġew meħlusa wara sena.", "The prisoners were released after a year."),
    ("Ir-rapport ġie ppubblikat ilbieraħ.", "The report was published yesterday."),
], topic="b1plus-passive")
c.L(22, "Passive in Everyday Signs", "Tabelli", [
    ("Il-ħanut magħluq nhar ta' Ħadd.", "The shop is closed on Sunday."),
    ("It-tipjip huwa pprojbit.", "Smoking is prohibited."),
    ("Il-parkeġġ huwa riżervat għar-residenti.", "Parking is reserved for residents."),
    ("Il-mużew miftuħ mid-disgħa sal-ħamsa.", "The museum is open from nine to five."),
])
c.save()
