from author import Course
c = Course("a1", "a1-4")

c.L(76, "Months and Seasons", "Ix-xhur u l-istaġuni", [
    ("F'Awwissu jagħmel ħafna sħana.", "In August it's very hot."),
    ("F'Jannar jagħmel il-kesħa.", "In January it's cold."),
    ("Inħobb ir-rebbiegħa.", "I love spring."),
    ("Fis-sajf immorru l-baħar.", "In summer we go to the beach."),
])
c.L(77, "Dates", "Id-dati", [
    ("Illum l-għaxra ta' Mejju.", "Today is the tenth of May."),
    ("Għeluq is-snin tiegħi f'Marzu.", "My birthday is in March."),
    ("Il-festa fl-aħħar ta' Lulju.", "The feast is at the end of July."),
    ("X'data hi llum?", "What's the date today?"),
])
c.L(78, "First, Second, Third", "L-ewwel, it-tieni", [
    ("Din l-ewwel darba tiegħi f'Malta.", "This is my first time in Malta."),
    ("Noqgħod fit-tieni sular.", "I live on the second floor."),
    ("It-tielet triq fuq ix-xellug.", "The third street on the left."),
    ("Hu l-ewwel fil-klassi.", "He's first in the class."),
])
c.L(79, "Talking About Age", "L-età", [
    ("Kemm għandek żmien?", "How old are you?"),
    ("Għandi ħmistax-il sena.", "I'm fifteen."),
    ("Binti għandha sitt snin.", "My daughter is six."),
    ("In-nannu għandu disgħin sena.", "Grandpa is ninety."),
])
c.L(80, "Review: Numbers and Time", "Reviżjoni: in-numri", [
    ("Is-sena fiha tnax-il xahar.", "A year has twelve months."),
    ("Il-ġimgħa fiha sebat ijiem.", "A week has seven days."),
    ("Il-jum fih erbgħa u għoxrin siegħa.", "A day has twenty-four hours."),
    ("Is-siegħa fiha sittin minuta.", "An hour has sixty minutes."),
])

c.T("a1-plurals", "Plurals and Adjectives",
    "sound plurals add an ending (karozza → karozzi, karta → karti) · broken plurals: ktieb → kotba, tifel → tfal · adjectives: m / f / plural (kbir, kbira, kbar)",
    "Maltese has two kinds of plural. Sound plurals add an ending, usually -i: karozza → karozzi (cars), karta → karti (papers), kikkra → kikkri (cups). "
    "Broken plurals change the vowels inside the word, as in Arabic: ktieb → kotba (books), tifel → tfal (children), dar → djar (houses), raġel → rġiel (men), kelb → klieb (dogs). "
    "Some plurals are completely different words: mara → nisa (women). "
    "Adjectives have three forms: masculine, feminine and plural: kbir, kbira, kbar (big); ġdid, ġdida, ġodda (new); sabiħ, sabiħa, sbieħ (beautiful).",
    "Because so many plurals are 'broken', learn each noun together with its plural, as Maltese children do.",
    [("A", "Kemm għandek kotba!", "How many books you have!"),
     ("B", "Iva, u t-tfal għandhom aktar.", "Yes, and the children have more."),
     ("A", "Il-kotba tagħhom ġodda?", "Are their books new?"),
     ("B", "Le, qodma, imma sbieħ.", "No, old, but beautiful.")])

