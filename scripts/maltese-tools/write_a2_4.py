from author import Course
c = Course("a2", "a2-4")

c.L(76, "Preparing for an Event", "Inħejju għal attività", [
    ("Il-festa tar-raħal se tkun il-Ħadd.", "The village feast will be on Sunday."),
    ("Qed inżejnu t-triq bil-bnadar.", "We're decorating the street with flags."),
    ("Il-banda se ddoqq fil-pjazza.", "The band will play in the square."),
    ("Filgħaxija se jkun hemm il-murtali.", "In the evening there will be fireworks."),
])
c.L(77, "Goals and Dreams", "Għanijiet u ħolm", [
    ("Il-ħolma tiegħi hi li nżur il-Ġappun.", "My dream is to visit Japan."),
    ("Irrid nitgħallem indoqq il-pjanu.", "I want to learn to play the piano."),
    ("Oħti trid issir tabiba.", "My sister wants to become a doctor."),
    ("Xi darba se nikteb ktieb.", "One day I'm going to write a book."),
])
c.L(78, "What Will Happen", "X'se jiġri", [
    ("X'se jiġri jekk tagħmel ix-xita?", "What will happen if it rains?"),
    ("Jekk tagħmel ix-xita, se nibqgħu d-dar.", "If it rains, we'll stay at home."),
    ("Il-prezzijiet se jogħlew din is-sena.", "Prices will go up this year."),
    ("Ħadd ma jaf x'se jiġri għada.", "Nobody knows what will happen tomorrow."),
])
c.L(79, "Warnings and Reminders", "Twissijiet", [
    ("Oqgħod attent, it-triq tiżloq!", "Be careful, the road is slippery!"),
    ("Tinsiex iċ-ċwievet!", "Don't forget the keys!"),
    ("Agħlaq il-bieb meta toħroġ.", "Close the door when you go out."),
    ("Ftakar li għada għandek eżami.", "Remember that you have an exam tomorrow."),
])
c.L(80, "Review: Talking About the Future", "Reviżjoni: il-futur", [
    ("Is-sajf li ġej se mmorru Għawdex.", "Next summer we'll go to Gozo."),
    ("Se nikru dar żgħira ħdejn il-baħar.", "We'll rent a small house near the sea."),
    ("Kuljum se ngħumu u nimxu.", "Every day we'll swim and walk."),
    ("Mhux se naħsbu fix-xogħol.", "We won't think about work."),
])

c.T("a2-comparative", "Comparing: akbar, isbaħ, aktar ... minn",
    "special form (akbar, isbaħ, eħfef) + minn · aktar / iktar + adjective + minn · l-akbar = the biggest",
    "Many common Maltese adjectives have their own 'more' form, made from the root on the pattern a_ba_: kbir → akbar (bigger), "
    "sabiħ → isbaħ (more beautiful), żgħir → iżgħar (smaller), twil → itwal (taller), qadim → eqdem (older). 'Than' is minn: Malta akbar minn Għawdex. "
    "Other adjectives, especially borrowed ones, simply take aktar (or iktar) 'more': aktar interessanti minn. "
    "Put the article in front for 'the most': l-akbar belt (the biggest city), l-isbaħ jum (the most beautiful day).",
    "Aħjar (better) and agħar (worse) are the comparatives of tajjeb and ħażin.",
    [("A", "Liema hi l-akbar, Malta jew Għawdex?", "Which is bigger, Malta or Gozo?"),
     ("B", "Malta akbar, imma Għawdex isbaħ.", "Malta is bigger, but Gozo is more beautiful."),
     ("A", "Jien naħseb li t-tnejn sbieħ.", "I think both are beautiful.")])

