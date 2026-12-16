from author import Course
c = Course("c1", "c1-2")

c.L(26, "Gozo and the Gozitans", "Għawdex u l-Għawdxin", [
    ("L-Għawdxin huma kburin ħafna bil-gżira tagħhom.", "Gozitans are very proud of their island."),
    ("Fl-irħula ta' Għawdex għadek tisma' d-djaletti l-qodma.", "In the villages of Gozo you still hear the old dialects."),
    ("Kull raħal għandu l-mod ta' taħdit tiegħu.", "Every village has its own way of speaking."),
    ("Ħafna Maltin jgħidu li f'Għawdex il-ħin jimxi aktar bil-mod.", "Many Maltese say that in Gozo time moves more slowly."),
])
c.L(27, "Maltese and English Together", "Il-Malti u l-Ingliż flimkien", [
    ("Fil-ħajja ta' kuljum, ħafna Maltin iħalltu l-Malti mal-Ingliż.", "In daily life, many Maltese mix Maltese with English."),
    ("Mhux rari tisma' sentenza li tibda bil-Malti u tispiċċa bl-Ingliż.", "It isn't rare to hear a sentence that starts in Maltese and ends in English."),
    ("Xi kliem Ingliż daħal fil-Malti b'ortografija Maltija, bħal \"kompjuter\".", "Some English words have entered Maltese with Maltese spelling, like \"kompjuter\"."),
    ("Il-lingwisti jistudjaw dan il-fenomenu b'interess kbir.", "Linguists study this phenomenon with great interest."),
])
c.L(28, "Italian Echoes in Maltese", "It-Taljan fil-Malti", [
    ("Għal sekli sħaħ, it-Taljan kien il-lingwa tal-kultura u tal-liġi f'Malta.", "For whole centuries, Italian was the language of culture and law in Malta."),
    ("Kliem bħal \"skola\", \"knisja\" u \"grazzi\" juru taħlita ta' oriġini.", "Words like \"skola\", \"knisja\" and \"grazzi\" show a mix of origins."),
    ("Ħafna kliem astratt fil-Malti ġej mit-Taljan jew mis-Sqalli.", "Much abstract vocabulary in Maltese comes from Italian or Sicilian."),
    ("Il-qalba tal-grammatika, madankollu, baqgħet Semitika.", "The core of the grammar, however, remained Semitic."),
])
c.L(29, "Everyday Sayings", "Kliem ta' kuljum", [
    ("Ngħidu aħna, jekk tmur Għawdex bil-vapur, tieħu nofs siegħa.", "Say, if you go to Gozo by ferry, it takes half an hour."),
    ("Kien, biex ngħidu hekk, il-qalb tal-grupp.", "He was, so to speak, the heart of the group."),
    ("Kif tagħmel, jagħmlulek.", "What goes around comes around."),
    ("Min ma jaħdimx ma jikolx.", "He who doesn't work doesn't eat."),
])
c.L(30, "Review: Idioms and Sayings", "Reviżjoni: kliem u qwiel", [
    ("In-nanna kienet tgħid li min jistenna jithenna.", "Grandma used to say that good things come to those who wait."),
    ("Kellha raġun: bil-paċenzja, kollox jasal.", "She was right: with patience, everything arrives."),
    ("Iżda kienet tgħid ukoll li min jorqod ma jaqbadx ħut.", "But she also used to say that whoever sleeps catches no fish."),
    ("L-għerf veru huwa li tkun taf liema qawl tuża meta.", "True wisdom is knowing which saying to use when."),
])

c.T("c1-literary", "Literary and Journalistic Register",
    "headlines: noun phrases and passives · fronting: Lil Marija, ħadd ma ra · optative: Alla + imperfect (Alla jbierek) · elevated vocabulary: għaliex → peress li, issa → fil-preżent",
    "Written Maltese has its own voice. Headlines prefer nouns and passives: Arrest wara serqa fil-Belt; Il-baġit approvat mill-Parlament. "
    "Literary narration fronts the element in focus: Lil Marija, ħadd ma kien jafha (Marija, nobody knew). "
    "Where Spanish has a literary -se subjunctive, Maltese has the optative: Alla + imperfect expresses a wish or blessing — Alla jbierek, Alla jħarisna (God protect us), Alla jagħtih is-saħħa. "
    "Elevated writing also swaps everyday words for formal ones: peress li for għax, fil-preżent for issa, iżda for imma.",
    "The phrase Alla jaħfirlu (God forgive him) is said after the name of someone who has died.",
    [("A", "Qrajt l-editorjal tal-lum?", "Did you read today's editorial?"),
     ("B", "Iva. Jibda b'sentenza twila: \"Fil-preżent, il-pajjiż jinsab f'salib it-toroq.\"", "Yes. It starts with a long sentence: \"At present, the country stands at a crossroads.\""),
     ("A", "Stil tipiku tal-gazzetti.", "Typical newspaper style.")])

