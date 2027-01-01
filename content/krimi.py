# Krimi in acht Folgen (Version 0.5): eigene Geschichte. Das Museum und alle Figuren sind erfunden, die Orte in Genf sind echt.
# Reihenfolge der Folgen und Fragen nie ändern, nur hinten anhängen. Letzte Spalte immer Englisch.
from j12_wort import R, e
FOLGEN = []
def K(t, txt, gloss, q, clue):
    a = R(t)[0]; c = R(clue)[0]; g = R(gloss); Q = R(q)
    e(a[1], a[2]); e(c[1], c[2])
    for z in g: e(z[2], z[3])
    for z in Q: e(z[4], z[5])
    FOLGEN.append(dict(t=a[:2], txt=txt.strip(), gloss=[z[:3] for z in g], clue=c[:2],
        q=[dict(q=z[0], a=z[1], o=[k.strip() for k in z[2].split(' ; ')], w=[z[3], z[4]]) for z in Q]))

K("La vitrine vide | Die leere Vitrine | The empty display case", """
Nora a dix-sept ans et vit à Genève depuis un an. Le samedi, elle aide au Petit Musée du Temps, dans la Vieille-Ville. Ce matin-là, la directrice, Mme Rochat, l'attend devant la porte, toute pâle.

« L'Heure bleue a disparu », dit-elle.

L'Heure bleue est une montre ancienne, la pièce la plus précieuse du musée. Dans la salle, la vitrine est vide. Pourtant, le verre n'est pas cassé et la serrure est intacte. Quelqu'un a donc utilisé la clé.

Sur le velours, il y a un petit papier plié. Nora le lit à voix basse : « Je reviendrais la chercher quand l'eau touchera le ciel. »

« Hier soir, à dix-huit heures, la montre était encore là, explique Mme Rochat. À dix-neuf heures, elle n'y était plus. Et quatre personnes seulement ont une clé ou connaissent sa cachette. »
""", """
la vitrine | un meuble en verre pour montrer des objets | der Glaskasten | the display case
la serrure | on y met la clé | das Schloss | the lock
intact | qui n'est pas abîmé | unbeschädigt | undamaged
le velours | un tissu très doux | der Samt | the velvet
la cachette | un endroit secret | das Versteck | the hiding place
""", """
Qu'est-ce qui a disparu ? | une montre ancienne | un tableau ; une lettre | « L'Heure bleue est une montre ancienne. » | „L'Heure bleue“ ist eine alte Uhr. | “L'Heure bleue” is an old watch.
Pourquoi Nora pense-t-elle à une clé ? | La serrure est intacte. | La porte est ouverte. ; Le verre est cassé. | Rien n'est cassé. | Nichts ist aufgebrochen. | Nothing has been broken.
Quand la montre a-t-elle disparu ? | entre 18 h et 19 h | pendant la nuit ; le samedi matin | À 18 h elle était là, à 19 h elle n'y était plus. | Um 18 Uhr war sie noch da, um 19 Uhr nicht mehr. | It was there at 6 p.m. and gone by 7 p.m.
Complétez : « À dix-neuf heures, la montre ___ déjà disparu. » | avait | a ; aurait | Action terminée avant 19 h : plus-que-parfait. | Vor 19 Uhr abgeschlossen: Plusquamperfekt. | Completed before 7 p.m.: pluperfect.
""", "La personne avait la clé, ou savait où elle était cachée. | Die Person hatte den Schlüssel oder kannte sein Versteck. | The person had the key or knew where it was hidden.")