c.L(81, "Comparing Cities", "Inqabblu l-bliet", [
    ("Il-Belt Valletta iżgħar minn Londra.", "Valletta is smaller than London."),
    ("Ruma hija eqdem minn Pariġi.", "Rome is older than Paris."),
    ("Fis-sajf Malta isħan mill-Ingilterra.", "In summer Malta is hotter than England."),
    ("Il-Belt hija aktar storbjuża mill-Imdina.", "Valletta is noisier than Mdina."),
], topic="a2-comparative")
c.L(82, "Comparing Prices", "Inqabblu l-prezzijiet", [
    ("Is-suq irħas mis-supermarket.", "The market is cheaper than the supermarket."),
    ("Din il-karozza tiswa aktar minn dik.", "This car costs more than that one."),
    ("Il-ħajja saret ħafna aktar għalja.", "Life has become much more expensive."),
    ("L-irħas biljett jiswa għoxrin ewro.", "The cheapest ticket costs twenty euros."),
])
c.L(83, "Talking About Hobbies", "Il-passatempi", [
    ("Fil-ħin liberu tiegħi naqra u npinġi.", "In my free time I read and draw."),
    ("Ħija jiġbor il-bolol.", "My brother collects stamps."),
    ("Oħti tħobb iż-żfin.", "My sister loves dancing."),
    ("Is-sajd huwa l-passatemp ta' missieri.", "Fishing is my father's hobby."),
])
c.L(84, "Sports", "L-isport", [
    ("Il-futbol huwa l-iktar sport popolari f'Malta.", "Football is the most popular sport in Malta."),
    ("Nilgħab it-tennis darbtejn fil-ġimgħa.", "I play tennis twice a week."),
    ("It-tim tagħna rebaħ il-logħba.", "Our team won the match."),
    ("Ilbieraħ tlifna tnejn għal wieħed.", "Yesterday we lost two to one."),
])
c.L(85, "Music and Movies", "Mużika u films", [
    ("Liema mużika tħobb?", "What music do you like?"),
    ("Jogħġobni l-mużika klassika, speċjalment filgħaxija.", "I like classical music, especially in the evening."),
    ("Il-film li rajna lbieraħ kien twil wisq.", "The film we saw yesterday was too long."),
    ("Nippreferi l-kotba mill-films.", "I prefer books to films."),
])
c.L(86, "Giving Opinions", "Nagħtu l-opinjoni", [
    ("Naħseb li għandek raġun.", "I think you're right."),
    ("Fl-opinjoni tiegħi, il-belt hija mimlija wisq.", "In my opinion, the city is too crowded."),
    ("Ma naħsibx li hija idea tajba.", "I don't think it's a good idea."),
    ("X'taħseb int?", "What do you think?"),
])
c.L(87, "Agreeing and Disagreeing", "Naqblu u ma naqblux", [
    ("Naqbel miegħek mija fil-mija.", "I agree with you one hundred percent."),
    ("Ma naqbilx, jiddispjaċini.", "I don't agree, I'm sorry."),
    ("Forsi għandek raġun, imma mhux ċert.", "Maybe you're right, but I'm not sure."),
    ("Eżatt, hekk naħseb jien ukoll.", "Exactly, that's what I think too."),
])
c.L(88, "Talents and Skills", "Talenti", [
    ("Naf insuq imma ma nafx ngħum.", "I can drive but I can't swim."),
    ("Ommi taf issajjar tajjeb ħafna.", "My mother can cook very well."),
    ("Ħabibi jkanta bħal anġlu.", "My friend sings like an angel."),
    ("Taf titkellem bit-Taljan?", "Can you speak Italian?"),
])
c.L(89, "The Best and the Worst", "L-aħjar u l-agħar", [
    ("Dan l-aħjar restorant fil-belt.", "This is the best restaurant in the city."),
    ("Kien l-agħar jum f'ħajti.", "It was the worst day of my life."),
    ("Ġunju huwa l-isbaħ xahar.", "June is the most beautiful month."),
    ("Ħija l-iżgħar fil-klassi.", "My brother is the youngest in the class."),
])
c.L(90, "Review: Opinions and Comparisons", "Reviżjoni: opinjonijiet", [
    ("Naħseb li l-ħajja f'Għawdex hija aktar trankwilla.", "I think life in Gozo is quieter."),
    ("Imma x-xogħol f'Malta huwa aħjar.", "But work in Malta is better."),
    ("Ħabibti ma taqbilx miegħi.", "My friend doesn't agree with me."),
    ("Għaliha l-belt hija l-aqwa post.", "For her the city is the best place."),
])
c.L(91, "Technology in Daily Life", "It-teknoloġija", [
    ("Kuljum nuża l-kompjuter għax-xogħol.", "Every day I use the computer for work."),
    ("Ommi tibgħat messaġġi fuq it-telefon.", "My mother sends messages on the phone."),
    ("L-internet f'dan il-post bil-mod ħafna.", "The internet in this place is very slow."),
    ("It-teknoloġija tagħmel il-ħajja aktar faċli.", "Technology makes life easier."),
])
c.L(92, "Social Media", "Il-midja soċjali", [
    ("Oħti tpoġġi ritratti kuljum.", "My sister posts photos every day."),
    ("Ma nħobbx nara l-aħbarijiet foloz.", "I don't like seeing fake news."),
    ("Il-ħbieb tiegħi kollha għandhom profil.", "All my friends have a profile."),
    ("Kultant nitfi kollox għal ġurnata.", "Sometimes I switch everything off for a day."),
])
c.L(93, "Working from Home", "Naħdem mid-dar", [
    ("Darbtejn fil-ġimgħa naħdem mid-dar.", "Twice a week I work from home."),
    ("Ma għandix għalfejn insuq.", "I don't have to drive."),
    ("Il-laqgħat isiru fuq il-kompjuter.", "Meetings take place on the computer."),
    ("Kultant inħossni waħdi.", "Sometimes I feel alone."),
])
c.L(94, "Online Shopping", "Xiri onlajn", [
    ("Xtrajt iż-żraben fuq l-internet.", "I bought the shoes on the internet."),
    ("Il-pakkett wasal wara ġimgħa.", "The package arrived after a week."),
    ("Iż-żraben kienu żgħar wisq.", "The shoes were too small."),
    ("Bgħatt iż-żraben lura u xtrajt oħrajn.", "I sent the shoes back and bought others."),
])
c.L(95, "Staying Connected", "Nibqgħu f'kuntatt", [
    ("Ħija jgħix barra, imma nitkellmu kull ġimgħa.", "My brother lives abroad, but we talk every week."),
    ("Nibagħtu ritratti tat-tfal lin-nanna.", "We send photos of the children to grandma."),
    ("Bil-vidjo nistgħu naraw lil xulxin.", "With video we can see each other."),
    ("Iżda xejn ma jieħu post il-laqgħa wiċċ imb wiċċ.", "But nothing replaces meeting face to face."),
])
c.L(96, "A Typical Week", "Ġimgħa tipika", [
    ("Mit-Tnejn sal-Ġimgħa naħdem.", "From Monday to Friday I work."),
    ("L-Erbgħa filgħaxija mmur il-ġinnasju.", "On Wednesday evening I go to the gym."),
    ("Is-Sibt naqdi x-xiri u naħsel il-ħwejjeġ.", "On Saturday I do the shopping and wash the clothes."),
    ("Il-Ħadd hu għall-familja.", "Sunday is for the family."),
])
c.L(97, "Reflecting on Growth", "Kif kbirt", [
    ("Meta kont żgħir kont mistħi ħafna.", "When I was young I was very shy."),
    ("Issa nitkellem ma' kulħadd.", "Now I talk to everyone."),
    ("Tgħallimt ħafna mill-iżbalji tiegħi.", "I learned a lot from my mistakes."),
    ("Illum jien aktar kunfidenti.", "Today I'm more confident."),
])
c.L(98, "Advice for the Future", "Pariri għall-futur", [
    ("Studja ħafna u taqtax qalbek.", "Study hard and don't lose heart."),
    ("Ħu ħsieb saħħtek.", "Take care of your health."),
    ("Ivvjaġġa meta tkun żgħir.", "Travel while you're young."),
    ("Isma' minn ommok!", "Listen to your mother!"),
])
c.L(99, "What I've Learned", "X'tgħallimt", [
    ("Tgħallimt nitkellem bil-Malti ftit ftit.", "I learned to speak Maltese little by little."),
    ("Issa nifhem meta n-nies jitkellmu bil-mod.", "Now I understand when people speak slowly."),
    ("Għadni nagħmel ħafna żbalji.", "I still make a lot of mistakes."),
    ("Imma kuljum nitgħallem xi ħaġa ġdida.", "But every day I learn something new."),
])
c.L(100, "Review: A Complete Picture", "Reviżjoni: l-istampa sħiħa", [
    ("Jien jisimni Sara u ilni ngħix Malta sentejn.", "My name is Sara and I've been living in Malta for two years."),
    ("Qabel kont ngħix Londra.", "Before, I used to live in London."),
    ("Jogħġobni ħafna x-xemx u l-ikel Malti.", "I really like the sun and Maltese food."),
    ("Is-sena d-dieħla se nibqa' hawn.", "Next year I'm going to stay here."),
])

