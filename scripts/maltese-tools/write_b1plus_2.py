from author import Course
c = Course("b1plus", "b1plus-2")

c.L(23, "News and Reports", "Aħbarijiet", [
    ("Tliet persuni ndarbu f'inċident fit-triq.", "Three people were injured in a road accident."),
    ("Il-bini l-ġdid ġie inawgurat mill-Prim Ministru.", "The new building was inaugurated by the Prime Minister."),
    ("Raġel ġie arrestat wara serqa f'ħanut.", "A man was arrested after a theft in a shop."),
    ("Il-baħar ġie mniġġes biż-żejt.", "The sea was polluted with oil."),
])
c.L(24, "Historical Events", "Ġrajjiet storiċi", [
    ("Il-Belt Valletta nbniet mill-Kavallieri.", "Valletta was built by the Knights."),
    ("Malta ġiet attakkata mit-Torok fl-1565.", "Malta was attacked by the Turks in 1565."),
    ("Ħafna bini ġie meqrud fit-Tieni Gwerra Dinjija.", "Many buildings were destroyed in the Second World War."),
    ("Il-gżira ngħatat is-Salib ta' Ġorġ fl-1942.", "The island was awarded the George Cross in 1942."),
])
c.L(25, "Processes and Production", "Kif isiru l-affarijiet", [
    ("Il-ħobż isir fil-forn kull filgħodu.", "The bread is made in the oven every morning."),
    ("L-inbid isir mill-għeneb Malti.", "The wine is made from Maltese grapes."),
    ("Il-ġbejniet isiru mill-ħalib tan-nagħaġ.", "Ġbejniet are made from sheep's milk."),
    ("Il-melħ jinġabar mill-baħar fis-sajf.", "Salt is collected from the sea in summer."),
])
c.L(26, "Anonymous Actions", "Xi ħadd...", [
    ("Il-karozza tiegħi nsterqet ilbieraħ filgħaxija.", "My car was stolen yesterday evening."),
    ("It-tieqa nkisret waqt il-maltemp.", "The window was broken during the storm."),
    ("Il-ħajt ġie miżbugħ mill-ġdid.", "The wall was painted again."),
    ("Ma nafux min għamel dan.", "We don't know who did this."),
])
c.L(27, "Passive with the Future", "Il-passiv fil-futur", [
    ("Il-pont il-ġdid se jinbena sas-sena d-dieħla.", "The new bridge will be built by next year."),
    ("Ir-riżultati se jitħabbru għada.", "The results will be announced tomorrow."),
    ("It-triq se tingħalaq għal ġimgħa.", "The road will be closed for a week."),
    ("Il-merħla se tinbiegħ fis-suq.", "The herd will be sold at the market."),
])
c.L(28, "Passive in Instructions", "Struzzjonijiet", [
    ("Il-mediċina għandha tittieħed wara l-ikel.", "The medicine should be taken after meals."),
    ("Il-formola trid timtela b'ittri kbar.", "The form must be filled in in capital letters."),
    ("Il-ħxejjex għandhom jinħaslu sew.", "The vegetables should be washed well."),
    ("Il-bibien għandhom jingħalqu wara s-sebgħa.", "The doors must be closed after seven."),
])
c.L(29, "Comparing Active and Passive", "Attiv u passiv", [
    ("Il-Kavallieri bnew il-Belt. Il-Belt inbniet mill-Kavallieri.", "The Knights built Valletta. Valletta was built by the Knights."),
    ("Dun Karm kiteb l-Innu Malti.", "Dun Karm wrote the Maltese anthem."),
    ("L-Innu Malti nkiteb minn Dun Karm.", "The Maltese anthem was written by Dun Karm."),
    ("Il-passiv jintuża ħafna fl-aħbarijiet.", "The passive is used a lot in the news."),
])
c.L(30, "Review: Passive Voice", "Reviżjoni: il-passiv", [
    ("Il-knisja nbniet fis-seklu sbatax.", "The church was built in the seventeenth century."),
    ("Ġiet restawrata għal kollox ftit snin ilu.", "It was completely restored a few years ago."),
    ("Il-pitturi ġew imnaddfa minn esperti.", "The paintings were cleaned by experts."),
    ("Issa hija miftuħa għall-pubbliku kuljum.", "Now it is open to the public every day."),
])

