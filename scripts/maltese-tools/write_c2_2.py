from author import Course
c = Course("c2", "c2-2")

c.L(26, "Beauty and Subjectivity", "Is-sbuħija", [
    ("Is-sbuħija tinsab fl-għajn ta' min iħares, jew fl-oġġett innifsu?", "Is beauty in the eye of the beholder, or in the object itself?"),
    ("Dak li ġenerazzjoni waħda tqis sabiħ, oħra tqisu ikrah.", "What one generation considers beautiful, another considers ugly."),
    ("Madankollu, xi xogħlijiet jibqgħu jqanqlu lil kulħadd għal sekli.", "However, some works keep moving everyone for centuries."),
    ("Forsi s-sbuħija vera hija dik li tegħleb iż-żmien.", "Perhaps true beauty is that which outlasts time."),
])
c.L(27, "The Illusion of Permanence", "Xejn ma jibqa'", [
    ("Il-ġebel tal-Ġgantija ilu wieqaf aktar minn ħamest elef sena.", "The stones of Ġgantija have stood for more than five thousand years."),
    ("Iżda anke huwa, bil-mod, qed jinbidel bir-riħ u bix-xita.", "But even they are slowly being changed by wind and rain."),
    ("Kollox jgħaddi: l-imperi, il-lingwi u l-bliet.", "Everything passes: empires, languages and cities."),
    ("L-għarfien ta' dan jista' jagħmel lill-bniedem aktar umli u aktar grat.", "Knowing this can make a person more humble and more grateful."),
])
c.L(28, "The Weight of Responsibility", "Il-piż tar-responsabbiltà", [
    ("Kull deċiżjoni li nieħdu taffettwa lil xi ħadd ieħor.", "Every decision we take affects someone else."),
    ("Ir-responsabbiltà tikber mal-poter.", "Responsibility grows with power."),
    ("Min imexxi jrid iwieġeb mhux biss għal dak li għamel, iżda wkoll għal dak li ma għamilx.", "Whoever leads must answer not only for what he did, but also for what he didn't do."),
    ("Il-libertà mingħajr responsabbiltà mhix libertà vera.", "Freedom without responsibility isn't true freedom."),
])
c.L(29, "The Question of Objective Truth", "Il-verità oġġettiva", [
    ("Teżisti verità li hija l-istess għal kulħadd?", "Is there a truth that is the same for everyone?"),
    ("Ix-xjenza tfittex il-fatti, iżda l-interpretazzjoni tibqa' umana.", "Science seeks facts, but interpretation remains human."),
    ("Jekk kollox huwa relattiv, allura anke din l-istqarrija hija relattiva.", "If everything is relative, then this statement too is relative."),
    ("Forsi l-verità hija orizzont: nimxu lejha, iżda qatt ma naslu.", "Perhaps truth is a horizon: we walk towards it, but never arrive."),
])
c.L(30, "Review: Philosophical Argument", "Reviżjoni: l-argument filosofiku", [
    ("Il-filosofija ma tagħtix tweġibiet definittivi.", "Philosophy doesn't give definitive answers."),
    ("Iżda tgħallimna nistaqsu mistoqsijiet aħjar.", "But it teaches us to ask better questions."),
    ("Kull argument tajjeb jirrispetta l-loġika u l-esperjenza.", "Every good argument respects logic and experience."),
    ("U kull filosfu tajjeb jibqa' miftuħ għall-possibbiltà li hu żbaljat.", "And every good philosopher stays open to the possibility that he is wrong."),
])

c.T("c2-register", "Shifting Register",
    "intimate → casual → professional → formal → ceremonial · vocabulary (imma → iżda → madankollu) · address (int → Sinjur → Eċċellenza) · English mixing falls as formality rises",
    "A C2 speaker says the same thing in several voices. With close friends: Ejja, ma tinkwetax, kollox sew. At work: Tinkwetax, se nieħdu ħsiebha. To a client: Nistgħu nassiguraw li se nieħdu ħsieb kollox. At a ceremony: Nixtieq nassigura lil dawk kollha preżenti li ... "
    "As formality rises, imma becomes iżda and then madankollu; għax becomes peress li; English words give way to Maltese ones; sentences grow longer and more nominal. "
    "Forms of address follow the same ladder: int → Sinjur / Sinjura → Onorevoli, Eċċellenza. "
    "Gozitan speech, older speech and Maltese mixed with English are not 'wrong': they are registers with their own place.",
    "In Maltese, Sinjura is used for any adult woman in polite address, married or not.",
    [("A", "Għidli, x'jgħidu lill-President?", "Tell me, what do they call the President?"),
     ("B", "Eċċellenza. U lill-Prim Ministru, Onorevoli.", "Excellency. And the Prime Minister, Honourable."),
     ("A", "U lill-ħabib tiegħi?", "And my friend?"),
     ("B", "Lilu tista' tgħidlu kif trid!", "Him you can call whatever you like!")])

