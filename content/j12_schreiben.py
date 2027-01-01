# Ausbau Jahr 1 und 2, Version 0.2: Aufsatzthemen, Schreib- und Sprechformen, Lektürevorschläge.
from j12_wort import R, e
SUJETS, FORMES = [], []
def S(id, y, typ, sujet, de, mots, prob, plan, intro, para, concl):
    d = R(de)[0]; e(d[0], d[1]); m = R(mots)
    for z in m: e(z[2], z[3])
    L = lambda s: [k.strip() for k in s.strip().split('\n')]
    SUJETS.append(dict(id=id, y=y, typ=typ, sujet=sujet, de=d[0], mots=[z[:3] for z in m], prob=L(prob), plan=L(plan), intro=L(intro), para=L(para), concl=concl))
S('devoirs', 1, 'arg', "Faut-il supprimer les devoirs à la maison ?", "Soll man die Hausaufgaben abschaffen? | Should homework be abolished?", """
faut-il | est-ce nécessaire ou souhaitable ? | Ist es nötig oder wünschenswert? | Is it necessary or desirable?
supprimer | faire disparaître complètement | ganz abschaffen | to get rid of completely
devoirs à la maison | un travail personnel, sans l'aide du professeur | eigene Arbeit ohne Hilfe der Lehrperson | individual work without the teacher's help
""", """
Les devoirs aident-ils vraiment les élèves, ou augmentent-ils les inégalités ?
Combien d'heures dure une journée d'école ?
Quels devoirs les élèves préfèrent-ils ?
""", """
Les devoirs permettent de s'exercer et de devenir autonome.
Pourtant, ils fatiguent les élèves et tous ne reçoivent pas la même aide.
Il vaut donc mieux les limiter et les accompagner que les supprimer.
""", """
Après une longue journée de cours, beaucoup d'élèves travaillent encore le soir.
Certains demandent donc la suppression des devoirs à la maison.
Mais les devoirs aident-ils vraiment les élèves, ou augmentent-ils les inégalités ?
Nous présenterons leur utilité, puis leurs inconvénients, avant de proposer une solution.
""", """
Cependant, les devoirs peuvent renforcer les inégalités.
En effet, tous les parents ne peuvent pas aider leurs enfants.
Ainsi, un élève dont la famille ne parle pas français doit souvent se débrouiller seul.
Le même exercice n'a donc pas la même difficulté pour tous.
""", "En définitive, les devoirs restent utiles, à condition d'être courts, clairs et accompagnés.")
S('reseaux', 1, 'arg', "Les réseaux sociaux nous rapprochent-ils des autres ?", "Bringen uns soziale Netzwerke einander näher? | Do social networks bring us closer to others?", """
réseaux sociaux | des sites pour échanger et se montrer | Seiten zum Austauschen und Sich-Zeigen | sites for sharing and showing oneself
rapprocher | créer un lien, réduire la distance | verbinden, Abstand verringern | to connect, to reduce distance
les autres | les amis, mais aussi les inconnus | Freunde, aber auch Fremde | friends, but also strangers
""", """
Le contact en ligne crée-t-il une vraie relation, ou seulement une impression de proximité ?
Quel réseau social est le plus populaire ?
Qui a inventé les réseaux sociaux ?
""", """
Les réseaux permettent de garder le contact malgré la distance.
Mais ils remplacent parfois les vraies rencontres et isolent.
Ils rapprochent donc surtout ceux qui savent aussi se rencontrer.
""", """
Chaque jour, des millions de personnes échangent des messages et des photos.
Les réseaux sociaux promettent ainsi de nous rapprocher des autres.
Ce contact crée-t-il une vraie relation, ou seulement une impression de proximité ?
Nous verrons d'abord leurs avantages, puis leurs limites, et enfin les conditions d'un bon usage.
""", """
Les réseaux sociaux aident d'abord à maintenir des liens.
En effet, ils effacent la distance entre les personnes.
Par exemple, un élève arrivé récemment à Genève peut parler chaque soir à ses anciens amis.
Ils peuvent donc protéger de la solitude.
""", "En conclusion, les réseaux sont un pont utile, mais ils ne remplacent pas la présence de l'autre.")
S('paraitre', 2, 'gen', "Faut-il se fier aux apparences ?", "Soll man sich auf den Schein verlassen? | Should we trust appearances?", """
faut-il | est-ce prudent, est-ce juste ? | Ist es klug, ist es gerecht? | Is it wise, is it fair?
se fier à | faire confiance à | vertrauen auf | to trust
apparences | ce que l'on voit : le visage, les vêtements, les paroles | das Sichtbare: Gesicht, Kleidung, Worte | what is visible: face, clothes, words
""", """
L'apparence révèle-t-elle la vérité d'une personne, ou la cache-t-elle ?
Comment bien s'habiller pour un entretien ?
Pourquoi la mode change-t-elle chaque année ?
""", """
L'apparence donne des informations utiles et immédiates.
Néanmoins, elle peut tromper, par erreur ou par hypocrisie.
Il faut donc observer les apparences sans s'arrêter à elles.
""", """
On dit souvent que l'habit ne fait pas le moine.
Ce proverbe invite à se demander s'il faut se fier aux apparences.
Révèlent-elles la vérité d'une personne, ou la cachent-elles ?
Nous montrerons leur utilité, puis leurs dangers, avant de chercher comment bien juger.
""", """
Toutefois, les apparences servent parfois à tromper.
En effet, celui qui veut manipuler les autres soigne d'abord son image.
Dans « Le Tartuffe », Molière montre ainsi un hypocrite qui joue la piété pour s'emparer des biens d'Orgon.
L'apparence de la vertu peut donc cacher le vice.
""", "Au terme de cette réflexion, l'apparence est un premier indice, jamais une preuve.")
S('theatre', 2, 'lit', "Une pièce de théâtre est-elle faite pour être lue ou pour être vue ?", "Ist ein Theaterstück zum Lesen oder zum Sehen gemacht? | Is a play made to be read or to be seen?", """
pièce de théâtre | un texte, mais aussi un spectacle | ein Text, aber auch eine Aufführung | a text, but also a performance
être lue | imaginer seul, à son rythme | allein und im eigenen Tempo vorstellen | to imagine alone, at one's own pace
être vue | assister à une représentation, avec d'autres | eine Aufführung mit anderen erleben | to attend a performance with others
""", """
Le texte suffit-il, ou la pièce n'existe-t-elle vraiment que sur scène ?
Combien coûte une place de théâtre ?
Quel est l'acteur le plus célèbre ?
""", """
Le théâtre est d'abord un spectacle, avec des corps, des voix et un public.
Cependant, la lecture permet de comprendre la richesse du texte.
Lire et voir se complètent : la mise en scène est elle-même une lecture.
""", """
À l'école, on découvre souvent Molière dans un livre, bien avant de voir un acteur le jouer.
Une pièce est-elle pourtant faite pour être lue ou pour être vue ?
Le texte suffit-il, ou l'œuvre n'existe-t-elle vraiment que sur scène ?
Nous étudierons la force du spectacle, puis l'intérêt de la lecture, et enfin leur complémentarité.
""", """
Le théâtre prend d'abord toute sa force dans la représentation.
En effet, les gestes et les silences créent un sens que le texte ne fait que suggérer.
Dans le monologue de « L'Avare », Harpagon se prend lui-même le bras : ce geste fait rire autant que ses paroles.
La scène ajoute donc au texte une dimension vivante.
""", "En somme, lire une pièce prépare à la voir, et la voir donne envie de la relire.")

