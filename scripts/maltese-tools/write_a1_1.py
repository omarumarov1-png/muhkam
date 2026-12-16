from author import Course
c = Course("a1", "a1-1")

c.T("a1-be-have", "I Am, I Have: jien ... and għandi",
    "jien / int / hu / hi / aħna / intom / huma + noun or adjective · għandi, għandek, għandu, għandha, għandna, għandkom, għandhom",
    "In the present, Maltese needs no verb for 'to be': Jien Marija (I am Marija), Hu tabib (He is a doctor), Aħna Maltin (We are Maltese). "
    "The pronouns are jien (I), int (you), hu or huwa (he), hi or hija (she), aħna (we), intom (you, plural) and huma (they). "
    "'To have' is not a verb either: it is the word għand (at) with an ending for the person: għandi (I have), għandek (you have), għandu (he has), għandha (she has), "
    "għandna (we have), għandkom (you all have), għandhom (they have). Għandi karozza means 'I have a car'.",
    "Maltese also uses għandi for age and for feelings like hunger: għandi għoxrin sena (I am twenty), għandi l-ġuħ (I'm hungry).",
    [("A", "Bonġu! Jien Marija. U int?", "Good morning! I'm Marija. And you?"),
     ("B", "Jien Pawlu. Jien student.", "I'm Pawlu. I'm a student."),
     ("A", "Għandek il-ħin?", "Do you have the time?"),
     ("B", "Iva, hija l-għaxra.", "Yes, it's ten o'clock.")])

c.L(1, "Greetings", "Tislijiet", [
    ("Bonġu, Marija!", "Good morning, Marija!"),
    ("Bonswa, Sinjura.", "Good evening, madam."),
    ("Saħħa, narak għada.", "Bye, see you tomorrow."),
    ("Il-lejl it-tajjeb!", "Good night!"),
], topic="a1-be-have")
c.L(2, "Introducing Yourself", "Min jien", [
    ("Jisimni Pawlu.", "My name is Pawlu."),
    ("X'jismek?", "What's your name?"),
    ("Jien minn Malta.", "I'm from Malta."),
    ("Minn fejn int?", "Where are you from?"),
])
c.L(3, "To Be Without a Verb", "Jien, int, hu", [
    ("Jien student.", "I am a student."),
    ("Int Malti?", "Are you Maltese?"),
    ("Hu tabib.", "He is a doctor."),
    ("Hi għalliema.", "She is a teacher."),
])
c.L(4, "Għandi: To Have", "Għandi", [
    ("Għandi kelb.", "I have a dog."),
    ("Għandek karozza?", "Do you have a car?"),
    ("Hu għandu ħu wieħed.", "He has one brother."),
    ("Aħna għandna dar żgħira.", "We have a small house."),
])
c.L(5, "Asking About Someone", "Min hu?", [
    ("Min hu dak?", "Who is that?"),
    ("Hu ħabib tiegħi.", "He's a friend of mine."),
    ("Kif int illum?", "How are you today?"),
    ("Tajjeb, grazzi. U int?", "Fine, thanks. And you?"),
])
c.L(6, "Family Members", "Il-familja", [
    ("Din ommi.", "This is my mother."),
    ("Dan missieri.", "This is my father."),
    ("Għandi oħt waħda.", "I have one sister."),
    ("In-nanna għandha tmenin sena.", "Grandma is eighty years old."),
])
c.L(7, "Feelings", "Kif inħossni", [
    ("Jien għajjien.", "I'm tired."),
    ("Hi ferħana llum.", "She's happy today."),
    ("Għandi l-ġuħ.", "I'm hungry."),
    ("Għandek il-bard?", "Are you cold?"),
])
c.L(8, "Professions", "Ix-xogħol", [
    ("Missieri sajjied.", "My father is a fisherman."),
    ("Ommi infermiera.", "My mother is a nurse."),
    ("Int għalliem?", "Are you a teacher?"),
    ("Le, jien kok.", "No, I'm a cook."),
])
c.L(9, "Formal and Informal", "Int u s-Sinjur", [
    ("Bonġu, Sinjur Borg.", "Good morning, Mr Borg."),
    ("Kif inhi s-Sinjura?", "How is the lady?"),
    ("Grazzi ħafna, Sinjura.", "Thank you very much, madam."),
    ("Ejja, Mark, ħa mmorru!", "Come on, Mark, let's go!"),
])
c.L(10, "Review: To Be and To Have", "Reviżjoni: jien u għandi", [
    ("Aħna Maltin.", "We are Maltese."),
    ("Huma ħbieb tagħna.", "They are our friends."),
    ("Intom għandkom it-tfal?", "Do you all have children?"),
    ("Iva, għandna żewġ tfal.", "Yes, we have two children."),
])