c.T("b1plus-reported", "Reported Speech: qal li, staqsa jekk, qalli biex",
    "qal / qalet / qalu + li + clause · staqsa + jekk / x' / fejn ... · qalli + biex + present",
    "To report what someone said, use qal (he said), qalet (she said) or qalu (they said) with li: qal li għajjien (he said he was tired). "
    "The tense usually stays as the speaker used it; when the original was a future, se becomes kien se: qalet li kienet se tiġi (she said she would come). "
    "Questions are reported with jekk (whether) or the question word: staqsieni jekk kontx lest (he asked me whether I was ready), staqsiet fejn noqgħod (she asked where I live). "
    "Orders use biex: qalli biex nistenna (he told me to wait).",
    "Qalli (he told me) and qaltli (she told me) are qal / qalet with -li 'to me' attached.",
    [("A", "X'qal it-tabib?", "What did the doctor say?"),
     ("B", "Qal li m'għandi xejn serju.", "He said I have nothing serious."),
     ("A", "U qal biex tieħu xi ħaġa?", "And did he say to take something?"),
     ("B", "Qalli biex nistrieħ u nixrob ħafna ilma.", "He told me to rest and drink a lot of water.")])

c.L(31, "Reporting Statements", "X'qal", [
    ("Pawlu qal li kien għajjien wisq.", "Paul said he was too tired."),
    ("Marija qalet li se tasal tard.", "Marija said she would arrive late."),
    ("Il-ġurnalisti qalu li l-gvern se jbiddel il-liġi.", "The journalists said the government would change the law."),
    ("Il-kap qal li l-laqgħa ġiet posposta.", "The boss said the meeting had been postponed."),
], topic="b1plus-reported")
c.L(32, "Reporting Questions", "X'staqsa", [
    ("Staqsa jekk kontx lest.", "He asked whether I was ready."),
    ("Staqsiet fejn kont ngħix.", "She asked where I lived."),
    ("Staqsew kemm kien jiswa l-biljett.", "They asked how much the ticket cost."),
    ("Ir-raġel staqsa x'ħin kien jitlaq il-vapur.", "The man asked what time the ferry left."),
])
c.L(33, "Reporting Commands and Requests", "X'talab", [
    ("L-għalliem qal biex nagħlqu l-kotba.", "The teacher said to close the books."),
    ("Ommi qaltli biex ma nasalx tard.", "My mother told me not to arrive late."),
    ("Il-pulizija talbuh biex juri l-liċenzja.", "The police asked him to show his licence."),
    ("It-tabib qalli biex nieqaf inpejjep.", "The doctor told me to stop smoking."),
])
c.L(34, "Changes in Reported Speech", "Bidliet fid-diskors", [
    ("\"Se niġi għada\" sar \"qal li kien se jiġi l-għada.\"", "\"I'll come tomorrow\" became \"he said he would come the next day.\""),
    ("Qalet li dak inhar kienet ħadet il-vapur.", "She said that she had taken the ferry that day."),
    ("Qalli li kien ilu ma jarani.", "He told me he hadn't seen me for a long time."),
    ("Qalu li hemmhekk kien jagħmel ħafna sħana.", "They said it was very hot there."),
])
c.L(35, "Reporting Opinions", "Opinjonijiet", [
    ("Ħija jaħseb li l-film kien tajjeb ħafna.", "My brother thinks the film was very good."),
    ("Oħti tgħid li hu twil wisq.", "My sister says it's too long."),
    ("Il-kritiċi qalu li kien l-aqwa film tas-sena.", "The critics said it was the best film of the year."),
    ("Jien ngħid li kull wieħed għandu l-opinjoni tiegħu.", "I say everyone has their own opinion."),
])
c.L(36, "Conversations Retold", "Ngħidlek x'ġara", [
    ("Iltqajt ma' Rita u qaltli li żżewġet.", "I met Rita and she told me she had got married."),
    ("Staqsejt fejn kienu marru wara t-tieġ.", "I asked where they had gone after the wedding."),
    ("Qaltli li kienu marru l-Ġappun.", "She told me they had gone to Japan."),
    ("Imbagħad qaltli biex immur għandhom xi darba.", "Then she told me to go to their place some time."),
])
c.L(37, "Work Communication", "Komunikazzjoni fuq ix-xogħol", [
    ("Il-klijent kiteb li ma kienx kuntent bis-servizz.", "The client wrote that he wasn't happy with the service."),
    ("Il-maniġer staqsa min kien responsabbli.", "The manager asked who was responsible."),
    ("Qalu biex nibagħtu r-rapport sal-Ġimgħa.", "They said to send the report by Friday."),
    ("Is-segretarja qalet li l-kap kien f'laqgħa.", "The secretary said the boss was in a meeting."),
])
c.L(38, "Family Conversations", "Diskors fil-familja", [
    ("In-nanna qalet li kienet tixtieq tara lit-tfal aktar spiss.", "Grandma said she would like to see the children more often."),
    ("Missieri staqsa jekk konna neħtieġu l-flus.", "My father asked whether we needed money."),
    ("It-tfal qalu li kienu bil-ġuħ.", "The children said they were hungry."),
    ("Ommi qalet biex ma ninkwetawx.", "My mother said not to worry."),
])
c.L(39, "Reporting News", "Inwasslu l-aħbarijiet", [
    ("Ir-radju qal li l-vapuri ma kinux se jitilqu.", "The radio said the ferries wouldn't leave."),
    ("Il-gazzetta kitbet li l-prezzijiet kienu għolew.", "The newspaper wrote that prices had gone up."),
    ("Il-gvern ħabbar li se jibni sptar ġdid.", "The government announced it would build a new hospital."),
    ("Ix-xjenzati wissew li s-sħana se tiżdied.", "The scientists warned that the heat would increase."),
])
c.L(40, "Review: Reported Speech", "Reviżjoni: id-diskors indirett", [
    ("Ħabibi qalli li kien sab xogħol ġdid.", "My friend told me he had found a new job."),
    ("Staqsejtu jekk kienx kuntent.", "I asked him whether he was happy."),
    ("Qalli li kien kuntent ħafna.", "He told me he was very happy."),
    ("Qalli wkoll biex niġi għall-festa tiegħu.", "He also told me to come to his party."),
])

