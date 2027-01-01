# Ausbau Jahr 1 und 2 (Klasse 10 und 11), Version 0.2: Wortschatz. Letzte Spalte immer Englisch.
# IDs und Reihenfolge nie ändern, nur hinten anhängen.
EN = {}
def R(s): return [[c.strip() for c in l.split('|')] for l in s.strip().split('\n')]
def e(de, en):
    if EN.get(de, en) != en: print('  zwei Übersetzungen:', de, '|', EN[de], '|', en)
    EN[de] = en; return de
PACKS = []
def P(id, y, lieu, t, fait, words, phrases):
    t = R(t)[0]; f = R(fait)[0]; e(t[1], t[2]); e(f[1], f[2])
    W = R(words); F = R(phrases)
    for w in W: e(w[1], w[3])
    for p in F: e(p[1], p[2])
    PACKS.append(dict(id=id, y=y, lieu=lieu, t=t[:2], fait=f[:2], words=[w[:3] for w in W], phrases=[p[:2] for p in F]))

P('h1a', 1, 'Maison Tavel', "Au Moyen Âge | Im Mittelalter | In the Middle Ages",
"La Maison Tavel, dans la Vieille-Ville, est la plus ancienne maison privée de Genève. | Die Maison Tavel in der Altstadt ist das älteste Privathaus Genfs. | The Maison Tavel in the Old Town is the oldest private house in Geneva.", """
le chevalier | der Ritter | un guerrier à cheval, au Moyen Âge | the knight
le roi | der König | le chef d'un royaume | the king
le seigneur féodal | der Lehnsherr | un noble qui possède des terres et des vassaux | the feudal lord
la croisade | der Kreuzzug | une guerre religieuse au Moyen Âge | the crusade
l'exploit (m.) | die Heldentat | une action remarquable et courageuse | the feat
la foi | der Glaube | la confiance en Dieu ou en une idée | faith
le merveilleux | das Wunderbare | ce qui est magique et accepté comme normal dans un récit | the marvellous
l'amour courtois (m.) | die höfische Liebe | un amour respectueux et idéal pour une dame | courtly love
la dame | die Dame / Herrin | une femme noble | the lady
le tournoi | das Turnier | un combat organisé entre chevaliers | the tournament
trahir | verraten | tromper la confiance de quelqu'un | to betray
venger | rächen | punir quelqu'un pour une offense | to avenge
la légende | die Sage | un récit ancien, en partie imaginaire | the legend
le moine | der Mönch | un religieux qui vit dans un monastère | the monk
la farce | der Schwank | une petite pièce comique du Moyen Âge | the farce
le trouvère | der Minnesänger | un poète du nord de la France au Moyen Âge | the medieval poet-singer
""", """
Le chevalier part combattre pour prouver sa valeur. | Der Ritter zieht in den Kampf, um seinen Wert zu beweisen. | The knight goes off to fight to prove his worth.
Le roi pardonne à celui qui l'a trahi. | Der König verzeiht dem, der ihn verraten hat. | The king forgives the man who betrayed him.
Dans ce récit, le merveilleux se mêle au réel. | In dieser Erzählung mischt sich das Wunderbare mit der Wirklichkeit. | In this story, the marvellous blends with reality.
La dame impose une épreuve à son chevalier. | Die Dame stellt ihrem Ritter eine Prüfung. | The lady sets her knight a trial.
Les trouvères chantaient l'amour et la guerre. | Die Minnesänger sangen von Liebe und Krieg. | The medieval poets sang of love and war.
""")
P('h1b', 1, 'Jardin botanique', "Décrire un lieu | Einen Ort beschreiben | Describing a place",
"Les Conservatoire et Jardin botaniques de Genève conservent l'un des plus grands herbiers du monde. | Der Botanische Garten von Genf besitzt eine der größten Sammlungen getrockneter Pflanzen der Welt. | Geneva's botanical garden holds one of the largest herbaria in the world.", """
le paysage | die Landschaft | ce que l'on voit de la nature autour de soi | the landscape
l'arrière-plan (m.) | der Hintergrund | la partie la plus éloignée d'une image | the background
le premier plan | der Vordergrund | la partie la plus proche d'une image | the foreground
s'étendre | sich erstrecken | occuper un certain espace | to stretch out
entourer | umgeben | être autour de | to surround
se dresser | sich erheben | être debout, être haut | to rise up
le sentier | der Pfad | un petit chemin | the path
étroit | schmal | qui n'est pas large | narrow
désert | menschenleer | où il n'y a personne | deserted
sombre | dunkel | où il y a peu de lumière | dark
éblouissant | blendend | si lumineux qu'il fait mal aux yeux | dazzling
paisible | friedlich | calme et tranquille | peaceful
menaçant | bedrohlich | qui fait peur, qui annonce un danger | threatening
l'odeur (f.) | der Geruch | ce que l'on sent avec le nez | the smell
le bruit | das Geräusch / der Lärm | ce que l'on entend | the noise
à perte de vue | so weit das Auge reicht | aussi loin que l'on peut voir | as far as the eye can see
""", """
Au loin, une chaîne de montagnes se dresse à l'horizon. | In der Ferne erhebt sich am Horizont eine Bergkette. | In the distance, a mountain range rises on the horizon.
Un sentier étroit traverse la forêt sombre. | Ein schmaler Pfad führt durch den dunklen Wald. | A narrow path crosses the dark forest.
Les champs s'étendent à perte de vue. | Die Felder erstrecken sich, so weit das Auge reicht. | The fields stretch as far as the eye can see.
Ce lieu paisible devient peu à peu menaçant. | Dieser friedliche Ort wird allmählich bedrohlich. | This peaceful place gradually becomes threatening.
Une odeur de pluie montait du jardin désert. | Ein Geruch von Regen stieg aus dem menschenleeren Garten auf. | A smell of rain rose from the deserted garden.
""")
P('h1c', 1, 'Bains des Pâquis', "Parler de poésie | Über Gedichte sprechen | Talking about poetry",
"Les Bains des Pâquis se trouvent sur une jetée du lac. On s'y baigne en été et on y va au sauna en hiver. | Die Bains des Pâquis liegen auf einem Steg im See. Im Sommer badet man dort, im Winter geht man in die Sauna. | The Bains des Pâquis are on a jetty in the lake. People swim there in summer and use the sauna in winter.", """
le poète | der Dichter | une personne qui écrit des poèmes | the poet
le recueil | die Sammlung | un livre qui réunit plusieurs poèmes ou nouvelles | the collection
le refrain | der Kehrreim | des vers répétés après chaque strophe | the refrain
la rime | der Reim | le même son à la fin de deux vers | the rhyme
le rythme | der Rhythmus | le mouvement régulier des sons | the rhythm
lyrique | lyrisch / gefühlvoll | qui exprime des sentiments personnels | lyrical
célébrer | feiern / rühmen | dire du bien avec admiration | to celebrate
se lamenter | klagen | exprimer sa tristesse à voix haute | to lament
l'image poétique (f.) | das dichterische Bild | une comparaison ou une métaphore qui fait voir | the poetic image
la beauté | die Schönheit | le caractère de ce qui est beau | beauty
faner | verwelken | perdre sa fraîcheur, en parlant d'une fleur | to wither
la jeunesse | die Jugend | le temps où l'on est jeune | youth
la vieillesse | das Alter | le temps où l'on est vieux | old age
le soupir | der Seufzer | une respiration forte qui montre la tristesse ou l'amour | the sigh
réciter | aufsagen | dire un texte par cœur | to recite
la sonorité | der Klang | la qualité des sons d'un mot | the sound quality
""", """
Le poète compare la jeunesse à une fleur. | Der Dichter vergleicht die Jugend mit einer Blume. | The poet compares youth to a flower.
Ce recueil célèbre la beauté de la nature. | Diese Sammlung rühmt die Schönheit der Natur. | This collection celebrates the beauty of nature.
Les sonorités douces créent une impression de calme. | Die sanften Klänge erzeugen einen Eindruck von Ruhe. | The soft sounds create an impression of calm.
Le refrain donne au poème le rythme d'une chanson. | Der Kehrreim gibt dem Gedicht den Rhythmus eines Liedes. | The refrain gives the poem the rhythm of a song.
Elle récite le sonnet sans regarder sa feuille. | Sie sagt das Sonett auf, ohne auf ihr Blatt zu schauen. | She recites the sonnet without looking at her sheet.
""")
P('h1d', 1, 'Bibliothèque de la Cité', "Résumer et rendre compte | Zusammenfassen und berichten | Summarising and reporting",
"La Bibliothèque de la Cité, dans la Vieille-Ville, fait partie des bibliothèques municipales de Genève. | Die Bibliothèque de la Cité in der Altstadt gehört zu den Stadtbibliotheken von Genf. | The Bibliothèque de la Cité in the Old Town is one of Geneva's municipal libraries.", """
l'essentiel (m.) | das Wesentliche | ce qui est le plus important | the essential point
l'idée principale (f.) | der Hauptgedanke | l'idée la plus importante d'un texte | the main idea
le détail | die Einzelheit | un petit élément, souvent secondaire | the detail
supprimer | streichen / weglassen | enlever | to remove
conserver | behalten | garder | to keep
aborder | ansprechen | commencer à parler d'un sujet | to address (a topic)
constater | feststellen | remarquer un fait | to note
estimer | der Ansicht sein | penser, avoir une opinion | to be of the opinion
souhaiter | wünschen | désirer, vouloir | to wish
mettre en garde contre | warnen vor | avertir d'un danger | to warn against
s'adresser à | sich wenden an | parler à quelqu'un | to address (someone)
le compte rendu | der Bericht | un texte qui présente ce qu'on a lu ou vu | the report
l'éditorial (m.) | der Leitartikel | un article qui donne l'opinion d'un journal | the editorial
le lien | die Verbindung | ce qui unit deux choses | the link
le plan | die Gliederung | l'ordre des parties d'un texte | the plan
la source | die Quelle | l'endroit d'où vient une information | the source
""", """
L'auteur aborde ici un problème de société. | Der Autor spricht hier ein gesellschaftliches Problem an. | Here the author addresses a social problem.
Dans un résumé, on supprime les détails et les exemples. | In einer Zusammenfassung lässt man Einzelheiten und Beispiele weg. | In a summary, you leave out details and examples.
La journaliste met en garde contre les fausses nouvelles. | Die Journalistin warnt vor Falschmeldungen. | The journalist warns against fake news.
Il faut toujours indiquer la source d'une information. | Man muss immer die Quelle einer Information angeben. | You must always give the source of a piece of information.
Il estime que cette mesure est inutile. | Er ist der Ansicht, dass diese Maßnahme unnötig ist. | He believes that this measure is useless.
""")
P('h1e', 1, 'Bourg-de-Four', "L'étrange et la peur | Das Unheimliche und die Angst | The strange and fear",
"La place du Bourg-de-Four, au cœur de la Vieille-Ville, est l'une des plus anciennes places de Genève. | Die Place du Bourg-de-Four im Herzen der Altstadt ist einer der ältesten Plätze Genfs. | The Place du Bourg-de-Four, in the heart of the Old Town, is one of the oldest squares in Geneva.", """
l'étrangeté (f.) | die Seltsamkeit | le caractère de ce qui n'est pas normal | strangeness
le surnaturel | das Übernatürliche | ce qui ne peut pas s'expliquer par la raison | the supernatural
l'angoisse (f.) | die Beklemmung | une grande peur sans cause claire | anguish
l'effroi (m.) | das Entsetzen | une peur très forte | terror
frissonner | schaudern | trembler de froid ou de peur | to shiver
le cauchemar | der Albtraum | un mauvais rêve | the nightmare
le fantôme | das Gespenst | l'apparition d'un mort | the ghost
la folie | der Wahnsinn | la perte de la raison | madness
hésiter | zögern | ne pas savoir quoi choisir ou croire | to hesitate
douter | zweifeln | ne pas être sûr | to doubt
surgir | plötzlich auftauchen | apparaître tout d'un coup | to appear suddenly
disparaître | verschwinden | ne plus être visible | to disappear
l'ombre (f.) | der Schatten | la zone sombre créée par un corps devant la lumière | the shadow
le miroir | der Spiegel | une surface où l'on se voit | the mirror
inquiétant | beunruhigend | qui rend inquiet | disturbing
le malaise | das Unbehagen | un sentiment d'inconfort | unease
""", """
Une ombre inquiétante surgit au fond du couloir. | Ein beunruhigender Schatten taucht plötzlich am Ende des Flurs auf. | A disturbing shadow suddenly appears at the end of the corridor.
Le lecteur hésite entre la folie et le surnaturel. | Der Leser schwankt zwischen Wahnsinn und Übernatürlichem. | The reader hesitates between madness and the supernatural.
Il se réveilla en sursaut après un cauchemar. | Er fuhr nach einem Albtraum aus dem Schlaf. | He woke with a start after a nightmare.
Je doute encore de ce que j'ai vu. | Ich zweifle noch an dem, was ich gesehen habe. | I still doubt what I saw.
Le héros frissonne devant le miroir vide. | Der Held schaudert vor dem leeren Spiegel. | The hero shivers in front of the empty mirror.
""")
P('h2a', 2, 'Cathédrale Saint-Pierre', "La Renaissance et l'humanisme | Renaissance und Humanismus | The Renaissance and humanism",
"Jean Calvin a prêché à la cathédrale Saint-Pierre au seizième siècle. | Johannes Calvin predigte im 16. Jahrhundert in der Kathedrale Saint-Pierre. | John Calvin preached at Saint-Pierre Cathedral in the 16th century.", """
l'humaniste (m.) | der Humanist | un savant de la Renaissance qui étudie l'homme et l'Antiquité | the humanist
l'Antiquité (f.) | die Antike | l'époque des Grecs et des Romains | Antiquity
la Réforme | die Reformation | le mouvement religieux qui crée le protestantisme | the Reformation
l'imprimerie (f.) | der Buchdruck | la technique qui permet de fabriquer des livres | printing
le savoir | das Wissen | l'ensemble des connaissances | knowledge
l'éducation (f.) | die Erziehung / Bildung | l'action de former un enfant ou un jeune | education
la sagesse | die Weisheit | la qualité de celui qui juge et agit bien | wisdom
l'expérience (f.) | die Erfahrung | ce que l'on apprend en vivant | experience
le jugement | das Urteilsvermögen | la capacité de bien penser | judgement
s'interroger sur | sich fragen nach | se poser des questions à propos de | to wonder about
la coutume | der Brauch | une habitude d'un groupe ou d'un peuple | the custom
barbare | barbarisch | cruel ou non civilisé, selon celui qui parle | barbaric
l'amitié (f.) | die Freundschaft | le lien entre deux amis | friendship
la découverte | die Entdeckung | le fait de trouver ce qui était inconnu | the discovery
le Nouveau Monde | die Neue Welt | l'Amérique, pour les Européens de la Renaissance | the New World
la vertu | die Tugend | une qualité morale | virtue
""", """
Montaigne s'interroge sur les coutumes des autres peuples. | Montaigne fragt nach den Bräuchen anderer Völker. | Montaigne wonders about the customs of other peoples.
L'imprimerie permet au savoir de circuler plus vite. | Der Buchdruck verbreitet das Wissen schneller. | Printing allows knowledge to circulate faster.
Les humanistes admirent les auteurs de l'Antiquité. | Die Humanisten bewundern die Autoren der Antike. | The humanists admire the authors of Antiquity.
L'éducation doit former le jugement de l'enfant. | Die Erziehung soll das Urteilsvermögen des Kindes bilden. | Education should form the child's judgement.
Une véritable amitié ne s'explique pas toujours. | Eine echte Freundschaft lässt sich nicht immer erklären. | A true friendship cannot always be explained.
""")
P('h2b', 2, 'Grand Théâtre', "Le destin et la passion | Schicksal und Leidenschaft | Fate and passion",
"Le Grand Théâtre de Genève se trouve à la place de Neuve. On y donne des opéras et des ballets. | Das Grand Théâtre de Genève steht an der Place de Neuve. Dort werden Opern und Ballette gezeigt. | The Grand Théâtre de Genève stands on the Place de Neuve. It stages operas and ballets.", """
la fatalité | das Verhängnis | une force que l'on ne peut pas éviter | fatality
le dilemme | das Dilemma | un choix entre deux solutions douloureuses | the dilemma
la faute | die Schuld / der Fehler | une action mauvaise ou interdite | the fault
coupable | schuldig | qui a commis une faute | guilty
innocent | unschuldig | qui n'a pas commis de faute | innocent
avouer | gestehen | dire une vérité difficile | to confess
l'aveu (m.) | das Geständnis | le fait de dire un secret | the confession
la gloire | der Ruhm | une grande réputation | glory
le sang | das Blut / die Familie | le liquide rouge du corps ; la famille | blood / family
la haine | der Hass | le contraire de l'amour | hatred
le sacrifice | das Opfer | le fait de renoncer à quelque chose d'important | the sacrifice
succomber | erliegen | perdre contre une force ; mourir | to succumb
pâlir | erbleichen | devenir blanc sous l'effet d'une émotion | to turn pale
la vengeance | die Rache | l'action de punir celui qui nous a fait du mal | revenge
la pitié | das Mitleid | la tristesse devant le malheur d'un autre | pity
la crainte | die Furcht | la peur | fear
""", """
L'héroïne avoue une passion interdite. | Die Heldin gesteht eine verbotene Leidenschaft. | The heroine confesses a forbidden passion.
Rodrigue est placé devant un dilemme cruel. | Rodrigue steht vor einem grausamen Dilemma. | Rodrigue faces a cruel dilemma.
Le personnage tragique est à la fois coupable et innocent. | Die tragische Figur ist schuldig und unschuldig zugleich. | The tragic character is both guilty and innocent.
Le spectateur éprouve de la crainte et de la pitié. | Der Zuschauer empfindet Furcht und Mitleid. | The spectator feels fear and pity.
Personne n'échappe à la fatalité dans cette pièce. | In diesem Stück entkommt niemand dem Verhängnis. | No one escapes fate in this play.
""")
P('h2c', 2, 'Place du Molard', "L'homme en société | Der Mensch in der Gesellschaft | People in society",
"La place du Molard était autrefois un port et un marché. Le lac arrivait jusque-là. | Die Place du Molard war früher Hafen und Markt. Der See reichte bis dorthin. | The Place du Molard used to be a port and a market. The lake reached that far.", """
la cour | der Königshof | le roi et les personnes qui vivent autour de lui | the royal court
le courtisan | der Höfling | une personne qui cherche à plaire au roi | the courtier
flatter | schmeicheln | faire des compliments pour obtenir un avantage | to flatter
la vanité | die Eitelkeit | le défaut de celui qui s'admire trop | vanity
l'hypocrisie (f.) | die Heuchelei | le fait de cacher ce que l'on pense vraiment | hypocrisy
le faux dévot | der Frömmler | une personne qui fait semblant d'être très religieuse | the religious hypocrite
la richesse | der Reichtum | le fait de posséder beaucoup | wealth
la pauvreté | die Armut | le fait de manquer d'argent | poverty
paraître | scheinen | donner une impression | to seem
démasquer | entlarven | montrer le vrai visage de quelqu'un | to unmask
le moraliste | der Moralist | un auteur qui observe et critique les mœurs | the moralist
la satire | die Satire | une critique moqueuse | satire
le défaut | die Schwäche im Charakter | le contraire d'une qualité | the flaw
l'honnête homme (m.) | der gebildete Weltmann | l'homme cultivé, poli et mesuré du dix-septième siècle | the cultivated gentleman (17th century)
la mesure | die Mäßigung | l'absence d'excès | moderation
l'orgueil (m.) | der Hochmut | une trop haute opinion de soi | pride
""", """
La Bruyère fait la satire des riches. | La Bruyère verspottet die Reichen. | La Bruyère satirises the rich.
Le courtisan flatte le roi pour obtenir une place. | Der Höfling schmeichelt dem König, um eine Stelle zu bekommen. | The courtier flatters the king to obtain a position.
À la cour, il faut savoir paraître. | Am Hof muss man etwas darstellen können. | At court, you have to know how to keep up appearances.
Dorine démasque l'hypocrisie de Tartuffe. | Dorine entlarvt die Heuchelei von Tartuffe. | Dorine unmasks Tartuffe's hypocrisy.
La fable corrige les défauts des hommes en les amusant. | Die Fabel bessert die Fehler der Menschen, indem sie sie unterhält. | The fable corrects people's faults while amusing them.
""")
P('h2d', 2, 'Uni Dufour', "Penser : les grandes notions | Denken: die großen Begriffe | Thinking: the big ideas",
"L'Université de Genève vient de l'Académie fondée par Calvin en 1559. | Die Universität Genf geht auf die Akademie zurück, die Calvin 1559 gründete. | The University of Geneva goes back to the Academy founded by Calvin in 1559.", """
la nature humaine | die menschliche Natur | ce qui est commun à tous les hommes | human nature
la culture | die Kultur | ce que l'homme apprend et crée | culture
la morale | die Moral | l'ensemble des règles du bien et du mal | morality
la conscience | das Bewusstsein / Gewissen | la connaissance de soi et de ses actes | consciousness / conscience
la sensibilité | die Empfindsamkeit | la capacité de sentir et d'être ému | sensitivity
l'imaginaire (m.) | die Vorstellungswelt | ce qui est créé par l'imagination | the imaginary
le réel | die Wirklichkeit | ce qui existe vraiment | reality
le mythe | der Mythos | un récit ancien qui explique le monde | the myth
le symbole | das Symbol | un objet qui représente une idée | the symbol
la croyance | die Überzeugung | ce que l'on tient pour vrai | belief
la liberté | die Freiheit | le pouvoir de choisir | freedom
la justice | die Gerechtigkeit | le respect du droit de chacun | justice
la grandeur | die Größe | la noblesse morale ; la taille | greatness
la faiblesse | die Schwäche | le manque de force | weakness
le corps et l'esprit | Körper und Geist | les deux parties de l'homme, selon certains philosophes | body and mind
relatif | relativ | qui dépend du point de vue | relative
""", """
Pour Pascal, la grandeur de l'homme vient de sa pensée. | Für Pascal kommt die Größe des Menschen von seinem Denken. | For Pascal, human greatness comes from thought.
Le symbole rend visible une idée abstraite. | Das Symbol macht eine abstrakte Idee sichtbar. | The symbol makes an abstract idea visible.
Ce que nous trouvons normal est souvent relatif. | Was wir normal finden, ist oft relativ. | What we find normal is often relative.
La liberté suppose la responsabilité. | Freiheit setzt Verantwortung voraus. | Freedom implies responsibility.
Le mythe raconte une histoire pour expliquer le monde. | Der Mythos erzählt eine Geschichte, um die Welt zu erklären. | The myth tells a story to explain the world.
""")
P('h2e', 2, 'Île Rousseau', "Exposé et débat | Referat und Debatte | Presentation and debate",
"Une statue de Jean-Jacques Rousseau se trouve sur l'île Rousseau, là où le Rhône quitte le lac. | Auf der Île Rousseau, wo die Rhone den See verlässt, steht eine Statue von Jean-Jacques Rousseau. | A statue of Jean-Jacques Rousseau stands on the Île Rousseau, where the Rhône leaves the lake.", """
l'exposé (m.) | das Referat | une présentation orale sur un sujet | the oral presentation
prendre la parole | das Wort ergreifen | commencer à parler devant les autres | to start speaking
couper la parole | ins Wort fallen | parler avant que l'autre ait fini | to interrupt
partager un avis | eine Meinung teilen | être d'accord avec quelqu'un | to share an opinion
le désaccord | die Uneinigkeit | le fait de ne pas être d'accord | disagreement
préciser | genauer sagen | dire de manière plus exacte | to specify
illustrer | veranschaulichen | rendre clair par un exemple | to illustrate
le support | das Hilfsmittel | un document ou une image qui aide à présenter | the visual aid
la prise de notes | das Mitschreiben | le fait d'écrire l'essentiel en écoutant | note-taking
le débit | das Sprechtempo | la vitesse à laquelle on parle | speaking pace
articuler | deutlich aussprechen | prononcer clairement | to articulate
improviser | improvisieren | parler sans avoir préparé | to improvise
la transition | die Überleitung | une phrase qui relie deux parties | the transition
l'auditoire (m.) | die Zuhörer | les personnes qui écoutent | the audience
rebondir sur | anknüpfen an | reprendre une idée pour aller plus loin | to pick up on
la bibliographie | das Literaturverzeichnis | la liste des livres utilisés | the bibliography
""", """
Je ne partage pas entièrement votre avis. | Ich teile Ihre Meinung nicht ganz. | I do not entirely share your opinion.
Pourriez-vous préciser votre pensée ? | Könnten Sie Ihren Gedanken genauer erklären? | Could you clarify your thinking?
Je voudrais rebondir sur ce que tu viens de dire. | Ich möchte an das anknüpfen, was du gerade gesagt hast. | I would like to pick up on what you have just said.
Mon exposé comporte trois parties. | Mein Referat besteht aus drei Teilen. | My presentation has three parts.
Parlez lentement et regardez votre auditoire. | Sprechen Sie langsam und schauen Sie Ihre Zuhörer an. | Speak slowly and look at your audience.
""")
