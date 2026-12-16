from author import Course
c = Course("a2", "a2-2")

c.L(26, "People and Places, Long Ago", "Nies u postijiet ta' qabel", [
    ("Il-belt kienet iżgħar milli hi llum.", "The town was smaller than it is today."),
    ("Ħafna nies kienu jaħdmu fl-għelieqi.", "Many people used to work in the fields."),
    ("In-nannu kellu ħanut fil-pjazza.", "Grandpa had a shop in the square."),
    ("Ma kienx hemm karozzi bħal-lum.", "There weren't cars like today."),
])
c.L(27, "How Things Used to Be", "Kif kienu l-affarijiet", [
    ("Qabel kienu jiktbu l-ittri bl-idejn.", "Before, people used to write letters by hand."),
    ("Ma kienx hemm televiżjoni d-dar.", "There was no television at home."),
    ("Konna nisimgħu r-radju flimkien.", "We used to listen to the radio together."),
    ("Kollox kien irħas.", "Everything was cheaper."),
])
c.L(28, "Feelings in the Past", "Kif kont inħossni", [
    ("Kont ferħan ħafna dak inhar.", "I was very happy that day."),
    ("Kien imdejjaq għax ma ġietx.", "He was sad because she didn't come."),
    ("Konna għajjenin wara l-vjaġġ.", "We were tired after the journey."),
    ("Kont nibża' mid-dlam.", "I used to be afraid of the dark."),
])
c.L(29, "Two Pasts Together", "Żewġ passati flimkien", [
    ("Kont nilgħab il-futbol kull nhar ta' Sibt.", "I used to play football every Saturday."),
    ("Is-Sibt li għadda lgħabt il-futbol.", "Last Saturday I played football."),
    ("Kienet tgħix Londra meta ltqajna.", "She was living in London when we met."),
    ("Kont norqod meta smajt il-ħoss.", "I was sleeping when I heard the noise."),
])
c.L(30, "Review: Two Ways to Talk About the Past", "Reviżjoni: il-passat", [
    ("Meta kont żgħira kont immur għand in-nanna.", "When I was little (f.) I used to go to grandma's."),
    ("Darba waqajt fil-ġnien tagħha.", "Once I fell in her garden."),
    ("Hi ġiet tiġri biex tgħinni.", "She came running to help me."),
    ("Dejjem kienet tieħu ħsiebhom.", "She always used to look after them."),
])

c.T("a2-copula", "'To Be' Without a Verb",
    "subject + (hu / hi / huma) + description · qiegħed / qiegħda / qegħdin for location",
    "In the present Maltese usually needs no verb 'to be': Marija tabiba (Marija is a doctor), jien Malti (I am Maltese), id-dar kbira (the house is big). "
    "A pronoun is often added in the middle to link the two parts: il-kelb hu tiegħi (the dog is mine), id-dar hi kbira. "
    "For where someone is, use qiegħed (m.), qiegħda (f.), qegħdin (pl.): Pawlu qiegħed id-dar (Paul is at home). "
    "To say 'not', use mhux (or mhix for 'she'): mhux għajjien (I'm not tired).",
    "The same three words also make the 'right now' present: qiegħed jiekol (he is eating), often shortened to qed jiekol.",
    [("A", "Int Malti?", "Are you Maltese?"),
     ("B", "Le, jien Taljan, imma marti Maltija.", "No, I'm Italian, but my wife is Maltese."),
     ("A", "U fejn qegħdin toqogħdu?", "And where are you staying?"),
     ("B", "Qegħdin il-Mosta, ħdejn il-knisja.", "We're in Mosta, near the church.")])