c.L(81, "Plurals with -i", "Karozzi u karti", [
    ("Karozza, karozzi.", "Car, cars."),
    ("Karta, karti.", "Paper, papers."),
    ("Kikkra, kikkri.", "Cup, cups."),
    ("Fit-triq hawn ħafna karozzi.", "There are many cars in the street."),
], topic="a1-plurals")
c.L(82, "Broken Plurals", "Kotba u tfal", [
    ("Ktieb, kotba.", "Book, books."),
    ("Kelb, klieb.", "Dog, dogs."),
    ("Dar, djar.", "House, houses."),
    ("Ħabib, ħbieb.", "Friend, friends."),
])
c.L(83, "People in the Plural", "Rġiel u nisa", [
    ("Raġel, rġiel.", "Man, men."),
    ("Mara, nisa.", "Woman, women."),
    ("Tifel, tfal.", "Child, children."),
    ("Ir-rġiel u n-nisa jitkellmu fil-pjazza.", "The men and women are talking in the square."),
])
c.L(84, "More Plurals", "Aktar plurali", [
    ("Triq, toroq.", "Street, streets."),
    ("Ħanut, ħwienet.", "Shop, shops."),
    ("Siġra, siġar.", "Tree, trees."),
    ("Il-ħwienet magħluqa l-Ħadd.", "The shops are closed on Sunday."),
])
c.L(85, "Basic Adjectives", "Kbir u żgħir", [
    ("Kbir, kbira, kbar.", "Big (m, f, pl)."),
    ("Żgħir, żgħira, żgħar.", "Small (m, f, pl)."),
    ("Ġdid, ġdida, ġodda.", "New (m, f, pl)."),
    ("Id-djar ġodda u kbar.", "The houses are new and big."),
])
c.L(86, "Describing People", "In-nies", [
    ("Ħija twil u rqiq.", "My brother is tall and thin."),
    ("Oħti qasira u sabiħa.", "My sister is short and pretty."),
    ("In-nannu xiħ imma b'saħħtu.", "Grandpa is old but strong."),
    ("It-tfal ferħanin.", "The children are happy."),
])
c.L(87, "Bigger and Smaller", "Akbar u iżgħar", [
    ("Malta akbar minn Għawdex.", "Malta is bigger than Gozo."),
    ("Għawdex iżgħar minn Malta.", "Gozo is smaller than Malta."),
    ("Oħti iżgħar minni.", "My sister is younger than me."),
    ("Il-kafè isħan mit-te.", "The coffee is hotter than the tea."),
])
c.L(88, "Sizes and Shapes", "Id-daqs", [
    ("Il-mejda tonda.", "The table is round."),
    ("It-triq dejqa.", "The street is narrow."),
    ("Il-bajja wiesgħa.", "The bay is wide."),
    ("Il-kamra twila u dejqa.", "The room is long and narrow."),
])
c.L(89, "Everyday Adjectives", "Kliem ta' kuljum", [
    ("Il-ħobż frisk.", "The bread is fresh."),
    ("Il-kamra maħmuġa.", "The room is dirty."),
    ("Il-ħanut għali.", "The shop is expensive."),
    ("Il-ħut irħis illum.", "The fish is cheap today."),
])
c.L(90, "Review: Plurals and Adjectives", "Reviżjoni: il-plural", [
    ("Il-kotba ġodda fuq l-ixkaffa.", "The new books are on the shelf."),
    ("Il-klieb kbar jibżgħu mill-qtates.", "The big dogs are afraid of the cats."),
    ("In-nisa sbieħ u l-irġiel twal.", "The women are beautiful and the men tall."),
    ("Il-ħbieb tiegħi kollha Maltin.", "All my friends are Maltese."),
])
c.L(91, "At the Restaurant", "Fir-ristorant", [
    ("Mejda għal tnejn, jekk jogħġbok.", "A table for two, please."),
    ("Għandkom il-menu bl-Ingliż?", "Do you have the menu in English?"),
    ("Nixtieq il-fenek.", "I'd like the rabbit."),
    ("Kien tajjeb ħafna, grazzi.", "It was very good, thanks."),
])
c.L(92, "Shopping", "Ix-xiri", [
    ("Għandkom dan f'daqs ikbar?", "Do you have this in a bigger size?"),
    ("Din il-qmis kemm tiswa?", "How much is this shirt?"),
    ("Hija għalja wisq.", "It's too expensive."),
    ("Nieħu din, grazzi.", "I'll take this one, thanks."),
])
c.L(93, "At Home", "Id-dar", [
    ("Id-dar tagħna għandha tliet kmamar.", "Our house has three rooms."),
    ("Il-kċina kbira.", "The kitchen is big."),
    ("Il-banju ħdejn il-kamra tas-sodda.", "The bathroom is next to the bedroom."),
    ("Fuq il-bejt hawn il-ħasla.", "On the roof there's the washing."),
])
c.L(94, "The Weather", "It-temp", [
    ("Illum ix-xemx.", "Today it's sunny."),
    ("Qed tagħmel ix-xita.", "It's raining."),
    ("Hawn ir-riħ.", "It's windy."),
    ("Għada se jagħmel is-sħana.", "Tomorrow it'll be hot."),
])
c.L(95, "Small Talk", "Ftit kliem", [
    ("X'ġurnata sabiħa!", "What a lovely day!"),
    ("Kif inhi l-familja?", "How's the family?"),
    ("Kollox sew, grazzi.", "All good, thanks."),
    ("Tislijiet lil ommok!", "Greetings to your mother!"),
])
c.L(96, "Health Basics", "Is-saħħa", [
    ("Jien marid.", "I'm ill."),
    ("Għandi uġigħ ta' ras.", "I have a headache."),
    ("Irrid immur għand it-tabib.", "I need to go to the doctor."),
    ("Ixrob ħafna ilma.", "Drink lots of water."),
])
c.L(97, "At the Airport", "Fl-ajruport", [
    ("Il-passaport, jekk jogħġbok.", "Passport, please."),
    ("L-ajruplan jitlaq fl-għaxra.", "The plane leaves at ten."),
    ("Fejn hi l-bagalja tiegħi?", "Where is my suitcase?"),
    ("Merħba f'Malta!", "Welcome to Malta!"),
])
c.L(98, "Free Time", "Il-ħin liberu", [
    ("Fil-ħin liberu naqra.", "In my free time I read."),
    ("Is-Sibt immorru nimxu.", "On Saturday we go walking."),
    ("Il-Ħadd naraw il-futbol.", "On Sunday we watch football."),
    ("U int, x'tagħmel fil-ħin liberu?", "And you, what do you do in your free time?"),
])
c.L(99, "Likes and Dislikes", "Inħobb u ma nħobbx", [
    ("Inħobb il-baħar.", "I love the sea."),
    ("Ma nħobbx il-kesħa.", "I don't like the cold."),
    ("Jogħġobni l-ħobż Malti.", "I like Maltese bread."),
    ("Ma nħobbx il-klieb kbar.", "I don't like big dogs."),
])
c.L(100, "Review: A1 Capstone", "Reviżjoni: l-ewwel livell", [
    ("Jisimni Anna u għandi għoxrin sena.", "My name is Anna and I'm twenty."),
    ("Noqgħod Tas-Sliema u naħdem fi ħanut.", "I live in Sliema and work in a shop."),
    ("Inħobb nitkellem bil-Malti.", "I love speaking Maltese."),
    ("Grazzi u saħħa!", "Thank you and goodbye!"),
])