c.T("a1-present", "Everyday Verbs in the Present",
    "jien n- · int t- · hu j- · hi t- (+ -u for aħna, intom, huma)",
    "A Maltese verb in the present starts with a letter that tells you who is doing it: n- for 'I' (nikteb, I write), t- for 'you' and for 'she' (tikteb), j- for 'he' (jikteb). "
    "For 'we', 'you all' and 'they' the same letters come back with -u at the end: niktbu, tiktbu, jiktbu. "
    "Some verbs start with a vowel sound after the letter: niekol (I eat), jiekol (he eats); nara (I see), jara (he sees). "
    "The present covers both 'I write' and 'I am writing'; qed in front stresses 'right now': qed nikteb.",
    "Because the verb already shows the person, the pronoun is often dropped: Naħdem f'Valletta means 'I work in Valletta'.",
    [("A", "Fejn taħdem?", "Where do you work?"),
     ("B", "Naħdem f'Valletta. U int?", "I work in Valletta. And you?"),
     ("A", "Jien nistudja l-Mosta.", "I study in Mosta.")])

c.L(11, "Everyday Activities", "Kuljum", [
    ("Naqra l-gazzetta.", "I read the newspaper."),
    ("Hu jikteb ittra.", "He writes a letter."),
    ("Hi tisma' r-radju.", "She listens to the radio."),
    ("Aħna nixorbu t-te.", "We drink tea."),
], topic="a1-present")
c.L(12, "Talking About Hobbies", "Il-passatempi", [
    ("Nilgħab il-futbol.", "I play football."),
    ("Oħti tpinġi.", "My sister draws."),
    ("Tħobb taqra?", "Do you like reading?"),
    ("Huma jgħumu fil-baħar.", "They swim in the sea."),
])
c.L(13, "Daily Routines", "Ir-rutina", [
    ("Filgħodu nixrob il-kafè.", "In the morning I drink coffee."),
    ("Nofsinhar niekol id-dar.", "At noon I eat at home."),
    ("Filgħaxija nara t-televiżjoni.", "In the evening I watch television."),
    ("Bil-lejl norqod kmieni.", "At night I sleep early."),
])
c.L(14, "Work and Study", "Ix-xogħol u l-istudju", [
    ("Naħdem f'uffiċċju.", "I work in an office."),
    ("Ħija jistudja l-università.", "My brother studies at university."),
    ("Taħdem il-Ħadd?", "Do you work on Sunday?"),
    ("Nitgħallem il-Malti.", "I'm learning Maltese."),
])
c.L(15, "Talking About Food", "L-ikel", [
    ("Niekol il-ħut.", "I eat fish."),
    ("It-tfal jieklu l-għaġin.", "The children eat pasta."),
    ("Ommi ssajjar kuljum.", "My mother cooks every day."),
    ("Tixrob l-inbid?", "Do you drink wine?"),
])
c.L(16, "Going and Coming", "Immur u niġi", [
    ("Immur l-iskola bil-karozza tal-linja.", "I go to school by bus."),
    ("Hu jiġi d-dar tard.", "He comes home late."),
    ("Nimxi ħafna.", "I walk a lot."),
    ("Meta titlaq?", "When are you leaving?"),
])
c.L(17, "Verbs That Change Their Vowel", "Niekol, jiekol", [
    ("Jien niekol, hu jiekol.", "I eat, he eats."),
    ("Jien nieħu, hi tieħu.", "I take, she takes."),
    ("Jien nara, int tara.", "I see, you see."),
    ("Jien nisma', hi tisma'.", "I listen, she listens."),
])
c.L(18, "Talking About Others", "Huma", [
    ("Il-ġirien jaħdmu l-Belt.", "The neighbours work in Valletta."),
    ("Ħuti joqogħdu Għawdex.", "My siblings live in Gozo."),
    ("Ommi u missieri jitkellmu bil-Malti.", "My mother and father speak Maltese."),
    ("Is-subien jilagħbu barra.", "The boys play outside."),
])
c.L(19, "Negation Basics", "Ma ... -x", [
    ("Ma nifhimx.", "I don't understand."),
    ("Ma nitkellimx Taljan.", "I don't speak Italian."),
    ("Hu ma jixrobx kafè.", "He doesn't drink coffee."),
    ("Ma naħdimx illum.", "I'm not working today."),
])
c.L(20, "Review: The Present", "Reviżjoni: il-preżent", [
    ("Fejn toqgħod?", "Where do you live?"),
    ("Noqgħod Ħal Qormi.", "I live in Qormi."),
    ("X'tagħmel?", "What do you do?"),
    ("Naħdem ma' kumpanija kbira.", "I work with a big company."),
])