Q = lambda q, o, a: (q, o, a)
c.R(101, "A Family's Morning", "Filgħodu tal-familja", "A short story about a Maltese family's morning.", [
    ("Kuljum il-familja Borg tqum fis-sitta u nofs.", "Every day the Borg family gets up at half past six."),
    ("Is-Sinjura Borg tagħmel il-kafè waqt li t-tfal jilbsu għall-iskola.", "Mrs Borg makes coffee while the children get dressed for school."),
    ("Is-Sur Borg jiekol malajr għax irid jasal kmieni għax-xogħol.", "Mr Borg eats quickly because he wants to arrive early at work."),
    ("Fis-sebgħa u nofs, kulħadd joħroġ mid-dar flimkien.", "At half past seven, everyone leaves the house together."),
    ("Hija drawwa sempliċi, imma jħobbu jibdew il-ġurnata bħala familja.", "It's a simple habit, but they love to start the day as a family."),
], [Q("What time does the Borg family get up?", ["Six o'clock", "Half past six", "Seven o'clock", "Half past seven"], 1),
    Q("Why does Mr Borg eat quickly?", ["He is not hungry", "He wants to arrive early at work", "He has to take the children", "He doesn't like coffee"], 1),
    Q("What does the family like?", ["Sleeping late", "Eating out", "Starting the day together", "Walking to school"], 2)])