Q = lambda q, o, a: (q, o, a)
c.R(101, "A Family's Morning", "Filgħodu fid-dar", "A family's morning routine.", [
    ("Il-familja Borg tqum fis-sitta.", "The Borg family gets up at six."),
    ("Il-mama tagħmel il-kafè u l-ħobż biż-żejt.", "Mum makes coffee and bread with oil."),
    ("It-tfal jilbsu għall-iskola.", "The children get dressed for school."),
    ("Il-papà jieħu l-karozza tal-linja fis-sebgħa.", "Dad takes the bus at seven."),
    ("Fis-sebgħa u nofs kulħadd barra mid-dar.", "At half past seven everyone is out of the house."),
], [Q("What time does the family get up?", ["Five", "Six", "Seven", "Eight"], 1),
    Q("What does Mum make?", ["Tea and cake", "Coffee and bread with oil", "Pasta", "Juice"], 1),
    Q("How does Dad go to work?", ["By car", "By bus", "On foot", "By boat"], 1),
    Q("When is everyone out of the house?", ["At seven", "At half past seven", "At eight", "At nine"], 1)])
c.R(102, "A Trip to the Market", "Fis-suq", "Shopping at the Sunday market.", [
    ("Il-Ħadd immur is-suq ta' Marsaxlokk.", "On Sunday I go to the Marsaxlokk market."),
    ("Hemm ħafna ħut frisk.", "There's a lot of fresh fish there."),
    ("Nixtri l-lampuki u ftit tadam.", "I buy lampuki and a few tomatoes."),
    ("Il-ħut jiswa għaxar ewro.", "The fish costs ten euros."),
    ("Imbagħad nixrob kafè ħdejn il-baħar.", "Then I drink a coffee by the sea."),
], [Q("Which market does the speaker go to?", ["Valletta", "Marsaxlokk", "Rabat", "Mosta"], 1),
    Q("What is there a lot of?", ["Meat", "Fresh fish", "Clothes", "Books"], 1),
    Q("How much does the fish cost?", ["Five euros", "Ten euros", "Twenty euros", "Two euros"], 1),
    Q("What does the speaker do afterwards?", ["Goes home", "Drinks a coffee by the sea", "Swims", "Sleeps"], 1)])
