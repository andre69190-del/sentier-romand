# Begriff | Bereich | Jahr | Definition fr | Definition de
def R(s): return [[c.strip() for c in l.split('|')] for l in s.strip().split('\n')]
NOTIONS = R("""
le narrateur | Récit | 1 | la voix qui raconte l'histoire ; ce n'est pas l'auteur | die Stimme, die erzählt; nicht dasselbe wie der Autor
la focalisation interne | Récit | 1 | on perçoit l'histoire à travers un seul personnage | man erlebt die Geschichte aus der Sicht einer Figur
la focalisation externe | Récit | 1 | le narrateur montre seulement ce que l'on voit et entend | der Erzähler zeigt nur, was man sieht und hört
la focalisation zéro | Récit | 1 | le narrateur sait tout, même les pensées de tous | der Erzähler weiß alles, auch alle Gedanken
l'analepse | Récit | 1 | un retour en arrière dans le récit | eine Rückblende
la prolepse | Récit | 1 | une annonce de ce qui arrivera plus tard | eine Vorausdeutung
l'incipit | Récit | 1 | le début d'un roman | der Anfang eines Romans
le monologue intérieur | Récit | 1 | les pensées d'un personnage, telles qu'elles lui viennent | die Gedanken einer Figur, wie sie ihr kommen
la mise en abyme | Récit | 3 | une œuvre qui contient une œuvre semblable à elle-même | ein Werk im Werk
le vers | Poésie | 1 | une ligne d'un poème | eine Gedichtzeile
la strophe | Poésie | 1 | un groupe de vers | eine Gruppe von Versen
l'alexandrin | Poésie | 1 | un vers de douze syllabes | ein Vers mit zwölf Silben
le sonnet | Poésie | 1 | un poème de quatorze vers : deux quatrains et deux tercets | ein Gedicht mit 14 Versen: zwei Vierzeiler, zwei Dreizeiler
l'enjambement | Poésie | 1 | la phrase continue au vers suivant | der Satz läuft in den nächsten Vers weiter
l'allitération | Poésie | 1 | la répétition d'un même son de consonne | Wiederholung eines Konsonantenlauts
l'assonance | Poésie | 1 | la répétition d'un même son de voyelle | Wiederholung eines Vokallauts
le vers libre | Poésie | 4 | un vers sans mètre régulier ni rime obligatoire | ein Vers ohne festes Maß und ohne Reimzwang
l'acte | Théâtre | 2 | une grande partie d'une pièce | ein großer Teil eines Stücks
l'exposition | Théâtre | 2 | le début de la pièce, qui présente la situation et les personnages | der Anfang, der Lage und Figuren vorstellt
la tirade | Théâtre | 2 | une longue réplique | eine lange Rede einer Figur
l'aparté | Théâtre | 2 | des mots que seul le public est censé entendre | Worte, die nur das Publikum hören soll
le quiproquo | Théâtre | 2 | une erreur : on prend une personne ou une chose pour une autre | eine Verwechslung
le coup de théâtre | Théâtre | 2 | un événement inattendu qui change la situation | ein überraschendes Ereignis, das alles ändert
la stichomythie | Théâtre | 2 | un échange rapide de répliques très courtes | schneller Wechsel sehr kurzer Repliken
la tragédie | Théâtre | 2 | une pièce où des personnages nobles affrontent un destin malheureux | ein Stück, in dem edle Figuren einem schlimmen Schicksal gegenüberstehen
la comédie | Théâtre | 2 | une pièce qui fait rire des défauts humains et finit souvent bien | ein Stück, das über menschliche Fehler lachen lässt und oft gut endet
la bienséance | Théâtre | 2 | la règle classique : ne pas choquer le public | klassische Regel: das Publikum nicht schockieren
la catharsis | Théâtre | 2 | la purification des passions par la crainte et la pitié | Reinigung der Leidenschaften durch Furcht und Mitleid
la thèse | Argumentation | 1 | l'idée défendue par l'auteur | die These, die der Autor verteidigt
la concession | Argumentation | 1 | on accepte une partie de l'avis contraire avant de s'y opposer | man räumt etwas ein, bevor man widerspricht
la réfutation | Argumentation | 1 | on montre que l'argument adverse est faux | man widerlegt das Gegenargument
la problématique | Argumentation | 2 | la question centrale à laquelle le devoir répond | die Leitfrage, die die Arbeit beantwortet
le plan dialectique | Argumentation | 2 | thèse, antithèse, synthèse | These, Gegenthese, Synthese
l'essai | Argumentation | 2 | un texte où l'auteur réfléchit librement à un sujet | ein Text, in dem der Autor frei über ein Thema nachdenkt
la dénotation | Langue | 1 | le sens premier d'un mot, celui du dictionnaire | die Grundbedeutung eines Wortes
la connotation | Langue | 1 | le sens que l'on associe à un mot | was man mit einem Wort verbindet
la polysémie | Langue | 2 | le fait d'avoir plusieurs sens | Mehrdeutigkeit eines Wortes
la modalisation | Langue | 3 | les mots qui montrent si l'auteur est sûr ou doute | Wörter, die Sicherheit oder Zweifel des Autors zeigen
""")
# Satz (eigene Beispiele) | Figur | Jahr | Warum fr | Warum de
FIGURES = R("""
Ses yeux brillent comme deux étoiles. | la comparaison | 1 | Il y a un mot de comparaison : « comme ». | Es gibt ein Vergleichswort: „comme“.
Cet homme est un lion. | la métaphore | 1 | On compare sans « comme ». | Vergleich ohne „comme“.
Le vent chante et la montagne écoute. | la personnification | 1 | Une chose agit comme une personne. | Eine Sache handelt wie ein Mensch.
Je t'ai attendu mille ans devant la gare ! | l'hyperbole | 1 | C'est une forte exagération. | Starke Übertreibung.
Ce devoir n'est pas mauvais du tout. (= Il est très bon.) | la litote | 1 | On dit moins pour faire comprendre plus. | Man sagt weniger, um mehr zu meinen.
Il nous a quittés l'hiver dernier. (= Il est mort.) | l'euphémisme | 1 | On adoucit une réalité pénible. | Man mildert etwas Schweres ab.
Partir, c'est vivre. Partir, c'est choisir. Partir, c'est grandir. | l'anaphore | 1 | Le même mot revient au début. | Dasselbe Wort steht immer am Anfang.
Le riche mange, le pauvre jeûne. | l'antithèse | 1 | Deux idées opposées se font face. | Zwei gegensätzliche Ideen stehen sich gegenüber.
Un silence assourdissant remplit la salle. | l'oxymore | 1 | Deux mots contraires sont réunis. | Zwei Gegensätze stehen direkt zusammen.
Il boit un verre avec ses amis. | la métonymie | 2 | Le contenant (verre) remplace le contenu. | Das Gefäß steht für den Inhalt.
Une voile apparaît à l'horizon. (= un bateau) | la synecdoque | 2 | La partie désigne le tout. | Ein Teil steht für das Ganze.
La cité de Calvin attire des chercheurs du monde entier. | la périphrase | 2 | Plusieurs mots remplacent « Genève ». | Mehrere Wörter ersetzen „Genf“.
Il marche, il court, il vole vers elle. | la gradation | 2 | Les mots sont de plus en plus forts. | Die Wörter werden immer stärker.
Il faut manger pour vivre et non vivre pour manger. | le chiasme | 2 | Les termes se croisent : A-B, B-A. | Die Begriffe kreuzen sich: A-B, B-A.
La Mort, une femme en noir, frappa trois fois à la porte. | l'allégorie | 2 | Une idée abstraite prend une forme concrète. | Eine abstrakte Idee bekommt eine Gestalt.
« Quel temps magnifique ! », dit-il sous une pluie glaciale. | l'ironie | 2 | Il dit le contraire de ce qu'il pense. | Er sagt das Gegenteil von dem, was er denkt.
Plus on possède, moins on est libre. | le paradoxe | 3 | L'idée surprend et contredit l'opinion commune. | Die Idee überrascht und widerspricht der üblichen Meinung.
Son sourire était une fleur fragile. | la métaphore | 1 | Il n'y a pas de mot de comparaison. | Es gibt kein Vergleichswort.
La ville dort encore sous la neige. | la personnification | 1 | La ville agit comme un être vivant. | Die Stadt verhält sich wie ein Lebewesen.
Cette obscure clarté tombe sur le lac. | l'oxymore | 1 | « Obscure » et « clarté » s'opposent. | „Obscure“ und „clarté“ sind Gegensätze.
""")
# id | Epoche | Zeitraum | Jahr | Idee fr | Idee de | Autoren und Werke
EPOQUES = R("""
ma | Le Moyen Âge | Ve-XVe siècle | 1 | l'honneur du chevalier, l'amour courtois, la foi | Ritterehre, höfische Liebe, Glaube | Chrétien de Troyes, « Yvain ou le Chevalier au lion »
hu | L'humanisme et la Renaissance | XVIe siècle | 1 | l'homme au centre, le retour à l'Antiquité | der Mensch im Mittelpunkt, Rückkehr zur Antike | Montaigne, « Essais » ; Rabelais, « Gargantua »
pl | La Pléiade | milieu du XVIe siècle | 1 | enrichir la langue française par la poésie | die französische Sprache durch Dichtung bereichern | Ronsard, « Les Amours » ; Du Bellay, « Les Regrets »
ba | Le baroque | fin du XVIe-début du XVIIe siècle | 2 | l'instabilité, l'illusion, le mouvement | Unbeständigkeit, Täuschung, Bewegung | Corneille, « L'Illusion comique »
cl | Le classicisme | seconde moitié du XVIIe siècle | 2 | l'ordre, la raison, les règles, plaire et instruire | Ordnung, Vernunft, Regeln, gefallen und belehren | Racine, « Phèdre » ; Molière, « Tartuffe »
lu | Les Lumières | XVIIIe siècle | 3 | la raison, la liberté, la critique des abus | Vernunft, Freiheit, Kritik an Missständen | Voltaire, « Candide » ; Rousseau, « Du contrat social »
ro | Le romantisme | première moitié du XIXe siècle | 3 | le moi, la nature, la passion | das Ich, die Natur, die Leidenschaft | Hugo, « Les Contemplations » ; Lamartine, « Méditations poétiques »
re | Le réalisme | milieu du XIXe siècle | 3 | montrer la société telle qu'elle est | die Gesellschaft zeigen, wie sie ist | Balzac, « Le Père Goriot » ; Flaubert, « Madame Bovary »
na | Le naturalisme | fin du XIXe siècle | 3 | étudier l'homme comme un savant : milieu et hérédité | den Menschen wie ein Forscher untersuchen: Umfeld und Vererbung | Zola, « Germinal »
sy | Le symbolisme | fin du XIXe siècle | 4 | suggérer plutôt que décrire, chercher un sens caché | andeuten statt beschreiben, einen verborgenen Sinn suchen | Mallarmé, « L'Après-midi d'un faune »
su | Le surréalisme | à partir de 1924 | 4 | le rêve, l'inconscient, l'écriture automatique | Traum, Unbewusstes, automatisches Schreiben | Breton, « Nadja » ; Éluard, « Capitale de la douleur »
en | La littérature engagée | milieu du XXe siècle | 4 | l'écrivain prend position dans son époque | der Schriftsteller bezieht in seiner Zeit Stellung | Sartre, « Les Mains sales »
ab | Le théâtre de l'absurde | années 1950 | 4 | un monde sans sens, un langage qui échoue | eine Welt ohne Sinn, eine Sprache, die versagt | Beckett, « En attendant Godot » ; Ionesco, « Rhinocéros »
nr | Le nouveau roman | années 1950-1960 | 4 | refuser l'intrigue et le personnage traditionnels | traditionelle Handlung und Figuren ablehnen | Robbe-Grillet, « La Jalousie » ; Butor, « La Modification »
""")
# Westschweizer Autoren (Genfer Programm: in Jahr 3 und 4 mindestens ein Autor aus der Romandie)
ROMANDS = R("""
Jean-Jacques Rousseau | 1712-1778 | « Les Confessions » | philosophe et écrivain né à Genève | in Genf geborener Philosoph und Schriftsteller
Rodolphe Töpffer | 1799-1846 | « Histoire de M. Jabot » | Genevois, pionnier de la bande dessinée | Genfer, Pionier des Comics
Charles Ferdinand Ramuz | 1878-1947 | « La Grande Peur dans la montagne » | romancier vaudois de la montagne et du destin | Waadtländer Romanautor über Berge und Schicksal
Blaise Cendrars | 1887-1961 | « La Prose du Transsibérien » | poète voyageur né à La Chaux-de-Fonds | reisender Dichter aus La Chaux-de-Fonds
Alice Rivaz | 1901-1998 | « La Paix des ruches » | elle a écrit sur le travail et la vie des femmes | schrieb über Arbeit und Leben der Frauen
Nicolas Bouvier | 1929-1998 | « L'Usage du monde » | écrivain voyageur genevois | Genfer Reiseschriftsteller
""")
TEXTES = []
def X(id, y, auteur, titre, date, vers, ctx, ctx_de, txt, gloss, q, an, modele, oral):
    TEXTES.append(dict(id=id, y=y, auteur=auteur, titre=titre, date=date, vers=vers, ctx=[ctx, ctx_de], txt=txt.strip(), gloss=R(gloss),
        q=[dict(q=c[0], a=c[1], o=[x.strip() for x in c[2].split(' ; ')], de=c[3]) for c in R(q)],
        an=[dict(c=c[0], p=c[1], a=c[2], o=[x.strip() for x in c[3].split(' ; ')], de=c[4]) for c in R(an)], modele=modele, oral=R(oral)))