c.R(102, "A Trip to the Market", "Fis-suq tal-Belt", "Rita goes to the market on Saturday.", [
    ("Is-Sibt filgħodu Rita marret is-suq bil-karozza tal-linja.", "On Saturday morning Rita went to the market by bus."),
    ("Xtrat it-tadam, il-basal u kilo larinġ.", "She bought tomatoes, onions and a kilo of oranges."),
    ("Il-bejjiegħ tal-ħut kien qed jgħajjat bil-qawwa.", "The fish seller was shouting loudly."),
    ("Rita xtrat ħuta kbira għall-ikel tal-Ħadd.", "Rita bought a big fish for Sunday lunch."),
    ("Meta waslet id-dar, kienet għajjiena imma ferħana.", "When she got home, she was tired but happy."),
], [Q("How did Rita go to the market?", ["On foot", "By car", "By bus", "By ferry"], 2),
    Q("What did she buy for Sunday?", ["A rabbit", "A big fish", "A cake", "Bread"], 1),
    Q("How did she feel at home?", ["Angry", "Ill", "Tired but happy", "Bored"], 2)])
c.R(103, "My First Job", "L-ewwel xogħol tiegħi", "Ġorġ remembers his first job.", [
    ("L-ewwel xogħol tiegħi kien f'ħanut tal-ħelu fir-Rabat.", "My first job was in a sweet shop in Rabat."),
    ("Kelli sittax-il sena u kont naħdem is-Sibt biss.", "I was sixteen and I worked only on Saturdays."),
    ("Is-sid kien raġel xiħ u twajjeb ħafna.", "The owner was an old and very kind man."),
    ("Tgħallimt nagħmel l-imqaret minnu.", "I learned to make imqaret from him."),
    ("Sal-lum, meta nsajjar, niftakar fih.", "To this day, when I cook, I remember him."),
], [Q("Where was the shop?", ["Valletta", "Rabat", "Gozo", "Sliema"], 1),
    Q("How old was Ġorġ?", ["Fourteen", "Sixteen", "Eighteen", "Twenty"], 1),
    Q("What does he remember when he cooks?", ["His mother", "The old owner", "His school", "His first car"], 1)])