c.L(31, "News Headlines", "It-titli tal-aħbarijiet", [
    ("Arrest wara serqa f'ħanut fil-Belt.", "Arrest after theft at a Valletta shop."),
    ("Il-baġit approvat mill-Parlament.", "Budget approved by Parliament."),
    ("Żieda fit-turisti fix-xhur tas-sajf.", "Increase in tourists in the summer months."),
    ("Maltemp: il-vapuri bejn Malta u Għawdex sospiżi.", "Storm: ferries between Malta and Gozo suspended."),
], topic="c1-literary")
c.L(32, "Formal Journalistic Vocabulary", "Il-lingwaġġ tal-ġurnaliżmu", [
    ("Skont sorsi qrib il-gvern, il-ministru se jirriżenja.", "According to sources close to the government, the minister will resign."),
    ("Il-pulizija qed tinvestiga l-każ.", "The police are investigating the case."),
    ("Il-kelliem tal-kumpanija rrifjuta li jikkummenta.", "The company spokesperson refused to comment."),
    ("L-oppożizzjoni talbet inkjesta pubblika.", "The opposition called for a public inquiry."),
])
c.L(33, "Literary Narration", "In-narrazzjoni letterarja", [
    ("Kien filgħaxija, u x-xemx kienet qed tinżel wara l-għoljiet.", "It was evening, and the sun was setting behind the hills."),
    ("Ir-raħal kien siekta, ħlief għall-qanpiena tal-knisja.", "The village was silent, except for the church bell."),
    ("Ix-xiħ qagħad bilqiegħda fuq il-bank, iħares lejn il-baħar.", "The old man sat on the bench, looking at the sea."),
    ("Ħadd ma kien jaf x'kien qed jistenna.", "Nobody knew what he was waiting for."),
])
c.L(34, "Blessings and Wishes: Alla + Verb", "Alla jbierek", [
    ("Alla jbierek, kemm sbuħija!", "God bless, what beauty!"),
    ("Alla jagħtik is-saħħa għal ħafna snin oħra.", "May God give you health for many more years."),
    ("In-nannu, Alla jaħfirlu, kien jgħid hekk.", "Grandpa, God rest his soul, used to say that."),
    ("Alla jagħtih il-ġenna, kien raġel tajjeb.", "God grant him heaven, he was a good man."),
])
c.L(35, "Elevated Descriptions", "Deskrizzjonijiet elevati", [
    ("Il-belt, mibnija fuq il-blat, tħares b'kunfidenza lejn il-baħar.", "The city, built on the rock, looks confidently towards the sea."),
    ("Il-ġebla tal-franka tiddi bid-dawl tad-deheb ta' filgħaxija.", "The limestone glows in the golden evening light."),
    ("Il-kampnari jogħlew fuq il-bjut bħal għassiesa tal-passat.", "The belfries rise above the roofs like guardians of the past."),
    ("Kollox jidher kwiet, iżda kull ħajt jgħid storja.", "Everything seems quiet, but every wall tells a story."),
])
c.L(36, "Formal Historical Narration", "Narrazzjoni storika", [
    ("Fl-1565, l-armata Torka waslet fil-gżira b'eluf ta' suldati.", "In 1565, the Turkish army arrived on the island with thousands of soldiers."),
    ("Il-Kavallieri, flimkien mal-Maltin, iddefendew il-fortizzi għal xhur.", "The Knights, together with the Maltese, defended the fortresses for months."),
    ("F'Settembru, wara telfiet kbar, it-Torok irtiraw.", "In September, after great losses, the Turks withdrew."),
    ("Ftit wara, ġiet imwaqqfa l-belt il-ġdida ta' Valletta.", "Shortly after, the new city of Valletta was founded."),
])
c.L(37, "Editorial and Opinion Writing", "L-editorjal", [
    ("Fil-preżent, il-pajjiż jinsab f'salib it-toroq.", "At present, the country stands at a crossroads."),
    ("Mhuwiex aċċettabbli li d-deċiżjonijiet jittieħdu bil-moħbi.", "It is not acceptable that decisions are taken in secret."),
    ("Il-poplu jistħoqqlu spjegazzjoni ċara.", "The people deserve a clear explanation."),
    ("Huwa d-dmir tal-istampa li tistaqsi.", "It is the duty of the press to ask."),
])
c.L(38, "Word Order for Emphasis", "L-ordni tal-kliem", [
    ("Lil Marija, ħadd ma kien jafha sew.", "Marija, nobody really knew."),
    ("Dan il-ktieb, kitbu missieri.", "This book, my father wrote it."),
    ("Kbira kienet il-ferħa tagħhom.", "Great was their joy."),
    ("Qatt ma rajt baħar daqshekk ċar.", "Never have I seen such a clear sea."),
])
c.L(39, "Formal Transitions in Narrative", "Tranżizzjonijiet", [
    ("Ftit snin wara, il-familja kellha titlaq mill-gżira.", "A few years later, the family had to leave the island."),
    ("Sadanittant, il-gwerra kienet qed tersaq.", "Meanwhile, the war was approaching."),
    ("Dakinhar stess, waslet ittra minn barra.", "That very day, a letter arrived from abroad."),
    ("Minn dak il-mument 'il quddiem, xejn ma baqa' l-istess.", "From that moment on, nothing remained the same."),
])
c.L(40, "Review: Literary and Journalistic Register", "Reviżjoni: ir-reġistru tal-kitba", [
    ("Il-ġurnalist jikteb b'mod ċar u oġġettiv.", "The journalist writes clearly and objectively."),
    ("Il-kittieb, min-naħa l-oħra, jilgħab bil-kliem u bl-immaġini.", "The writer, on the other hand, plays with words and images."),
    ("It-tnejn, madankollu, iridu jagħżlu kull kelma b'attenzjoni.", "Both, however, must choose every word carefully."),
    ("Kitba tajba hija dejjem kitba onesta.", "Good writing is always honest writing."),
])

