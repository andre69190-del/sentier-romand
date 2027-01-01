from litterature import R
PHRASES = [dict(t=t, l=R(l)) for t, l in [
(["Présenter un texte", "Einen Text vorstellen"], """
Cet extrait est tiré de ... | Dieser Auszug stammt aus ...
Dans ce passage, l'auteur évoque ... | In diesem Abschnitt spricht der Autor ... an
Le texte appartient au genre de ... | Der Text gehört zur Gattung ...
La scène se situe au moment où ... | Die Szene spielt in dem Moment, in dem ...
"""),
(["Analyser un procédé", "Ein Stilmittel analysieren"], """
L'auteur emploie une métaphore qui suggère ... | Der Autor verwendet eine Metapher, die ... andeutet
Ce procédé met en valeur ... | Dieses Stilmittel hebt ... hervor
La répétition de ce mot traduit ... | Die Wiederholung dieses Wortes drückt ... aus
On peut y voir une critique de ... | Man kann darin eine Kritik an ... sehen
"""),
(["Introduire un argument", "Ein Argument einführen"], """
Tout d'abord, il convient de souligner que ... | Zunächst ist hervorzuheben, dass ...
Un premier argument réside dans le fait que ... | Ein erstes Argument liegt darin, dass ...
De plus, on constate que ... | Außerdem stellt man fest, dass ...
En effet, ... | Denn / Tatsächlich ...
"""),
(["Donner un exemple", "Ein Beispiel geben"], """
C'est le cas dans « Candide », où ... | Das ist der Fall in „Candide“, wo ...
Prenons l'exemple de ... | Nehmen wir das Beispiel ...
Ainsi, dans cette œuvre, le héros ... | So ... der Held in diesem Werk
Cet exemple montre que ... | Dieses Beispiel zeigt, dass ...
"""),
(["Concéder et nuancer", "Einräumen und differenzieren"], """
Certes, ... ; cependant, ... | Zwar ... ; jedoch ...
S'il est vrai que ..., il n'en reste pas moins que ... | Auch wenn es stimmt, dass ..., bleibt doch, dass ...
Il serait toutefois excessif d'affirmer que ... | Es wäre allerdings übertrieben zu behaupten, dass ...
Cette idée mérite d'être nuancée. | Dieser Gedanke muss differenziert werden.
"""),
(["Passer à la partie suivante", "Zum nächsten Teil überleiten"], """
Si ..., nous verrons à présent que ... | Während ..., werden wir nun sehen, dass ...
Après avoir étudié ..., il faut s'interroger sur ... | Nachdem wir ... untersucht haben, müssen wir nach ... fragen
Cependant, cette première approche ne suffit pas. | Dieser erste Zugang reicht jedoch nicht aus.
"""),
(["Conclure", "Abschließen"], """
En définitive, ... | Letztlich ...
Au terme de cette réflexion, on peut affirmer que ... | Am Ende dieser Überlegung kann man sagen, dass ...
Nous avons montré que ... | Wir haben gezeigt, dass ...
On pourrait prolonger cette réflexion en ... | Man könnte diese Überlegung fortsetzen, indem man ...
"""),
]]
SUJETS = []
def S(id, y, typ, sujet, de, mots, prob, plan, intro, para, concl):
    SUJETS.append(dict(id=id, y=y, typ=typ, sujet=sujet, de=de, mots=R(mots), prob=[x.strip() for x in prob.strip().split('\n')],
        plan=[x.strip() for x in plan.strip().split('\n')], intro=[x.strip() for x in intro.strip().split('\n')],
        para=[x.strip() for x in para.strip().split('\n')], concl=concl))
