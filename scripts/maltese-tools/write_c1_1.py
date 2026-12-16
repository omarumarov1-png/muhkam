from author import Course
c = Course("c1", "c1-1")

c.T("c1-discourse", "Discourse Markers for Argument",
    "order: l-ewwel nett, imbagħad, fl-aħħar · addition: barra minn hekk, kif ukoll, mhux biss... iżda wkoll · result: għaldaqstant, b'konsegwenza · rephrasing: fi kliem ieħor · hedging: sa ċertu punt, jidher li",
    "At C1 the goal is to steer a listener through an argument. Open and order with l-ewwel nett (first of all), imbagħad (then) and fl-aħħar mill-aħħar (ultimately). "
    "Add with barra minn hekk (besides that), kif ukoll (as well as) and mhux biss ... iżda wkoll (not only ... but also). "
    "Draw conclusions with għaldaqstant (consequently) and b'konsegwenza (as a result); rephrase with fi kliem ieħor (in other words). "
    "Soften claims with sa ċertu punt (to a certain extent), jidher li (it seems that) and jista' jingħad li (it could be said that). "
    "Għaldaqstant and b'konsegwenza belong to writing and speeches; in conversation, allura and għalhekk do the same job.",
    "Għaldaqstant is literally 'for this much': għal (for) + daqs (as much as) + tant (so much).",
    [("A", "L-ewwel nett, il-proġett jiswa wisq.", "First of all, the project costs too much."),
     ("B", "Sa ċertu punt naqbel. Iżda jista' jingħad li l-benefiċċji huma akbar.", "To a certain extent I agree. But it could be said that the benefits are greater."),
     ("A", "Fi kliem ieħor, qed tgħid li l-flus mhumiex l-uniku kriterju.", "In other words, you're saying money isn't the only criterion."),
     ("B", "Eżatt.", "Exactly.")])

