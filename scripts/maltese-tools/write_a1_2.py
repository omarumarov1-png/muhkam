from author import Course
c = Course("a1", "a1-2")

c.L(26, "One and Many", "Wieħed u ħafna", [
    ("Ktieb wieħed, żewġ kotba.", "One book, two books."),
    ("Tifel wieħed, ħafna tfal.", "One child, many children."),
    ("Karozza waħda, tliet karozzi.", "One car, three cars."),
    ("Dar waħda, ħafna djar.", "One house, many houses."),
])
c.L(27, "Describing Things", "Niddeskrivu", [
    ("Kelb żgħir, kelba żgħira.", "A small dog, a small female dog."),
    ("Ir-ristorant ġdid.", "The restaurant is new."),
    ("Il-kamra nadifa.", "The room is clean."),
    ("Il-kafè sħun wisq.", "The coffee is too hot."),
])
c.L(28, "This and That", "Dan u dak", [
    ("Dan il-ktieb tiegħi.", "This book is mine."),
    ("Din il-karozza ta' missieri.", "This car is my father's."),
    ("Dak ir-raġel għalliem.", "That man is a teacher."),
    ("Dik il-mara tabiba.", "That woman is a doctor."),
])
c.L(29, "Colours", "Il-kuluri", [
    ("Il-baħar ikħal.", "The sea is blue."),
    ("Is-sema kaħla llum.", "The sky is blue today."),
    ("Il-qmis bajda.", "The shirt is white."),
    ("Il-bieb aħdar.", "The door is green."),
])
c.L(30, "Review: Gender and the Article", "Reviżjoni: il-ġens", [
    ("It-tifel twil, it-tifla qasira.", "The boy is tall, the girl is short."),
    ("Ix-xemx sabiħa llum.", "The sun is lovely today."),
    ("L-ilma kiesaħ.", "The water is cold."),
    ("Id-dar ta' Rita ħamra.", "Rita's house is red."),
])

c.T("a1-possession", "My, Your: tiegħi and ommi",
    "noun + tiegħi, tiegħek, tiegħu, tagħha, tagħna, tagħkom, tagħhom · family words + ending: ommi, missieri, ħija, oħti",
    "To say 'my', 'your', 'his' and so on, put the article on the noun and tiegħ- / tagħ- after it: il-karozza tiegħi (my car), id-dar tagħna (our house), il-kelb tiegħu (his dog). "
    "For 'of' between two nouns, use ta': il-karozza ta' Pawlu (Pawlu's car). With the article it joins up: tal-, tat-, tad- ...: il-bieb tad-dar (the door of the house). "
    "Close family words and body parts usually take a short ending instead: ommi (my mother), missieri (my father), ħija (my brother), oħti (my sister), ommok (your mother), ommu (his mother). "
    "Direct objects need no special form: Nixtri l-ħobż (I buy the bread). For people, lil can mark the object: Nara lil Marija (I see Marija).",
    "Nouns with a possessive ending never take il-: say ommi, not il-ommi.",
    [("A", "Din il-karozza tiegħek?", "Is this car yours?"),
     ("B", "Le, ta' ħija.", "No, my brother's."),
     ("A", "U fejn hi tiegħek?", "And where is yours?"),
     ("B", "M'għandix karozza. Nimxi!", "I don't have a car. I walk!")])