c.R(104, "A Rainy Day at Home", "Jum tax-xita d-dar", "A family spends a rainy Sunday indoors.", [
    ("Il-Ħadd kienet qed tagħmel ix-xita qawwija.", "On Sunday it was raining heavily."),
    ("Ma stajniex noħorġu, allura bqajna d-dar.", "We couldn't go out, so we stayed at home."),
    ("Missieri lagħab il-karti mat-tfal.", "My father played cards with the children."),
    ("Ommi għamlet soppa sħuna u ħobż frisk.", "My mother made a hot soup and fresh bread."),
    ("Fl-aħħar kien wieħed mill-isbaħ jiem tas-sena.", "In the end it was one of the most beautiful days of the year."),
], [Q("Why did they stay at home?", ["It was raining", "They were ill", "It was too hot", "The car broke"], 0),
    Q("What did the father do?", ["He cooked", "He slept", "He played cards with the children", "He watched TV"], 2),
    Q("How was the day in the end?", ["Boring", "One of the most beautiful", "Very long", "Sad"], 1)])
c.R(105, "Planning a Birthday Party", "Festa ta' għeluq snin", "Anna plans a surprise for her husband.", [
    ("Anna trid tagħmel festa sorpriża għal żewġha.", "Anna wants to throw a surprise party for her husband."),
    ("Se tistieden il-ħbieb u l-qraba kollha.", "She's going to invite all the friends and relatives."),
    ("Iz-zija se tagħmel torta kbira taċ-ċikkulata.", "The aunt is going to make a big chocolate cake."),
    ("Il-festa se tkun is-Sibt filgħaxija fil-ġnien.", "The party will be on Saturday evening in the garden."),
    ("Żewġha ma jaf xejn, u Anna qed tinkwieta li xi ħadd se jgħidlu.", "Her husband knows nothing, and Anna is worried someone will tell him."),
], [Q("Who is the party for?", ["Anna", "Her husband", "The aunt", "The children"], 1),
    Q("Who will make the cake?", ["Anna", "The aunt", "A shop", "The husband"], 1),
    Q("What is Anna worried about?", ["The weather", "The cake", "That someone will tell him", "The money"], 2)])
c.R(106, "A Memorable Trip", "Vjaġġ sabiħ", "A trip to Sicily that started badly.", [
    ("Is-sena l-oħra morna Sqallija bil-vapur.", "Last year we went to Sicily by ship."),
    ("Il-baħar kien imqalleb u kulħadd ħassu ħażin.", "The sea was rough and everyone felt ill."),
    ("Imma meta wasalna, il-belt kienet sabiħa ħafna.", "But when we arrived, the city was very beautiful."),
    ("Kilna l-ġelat kuljum u żorna l-Etna.", "We ate ice cream every day and visited Etna."),
    ("Nixtieq immur lura s-sena d-dieħla.", "I'd like to go back next year."),
], [Q("How did they travel?", ["By plane", "By ship", "By car", "By train"], 1),
    Q("What was the sea like?", ["Calm", "Rough", "Cold", "Warm"], 1),
    Q("What did they eat every day?", ["Pizza", "Fish", "Ice cream", "Pasta"], 2)])