c.L(1, "Opening and Sequencing an Argument", "Niftħu argument", [
    ("L-ewwel nett, irrid nirringrazzja lil dawk kollha preżenti.", "First of all, I want to thank all those present."),
    ("Imbagħad se nispjega r-raġunijiet għall-proposta.", "Then I will explain the reasons for the proposal."),
    ("Fit-tieni parti se nħarsu lejn l-ispejjeż.", "In the second part we will look at the costs."),
    ("Fl-aħħar mill-aħħar, id-deċiżjoni hija tagħkom.", "Ultimately, the decision is yours."),
], topic="c1-discourse")
c.L(2, "Consequence and Summary", "Konsegwenza u sommarju", [
    ("Il-baġit naqas; għaldaqstant, xi proġetti se jiġu posposti.", "The budget has fallen; consequently, some projects will be postponed."),
    ("B'konsegwenza ta' dan, il-kumitat se jiltaqa' mill-ġdid.", "As a result of this, the committee will meet again."),
    ("Fil-qosor, is-sitwazzjoni hija serja iżda mhux bla tama.", "In short, the situation is serious but not hopeless."),
    ("Fi kliem ieħor, irridu naġixxu malajr.", "In other words, we must act quickly."),
])
c.L(3, "Highlighting Important Points", "Ninnutaw il-punti ewlenin", [
    ("Fuq kollox, irridu nżommu f'moħħna s-saħħa tal-pazjenti.", "Above all, we must keep the patients' health in mind."),
    ("B'mod partikolari, l-anzjani huma l-aktar vulnerabbli.", "In particular, the elderly are the most vulnerable."),
    ("Huwa ċar li s-sistema teħtieġ riforma.", "It is clear that the system needs reform."),
    ("Dan huwa l-punt l-aktar importanti tad-diskussjoni kollha.", "This is the most important point of the whole discussion."),
])
c.L(4, "Formal Purpose Expressions", "L-iskop", [
    ("Il-fondi ngħataw sabiex jiġu restawrati l-bini storiċi.", "The funds were given so that historic buildings could be restored."),
    ("Ġiet imwaqqfa kummissjoni bl-iskop li tistudja l-problema.", "A commission was set up with the aim of studying the problem."),
    ("Bl-għan li jitnaqqas it-traffiku, se jinbnew toroq ġodda.", "With the aim of reducing traffic, new roads will be built."),
    ("Dan sar biex ikun hemm aktar trasparenza.", "This was done so that there would be more transparency."),
])
c.L(5, "Contrast at an Advanced Level", "Kuntrast avvanzat", [
    ("Minkejja dan, ir-riżultati ma kinux kif mistennija.", "Despite this, the results weren't as expected."),
    ("Bil-maqlub, il-kumpaniji ż-żgħar kibru aktar mill-kbar.", "On the contrary, the small companies grew more than the large ones."),
    ("Filwaqt li xi wħud jaqblu, oħrajn huma kontra bil-qawwa.", "While some agree, others are strongly against."),
    ("Irrispettivament mill-opinjoni tagħna, il-liġi trid tiġi rispettata.", "Regardless of our opinion, the law must be respected."),
])
c.L(6, "Adding and Reinforcing Ideas", "Inżidu u nsaħħu", [
    ("Il-proġett mhux biss jiswa inqas, iżda wkoll joħloq aktar xogħol.", "The project not only costs less, but also creates more jobs."),
    ("Barra minn hekk, jgħin lill-ambjent.", "Besides that, it helps the environment."),
    ("Il-ministeru, kif ukoll il-kunsilli lokali, appoġġjaw il-pjan.", "The ministry, as well as the local councils, supported the plan."),
    ("Aktar minn hekk, ir-residenti stess talbu l-bidla.", "What's more, the residents themselves asked for the change."),
])
c.L(7, "Conditional and Hypothetical Framing", "Ipoteżi formali", [
    ("Fil-każ li l-proposta tiġi aċċettata, ix-xogħlijiet jibdew f'Jannar.", "In the event that the proposal is accepted, works will start in January."),
    ("Kieku kellna nimxu b'dan il-pjan, x'ikunu l-konsegwenzi?", "If we were to proceed with this plan, what would the consequences be?"),
    ("Ejja nissoponu, għal mument, li l-kritiċi għandhom raġun.", "Let us suppose, for a moment, that the critics are right."),
    ("Jekk dan huwa minnu, irridu nibdlu l-istrateġija.", "If this is true, we must change the strategy."),
])
c.L(8, "Concluding an Argument", "Nikkonkludu", [
    ("Fid-dawl ta' dak kollu li ntqal, nemmen li għandna nimxu 'l quddiem.", "In light of all that has been said, I believe we should go ahead."),
    ("Fl-aħħar nett, nixtieq infakkar li l-ħin qed jgħaddi.", "Finally, I'd like to remind you that time is passing."),
    ("Bħala konklużjoni, il-benefiċċji jegħlbu r-riskji.", "In conclusion, the benefits outweigh the risks."),
    ("Grazzi tal-paċenzja u tal-attenzjoni tagħkom.", "Thank you for your patience and attention."),
])
c.L(9, "Softening and Hedging Claims", "Inrattbu l-kliem", [
    ("Jidher li l-pubbliku għadu mhux konvint.", "It seems the public is still not convinced."),
    ("Sa ċertu punt, il-kritika hija ġustifikata.", "To a certain extent, the criticism is justified."),
    ("Jista' jingħad li l-proġett irnexxa biss in parti.", "It could be said that the project succeeded only in part."),
    ("Forsi mhux il-mument li nieħdu deċiżjoni finali.", "Perhaps it isn't the moment to take a final decision."),
])
c.L(10, "Review: Discourse Markers", "Reviżjoni: kif nibnu argument", [
    ("L-ewwel nett, it-turiżmu ġab il-ġid lill-gżejjer.", "First of all, tourism brought wealth to the islands."),
    ("Madankollu, jidher li l-ambjent ħallas il-prezz.", "However, it seems the environment paid the price."),
    ("Barra minn hekk, il-prezzijiet tad-djar għolew għal kulħadd.", "Besides that, house prices rose for everyone."),
    ("Għaldaqstant, jeħtieġ bilanċ ġdid bejn it-tkabbir u l-kwalità tal-ħajja.", "Consequently, a new balance between growth and quality of life is needed."),
])