c.T("a1-gender", "Masculine and Feminine: il-ktieb, id-dar",
    "masculine: kelb, ktieb · feminine: often -a (kelba, mara) · il- / l- / it-, ix-, id- ... · dan (m) / din (f)",
    "Every Maltese noun is masculine or feminine. Most feminine nouns end in -a: mara (woman), tifla (girl), karozza (car), kelba (female dog). "
    "Some feminine nouns don't: dar (house), triq (street), xemx (sun), art (land). "
    "The word for 'the' is il-: il-kelb (the dog). Before a vowel it is l-: l-ilma (the water). Before the 'sun letters' ċ d n r s t x z ż it copies the letter: it-triq, ix-xemx, id-dar, iż-żiemel. "
    "Adjectives follow the noun and agree with it: tifel żgħir (a small boy), tifla żgħira (a small girl). "
    "'This' is dan for masculine nouns and din for feminine ones: dan il-ktieb, din id-dar.",
    "There is no word for 'a': kelb is both 'dog' and 'a dog'.",
    [("A", "Din id-dar tiegħek?", "Is this house yours?"),
     ("B", "Iva. Hija żgħira imma sabiħa.", "Yes. It's small but beautiful."),
     ("A", "U dak il-kelb?", "And that dog?"),
     ("B", "Dak tal-ġirien!", "That's the neighbours'!")])

c.L(21, "Masculine Nouns", "Nomi maskili", [
    ("Il-kelb kbir.", "The dog is big."),
    ("Il-ktieb fuq il-mejda.", "The book is on the table."),
    ("It-tifel jilgħab.", "The boy is playing."),
    ("Ir-raġel jaħdem.", "The man is working."),
], topic="a1-gender")
c.L(22, "Feminine Nouns", "Nomi femminili", [
    ("Il-mara tikteb.", "The woman is writing."),
    ("It-tifla tiekol.", "The girl is eating."),
    ("Il-karozza ġdida.", "The car is new."),
    ("Il-qattusa sewda.", "The cat is black."),
])
c.L(23, "Feminine Without -a", "Id-dar u t-triq", [
    ("Id-dar kbira.", "The house is big."),
    ("It-triq twila.", "The street is long."),
    ("Ix-xemx sħuna.", "The sun is hot."),
    ("L-art niexfa.", "The land is dry."),
])
c.L(24, "Everyday Objects", "Affarijiet ta' kuljum", [
    ("Fejn hu t-telefon?", "Where is the phone?"),
    ("Il-muftieħ fil-bieb.", "The key is in the door."),
    ("Il-kikkra fuq il-mejda.", "The cup is on the table."),
    ("Is-siġġu ħdejn it-tieqa.", "The chair is next to the window."),
])
c.L(25, "Places in the Town", "Postijiet fil-belt", [
    ("Il-knisja fil-pjazza.", "The church is in the square."),
    ("Il-ħanut miftuħ.", "The shop is open."),
    ("L-iskola qrib.", "The school is near."),
    ("L-isptar 'il bogħod.", "The hospital is far away."),
])
c.save()