c.L(31, "The Same Idea, Four Registers", "L-istess idea, erba' reġistri", [
    ("Lil ħabib: \"Ejja, ma tinkwetax, kollox sew.\"", "To a friend: \"Come on, don't worry, it's all fine.\""),
    ("Lil kollega: \"Tinkwetax, se nieħdu ħsiebha.\"", "To a colleague: \"Don't worry, we'll take care of it.\""),
    ("Lil klijent: \"Nistgħu nassiguraw li se nieħdu ħsieb kollox.\"", "To a client: \"We can assure you we'll take care of everything.\""),
    ("F'ċerimonja: \"Nixtieq nassigura lil dawk kollha preżenti li l-kwistjoni se tiġi indirizzata.\"", "At a ceremony: \"I wish to assure all those present that the matter will be addressed.\""),
], topic="c2-register")
c.L(32, "Casual with Close Friends", "Bejn il-ħbieb", [
    ("Ejja, ħa nieħdu xi ħaġa nixorbu!", "Come on, let's get something to drink!"),
    ("X'qed tagħmel, ilni ma narak!", "How are you doing, long time no see!"),
    ("Mhux importanti, ma tantx kienet xi ħaġa.", "It's not important, it wasn't much of a thing."),
    ("Narak għada, ċaw!", "See you tomorrow, bye!"),
])
c.L(33, "Professional but Relaxed", "Fuq ix-xogħol", [
    ("Bonġu lil kulħadd, nibdew?", "Good morning, everyone, shall we start?"),
    ("Tista' tibgħat ir-rapport sa nofsinhar?", "Can you send the report by noon?"),
    ("Tajjeb ħafna, grazzi tal-għajnuna.", "Very good, thanks for the help."),
    ("Jekk ikollok bżonn xi ħaġa, għidli.", "If you need anything, tell me."),
])
c.L(34, "Formal Client-Facing Language", "Mal-klijenti", [
    ("Grazzi tal-messaġġ tiegħek.", "Thank you for your message."),
    ("Se nwieġbu għall-mistoqsija tiegħek fi żmien jumejn ta' xogħol.", "We will answer your question within two working days."),
    ("Niskużaw ruħna għad-dewmien.", "We apologise for the delay."),
    ("Nibqgħu għad-dispożizzjoni tiegħek għal kull informazzjoni oħra.", "We remain at your disposal for any further information."),
])
c.L(35, "Ceremonial Register", "Ir-reġistru ċerimonjali", [
    ("Eċċellenza, Onorevoli Prim Ministru, mistednin distinti.", "Your Excellency, Honourable Prime Minister, distinguished guests."),
    ("Huwa unur u privileġġ li nindirizza din l-assemblea.", "It is an honour and a privilege to address this assembly."),
    ("F'din l-okkażjoni solenni, infakkru lil dawk li taw ħajjithom għal pajjiżna.", "On this solemn occasion, we remember those who gave their lives for our country."),
    ("Alla jbierek lil Malta u lill-poplu tagħha.", "God bless Malta and its people."),
])
c.L(36, "Recognising Register in Writing", "Nagħrfu r-reġistru", [
    ("Messaġġ bħal \"ċaw, narak\" huwa ċar għal kulħadd.", "A message like \"bye, see you\" is clear to everyone."),
    ("Ittra li tibda \"Għażiż Sinjur\" diġà tgħid li hija formali.", "A letter that begins \"Dear Sir\" already says it's formal."),
    ("Il-liġijiet jużaw sentenzi twal, nomi astratti u passivi.", "Laws use long sentences, abstract nouns and passives."),
    ("Il-poeżija tista' tkun formali u intima fl-istess ħin.", "Poetry can be formal and intimate at the same time."),
])
c.L(37, "Adjusting Tone Mid-Conversation", "Nibdlu t-ton", [
    ("Il-laqgħa bdiet formali, iżda wara ftit kulħadd beda jidħaq.", "The meeting started formally, but after a while everyone began laughing."),
    ("Meta daħal id-direttur, il-ħaddiema f'daqqa waħda bdew jitkellmu b'mod aktar serju.", "When the director came in, the workers suddenly began speaking more seriously."),
    ("Kelliem tajjeb jinnota meta t-ton tal-kamra jinbidel.", "A good speaker notices when the room's tone changes."),
    ("U jadatta l-kliem tiegħu mingħajr ma jitlef l-awtentiċità.", "And adapts his words without losing authenticity."),
])
c.L(38, "Regional and Social Variation", "Varjazzjoni reġjonali u soċjali", [
    ("F'Għawdex u f'xi rħula, il-pronunzja tal-vokali hija differenti.", "In Gozo and in some villages, vowel pronunciation is different."),
    ("Ħafna żgħażagħ fiż-żoni urbani jħalltu l-Ingliż mal-Malti.", "Many young people in urban areas mix English with Maltese."),
    ("L-anzjani spiss jużaw kliem antik li ż-żgħażagħ ma jafux.", "The elderly often use old words the young don't know."),
    ("Kull varjetà għandha l-valur u s-sbuħija tagħha.", "Every variety has its own value and beauty."),
])
c.L(39, "Register in Humour and Sarcasm", "Ir-reġistru u ċ-ċajt", [
    ("Ħafna ċajt jitwieled meta tuża r-reġistru ħażin apposta.", "Much humour is born when you use the wrong register on purpose."),
    ("\"Onorevoli Sinjur Qattus, il-pranzu huwa servut\", qalet lill-qattus.", "\"Honourable Mr Cat, lunch is served,\" she said to the cat."),
    ("Il-kuntrast bejn il-kliem solenni u s-sitwazzjoni sempliċi jqanqal id-daħk.", "The contrast between solemn words and a simple situation provokes laughter."),
    ("Iżda biex tilgħab bir-reġistri, l-ewwel trid tkun taf kollha.", "But to play with registers, you must first know them all."),
])
c.L(40, "Review: Register-Shifting", "Reviżjoni: ir-reġistri", [
    ("Il-lingwa mhix ħaġa waħda, iżda ħafna lingwi ġo lingwa waħda.", "A language isn't one thing, but many languages within one language."),
    ("Min jaf jaqleb bejn ir-reġistri jista' jitkellem ma' kulħadd.", "Whoever can switch between registers can speak with everyone."),
    ("Mill-ħanut tar-raħal sal-Palazz tal-President.", "From the village shop to the President's Palace."),
    ("Dik hija l-ħakma vera tal-lingwa.", "That is true mastery of the language."),
])
c.L(41, "A Life in Retrospect", "Ħajja meqjusa lura", [
    ("Meta nħares lura, nara li l-mumenti l-iżgħar kienu l-aktar importanti.", "When I look back, I see that the smallest moments were the most important."),
    ("Mhux il-promozzjonijiet jew il-premjijiet, iżda l-ikliet tal-Ħadd mal-familja.", "Not the promotions or the awards, but the Sunday meals with the family."),
    ("Kieku kelli nerġa' ngħix, kont naħdem inqas u nisma' aktar.", "If I had to live again, I'd work less and listen more."),
    ("Iżda ma jiddispjaċini minn xejn, għax tgħallimt minn kollox.", "But I regret nothing, because I learned from everything."),
])
c.L(42, "The Weight of a Single Word", "Il-piż ta' kelma waħda", [
    ("Kelma waħda tista' tibni ħbiberija jew ittemm ħbiberija.", "A single word can build a friendship or end a friendship."),
    ("\"Skużani\" hija kelma żgħira b'saħħa kbira.", "\"Sorry\" is a small word with great power."),
    ("Xi drabi l-kelma li ma ngħidux tweġġa' aktar minn dik li ngħidu.", "Sometimes the word we don't say hurts more than the one we say."),
    ("Għalhekk il-kliem għandu jintgħażel bħal ġebel prezzjuż.", "That's why words should be chosen like precious stones."),
])
c.L(43, "A Diplomat's Reflection on Truth", "Id-diplomatiku u l-verità", [
    ("F'ħajti bħala diplomatiku, tgħallimt li l-verità għandha ħafna uċuħ.", "In my life as a diplomat, I learned that truth has many faces."),
    ("Mhux dejjem tista' tgħid kollox; iżda qatt m'għandek tigdeb.", "You can't always say everything; but you should never lie."),
    ("L-arti hija li tagħżel x'tgħid, meta u kif.", "The art is choosing what to say, when and how."),
    ("Il-fiduċja, ladarba tintilef, rari terġa' lura.", "Trust, once lost, rarely returns."),
])
c.L(44, "An Immigrant's Layered Identity", "Identità f'saffi", [
    ("Twelidt f'pajjiż ieħor, iżda ilni ngħix Malta għoxrin sena.", "I was born in another country, but I've lived in Malta for twenty years."),
    ("Noħlom bil-lingwa ta' ommi, iżda ngħodd bil-Malti.", "I dream in my mother's language, but I count in Maltese."),
    ("Meta mmur lura, inħossni barrani; hawn, xi drabi wkoll.", "When I go back, I feel like a foreigner; here, sometimes too."),
    ("Illum naċċetta li jien it-tnejn, u li dan mhux nuqqas, iżda għana.", "Today I accept that I am both, and that this isn't a lack, but a richness."),
])
c.L(45, "A Meditation on Forgiveness", "Il-maħfra", [
    ("Il-maħfra mhix li tinsa, iżda li tieqaf iġġorr il-piż.", "Forgiveness isn't forgetting, but ceasing to carry the weight."),
    ("Min ma jaħfirx jibqa' marbut mal-passat.", "Whoever doesn't forgive stays tied to the past."),
    ("Xi drabi l-aktar persuna diffiċli li taħfer hija int stess.", "Sometimes the hardest person to forgive is yourself."),
    ("Il-maħfra hija rigal li tagħti lilek innifsek ukoll.", "Forgiveness is a gift you give yourself too."),
])
c.L(46, "The Artist and Failure", "L-artist u l-falliment", [
    ("Kull artist kbir għandu kexxun mimli xogħlijiet li ma rnexxewx.", "Every great artist has a drawer full of works that didn't succeed."),
    ("Il-falliment mhux l-oppost tas-suċċess, iżda parti minnu.", "Failure isn't the opposite of success, but part of it."),
    ("Kull pittura ħażina tgħallem xi ħaġa li l-pittura tajba ma tistax.", "Every bad painting teaches something the good painting can't."),
    ("L-artist veru jibqa' jaħdem anke meta ħadd ma jkun qed iħares.", "The true artist keeps working even when nobody is looking."),
])
c.L(47, "A Scientist's Faith in Doubt", "Ix-xjenzat u d-dubju", [
    ("Ix-xjenza timxi 'l quddiem għax tiddubita minnha nfisha.", "Science moves forward because it doubts itself."),
    ("Kull teorija hija biss l-aħjar spjegazzjoni li għandna sa issa.", "Every theory is only the best explanation we have so far."),
    ("Xjenzat li ma jiddubitax ma jibqax xjenzat.", "A scientist who doesn't doubt is no longer a scientist."),
    ("Id-dubju, paradossalment, huwa l-fidi tax-xjenza.", "Doubt, paradoxically, is the faith of science."),
])
c.L(48, "The Traveller Who Never Fully Returns", "Il-vjaġġatur", [
    ("Wara sena fl-Amerika t'Isfel, ġejt lura Malta.", "After a year in South America, I came back to Malta."),
    ("Id-dar kienet l-istess, iżda jien ma kontx.", "The house was the same, but I wasn't."),
    ("Parti minni baqgħet f'dawk it-toroq u f'dawk l-uċuħ.", "Part of me stayed in those streets and those faces."),
    ("Min jivvjaġġa tassew, qatt ma jerġa' lura għal kollox.", "Whoever truly travels never fully returns."),
])
c.L(49, "A Farewell Speech", "Diskors ta' addiju", [
    ("Wara tletin sena f'din l-iskola, wasal il-mument li ngħid addiju.", "After thirty years at this school, the moment has come to say goodbye."),
    ("Ma niftakarx il-lezzjonijiet kollha, iżda niftakar l-uċuħ kollha.", "I don't remember all the lessons, but I remember all the faces."),
    ("Tgħallimt mill-istudenti daqskemm għallimt.", "I learned from the students as much as I taught."),
    ("Grazzi, u Alla jbierek lil kull wieħed minnkom.", "Thank you, and God bless each one of you."),
])
c.L(50, "Review: Fluid Mastery", "Reviżjoni: il-ħakma", [
    ("F'dawn il-lezzjonijiet, ħallatna l-filosofija, ir-reġistri u r-riflessjoni personali.", "In these lessons, we mixed philosophy, registers and personal reflection."),
    ("Il-lingwa saret għodda biex naħsbu, mhux biss biex nitkellmu.", "The language became a tool for thinking, not only for speaking."),
    ("Dan huwa s-sinjal ta' min verament jaf lingwa.", "This is the sign of someone who truly knows a language."),
    ("Il-kliem m'għadux jiġi mill-ktieb, iżda mill-qalb.", "The words no longer come from the book, but from the heart."),
])
c.save()