X('bellay', 1, 'Joachim du Bellay', 'Les Regrets, sonnet XXXI (deux quatrains)', '1558', 1,
"Du Bellay vit à Rome, loin de sa région, l'Anjou. Il a le mal du pays.", "Du Bellay lebt in Rom, weit weg von seiner Heimat Anjou. Er hat Heimweh.", """
Heureux qui, comme Ulysse, a fait un beau voyage,
Ou comme cestui-là qui conquit la toison,
Et puis est retourné, plein d'usage et raison,
Vivre entre ses parents le reste de son âge !

Quand reverrai-je, hélas, de mon petit village
Fumer la cheminée, et en quelle saison
Reverrai-je le clos de ma pauvre maison,
Qui m'est une province, et beaucoup davantage ?
""", """
cestui-là | jener | celui-là (forme ancienne)
la toison | das (Goldene) Vlies | la peau de mouton en or conquise par Jason
usage | Erfahrung | ici : l'expérience
âge | Leben | ici : la vie
le clos | der eingezäunte Garten | un terrain fermé
""", """
Quel sentiment domine ? | la nostalgie du pays | la colère contre Rome ; la joie de voyager | Er sehnt sich nach seiner Heimat.
À qui le poète compare-t-il l'homme heureux ? | à Ulysse et à Jason | à un roi ; à ses parents | „Cestui-là qui conquit la toison“ ist Jason.
Que représente la « pauvre maison » pour lui ? | plus qu'une province entière | une honte ; un mauvais souvenir | „Qui m'est une province, et beaucoup davantage“.
Combien de syllabes a chaque vers ? | douze | huit ; dix | Es sind Alexandriner.
""", """
« Quand reverrai-je, hélas » | la question et l'interjection | Elles traduisent l'impatience et la douleur. | Elles rendent le texte comique. ; Elles donnent un ordre au lecteur. | Frage und Ausruf drücken Ungeduld und Schmerz aus.
« mon petit village », « ma pauvre maison » | des adjectifs modestes et des possessifs | Ils montrent la tendresse du poète pour un lieu simple. | Ils montrent le mépris du poète. ; Ils prouvent que le poète est riche. | Zeigt Zärtlichkeit für einen einfachen Ort.
""", "Dans le second quatrain, du Bellay exprime son mal du pays. Il pose une question introduite par « Quand reverrai-je, hélas », où l'interjection traduit sa douleur. De plus, les possessifs et les adjectifs modestes, comme « mon petit village », montrent sa tendresse pour un lieu simple. Ainsi, le poète oppose à la grandeur de Rome la valeur intime de sa maison.",
"""
Pourquoi le poète évoque-t-il Ulysse ? | Ulysse est rentré chez lui après un long voyage. Le poète, lui, ne sait pas quand il rentrera : la comparaison souligne sa tristesse.
En quoi ce texte appartient-il à la Renaissance ? | Il s'inspire de l'Antiquité (Ulysse, Jason), il emploie la forme du sonnet et il parle de l'individu.
""")
X('parure', 1, 'Guy de Maupassant', "La Parure (début de la nouvelle)", '1884', 0,
"Mathilde Loisel rêve d'une vie élégante. Voici les premières lignes de la nouvelle.", "Mathilde Loisel träumt von einem eleganten Leben. Das sind die ersten Zeilen der Novelle.", """
C'était une de ces jolies et charmantes filles, nées, comme par une erreur du destin, dans une famille d'employés. Elle n'avait pas de dot, pas d'espérances, aucun moyen d'être connue, comprise, aimée, épousée par un homme riche et distingué ; et elle se laissa marier avec un petit commis du ministère de l'Instruction publique.
""", """
le destin | das Schicksal | ce qui semble décidé d'avance
la dot | die Mitgift | l'argent que la famille donnait à la mariée
distingué | vornehm | élégant et bien élevé
le commis | der kleine Angestellte | un petit employé
""", """
Quel est le milieu social de la jeune femme ? | une famille modeste d'employés | la haute noblesse ; une famille de paysans | „Dans une famille d'employés“.
Pourquoi n'épouse-t-elle pas un homme riche ? | Elle n'a pas de dot. | Elle refuse l'amour. ; Elle est déjà mariée. | Ohne Mitgift hat sie keine Aussicht.
Que montre « elle se laissa marier » ? | Elle subit son mariage. | Elle a choisi librement. ; Elle est très amoureuse. | Sie lässt es passiv geschehen.
Quel point de vue domine au début ? | celui d'un narrateur qui sait tout | celui du mari ; celui d'un enfant | Der Erzähler kennt ihre Lage und ihre Hoffnungen.
""", """
« connue, comprise, aimée, épousée » | l'accumulation | Elle montre tous les désirs de la jeune femme. | Elle décrit son travail. ; Elle fait rire du mari. | Die Aufzählung zeigt alle ihre Wünsche.
« pas de dot, pas d'espérances, aucun moyen » | les négations répétées | Elles insistent sur ce qui lui manque. | Elles prouvent qu'elle est heureuse. ; Elles annoncent un voyage. | Die Verneinungen betonen den Mangel.
""", "Dès l'incipit, Maupassant présente une femme insatisfaite. Les négations répétées, « pas de dot, pas d'espérances, aucun moyen », insistent sur ce qui lui manque. L'accumulation « connue, comprise, aimée, épousée » fait entendre tous ses désirs. Enfin, l'expression « elle se laissa marier » suggère qu'elle subit sa vie. Le lecteur devine ainsi que cette frustration causera son malheur.",
"""
Comment Maupassant présente-t-il la condition sociale du personnage ? | Il souligne le contraste entre sa beauté et son milieu modeste, avec l'expression « comme par une erreur du destin ».
Quel rôle joue cet incipit ? | Il présente le personnage, son milieu et sa frustration, qui sera la cause de l'intrigue.
""")
X('corbeau', 2, 'Jean de La Fontaine', "Fables, « Le Corbeau et le Renard »", '1668', 1,
"La Fontaine écrit au siècle classique. Ses fables veulent plaire et instruire.", "La Fontaine schreibt in der Klassik. Seine Fabeln sollen gefallen und belehren.", """
Maître Corbeau, sur un arbre perché,
Tenait en son bec un fromage.
Maître Renard, par l'odeur alléché,
Lui tint à peu près ce langage :
« Hé ! bonjour, Monsieur du Corbeau.
Que vous êtes joli ! que vous me semblez beau !
Sans mentir, si votre ramage
Se rapporte à votre plumage,
Vous êtes le Phénix des hôtes de ces bois. »
À ces mots le Corbeau ne se sent pas de joie ;
Et pour montrer sa belle voix,
Il ouvre un large bec, laisse tomber sa proie.
Le Renard s'en saisit, et dit : « Mon bon Monsieur,
Apprenez que tout flatteur
Vit aux dépens de celui qui l'écoute :
Cette leçon vaut bien un fromage, sans doute. »
Le Corbeau, honteux et confus,
Jura, mais un peu tard, qu'on ne l'y prendrait plus.
""", """
alléché | angelockt | attiré par une bonne odeur
le ramage | der Vogelgesang | le chant des oiseaux
le plumage | das Gefieder | les plumes d'un oiseau
le Phénix | der Phönix | un oiseau légendaire et unique
la proie | die Beute | ce qu'un animal a pris pour le manger
aux dépens de | auf Kosten von | en profitant de quelqu'un
""", """
Par quel moyen le Renard obtient-il le fromage ? | par la flatterie | par la force ; par un échange | Er schmeichelt dem Raben.
Quel défaut du Corbeau est critiqué ? | la vanité | l'avarice ; la paresse | Der Rabe ist eitel.
Qui énonce la morale ? | le Renard | le Corbeau ; un juge | Der Fuchs sagt sie selbst.
Que promet le Corbeau à la fin ? | de ne plus se laisser tromper | de se venger ; de chanter mieux | „Qu'on ne l'y prendrait plus“.
""", """
« Monsieur du Corbeau » | le titre de noblesse et la particule « du » | Ils flattent le Corbeau comme un noble. | Ils montrent la peur du Renard. ; Ils prouvent que le Corbeau est roi. | Die adlige Anrede schmeichelt dem Raben.
« Vous êtes le Phénix des hôtes de ces bois » | la métaphore hyperbolique | Elle exagère les qualités du Corbeau pour le tromper. | Elle décrit la forêt avec précision. ; Elle annonce la mort du Corbeau. | Die Übertreibung soll den Raben täuschen.
""", "Dans cette fable, La Fontaine montre le pouvoir de la flatterie. Le Renard s'adresse au Corbeau comme à un noble, « Monsieur du Corbeau », puis il emploie une métaphore hyperbolique, « le Phénix des hôtes de ces bois ». Ces compliments excessifs aveuglent le Corbeau, qui ouvre le bec. Le récit amuse donc le lecteur, tandis que la morale l'instruit.",
"""
En quoi cette fable répond-elle à l'idéal classique ? | Elle plaît par un récit vif et drôle, et elle instruit par une morale claire.
Pourquoi utiliser des animaux ? | Les animaux représentent des types humains. L'auteur peut critiquer la société de manière plaisante et prudente.
""")
X('avare', 2, 'Molière', "L'Avare, acte IV, scène 7 (extrait)", '1668', 0,
"Harpagon découvre qu'on lui a volé sa cassette pleine d'argent. Il est seul en scène.", "Harpagon entdeckt, dass seine Geldkassette gestohlen wurde. Er ist allein auf der Bühne.", """
Au voleur ! au voleur ! à l'assassin ! au meurtrier ! Justice, juste Ciel ! Je suis perdu, je suis assassiné, on m'a coupé la gorge, on m'a dérobé mon argent. Qui peut-ce être ? Qu'est-il devenu ? Où est-il ? Où se cache-t-il ? Que ferai-je pour le trouver ? Où courir ? Où ne pas courir ?
""", """
dérober | stehlen | voler
la gorge | die Kehle | l'avant du cou
le meurtrier | der Mörder | celui qui a tué quelqu'un
juste Ciel | gerechter Himmel | un appel à Dieu
""", """
Quelle est la situation ? | Harpagon a perdu son argent. | Harpagon est vraiment blessé. ; Harpagon cherche son fils. | Er übertreibt, er ist nicht verletzt.
Quel type de discours est-ce ? | un monologue | une stichomythie ; un récit | Er spricht allein.
Pourquoi parle-t-il d'assassinat ? | Pour lui, perdre l'argent revient à mourir. | Il a vu un crime. ; Il veut faire peur à un voisin. | Geld ist für ihn das Leben.
Quel effet la scène produit-elle sur le public ? | Elle fait rire d'un homme obsédé. | Elle endort le public. ; Elle fait admirer un héros. | Komik durch Übertreibung.
""", """
« je suis assassiné, on m'a coupé la gorge » | l'hyperbole | Elle montre que l'argent est toute sa vie. | Elle décrit un vrai meurtre. ; Elle montre son courage. | Die Übertreibung zeigt: Geld ist sein Leben.
« Où est-il ? Où se cache-t-il ? [...] Où courir ? » | les questions en série | Elles traduisent l'affolement du personnage. | Elles montrent sa sagesse. ; Elles posent une énigme au public. | Die Fragenkette zeigt Panik.
""", "Dans ce monologue, Molière rend l'avarice ridicule. L'hyperbole « je suis assassiné, on m'a coupé la gorge » assimile la perte de l'argent à la mort. Ensuite, la série de questions très courtes traduit l'affolement du personnage. Le spectateur rit donc d'un homme dominé par son obsession. Cependant, cette scène garde une part tragique, car Harpagon est profondément seul.",
"""
Quels sont les ressorts du comique dans cette scène ? | On relève le comique de caractère (l'avarice), de mots (les hyperboles, les répétitions) et de gestes possibles sur scène.
Cette scène est-elle seulement comique ? | Non. Elle montre aussi la solitude et la folie d'un homme prisonnier de sa passion.
""")
X('candide', 3, 'Voltaire', "Candide, chapitre premier (extraits)", '1759', 0,
"Voici le début du conte philosophique. Voltaire présente le héros et le baron.", "Das ist der Anfang der philosophischen Erzählung. Voltaire stellt den Helden und den Baron vor.", """
Il y avait en Vestphalie, dans le château de monsieur le baron de Thunder-ten-tronckh, un jeune garçon à qui la nature avait donné les mœurs les plus douces. Sa physionomie annonçait son âme. Il avait le jugement assez droit, avec l'esprit le plus simple ; c'est, je crois, pour cette raison qu'on le nommait Candide.

[...] Monsieur le baron était un des plus puissants seigneurs de la Vestphalie, car son château avait une porte et des fenêtres.
""", """
les mœurs (f. pl.) | die Sitten / das Wesen | ici : le caractère, la manière de vivre
la physionomie | die Gesichtszüge | l'expression du visage
droit | aufrichtig | ici : juste
le seigneur | der Gutsherr | un noble qui possède des terres
""", """
À quel genre fait penser « Il y avait » ? | au conte | à la tragédie ; à la lettre | Wie „Es war einmal“.
Que signifie le nom Candide ? | innocent et naïf | riche et puissant ; courageux | „Candide“ = arglos.
Pourquoi le baron serait-il puissant ? | Son château a une porte et des fenêtres. | Il a une grande armée. ; Il est l'ami du roi. | Das ist ein absurder Grund: Ironie.
Que critique Voltaire ? | l'orgueil de la petite noblesse | la beauté de la nature ; le travail des paysans | Er verspottet den Stolz des Adels.
""", """
« car son château avait une porte et des fenêtres » | l'ironie, avec une fausse cause (« car ») | Elle ridiculise la prétendue puissance du baron. | Elle prouve la richesse du baron. ; Elle décrit un château en ruine. | Der absurde Grund macht den Baron lächerlich.
« je crois » | l'intervention du narrateur | Elle crée une complicité moqueuse avec le lecteur. | Elle montre que le narrateur a peur. ; Elle donne la parole à Candide. | Der Erzähler zwinkert dem Leser zu.
""", "Dès le début du conte, Voltaire emploie l'ironie. Il affirme que le baron est puissant, « car son château avait une porte et des fenêtres ». Le connecteur « car » introduit une cause absurde, puisque toute maison possède ces éléments. L'auteur ridiculise ainsi l'orgueil de la noblesse. Le lecteur comprend donc qu'il devra lire le texte avec un esprit critique.",
"""
Comment reconnaît-on un conte philosophique ? | Il a la forme d'un conte (« Il y avait », un château, un héros simple), mais il porte une critique de la société et des idées.
Quel est le rôle de l'ironie ? | Elle oblige le lecteur à réfléchir : il doit comprendre le contraire de ce qui est affirmé.
""")
X('confessions', 3, 'Jean-Jacques Rousseau', "Les Confessions, livre I (début)", '1782', 0,
"Rousseau, né à Genève, annonce son projet : raconter sa vie. Le livre paraît après sa mort.", "Der in Genf geborene Rousseau kündigt sein Vorhaben an: sein Leben zu erzählen. Das Buch erscheint nach seinem Tod.", """
Je forme une entreprise qui n'eut jamais d'exemple et dont l'exécution n'aura point d'imitateur. Je veux montrer à mes semblables un homme dans toute la vérité de la nature ; et cet homme, ce sera moi.

Moi seul. Je sens mon cœur et je connais les hommes. Je ne suis fait comme aucun de ceux que j'ai vus ; j'ose croire n'être fait comme aucun de ceux qui existent. Si je ne vaux pas mieux, au moins je suis autre.
""", """
une entreprise | ein Vorhaben | ici : un projet
l'exécution (f.) | die Ausführung | la réalisation
ne ... point | nicht | ne ... pas (soutenu)
mes semblables | meine Mitmenschen | les autres êtres humains
valoir mieux | besser sein | être meilleur
""", """
De quel genre s'agit-il ? | de l'autobiographie | du roman policier ; de la fable | Er erzählt sein eigenes Leben.
Que promet Rousseau ? | la vérité sur lui-même | une histoire inventée ; des conseils de cuisine | „Dans toute la vérité de la nature“.
Comment se voit-il ? | comme un être unique | comme un homme ordinaire ; comme un saint | „Je suis autre“.
Que signifie « Si je ne vaux pas mieux, au moins je suis autre » ? | Il ne se dit pas supérieur, mais différent. | Il se croit parfait. ; Il veut changer de vie. | Nicht besser, aber anders.
""", """
« Moi seul. » | la phrase nominale très courte | Elle met en valeur le caractère unique de Rousseau. | Elle montre qu'il n'a pas d'amis. ; Elle est une faute de style. | Der kurze Satz betont seine Einzigartigkeit.
« qui n'eut jamais d'exemple [...] n'aura point d'imitateur » | les négations absolues, au passé et au futur | Elles présentent le projet comme unique. | Elles expriment un échec. ; Elles interdisent la lecture. | Nie zuvor, nie danach: einmaliges Projekt.
""", "Au début des « Confessions », Rousseau affirme que son projet est unique. Il emploie deux négations, l'une au passé, « n'eut jamais d'exemple », l'autre au futur, « n'aura point d'imitateur ». De plus, la phrase nominale « Moi seul » isole le moi et le met en valeur. Cependant, l'auteur nuance son orgueil : il ne se dit pas meilleur, mais « autre ». Il conclut ainsi une sorte de pacte de sincérité avec le lecteur.",
"""
Quel pacte Rousseau conclut-il avec le lecteur ? | Il promet de dire toute la vérité sur lui-même : c'est le pacte autobiographique.
Rousseau est-il ici modeste ou orgueilleux ? | Les deux. Il affirme être unique, ce qui est orgueilleux, mais il ne prétend pas valoir mieux que les autres.
""")
X('demain', 3, 'Victor Hugo', "Les Contemplations, « Demain, dès l'aube »", '1856', 1,
"Léopoldine, la fille de Hugo, est morte noyée en 1843. Le poète s'adresse à elle.", "Hugos Tochter Léopoldine ist 1843 ertrunken. Der Dichter spricht zu ihr.", """
Demain, dès l'aube, à l'heure où blanchit la campagne,
Je partirai. Vois-tu, je sais que tu m'attends.
J'irai par la forêt, j'irai par la montagne.
Je ne puis demeurer loin de toi plus longtemps.

Je marcherai les yeux fixés sur mes pensées,
Sans rien voir au dehors, sans entendre aucun bruit,
Seul, inconnu, le dos courbé, les mains croisées,
Triste, et le jour pour moi sera comme la nuit.

Je ne regarderai ni l'or du soir qui tombe,
Ni les voiles au loin descendant vers Harfleur,
Et quand j'arriverai, je mettrai sur ta tombe
Un bouquet de houx vert et de bruyère en fleur.
""", """
l'aube (f.) | das Morgengrauen | le moment où le jour commence
demeurer | bleiben | rester
courbé | gebeugt | plié vers l'avant
les voiles (f.) | die Segel / Schiffe | ici : les bateaux
le houx | die Stechpalme | un arbuste toujours vert
la bruyère | das Heidekraut | une petite plante à fleurs violettes
""", """
À qui parle le poète ? | à sa fille morte | à une amie vivante ; à un voyageur | Man versteht es erst am Ende: „sur ta tombe“.
Où va-t-il ? | sur une tombe | à une fête ; au marché | Er bringt einen Strauß zum Grab.
Pourquoi ne regarde-t-il pas le paysage ? | Il est enfermé dans son chagrin. | Il fait trop sombre. ; Il est pressé de travailler. | Er sieht nur seine Gedanken.
Quel temps domine ? | le futur | le passé simple ; l'imparfait | Partirai, irai, marcherai ...
""", """
« J'irai par la forêt, j'irai par la montagne » | la répétition au futur | Elle montre une volonté que rien n'arrête. | Elle montre son hésitation. ; Elle décrit des vacances. | Die Wiederholung zeigt festen Willen.
« le jour pour moi sera comme la nuit » | la comparaison qui oppose jour et nuit | Elle exprime un deuil qui efface toute lumière. | Elle annonce une tempête. ; Elle montre qu'il dort le jour. | Die Trauer löscht alles Licht aus.
""", "Dans la dernière strophe, Hugo dévoile le sens de son voyage. Jusque-là, le lecteur pouvait croire à un rendez-vous amoureux, car le poète tutoie une personne qui « l'attend ». Or le mot « tombe » révèle que cette personne est morte. Le refus du paysage, marqué par « ni [...] ni », montre que le deuil l'enferme en lui-même. Enfin, le houx toujours vert peut symboliser un amour qui ne meurt pas.",
"""
Comment Hugo prépare-t-il la chute du poème ? | Il parle à sa fille comme si elle était vivante. Seuls la tristesse et l'isolement préparent la révélation du mot « tombe ».
En quoi ce poème est-il romantique ? | Il exprime un sentiment personnel, le deuil, et il met la nature en relation avec l'état d'âme du poète.
""")
X('albatros', 4, 'Charles Baudelaire', "Les Fleurs du mal, « L'Albatros »", '1861', 1,
"Baudelaire compare le poète à un grand oiseau de mer capturé par des marins.", "Baudelaire vergleicht den Dichter mit einem großen Seevogel, den Matrosen fangen.", """
Souvent, pour s'amuser, les hommes d'équipage
Prennent des albatros, vastes oiseaux des mers,
Qui suivent, indolents compagnons de voyage,
Le navire glissant sur les gouffres amers.

À peine les ont-ils déposés sur les planches,
Que ces rois de l'azur, maladroits et honteux,
Laissent piteusement leurs grandes ailes blanches
Comme des avirons traîner à côté d'eux.

Ce voyageur ailé, comme il est gauche et veule !
Lui, naguère si beau, qu'il est comique et laid !
L'un agace son bec avec un brûle-gueule,
L'autre mime, en boitant, l'infirme qui volait !

Le Poète est semblable au prince des nuées
Qui hante la tempête et se rit de l'archer ;
Exilé sur le sol au milieu des huées,
Ses ailes de géant l'empêchent de marcher.
""", """
l'équipage (m.) | die Mannschaft | les marins d'un bateau
le gouffre | der Abgrund | un trou très profond
piteusement | jämmerlich | d'une manière qui fait pitié
l'aviron (m.) | das Ruder | la rame d'un bateau
gauche | ungeschickt | maladroit
veule | kraftlos | sans énergie
le brûle-gueule | die kurze Pfeife | une pipe très courte
les huées (f. pl.) | die Buhrufe | les cris de moquerie
""", """
Que font les marins ? | Ils se moquent de l'oiseau. | Ils soignent l'oiseau. ; Ils libèrent l'oiseau. | Sie quälen und verspotten ihn.
Où l'albatros est-il beau ? | dans le ciel | sur le bateau ; sur la plage | „Rois de l'azur“.
Que représente l'albatros ? | le poète | le marin ; la mer | Letzte Strophe: „Le Poète est semblable ...“.
Pourquoi ne peut-il pas marcher ? | Ses grandes ailes le gênent. | Il est blessé à la patte. ; Il a trop mangé. | Seine Stärke wird am Boden zur Schwäche.
""", """
« rois de l'azur » / « maladroits et honteux » | l'antithèse | Elle oppose la grandeur dans le ciel et l'humiliation au sol. | Elle montre que l'oiseau est méchant. ; Elle décrit deux oiseaux différents. | Gegensatz: Größe am Himmel, Demütigung am Boden.
« Le Poète est semblable au prince des nuées » | la comparaison | Elle donne la clé symbolique du poème. | Elle présente un vrai prince. ; Elle change de sujet. | Der Vergleich erklärt das Symbol.
""", "Dans la dernière strophe, Baudelaire explique le symbole de l'albatros. La comparaison « Le Poète est semblable au prince des nuées » associe l'artiste à la grandeur du ciel. À l'inverse, l'expression « exilé sur le sol au milieu des huées » montre qu'il est rejeté par la société. Le dernier vers formule un paradoxe : ce sont ses « ailes de géant », donc son génie, qui l'empêchent de vivre comme les autres.",
"""
Quelle image du poète Baudelaire propose-t-il ? | Le poète est un être supérieur par l'imagination, mais incompris et moqué dans la vie ordinaire.
Comment le poème est-il construit ? | Trois strophes racontent une scène en mer, puis la quatrième en donne la signification symbolique.
""")
X('germinal', 4, 'Émile Zola', "Germinal (début du roman)", '1885', 0,
"Étienne, un ouvrier sans travail, marche la nuit vers une mine du nord de la France.", "Étienne, ein arbeitsloser Arbeiter, geht nachts auf ein Bergwerk in Nordfrankreich zu.", """
Dans la plaine rase, sous la nuit sans étoiles, d'une obscurité et d'une épaisseur d'encre, un homme suivait seul la grande route de Marchiennes à Montsou, dix kilomètres de pavé coupant tout droit, à travers les champs de betteraves.
""", """
ras | kahl | ici : plat et nu
l'épaisseur (f.) | die Dichte | le caractère de ce qui est épais
l'encre (f.) | die Tinte | le liquide noir pour écrire
le pavé | das Pflaster | les pierres d'une route
la betterave | die Rübe | un légume dont on fait aussi du sucre
""", """
Quelle atmosphère domine ? | sombre et hostile | joyeuse ; romantique et douce | Nacht, Tinte, leere Ebene.
Que sait-on du personnage ? | Il est seul et n'a pas encore de nom. | Il est riche et célèbre. ; Il voyage avec sa famille. | „Un homme suivait seul“.
Quel mouvement reconnaît-on ? | le naturalisme | le classicisme ; la Pléiade | Zola: genaue Angaben, soziales Umfeld.
Quel détail donne une impression de réel ? | dix kilomètres de pavé | la nuit d'encre ; aucun détail | Genaue Zahl und Ortsnamen.
""", """
« d'une obscurité et d'une épaisseur d'encre » | la métaphore de l'encre | Elle rend la nuit presque solide et étouffante. | Elle montre que l'homme écrit. ; Elle rend la scène joyeuse. | Die Nacht wirkt fast fest und erdrückend.
« un homme suivait seul la grande route » | l'article indéfini et l'adjectif « seul » | Ils présentent un anonyme, écrasé par le paysage. | Ils présentent un héros connu. ; Ils montrent une foule. | Ein Namenloser, klein in der Landschaft.
""", "Dès la première phrase, Zola place son personnage dans un décor hostile. La « plaine rase » et la « nuit sans étoiles » forment un champ lexical du vide. La métaphore de l'encre rend l'obscurité épaisse et étouffante. Face à ce paysage immense, l'homme est désigné par un simple article indéfini : il est anonyme et seul. Cet incipit annonce ainsi la lutte des ouvriers contre un monde qui les écrase.",
"""
En quoi cet incipit est-il réaliste ? | Il donne des précisions de lieu et de distance, et il décrit un milieu réel, celui du bassin minier.
Quelle est la valeur symbolique de la nuit ? | Elle évoque la misère, l'absence d'espoir et déjà le fond de la mine.
""")
X('proust', 4, 'Marcel Proust', "Du côté de chez Swann (début)", '1913', 0,
"C'est la première phrase d'un des plus célèbres romans du XXe siècle, « À la recherche du temps perdu ».", "Das ist der Anfang eines der berühmtesten Romane des 20. Jahrhunderts, „Auf der Suche nach der verlorenen Zeit“.", """
Longtemps, je me suis couché de bonne heure. Parfois, à peine ma bougie éteinte, mes yeux se fermaient si vite que je n'avais pas le temps de me dire : « Je m'endors. »
""", """
de bonne heure | früh | tôt
la bougie | die Kerze | elle donne de la lumière avec une flamme
à peine | kaum | juste après que
éteindre | löschen | arrêter une lumière ou un feu
""", """
Qui raconte ? | un narrateur à la première personne | un narrateur extérieur ; un médecin | „Je me suis couché“.
Quel moment est décrit ? | l'endormissement | un repas ; un voyage en train | Der Moment des Einschlafens.
Que signifie « de bonne heure » ? | tôt | tard ; avec bonheur | Früh, nicht „glücklich“.
Quel thème du roman est annoncé dès le premier mot ? | le temps | la guerre ; l'argent | „Longtemps“ enthält „temps“.
""", """
« Longtemps » | l'adverbe de temps placé en tête | Il annonce le thème majeur du roman : le temps. | Il donne une date précise. ; Il montre l'impatience du héros. | Das erste Wort nennt das Hauptthema.
« mes yeux se fermaient si vite que » | l'imparfait et la conséquence | Ils décrivent une expérience répétée, entre veille et sommeil. | Ils racontent un accident unique. ; Ils décrivent un autre personnage. | Eine wiederholte Erfahrung zwischen Wachen und Schlaf.
""", "La première phrase du roman est brève et simple, mais elle contient déjà son thème principal. L'adverbe « Longtemps », placé en tête, annonce une réflexion sur le temps. Le narrateur parle à la première personne et décrit un moment incertain, entre veille et sommeil. L'imparfait indique une habitude. Le lecteur entre ainsi dans une conscience, et non dans une action.",
"""
En quoi cet incipit est-il moderne ? | Il ne présente ni action ni décor précis : il fait entrer le lecteur dans la conscience du narrateur.
Pourquoi la première phrase est-elle devenue célèbre ? | Elle est très simple, mais son premier mot, « Longtemps », annonce tout le projet du roman.
""")