c.T("c1-circumstance", "How, While and By: billi, Participles and Verb Chains",
    "method: billi + verb (by doing) · manner: motion verb + imperfect (daħal jiġri) · simultaneity: active participle (miexi, ġej, qiegħed) · verbal nouns as subjects",
    "Spanish uses the gerund (-ando, -iendo); Maltese spreads that work over several structures. "
    "Method or cause: billi + verb — tgħallem il-Malti billi jisma' r-radju (he learned Maltese by listening to the radio). "
    "Manner after a verb of motion: a second imperfect verb — daħal jiġri (he came in running), telqet tibki (she left crying). "
    "Simultaneity: an active participle — rajtu miexi lejn il-baħar (I saw him walking towards the sea). "
    "And where Spanish uses the infinitive as a noun, Maltese uses a verbal noun: il-qari jgħin (reading helps).",
    "Billi has two meanings: 'by (doing)' and 'since/because'. Context decides: billi kien tard, telaq = since it was late, he left.",
    [("A", "Kif tgħallimt titkellem hekk tajjeb?", "How did you learn to speak so well?"),
     ("B", "Billi smajt ir-radju kuljum, u billi tkellimt man-nies.", "By listening to the radio every day, and by talking with people."),
     ("A", "Mhux billi qrajt il-grammatika?", "Not by reading the grammar?"),
     ("B", "Dak ukoll, imma l-qari waħdu mhux biżżejjed.", "That too, but reading alone isn't enough.")])

