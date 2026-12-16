from author import Course
c = Course("b1", "b1-1")

c.T("b1-imperative", "Telling People What to Do: the Imperative",
    "present stem without the prefix: ikteb! (write) · iktbu! (write, plural) · tiktibx! (don't write)",
    "The command form is the present-tense verb without its t- prefix: tikteb (you write) → ikteb! (write!), tiftaħ → iftaħ! (open!), "
    "toqgħod → oqgħod! (stay!). Add -u when talking to more than one person: iktbu!, iftħu!, oqogħdu! "
    "A few very common verbs have short forms: mur (go), ejja (come), ħu (take), agħti (give). "
    "To say 'don't', go back to the t- form, put ma in front if you like, and add -x: tiktibx! (don't write), tmurx! (don't go), toqgħodx tibki (don't cry).",
    "Ejja (come) is also the everyday 'come on!' and ejjew is its plural: ejjew nieklu, come on, let's eat.",
    [("A", "Iftaħ il-bieb, jekk jogħġbok.", "Open the door, please."),
     ("B", "Ħu, hawn iċ-ċwievet.", "Here, take the keys."),
     ("A", "Tinsiex il-borża!", "Don't forget the bag!")])

c.L(1, "Instructions in the Kitchen", "Istruzzjonijiet fil-kċina", [
    ("Aħsel il-ħaxix qabel ma tqattgħu.", "Wash the vegetables before you cut them."),
    ("Qatta' l-basal irqiq.", "Slice the onion thinly."),
    ("Żid ftit melħ u ħawwad.", "Add a little salt and stir."),
    ("Tħallix l-ikel jaqbad!", "Don't let the food burn!"),
], topic="b1-imperative")
c.L(2, "Directions and Advice", "Direzzjonijiet u pariri", [
    ("Dur fuq ix-xellug wara l-knisja.", "Turn left after the church."),
    ("Kompli dritt sal-pjazza.", "Carry on straight to the square."),
    ("Tiħux it-triq ta' isfel, hemm ix-xogħlijiet.", "Don't take the lower road, there are roadworks."),
    ("Staqsi lil xi ħadd jekk tintilef.", "Ask someone if you get lost."),
])
c.L(3, "Classroom Instructions", "Fil-klassi", [
    ("Iftħu l-kotba f'paġna għoxrin.", "Open your books at page twenty."),
    ("Isimgħu sew u iktbu t-tweġibiet.", "Listen carefully and write the answers."),
    ("Titkellmux waqt l-eżami.", "Don't talk during the exam."),
    ("Erfgħu l-id jekk għandkom mistoqsija.", "Raise your hand if you have a question."),
])
c.L(4, "Formal Requests", "Talbiet formali", [
    ("Jekk jogħġbok, imla din il-formola.", "Please fill in this form."),
    ("Ibgħat l-applikazzjoni sal-Ġimgħa.", "Send the application by Friday."),
    ("Ġib miegħek kopja tal-karta tal-identità.", "Bring a copy of your identity card with you."),
    ("Stenna ftit, is-segretarja ġejja issa.", "Wait a little, the secretary is coming now."),
])
c.L(5, "Health Advice", "Pariri għas-saħħa", [
    ("Ixrob ħafna ilma meta jkun jagħmel is-sħana.", "Drink a lot of water when it's hot."),
    ("Toqgħodx fix-xemx f'nofsinhar.", "Don't stay in the sun at midday."),
    ("Imxi kuljum, anke għal ftit minuti.", "Walk every day, even for a few minutes."),
    ("Orqod tmien sigħat kull lejl.", "Sleep eight hours every night."),
])
c.L(6, "Household Chores", "Ix-xogħol tad-dar", [
    ("Naddaf il-kamra tiegħek illum.", "Clean your room today."),
    ("Ħu ż-żibel 'l isfel.", "Take the rubbish down."),
    ("Saqqi l-pjanti fil-gallarija.", "Water the plants on the balcony."),
    ("Ħallix il-platti maħmuġin fis-sink.", "Don't leave the dirty plates in the sink."),
])
c.L(7, "Safety Instructions", "Sigurtà", [
    ("Ilbes iċ-ċinturin tas-sigurtà.", "Wear the seatbelt."),
    ("Tużax it-telefon waqt li ssuq.", "Don't use the phone while you drive."),
    ("F'każ ta' nar, oħroġ mill-bieb ta' emerġenza.", "In case of fire, go out through the emergency door."),
    ("Iċċekkja l-gass qabel ma toħroġ.", "Check the gas before you go out."),
])
c.L(8, "Encouraging Someone", "Kliem ta' kuraġġ", [
    ("Ejja, issa taqtax qalbek!", "Come on, don't give up now!"),
    ("Kompli hekk, qed tagħmel xogħol tajjeb.", "Keep it up, you're doing a good job."),
    ("Emmen fik innifsek.", "Believe in yourself."),
    ("Ipprova mill-ġdid, se tirnexxi.", "Try again, you'll succeed."),
])
c.L(9, "Giving Someone a Recipe", "Riċetta tal-imqarrun il-forn", [
    ("Għalli l-imqarrun għal għaxar minuti.", "Boil the macaroni for ten minutes."),
    ("Ħallat il-kirxa maz-zalza tat-tadam.", "Mix the mince with the tomato sauce."),
    ("Poġġi kollox f'dixx u żid il-bajd.", "Put everything in a dish and add the eggs."),
    ("Saħħnu fil-forn għal nofs siegħa.", "Heat it in the oven for half an hour."),
])
c.L(10, "Review: Giving Instructions", "Reviżjoni: l-istruzzjonijiet", [
    ("Qabel ma toħroġ, itfi d-dawl.", "Before you go out, switch off the light."),
    ("Agħlaq it-twieqi jekk tagħmel ix-xita.", "Close the windows if it rains."),
    ("Ċempel jekk ikollok bżonn xi ħaġa.", "Call if you need anything."),
    ("Tinsiex titma' l-qattus!", "Don't forget to feed the cat!"),
])

