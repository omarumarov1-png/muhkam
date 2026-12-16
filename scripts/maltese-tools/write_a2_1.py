from author import Course
c = Course("a2", "a2-1")

c.T("a2-present", "The Present (Imperfect) Tense: n-, t-, j-",
    "n-/t-/j- + verb stem (+ -u in the plural)",
    "Maltese verbs show the person with a prefix. For 'I' the verb starts with n- (nqum, I get up; nixrob, I drink), "
    "for 'you' with t- (tqum, tixrob), for 'he' with j- (jqum, jixrob) and for 'she' with t- again (tqum, tixrob). "
    "In the plural the same prefixes get an ending -u: nqumu (we get up), tqumu (you all get up), jqumu (they get up). "
    "This one tense covers both 'I drink' and 'I am drinking'; the word qed (or qiegħed) in front makes the 'right now' meaning clear: qed nixrob, I'm drinking.",
    "Maltese verbs are built on three-consonant roots, like Arabic and Hebrew: ħ-r-ġ gives ħareġ (he went out), noħroġ (I go out) and ħruġ (an exit).",
    [("A", "Fiex qed tagħmel?", "What are you doing?"),
     ("B", "Qed nixrob il-kafè. U int?", "I'm drinking coffee. And you?"),
     ("A", "Jien nqum issa.", "I'm getting up now.")])

c.L(1, "Waking Up", "Nqum", [
    ("Kuljum nqum kmieni.", "Every day I wake up early."),
    ("Ħija jqum tard il-Ħadd.", "My brother wakes up late on Sunday."),
    ("Ommi tqum qabel kulħadd.", "My mother gets up before everyone."),
    ("Aħna nqumu fis-sebgħa.", "We get up at seven."),
], topic="a2-present")
c.L(2, "Getting Up and Ready", "Nlesti ruħi", [
    ("Wara li nqum, niftaħ it-tieqa.", "After I get up, I open the window."),
    ("Nagħmel is-sodda malajr.", "I make the bed quickly."),
    ("Oħti tieħu ħafna ħin quddiem il-mera.", "My sister takes a lot of time in front of the mirror."),
    ("Ma rridx nasal tard għax-xogħol.", "I don't want to arrive late for work."),
])
c.L(3, "Getting Dressed", "Nilbes", [
    ("Illum nilbes qmis bajda.", "Today I'm wearing a white shirt."),
    ("Fix-xitwa nilbsu ġakketta.", "In winter we wear a jacket."),
    ("Missieri jilbes qalziet iswed għax-xogħol.", "My father wears black trousers for work."),
    ("Dawn iż-żraben huma ġodda.", "These shoes are new."),
])
c.L(4, "Brushing Teeth and Bathing", "Il-ħasil", [
    ("Naħsel wiċċi wara l-kolazzjon.", "I wash my face after breakfast."),
    ("Filgħaxija naħsel xagħri.", "In the evening I wash my hair."),
    ("It-tfal jieħdu banju qabel ma jorqdu.", "The children have a bath before they sleep."),
    ("Naħsel idejja qabel ma niekol.", "I wash my hands before I eat."),
])
c.L(5, "Breakfast Routine", "Il-kolazzjon", [
    ("Għall-kolazzjon niekol il-ħobż bil-ġobon.", "For breakfast I eat bread with cheese."),
    ("Missieri jixrob it-te mingħajr zokkor.", "My father drinks tea without sugar."),
    ("It-tfal jieklu ċ-ċereali bil-ħalib.", "The children eat cereal with milk."),
    ("Ma nixrobx kafè filgħodu.", "I don't drink coffee in the morning."),
])
c.L(6, "Leaving the House", "Noħroġ mid-dar", [
    ("Noħroġ mid-dar fit-tmienja.", "I leave the house at eight."),
    ("Qabel ma noħroġ, nieħu ċ-ċwievet.", "Before I go out, I take the keys."),
    ("Ommi tagħlaq il-bieb u tmur għall-karozza.", "My mother closes the door and goes to the car."),
    ("Nistennew il-karozza tal-linja fil-kantuniera.", "We wait for the bus at the corner."),
])
c.L(7, "At Work or School", "Fix-xogħol jew l-iskola", [
    ("Naħdem f'uffiċċju fil-belt.", "I work in an office in the city."),
    ("Oħti tmur l-iskola bil-mixi.", "My sister walks to school."),
    ("L-għalliem jgħallem il-Malti u l-Ingliż.", "The teacher teaches Maltese and English."),
    ("Jien u sħabi naħdmu flimkien.", "My colleagues and I work together."),
])
c.L(8, "Lunch Break", "Il-waqfa tal-ikel", [
    ("Fis-siegħa nieklu flimkien.", "At one o'clock we eat together."),
    ("Kultant nieħu ftira mill-ħanut.", "Sometimes I get a ftira from the shop."),
    ("Ħabibti ġġib l-ikel mid-dar.", "My friend brings food from home."),
    ("Wara l-ikel nimxu ftit.", "After the meal we walk a little."),
])
c.L(9, "Coming Home and Relaxing", "Nistrieħ id-dar", [
    ("Nasal id-dar fil-ħamsa.", "I get home at five."),
    ("Filgħaxija naqra ktieb fuq is-sufan.", "In the evening I read a book on the sofa."),
    ("Missieri jara t-televiżjoni wara l-ikel.", "My father watches television after dinner."),
    ("Nitkellmu fuq il-ġurnata tagħna.", "We talk about our day."),
])
c.L(10, "Going to Bed", "Immorru norqdu", [
    ("Immorru norqdu fl-għaxra u nofs.", "We go to bed at half past ten."),
    ("It-tfal jorqdu kmieni.", "The children sleep early."),
    ("Qabel ma norqod, nitfi d-dawl.", "Before I sleep, I switch off the light."),
    ("Il-lejl it-tajjeb, ħabib tiegħi!", "Good night, my friend!"),
])

