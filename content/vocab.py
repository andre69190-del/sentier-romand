# Wortschatz: 12 Etappen durch Genf, 3 je Collège-Jahr. Zeile: französisch | deutsch | einfache französische Definition
# IDs und Reihenfolge nie ändern, nur hinten anhängen (Lernstände hängen daran).
PACKS = []
def P(id, y, lieu, fr, de, fait, fait_de, words, phrases):
    PACKS.append(dict(id=id, y=y, lieu=lieu, t=[fr, de], fait=[fait, fait_de],
        words=[[c.strip() for c in l.split('|')] for l in words.strip().split('\n')],
        phrases=[[c.strip() for c in l.split('|')] for l in phrases.strip().split('\n')]))

P('g1a', 1, 'Collège Calvin', "Comprendre les consignes", "Aufgaben verstehen",
"Le Collège Calvin a été fondé en 1559 par Jean Calvin. C'est l'une des plus anciennes écoles de Genève.",
"Das Collège Calvin wurde 1559 von Johannes Calvin gegründet. Es ist eine der ältesten Schulen Genfs.", """
la consigne | die Aufgabenstellung | ce que l'on vous demande de faire
relever | heraussuchen | trouver et noter des éléments dans un texte
justifier | begründen | donner des raisons ou des preuves
expliquer | erklären | faire comprendre clairement
comparer | vergleichen | montrer les ressemblances et les différences
définir | definieren | dire précisément ce qu'un mot signifie
résumer | zusammenfassen | redire l'essentiel en peu de mots
reformuler | umformulieren | dire la même chose avec d'autres mots
souligner | unterstreichen / betonen | tracer un trait sous un mot ; mettre en évidence
l'extrait (m.) | der Auszug | une partie choisie d'une œuvre
le paragraphe | der Absatz | un bloc de texte qui développe une idée
la citation | das Zitat | des mots repris exactement d'un texte, entre guillemets
le brouillon | der Entwurf | le premier essai, avant la version finale
la copie | die abgegebene Arbeit | la feuille que l'élève rend au professeur
l'énoncé (m.) | der Aufgabentext / die Aussage | le texte d'un exercice ; ce qui est dit
rendre un travail | eine Arbeit abgeben | donner son travail au professeur
""", """
Relevez trois adjectifs dans le premier paragraphe. | Suchen Sie im ersten Absatz drei Adjektive heraus.
Justifiez votre réponse à l'aide d'une citation. | Begründen Sie Ihre Antwort mit einem Zitat.
Résumez l'extrait en cinq phrases. | Fassen Sie den Auszug in fünf Sätzen zusammen.
Il faut rendre la copie avant midi. | Man muss die Arbeit vor zwölf Uhr abgeben.
Lisez attentivement la consigne avant de commencer. | Lesen Sie die Aufgabenstellung aufmerksam, bevor Sie anfangen.
""")
P('g1b', 1, 'Vieille-Ville', "Raconter une histoire", "Eine Geschichte erzählen",
"Dans la nuit du 11 au 12 décembre 1602, les Genevois repoussent les soldats du duc de Savoie. On fête encore l'Escalade aujourd'hui.",
"In der Nacht vom 11. auf den 12. Dezember 1602 schlagen die Genfer die Soldaten des Herzogs von Savoyen zurück. Das Fest „Escalade“ wird bis heute gefeiert.", """
le récit | die Erzählung | une histoire racontée à l'oral ou à l'écrit
le narrateur | der Erzähler | celui qui raconte l'histoire dans le texte
le personnage | die Figur | une personne imaginaire dans une histoire
l'intrigue (f.) | die Handlung | la suite des événements d'une histoire
le héros | der Held | le personnage principal
se dérouler | sich abspielen | avoir lieu, se passer
soudain | plötzlich | tout à coup
auparavant | zuvor | avant cela
désormais | von nun an | à partir de ce moment
s'enfuir | fliehen | partir vite pour échapper à un danger
apercevoir | erblicken | voir rapidement ou de loin
s'emparer de | sich bemächtigen | prendre par la force
le dénouement | die Auflösung / der Schluss | la fin de l'histoire, quand tout se résout
bouleverser | erschüttern | troubler profondément
la péripétie | die Wendung | un événement imprévu dans l'histoire
le lendemain | am nächsten Tag | le jour suivant
""", """
L'histoire se déroule à Genève au dix-septième siècle. | Die Geschichte spielt im siebzehnten Jahrhundert in Genf.
Soudain, le héros aperçoit une lumière au loin. | Plötzlich erblickt der Held in der Ferne ein Licht.
Le narrateur raconte les événements à la première personne. | Der Erzähler berichtet die Ereignisse in der ersten Person.
Le lendemain, les soldats s'enfuient de la ville. | Am nächsten Tag fliehen die Soldaten aus der Stadt.
Cette nouvelle a bouleversé toute la famille. | Diese Nachricht hat die ganze Familie erschüttert.
""")
P('g1c', 1, 'Carouge', "Portraits et sentiments", "Porträts und Gefühle",
"Carouge a été développée au dix-huitième siècle par les rois de Sardaigne. Ses maisons basses rappellent le Sud.",
"Carouge wurde im 18. Jahrhundert von den Königen von Sardinien ausgebaut. Die niedrigen Häuser erinnern an den Süden.", """
le caractère | der Charakter | la manière d'être d'une personne
orgueilleux | stolz / hochmütig | qui se croit supérieur aux autres
avare | geizig | qui aime l'argent et ne veut pas le dépenser
généreux | großzügig | qui donne facilement
sournois | hinterhältig | qui cache ses mauvaises intentions
naïf | naiv | qui croit tout trop facilement
la honte | die Scham | le sentiment d'avoir mal agi ou d'être ridicule
la jalousie | die Eifersucht | la peur de perdre quelqu'un ; l'envie de ce qu'un autre possède
le chagrin | der Kummer | une grande tristesse
la colère | der Zorn | une réaction violente quand on est mécontent
éprouver | empfinden | ressentir un sentiment
s'attacher à | lieb gewinnen | commencer à aimer quelqu'un ou quelque chose
mépriser | verachten | juger que quelqu'un n'a aucune valeur
le visage | das Gesicht | la partie avant de la tête
le regard | der Blick | la manière de regarder
l'apparence (f.) | das Aussehen / der Schein | ce que l'on voit de l'extérieur
""", """
Harpagon est avare et ne pense qu'à son argent. | Harpagon ist geizig und denkt nur an sein Geld.
Elle éprouve de la honte devant ses amies. | Sie empfindet Scham vor ihren Freundinnen.
Son regard trahit une profonde jalousie. | Sein Blick verrät tiefe Eifersucht.
Il ne faut pas se fier aux apparences. | Man soll sich nicht auf den Schein verlassen.
Le personnage principal est naïf mais généreux. | Die Hauptfigur ist naiv, aber großzügig.
""")
P('g2a', 2, 'La Comédie (Eaux-Vives)', "Au théâtre", "Im Theater",
"Depuis 2021, la Comédie de Genève se trouve près de la gare des Eaux-Vives.",
"Seit 2021 befindet sich das Theater „La Comédie de Genève“ beim Bahnhof Eaux-Vives.", """
la pièce | das Theaterstück | un texte écrit pour être joué
la scène | die Szene / die Bühne | une partie d'un acte ; le lieu où jouent les acteurs
la réplique | die Replik | ce qu'un personnage répond à un autre
la didascalie | die Regieanweisung | une indication de l'auteur pour la mise en scène
la mise en scène | die Inszenierung | la manière de représenter une pièce
le décor | das Bühnenbild | ce qui représente le lieu sur la scène
le metteur en scène | der Regisseur | la personne qui dirige les acteurs au théâtre
le comédien | der Schauspieler | une personne qui joue au théâtre
le malentendu | das Missverständnis | le fait de mal se comprendre
se moquer de | sich lustig machen über | rire de quelqu'un
ridicule | lächerlich | qui fait rire de soi
l'honneur (m.) | die Ehre | le respect que l'on mérite
le devoir | die Pflicht | ce que l'on est obligé de faire
la ruse | die List | un moyen habile de tromper
feindre | vortäuschen | faire semblant
le spectateur | der Zuschauer | la personne qui regarde un spectacle
""", """
Molière se moque des défauts de son époque. | Molière macht sich über die Fehler seiner Zeit lustig.
Le héros hésite entre l'amour et le devoir. | Der Held schwankt zwischen Liebe und Pflicht.
Les didascalies indiquent les gestes des comédiens. | Die Regieanweisungen geben die Gesten der Schauspieler an.
Toute la scène repose sur un malentendu. | Die ganze Szene beruht auf einem Missverständnis.
Le valet feint la maladie pour tromper son maître. | Der Diener täuscht eine Krankheit vor, um seinen Herrn zu täuschen.
""")
P('g2b', 2, 'Plaine de Plainpalais', "Société et débat", "Gesellschaft und Debatte",
"Sur la plaine de Plainpalais se dresse une statue de la créature de Frankenstein. Mary Shelley a imaginé son histoire près de Genève en 1816.",
"Auf der Plaine de Plainpalais steht eine Statue von Frankensteins Geschöpf. Mary Shelley erfand ihre Geschichte 1816 bei Genf.", """
l'enjeu (m.) | das, worum es geht | ce que l'on peut gagner ou perdre
le citoyen | der Bürger | une personne qui a des droits dans un État
l'inégalité (f.) | die Ungleichheit | une différence injuste entre les personnes
le préjugé | das Vorurteil | une opinion formée sans connaître vraiment
le bien-être | das Wohlbefinden | l'état de quelqu'un qui se sent bien
la loi | das Gesetz | une règle décidée par l'État
s'opposer à | sich widersetzen | être contre, résister
favoriser | begünstigen | aider, rendre plus facile
nuire à | schaden | faire du mal à
dénoncer | anprangern | dire publiquement qu'une chose est injuste
la contrainte | der Zwang | ce qui limite la liberté
bénéfique | nützlich / wohltuend | qui fait du bien
la surconsommation | der übermäßige Konsum | le fait d'acheter beaucoup trop
le comportement | das Verhalten | la manière d'agir
la solidarité | die Solidarität | le fait de s'aider les uns les autres
remettre en question | infrage stellen | douter de quelque chose que l'on croyait vrai
""", """
La publicité nous pousse à la surconsommation. | Die Werbung treibt uns zu übermäßigem Konsum.
Cette loi favorise l'égalité entre les citoyens. | Dieses Gesetz fördert die Gleichheit zwischen den Bürgern.
L'auteur dénonce les préjugés de la société. | Der Autor prangert die Vorurteile der Gesellschaft an.
Le bruit nuit à la santé des habitants. | Der Lärm schadet der Gesundheit der Bewohner.
Il faut parfois remettre en question ses habitudes. | Manchmal muss man seine Gewohnheiten infrage stellen.
""")
P('g2c', 2, 'Parc des Bastions', "Argumenter", "Argumentieren",
"Au parc des Bastions, on joue aux échecs géants près du Mur des Réformateurs.",
"Im Parc des Bastions spielt man Riesenschach, nahe der Reformationsmauer.", """
la thèse | die These | l'idée que l'on défend
l'argument (m.) | das Argument | une raison qui soutient une idée
l'objection (f.) | der Einwand | un argument contre ce qui vient d'être dit
réfuter | widerlegen | montrer qu'une idée est fausse
nuancer | differenzieren | exprimer une idée avec plus de précision, sans excès
concéder | einräumen | accepter une partie de l'idée adverse
convaincre | überzeugen (mit Gründen) | faire accepter une idée par la raison
persuader | überreden / überzeugen (mit Gefühl) | faire accepter une idée par les sentiments
affirmer | behaupten | dire avec certitude
certes | zwar / gewiss | bien sûr (avant une opposition)
cependant | jedoch | pourtant, mais
en revanche | dagegen | au contraire, d'un autre côté
par conséquent | folglich | donc
en effet | nämlich / tatsächlich | mot qui introduit une explication ou une preuve
d'une part ... d'autre part | einerseits ... andererseits | pour présenter deux aspects
à l'inverse | umgekehrt | de façon opposée
""", """
Certes, le téléphone est utile, mais il nous distrait. | Zwar ist das Handy nützlich, aber es lenkt uns ab.
Cet argument ne suffit pas à convaincre le lecteur. | Dieses Argument reicht nicht aus, um den Leser zu überzeugen.
Il convient cependant de nuancer cette affirmation. | Man muss diese Behauptung jedoch differenzieren.
Par conséquent, la liberté exige des règles. | Folglich verlangt die Freiheit Regeln.
L'auteur réfute les objections de ses adversaires. | Der Autor widerlegt die Einwände seiner Gegner.
""")
P('g3a', 3, 'Grand-Rue 40', "Raison et liberté", "Vernunft und Freiheit",
"Jean-Jacques Rousseau est né en 1712 au numéro 40 de la Grand-Rue, à Genève.",
"Jean-Jacques Rousseau wurde 1712 in der Grand-Rue 40 in Genf geboren.", """
les Lumières (f. pl.) | die Aufklärung | le mouvement des philosophes du dix-huitième siècle
la raison | die Vernunft | la capacité de penser et de juger
l'esprit critique (m.) | das kritische Denken | la capacité d'examiner avant de croire
la tolérance | die Toleranz | le respect des idées différentes
le pouvoir | die Macht | la capacité de commander
l'esclavage (m.) | die Sklaverei | le fait de traiter un être humain comme une propriété
le progrès | der Fortschritt | l'évolution vers quelque chose de meilleur
la censure | die Zensur | l'interdiction de publier certains textes
le contrat social | der Gesellschaftsvertrag | l'accord qui fonde la vie en société
l'état de nature (m.) | der Naturzustand | la vie imaginée des hommes avant la société
le conte philosophique | die philosophische Erzählung | un récit imaginaire qui porte une réflexion
l'ironie (f.) | die Ironie | le fait de dire le contraire de ce que l'on pense
le fanatisme | der Fanatismus | une foi ou une passion aveugle et violente
éclairer | aufklären / erhellen | donner des connaissances ; donner de la lumière
soumettre | unterwerfen | obliger quelqu'un à obéir
affranchir | befreien | rendre libre
""", """
Voltaire combat le fanatisme avec ironie. | Voltaire bekämpft den Fanatismus mit Ironie.
Les philosophes des Lumières défendent la raison. | Die Philosophen der Aufklärung verteidigen die Vernunft.
La censure interdit la publication de certains livres. | Die Zensur verbietet die Veröffentlichung mancher Bücher.
Selon Rousseau, la société éloigne l'homme de la nature. | Laut Rousseau entfernt die Gesellschaft den Menschen von der Natur.
Le conte philosophique fait rire et réfléchir. | Die philosophische Erzählung bringt zum Lachen und zum Nachdenken.
""")
P('g3b', 3, 'Cologny', "Nature et passions", "Natur und Leidenschaften",
"En 1816, Lord Byron et ses amis passent l'été à la villa Diodati, à Cologny. Mary Shelley y commence « Frankenstein ».",
"1816 verbringen Lord Byron und seine Freunde den Sommer in der Villa Diodati in Cologny. Mary Shelley beginnt dort „Frankenstein“.", """
la mélancolie | die Melancholie / Schwermut | une tristesse vague et durable
la solitude | die Einsamkeit | le fait d'être seul
l'âme (f.) | die Seele | la vie intérieure d'une personne
le rivage | das Ufer | le bord de la mer ou d'un lac
l'orage (m.) | das Gewitter | le mauvais temps avec des éclairs
le deuil | die Trauer | la douleur après la mort de quelqu'un
le souvenir | die Erinnerung | ce qui reste dans la mémoire
s'épancher | sein Herz ausschütten | dire librement ses sentiments
la rêverie | die Träumerei | un état où l'on laisse aller ses pensées
sublime | erhaben | très beau et très grand
le néant | das Nichts | ce qui n'existe pas
éphémère | vergänglich | qui dure très peu de temps
la fuite du temps | das Verrinnen der Zeit | l'idée que la vie passe vite
exalter | verherrlichen | célébrer avec enthousiasme
le mal du siècle | der Weltschmerz | la tristesse des jeunes romantiques
la quête | die Suche | une longue recherche
""", """
La nature reflète les sentiments du poète. | Die Natur spiegelt die Gefühle des Dichters wider.
Le poète se promène seul au bord du lac. | Der Dichter geht allein am Seeufer spazieren.
Ce poème exprime la douleur du deuil. | Dieses Gedicht drückt den Schmerz der Trauer aus.
Le bonheur est éphémère comme une fleur. | Das Glück ist vergänglich wie eine Blume.
Les romantiques exaltent la passion et la liberté. | Die Romantiker verherrlichen Leidenschaft und Freiheit.
""")
P('g3c', 3, 'Cornavin et les Grottes', "Ville, travail, réalisme", "Stadt, Arbeit, Realismus",
"Derrière la gare Cornavin, les immeubles des Schtroumpfs, dans le quartier des Grottes, sont connus pour leurs formes rondes et colorées.",
"Hinter dem Bahnhof Cornavin, im Quartier Les Grottes, stehen die „Schlumpfhäuser“ mit runden, bunten Formen.", """
l'ouvrier (m.) | der Arbeiter | une personne qui travaille de ses mains, en usine par exemple
la misère | das Elend | une très grande pauvreté
la bourgeoisie | das Bürgertum | la classe sociale aisée
le milieu social | das soziale Umfeld | le groupe dans lequel on vit
l'usine (f.) | die Fabrik | un lieu de production industrielle
le romancier | der Romanautor | un auteur de romans
la condition humaine | das menschliche Dasein | la situation de l'homme dans le monde
l'ambition (f.) | der Ehrgeiz | le désir de réussir
la déchéance | der Niedergang | le fait de tomber plus bas socialement ou moralement
s'enrichir | reich werden | gagner beaucoup d'argent
la dette | die Schuld (Geld) | l'argent que l'on doit
observer | beobachten | regarder avec attention
dépeindre | schildern | décrire avec des mots
vraisemblable | glaubwürdig / wahrscheinlich | qui semble vrai
l'hérédité (f.) | die Vererbung | la transmission des caractères des parents aux enfants
le quotidien | der Alltag | la vie de tous les jours
""", """
Le romancier observe la société de son temps. | Der Romanautor beobachtet die Gesellschaft seiner Zeit.
Zola dépeint la misère des ouvriers. | Zola schildert das Elend der Arbeiter.
Le personnage veut s'enrichir à tout prix. | Die Figur will um jeden Preis reich werden.
Les détails rendent le récit vraisemblable. | Die Einzelheiten machen die Erzählung glaubwürdig.
Son ambition finit par causer sa perte. | Sein Ehrgeiz führt am Ende zu seinem Untergang.
""")
P('g4a', 4, 'CERN (Meyrin)', "Le monde moderne", "Die moderne Welt",
"Tim Berners-Lee a inventé le World Wide Web au CERN en 1989.",
"Tim Berners-Lee erfand 1989 am CERN das World Wide Web.", """
la modernité | die Moderne | le caractère de ce qui est moderne
l'aliénation (f.) | die Entfremdung | le fait de ne plus être maître de soi
bouleversant | erschütternd | qui touche très fortement
l'avant-garde (f.) | die Avantgarde | les artistes qui ouvrent de nouvelles voies
la rupture | der Bruch | un changement brutal
le rêve | der Traum | les images que l'on voit en dormant
l'inconscient (m.) | das Unbewusste | la partie de l'esprit que l'on ne connaît pas
la machine | die Maschine | un appareil qui fait un travail
l'intelligence artificielle (f.) | die künstliche Intelligenz | des programmes qui imitent la pensée humaine
la vie privée | das Privatleben | ce qui ne concerne que nous
surveiller | überwachen | observer pour contrôler
s'affranchir de | sich lösen von | se libérer de
l'œuvre (f.) | das Werk | une création artistique ou littéraire
engendrer | hervorrufen | causer, produire
incontournable | unumgänglich | que l'on ne peut pas éviter
la quête de sens | die Sinnsuche | la recherche d'une raison de vivre
""", """
Les surréalistes explorent le rêve et l'inconscient. | Die Surrealisten erforschen den Traum und das Unbewusste.
Cette œuvre marque une rupture avec la tradition. | Dieses Werk stellt einen Bruch mit der Tradition dar.
Les machines peuvent engendrer une forme d'aliénation. | Maschinen können eine Form der Entfremdung hervorrufen.
Peut-on encore protéger sa vie privée en ligne ? | Kann man sein Privatleben im Netz noch schützen?
Les poètes modernes s'affranchissent des règles classiques. | Die modernen Dichter lösen sich von den klassischen Regeln.
""")
P('g4b', 4, 'Palais des Nations', "S'engager", "Sich engagieren",
"Le Palais des Nations a été construit pour la Société des Nations. Il abrite aujourd'hui l'Office des Nations Unies à Genève.",
"Das Palais des Nations wurde für den Völkerbund gebaut. Heute ist es der Sitz der Vereinten Nationen in Genf.", """
l'engagement (m.) | das Engagement | le fait de défendre activement une cause
la révolte | die Auflehnung | le refus d'une situation injuste
l'absurde (m.) | das Absurde | le sentiment que le monde n'a pas de sens
l'existence (f.) | die Existenz | le fait de vivre
la responsabilité | die Verantwortung | le fait de devoir répondre de ses actes
la cause | die Sache / die Ursache | une idée que l'on défend ; l'origine d'un fait
le témoignage | das Zeugnis / die Aussage | le récit de quelqu'un qui a vu ou vécu
le genre humain | die Menschheit | l'ensemble des êtres humains
la dignité | die Würde | le respect dû à toute personne
l'exil (m.) | das Exil | le fait de devoir vivre loin de son pays
la mémoire | das Gedächtnis / das Gedenken | la capacité de se souvenir ; le souvenir collectif
résister | widerstehen | ne pas céder
l'indifférence (f.) | die Gleichgültigkeit | le fait de ne pas s'intéresser aux autres
le conflit | der Konflikt | une opposition violente ou un désaccord
prendre position | Stellung beziehen | dire clairement son opinion
la portée | die Tragweite | l'importance et l'effet de quelque chose
""", """
L'écrivain engagé prend position dans les débats de son temps. | Der engagierte Schriftsteller bezieht in den Debatten seiner Zeit Stellung.
Selon Camus, l'homme doit se révolter contre l'absurde. | Laut Camus muss sich der Mensch gegen das Absurde auflehnen.
Ce témoignage défend la dignité des réfugiés. | Dieses Zeugnis verteidigt die Würde der Flüchtlinge.
Nous sommes responsables de nos choix. | Wir sind für unsere Entscheidungen verantwortlich.
Ce roman a une portée universelle. | Dieser Roman hat eine universelle Tragweite.
""")
P('g4c', 4, "Jet d'eau", "La langue de l'analyse", "Die Sprache der Textanalyse",
"Le Jet d'eau de Genève monte à environ 140 mètres. Vous voilà au bout du parcours !",
"Der Jet d'eau in Genf steigt rund 140 Meter hoch. Du bist am Ziel der Route!", """
le procédé | das Stilmittel | un moyen utilisé par l'auteur pour créer un effet
l'effet (m.) | die Wirkung | ce que le texte produit sur le lecteur
mettre en valeur | hervorheben | faire ressortir
suggérer | andeuten | faire comprendre sans le dire
évoquer | wachrufen / erwähnen | faire penser à
traduire | ausdrücken / übersetzen | exprimer d'une autre manière
le champ lexical | das Wortfeld | des mots d'un texte liés au même thème
le registre | die Stillage / Tonart | le ton du texte : comique, tragique, lyrique
la tonalité | der Grundton | l'impression générale que donne le texte
l'interprétation (f.) | die Deutung | le sens que l'on donne à un texte
la problématique | die Leitfrage | la question qui guide le devoir
insister sur | betonen | mettre l'accent sur
témoigner de | zeugen von | être la preuve de
opposer | gegenüberstellen | montrer le contraste entre deux choses
le lecteur | der Leser | la personne qui lit
la chute | die Pointe / der Schluss | la fin surprenante d'un texte
""", """
Cette métaphore met en valeur la beauté du paysage. | Diese Metapher hebt die Schönheit der Landschaft hervor.
La répétition traduit l'angoisse du personnage. | Die Wiederholung drückt die Angst der Figur aus.
Le champ lexical de la nuit suggère la mort. | Das Wortfeld der Nacht deutet den Tod an.
L'auteur insiste sur la solitude du héros. | Der Autor betont die Einsamkeit des Helden.
La chute surprend le lecteur. | Der Schluss überrascht den Leser.
""")
