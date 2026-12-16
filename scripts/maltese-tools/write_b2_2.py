from author import Course
c = Course("b2", "b2-2")

c.L(26, "Before and After", "Qabel u wara", [
    ("Wara li kilna, ħriġna nimxu ħdejn il-baħar.", "After we ate, we went out walking by the sea."),
    ("Qabel ma tibda, aqra l-istruzzjonijiet.", "Before you start, read the instructions."),
    ("Wara li spiċċa l-università, mar jgħix barra.", "After he finished university, he went to live abroad."),
    ("Ftit qabel ma tlaqna, bdiet ix-xita.", "Shortly before we left, the rain started."),
])
c.L(27, "Combining Time and Condition", "Ħin u kundizzjoni", [
    ("Meta tasal, jekk ikun hemm problema, ċempel.", "When you arrive, if there's a problem, call."),
    ("Jekk ikollok ħin wara li tispiċċa, għaddi minn għandi.", "If you have time after you finish, drop by my place."),
    ("Malli jieqaf ir-riħ, jekk il-baħar ikun kalm, noħorġu bid-dgħajsa.", "As soon as the wind stops, if the sea is calm, we'll go out in the boat."),
    ("Sakemm ma tieqafx ix-xita, ma nistgħux nibdew.", "Until the rain stops, we can't start."),
])
c.L(28, "Making Plans with Time Clauses", "Pjanijiet", [
    ("Malli nirċievi s-salarju, se nibbukkja l-vjaġġ.", "As soon as I receive my salary, I'll book the trip."),
    ("Meta jasal is-sajf, se nżuru lill-qraba fl-Awstralja.", "When summer comes, we'll visit the relatives in Australia."),
    ("Wara li nispiċċa l-kors, nibda nfittex xogħol.", "After I finish the course, I'll start looking for work."),
    ("Sakemm il-flus ma jkunux biżżejjed, ma nistgħux nixtru dar.", "Until the money is enough, we can't buy a house."),
])
c.L(29, "Reminiscing with Time Clauses", "Tifkiriet", [
    ("Meta kont tifel, kull Ħadd konna mmorru għand in-nanna.", "When I was a boy, every Sunday we went to grandma's."),
    ("Malli kont nidħol, kont inxomm ir-riħa tal-għaġin il-forn.", "As soon as I went in, I'd smell the baked pasta."),
    ("Waqt li l-kbar jitkellmu, aħna konna nilagħbu fil-bitħa.", "While the grown-ups talked, we played in the yard."),
    ("Konna nibqgħu sakemm jidlam.", "We used to stay until it got dark."),
])
c.L(30, "Review: Time Clauses", "Reviżjoni: meta, malli, sakemm", [
    ("Meta nżur Malta, dejjem immur il-Belt l-ewwel.", "When I visit Malta, I always go to Valletta first."),
    ("Malli nasal, nixrob kafè fi Triq ir-Repubblika.", "As soon as I arrive, I have a coffee in Republic Street."),
    ("Waqt li nixrob, inħares lejn in-nies għaddejjin.", "While I drink, I watch the people passing."),
    ("U nibqa' hemm sakemm tinżel ix-xemx.", "And I stay there until the sun goes down."),
])

c.T("b2-connectors", "Linking Ideas: madankollu, għalhekk, minkejja, peress li",
    "contrast: iżda, madankollu · result: għalhekk, allura · concession: minkejja (li), għalkemm · cause: peress li, billi, minħabba",
    "These connectors let you build arguments. Contrast: iżda (but) and madankollu (however, nevertheless). "
    "Result: għalhekk (therefore) and the spoken allura (so). "
    "Concession: minkejja + noun (minkejja x-xita, despite the rain) or minkejja li + clause (minkejja li kienet għajjiena, despite the fact that she was tired). "
    "Cause: peress li and billi (since, as) and minħabba + noun (because of): minħabba t-traffiku waslu tard.",
    "Madankollu is formal and common in news and essays; in speech people prefer imma and xorta (still).",
    [("A", "Il-proġett jiswa ħafna flus.", "The project costs a lot of money."),
     ("B", "Madankollu, se joħloq ħafna xogħol.", "However, it will create a lot of jobs."),
     ("A", "Peress li l-baġit huwa limitat, irridu nagħżlu.", "Since the budget is limited, we have to choose."),
     ("B", "Għalhekk qed nipproponi li nibdew bil-parti żgħira.", "That's why I'm proposing we start with the small part.")])