K("Quatre suspects | Vier Verdächtige | Four suspects", """
Nora appelle son ami Malik, qui adore les énigmes. Ensemble, ils interrogent les quatre personnes.

Mme Rochat, la directrice, affirme qu'elle était dans son bureau. « J'ai téléphoné à Zurich jusqu'à dix-huit heures trente », dit-elle.

Léon Vidal, le guide, hausse les épaules. « Moi, j'ai pris le tram 12 pour Carouge à dix-huit heures quinze. »

Clara Simon, la stagiaire, a les yeux fatigués. « Je travaillais à la bibliothèque, aux Bastions. Je prépare un mémoire sur les horlogers genevois. »

M. Berger, un riche collectionneur, sourit poliment. « À dix-huit heures trente, je me promenais au bord du lac. J'ai admiré le Jet d'eau pendant un bon quart d'heure. »

Malik note tout dans un carnet. « L'un d'eux ment, murmure-t-il. Peut-être même plusieurs. »
""", """
une énigme | un problème difficile à résoudre | das Rätsel | the riddle
interroger | poser des questions à quelqu'un | befragen | to question
hausser les épaules | faire un geste pour dire « je ne sais pas » | mit den Schultern zucken | to shrug
la stagiaire | une jeune femme qui apprend un métier | die Praktikantin | the intern
l'horloger (m.) | il fabrique et répare des montres | der Uhrmacher | the watchmaker
le carnet | un petit cahier | das Notizbuch | the notebook
""", """
Qui dit avoir pris le tram ? | Léon Vidal | M. Berger ; Clara Simon | « J'ai pris le tram 12 pour Carouge. » | Léon Vidal sagt, er sei mit der Linie 12 gefahren. | Léon Vidal says he took tram 12.
Que fait Clara au musée ? | un stage | des visites guidées ; des achats | Clara est « la stagiaire ». | Clara macht dort ein Praktikum. | Clara is doing an internship there.
Que faisait M. Berger selon lui ? | Il regardait le Jet d'eau. | Il téléphonait. ; Il lisait. | « J'ai admiré le Jet d'eau. » | Er sagt, er habe den Jet d'eau bewundert. | He says he was admiring the Jet d'eau.
Mettez au discours indirect : « Je travaillais. » → Clara dit qu'elle ___. | travaillait | travaillais ; travaillera | Je → elle : la terminaison change. | „Je“ wird zu „elle“: Die Endung ändert sich. | “Je” becomes “elle”: the ending changes.
""", "Quatre personnes, quatre alibis. Au moins un est faux. | Vier Personen, vier Alibis. Mindestens eines ist falsch. | Four people, four alibis. At least one is false.")

K("Un soir de bise | Ein Abend mit Bise | An evening of north wind", """
Le lendemain, Nora et Malik marchent jusqu'au lac. Un vieux pêcheur répare son filet près de la jetée.

« Vendredi soir ? répond-il. Ah, quelle bise ! Mon chapeau s'est envolé. Et bien sûr, ils avaient arrêté le Jet d'eau. Ils l'arrêtent toujours quand le vent est trop fort. »

Nora regarde Malik. M. Berger n'a donc pas pu admirer le Jet d'eau pendant un quart d'heure !

Ils le retrouvent dans un café de la place du Molard. D'abord, le collectionneur se fâche. Puis il baisse la voix.

« C'est vrai, j'ai menti. Je suis allé au musée à dix-huit heures quarante. Mme Rochat voulait me vendre la montre en secret. Le musée n'a plus d'argent. Mais quand elle a ouvert la porte de la salle, la vitrine était déjà vide. Je vous le jure ! »
""", """
la bise | un vent froid du nord-est, typique de Genève | kalter Nordostwind in Genf | the cold north-east wind in Geneva
le filet | il sert à attraper des poissons | das Netz | the net
la jetée | un mur qui avance dans l'eau | der Steg / die Mole | the jetty
s'envoler | partir dans l'air | wegfliegen | to fly away
se fâcher | se mettre en colère | wütend werden | to get angry
jurer | promettre que c'est vrai | schwören | to swear
""", """
Pourquoi M. Berger n'a-t-il pas pu voir le Jet d'eau ? | Il était arrêté à cause du vent. | Il faisait nuit. ; Il était en réparation. | « Ils l'arrêtent toujours quand le vent est trop fort. » | Bei starkem Wind wird er abgestellt. | It is switched off in strong wind.
Pourquoi M. Berger était-il au musée ? | pour acheter la montre | pour voler la montre ; pour visiter une salle | Mme Rochat voulait la lui vendre. | Mme Rochat wollte sie ihm verkaufen. | Mme Rochat wanted to sell it to him.
Que voit-on à 18 h 40 ? | La vitrine est déjà vide. | La montre est encore là. ; La porte est cassée. | Le vol a eu lieu avant 18 h 40. | Der Diebstahl geschah vor 18:40 Uhr. | The theft happened before 6.40 p.m.
Complétez : « S'il ___ beau, le Jet d'eau aurait fonctionné. » | avait fait | ferait ; fait | Si + plus-que-parfait, conditionnel passé. | Si + Plusquamperfekt, dann Conditionnel passé. | Si + pluperfect, then past conditional.
""", "M. Berger a menti, mais la montre avait déjà disparu à 18 h 40. | M. Berger hat gelogen, aber um 18:40 Uhr war die Uhr schon weg. | M. Berger lied, but the watch was already gone by 6.40 p.m.")