c.T("c1-idioms", "Idioms: Saying It the Maltese Way",
    "fixed expressions: qata' qalbu, ħa pjaċir, daqqa t'id, ras iebsa, wiċċ tost, f'daqqa waħda, bla heda, għal għarrieda, wiċċ imb wiċċ...",
    "Idioms can't be translated word for word, and many Maltese ones are built on the body: qalb (heart), ras (head), wiċċ (face), id (hand). "
    "Qata' qalbu (he cut his heart) means 'he gave up'; ras iebsa (hard head) is stubbornness; wiċċ tost (toasted face) is cheek or nerve; daqqa t'id (a stroke of the hand) is a helping hand. "
    "Verbs inside an idiom still change for person and tense: qatgħet qalbha (she gave up), taqtax qalbek (don't give up). "
    "Every idiom in this course is attested in Wiktionary or in real Maltese texts; learn them as whole chunks.",
    "Qalb also means 'core' or 'centre': fil-qalba ta' qalbu, 'in the very core of his heart'.",
    [("A", "Smajt li Mark qata' qalbu mill-proġett.", "I heard Mark gave up on the project."),
     ("B", "Mark? Għandu ras iebsa, ma jaqtax qalbu daqshekk faċli.", "Mark? He's stubborn, he doesn't give up that easily."),
     ("A", "Forsi għandu bżonn daqqa t'id.", "Maybe he needs a helping hand."),
     ("B", "Mela ejja ngħinu. Wiċċ imb wiċċ, mhux bil-messaġġi.", "Then let's help. Face to face, not by messages.")])

