from author import Course
c = Course("b1", "b1-2")

c.L(26, "Emotions and Feelings", "Emozzjonijiet", [
    ("Jiddispjaċini li ma stajtx niġi.", "I'm sorry that I couldn't come."),
    ("Ferħan li qiegħed hawn magħna.", "I'm glad you're here with us."),
    ("Nibża' li se nitlef ix-xogħol.", "I'm afraid I'm going to lose my job."),
    ("Kienet irrabjata li ħadd ma għenha.", "She was angry that nobody helped her."),
])
c.L(27, "Doubt and Uncertainty", "Dubju", [
    ("Ma naħsibx li se jasal fil-ħin.", "I don't think he'll arrive on time."),
    ("Forsi jiġi, forsi le.", "Maybe he'll come, maybe not."),
    ("Mhux ċert li għandna biżżejjed flus.", "I'm not sure we have enough money."),
    ("Niddubita li l-ħanut miftuħ illum.", "I doubt the shop is open today."),
])
c.L(28, "Impersonal Expressions", "Huwa importanti li...", [
    ("Huwa importanti li tistudja kuljum.", "It's important to study every day."),
    ("Huwa diffiċli li ssib parkeġġ fil-Belt.", "It's difficult to find parking in Valletta."),
    ("Ikun aħjar li nitilqu issa.", "It would be better if we left now."),
    ("Mhux possibbli li nlestu kollox illum.", "It's not possible to finish everything today."),
])
c.L(29, "Giving Advice at Work", "Pariri fuq ix-xogħol", [
    ("Nissuġġerixxi li tkellem lill-kap qabel.", "I suggest you speak to the boss first."),
    ("Aħjar li tikteb kollox.", "It's better to write everything down."),
    ("Ħejji ruħek tajjeb biex il-laqgħa tmur tajjeb.", "Prepare yourself well so the meeting goes well."),
    ("Itlob l-għajnuna lill-kollegi.", "Ask your colleagues for help."),
])
c.L(30, "Review: li and biex", "Reviżjoni: li u biex", [
    ("Nixtieq li tkun ferħan.", "I'd like you to be happy."),
    ("Ġejt biex nara kif int.", "I came to see how you are."),
    ("Jeħtieġ li nieħdu deċiżjoni.", "We need to take a decision."),
    ("Ħalli jiġu, hemm post għal kulħadd.", "Let them come, there's room for everyone."),
])

c.T("b1-relative", "Linking Ideas: li (who, which, that)",
    "noun + li + clause (+ pronoun ending that points back)",
    "One word, li, does the work of 'who', 'which' and 'that': ir-raġel li ġie (the man who came), il-ktieb li qrajt (the book that I read). "
    "When the noun is not the subject of the second part, Maltese often repeats it as an ending: id-dar li ngħix fiha (the house I live in, lit. 'that I live in it'), "
    "it-tifla li tkellimt magħha (the girl I spoke with). Fejn (where) and meta (when) link places and times: il-belt fejn twelidt (the town where I was born).",
    "Li is also 'that' after verbs of saying and thinking: naħseb li għandek raġun (I think that you're right).",
    [("A", "Min hu r-raġel li qed ikellem lil ommok?", "Who is the man who's talking to your mother?"),
     ("B", "Hu l-ġar il-ġdid li ġie jgħix ħdejna.", "He's the new neighbour who came to live near us."),
     ("A", "Dak li għandu l-kelb il-kbir?", "The one who has the big dog?"),
     ("B", "Eżatt, dak.", "Exactly, that one.")])