c.R(107, "Learning to Cook", "Nitgħallem insajjar", "Toni learns a recipe from his grandmother.", [
    ("In-nanna ta' Toni hija l-aqwa koka fil-familja.", "Toni's grandmother is the best cook in the family."),
    ("Is-Sibt Toni mar għandha biex jitgħallem.", "On Saturday Toni went to her to learn."),
    ("L-ewwel qattgħu l-basal u t-tadam flimkien.", "First they chopped the onion and the tomatoes together."),
    ("Imbagħad in-nanna sajret il-fenek quddiemu.", "Then grandma cooked the rabbit in front of him."),
    ("Il-fenek ta' Toni ma kienx perfett, imma kulħadd kielu.", "Toni's rabbit wasn't perfect, but everyone ate it."),
], [Q("Who taught Toni?", ["His mother", "His grandmother", "A chef", "His aunt"], 1),
    Q("What did they cook?", ["Fish", "Soup", "Rabbit", "Pasta"], 2),
    Q("Was Toni's dish perfect?", ["Yes", "No, but everyone ate it", "No, nobody ate it", "It burned"], 1)])
c.R(108, "A Health Scare", "Biża' għas-saħħa", "Karmen's father falls ill.", [
    ("Ilbieraħ missier Karmen ħassu ħażin fix-xogħol.", "Yesterday Karmen's father felt ill at work."),
    ("Sħabu ċemplu lit-tabib malajr.", "His colleagues called the doctor quickly."),
    ("Ħaduh l-isptar u għamlulu ħafna testijiet.", "They took him to hospital and did a lot of tests."),
    ("Fortunatament, ma kien xejn serju.", "Fortunately, it was nothing serious."),
    ("It-tabib qallu biex jistrieħ u jiekol aħjar.", "The doctor told him to rest and eat better."),
], [Q("Where did he feel ill?", ["At home", "At work", "In the car", "At the market"], 1),
    Q("Was it serious?", ["Yes, very", "No, nothing serious", "Nobody knows", "He is still in hospital"], 1),
    Q("What did the doctor say?", ["Go back to work", "Rest and eat better", "Take a trip", "Stop walking"], 1)])
c.R(109, "A Lesson from My Grandfather", "Lezzjoni min-nannu", "A grandfather's simple advice.", [
    ("In-nannu tiegħi kien sajjied f'Marsaxlokk.", "My grandfather was a fisherman in Marsaxlokk."),
    ("Kull filgħodu kien joħroġ bid-dgħajsa qabel ix-xemx.", "Every morning he used to go out in the boat before sunrise."),
    ("Darba staqsejtu għaliex dejjem kien kalm.", "Once I asked him why he was always calm."),
    ("Qalli: \"Il-baħar jgħallem il-paċenzja.\"", "He told me: \"The sea teaches patience.\""),
    ("Sal-lum niftakar dak il-kliem kull meta nara l-baħar.", "To this day I remember those words whenever I see the sea."),
], [Q("What was the grandfather's job?", ["Teacher", "Fisherman", "Baker", "Farmer"], 1),
    Q("When did he go out?", ["At night", "Before sunrise", "At noon", "In the evening"], 1),
    Q("What does the sea teach, according to him?", ["Courage", "Patience", "Swimming", "Fear"], 1)])
c.R(110, "A New Beginning", "Bidu ġdid", "Sara moves to Malta.", [
    ("Sentejn ilu Sara telqet minn Londra u ġiet tgħix Malta.", "Two years ago Sara left London and came to live in Malta."),
    ("Fil-bidu ma kienet taf lil ħadd.", "At the beginning she didn't know anyone."),
    ("Bdiet tmur lezzjonijiet tal-Malti darbtejn fil-ġimgħa.", "She started going to Maltese lessons twice a week."),
    ("Issa għandha ħafna ħbieb u xogħol ġdid.", "Now she has many friends and a new job."),
    ("Tgħid li Malta saret id-dar tagħha.", "She says that Malta has become her home."),
], [Q("Where did Sara live before?", ["Rome", "London", "Gozo", "Paris"], 1),
    Q("What did she start doing?", ["Swimming", "Maltese lessons", "Cooking", "Working at night"], 1),
    Q("What does she say about Malta?", ["It's too hot", "It has become her home", "She wants to leave", "It's expensive"], 1)])
c.save()