c.R(103, "My First Day at Work", "L-ewwel jum tax-xogħol", "A new job in an office.", [
    ("Illum l-ewwel jum tiegħi fl-uffiċċju.", "Today is my first day at the office."),
    ("L-uffiċċju fil-Belt, ħdejn il-pjazza.", "The office is in Valletta, next to the square."),
    ("Il-kollegi tiegħi Maltin u Taljani.", "My colleagues are Maltese and Italian."),
    ("Il-kap tiegħi jismu s-Sinjur Zammit.", "My boss is called Mr Zammit."),
    ("Ix-xogħol diffiċli, imma nħobbu.", "The work is difficult, but I like it."),
], [Q("Where is the office?", ["In Sliema", "In Valletta", "In Gozo", "In Mdina"], 1),
    Q("Where are the colleagues from?", ["England and France", "Malta and Italy", "Spain", "Germany"], 1),
    Q("What is the boss called?", ["Mr Borg", "Mr Zammit", "Mr Camilleri", "Mr Vella"], 1),
    Q("How is the work?", ["Easy and boring", "Difficult, but liked", "Terrible", "Very short"], 1)])
c.R(104, "A Rainy Day at Home", "Jum ta' xita", "Staying in when it rains.", [
    ("Illum qed tagħmel ix-xita qawwija.", "Today it's raining hard."),
    ("Ma mmorrux il-baħar.", "We're not going to the beach."),
    ("It-tfal jilagħbu l-karti fis-salott.", "The children play cards in the living room."),
    ("Jien naqra ktieb u nixrob it-te.", "I read a book and drink tea."),
    ("Filgħaxija nsajru flimkien.", "In the evening we cook together."),
], [Q("What is the weather like?", ["Sunny", "Raining hard", "Windy", "Cold and dry"], 1),
    Q("Where are they not going?", ["To school", "To the beach", "To church", "To the shop"], 1),
    Q("What do the children do?", ["Sleep", "Play cards", "Watch TV", "Draw"], 1),
    Q("What do they do in the evening?", ["Go out", "Cook together", "Go to bed", "Swim"], 1)])
c.R(105, "Planning a Birthday Party", "Festa ta' għeluq is-snin", "Getting ready for a party.", [
    ("Is-Sibt għeluq is-snin ta' Sara.", "On Saturday it's Sara's birthday."),
    ("Għandha għaxar snin.", "She's ten."),
    ("Ommha tagħmel kejk kbir taċ-ċikkulata.", "Her mother makes a big chocolate cake."),
    ("Jiġu għoxrin tifel u tifla.", "Twenty boys and girls are coming."),
    ("Il-festa tibda fit-tlieta u tispiċċa fis-sitta.", "The party starts at three and ends at six."),
], [Q("How old is Sara?", ["Eight", "Ten", "Twelve", "Twenty"], 1),
    Q("What kind of cake is it?", ["Fruit", "Chocolate", "Lemon", "Cheese"], 1),
    Q("How many children are coming?", ["Ten", "Twenty", "Five", "Thirty"], 1),
    Q("When does the party end?", ["At three", "At six", "At eight", "At noon"], 1)])
c.R(106, "A Day on the Farm", "Jum fir-razzett", "A visit to a farm with animals.", [
    ("Il-Ħadd immorru razzett f'Għawdex.", "On Sunday we go to a farm in Gozo."),
    ("Hemm żiemel, ħmar u ħafna nagħaġ.", "There's a horse, a donkey and many sheep."),
    ("It-tfal jagħtu l-ikel lill-mogħoż.", "The children feed the goats."),
    ("Il-bidwi juri l-bajd tat-tiġieġ.", "The farmer shows the hens' eggs."),
    ("Fl-aħħar nixtru l-ġbejniet.", "At the end we buy ġbejniet."),
], [Q("Where is the farm?", ["In Malta", "In Gozo", "In Sicily", "In Valletta"], 1),
    Q("Which animals are there?", ["Lions", "A horse, a donkey and sheep", "Fish", "Dogs only"], 1),
    Q("What do the children do?", ["Ride the horse", "Feed the goats", "Collect eggs", "Sleep"], 1),
    Q("What do they buy?", ["Bread", "Ġbejniet", "Wine", "Milk"], 1)])