c.L(31, "Who I Am", "Min jien", [
    ("Jien jisimni Mark u jien Malti.", "My name is Mark and I'm Maltese."),
    ("Jien għalliem tal-mużika.", "I'm a music teacher."),
    ("Marti tabiba fl-isptar.", "My wife is a doctor at the hospital."),
    ("Aħna mill-Mellieħa.", "We are from Mellieħa."),
], topic="a2-copula")
c.L(32, "How I'm Feeling", "Kif inħossni", [
    ("Illum jien għajjien ħafna.", "Today I'm very tired."),
    ("Marija ferħana għax għandha xogħol ġdid.", "Marija is happy because she has a new job."),
    ("Mhux marid, imma għandi uġigħ ta' ras.", "I'm not ill, but I have a headache."),
    ("It-tfal kuntenti fil-ġnien.", "The children are happy in the garden."),
])
c.L(33, "Where Things Are", "Fejn huma l-affarijiet", [
    ("Iċ-ċwievet qegħdin fuq il-mejda.", "The keys are on the table."),
    ("Il-kelb qiegħed taħt is-sodda.", "The dog is under the bed."),
    ("L-ispiżerija qiegħda ħdejn il-bank.", "The chemist's is next to the bank."),
    ("Fejn hu t-telefon tiegħi?", "Where is my phone?"),
])
c.L(34, "Physical Descriptions", "Kif jidhru", [
    ("Ħija twil u għandu xagħar iswed.", "My brother is tall and has black hair."),
    ("Oħti qasira u għandha għajnejn blu.", "My sister is short and has blue eyes."),
    ("In-nannu għandu daqna bajda.", "Grandpa has a white beard."),
    ("Dik it-tifla tixbah lil ommha.", "That girl looks like her mother."),
])
c.L(35, "Personality", "Il-karattru", [
    ("Missieri bniedem paċenzjuż ħafna.", "My father is a very patient person."),
    ("Ħabibti tħobb titkellem u dejjem tidħak.", "My friend loves to talk and always laughs."),
    ("Ħija xi ftit mistħi.", "My brother is a bit shy."),
    ("Il-kap tagħna serju imma ġust.", "Our boss is serious but fair."),
])
c.L(36, "Immediate Family", "Il-familja tiegħi", [
    ("Għandi ħu wieħed u żewġ aħwa bniet.", "I have one brother and two sisters."),
    ("Ommi u missieri jgħixu l-Mosta.", "My mother and father live in Mosta."),
    ("Ħija l-kbir miżżewweġ.", "My older brother is married."),
    ("Jien l-iżgħar fil-familja.", "I'm the youngest in the family."),
])
c.L(37, "Extended Family", "Il-qraba", [
    ("Iz-ziju tiegħi jgħix l-Awstralja.", "My uncle lives in Australia."),
    ("Iz-zija tagħmel l-aqwa ftira.", "My aunt makes the best ftira."),
    ("Għandi ħafna kuġini.", "I have a lot of cousins."),
    ("In-nanna għandha disgħin sena.", "Grandma is ninety years old."),
])
c.L(38, "A Family Gathering", "Il-familja miġbura", [
    ("Kull nhar ta' Ħadd niltaqgħu għand in-nanna.", "Every Sunday we meet at grandma's."),
    ("In-nisa jsajru u l-irġiel iħejju l-mejda.", "The women cook and the men set the table."),
    ("It-tfal jilagħbu fil-bitħa.", "The children play in the yard."),
    ("Wara l-ikel nitkellmu għal sigħat.", "After the meal we talk for hours."),
])
c.L(39, "Comparing Family Members", "Nqabblu", [
    ("Ħija itwal minni.", "My brother is taller than me."),
    ("Oħti iżgħar minn ħija.", "My sister is younger than my brother."),
    ("Ommi l-iktar waħda paċenzjuża.", "My mother is the most patient one."),
    ("Ħija jixbah ħafna lil missieri.", "My brother looks a lot like my father."),
])
c.L(40, "Review: Describing People", "Reviżjoni: in-nies", [
    ("Il-ġar il-ġdid raġel twil u ħabib.", "The new neighbour is a tall, friendly man."),
    ("Martu infermiera u għandhom tifel.", "His wife is a nurse and they have a boy."),
    ("It-tifel għandu ħames snin.", "The boy is five years old."),
    ("Huma familja sabiħa ħafna.", "They are a very nice family."),
])

c.T("a2-article", "The Article il- and the Sun Letters",
    "il- + word · it-/id-/is-/ix-/iż-/iċ-/in-/ir-/iz- before a sun letter · l- before a vowel",
    "Maltese has one word for 'the', il-, joined to its noun with a hyphen: il-ħobż (the bread), il-kelb (the dog). "
    "Before the 'sun letters' ċ d n r s t x ż z the l turns into that letter: it-tadam (the tomatoes), is-suq (the market), ix-xemx (the sun), iż-żejt (the oil), iċ-ċikkulata. "
    "Before a vowel it is just l-: l-ilma (the water), l-ikel (the food). After a word that ends in a vowel the i- drops: wara l-ikel, fuq it-tieqa → sa t-tieqa. "
    "Prepositions fuse with it: fil-kċina (in the kitchen), tal-ħut (of the fish), mill-ħanut (from the shop), għall-ikel (for the meal).",
    "There is no word for 'a': ħobża means both 'bread loaf' and 'a loaf'. Il-ħobż tal-Malti, the crusty Maltese loaf, is a national favourite.",
    [("A", "X'irrid nixtri mis-suq?", "What do I need to buy from the market?"),
     ("B", "It-tadam, il-basal u ż-żejt.", "The tomatoes, the onions and the oil."),
     ("A", "U l-ħobż?", "And the bread?"),
     ("B", "Il-ħobż, mill-furnar.", "The bread, from the baker.")])