def F(id, y, oral, t, quoi, steps, src, modele, cons):
    a = R(t)[0]; b = R(quoi)[0]; c = R(cons)[0]; s = R(steps)
    for z in [a, b, c] + s: e(z[1], z[2])
    FORMES.append(dict(id=id, y=y, oral=oral, t=a[:2], quoi=b[:2], steps=[z[:2] for z in s], src=src.strip(), modele=modele.strip(), cons=c[:2]))
_SRC = """Depuis quelques années, de nombreuses villes européennes ferment certaines rues aux voitures. Les habitants ne sont pas toujours d'accord. Les commerçants, par exemple, craignent de perdre des clients qui viennent en voiture de la banlieue. Un boulanger raconte ainsi que ses ventes ont baissé pendant les travaux.

Pourtant, plusieurs avantages apparaissent rapidement. L'air devient plus propre et le bruit diminue. Les enfants peuvent jouer dehors et les personnes âgées marchent avec moins de crainte. Dans certaines rues, de nouveaux cafés ont même ouvert.

Il ne suffit cependant pas d'interdire les voitures. Il faut aussi proposer des bus fréquents, des pistes cyclables sûres et des solutions pour les livraisons. Sans ces mesures, la fermeture des rues déplace le problème au lieu de le résoudre."""
F('resume', 1, 0, "Le résumé | Die Zusammenfassung | The summary",
"Redire l'essentiel d'un texte en peu de mots, sans donner son avis. | Das Wesentliche eines Textes kurz wiedergeben, ohne eigene Meinung. | Restate the essentials of a text briefly, without giving your opinion.", """
Lire le texte deux fois et trouver l'idée principale de chaque paragraphe | Den Text zweimal lesen und den Hauptgedanken jedes Absatzes finden | Read the text twice and find the main idea of each paragraph
Supprimer les exemples et les détails | Beispiele und Einzelheiten weglassen | Leave out examples and details
Garder l'ordre des idées et les liens logiques | Reihenfolge und logische Verbindungen behalten | Keep the order of ideas and the logical links
Utiliser ses propres mots | Eigene Worte verwenden | Use your own words
Ne pas écrire « je » ni « l'auteur dit que » | Nicht „je“ und nicht „l'auteur dit que“ schreiben | Do not write “je” or “l'auteur dit que”
Compter les mots à la fin | Am Ende die Wörter zählen | Count the words at the end
""", _SRC, "Dans plusieurs villes, la fermeture de rues aux voitures divise les habitants, car les commerçants redoutent une baisse de leurs ventes. Cette mesure améliore pourtant la qualité de l'air, le calme et la sécurité des piétons. Elle ne réussit toutefois que si la ville développe en même temps les transports publics, les pistes cyclables et les livraisons.",
"Résumez le texte en 50 à 65 mots. | Fasse den Text in 50 bis 65 Wörtern zusammen. | Summarise the text in 50 to 65 words.")
F('position', 1, 0, "La prise de position | Die Stellungnahme | The opinion piece",
"Un texte court où l'on défend un avis avec des arguments. | Ein kurzer Text, in dem man eine Meinung mit Argumenten verteidigt. | A short text defending an opinion with arguments.", """
Présenter le sujet et son avis en une ou deux phrases | Thema und Meinung in ein oder zwei Sätzen nennen | State the topic and your opinion in one or two sentences
Donner deux arguments, chacun avec un exemple | Zwei Argumente geben, jedes mit Beispiel | Give two arguments, each with an example
Accepter une objection, puis y répondre | Einen Einwand zugeben und dann beantworten | Accept one objection, then answer it
Finir par une phrase claire | Mit einem klaren Satz schließen | End with a clear sentence
""", "", "À mon avis, chaque élève devrait apprendre à cuisiner à l'école. Tout d'abord, cette compétence est utile toute la vie : celui qui sait préparer un repas simple mange mieux et dépense moins. De plus, cuisiner ensemble crée des liens. Un plat apporté par un camarade fait découvrir une autre culture. Certes, l'horaire est déjà chargé ; cependant, quelques après-midi par an suffiraient. Apprendre à cuisiner, c'est donc apprendre à vivre avec les autres.",
"Faut-il interdire les voitures au centre-ville ? Prenez position en 120 à 150 mots. | Soll man Autos in der Innenstadt verbieten? Nimm in 120 bis 150 Wörtern Stellung. | Should cars be banned from the city centre? Take a stand in 120 to 150 words.")
F('lettre', 1, 0, "La lettre formelle | Der formelle Brief | The formal letter",
"Une lettre polie à une personne que l'on ne connaît pas bien. | Ein höflicher Brief an jemanden, den man nicht gut kennt. | A polite letter to someone you do not know well.", """
Écrire le lieu, la date et l'objet | Ort, Datum und Betreff schreiben | Write the place, date and subject
Commencer par « Madame, Monsieur, » | Mit „Madame, Monsieur,“ beginnen | Start with “Madame, Monsieur,”
Dire dès le début pourquoi on écrit | Gleich am Anfang den Grund nennen | Say at once why you are writing
Employer « vous » et le conditionnel de politesse | „Vous“ und den höflichen Konditional verwenden | Use “vous” and the polite conditional
Terminer par une formule de politesse complète | Mit einer vollständigen Höflichkeitsformel schließen | End with a full closing formula
""", "", "Genève, le 12 mars\nObjet : horaires de la bibliothèque\n\nMadame, Monsieur,\n\nÉlève au Collège, je me permets de vous écrire au sujet des horaires de votre bibliothèque. Celle-ci ferme à dix-huit heures, alors que nos cours se terminent souvent à dix-sept heures. Il nous reste donc peu de temps pour y travailler.\n\nSerait-il possible de prolonger l'ouverture deux soirs par semaine ? Plusieurs élèves n'ont pas d'endroit calme à la maison et vous en seraient reconnaissants.\n\nEn vous remerciant de votre attention, je vous prie d'agréer, Madame, Monsieur, mes salutations distinguées.\n\nLina Weber",
"Écrivez à la direction de votre école pour proposer un club de lecture. | Schreib an die Schulleitung und schlage einen Leseclub vor. | Write to your school's management to propose a reading club.")
F('edito', 1, 0, "L'éditorial | Der Leitartikel | The editorial",
"Un article de journal qui réagit à l'actualité et donne une opinion forte. | Ein Zeitungsartikel, der auf Aktuelles reagiert und eine klare Meinung vertritt. | A newspaper article that reacts to current events with a strong opinion.", """
Trouver un titre court et frappant | Einen kurzen, starken Titel finden | Find a short, striking title
Partir d'un fait précis | Von einer konkreten Tatsache ausgehen | Start from a precise fact
Défendre une seule idée | Nur eine Idee vertreten | Defend a single idea
Utiliser des questions et des phrases courtes | Fragen und kurze Sätze verwenden | Use questions and short sentences
Terminer par une phrase que l'on retient | Mit einem Satz enden, den man sich merkt | End with a memorable sentence
""", "", "Rendez-nous le silence\n\nCe matin, dans le tram, j'ai compté : neuf téléphones sonnaient ou jouaient de la musique. Personne ne protestait. Avons-nous oublié ce qu'est le silence ? On installe des poubelles contre les déchets, mais rien contre le bruit. Pourtant, il fatigue, il énerve, il isole. Il ne s'agit pas d'interdire. Il suffit d'un geste : baisser le son. Le silence n'est pas un vide. C'est un cadeau que l'on fait aux autres.",
"Écrivez un éditorial de 100 à 130 mots sur un problème de votre école. | Schreib einen Leitartikel mit 100 bis 130 Wörtern über ein Problem an deiner Schule. | Write an editorial of 100 to 130 words about a problem at your school.")
F('portrait', 1, 0, "Le portrait | Das Porträt | The portrait",
"Décrire une personne pour faire comprendre son caractère. | Eine Person so beschreiben, dass man ihren Charakter versteht. | Describe a person so that their character becomes clear.", """
Choisir une impression générale | Einen Gesamteindruck wählen | Choose an overall impression
Aller du plus visible au plus petit détail | Vom Auffälligsten zum kleinsten Detail gehen | Move from the most visible to the smallest detail
Montrer le caractère par des gestes, sans l'expliquer | Den Charakter durch Gesten zeigen, nicht erklären | Show character through gestures, without explaining it
Employer l'imparfait et au moins une comparaison | Imparfait und mindestens einen Vergleich verwenden | Use the imparfait and at least one comparison
""", "", "Madame Favre était une petite femme droite comme un crayon. Ses cheveux gris, tirés en arrière, ne laissaient échapper aucune mèche. Elle marchait vite, un trousseau de clés à la main, et l'on entendait son pas avant de voir son visage. Ses yeux clairs semblaient tout compter : les chaises, les retards, les mensonges. Mais quand un élève pleurait, elle s'arrêtait, cherchait longtemps dans sa poche et en sortait un bonbon à la menthe.",
"Faites en 100 mots environ le portrait d'une personne qui vous a marqué. | Beschreibe in etwa 100 Wörtern eine Person, die dich beeindruckt hat. | Describe in about 100 words a person who made an impression on you.")
F('dialogue', 1, 0, "Le dialogue dans un récit | Der Dialog in einer Erzählung | Dialogue in a story",
"Faire parler des personnages dans un texte narratif. | Figuren in einem Erzähltext sprechen lassen. | Make characters speak in a narrative text.", """
Ouvrir par des guillemets, puis un tiret à chaque changement | Mit Anführungszeichen beginnen, dann bei jedem Wechsel ein Gedankenstrich | Open with quotation marks, then a dash at each change of speaker
Varier les verbes : demander, murmurer, répondre | Verben variieren: demander, murmurer, répondre | Vary the verbs: demander, murmurer, répondre
Inverser le sujet : « dit-il », « répondit-elle » | Subjekt umstellen: „dit-il“, „répondit-elle“ | Invert the subject: “dit-il”, “répondit-elle”
Ajouter quelques gestes entre les paroles | Einige Gesten zwischen den Worten einfügen | Add a few gestures between the words
""", "", "« Tu l'as vraiment vu ? demanda Paul en fermant la porte.\n— Comme je te vois, murmura Inès.\n— Et il t'a parlé ? »\nElle hésita, puis posa la clé sur la table.\n« Il m'a seulement donné ceci. »\nPaul recula d'un pas. Il connaissait cette clé.",
"Écrivez un dialogue de 10 répliques entre deux personnages dont l'un cache un secret. | Schreib einen Dialog mit 10 Repliken zwischen zwei Figuren, von denen eine ein Geheimnis hat. | Write a dialogue of 10 lines between two characters, one of whom hides a secret.")
F('imagin', 1, 0, "Le texte d'imagination et le pastiche | Fantasietext und Stilnachahmung | Creative writing and pastiche",
"Inventer un récit, ou imiter le style d'un auteur. | Eine Geschichte erfinden oder den Stil eines Autors nachahmen. | Invent a story, or imitate an author's style.", """
Observer le modèle : personne, temps, longueur des phrases | Das Vorbild beobachten: Person, Zeit, Satzlänge | Observe the model: person, tense, sentence length
Suivre les cinq étapes du récit | Den fünf Schritten der Erzählung folgen | Follow the five stages of the story
Garder les mêmes temps du passé | Bei denselben Vergangenheitszeiten bleiben | Keep to the same past tenses
Préparer une chute | Eine Pointe vorbereiten | Prepare a twist at the end
""", "", "3 novembre. — Quelle soirée paisible ! J'ai lu près du feu, dans ce vieux fauteuil que j'aime.\n\n5 novembre. — J'ai mal dormi. Le fauteuil, ce matin, n'était plus à sa place. J'ai dû le pousser sans m'en souvenir.\n\n6 novembre. — Je l'ai attaché au radiateur avec une corde. Je me sens ridicule.\n\n7 novembre. — La corde est intacte. Le fauteuil est devant mon lit.",
"À la manière du « Horla », écrivez quatre jours d'un journal où une chose étrange arrive. | Schreib im Stil von „Le Horla“ vier Tagebucheinträge, in denen etwas Seltsames geschieht. | In the style of “Le Horla”, write four diary entries in which something strange happens.")
F('poeme', 1, 0, "Écrire un poème | Ein Gedicht schreiben | Writing a poem",
"Dire un sentiment par des images et des sons. | Ein Gefühl durch Bilder und Klänge ausdrücken. | Express a feeling through images and sounds.", """
Choisir un sentiment et un objet qui le représente | Ein Gefühl und einen passenden Gegenstand wählen | Choose a feeling and an object that represents it
Compter les syllabes, par exemple huit par vers | Silben zählen, zum Beispiel acht pro Vers | Count syllables, for example eight per line
Placer une anaphore ou un refrain | Eine Anapher oder einen Kehrreim einbauen | Include an anaphora or a refrain
Lire à voix haute et corriger le rythme | Laut lesen und den Rhythmus verbessern | Read aloud and correct the rhythm
""", "", "Je viens d'un pays de fenêtres\nOù la neige apprenait mon nom.\nIci le lac, sans me connaître,\nM'a prêté sa longue chanson.",
"Écrivez deux quatrains sur une ville, d'ici ou d'ailleurs. | Schreib zwei Vierzeiler über eine Stadt, von hier oder anderswo. | Write two quatrains about a city, here or elsewhere.")
F('expose', 1, 1, "L'exposé oral | Das mündliche Referat | The oral presentation",
"Présenter un sujet, un auteur ou une œuvre devant la classe. | Ein Thema, einen Autor oder ein Werk vor der Klasse vorstellen. | Present a topic, an author or a work to the class.", """
Annoncer le sujet et le plan | Thema und Gliederung nennen | Announce the topic and the plan
Écrire des mots-clés, pas des phrases à lire | Stichwörter notieren, keine Sätze zum Ablesen | Write key words, not sentences to read out
Citer ses sources | Quellen nennen | Cite your sources
Parler lentement et faire des pauses | Langsam sprechen und Pausen machen | Speak slowly and pause
S'entraîner à voix haute avec une montre | Laut mit einer Uhr üben | Practise aloud with a watch
Finir par une ouverture et proposer des questions | Mit einem Ausblick enden und Fragen anbieten | End with an outlook and invite questions
""", "", "Bonjour à toutes et à tous. Je vais vous présenter Louise Labé, une poétesse lyonnaise du XVIe siècle. Mon exposé comporte trois parties : je parlerai d'abord de sa vie, puis de ses sonnets, et enfin d'un poème que je lirai à voix haute.\n\nCommençons par sa vie. [...]\n\nPour conclure, Louise Labé a donné une voix aux femmes dans la poésie amoureuse. Je vous remercie de votre attention. Avez-vous des questions ?",
"Préparez un exposé de cinq minutes sur un auteur du Moyen Âge ou du XVIe siècle. Notez votre plan ici. | Bereite ein fünfminütiges Referat über einen Autor des Mittelalters oder des 16. Jahrhunderts vor. Notiere hier deine Gliederung. | Prepare a five-minute presentation on an author from the Middle Ages or the 16th century. Note your plan here.")
F('explic', 2, 0, "L'explication de texte | Die Texterklärung | Close reading",
"Étudier un extrait dans l'ordre, pour montrer comment le sens est créé. | Einen Auszug der Reihe nach untersuchen und zeigen, wie der Sinn entsteht. | Study an extract in order to show how meaning is created.", """
Situer l'extrait : auteur, œuvre, moment | Den Auszug einordnen: Autor, Werk, Stelle | Place the extract: author, work, moment
Dire le thème et la problématique | Thema und Leitfrage nennen | State the theme and the guiding question
Découper le texte en mouvements | Den Text in Abschnitte gliedern | Divide the text into movements
Pour chaque mouvement : citation, procédé, effet | Für jeden Abschnitt: Zitat, Stilmittel, Wirkung | For each movement: quotation, device, effect
Conclure en répondant à la problématique | Mit der Antwort auf die Leitfrage schließen | Conclude by answering the guiding question
""", "", "Dans cet extrait de « Phèdre » (1677), l'héroïne de Racine avoue son amour pour Hippolyte. Comment le texte fait-il de cet aveu un moment tragique ? On distingue deux mouvements : le choc de la rencontre (vers 1), puis la perte de soi (vers 2 à 4).\n\nLe premier vers juxtapose trois verbes brefs, « Je le vis, je rougis, je pâlis ». Ce rythme rapide traduit un coup de foudre que rien ne peut arrêter. [...]\n\nL'aveu est donc tragique, car Phèdre décrit sa passion comme une force qui la détruit.",
"Choisissez un texte de votre année et rédigez l'introduction et un paragraphe. | Wähle einen Text deines Jahres und schreib Einleitung und einen Absatz. | Choose a text from your year and write the introduction and one paragraph.")
F('comment', 2, 0, "Le commentaire composé | Der gegliederte Kommentar | The structured commentary",
"Étudier un texte par thèmes, et non ligne par ligne. | Einen Text nach Themen untersuchen, nicht Zeile für Zeile. | Study a text by themes, not line by line.", """
Relever les procédés et les classer par idées | Stilmittel sammeln und nach Ideen ordnen | Collect the devices and sort them by idea
Construire deux ou trois axes, du plus simple au plus profond | Zwei oder drei Schwerpunkte bilden, vom Einfachen zum Tieferen | Build two or three main points, from simple to deeper
Dans chaque axe : deux ou trois paragraphes | In jedem Schwerpunkt zwei oder drei Absätze | In each point: two or three paragraphs
Citer le texte dans chaque paragraphe | In jedem Absatz den Text zitieren | Quote the text in every paragraph
Ne jamais raconter seulement l'histoire | Nie nur die Handlung nacherzählen | Never just retell the story
""", "", "Texte : « Le Corbeau et le Renard »\n\nProblématique : comment La Fontaine transforme-t-il une petite scène en leçon sur la parole ?\n\nI. Un récit vif et plaisant\n   1. Une scène de théâtre\n   2. Deux personnages opposés\n\nII. Le pouvoir de la flatterie\n   1. Les compliments exagérés du Renard\n   2. L'aveuglement du Corbeau\n\nIII. Une leçon à double sens\n   1. La morale dite par le trompeur lui-même\n   2. Un avertissement au lecteur",
"Faites le plan d'un commentaire composé sur le portrait de Giton. | Mach die Gliederung für einen Kommentar zum Porträt von Giton. | Make the plan of a structured commentary on the portrait of Giton.")
F('dissgen', 2, 0, "La dissertation, étape par étape | Die Dissertation Schritt für Schritt | The essay, step by step",
"Répondre à une question de manière organisée, avec des arguments et des exemples. | Eine Frage geordnet beantworten, mit Argumenten und Beispielen. | Answer a question in an organised way, with arguments and examples.", """
Définir les mots du sujet | Die Schlüsselwörter definieren | Define the key words
Chercher des idées pour et contre | Ideen dafür und dagegen suchen | Look for ideas for and against
Formuler la problématique | Die Leitfrage formulieren | Formulate the guiding question
Choisir un plan : dialectique ou analytique | Gliederung wählen: dialektisch oder analytisch | Choose a plan: dialectical or analytical
Trouver un exemple littéraire par partie | Pro Teil ein literarisches Beispiel finden | Find one literary example per part
Rédiger l'introduction et la conclusion au brouillon | Einleitung und Schluss vorschreiben | Draft the introduction and conclusion
Relire deux fois : idées, puis langue | Zweimal prüfen: erst Ideen, dann Sprache | Check twice: ideas, then language
""", "", "Sujet : Faut-il toujours dire la vérité ?\n\nI. La vérité est nécessaire à la confiance\n   Exemple : la vie en société, la justice\n\nII. Mais elle peut blesser ou servir à nuire\n   Exemple : « Le Misanthrope » de Molière, où Alceste veut toujours dire ce qu'il pense et se brouille avec tous\n\nIII. Il faut choisir le moment et la manière\n   Exemple : la fable, qui dit la vérité avec le sourire",
"Faites le plan détaillé du sujet : « La solitude est-elle toujours un malheur ? » | Mach eine genaue Gliederung zum Thema: „Ist Einsamkeit immer ein Unglück?“ | Make a detailed plan on the topic: “Is solitude always a misfortune?”")
F('cr', 2, 0, "Le compte rendu de lecture | Der Lesebericht | The book report",
"Présenter un livre lu et donner un avis justifié. | Ein gelesenes Buch vorstellen und eine begründete Meinung geben. | Present a book you have read and give a reasoned opinion.", """
Donner le titre, l'auteur, la date et le genre | Titel, Autor, Jahr und Gattung nennen | Give the title, author, date and genre
Résumer l'histoire sans raconter la fin | Handlung zusammenfassen, ohne das Ende zu verraten | Summarise the story without giving away the ending
Présenter deux thèmes importants | Zwei wichtige Themen vorstellen | Present two important themes
Citer un court passage | Eine kurze Stelle zitieren | Quote a short passage
Donner son avis avec des raisons | Eigene Meinung begründen | Give your opinion with reasons
""", "", "« Le Cid », tragi-comédie de Pierre Corneille, date de 1637. Rodrigue et Chimène s'aiment, mais une dispute entre leurs pères oblige le jeune homme à choisir entre son amour et son honneur.\n\nDeux thèmes dominent : le devoir familial et la naissance d'un héros. Le célèbre monologue où Rodrigue se dit « percé jusques au fond du cœur » montre toute sa souffrance.\n\nLa langue demande un effort. Cependant, le conflit reste actuel : qui n'a jamais dû choisir entre sa famille et ses sentiments ?",
"Rédigez le compte rendu d'un livre lu cette année, en 150 à 200 mots. | Schreib einen Bericht über ein Buch dieses Jahres, 150 bis 200 Wörter. | Write a report on a book read this year, in 150 to 200 words.")
F('debat', 2, 1, "Le débat | Die Debatte | The debate",
"Défendre un avis à l'oral et répondre aux autres avec respect. | Eine Meinung mündlich vertreten und anderen respektvoll antworten. | Defend an opinion orally and respond to others with respect.", """
Préparer trois arguments et leurs exemples | Drei Argumente mit Beispielen vorbereiten | Prepare three arguments with examples
Prévoir les objections | Einwände voraussehen | Anticipate objections
Écouter, puis reformuler : « Si je comprends bien... » | Zuhören, dann umformulieren: „Si je comprends bien...“ | Listen, then rephrase: “Si je comprends bien...”
Répondre à l'idée, jamais à la personne | Auf die Idee antworten, nie auf die Person | Respond to the idea, never to the person
Reconnaître un bon argument | Ein gutes Argument anerkennen | Acknowledge a good argument
""", "", "— Si je comprends bien, vous pensez que les notes découragent les élèves. Je vois les choses autrement : une note claire peut aussi montrer un progrès.\n— Je vous l'accorde. Cependant, un commentaire précis ne serait-il pas plus utile ?\n— C'est un bon argument. On pourrait donc garder les deux.",
"Préparez le débat « Faut-il supprimer les notes ? » : trois arguments pour, trois contre. | Bereite die Debatte „Soll man Noten abschaffen?“ vor: drei Argumente dafür, drei dagegen. | Prepare the debate “Should grades be abolished?”: three arguments for, three against.")
F('jeu', 2, 1, "Lire et jouer une scène | Eine Szene lesen und spielen | Reading and acting a scene",
"Faire vivre un texte par la voix et le corps. | Einen Text mit Stimme und Körper lebendig machen. | Bring a text to life with voice and body.", """
Comprendre ce que veut le personnage | Verstehen, was die Figur will | Understand what the character wants
Marquer les pauses et les mots importants | Pausen und wichtige Wörter markieren | Mark the pauses and important words
Respecter les syllabes du vers, y compris les e | Die Silben des Verses beachten, auch die e | Respect the syllables of the line, including the e's
Choisir un ton et un geste par réplique | Pro Replik einen Ton und eine Geste wählen | Choose a tone and a gesture for each line
Regarder son partenaire ou le public | Partner oder Publikum anschauen | Look at your partner or the audience
""", "", "Je le vis, / je rougis, / je pâlis à sa vue ; //\nUn trouble s'éleva / dans mon âme éperdue ; //\n\nNotes de jeu : voix basse, presque honteuse. Pause après chaque verbe du premier vers. Le regard fuit la nourrice, puis revient sur elle.",
"Choisissez le monologue de Rodrigue ou d'Harpagon. Notez les pauses, le ton et les gestes, puis lisez à voix haute. | Wähle den Monolog von Rodrigue oder Harpagon. Notiere Pausen, Ton und Gesten und lies dann laut. | Choose Rodrigue's or Harpagon's monologue. Note pauses, tone and gestures, then read aloud.")
# Lektürevorschläge: Jahr | Titel | Autor | fr | de | en
_L = R("""
1 | Yvain ou le Chevalier au lion | Chrétien de Troyes | roman du Moyen Âge, à lire en français moderne | Ritterroman, in modernem Französisch lesen | medieval romance, read in modern French
1 | Gargantua (extraits) | François Rabelais | récit comique du XVIe siècle | komische Erzählung, 16. Jahrhundert | comic tale, 16th century
1 | Le Horla | Guy de Maupassant | nouvelle fantastique, courte | kurze fantastische Novelle | short fantastic tale
1 | La Vénus d'Ille | Prosper Mérimée | nouvelle fantastique | fantastische Novelle | fantastic tale
1 | La Grande Peur dans la montagne | Charles Ferdinand Ramuz | roman suisse du XXe siècle | Schweizer Roman, 20. Jahrhundert | Swiss novel, 20th century
2 | Le Cid | Pierre Corneille | tragi-comédie | Tragikomödie | tragicomedy
2 | L'Avare ou Le Tartuffe | Molière | comédie | Komödie | comedy
2 | Phèdre | Jean Racine | tragédie | Tragödie | tragedy
2 | Des cannibales (Essais) | Michel de Montaigne | essai sur les autres peuples | Essay über andere Völker | essay on other peoples
2 | Rhinocéros | Eugène Ionesco | théâtre du XXe siècle | Theater, 20. Jahrhundert | 20th-century theatre
""")
LIVRES = [dict(y=int(x[0]), t=x[1], a=x[2], n=[x[3], e(x[4], x[5])]) for x in _L]