c.T("b1plus-connectors", "Connectors That Take the Present: qabel ma, mingħajr ma, sakemm",
    "biex / qabel ma / mingħajr ma / sakemm / basta / f'każ li / anke jekk + present",
    "Spanish needs its subjunctive after words like para que, antes de que or sin que; Maltese just uses the normal present after the matching connector. "
    "Qabel ma (before): qabel ma toħroġ, itfi d-dawl. Mingħajr ma (without): telaq mingħajr ma qal xejn. Sakemm (until / as long as): stenna sakemm niġi. "
    "Basta (provided that): niġi, basta ma nitilqux tard. F'każ li (in case): ħu l-umbrella f'każ li tagħmel ix-xita. "
    "Anke jekk (even if) and għalkemm (although): anke jekk tagħmel ix-xita, se nmur.",
    "Basta is a loan from Italian, where it means 'enough'; in Maltese it also means 'as long as'.",
    [("A", "Niġi miegħek, basta ma nitilqux tard.", "I'll come with you, as long as we don't leave late."),
     ("B", "Tinkwetax. Nistennew sakemm tlesti.", "Don't worry. We'll wait until you're ready."),
     ("A", "U ħu l-ġakketta f'każ li jagħmel il-kesħa.", "And take the jacket in case it gets cold.")])

c.L(41, "Purpose Clauses", "Biex", [
    ("Tkellem bil-mod biex kulħadd jifhem.", "Speak slowly so that everyone understands."),
    ("Ħallejt il-bieb miftuħ biex jidħol l-arja.", "I left the door open so the air comes in."),
    ("Qed niffrankaw biex it-tfal ikunu jistgħu jistudjaw.", "We're saving so the children can study."),
    ("Ktibt ittra lil ħija biex ma jinsiex.", "I wrote my brother a letter so he doesn't forget."),
], topic="b1plus-connectors")
c.L(42, "Before and Without", "Qabel ma u mingħajr ma", [
    ("Ibgħat messaġġ qabel ma titlaq.", "Send a message before you leave."),
    ("Telaq mingħajr ma qal xejn.", "He left without saying anything."),
    ("Irrid nitkellem miegħek qabel ma tiddeċiedi.", "I want to talk with you before you decide."),
    ("Daħlet mingħajr ma ħabbtet.", "She came in without knocking."),
])
c.L(43, "Unless and Provided That", "Basta u jekk ma", [
    ("Niġi, basta ma nitilqux tard.", "I'll come, as long as we don't leave late."),
    ("Ma mmurx jekk ma tiġix int ukoll.", "I won't go unless you come too."),
    ("Tista' tieħu l-karozza, basta ssuq bil-mod.", "You can take the car, as long as you drive slowly."),
    ("Jekk ma jkunx hemm problemi, nibdew għada.", "Unless there are problems, we'll start tomorrow."),
])
c.L(44, "Even If", "Anke jekk", [
    ("Anke jekk tagħmel ix-xita, se nmur.", "Even if it rains, I'll go."),
    ("Anke jekk ma tħobbx il-ħaxix, trid tiekol ftit.", "Even if you don't like vegetables, you have to eat a little."),
    ("Anke jekk huwa diffiċli, mhux se naqta' qalbi.", "Even if it's difficult, I won't give up."),
    ("Anke jekk jiswa ħafna, xorta se nixtri l-ktieb.", "Even if it costs a lot, I'll still buy the book."),
])
c.L(45, "Although", "Għalkemm", [
    ("Għalkemm kien għajjien, kompla jaħdem.", "Although he was tired, he kept working."),
    ("Għalkemm għandha ħafna flus, ma tonfoqx.", "Although she has a lot of money, she doesn't spend."),
    ("Għalkemm Malta żgħira, għandha storja kbira.", "Although Malta is small, it has a great history."),
    ("Għalkemm studja ħafna, ma għaddiex.", "Although he studied a lot, he didn't pass."),
])
c.save()