S('tel', 1, 'arg', "Le téléphone portable a-t-il sa place à l'école ?", "Gehört das Handy in die Schule?", """
téléphone portable | un outil, mais aussi une source de distraction | Werkzeug und Ablenkung
avoir sa place | être utile et accepté, sous certaines conditions | nützlich und unter Bedingungen akzeptiert
""", """
Dans quelle mesure le téléphone peut-il aider les élèves sans nuire à leur concentration ?
Quel est le meilleur téléphone portable pour un élève ?
Pourquoi les jeunes aiment-ils leur téléphone ?
""", """
Certes, le téléphone est un outil utile pour apprendre.
Cependant, il distrait les élèves et peut nuire à la vie de classe.
Il a donc sa place, à condition que son usage soit limité et encadré.
""", """
Aujourd'hui, la plupart des élèves possèdent un téléphone portable.
On peut donc se demander s'il a sa place à l'école.
Dans quelle mesure peut-il aider les élèves sans nuire à leur concentration ?
Nous verrons d'abord ses avantages, puis ses dangers, avant de proposer des règles.
""", """
Tout d'abord, le téléphone peut être un outil d'apprentissage.
En effet, il donne accès rapidement à un dictionnaire ou à des documents.
Par exemple, un élève allophone peut vérifier le sens d'un mot pendant une lecture.
Le téléphone favorise donc l'autonomie, lorsque l'enseignant en autorise l'usage.
""", "En définitive, le téléphone n'est ni un ennemi ni un miracle : tout dépend des règles que l'école fixe.")
S('voyage', 2, 'gen', "Les voyages forment la jeunesse. Que pensez-vous de cette affirmation ?", "„Reisen bildet die Jugend.“ Was halten Sie von dieser Behauptung?", """
voyages | un déplacement, mais aussi une rencontre avec l'autre | Ortswechsel, aber auch Begegnung
former | instruire et aider à devenir adulte | bilden und erwachsen werden lassen
jeunesse | l'âge des découvertes et des choix | Alter der Entdeckungen und Entscheidungen
""", """
Suffit-il de voyager pour devenir plus mûr et plus ouvert ?
Quels sont les plus beaux pays pour les jeunes ?
Combien coûte un voyage à l'étranger ?
""", """
Le voyage ouvre l'esprit et rend plus autonome.
Pourtant, on peut voyager sans rien apprendre, par exemple en touriste pressé.
C'est donc le regard du voyageur, plus que la distance, qui forme la jeunesse.
""", """
De nombreux jeunes rêvent de partir après leurs études.
Selon un proverbe bien connu, les voyages forment la jeunesse.
Suffit-il cependant de voyager pour devenir plus mûr et plus ouvert ?
Nous étudierons les bienfaits du voyage, puis ses limites, et enfin les conditions d'un voyage formateur.
""", """
Le voyage oblige d'abord à remettre en question ses habitudes.
En effet, celui qui part découvre d'autres manières de vivre et de penser.
Ainsi, Candide perd peu à peu sa naïveté au fil de ses voyages.
Le contact avec l'inconnu peut donc développer l'esprit critique.
""", "Au terme de cette réflexion, on peut affirmer que le voyage forme la jeunesse lorsqu'il s'accompagne de curiosité et de réflexion.")
S('rire', 2, 'gen', "Peut-on rire de tout ?", "Darf man über alles lachen?", """
peut-on | a-t-on le droit ? est-ce possible ? | Darf man? Ist es möglich?
rire de | rire à propos de quelque chose, mais aussi se moquer | über etwas lachen, aber auch verspotten
tout | même les sujets graves : la mort, la religion, le malheur | auch ernste Themen
""", """
Le rire doit-il avoir des limites, ou est-il une liberté nécessaire ?
Quels sont les films les plus drôles ?
Comment raconter une bonne blague ?
""", """
Le rire est une liberté : il permet de critiquer et de supporter le malheur.
Néanmoins, il peut blesser et humilier les plus faibles.
On peut donc rire de beaucoup de choses, mais pas dans n'importe quelle intention ni avec n'importe qui.
""", """
Du théâtre de Molière aux humoristes actuels, le rire accompagne la vie en société.
Mais peut-on rire de tout ?
Il s'agit de savoir si le rire doit avoir des limites ou s'il est une liberté nécessaire.
Après avoir défendu le rire comme liberté, nous examinerons ses dangers, puis nous chercherons une juste mesure.
""", """
Le rire possède en premier lieu une fonction critique.
En effet, il permet de dénoncer un défaut sans faire de longs discours.
Dans « L'Avare », Molière rend ainsi ridicule un père qui préfère l'argent à ses enfants.
Rire d'un vice aide donc à le reconnaître et à le combattre.
""", "En définitive, la question n'est pas seulement de quoi l'on rit, mais aussi dans quel but et aux dépens de qui.")
S('progres', 3, 'gen', "Le progrès technique rend-il l'homme plus heureux ?", "Macht der technische Fortschritt den Menschen glücklicher?", """
progrès technique | des inventions qui changent la vie quotidienne | Erfindungen, die den Alltag verändern
rendre | être la cause de, transformer | bewirken, machen
heureux | plus que le confort : un état durable de satisfaction | mehr als Komfort: dauerhafte Zufriedenheit
""", """
Le confort apporté par la technique suffit-il à créer un bonheur durable ?
Quelles sont les dernières inventions ?
La technique existait-elle au Moyen Âge ?
""", """
Le progrès technique améliore les conditions de vie et la santé.
Toutefois, il crée de nouvelles dépendances et de nouvelles inégalités.
Le bonheur dépend finalement de l'usage que l'homme fait de la technique.
""", """
Depuis la révolution industrielle, les machines ont transformé notre quotidien.
On associe souvent ce progrès technique à une vie meilleure.
Mais le confort suffit-il à créer un bonheur durable ?
Nous rappellerons les apports du progrès, puis ses effets négatifs, avant de réfléchir à son usage.
""", """
Cependant, le progrès peut aussi asservir l'homme.
En effet, la machine impose parfois son rythme à celui qui l'utilise.
Dans « Germinal », Zola montre ainsi des mineurs écrasés par une industrie qui les épuise.
Une société techniquement avancée peut donc rester profondément injuste.
""", "En somme, la technique offre des moyens, mais elle ne choisit pas les buts : c'est à l'homme de donner un sens au progrès.")
S('instruire', 3, 'lit', "La littérature doit-elle avant tout divertir le lecteur ?", "Soll Literatur den Leser vor allem unterhalten?", """
doit-elle | a-t-elle pour mission ? | Ist es ihre Aufgabe?
avant tout | en premier lieu, plus que toute autre chose | in erster Linie
divertir | amuser, mais aussi détourner des soucis | unterhalten, auch von Sorgen ablenken
""", """
Le plaisir est-il le but de la littérature, ou un moyen de faire réfléchir ?
Quel est le livre le plus vendu en Suisse ?
Faut-il lire des livres sur papier ou sur écran ?
""", """
La littérature procure d'abord un plaisir : celui de l'histoire et de la langue.
Mais elle a aussi pour rôle d'instruire et de critiquer.
Les grandes œuvres unissent les deux : elles font réfléchir parce qu'elles plaisent.
""", """
Au XVIIe siècle, les auteurs classiques voulaient « plaire et instruire ».
On peut alors se demander si la littérature doit avant tout divertir.
Le plaisir est-il son but, ou un moyen de faire réfléchir ?
Nous étudierons le plaisir de lire, puis la fonction critique des œuvres, et enfin leur union.
""", """
La littérature unit souvent le plaisir et la réflexion.
En effet, un récit amusant retient l'attention et rend l'idée plus facile à comprendre.
Dans « Le Corbeau et le Renard », La Fontaine fait d'abord sourire, puis il énonce une leçon sur la flatterie.
Le divertissement devient donc un moyen d'instruire.
""", "En définitive, divertir n'est pas le contraire d'instruire : le plaisir de la lecture ouvre souvent la voie à la réflexion.")
S('heros', 4, 'lit', "Un personnage de roman doit-il être un modèle pour plaire au lecteur ?", "Muss eine Romanfigur ein Vorbild sein, um dem Leser zu gefallen?", """
personnage de roman | un être de papier, créé par l'auteur | vom Autor geschaffene Figur
modèle | un exemple à imiter, par ses qualités | nachahmenswertes Vorbild
plaire | intéresser, émouvoir, faire réfléchir | interessieren, bewegen, zum Denken bringen
""", """
L'intérêt d'un personnage vient-il de ses vertus ou de sa complexité ?
Quel est le personnage le plus célèbre de la littérature ?
Combien de personnages faut-il dans un roman ?
""", """
Un héros exemplaire peut faire rêver et donner envie de l'imiter.
Néanmoins, des personnages faibles ou immoraux nous fascinent aussi.
Ce qui plaît, c'est surtout un personnage complexe, qui éclaire la condition humaine.
""", """
Des chevaliers du Moyen Âge aux antihéros modernes, les personnages ont beaucoup changé.
On peut se demander si un personnage doit être un modèle pour plaire au lecteur.
Son intérêt vient-il de ses vertus ou de sa complexité ?
Nous verrons l'attrait du héros exemplaire, puis celui des personnages imparfaits, avant d'étudier leur complexité.
""", """
Cependant, un personnage imparfait peut toucher davantage le lecteur.
En effet, ses faiblesses le rapprochent de nous et le rendent vraisemblable.
Emma Bovary, chez Flaubert, se trompe et s'endette, mais ses rêves déçus nous émeuvent.
Le lecteur n'admire pas toujours le personnage : il cherche aussi à le comprendre.
""", "En somme, le personnage de roman plaît moins par sa perfection que par la vérité humaine qu'il révèle.")
S('engage', 4, 'lit', "L'écrivain doit-il s'engager dans les débats de son temps ?", "Muss sich ein Schriftsteller in die Debatten seiner Zeit einmischen?", """
l'écrivain | un artiste, mais aussi un citoyen | Künstler und Bürger
s'engager | prendre position publiquement, par ses œuvres ou ses actes | öffentlich Stellung beziehen
son temps | son époque et ses conflits | seine Epoche und ihre Konflikte
""", """
La littérature perd-elle sa liberté ou trouve-t-elle son sens dans l'engagement ?
Quels écrivains ont reçu un prix ?
Les écrivains gagnent-ils assez d'argent ?
""", """
L'écrivain dispose d'une voix publique qu'il peut mettre au service d'une cause.
Pourtant, l'art risque de devenir un simple instrument de propagande.
L'œuvre peut agir sur le monde par sa forme même, sans donner de leçon directe.
""", """
En 1898, Zola publie « J'accuse...! » pour défendre un innocent, le capitaine Dreyfus.
Cet exemple célèbre invite à se demander si l'écrivain doit s'engager dans les débats de son temps.
La littérature perd-elle sa liberté ou trouve-t-elle son sens dans l'engagement ?
Nous examinerons la force de l'engagement, puis ses risques, et enfin le pouvoir propre de l'œuvre.
""", """
L'écrivain peut mettre sa parole au service de la justice.
En effet, sa notoriété lui permet d'être entendu par un large public.
Voltaire a ainsi défendu la mémoire de Jean Calas, victime de l'intolérance religieuse.
L'engagement donne donc à l'écriture une portée concrète.
""", "En définitive, aucun écrivain n'est obligé de s'engager, mais toute grande œuvre transforme notre regard sur le monde.")
ROLES_INTRO = [["l'accroche", "der Einstieg"], ["le sujet", "das Thema"], ["la problématique", "die Leitfrage"], ["l'annonce du plan", "die Ankündigung des Aufbaus"]]
ROLES_PARA = [["l'idée", "die Idee"], ["l'explication", "die Erklärung"], ["l'exemple", "das Beispiel"], ["le bilan", "das Fazit"]]
ROLES_PLAN = [["thèse", "These"], ["antithèse", "Gegenthese"], ["synthèse", "Synthese"]]
CHECK = {'diss': R("""
Mon introduction contient une accroche, le sujet, la problématique et le plan. | Meine Einleitung enthält Einstieg, Thema, Leitfrage und Aufbau.
Chaque paragraphe développe une seule idée. | Jeder Absatz entwickelt nur eine Idee.
Chaque idée est illustrée par un exemple précis. | Zu jeder Idee gibt es ein genaues Beispiel.
J'ai relié mes idées avec des connecteurs variés. | Ich habe meine Ideen mit verschiedenen Verbindungswörtern verknüpft.
Ma conclusion répond à la problématique. | Mein Schluss beantwortet die Leitfrage.
J'ai relu les accords et les temps des verbes. | Ich habe Angleichungen und Zeiten geprüft.
"""), 'expl': R("""
J'ai présenté l'auteur, l'œuvre et le passage. | Ich habe Autor, Werk und Abschnitt vorgestellt.
J'ai formulé une problématique. | Ich habe eine Leitfrage formuliert.
J'ai cité le texte entre guillemets. | Ich habe den Text in Anführungszeichen zitiert.
J'ai nommé les procédés. | Ich habe die Stilmittel benannt.
J'ai expliqué l'effet de chaque procédé. | Ich habe die Wirkung jedes Stilmittels erklärt.
J'ai écrit au présent. | Ich habe im Präsens geschrieben.
""")}