c.L(31, "Describing People", "Niddeskrivu n-nies", [
    ("Ir-raġel li qiegħed ħdejn il-bieb huwa missieri.", "The man who is next to the door is my father."),
    ("Għandi ħabiba li titkellem erba' lingwi.", "I have a friend who speaks four languages."),
    ("It-tifel li rebaħ il-premju huwa kuġin tiegħi.", "The boy who won the prize is my cousin."),
    ("In-nies li jgħixu fir-raħal kollha ħbieb.", "The people who live in the village are all friends."),
], topic="b1-relative")
c.L(32, "Describing Places", "Niddeskrivu l-postijiet", [
    ("Il-belt fejn twelidt hija żgħira ħafna.", "The town where I was born is very small."),
    ("Dan hu r-restorant li kilna fih is-sena l-oħra.", "This is the restaurant we ate in last year."),
    ("Il-bajja li nħobb l-aktar hija f'Għawdex.", "The bay I love most is in Gozo."),
    ("Id-dar li ngħix fiha għandha ġnien.", "The house I live in has a garden."),
])
c.L(33, "Describing Objects", "Niddeskrivu l-oġġetti", [
    ("Il-ktieb li tani ħija kien interessanti ħafna.", "The book my brother gave me was very interesting."),
    ("Fejn hija l-borża li xtrajt ilbieraħ?", "Where is the bag I bought yesterday?"),
    ("Din hija l-karozza li jsuq missieri.", "This is the car my father drives."),
    ("L-arloġġ li għandi kien tan-nannu.", "The watch I have was grandpa's."),
])
c.L(34, "Talking About Work Colleagues", "Sħabi tax-xogħol", [
    ("Il-mara li taħdem miegħi hija Għawdxija.", "The woman who works with me is from Gozo."),
    ("Il-kap li kelli qabel kien iktar ħabib.", "The boss I had before was friendlier."),
    ("Is-segretarja li bdiet il-ġimgħa li għaddiet diġà taf kollox.", "The secretary who started last week already knows everything."),
    ("Għandi kollega li dejjem jasal tard.", "I have a colleague who always arrives late."),
])
c.L(35, "Family Relations", "Relazzjonijiet tal-familja", [
    ("Iz-zija li tgħix l-Awstralja ġejja Malta.", "The aunt who lives in Australia is coming to Malta."),
    ("Il-kuġina li żżewġet is-sena l-oħra għandha tarbija.", "The cousin who got married last year has a baby."),
    ("In-nannu huwa l-persuna li tgħallimt l-aktar minnha.", "Grandpa is the person I've learned the most from."),
    ("Ħija huwa l-uniku wieħed li jgħix barra.", "My brother is the only one who lives abroad."),
])
c.L(36, "Reasons and Explanations", "Raġunijiet", [
    ("Ir-raġuni li ġejt hija li rrid nitkellem miegħek.", "The reason I came is that I want to talk with you."),
    ("Ma mortx għax kont għajjien.", "I didn't go because I was tired."),
    ("Dak li ġara kien żball.", "What happened was a mistake."),
    ("Ma nifhimx dak li qed tgħid.", "I don't understand what you're saying."),
])
c.L(37, "Complex Descriptions", "Deskrizzjonijiet itwal", [
    ("Il-mara li rajna fis-suq, li kellha l-kelb, hija għalliema.", "The woman we saw at the market, who had the dog, is a teacher."),
    ("Il-film li rajna, li kien twil ħafna, ma għoġobniex.", "The film we saw, which was very long, I didn't like."),
    ("Ir-raħal fejn kien jgħix in-nannu nbidel ħafna.", "The village where grandpa used to live has changed a lot."),
    ("Il-ħbieb li ltqajt magħhom l-Italja ġejjin Malta s-sena d-dieħla.", "The friends I met in Italy are coming to Malta next year."),
])
c.L(38, "Opinions with li", "Opinjonijiet", [
    ("Naħseb li l-Malti huwa lingwa sabiħa.", "I think that Maltese is a beautiful language."),
    ("Kulħadd jgħid li l-ikel hawn tajjeb.", "Everyone says that the food here is good."),
    ("Jidhirli li għandek raġun.", "It seems to me that you're right."),
    ("Ma naqbilx ma' dak li qal.", "I don't agree with what he said."),
])
c.L(39, "Combining Information", "Ngħaqqdu l-informazzjoni", [
    ("Dan huwa l-professur li kiteb il-ktieb li qed naqra.", "This is the professor who wrote the book I'm reading."),
    ("Mort fil-ħanut fejn xtrajt iż-żraben.", "I went to the shop where I bought the shoes."),
    ("Iltqajt ma' tifla li taf lil oħtok.", "I met a girl who knows your sister."),
    ("Ftakart fil-jum meta ltqajna.", "I remembered the day we met."),
])
c.L(40, "Review: Relative Clauses", "Reviżjoni: li", [
    ("Il-persuna li ċemplet ma qalitx isimha.", "The person who called didn't say her name."),
    ("Il-kafè li jagħmlu hawn huwa l-aqwa.", "The coffee they make here is the best."),
    ("Is-sena li ġejt Malta kienet sena sabiħa.", "The year I came to Malta was a beautiful year."),
    ("Dawk li jħobbu l-baħar għandhom imorru Għawdex.", "Those who love the sea should go to Gozo."),
])

c.T("b1-for", "Two Words for 'For': għal and biex (and minħabba)",
    "għal + noun (for someone/something, toward) · biex + verb (in order to) · minħabba + noun (because of)",
    "Spanish has por and para; Maltese splits the same ideas differently. Għal (with the article: għall-, għat-...) means 'for' before a noun: "
    "rigal għal ommi (a present for my mother), il-vapur għal Għawdex (the ferry to Gozo), għal ġimgħa (for a week). "
    "Biex comes before a verb: ġejt biex ngħin (I came to help). Minħabba means 'because of': tard minħabba t-traffiku (late because of the traffic). "
    "Għax means 'because' before a whole sentence: tard għax kien hemm traffiku. B' / bi means 'by, with': bil-karozza (by car), bil-flus (with money).",
    "With endings għal becomes għalija (for me), għalik (for you), għalih (for him), għaliha (for her).",
    [("A", "Għal min hu dan ir-rigal?", "Who is this present for?"),
     ("B", "Għal ommi. Għada l-festa tagħha.", "For my mother. Tomorrow is her celebration."),
     ("A", "Għala tard?", "Why are you late?"),
     ("B", "Minħabba t-traffiku, jiddispjaċini.", "Because of the traffic, sorry.")])

