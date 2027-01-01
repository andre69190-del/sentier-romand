# Zeile: Satz mit ___ | richtig | falsch ; falsch | Warum (fr) | Warum (de)
TOPICS = []
def T(id, y, fr, de, rule, rule_de, items):
    TOPICS.append(dict(id=id, y=y, t=[fr, de], rule=[rule, rule_de], items=[
        dict(s=c[0], a=c[1], o=[x.strip() for x in c[2].split(';')], w=[c[3], c[4]])
        for c in ([x.strip() for x in l.split('|')] for l in items.strip().split('\n'))]))

T('genre', 1, "Le genre des noms", "Geschlecht der Nomen",
"Souvent, la fin du mot aide : -tion, -té, -ure, -ence sont féminins ; -ment, -age, -isme sont masculins. Il y a des exceptions : la page, l'image, la plage.",
"Oft hilft die Endung: -tion, -té, -ure, -ence sind weiblich; -ment, -age, -isme sind männlich. Ausnahmen: la page, l'image, la plage.", """
C'est ___ excellente solution. | une | un ; des | -tion : féminin. | -tion ist weiblich.
Le roman a ___ grand succès. | un | une ; de la | « Succès » est masculin. | „Succès“ ist männlich.
___ courage du héros est admirable. | Le | La ; Les | -age : masculin. | -age ist männlich.
Tournez ___ page, s'il vous plaît. | la | le ; les | « Page » est une exception féminine. | „Page“ ist eine weibliche Ausnahme.
Il décrit ___ sentiment étrange. | un | une ; des | -ment : masculin. | -ment ist männlich.
___ liberté est un droit. | La | Le ; Les | -té : féminin. | -té ist meist weiblich.
Le romantisme est ___ mouvement européen. | un | une ; de | -ment : masculin. | -ment ist männlich.
C'est ___ problème difficile. | un | une ; des | « Problème » est masculin, comme « thème » et « système ». | „Problème“ ist männlich, wie „thème“ und „système“.
""")
T('accord', 1, "L'accord de l'adjectif", "Angleichung des Adjektivs",
"L'adjectif prend le genre et le nombre du nom : un texte long, une phrase longue, des phrases longues.",
"Das Adjektiv richtet sich in Geschlecht und Zahl nach dem Nomen: un texte long, une phrase longue, des phrases longues.", """
Elle lit des histoires ___. | passionnantes | passionnants ; passionnante | « Histoires » : féminin pluriel. | „Histoires“ ist weiblich, Mehrzahl.
C'est une question très ___. | importante | important ; importants | Féminin singulier. | Weiblich, Einzahl.
Les ___ chapitres sont courts. | premiers | premières ; premier | « Chapitres » : masculin pluriel. | „Chapitres“ ist männlich, Mehrzahl.
La société ___ évolue vite. | actuelle | actuel ; actuels | actuel → actuelle. | Weiblich: actuelle.
Il a une voix ___. | douce | doux ; douces | doux → douce. | Weiblich: douce.
Ce sont des idées ___. | nouvelles | nouveaux ; nouvelle | nouveau → nouvelle(s). | Weiblich Mehrzahl: nouvelles.
Le poète et sa sœur sont ___. | tristes | triste ; tristent | Deux personnes : pluriel. | Zwei Personen: Mehrzahl.
C'est un ___ homme. | vieil | vieux ; vieille | Devant une voyelle ou un h muet : vieil. | Vor Vokal oder stummem h: vieil.
""")
T('pcimp', 1, "Passé composé ou imparfait", "Passé composé oder Imparfait",
"Imparfait : le décor, une habitude, une action en cours. Passé composé : un événement précis qui fait avancer l'histoire.",
"Imparfait: Hintergrund, Gewohnheit, laufende Handlung. Passé composé: ein bestimmtes Ereignis, das die Geschichte weiterbringt.", """
Il ___ quand le téléphone a sonné. | dormait | a dormi ; dort | Action en cours : imparfait. | Laufende Handlung: Imparfait.
Hier, nous ___ un film. | avons vu | voyions ; voyons | Événement précis : passé composé. | Bestimmtes Ereignis: Passé composé.
Quand j'étais petit, je ___ chaque été chez ma grand-mère. | allais | suis allé ; vais | Habitude : imparfait. | Gewohnheit: Imparfait.
Soudain, elle ___ un cri. | a entendu | entendait ; entend | « Soudain » annonce un événement. | „Soudain“ kündigt ein Ereignis an.
Il ___ froid ce jour-là et la ville était déserte. | faisait | a fait ; fait | Décor : imparfait. | Hintergrund: Imparfait.
Elle est entrée, puis elle ___ la fenêtre. | a fermé | fermait ; ferme | Actions qui se suivent : passé composé. | Aufeinanderfolgende Handlungen: Passé composé.
À cette époque, les gens ___ moins. | voyageaient | ont voyagé ; voyagent | Situation générale du passé. | Allgemeiner Zustand früher.
Rousseau ___ à Genève en 1712. | est né | naissait ; naît | Événement daté : passé composé. | Ereignis mit Datum: Passé composé.
""")
T('ppasse', 1, "L'accord du participe passé", "Angleichung des Participe passé",
"Avec être : accord avec le sujet. Avec avoir : accord avec le complément direct seulement s'il est placé avant le verbe.",
"Mit être: Angleichung an das Subjekt. Mit avoir: Angleichung an das direkte Objekt, aber nur, wenn es vor dem Verb steht.", """
Marie est ___ tôt. | partie | parti ; partis | Avec être : accord avec Marie. | Mit être: Angleichung an Marie.
Ils ont ___ la vérité. | découvert | découverte ; découverts | Le complément est après : pas d'accord. | Objekt steht dahinter: keine Angleichung.
Les lettres qu'il a ___ sont belles. | écrites | écrit ; écrits | « Que » reprend « les lettres », placé avant. | „Que“ steht für „les lettres“ und steht davor.
Cette scène, je l'ai ___ trois fois. | relue | relu ; relus | « L' » remplace « cette scène ». | „L'“ ersetzt „cette scène“.
Les spectateurs sont ___ silencieux. | restés | resté ; restées | Avec être : masculin pluriel. | Mit être: männlich, Mehrzahl.
Elle a ___ une longue réponse. | donné | donnée ; données | Le complément est après le verbe. | Das Objekt steht nach dem Verb.
Quelles œuvres avez-vous ___ ? | étudiées | étudié ; étudiés | « Quelles œuvres » est placé avant. | „Quelles œuvres“ steht davor.
Les deux amies se sont ___ dans le parc. | rencontrées | rencontré ; rencontrés | « Se » est complément direct et désigne deux amies. | „Se“ ist direktes Objekt und meint zwei Freundinnen.
""")
T('homo', 1, "Les homophones", "Gleich klingende Wörter",
"Remplacez pour vérifier : a → avait ; et → et puis ; son → mon ; ces → ce ... là ; est → était.",
"Zum Prüfen ersetzen: a → avait; et → et puis; son → mon; est → était.", """
Le héros ___ peur de la nuit. | a | à ; as | On peut dire « avait ». | Man kann „avait“ einsetzen.
Ils ont oublié ___ livres à la maison. | leurs | leur ; leurres | Plusieurs livres : leurs. | Mehrere Bücher: leurs.
Je ne sais pas ___ il habite. | où | ou ; oû | Lieu : où avec accent. | Ort: où mit Akzent.
___ dommage qu'il soit parti. | C'est | S'est ; Ces | « Cela est » : c'est. | „Cela est“: c'est.
Elle ___ trompée de salle. | s'est | c'est ; ses | Verbe pronominal : se tromper. | Reflexives Verb: se tromper.
___ personnages sont inoubliables. | Ces | Cette ; C'est | Démonstratif pluriel : ces. | Demonstrativ Mehrzahl: ces.
Il parle ___ comprendre. | sans | s'en ; cent | Contraire de « avec ». | Gegenteil von „avec“.
Les élèves ___ prêts pour l'examen. | sont | son ; sons | Verbe être : étaient. | Verb être: étaient passt.
""")
T('relatifs', 2, "Les pronoms relatifs", "Relativpronomen",
"Qui = sujet ; que = complément direct ; dont = de + nom ; où = lieu ou temps ; lequel après une préposition.",
"Qui = Subjekt; que = direktes Objekt; dont = de + Nomen; où = Ort oder Zeit; lequel nach Präposition.", """
C'est un auteur ___ critique son époque. | qui | que ; dont | Sujet de « critique ». | Subjekt von „critique“.
Le livre ___ je lis date de 1831. | que | qui ; dont | Complément direct de « lis ». | Direktes Objekt von „lis“.
Voici le roman ___ nous avons parlé. | dont | que ; qui | Parler de → dont. | Parler de → dont.
La ville ___ il est né se trouve au bord du lac. | où | que ; dont | Lieu : où. | Ort: où.
La raison pour ___ il part reste inconnue. | laquelle | lequel ; que | « La raison » : féminin. | „La raison“ ist weiblich.
C'est une question ___ dépend notre avenir. | dont | que ; qui | Dépendre de → dont. | Dépendre de → dont.
Le problème ___ l'auteur pense est grave. | auquel | dont ; que | Penser à → auquel. | Penser à → auquel.
Dites-moi ___ vous intéresse. | ce qui | ce que ; ceux qui | Sujet sans nom : ce qui. | Subjekt ohne Nomen: ce qui.
""")
T('pronoms', 2, "Les pronoms : le, lui, y, en", "Pronomen: le, lui, y, en",
"Le, la, les : complément direct. Lui, leur : à + personne. Y : à + chose ou lieu. En : de + chose ou quantité.",
"Le, la, les: direktes Objekt. Lui, leur: à + Person. Y: à + Sache oder Ort. En: de + Sache oder Menge.", """
Tu parles à ton professeur ? Oui, je ___ parle. | lui | le ; y | Parler à une personne : lui. | Parler à + Person: lui.
Tu lis ce texte ? Oui, je ___ lis. | le | lui ; en | Complément direct. | Direktes Objekt.
Tu penses à l'examen ? Oui, j'___ pense. | y | en ; lui | Penser à une chose : y. | Penser à + Sache: y.
Tu as besoin d'aide ? Oui, j'___ ai besoin. | en | y ; la | Avoir besoin de : en. | Avoir besoin de: en.
Il écrit à ses parents : il ___ écrit chaque semaine. | leur | les ; leurs | À + personnes : leur, sans s. | À + Personen: leur, ohne s.
Elle va à Lausanne. Elle ___ va en train. | y | en ; la | Lieu : y. | Ort: y.
Des romans ? Il ___ a lu dix. | en | les ; y | Quantité : en. | Menge: en.
Ce sujet, nous ___ étudions en classe. | l' | lui ; y | Complément direct devant une voyelle : l'. | Direktes Objekt vor Vokal: l'.
""")
T('subj', 2, "Le subjonctif", "Der Subjonctif",
"Après il faut que, vouloir que, bien que, pour que, avant que : subjonctif. Après penser que et espérer que : indicatif.",
"Nach il faut que, vouloir que, bien que, pour que, avant que: Subjonctif. Nach penser que und espérer que: Indikativ.", """
Il faut que tu ___ la consigne. | comprennes | comprends ; comprendras | « Il faut que » + subjonctif. | „Il faut que“ + Subjonctif.
Bien qu'il ___ riche, il est malheureux. | soit | est ; sera | « Bien que » + subjonctif. | „Bien que“ + Subjonctif.
Je pense qu'il ___ raison. | a | ait ; aie | « Penser que » + indicatif. | „Penser que“ + Indikativ.
Elle veut que nous ___ à l'heure. | soyons | sommes ; serons | « Vouloir que » + subjonctif. | „Vouloir que“ + Subjonctif.
L'auteur écrit pour que le lecteur ___. | réfléchisse | réfléchit ; réfléchira | « Pour que » + subjonctif. | „Pour que“ + Subjonctif.
J'espère que vous ___ bientôt. | reviendrez | reveniez ; revinssiez | « Espérer que » + indicatif. | „Espérer que“ + Indikativ.
Partons avant qu'il ne ___ trop tard. | soit | est ; sera | « Avant que » + subjonctif. | „Avant que“ + Subjonctif.
Il est possible qu'elle ___ venir. | puisse | peut ; pourra | Possibilité : subjonctif. | Möglichkeit: Subjonctif.
""")
T('si', 2, "Les phrases avec si", "Si-Sätze",
"Si + présent → futur. Si + imparfait → conditionnel présent. Si + plus-que-parfait → conditionnel passé. Jamais de conditionnel juste après ce « si ».",
"Si + Präsens → Futur. Si + Imparfait → Konditional. Si + Plusquamperfekt → Konditional der Vergangenheit. Direkt nach diesem „si“ steht nie Konditional.", """
Si j'avais le temps, je ___ davantage. | lirais | lirai ; lisais | Si + imparfait → conditionnel. | Si + Imparfait → Konditional.
S'il ___ demain, nous resterons ici. | pleut | pleuvra ; pleuvrait | Si + présent. | Si + Präsens.
Si elle ___ la vérité, elle serait en colère. | savait | saurait ; sait | Si + imparfait. | Si + Imparfait.
Si tu avais révisé, tu ___ réussi. | aurais | auras ; avais | Conditionnel passé. | Konditional der Vergangenheit.
Si vous travaillez, vous ___ des progrès. | ferez | feriez ; faisiez | Si + présent → futur. | Si + Präsens → Futur.
Si Candide ___ le château, il n'aurait rien appris. | n'avait pas quitté | n'aurait pas quitté ; ne quitterait pas | Si + plus-que-parfait. | Si + Plusquamperfekt.
Que ferait-on si les livres ___ ? | disparaissaient | disparaîtraient ; disparaîtront | Si + imparfait. | Si + Imparfait.
Si j'étais toi, j'___ un brouillon. | écrirais | écrirai ; écrivais | Conseil : conditionnel. | Ratschlag: Konditional.
""")
T('conn', 2, "Les connecteurs logiques", "Logische Verbindungswörter",
"Cause : car, puisque. Conséquence : donc, par conséquent. Opposition : cependant, en revanche. Concession : certes ... mais, bien que.",
"Ursache: car, puisque. Folge: donc, par conséquent. Gegensatz: cependant, en revanche. Einräumung: certes ... mais, bien que.", """
Il est absent ___ il est malade. | car | donc ; pourtant | Cause : car. | Ursache: car.
Il a beaucoup travaillé ; ___, il a échoué. | pourtant | donc ; car | Résultat inattendu : opposition. | Unerwartetes Ergebnis: Gegensatz.
___, ce roman est long, mais il est passionnant. | Certes | Donc ; Car | Concession : certes ... mais. | Einräumung: certes ... mais.
Le texte est ironique ; ___, il faut le lire avec prudence. | par conséquent | en revanche ; pourtant | Conséquence. | Folge.
Paul aime la poésie ; sa sœur, ___, préfère le théâtre. | en revanche | par conséquent ; en effet | Comparaison opposée. | Gegenüberstellung.
Ce livre est célèbre. ___, il est traduit dans trente langues. | En effet | Cependant ; En revanche | Preuve ou explication. | Beleg oder Erklärung.
___ sa fatigue, elle continue. | Malgré | Bien que ; Quoique | Malgré + nom. | Malgré + Nomen.
___ tu connais la réponse, dis-la. | Puisque | Donc ; Malgré | Cause déjà connue. | Schon bekannter Grund.
""")
T('prep', 2, "Verbes et prépositions", "Verben und Präpositionen",
"Certains verbes demandent à, d'autres de, d'autres rien. En allemand, c'est souvent différent.",
"Manche Verben brauchen à, andere de, andere gar nichts. Im Deutschen ist es oft anders.", """
Le héros renonce ___ son projet. | à | de ; pour | Renoncer à. | Renoncer à = verzichten auf.
Ce texte traite ___ la guerre. | de | à ; sur | Traiter de. | Traiter de = handeln von.
Elle s'intéresse ___ l'histoire. | à | pour ; de | S'intéresser à, pas « pour ». | S'intéresser à, nicht „pour“.
Le succès dépend ___ votre travail. | de | sur ; à | Dépendre de. | Dépendre de = abhängen von.
L'auteur essaie ___ convaincre. | de | à ; pour | Essayer de + infinitif. | Essayer de + Infinitiv.
Il a réussi ___ s'échapper. | à | de ; pour | Réussir à + infinitif. | Réussir à + Infinitiv.
Je me souviens ___ cette scène. | de | à ; sur | Se souvenir de. | Se souvenir de = sich erinnern an.
Le poète s'adresse ___ sa fille. | à | pour ; vers | S'adresser à. | S'adresser à = sich wenden an.
""")
T('ps', 3, "Reconnaître le passé simple", "Passé simple erkennen",
"Le passé simple raconte des événements dans un récit écrit. À l'oral, on emploie le passé composé. Retenez surtout il et ils.",
"Das Passé simple erzählt Ereignisse in geschriebenen Texten. Mündlich nimmt man das Passé composé. Wichtig sind vor allem die Formen von il und ils.", """
« Il fut » vient du verbe ___. | être | faire ; avoir | être → il fut. | être → il fut.
« Elle fit » vient du verbe ___. | faire | être ; finir | faire → elle fit. | faire → elle fit.
« Ils eurent » vient du verbe ___. | avoir | être ; aller | avoir → ils eurent. | avoir → ils eurent.
Le roi ___ dans la salle et tous se turent. | entra | entrait ; entre | Événement du récit. | Ereignis der Erzählung.
« Il vit la mer et s'arrêta. » Ici, « vit » vient de ___. | voir | vivre ; venir | Il aperçut la mer : voir. | Er sah das Meer: voir.
Ils ___ la porte et sortirent. | ouvrirent | ouvraient ; ouvrent | Actions qui se suivent. | Aufeinanderfolgende Handlungen.
« Elle vint » vient du verbe ___. | venir | voir ; vaincre | venir → elle vint. | venir → elle vint.
« Il sut la vérité » signifie : il ___ la vérité. | apprit | cacha ; suivit | Savoir au passé simple : apprendre à ce moment. | Savoir im Passé simple: erfuhr.
""")
T('disc', 3, "Le discours indirect", "Indirekte Rede",
"Si le verbe introducteur est au passé : présent → imparfait, futur → conditionnel, passé composé → plus-que-parfait.",
"Steht das einleitende Verb in der Vergangenheit: Präsens → Imparfait, Futur → Konditional, Passé composé → Plusquamperfekt.", """
« Je suis innocent. » → Il dit qu'il ___ innocent. | est | soit ; serait | Verbe au présent : pas de changement de temps. | Einleitung im Präsens: Zeit bleibt.
« Je partirai. » → Elle a dit qu'elle ___. | partirait | partira ; partait | Futur → conditionnel. | Futur → Konditional.
« J'ai menti. » → Il avoua qu'il ___. | avait menti | a menti ; mentirait | Passé composé → plus-que-parfait. | Passé composé → Plusquamperfekt.
« Viens-tu ? » → Il me demande ___ je viens. | si | que ; est-ce que | Question totale : si. | Ja/Nein-Frage: si.
« Que fais-tu ? » → Elle veut savoir ___ je fais. | ce que | que ; qu'est-ce que | Que → ce que. | Que → ce que.
« Sors ! » → Il lui ordonna ___ sortir. | de | à ; que | Impératif → de + infinitif. | Imperativ → de + Infinitiv.
« Je viendrai demain. » → Il annonça qu'il viendrait ___. | le lendemain | demain ; hier | Dans un récit au passé : le lendemain. | In vergangener Erzählung: le lendemain.
« Il fait froid. » → Elle remarqua qu'il ___ froid. | faisait | fait ; fera | Présent → imparfait. | Präsens → Imparfait.
""")
T('nomi', 3, "La nominalisation", "Nominalisierung",
"Dans une dissertation, le nom rend la phrase plus dense : « L'auteur critique la guerre » → « la critique de la guerre ».",
"In der Dissertation macht das Nomen den Satz dichter: „L'auteur critique la guerre“ → „la critique de la guerre“.", """
Le héros échoue. → L'___ du héros | échec | échouement ; échouage | échouer → l'échec. | échouer → l'échec.
Les hommes sont égaux. → L'___ des hommes | égalité | également ; égalisme | égal → l'égalité. | égal → l'égalité.
On abolit la peine de mort. → L'___ de la peine de mort | abolition | abolissement ; aboli | abolir → l'abolition. | abolir → l'abolition.
Il refuse d'obéir. → Son ___ d'obéir | refus | refusement ; refusion | refuser → le refus. | refuser → le refus.
Les mœurs évoluent. → L'___ des mœurs | évolution | évoluement ; évolue | évoluer → l'évolution. | évoluer → l'évolution.
Le personnage est lâche. → La ___ du personnage | lâcheté | lâchesse ; lâchement | lâche → la lâcheté. | lâche → la lâcheté.
Elle choisit librement. → Le libre ___ | choix | choisissement ; choisi | choisir → le choix. | choisir → le choix.
L'auteur dénonce la misère. → La ___ de la misère | dénonciation | dénoncement ; dénonce | dénoncer → la dénonciation. | dénoncer → la dénonciation.
""")
T('gerond', 3, "Gérondif et participe présent", "Gérondif und Participe présent",
"Gérondif : en + -ant, même sujet que le verbe principal. Participe présent : -ant sans « en », invariable.",
"Gérondif: en + -ant, gleiches Subjekt wie das Hauptverb. Participe présent: -ant ohne „en“, unveränderlich.", """
Il apprend ___ des romans. | en lisant | lisant en ; en lire | Manière : gérondif. | Art und Weise: Gérondif.
Les personnes ___ dehors ont froid. | attendant | attendants ; en attendantes | Participe présent invariable : qui attendent. | Unveränderlich: die warten.
L'appétit vient ___. | en mangeant | en manger ; mangeants | Proverbe : gérondif. | Sprichwort: Gérondif.
Ne ___ pas la réponse, elle se tait. | sachant | savant ; savoir | savoir → sachant. | savoir → sachant.
Molière critique la société ___ rire. | en faisant | en faire ; en fait | faire → en faisant. | faire → en faisant.
___ malade, il n'est pas venu. | Étant | En étant été ; Être | Cause : participe présent. | Ursache: Participe présent.
On progresse ___ régulièrement. | en écrivant | en écrire ; écrivants | Moyen : gérondif. | Mittel: Gérondif.
Ce sont des textes ___ de la guerre. | parlant | parlants ; en parlants | Qui parlent : invariable. | Unveränderlich.
""")
T('neg', 3, "Négation et restriction", "Verneinung und Einschränkung",
"Ne ... que = seulement. Le « ne » explétif après « craindre que » ou « avant que » ne nie pas.",
"Ne ... que = nur. Das „ne“ nach „craindre que“ oder „avant que“ verneint nicht.", """
Il ___ lit que des poèmes. | ne | pas ; n'a | Ne ... que : seulement. | Ne ... que: nur.
Je ne vois ___ dans la rue : elle est vide. | personne | rien de ; aucun | Personne = pas une seule personne. | Personne = niemand.
Elle n'a ___ ami dans cette ville. | aucun | pas ; personne | Aucun + nom singulier. | Aucun + Nomen in der Einzahl.
« Je crains qu'il ne parte » signifie : j'ai peur qu'il ___. | parte | reste ; revienne | « Ne » explétif : pas une négation. | „Ne“ verneint hier nicht.
Il n'est ni riche ___ célèbre. | ni | et ; ou | Ni ... ni. | Ni ... ni: weder ... noch.
Il ne fume ___ : il a arrêté l'an dernier. | plus | pas encore ; jamais eu | Avant oui, maintenant non : ne ... plus. | Früher ja, jetzt nein: nicht mehr.
Il n'y a pas ___ solution simple. | de | une ; des | Négation : pas de. | Verneinung: pas de.
« Il ne fait que rire » signifie : il ___. | rit sans arrêt | ne rit pas ; rit rarement | Ne faire que = faire tout le temps. | Ne faire que = ständig tun.
""")
T('style', 4, "Le style soutenu", "Gehobener Stil",
"À l'écrit, évitez ça, y a, plein de, truc. Préférez cela, il y a, de nombreux, un élément.",
"Vermeide beim Schreiben ça, y a, plein de, truc. Besser: cela, il y a, de nombreux, un élément.", """
Dans une dissertation, « plein de gens » devient « ___ ». | de nombreuses personnes | beaucoup de types ; un tas de gens | Registre soutenu. | Gehobener Stil.
« Ça montre que » devient « ___ ». | Cela montre que | Ça fait voir que ; Ce truc montre que | Cela, pas ça. | Cela statt ça.
« L'auteur dit que c'est pas juste » devient « ___ ». | L'auteur dénonce une injustice | L'auteur trouve ça nul ; L'auteur dit que c'est mal | Verbe précis + nom. | Genaues Verb + Nomen.
« Aujourd'hui, tout le monde a un portable » se nuance ainsi : « ___ ». | La plupart des gens possèdent un téléphone portable | Tous les gens ont toujours un portable ; Y a que des portables | Évitez les généralités absolues. | Keine absoluten Verallgemeinerungen.
« Je vais vous parler de » se remplace par « ___ ». | Nous examinerons | Moi, je dis que ; Alors voilà | Annonce du plan. | Ankündigung des Aufbaus.
« Une chose importante » se précise ainsi : « ___ ». | un enjeu essentiel | un truc grave ; une chose super | Mot précis. | Genaues Wort.
« Il est super triste » devient « ___ ». | Il est profondément triste | Il est trop triste ; Il est vachement triste | Adverbe soutenu. | Gehobenes Adverb.
« À cause de ça » devient « ___ ». | Pour cette raison | À cause du truc ; Du coup | « Du coup » est familier. | „Du coup“ ist umgangssprachlich.
""")
T('concord', 4, "Commenter un texte : temps et accords", "Texte kommentieren: Zeiten und Angleichung",
"Pour analyser un texte, on écrit au présent : « Dans ce passage, le narrateur décrit ... ».",
"Eine Textanalyse schreibt man im Präsens: „Dans ce passage, le narrateur décrit ...“.", """
Dans cet extrait, l'auteur ___ une métaphore. | emploie | employa ; emploierait | Analyse : présent. | Analyse: Präsens.
La plupart des lecteurs ___ surpris. | sont | est ; soit | « La plupart des » + pluriel. | „La plupart des“ + Mehrzahl.
C'est moi qui ___ raison. | ai | a ; est | Accord avec « moi » : j'ai. | Angleichung an „moi“: j'ai.
Chacun des personnages ___ un secret. | a | ont ; ai | « Chacun » : singulier. | „Chacun“: Einzahl.
L'auteur, comme ses contemporains, ___ la guerre. | condamne | condamnent ; condamner | Sujet : l'auteur. | Subjekt: l'auteur.
Dans ce vers ___ deux images opposées. | apparaissent | apparaît ; apparaîs | Sujet après le verbe : « deux images ». | Subjekt steht dahinter: „deux images“.
Ce sont les comparaisons qui ___ l'effet. | créent | crée ; créer | « Qui » reprend « les comparaisons ». | „Qui“ steht für „les comparaisons“.
Peu de critiques ___ compris l'œuvre à sa sortie. | ont | a ; est | « Peu de » + nom pluriel : pluriel. | „Peu de“ + Mehrzahl: Mehrzahl.
""")
# Verben: Infinitiv | deutsch | je Präs | nous Präs | ils Präs | Participe | je Futur | que je Subj | il P. simple | ils P. simple
VERBS = [[c.strip() for c in l.split('|')] for l in """
être | sein | suis | sommes | sont | été | serai | sois | fut | furent
avoir | haben | ai | avons | ont | eu | aurai | aie | eut | eurent
faire | machen | fais | faisons | font | fait | ferai | fasse | fit | firent
aller | gehen | vais | allons | vont | allé | irai | aille | alla | allèrent
venir | kommen | viens | venons | viennent | venu | viendrai | vienne | vint | vinrent
prendre | nehmen | prends | prenons | prennent | pris | prendrai | prenne | prit | prirent
mettre | setzen, legen | mets | mettons | mettent | mis | mettrai | mette | mit | mirent
voir | sehen | vois | voyons | voient | vu | verrai | voie | vit | virent
savoir | wissen | sais | savons | savent | su | saurai | sache | sut | surent
pouvoir | können | peux | pouvons | peuvent | pu | pourrai | puisse | put | purent
vouloir | wollen | veux | voulons | veulent | voulu | voudrai | veuille | voulut | voulurent
devoir | müssen | dois | devons | doivent | dû | devrai | doive | dut | durent
dire | sagen | dis | disons | disent | dit | dirai | dise | dit | dirent
écrire | schreiben | écris | écrivons | écrivent | écrit | écrirai | écrive | écrivit | écrivirent
lire | lesen | lis | lisons | lisent | lu | lirai | lise | lut | lurent
croire | glauben | crois | croyons | croient | cru | croirai | croie | crut | crurent
vivre | leben | vis | vivons | vivent | vécu | vivrai | vive | vécut | vécurent
naître | geboren werden | nais | naissons | naissent | né | naîtrai | naisse | naquit | naquirent
mourir | sterben | meurs | mourons | meurent | mort | mourrai | meure | mourut | moururent
connaître | kennen | connais | connaissons | connaissent | connu | connaîtrai | connaisse | connut | connurent
tenir | halten | tiens | tenons | tiennent | tenu | tiendrai | tienne | tint | tinrent
recevoir | erhalten | reçois | recevons | reçoivent | reçu | recevrai | reçoive | reçut | reçurent
craindre | fürchten | crains | craignons | craignent | craint | craindrai | craigne | craignit | craignirent
convaincre | überzeugen | convaincs | convainquons | convainquent | convaincu | convaincrai | convainque | convainquit | convainquirent
finir | beenden | finis | finissons | finissent | fini | finirai | finisse | finit | finirent
partir | weggehen | pars | partons | partent | parti | partirai | parte | partit | partirent
ouvrir | öffnen | ouvre | ouvrons | ouvrent | ouvert | ouvrirai | ouvre | ouvrit | ouvrirent
suivre | folgen | suis | suivons | suivent | suivi | suivrai | suive | suivit | suivirent
""".strip().split('\n')]