c.T("a2-past", "The Past (Perfect) Tense: Endings",
    "verb + -t (I/you) · -et (she) · -na (we) · -tu (you all) · -u (they)",
    "The past tense works the other way round from the present: the person is shown by an ending, not a prefix. "
    "The bare verb is 'he': kiel (he ate), mar (he went), xorob (he drank). Add -t for 'I' or 'you' (kilt, mort, xrobt), "
    "-et for 'she' (kielet, marret, xorbet), -na for 'we' (kilna, morna), -tu for 'you all' and -u for 'they' (kielu, marru). "
    "Words like ilbieraħ (yesterday) and il-ġimgħa li għaddiet (last week) often come with it.",
    "Some of the most common verbs are short and irregular-looking because their middle consonant is a vowel: mar (he went), "
    "ġie (he came), ra (he saw), ta (he gave). Learn them as whole words.",
    [("A", "X'għamilt ilbieraħ?", "What did you do yesterday?"),
     ("B", "Mort il-baħar ma' ħuti.", "I went to the beach with my brothers."),
     ("A", "U għomtu?", "And did you swim?"),
     ("B", "Iva, għomna ħafna.", "Yes, we swam a lot.")])

c.L(11, "Yesterday", "Ilbieraħ", [
    ("Ilbieraħ qomt tard.", "Yesterday I woke up late."),
    ("Ilbieraħ ma mortx ix-xogħol.", "Yesterday I didn't go to work."),
    ("Ilbieraħ filgħaxija kilna barra.", "Yesterday evening we ate out."),
    ("Oħti marret għand in-nanna.", "My sister went to grandma's."),
])
c.L(12, "Last Weekend", "Il-weekend li għadda", [
    ("Is-Sibt morna l-baħar.", "On Saturday we went to the beach."),
    ("Il-Ħadd żort lill-ġenituri tiegħi.", "On Sunday I visited my parents."),
    ("Rajna film flimkien.", "We watched a film together."),
    ("Ħija lagħab il-futbol mal-ħbieb tiegħu.", "My brother played football with his friends."),
], topic="a2-past")
c.L(13, "A Trip I Took", "Vjaġġ li għamilt", [
    ("Is-sena l-oħra mort Sqallija.", "Last year I went to Sicily."),
    ("Qbadna l-vapur minn Malta.", "We caught the ship from Malta."),
    ("Bqajna hemm għal ġimgħa.", "We stayed there for a week."),
    ("Ħadt ħafna ritratti.", "I took a lot of photos."),
])
c.L(14, "What I Ate", "X'kilt", [
    ("Għall-ikel kilt l-għaġin.", "For lunch I ate pasta."),
    ("Ħabibi kiel il-ħut mixwi.", "My friend ate grilled fish."),
    ("Xrobna l-inbid abjad.", "We drank white wine."),
    ("Ommi għamlet il-pastizzi.", "My mother made pastizzi."),
])
c.L(15, "A Conversation About the Past", "Nitkellmu fuq il-passat", [
    ("Fejn mort ilbieraħ?", "Where did you go yesterday?"),
    ("Mort għand ħabib tiegħi.", "I went to a friend's place."),
    ("X'għamiltu flimkien?", "What did you do together?"),
    ("Tkellimna u smajna l-mużika.", "We talked and listened to music."),
])
c.L(16, "School Days", "Il-jiem tal-iskola", [
    ("Mort l-iskola fir-Rabat.", "I went to school in Rabat."),
    ("Tgħallimt l-Ingliż mill-ewwel sena.", "I learned English from the first year."),
    ("L-għalliema tagħna kienet tajba ħafna.", "Our teacher was very good."),
    ("Wara l-iskola lgħabna fit-triq.", "After school we played in the street."),
])
c.L(17, "A Job I Had", "Xogħol li kelli", [
    ("Ħdimt f'ħanut għal sentejn.", "I worked in a shop for two years."),
    ("Bdejt naħdem meta kelli tmintax-il sena.", "I started working when I was eighteen."),
    ("Is-sid kien raġel twajjeb.", "The owner was a kind man."),
    ("Tlaqt meta sibt xogħol ieħor.", "I left when I found another job."),
])
c.L(18, "Something That Happened", "Ġrajja", [
    ("Ilbieraħ tlift it-telefon.", "Yesterday I lost my mobile."),
    ("Fittixtu kullimkien.", "I looked for it everywhere."),
    ("Wara siegħa sibtu fil-karozza.", "After an hour I found it in the car."),
    ("Ħadt nifs u dħakt.", "I took a breath and laughed."),
])
c.L(19, "A Special Celebration", "Ċelebrazzjoni speċjali", [
    ("Is-Sibt iċċelebrajna għeluq snin ommi.", "On Saturday we celebrated my mother's birthday."),
    ("Ġew il-qraba kollha.", "All the relatives came."),
    ("Kilna torta kbira taċ-ċikkulata.", "We ate a big chocolate cake."),
    ("Kantajna u żfinna sa nofsillejl.", "We sang and danced until midnight."),
])
c.L(20, "Review: Talking About the Past", "Reviżjoni: il-passat", [
    ("Il-ġimgħa li għaddiet kont marid.", "Last week I was ill."),
    ("Bqajt id-dar tlett ijiem.", "I stayed at home for three days."),
    ("It-tabib qalli biex nistrieħ.", "The doctor told me to rest."),
    ("Illum ġejt lura għax-xogħol.", "Today I came back to work."),
])