c.L(31, "My and Your", "Tiegħi u tiegħek", [
    ("Il-ktieb tiegħi fuq is-siġġu.", "My book is on the chair."),
    ("Fejn hu t-telefon tiegħek?", "Where is your phone?"),
    ("Il-kelb tiegħu kbir.", "His dog is big."),
    ("Il-kamra tagħha żgħira.", "Her room is small."),
], topic="a1-possession")
c.L(32, "Our and Their", "Tagħna u tagħhom", [
    ("Id-dar tagħna qrib il-baħar.", "Our house is near the sea."),
    ("Il-karozza tagħhom ġdida.", "Their car is new."),
    ("L-għalliema tagħkom Maltija?", "Is your teacher Maltese?"),
    ("Il-ġnien tagħna mimli fjuri.", "Our garden is full of flowers."),
])
c.L(33, "Ordering Food", "Nordna l-ikel", [
    ("Nixtieq kafè, jekk jogħġbok.", "I'd like a coffee, please."),
    ("Irrid ilma, jekk jogħġbok.", "I want water, please."),
    ("Għandkom il-pastizzi?", "Do you have pastizzi?"),
    ("Nixtieq ukoll ħobż u butir.", "I'd also like bread and butter."),
])
c.L(34, "Little Words for Place", "Fuq, taħt, ħdejn", [
    ("Il-qattus taħt il-mejda.", "The cat is under the table."),
    ("Il-ħanut ħdejn il-knisja.", "The shop is next to the church."),
    ("Il-karozza quddiem id-dar.", "The car is in front of the house."),
    ("Il-ġnien wara d-dar.", "The garden is behind the house."),
])
c.L(35, "Buying Things", "Nixtru", [
    ("Kemm jiswa dan?", "How much is this?"),
    ("Jiswa ħames ewro.", "It costs five euros."),
    ("Irrid nixtri l-ħobż.", "I want to buy bread."),
    ("Għandek il-bżar?", "Do you have pepper?"),
])
c.L(36, "Family and Possessions", "Il-familja tiegħi", [
    ("Ommi u oħti jgħixu Londra.", "My mother and sister live in London."),
    ("Ħija għandu tifel u tifla.", "My brother has a boy and a girl."),
    ("Il-kelb tan-nanna xiħ.", "Grandma's dog is old."),
    ("Id-dar ta' missieri fil-Mosta.", "My father's house is in Mosta."),
])
c.L(37, "Making Requests", "Nitolbu", [
    ("Jekk jogħġbok, iftaħ it-tieqa.", "Please open the window."),
    ("Agħtini l-ilma, jekk jogħġbok.", "Give me the water, please."),
    ("Ejja hawn, jekk jogħġbok.", "Come here, please."),
    ("Stenna ftit, jekk jogħġbok.", "Wait a little, please."),
])
c.L(38, "Seeing and Knowing People", "Nara lil Marija", [
    ("Nara lil Marija kuljum.", "I see Marija every day."),
    ("Taf lil Pawlu?", "Do you know Pawlu?"),
    ("Inħobb lil ommi ħafna.", "I love my mother very much."),
    ("Insejjaħ lit-tabib.", "I call the doctor."),
])
c.L(39, "Talking About Plans", "Il-pjanijiet", [
    ("Għada se mmur il-baħar.", "Tomorrow I'm going to the beach."),
    ("Is-Sibt se nara lil ħabibi.", "On Saturday I'm going to see my friend."),
    ("Illejla se nsajjar għaġin.", "Tonight I'm going to cook pasta."),
    ("Se tiġi magħna?", "Are you coming with us?"),
])
c.L(40, "Review: Possession", "Reviżjoni: tiegħi", [
    ("Dan tiegħi, mhux tiegħek!", "This is mine, not yours!"),
    ("Il-bieb tad-dar aħmar.", "The door of the house is red."),
    ("Il-kotba tat-tfal fuq il-mejda.", "The children's books are on the table."),
    ("Il-ħbieb tagħna Ingliżi.", "Our friends are English."),
])

c.T("a1-negation", "Saying No: ma ... -x and mhux",
    "ma + verb + -x (ma nifhimx) · m' before a vowel or għ (m'għandix) · mhux / mhix before nouns and adjectives",
    "To make a verb negative, put ma in front and -x at the end: nifhem → ma nifhimx (I don't understand), naf → ma nafx (I don't know). "
    "Before a vowel or għ, ma shortens to m': għandi → m'għandix (I don't have). "
    "Without a verb (with nouns, adjectives and places) use mhux (or mhix for 'she is not'): Mhux tabib (He's not a doctor), Mhix id-dar (She's not at home). "
    "Questions that expect yes or no keep the word order of a statement and just rise in tone: Għandek karozza? (Do you have a car?). Answer with iva (yes) or le (no).",
    "With qatt (never), xejn (nothing) and ħadd (nobody), ma stays but the -x drops: Ma nara xejn (I see nothing), Qatt ma nixrob (I never drink).",
    [("A", "Int Malti?", "Are you Maltese?"),
     ("B", "Le, mhux Malti. Jien Ingliż.", "No, I'm not Maltese. I'm English."),
     ("A", "Titkellem bil-Malti?", "Do you speak Maltese?"),
     ("B", "Ftit biss. Ma nifhimx kollox.", "Only a little. I don't understand everything.")])
c.save()