K("Le secret de la directrice | Das Geheimnis der Direktorin | The director's secret", """
Mme Rochat est assise devant une pile de factures. Quand Nora prononce le nom de Berger, elle ferme les yeux.

« Oui, j'allais la vendre, avoue-t-elle. Le toit fuit, le chauffage est mort, et personne ne nous aide. J'avais honte. Mais je n'ai pas volé ma propre montre ! »

Malik demande qui savait où se trouvait la clé.

« Léon et Clara. Elle est cachée dans la vieille horloge de l'entrée. »

Avant de partir, Nora remarque une étiquette posée près de la vitrine : « L'Heure bleue. Montre de la maison Delorme, 1911. » Quelqu'un a tracé au crayon, tout doucement, un petit point d'interrogation à côté du nom Delorme.

« C'est vous ? » demande Nora.

La directrice secoue la tête, étonnée. « Non. Je ne l'avais jamais vu. »
""", """
la facture | un papier qui dit combien il faut payer | die Rechnung | the bill
fuir (le toit fuit) | laisser passer l'eau | undicht sein | to leak
avoir honte | se sentir mal à cause d'une faute | sich schämen | to be ashamed
l'étiquette (f.) | un petit papier avec des informations | das Schildchen | the label
tracer | dessiner une ligne | zeichnen | to draw
secouer la tête | dire non avec la tête | den Kopf schütteln | to shake one's head
""", """
Pourquoi Mme Rochat voulait-elle vendre la montre ? | Le musée manque d'argent. | Elle déteste la montre. ; Elle veut partir en voyage. | Le toit fuit et le chauffage ne marche plus. | Das Dach ist undicht, die Heizung kaputt: Es fehlt Geld. | The roof leaks and the heating is broken: there is no money.
Où est cachée la clé ? | dans une vieille horloge | dans un livre ; sous un tapis | « Dans la vieille horloge de l'entrée. » | In der alten Uhr am Eingang. | In the old clock by the entrance.
Que doute la personne qui a écrit au crayon ? | que Delorme ait fait la montre | que la montre soit bleue ; que le musée soit ouvert | Le point d'interrogation est à côté du nom. | Das Fragezeichen steht neben dem Namen Delorme. | The question mark is next to the name Delorme.
Complétez : « C'est la clé ___ tout le monde parle. » | dont | que ; qui | Parler de → dont. | Parler de → dont. | Parler de → dont.
""", "Quelqu'un doute que la maison Delorme ait fabriqué la montre. | Jemand bezweifelt, dass das Haus Delorme die Uhr gemacht hat. | Someone doubts that the firm Delorme made the watch.")

K("Le billet de tram | Das Tramticket | The tram ticket", """
À Carouge, Léon Vidal arrose ses plantes sur un petit balcon. Il a l'air nerveux.

« Votre billet de tram, vous l'avez encore ? » demande Malik.

Le guide fouille dans sa veste et tend un papier froissé. Nora lit l'heure : 18 h 47. Pas 18 h 15.

« Bon, d'accord, soupire-t-il. J'étais au sous-sol. Je répare la grande pendule le soir, sans le dire, parce que la directrice trouve que c'est du temps perdu. »

« Avez-vous entendu quelque chose ? »

Léon réfléchit. « Oui. Vers dix-huit heures vingt, des pas légers dans l'escalier. Des pas rapides, comme ceux de quelqu'un de jeune. Et puis une voix qui chantonnait une vieille chanson. J'ai cru que c'était la radio. »
""", """
arroser | donner de l'eau aux plantes | gießen | to water
fouiller | chercher partout | durchsuchen | to rummage
froissé | qui n'est plus lisse | zerknittert | crumpled
soupirer | respirer fort parce qu'on est triste ou fatigué | seufzen | to sigh
le sous-sol | l'étage sous la maison | das Untergeschoss | the basement
chantonner | chanter doucement | vor sich hin summen | to hum
""", """
Que prouve le billet de tram ? | Léon est parti plus tard qu'il ne l'a dit. | Léon n'a pas pris le tram. ; Léon habite en France. | 18 h 47, et non 18 h 15. | Er fuhr um 18:47 Uhr, nicht um 18:15 Uhr. | He left at 6.47 p.m., not 6.15 p.m.
Que faisait Léon au sous-sol ? | Il réparait une pendule. | Il cachait la montre. ; Il écoutait la radio. | « Je répare la grande pendule le soir. » | Er repariert abends heimlich die große Uhr. | He secretly repairs the big clock in the evenings.
Comment étaient les pas ? | légers et rapides | lourds et lents ; irréguliers | « Des pas légers », « des pas rapides ». | Leichte, schnelle Schritte. | Light, quick footsteps.
Complétez : « Les pas que Léon a ___ étaient légers. » | entendus | entendu ; entendue | Le complément « que » (les pas) est avant : accord. | „Que“ (les pas) steht davor: Angleichung. | “Que” (les pas) comes before: agreement.
""", "Vers 18 h 20, une personne jeune et légère était dans l'escalier. | Gegen 18:20 Uhr war eine junge Person mit leichtem Schritt auf der Treppe. | At about 6.20 p.m. a young person with a light step was on the stairs.")