c.L(41, "At the Market", "Fis-suq", [
    ("Kull nhar ta' Sibt immorru s-suq.", "Every Saturday we go to the market."),
    ("It-tadam tas-suq għandu riħa tajba.", "The tomatoes from the market smell good."),
    ("Kemm jiswa l-kilo tal-larinġ?", "How much is a kilo of oranges?"),
    ("Ix-xemx tkun qawwija fis-suq fis-sajf.", "The sun is strong at the market in summer."),
], topic="a2-article")
c.L(42, "Talking About Food", "Nitkellmu fuq l-ikel", [
    ("L-ikel Malti jogħġobni ħafna.", "I like Maltese food a lot."),
    ("Il-ħobż Malti għandu qoxra iebsa.", "Maltese bread has a hard crust."),
    ("Iż-żejt taż-żebbuġ tajjeb għas-saħħa.", "Olive oil is good for your health."),
    ("Il-fenek moqli huwa ikla tradizzjonali.", "Fried rabbit is a traditional dish."),
])
c.L(43, "At a Restaurant", "Fir-restorant", [
    ("Għandkom mejda għal erbgħa?", "Do you have a table for four?"),
    ("Nista' nara l-menu, jekk jogħġbok?", "Can I see the menu, please?"),
    ("Ir-restorant hu mimli llejla.", "The restaurant is full tonight."),
    ("Il-kont, jekk jogħġbok.", "The bill, please."),
])
c.L(44, "Ordering Food", "Nordnaw l-ikel", [
    ("Nixtieq is-soppa tal-ħut.", "I'd like the fish soup."),
    ("Għalija l-ħut mixwi bl-insalata.", "For me the grilled fish with salad."),
    ("U x'tixtieq tixrob?", "And what would you like to drink?"),
    ("Flixkun ilma, jekk jogħġbok.", "A bottle of water, please."),
])
c.L(45, "Cooking at Home", "Nsajru d-dar", [
    ("Illum qed insajjar l-għaġin bit-tadam.", "Today I'm cooking pasta with tomatoes."),
    ("L-ewwel inqatta' l-basal u t-tewm.", "First I chop the onion and the garlic."),
    ("Imbagħad inżid iż-żejt fit-taġen.", "Then I add the oil to the pan."),
    ("Wara għoxrin minuta l-ikel lest.", "After twenty minutes the food is ready."),
])
c.L(46, "Fruits and Vegetables", "Frott u ħaxix", [
    ("Fis-sajf nieklu ħafna dulliegħ.", "In summer we eat a lot of watermelon."),
    ("It-tin Malti ħelu ħafna.", "Maltese figs are very sweet."),
    ("Il-qargħa bagħli tajba fis-soppa.", "Courgettes are good in soup."),
    ("Ix-xitwa hija l-istaġun tal-larinġ.", "Winter is the orange season."),
])
c.L(47, "Drinks", "Xorb", [
    ("Filgħodu nixrob kikkra te.", "In the morning I drink a cup of tea."),
    ("Is-sajf irrid ilma kiesaħ.", "In summer I want cold water."),
    ("Missieri jħobb tazza nbid mal-ikel.", "My father likes a glass of wine with the meal."),
    ("It-tfal jixorbu l-meraq tal-larinġ.", "The children drink orange juice."),
])
c.L(48, "Setting the Table", "Inħejju l-mejda", [
    ("Poġġi l-platti fuq il-mejda.", "Put the plates on the table."),
    ("Il-frieket u s-skieken qegħdin fil-kexxun.", "The forks and the knives are in the drawer."),
    ("Ġib it-tazzi mill-kċina.", "Bring the glasses from the kitchen."),
    ("Il-mejda lesta, ejjew nieklu!", "The table is ready, come and eat!"),
])
c.L(49, "A Family Dinner", "Ikla tal-familja", [
    ("Illejla l-familja kollha tiekol flimkien.", "Tonight the whole family eats together."),
    ("Ommi għamlet il-fenek bit-tewm.", "My mother made rabbit with garlic."),
    ("Kulħadd jgħid li l-ikel tajjeb ħafna.", "Everyone says the food is very good."),
    ("Għad-deżerta hemm il-frott.", "For dessert there is fruit."),
])
c.L(50, "Review: Food and Meals", "Reviżjoni: l-ikel", [
    ("Il-kċina Maltija tieħu ħafna mill-Italja.", "Maltese cooking takes a lot from Italy."),
    ("Il-pastizzi jinbiegħu f'kull raħal.", "Pastizzi are sold in every village."),
    ("Is-soppa tal-armla hija soppa tal-ħaxix.", "Widow's soup is a vegetable soup."),
    ("Wara l-ikel nixorbu kafè żgħir.", "After the meal we drink a small coffee."),
])
c.save()