c.L(31, "Contrast", "Kuntrast", [
    ("Il-lukanda kienet sabiħa; madankollu, kienet għalja wisq.", "The hotel was beautiful; however, it was too expensive."),
    ("Ridt niġi, iżda ma kellix ħin.", "I wanted to come, but I didn't have time."),
    ("Studja ħafna, imma xorta ma għaddiex.", "He studied a lot, but still didn't pass."),
    ("Ħija jħobb il-baħar, filwaqt li jien nippreferi l-muntanji.", "My brother loves the sea, whereas I prefer the mountains."),
], topic="b2-connectors")
c.L(32, "Consequence", "Konsegwenza", [
    ("Kien hemm ħafna traffiku, għalhekk wasalna tard.", "There was a lot of traffic, so we arrived late."),
    ("Il-flus ma kinux biżżejjed, allura bqajna d-dar.", "The money wasn't enough, so we stayed home."),
    ("Il-vapur ġie kkanċellat; għalhekk, kellna norqdu l-Belt.", "The ferry was cancelled; therefore, we had to sleep in Valletta."),
    ("Ma ħax il-mediċina, u b'hekk marad agħar.", "He didn't take the medicine, and so he got worse."),
])
c.L(33, "Concession", "Minkejja", [
    ("Minkejja x-xita, ħriġna nimxu.", "Despite the rain, we went out walking."),
    ("Minkejja li kienet għajjiena, kompliet taħdem.", "Despite being tired, she kept working."),
    ("Minkejja d-diffikultajiet kollha, irnexxielhom.", "Despite all the difficulties, they succeeded."),
    ("Għalkemm Malta żgħira, għandha ħafna x'toffri.", "Although Malta is small, it has a lot to offer."),
])
c.L(34, "Cause", "Kawża", [
    ("Peress li kien tard, iddeċidejna nieħdu taxi.", "Since it was late, we decided to take a taxi."),
    ("Billi ma kienx hemm postijiet, bqajna bil-wieqfa.", "As there were no seats, we remained standing."),
    ("Minħabba l-maltemp, il-vapuri ma telqux.", "Because of the storm, the ferries didn't leave."),
    ("Ma ġietx għax kienet marida.", "She didn't come because she was ill."),
])
c.L(35, "Connectors in Argument", "L-argument", [
    ("L-ewwel nett, it-traffiku qed jiżdied kull sena.", "First of all, traffic is increasing every year."),
    ("Barra minn hekk, it-trasport pubbliku mhux biżżejjed.", "Besides that, public transport isn't enough."),
    ("Għalhekk, il-gvern għandu jinvesti fil-karozzi tal-linja.", "Therefore, the government should invest in buses."),
    ("Fl-aħħar mill-aħħar, il-problema hija ta' kulħadd.", "In the end, the problem belongs to everyone."),
])
c.L(36, "Formal Writing Connectors", "Kitba formali", [
    ("Barra minn dan, ir-rapport juri li l-ispejjeż żdiedu.", "Furthermore, the report shows that costs have increased."),
    ("Fid-dawl ta' dan, il-kumitat iddeċieda li jipposponi l-proġett.", "In light of this, the committee decided to postpone the project."),
    ("Għaldaqstant, qed nitolbu aktar fondi.", "Consequently, we are requesting more funds."),
    ("Fil-qosor, is-sitwazzjoni teħtieġ azzjoni immedjata.", "In short, the situation requires immediate action."),
])
c.L(37, "Everyday Conversational Use", "Fid-diskors ta' kuljum", [
    ("Allura, x'se nagħmlu llejla?", "So, what are we doing tonight?"),
    ("Xorta, nibqa' naħseb li għandek raġun.", "Still, I keep thinking you're right."),
    ("Mela, jekk ma tridx, ma niġix.", "Well then, if you don't want to, I won't come."),
    ("Fil-fatt, kont se nċempel jien.", "In fact, I was going to call myself."),
])
c.L(38, "Comparing Two Situations", "Nqabblu", [
    ("Fil-Belt kollox qrib; min-naħa l-oħra, il-parkeġġ huwa diffiċli.", "In Valletta everything is close; on the other hand, parking is difficult."),
    ("Għawdex huwa aktar kwiet minn Malta, imma inqas xogħol.", "Gozo is quieter than Malta, but there's less work."),
    ("Filwaqt li l-irħula huma kwieti, l-Imsida dejjem mimlija.", "While the villages are quiet, Msida is always full."),
    ("It-tnejn għandhom il-vantaġġi u l-iżvantaġġi tagħhom.", "Both have their advantages and disadvantages."),
])
c.L(39, "Explaining Decisions", "Għaliex iddeċidejt", [
    ("Iddeċidejt li nibdel ix-xogħol peress li ridt sfida ġdida.", "I decided to change jobs since I wanted a new challenge."),
    ("Ma xtrajtx il-karozza minħabba l-prezz.", "I didn't buy the car because of the price."),
    ("Għażilna din id-dar għax hija qrib l-iskola.", "We chose this house because it's near the school."),
    ("Minkejja r-riskju, ma jiddispjaċini xejn.", "Despite the risk, I don't regret anything."),
])
c.L(40, "Review: Linking Ideas", "Reviżjoni: madankollu, għalhekk, minkejja", [
    ("It-turiżmu jġib il-flus; madankollu, joħloq ukoll problemi.", "Tourism brings money; however, it also creates problems."),
    ("Peress li l-gżira żgħira, l-ispazju huwa limitat.", "Since the island is small, space is limited."),
    ("Minkejja dan, kull sena jiġu aktar turisti.", "Despite this, more tourists come every year."),
    ("Għalhekk irridu naħsbu aħjar għall-futur.", "Therefore we must think better about the future."),
])
c.L(41, "Real or Hypothetical?", "Reali jew ipotetiku?", [
    ("Jekk tagħmel ix-xita, nibqgħu d-dar.", "If it rains, we'll stay home."),
    ("Kieku għamlet ix-xita, konna bqajna d-dar.", "If it had rained, we would have stayed home."),
    ("Jekk għandek il-ħin, ejja.", "If you have the time, come."),
    ("Kieku kellek il-ħin, kont tiġi?", "If you had the time, would you come?"),
])
c.L(42, "One Story, Many Clauses", "Storja waħda", [
    ("Meta wasalt l-ajruport, induna li kont insejt il-passaport.", "When I arrived at the airport, I realised I had forgotten my passport."),
    ("Kieku ma kienx ħija, kont tlift it-titjira.", "If it hadn't been for my brother, I would have missed the flight."),
    ("Ġiebu malli ċempilt, minkejja li kien fix-xogħol.", "He brought it as soon as I called, even though he was at work."),
    ("Minn dakinhar, niċċekkja kollox qabel ma noħroġ.", "Since that day, I check everything before I go out."),
])
c.L(43, "Things That May Have Happened", "Forsi ġara", [
    ("Nittama li waslu sew.", "I hope they arrived safely."),
    ("Ma naħsibx li rċevew l-ittra.", "I don't think they've received the letter."),
    ("Forsi diġà telqu.", "Maybe they've already left."),
    ("Jista' jkun li nesa l-appuntament.", "It may be that he forgot the appointment."),
])
c.L(44, "Distinguishing Real and Unreal", "Reali u mhux reali", [
    ("Jekk nirbaħ il-lotterija, nixtri dar.", "If I win the lottery, I'll buy a house."),
    ("Kieku nirbaħ il-lotterija, kont nixtri dar.", "If I won the lottery, I'd buy a house."),
    ("L-ewwel sentenza hija possibbiltà vera.", "The first sentence is a real possibility."),
    ("It-tieni waħda hija biss ħolma.", "The second one is just a dream."),
])
c.L(45, "Complex Sentences", "Sentenzi kumplessi", [
    ("Il-mara li kellimt ilbieraħ qaltli li se tbigħ id-dar fejn trabbiet.", "The woman I spoke to yesterday told me she'll sell the house where she grew up."),
    ("Jekk il-bejgħ isir qabel is-sajf, se tmur tgħix ma' bintha.", "If the sale happens before summer, she'll go to live with her daughter."),
    ("Għalkemm hija kuntenta, se tħoss in-nuqqas tar-raħal.", "Although she's happy, she'll miss the village."),
    ("Qaltli li kieku kienet iżgħar, kienet tibqa'.", "She told me that if she were younger, she'd stay."),
])
c.L(46, "Formal Requests and Recommendations", "Rakkomandazzjonijiet", [
    ("Il-kumitat jirrakkomanda li l-proġett jibda mill-aktar fis.", "The committee recommends that the project start as soon as possible."),
    ("Huwa importanti li kulħadd jissottometti d-dokumenti sal-Ġimgħa.", "It's important that everyone submit the documents by Friday."),
    ("Nitolbu lil kulħadd biex ma jpejjipx ġewwa l-bini.", "We ask everyone not to smoke inside the building."),
    ("Huwa meħtieġ li l-applikanti jkollhom esperjenza.", "It's necessary that applicants have experience."),
])
c.L(47, "Regret and Hindsight", "Wara l-fatt", [
    ("Issa ninduna li kont żbaljat.", "Now I realise I was wrong."),
    ("Kieku kont naf dak li naf issa, kont naġixxi b'mod differenti.", "If I had known what I know now, I would have acted differently."),
    ("Kien aħjar kieku smajt minn ommi.", "It would have been better if I had listened to my mother."),
    ("Imma ma nistax nibdel il-passat.", "But I can't change the past."),
])
c.L(48, "Debating Ideas", "Diskussjoni", [
    ("Naqbel miegħek sa ċertu punt.", "I agree with you up to a certain point."),
    ("Madankollu, ma naħsibx li dik hija l-unika soluzzjoni.", "However, I don't think that's the only solution."),
    ("Kieku kellna nimxu kif qed tgħid int, x'jiġri lill-ħaddiema?", "If we did as you say, what would happen to the workers?"),
    ("Ejja nħarsu lejn il-fatti qabel ma niddeċiedu.", "Let's look at the facts before we decide."),
])
c.L(49, "Layered Hypotheticals", "Ipoteżi fuq ipoteżi", [
    ("Kieku ma ltqajniex, kieku ma ġejtx Malta.", "If we hadn't met, I wouldn't have come to Malta."),
    ("U kieku ma ġejtx Malta, ma kontx nitgħallem il-Malti.", "And if I hadn't come to Malta, I wouldn't have learned Maltese."),
    ("Kieku ma tgħallimtx il-Malti, ma kontx sibt dan ix-xogħol.", "If I hadn't learned Maltese, I wouldn't have found this job."),
    ("Kollox beda b'laqgħa waħda.", "Everything began with one meeting."),
])
c.L(50, "Review: Clauses Together", "Reviżjoni: kollox flimkien", [
    ("Meta tlaqt minn pajjiżi, ma kontx naf kelma Maltija.", "When I left my country, I didn't know a Maltese word."),
    ("Minkejja d-diffikultajiet, bqajt nistudja kuljum.", "Despite the difficulties, I kept studying every day."),
    ("Kieku qtajt qalbi, illum ma kontx nitkellem hekk.", "If I had given up, today I wouldn't speak like this."),
    ("Għalhekk ngħid lil kulħadd biex jibqa' għaddej.", "That's why I tell everyone to keep going."),
])
c.save()