K("La faute | Der Fehler | The mistake", """
Le soir, Nora relit le petit papier : « Je reviendrais la chercher quand l'eau touchera le ciel. »

« Il y a une faute ! » s'écrie-t-elle soudain. « Il faut écrire "reviendrai", sans s. C'est un futur, pas un conditionnel. »

Malik ouvre les messages que les quatre suspects ont envoyés au musée cette semaine.

Mme Rochat : « Je vous répondrai lundi. »
Léon Vidal : « Je fermerai la porte à dix-huit heures. »
Clara Simon : « Je finirais l'inventaire demain matin, c'est promis. »
M. Berger : « Je passerai vendredi, comme convenu. »

Nora pose son doigt sur l'écran. Son cœur bat plus vite. Elle a enfin trouvé. Mais une question demeure : pourquoi cette personne a-t-elle écrit qu'elle reviendrait chercher la montre ?
""", """
s'écrier | dire très fort, avec émotion | ausrufen | to exclaim
soudain | tout à coup | plötzlich | suddenly
l'inventaire (m.) | la liste de tous les objets | die Bestandsliste | the inventory
c'est promis | je le promets | versprochen | I promise
comme convenu | comme nous l'avons décidé | wie vereinbart | as agreed
demeurer | rester | bleiben | to remain
""", """
Quelle est la bonne forme dans le petit mot ? | Je reviendrai la chercher. | Je reviendrais la chercher. ; Je reviendrait la chercher. | « Quand l'eau touchera » : futur, donc -ai. | Der Nebensatz steht im Futur, also -ai. | The clause is in the future tense, so -ai.
Qui fait la même faute ? | Clara Simon | Mme Rochat ; Léon Vidal | « Je finirais l'inventaire demain » devrait être « je finirai ». | „Je finirais“ müsste „je finirai“ heißen. | “Je finirais” should be “je finirai”.
Comment reconnaître le futur ? | On peut le remplacer par « nous reviendrons ». | On peut le remplacer par « nous reviendrions ». ; Il finit toujours par -s. | Nous reviendrons = futur ; nous reviendrions = conditionnel. | Ersetze durch „nous“: reviendrons ist Futur, reviendrions Conditionnel. | Replace with “nous”: reviendrons is future, reviendrions conditional.
Que peut signifier « quand l'eau touchera le ciel » ? | quand le Jet d'eau fonctionnera de nouveau | quand il neigera ; quand le lac sera vide | Le Jet d'eau monte vers le ciel. | Der Jet d'eau steigt in den Himmel. | The Jet d'eau rises into the sky.
""", "L'auteur du petit mot confond le futur et le conditionnel. | Wer den Zettel schrieb, verwechselt Futur und Conditionnel. | Whoever wrote the note confuses the future and the conditional.")