c.R(107, "Learning Maltese", "Nitgħallem il-Malti", "A newcomer learns the language.", [
    ("Jisimni Tom u jien Ingliż.", "My name is Tom and I'm English."),
    ("Ilni sena noqgħod Malta.", "I've lived in Malta for a year."),
    ("Kull nhar ta' Erbgħa immur lezzjoni tal-Malti.", "Every Wednesday I go to a Maltese lesson."),
    ("Il-Malti diffiċli, imma sabiħ.", "Maltese is difficult, but beautiful."),
    ("Issa nista' nordna l-kafè bil-Malti!", "Now I can order coffee in Maltese!"),
], [Q("Where is Tom from?", ["Italy", "England", "Malta", "France"], 1),
    Q("How long has he lived in Malta?", ["A month", "A year", "Ten years", "A week"], 1),
    Q("When is his lesson?", ["Monday", "Wednesday", "Friday", "Sunday"], 1),
    Q("What can he do now?", ["Drive", "Order coffee in Maltese", "Write a book", "Nothing"], 1)])
c.R(108, "A Visit to the Doctor", "Għand it-tabib", "Feeling ill and seeing the doctor.", [
    ("Illum jien marida.", "Today I'm ill."),
    ("Għandi uġigħ ta' żaqq u ma rridx niekol.", "I have a stomach ache and don't want to eat."),
    ("Immur għand it-tabib fl-għaxra.", "I go to the doctor at ten."),
    ("It-tabib jgħid li rrid nistrieħ.", "The doctor says I have to rest."),
    ("Għada nista' mmur ix-xogħol.", "Tomorrow I can go to work."),
], [Q("What hurts?", ["Her head", "Her stomach", "Her foot", "Her back"], 1),
    Q("When does she go to the doctor?", ["At eight", "At ten", "At noon", "In the evening"], 1),
    Q("What does the doctor say?", ["Go to work", "She has to rest", "Eat a lot", "Go to hospital"], 1),
    Q("When can she go to work?", ["Today", "Tomorrow", "Next week", "Never"], 1)])
c.R(109, "A Lesson from My Grandfather", "In-nannu tiegħi", "What a grandfather teaches.", [
    ("In-nannu tiegħi kien sajjied.", "My grandfather was a fisherman."),
    ("Issa għandu tmenin sena.", "Now he's eighty."),
    ("Kull filgħodu jimxi ħdejn il-port.", "Every morning he walks by the harbour."),
    ("Jgħidli: \"Ix-xogħol u l-familja huma kollox.\"", "He tells me: \"Work and family are everything.\""),
    ("Inħobb nisma' l-istejjer tiegħu.", "I love listening to his stories."),
], [Q("What was grandpa's job?", ["Farmer", "Fisherman", "Teacher", "Doctor"], 1),
    Q("How old is he?", ["Sixty", "Eighty", "Ninety", "Seventy"], 1),
    Q("Where does he walk?", ["In the fields", "By the harbour", "In the city", "In church"], 1),
    Q("What does he say is everything?", ["Money", "Work and family", "The sea", "Food"], 1)])
c.R(110, "A New Beginning", "Bidu ġdid", "Moving into a new home.", [
    ("Ġorġ u Rita għandhom dar ġdida.", "Ġorġ and Rita have a new house."),
    ("Id-dar fil-Mellieħa, qrib il-baħar.", "The house is in Mellieħa, near the sea."),
    ("Għandha żewġ kmamar tas-sodda u ġnien żgħir.", "It has two bedrooms and a small garden."),
    ("Il-ġirien ġentili ħafna.", "The neighbours are very kind."),
    ("Huma ferħanin ħafna fid-dar il-ġdida.", "They are very happy in the new house."),
], [Q("Where is the new house?", ["In Valletta", "In Mellieħa", "In Gozo", "In Mosta"], 1),
    Q("How many bedrooms does it have?", ["One", "Two", "Three", "Four"], 1),
    Q("What are the neighbours like?", ["Noisy", "Very kind", "Old", "Unfriendly"], 1),
    Q("How do Ġorġ and Rita feel?", ["Sad", "Very happy", "Tired", "Worried"], 1)])
c.save()