c.T("b1-already", "Already, Ever, Still: diġà, qatt, għadni",
    "diġà + past · qatt + past (ever / never) · għad + ending (still, not yet)",
    "Maltese has no separate 'have done' tense; the ordinary past does the job, helped by small words. "
    "Diġà means 'already': diġà kilt (I've already eaten). Qatt means 'ever' in questions and 'never' with ma: qatt mort Ruma? (have you ever been to Rome?), "
    "qatt ma mort (I've never been). Għad with a person ending means 'still': għadni hawn (I'm still here), għadu jaħdem (he's still working); "
    "with ma it means 'not yet': għadni ma kilt (I haven't eaten yet). Ilni + verb says how long: ilni nistenna siegħa (I've been waiting for an hour).",
    "Għad- takes the same endings as other words: għadni, għadek, għadu, għadha, għadna, għadkom, għadhom.",
    [("A", "Qatt kilt il-fenek?", "Have you ever eaten rabbit?"),
     ("B", "Le, qatt ma kilt. Għadni ma ppruvajtx.", "No, never. I haven't tried it yet."),
     ("A", "Allura llejla se nieklu l-fenek!", "So tonight we'll eat rabbit!")])

c.L(11, "Recent Events", "Ġrajjiet riċenti", [
    ("Diġà spiċċajt ix-xogħol għal-lum.", "I've already finished work for today."),
    ("Għadni kif wasalt id-dar.", "I've just arrived home."),
    ("Ħija għadu ma ċempilx.", "My brother hasn't called yet."),
    ("Illum ġrew ħafna affarijiet.", "A lot of things have happened today."),
], topic="b1-already")
c.L(12, "Life Experiences", "Esperjenzi", [
    ("Qatt mort l-Amerika?", "Have you ever been to America?"),
    ("Qatt ma tlajt fuq ajruplan.", "I've never been on a plane."),
    ("Rajt l-Etna darbtejn.", "I've seen Etna twice."),
    ("Ħajti kollha għext f'Malta.", "I've lived in Malta all my life."),
])
c.L(13, "How Long?", "Kemm ilek?", [
    ("Kemm ilek tgħix hawn?", "How long have you been living here?"),
    ("Ilni hawn ħames snin.", "I've been here for five years."),
    ("Ilha tistenna l-karozza tal-linja nofs siegħa.", "She's been waiting for the bus for half an hour."),
    ("Ilna ma naraw lil xulxin.", "We haven't seen each other for a while."),
])
c.L(14, "What Has Happened Today", "X'ġara llum", [
    ("Illum diġà xrobt tliet kikkri kafè.", "Today I've already drunk three cups of coffee."),
    ("Il-kap għadu ma wasalx.", "The boss hasn't arrived yet."),
    ("Diġà bgħatt l-ittri kollha.", "I've already sent all the letters."),
    ("Għadni qed nistenna t-tweġiba.", "I'm still waiting for the answer."),
])
c.L(15, "Achievements", "Kisbiet", [
    ("Għaddejt mill-eżami tas-sewqan!", "I've passed my driving test!"),
    ("It-tim tagħna rebaħ il-kampjonat.", "Our team has won the championship."),
    ("Oħti spiċċat il-kors tal-università.", "My sister has finished her university course."),
    ("Qatt ma kont daqshekk kburi.", "I've never been so proud."),
])
c.L(16, "Family News", "Aħbarijiet tal-familja", [
    ("Iz-zija għadha kif kellha tarbija.", "My aunt has just had a baby."),
    ("Il-kuġin tiegħi xtara dar ġdida.", "My cousin has bought a new house."),
    ("In-nannu għadu b'saħħtu.", "Grandpa is still in good health."),
    ("Ħija u martu marru jgħixu Għawdex.", "My brother and his wife have gone to live in Gozo."),
])
c.L(17, "Complaints and Problems", "Ilmenti", [
    ("It-tekniku għadu ma ġiex isewwi l-friġġ.", "The technician still hasn't come to fix the fridge."),
    ("Ilni nistenna ġimgħa sħiħa.", "I've been waiting for a whole week."),
    ("Diġà ċempilt tliet darbiet.", "I've already called three times."),
    ("Qatt ma rajt servizz daqshekk ħażin.", "I've never seen such bad service."),
])
c.L(18, "Work Updates", "Aġġornamenti tax-xogħol", [
    ("Diġà lestejna l-ewwel parti tal-proġett.", "We've already finished the first part of the project."),
    ("Il-klijent għadu ma weġibx.", "The client hasn't replied yet."),
    ("Ilna naħdmu fuq dan għal xahar.", "We've been working on this for a month."),
    ("Għandna bżonn ftit ħin ieħor.", "We need a little more time."),
])
c.L(19, "Sports and Hobbies", "Sport u passatempi", [
    ("Ilni nilgħab il-futbol minn meta kont żgħir.", "I've been playing football since I was small."),
    ("Qatt ippruvajt l-għadis?", "Have you ever tried diving?"),
    ("Diġà mort il-ġinnasju darbtejn din il-ġimgħa.", "I've already been to the gym twice this week."),
    ("Għadni qed nitgħallem indoqq il-kitarra.", "I'm still learning to play the guitar."),
])
c.L(20, "Review: Experiences", "Reviżjoni: esperjenzi", [
    ("Ilni nitgħallem il-Malti sena.", "I've been learning Maltese for a year."),
    ("Diġà nifhem ħafna.", "I already understand a lot."),
    ("Imma għadni ma nitkellimx tajjeb.", "But I don't speak well yet."),
    ("Qatt ma qtajt qalbi.", "I've never given up."),
])