K("L'accusation | Die Anklage | The accusation", """
Dimanche, à quinze heures, tout le monde est réuni dans la salle de la vitrine. Dehors, le vent est tombé.

Nora ouvre son carnet et résume l'enquête.

« La serrure est intacte : la personne connaissait donc la cachette de la clé. À dix-huit heures vingt, Léon a entendu des pas jeunes et légers. À dix-huit heures quarante, la vitrine était vide. Quelqu'un doutait du nom Delorme. Et le petit mot contient une faute très particulière. »

Le silence est total. M. Berger regarde ses chaussures. Léon croise les bras. Mme Rochat serre un mouchoir. Clara fixe la fenêtre, d'où l'on devine, au loin, une fine colonne blanche au-dessus des toits.

« Je sais qui a pris L'Heure bleue », dit Nora.

Et vous, le savez-vous ?
""", """
réunir | mettre ensemble | versammeln | to gather
l'enquête (f.) | la recherche de la vérité | die Ermittlung | the investigation
douter de | ne pas croire entièrement | bezweifeln | to doubt
serrer | tenir très fort | fest drücken | to clutch
fixer | regarder sans bouger les yeux | anstarren | to stare at
deviner | voir à peine ; trouver sans savoir | erahnen | to make out
""", """
Qui a pris la montre ? | Clara Simon | Mme Rochat ; Léon Vidal ; M. Berger | La clé, les pas, le doute et la faute mènent à elle. | Schlüssel, Schritte, Zweifel und Fehler führen zu ihr. | The key, the steps, the doubt and the mistake lead to her.
Quelle preuve est la plus solide ? | la même faute dans deux textes | le chapeau du pêcheur ; les plantes de Léon | On peut comparer les deux textes. | Man kann beide Texte vergleichen. | The two texts can be compared.
Quel indice fait penser à une raison personnelle ? | le point d'interrogation sur l'étiquette | le tram de 18 h 47 ; les factures | Quelqu'un conteste le nom du fabricant. | Jemand bestreitet den Namen des Herstellers. | Someone disputes the maker's name.
Complétez : « ___ M. Berger ait menti, il est innocent. » | Bien que | Parce que ; Dès que | Concession + subjonctif. | Einräumung + Subjonctif. | Concession + subjunctive.
""", "Quatre indices mènent à la même personne. | Vier Hinweise führen zur selben Person. | Four clues lead to the same person.")

K("L'Heure bleue | L'Heure bleue | L'Heure bleue", """
« C'est moi », dit Clara avant que Nora ne prononce son nom.

Elle demande aux autres de la suivre. Sur la jetée, le Jet d'eau touche de nouveau le ciel. Clara soulève une pierre et sort une petite boîte bleue.

« Mon arrière-grand-père était horloger. Il travaillait pour Delorme, qui signait les montres des autres. Dans ma famille, tout le monde connaissait cette histoire, mais personne ne nous croyait. »

Elle ouvre le boîtier avec une lame fine. À l'intérieur, on lit, en lettres minuscules : « A. Simon, pour Élise, 1911 ».

« Je ne voulais pas la vendre. Je voulais la photographier en pleine lumière et la rapporter. Ensuite, la bise s'est levée et j'ai eu peur de revenir. »

Mme Rochat reste longtemps silencieuse. Puis elle sourit. Le lendemain, une nouvelle étiquette est posée dans la vitrine : « L'Heure bleue. Montre d'Auguste Simon, 1911. » Les journaux en parlent, les visiteurs arrivent, et le toit sera bientôt réparé.

Nora, elle, corrige une dernière fois le petit mot : elle efface le s.
""", """
soulever | lever un peu | anheben | to lift
l'arrière-grand-père (m.) | le père du grand-père | der Urgroßvater | the great-grandfather
signer | écrire son nom sur une œuvre | signieren | to sign
le boîtier | la partie extérieure d'une montre | das Gehäuse | the case
minuscule | très petit | winzig | tiny
effacer | faire disparaître ce qui est écrit | ausradieren | to erase
""", """
Pourquoi Clara a-t-elle pris la montre ? | pour prouver qui l'avait fabriquée | pour la vendre à M. Berger ; pour se venger de Léon | « Je ne voulais pas la vendre. » | Sie wollte beweisen, wer sie gebaut hat. | She wanted to prove who had made it.
Que trouve-t-on dans la montre ? | le nom d'Auguste Simon et une dédicace | une carte de Genève ; une clé | « A. Simon, pour Élise, 1911 ». | Den Namen A. Simon und eine Widmung. | The name A. Simon and a dedication.
Qu'est-ce qui change au musée ? | l'étiquette de la montre | la directrice ; l'adresse | Le vrai nom est enfin indiqué. | Endlich steht der richtige Name da. | The right name is shown at last.
Pourquoi Nora efface-t-elle le s ? | pour écrire le futur : je reviendrai | pour écrire le passé ; pour cacher une preuve | Je reviendrai : futur, sans s. | „Je reviendrai“ ist Futur, ohne s. | “Je reviendrai” is the future, without an s.
""", "Affaire résolue : Auguste Simon a fabriqué L'Heure bleue. | Fall gelöst: Auguste Simon hat L'Heure bleue gebaut. | Case solved: Auguste Simon made L'Heure bleue.")