c.L(41, "Verbal Nouns as Subjects", "Nomi verbali", [
    ("Il-qari huwa l-aħjar mod biex titgħallem.", "Reading is the best way to learn."),
    ("Il-mixi kuljum jagħmel il-ġisem b'saħħtu.", "Walking every day makes the body strong."),
    ("It-tagħlim ma jieqaf qatt.", "Learning never stops."),
    ("Il-kitba tirrikjedi paċenzja u dixxiplina.", "Writing requires patience and discipline."),
], topic="c1-circumstance")
c.L(42, "Method: billi", "Billi", [
    ("Tgħallem il-Malti billi sema' r-radju kuljum.", "He learned Maltese by listening to the radio every day."),
    ("Iffrankajna l-flus billi sajjarna d-dar.", "We saved money by cooking at home."),
    ("Billi tagħmel eżerċizzju, tnaqqas l-istress.", "By exercising, you reduce stress."),
    ("Irnexxielha billi ma qatgħetx qalbha.", "She succeeded by not giving up."),
])
c.L(43, "Condition with billi and jekk", "Kundizzjoni", [
    ("Billi tistudja kuljum, tgħaddi żgur.", "By studying every day, you'll surely pass."),
    ("Jekk timxi ma' dan il-pjan, tasal fil-ħin.", "If you follow this plan, you'll arrive on time."),
    ("Billi tħallas kmieni, tirċievi skont.", "By paying early, you receive a discount."),
    ("Biss billi naħdmu flimkien nistgħu nirnexxu.", "Only by working together can we succeed."),
])
c.L(44, "Cause: billi and peress li", "Kawża", [
    ("Billi kien tard, iddeċidejna nibqgħu d-dar.", "Since it was late, we decided to stay home."),
    ("Peress li ma kellux il-flus, ma setax jivvjaġġa.", "Since he didn't have the money, he couldn't travel."),
    ("Billi ħadd ma wieġeb, il-laqgħa ġiet posposta.", "Since nobody answered, the meeting was postponed."),
    ("Peress li l-baħar kien imqalleb, il-vapur ma telaqx.", "Since the sea was rough, the ferry didn't leave."),
])
c.L(45, "Simultaneous Actions", "Żewġ azzjonijiet flimkien", [
    ("Daħal jiġri u qal l-aħbar lil kulħadd.", "He came in running and told everyone the news."),
    ("Telqet tibki mingħajr ma qalet xejn.", "She left crying without saying anything."),
    ("Rajtu miexi lejn il-baħar.", "I saw him walking towards the sea."),
    ("It-tfal waslu jkantaw mill-iskola.", "The children arrived singing from school."),
])
c.L(46, "Formal Nominal Phrases", "Frażijiet formali", [
    ("Wara l-approvazzjoni tal-pjan, bdew ix-xogħlijiet.", "After the approval of the plan, the works began."),
    ("Qabel il-ftuħ tal-mużew, saret ċerimonja qasira.", "Before the opening of the museum, a short ceremony was held."),
    ("Bit-tlestija tal-pont, it-traffiku naqas.", "With the completion of the bridge, traffic decreased."),
    ("Waqt il-preżentazzjoni tar-rapport, il-ministru tkellem fit-tul.", "During the presentation of the report, the minister spoke at length."),
])
c.L(47, "Combining Structures", "Kollox flimkien", [
    ("Billi ħadem bla heda, it-tlestija tal-ktieb saret qabel iż-żmien.", "By working tirelessly, the book was completed ahead of time."),
    ("Wara l-ftuħ tal-ħanut, daħlu n-nies jiġru.", "After the shop opened, people came in running."),
    ("Rajt lil Marija ġejja bil-mod, iżżomm il-ktieb f'idejha.", "I saw Marija coming slowly, holding the book in her hands."),
    ("Il-qari ta' kuljum, billi jiftaħ il-moħħ, jagħmel lill-bniedem aktar umli.", "Daily reading, by opening the mind, makes a person more humble."),
])
c.L(48, "Order of Events in Writing", "L-ordni tal-ġrajjiet", [
    ("Telaq mid-dar u, wara siegħa, wasal l-ajruport.", "He left the house and, an hour later, reached the airport."),
    ("L-ewwel kiteb l-ittra, imbagħad bagħatha.", "First he wrote the letter, then he sent it."),
    ("Waqt li kienet qed taqra, il-bieb ta' quddiem infetaħ.", "While she was reading, the front door opened."),
    ("Wara li ffirma l-kuntratt, ċempel lil martu.", "After he signed the contract, he called his wife."),
])
c.L(49, "Description in Writing", "Deskrizzjoni", [
    ("Is-sajjieda, bilqiegħda fuq il-moll, kienu jsewwu x-xbieki.", "The fishermen, sitting on the quay, were mending the nets."),
    ("It-tfal, jgħajtu u jidħku, ġrew lejn il-bajja.", "The children, shouting and laughing, ran towards the beach."),
    ("Mara xiħa, liebsa l-iswed, kienet miexja lejn il-knisja.", "An old woman, dressed in black, was walking towards the church."),
    ("Il-belt kollha kienet qed tistenna, siekta.", "The whole town was waiting, silent."),
])
c.L(50, "Review: Verbal Nouns and Circumstance", "Reviżjoni", [
    ("Il-vjaġġar jgħallem aktar mill-kotba.", "Travelling teaches more than books."),
    ("Billi tiltaqa' ma' nies ġodda, tifhem kulturi oħra.", "By meeting new people, you understand other cultures."),
    ("Niftakar lil missieri ġej mix-xogħol, għajjien imma kuntent.", "I remember my father coming from work, tired but happy."),
    ("Kien jidħol jkanta, u d-dar kollha tiftaħ.", "He'd come in singing, and the whole house would open up."),
])
c.save()