c.T("a2-kont", "Used To: kont + present",
    "kont / kienet / konna / kienu + present-tense verb",
    "To talk about what you used to do, Maltese puts the past of 'to be' in front of an ordinary present-tense verb: "
    "kont immur (I used to go), kienet tgħix (she used to live), konna nilagħbu (we used to play). Both words change with the person. "
    "The same pattern describes something that was going on: kont naqra meta ċempilt (I was reading when you called).",
    "Kien on its own also means 'was': kien sabiħ (it was beautiful), kienet ferħana (she was happy).",
    [("A", "Fejn kont tgħix meta kont żgħir?", "Where did you use to live when you were small?"),
     ("B", "Kont ngħix f'Għawdex, ħdejn il-baħar.", "I used to live in Gozo, near the sea."),
     ("A", "U kont tgħum kuljum?", "And did you use to swim every day?"),
     ("B", "Iva, fis-sajf konna ngħumu kuljum.", "Yes, in summer we used to swim every day.")])

c.L(21, "When I Was a Child", "Meta kont żgħir", [
    ("Meta kont żgħir kont ngħix f'Għawdex.", "When I was small I used to live in Gozo."),
    ("Kont immur l-iskola bil-mixi.", "I used to walk to school."),
    ("In-nanna kienet tgħidilna l-istejjer.", "Grandma used to tell us stories."),
    ("Konna nilagħbu barra sa tard.", "We used to play outside until late."),
], topic="a2-kont")
c.L(22, "Old Habits", "Drawwiet qodma", [
    ("Kont nixrob ħafna kafè.", "I used to drink a lot of coffee."),
    ("Missieri kien ipejjep, imma waqaf.", "My father used to smoke, but he stopped."),
    ("Kull nhar ta' Ħadd konna mmorru l-knisja.", "Every Sunday we used to go to church."),
    ("Ma kontx inħobb il-ħaxix.", "I didn't use to like vegetables."),
])
c.L(23, "Describing the Past", "Niddeskrivi l-passat", [
    ("Id-dar kienet żgħira imma sabiħa.", "The house was small but beautiful."),
    ("It-triq kienet trankwilla.", "The street was quiet."),
    ("Kien hemm ġnien bis-siġar tal-lumi.", "There was a garden with lemon trees."),
    ("Fis-sajf kien jagħmel ħafna sħana.", "In summer it used to be very hot."),
])
c.L(24, "A Story from the Past", "Storja mill-passat", [
    ("Darba kien hemm sajjied fqir.", "Once there was a poor fisherman."),
    ("Kull filgħodu kien joħroġ bid-dgħajsa.", "Every morning he used to go out in the boat."),
    ("Ġurnata minnhom ma qabad xejn.", "One day he caught nothing."),
    ("Imma fl-aħħar sab xi ħaġa ġol-baħar.", "But in the end he found something in the sea."),
])
c.L(25, "Interrupted Actions", "Azzjonijiet interrotti", [
    ("Kont naqra meta ċempel it-telefon.", "I was reading when the phone rang."),
    ("Konna nieklu meta ġiet in-nanna.", "We were eating when grandma came."),
    ("Kienet qed issajjar meta mar id-dawl.", "She was cooking when the power went out."),
    ("Kien qed jagħmel ix-xita meta ħriġt.", "It was raining when I went out."),
])
c.save()