c.L(41, "Giving Thanks and Reasons", "Grazzi u raġunijiet", [
    ("Grazzi ħafna għall-għajnuna tiegħek.", "Thank you very much for your help."),
    ("Grazzi talli ġejt.", "Thanks for coming."),
    ("Waslet tard minħabba x-xita.", "She arrived late because of the rain."),
    ("Il-logħba ma saritx minħabba r-riħ.", "The match didn't take place because of the wind."),
], topic="b1-for")
c.L(42, "Means and Method", "Il-mezz", [
    ("Mort Għawdex bil-vapur.", "I went to Gozo by ferry."),
    ("Kellimtu bit-telefon.", "I spoke to him by phone."),
    ("Ħallast bil-karta.", "I paid by card."),
    ("Tgħallimt il-Malti bil-kotba u bil-mużika.", "I learned Maltese with books and music."),
])
c.L(43, "Exchange and Price", "Prezz u bdil", [
    ("Xtrajt il-karozza għal ħamest elef ewro.", "I bought the car for five thousand euros."),
    ("Kemm trid għal dan?", "How much do you want for this?"),
    ("Biddilt il-qmis b'oħra ikbar.", "I exchanged the shirt for a bigger one."),
    ("Jħallsu għaxar ewro fis-siegħa.", "They pay ten euros an hour."),
])
c.L(44, "Duration and Movement", "Kemm idum u minn fejn", [
    ("Għext hemm għal tliet snin.", "I lived there for three years."),
    ("Għaddejna mill-Imdina fit-triq lejn ir-Rabat.", "We passed through Mdina on the way to Rabat."),
    ("Mxejna mal-baħar għal siegħa.", "We walked along the sea for an hour."),
    ("Il-vapur jgħaddi minn Kemmuna.", "The ferry passes by Comino."),
])
c.L(45, "Purpose", "L-iskop", [
    ("Qed niffranka biex nixtri dar.", "I'm saving to buy a house."),
    ("Mort l-università biex insir inġinier.", "I went to university to become an engineer."),
    ("Qum kmieni biex ma titlifx il-vapur.", "Get up early so you don't miss the ferry."),
    ("Xtrajt ktieb biex naqra fuq il-vapur.", "I bought a book to read on the ferry."),
])
c.L(46, "Recipient", "Għal min", [
    ("Dan il-kejk għalik.", "This cake is for you."),
    ("Ktibt ittra għan-nanna.", "I wrote a letter for grandma."),
    ("Il-fjuri huma għal ommi.", "The flowers are for my mother."),
    ("Xi ħaġa għat-tfal ukoll?", "Something for the children too?"),
])
c.L(47, "Destination", "Id-destinazzjoni", [
    ("Il-vapur għal Għawdex jitlaq kull siegħa.", "The ferry to Gozo leaves every hour."),
    ("Għandi biljett għal Londra.", "I have a ticket to London."),
    ("Din il-karozza tal-linja tmur lejn il-Belt.", "This bus goes towards Valletta."),
    ("Qed nitilqu lejn l-ajruport.", "We're leaving for the airport."),
])
c.L(48, "Deadlines and Opinions", "Sa meta u għal min", [
    ("Ix-xogħol irid ikun lest sal-Ġimgħa.", "The work has to be ready by Friday."),
    ("Għalija, dan l-aqwa post f'Malta.", "For me, this is the best place in Malta."),
    ("Għalih, il-flus mhumiex importanti.", "For him, money isn't important."),
    ("Sa għada rrid it-tweġiba tiegħek.", "I want your answer by tomorrow."),
])
c.L(49, "għal, biex, minħabba in Context", "Il-kliem flimkien", [
    ("Mort l-ispiżerija biex nixtri xi ħaġa għar-riħ.", "I went to the chemist's to buy something for the cold."),
    ("Ma ħriġtx minħabba l-maltemp.", "I didn't go out because of the storm."),
    ("Ħdimt għal sena biex niġbor il-flus għall-vjaġġ.", "I worked for a year to save the money for the trip."),
    ("Ġibt dan biex tiftakar fija.", "I brought this so you remember me."),
])
c.L(50, "Review: Purpose and Reason", "Reviżjoni", [
    ("Għala qed titgħallem il-Malti?", "Why are you learning Maltese?"),
    ("Qed nitgħallmu biex nitkellem man-nies.", "I'm learning it to talk with people."),
    ("U wkoll għax il-familja ta' marti Maltija.", "And also because my wife's family is Maltese."),
    ("Għalija, hija lingwa speċjali ħafna.", "For me, it's a very special language."),
])
c.save()