c.T("b1-want-li", "Wanting Others to Do Things: li and biex + Present",
    "irrid / nixtieq / jeħtieġ + li + present · biex + present (so that, in order to)",
    "Where Spanish needs a special 'subjunctive' form, Maltese simply uses the ordinary present tense after li (that) or biex (so that). "
    "Irrid li tiġi (I want you to come, lit. 'I want that you come'), nixtieq li jkun hawn (I'd like him to be here), "
    "jeħtieġ li nitkellmu (we need to talk). Biex means 'in order to / so that': ġejt biex ngħinek (I came to help), "
    "tkellem bil-mod biex nifhem (speak slowly so that I understand). Ħalli means 'let': ħalli jiġi (let him come).",
    "Nixtieq (I'd like) is the polite everyday way to ask for things: nixtieq kafè, jekk jogħġbok.",
    [("A", "Irrid li tiġi miegħi għand it-tabib.", "I want you to come with me to the doctor."),
     ("B", "Għaliex? Int marid?", "Why? Are you ill?"),
     ("A", "Le, imma rrid li tkun hemm biex ma nibżax.", "No, but I want you to be there so I'm not scared.")])

c.L(21, "What We Want Others to Do", "X'irridu mill-oħrajn", [
    ("Irrid li tisma' x'qed ngħid.", "I want you to listen to what I'm saying."),
    ("Ommi trid li nieklu flimkien.", "My mother wants us to eat together."),
    ("Il-kap irid li nlestu kollox illum.", "The boss wants us to finish everything today."),
    ("Ma rridx li tinkwieta.", "I don't want you to worry."),
], topic="b1-want-li")
c.L(22, "Hopes and Wishes", "Tamiet u xewqat", [
    ("Nittama li jkollok ġurnata sabiħa.", "I hope you have a nice day."),
    ("Nixtieq li ħija jiġi għall-festa.", "I'd like my brother to come to the party."),
    ("Nittamaw li ma tagħmilx ix-xita għada.", "We hope it doesn't rain tomorrow."),
    ("Alla jagħtik is-saħħa!", "May God give you health!"),
])
c.L(23, "Needs and Requirements", "Ħtiġijiet", [
    ("Jeħtieġ li nitkellmu dwar il-flus.", "We need to talk about the money."),
    ("Hemm bżonn li ġġib il-passaport.", "You need to bring your passport."),
    ("Biex tidħol, trid tixtri biljett.", "To get in, you have to buy a ticket."),
    ("Jeħtieġ li l-ittra tasal qabel it-Tnejn.", "The letter needs to arrive before Monday."),
])
c.L(24, "Recommendations", "Rakkomandazzjonijiet", [
    ("Nirrakkomanda li żżur l-Imdina filgħaxija.", "I recommend that you visit Mdina in the evening."),
    ("Aħjar li tibbukkja kmieni.", "It's better that you book early."),
    ("Nissuġġerixxi li tieħu l-vapur.", "I suggest that you take the ferry."),
    ("Ikun aħjar li titlaq kmieni biex ma ssibx traffiku.", "It would be better to leave early so you don't find traffic."),
])
c.L(25, "Permission and Prohibition", "Permess u projbizzjoni", [
    ("Il-ġenituri ma jħallux li noħroġ wara nofsillejl.", "My parents don't let me go out after midnight."),
    ("Ħallini nispjega.", "Let me explain."),
    ("Mhux permess li tpejjep hawn.", "Smoking isn't allowed here."),
    ("Tista' tidħol, imma ħalli ż-żraben barra.", "You can come in, but leave your shoes outside."),
])
c.save()