c.L(11, "Money and Value Idioms", "Idjomi tal-flus", [
    ("Dan il-ktieb ma jiswa xejn, ħela ta' flus.", "This book is worthless, a waste of money."),
    ("Mhux kull ma jleqq hu deheb.", "All that glitters is not gold."),
    ("Riedha ħobla u tredda': irid paga għolja u ma jridx jaħdem.", "He wants to have his cake and eat it: he wants a high wage and doesn't want to work."),
    ("Ħallas bil-qalb kollha, mingħajr ma jgerger.", "He paid wholeheartedly, without complaining."),
], topic="c1-idioms")
c.L(12, "Mind and Attention Idioms", "Idjomi tal-moħħ", [
    ("Moħħok hemm, it-triq hija mimlija karozzi!", "Pay attention, the road is full of cars!"),
    ("Kien jaf il-poeżija kollha a memorja.", "He knew the whole poem by heart."),
    ("Ma kienx jagħti kas tal-parir ta' missieru.", "He didn't heed his father's advice."),
    ("Ta kas ta' kull kelma li qalet l-għalliema.", "He paid attention to every word the teacher said."),
])
c.L(13, "Deception and Concealment", "Taħbi l-verità", [
    ("Qed jipprova jgħatti x-xemx bl-għarbiel.", "He's trying to hide what everyone can see."),
    ("Iż-żejt dejjem jitla' f'wiċċ l-ilma.", "The truth always comes to the surface."),
    ("Daħal ħoss il-miss, biex ħadd ma jarah.", "He came in stealthily, so that nobody would see him."),
    ("Għandu wiċċ tost, jitlob il-flus wara dak kollu li għamel!", "He has some nerve, asking for money after everything he did!"),
])
c.L(14, "Mistakes and Trouble", "Żbalji u nkwiet", [
    ("Min jilgħab man-nar fl-aħħar jinħaraq.", "Whoever plays with fire ends up getting burned."),
    ("Ħadha bi kbira meta tilef ix-xogħol.", "He took it very hard when he lost his job."),
    ("Kollox sew, ma ġara xejn serju.", "All's well, nothing serious happened."),
    ("Kien qiegħed f'salib it-toroq u ma kienx jaf x'se jagħżel.", "He was at a crossroads and didn't know what he'd choose."),
])
c.L(15, "Effort and Difficulty", "Sforz", [
    ("Għamel ħiltu biex itemm ix-xogħol fil-ħin.", "He did his utmost to finish the work on time."),
    ("Ħadmu bla heda għal xhur sħaħ.", "They worked tirelessly for whole months."),
    ("Minkejja kollox, qatt ma qata' qalbu.", "Despite everything, he never gave up."),
    ("Bil-mod il-mod, irnexxielu.", "Little by little, he succeeded."),
])
c.L(16, "Time and Opportunity", "Ħin u opportunità", [
    ("Il-maltemp ġie għal għarrieda.", "The storm came suddenly."),
    ("Jistgħu jaslu minn waqt għal ieħor.", "They could arrive at any moment."),
    ("F'daqqa waħda, id-dawl intefa.", "All of a sudden, the lights went out."),
    ("Aħjar għasfur f'idejk minn mija fl-ajru.", "A bird in the hand is worth two in the bush."),
])
c.L(17, "Body-Based Idioms", "Idjomi tal-ġisem", [
    ("Iltaqgħu wiċċ imb wiċċ wara għoxrin sena.", "They met face to face after twenty years."),
    ("Il-ħbieb ħadmu id f'id biex jibnu l-kumpanija.", "The friends worked hand in hand to build the company."),
    ("Is-suldati ġġieldu spalla ma' spalla.", "The soldiers fought shoulder to shoulder."),
    ("Iż-żewġ timijiet spiċċaw ras imb ras.", "The two teams finished neck and neck."),
])
c.L(18, "Animal-Based Idioms", "Idjomi tal-annimali", [
    ("Il-ħuta l-kbira tiekol iż-żgħira.", "The big fish eats the small one."),
    ("Ma' min rajtek xebbaħtek.", "Birds of a feather flock together."),
    ("Min jorqod ma jaqbadx ħut.", "Whoever sleeps catches no fish."),
    ("Kulħadd jaf li l-kumpaniji l-kbar jibilgħu liż-żgħar.", "Everyone knows that big companies swallow the small ones."),
])
c.L(19, "Emotion and Reaction", "Emozzjonijiet", [
    ("Kellu qalbu sewda wara l-aħbar.", "He was downcast after the news."),
    ("Ħa pjaċir kbir meta ra lin-neputi tiegħu.", "He was delighted when he saw his grandson."),
    ("Dak ir-raġel għandu qalb tajba, jgħin lil kulħadd.", "That man has a kind heart, he helps everyone."),
    ("Ommi ma! X'ġara hawn?", "Oh my goodness! What happened here?"),
])
c.L(20, "Review: Idioms", "Reviżjoni: idjomi", [
    ("Meta l-kumpanija kienet qed tfalli, kulħadd ta daqqa t'id.", "When the company was failing, everyone lent a hand."),
    ("Ħadd ma qata' qalbu, minkejja l-problemi.", "Nobody gave up, despite the problems."),
    ("Ħadmu bla heda, spalla ma' spalla.", "They worked tirelessly, shoulder to shoulder."),
    ("Fl-aħħar, il-kumpanija salvat, u kulħadd ħa pjaċir.", "In the end, the company was saved, and everyone was delighted."),
])
c.L(21, "Persistence", "Il-persistenza", [
    ("Min jistenna jithenna.", "Good things come to those who wait."),
    ("Jekk ma tibkix ma terdax.", "If you don't cry, you don't get fed."),
    ("Bidu tajjeb, nofs ix-xogħol.", "Well begun is half done."),
    ("Kellu ras iebsa, u għalhekk irnexxielu.", "He was stubborn, and that's why he succeeded."),
])
c.L(22, "Honesty and Directness", "Nitkellmu ċar", [
    ("Għidli l-verità wiċċ imb wiċċ.", "Tell me the truth face to face."),
    ("Tkellem bil-qalb kollha, mingħajr ma ħeba xejn.", "He spoke wholeheartedly, hiding nothing."),
    ("Bla ebda dubju, kienet l-aħjar deċiżjoni.", "Without any doubt, it was the best decision."),
    ("Ma tistax tgħatti x-xemx bl-għarbiel għal dejjem.", "You can't hide the obvious forever."),
])
c.L(23, "Luck and Fate", "Ix-xorti", [
    ("Jekk Alla jrid, nerġgħu niltaqgħu s-sena d-dieħla.", "God willing, we'll meet again next year."),
    ("Għall-grazzja t'Alla, ħadd ma weġġa'.", "Thank God, nobody was hurt."),
    ("Jum fost l-oħrajn, iltaqa' mal-mara ta' ħajtu.", "One day, out of the blue, he met the woman of his life."),
    ("Il-ħajja tinbidel minn waqt għal ieħor.", "Life can change from one moment to the next."),
])
c.L(24, "Social Situations", "Sitwazzjonijiet soċjali", [
    ("Jessu għalik, għamilt xogħol sabiħ!", "Bravo, you did a beautiful job!"),
    ("Grazzi! — Ta' xejn.", "Thanks! — You're welcome."),
    ("Alla jbierek, kemm kibru t-tfal!", "God bless, how the children have grown!"),
    ("Ħabib tal-qalb huwa teżor rari.", "A close friend is a rare treasure."),
])
c.L(25, "Difficulty and Struggle", "Il-ħajja iebsa", [
    ("Tilef ħajtu fil-baħar waqt maltemp.", "He lost his life at sea during a storm."),
    ("Il-familja ħadet ħsieb l-ulied tiegħu.", "The family took care of his children."),
    ("Minkejja l-faqar, in-nies kellhom qalb tajba.", "Despite poverty, the people had kind hearts."),
    ("Ġebel ma' ġebel ma jiltaqax, iżda wiċċ jiltaqa'.", "Mountains never meet, but people do."),
])
c.save()
