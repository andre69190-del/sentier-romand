# Ausbau Jahr 1 und 2, Version 0.2: gemeinfreie Textauszüge, mit Online-Ausgaben verglichen (28.12.2026).
from j12_wort import R, e
TEXTES = []
def X(id, y, auteur, titre, date, vers, ctx, txt, gloss, q, an, modele, oral):
    c = R(ctx)[0]; e(c[1], c[2]); g = R(gloss); Q = R(q); A = R(an)
    for z in g: e(z[1], z[3])
    for z in Q: e(z[3], z[4])
    for z in A: e(z[4], z[5])
    sp = lambda s: [k.strip() for k in s.split(' ; ')]
    TEXTES.append(dict(id=id, y=y, auteur=auteur, titre=titre, date=date, vers=vers, ctx=c[:2], txt=txt.strip(), gloss=[z[:3] for z in g],
        q=[dict(q=z[0], a=z[1], o=sp(z[2]), de=z[3]) for z in Q], an=[dict(c=z[0], p=z[1], a=z[2], o=sp(z[3]), de=z[4]) for z in A], modele=modele, oral=R(oral)))
X('villon', 1, 'François Villon', "La Ballade des pendus (début et refrain)", 'vers 1462', 1,
"Villon, poète et condamné, fait parler des hommes pendus. Ils demandent la pitié des vivants. Orthographe modernisée. | Villon, Dichter und Verurteilter, lässt Gehängte sprechen. Sie bitten die Lebenden um Mitleid. Rechtschreibung modernisiert. | Villon, poet and convict, gives a voice to hanged men. They ask the living for pity. Spelling modernised.", """
Frères humains, qui après nous vivez,
N'ayez les cœurs contre nous endurcis,
Car, si pitié de nous pauvres avez,
Dieu en aura plus tôt de vous mercis.

[...]

Mais priez Dieu que tous nous veuille absoudre !
""", """
endurci | verhärtet | devenu dur, sans pitié | hardened
mercis | Erbarmen | ici : la pitié, le pardon (sens ancien) | mercy
absoudre | lossprechen | pardonner les fautes | to absolve
n'ayez | habt nicht | ici : n'ayez pas (langue ancienne) | do not have
""", """
Qui parle dans ce poème ? | des hommes pendus | un juge ; un prêtre | „Nous“ sind die Gehängten. | “Nous” are the hanged men.
À qui s'adressent-ils ? | à tous les vivants | au roi ; à leurs parents | „Frères humains, qui après nous vivez“. | “Frères humains, qui après nous vivez”.
Que demandent-ils ? | la pitié et la prière | de l'argent ; la vengeance | „Pitié“ und „priez Dieu“. | “Pitié” and “priez Dieu”.
Quelle forme poétique est-ce ? | une ballade avec refrain | un sonnet ; une fable | Der letzte Vers kehrt wieder. | The last line keeps coming back.
""", """
« Frères humains » | l'apostrophe | Elle crée un lien entre les morts et les vivants. | Elle montre le mépris des morts. ; Elle présente deux frères réels. | Die Anrede verbindet Tote und Lebende. | The form of address links the dead and the living.
« Mais priez Dieu que tous nous veuille absoudre » | le refrain à l'impératif | Il insiste sur la demande de pardon pour tous. | Il interdit la prière. ; Il annonce une fête. | Der wiederholte Aufruf betont die Bitte um Vergebung. | The repeated appeal stresses the plea for forgiveness.
""", "Dès le premier vers, Villon crée une proximité entre les morts et les vivants. L'apostrophe « Frères humains » rappelle que les condamnés appartiennent à la même humanité que les lecteurs. L'impératif « N'ayez les cœurs contre nous endurcis » leur demande de la pitié. Enfin, le refrain élargit la prière à « tous ». Le poème devient ainsi une leçon de fraternité devant la mort.", """
Pourquoi le poète fait-il parler des morts ? | Cela rend l'appel plus frappant : les morts avertissent les vivants, qui mourront aussi.
En quoi ce poème appartient-il au Moyen Âge ? | Il a la forme d'une ballade, et la foi, la mort et le pardon de Dieu y occupent une place centrale.
""")
X('ronsard', 1, 'Pierre de Ronsard', "Ode à Cassandre (première et dernière strophes)", '1553', 1,
"Ronsard, poète de la Pléiade, invite une jeune fille à regarder une rose. | Ronsard, ein Dichter der Pléiade, lädt eine junge Frau ein, eine Rose anzuschauen. | Ronsard, a poet of the Pléiade, invites a young woman to look at a rose.", """
Mignonne, allons voir si la rose
Qui ce matin avait déclose
Sa robe de pourpre au soleil,
A point perdu cette vesprée
Les plis de sa robe pourprée,
Et son teint au vôtre pareil.

[...]

Donc, si vous me croyez, mignonne,
Tandis que votre âge fleuronne
En sa plus verte nouveauté,
Cueillez, cueillez votre jeunesse :
Comme à cette fleur, la vieillesse
Fera ternir votre beauté.
""", """
mignonne | Liebste | mot tendre pour une jeune femme | darling
déclore | öffnen | ouvrir (mot ancien) | to open
la vesprée | der Abend | le soir (mot ancien) | the evening
le teint | die Gesichtsfarbe | la couleur du visage | the complexion
fleuronner | blühen | fleurir (mot ancien) | to blossom
ternir | verblassen | perdre son éclat | to fade
""", """
À quoi la jeune femme est-elle comparée ? | à une rose | au soleil ; à une robe | Beide sind schön und jung. | Both are beautiful and young.
Qu'arrive-t-il à la rose le soir ? | Elle perd sa beauté. | Elle devient plus belle. ; Elle est offerte. | Die Rose steht für die Vergänglichkeit. | The rose stands for transience.
Quel conseil donne le poète ? | profiter de sa jeunesse | travailler davantage ; cueillir des fruits | „Cueillez votre jeunesse“: Nutze den Tag. | “Cueillez votre jeunesse”: seize the day.
Quel vers Ronsard utilise-t-il ? | l'octosyllabe | l'alexandrin ; le décasyllabe | Acht Silben. | Eight syllables.
""", """
« Cueillez, cueillez votre jeunesse » | la métaphore et la répétition de l'impératif | Elles pressent la jeune femme de profiter du présent. | Elles lui interdisent d'aimer. ; Elles décrivent un travail au jardin. | Bild und Wiederholung drängen: Nutze den Tag. | Image and repetition urge her to seize the day.
« Sa robe de pourpre » | la personnification de la rose | Elle rapproche la fleur et la jeune femme. | Elle critique le luxe. ; Elle décrit un vêtement réel. | Die Rose trägt ein Kleid wie eine Frau. | The rose wears a dress like a woman.
""", "Ronsard utilise la rose comme une image de la jeunesse. La personnification « sa robe de pourpre » rapproche la fleur de la jeune femme. Dans la dernière strophe, le connecteur « Donc » introduit la leçon : l'impératif répété « Cueillez, cueillez » invite à profiter du présent. La comparaison finale avec la fleur rappelle que la beauté disparaît. Le compliment amoureux devient ainsi une réflexion sur le temps.", """
Qu'est-ce que le thème du « carpe diem » ? | C'est l'invitation à profiter du jour présent, car la vie est courte. L'expression vient du poète latin Horace.
Le poète est-il désintéressé ? | Pas vraiment. Le conseil est aussi une stratégie de séduction : il invite la jeune femme à aimer maintenant.
""")
X('labe', 1, 'Louise Labé', "Sonnets, VIII (deux quatrains)", '1555', 1,
"Louise Labé, poétesse de Lyon, décrit les effets contradictoires de l'amour. | Louise Labé, Dichterin aus Lyon, beschreibt die widersprüchlichen Wirkungen der Liebe. | Louise Labé, a poet from Lyon, describes the contradictory effects of love.", """
Je vis, je meurs ; je me brûle et me noie ;
J'ai chaud extrême en endurant froidure :
La vie m'est et trop molle et trop dure.
J'ai grands ennuis entremêlés de joie.

Tout à un coup je ris et je larmoie,
Et en plaisir maint grief tourment j'endure ;
Mon bien s'en va, et à jamais il dure ;
Tout en un coup je sèche et je verdoie.
""", """
se noyer | ertrinken | mourir dans l'eau | to drown
endurer | ertragen | supporter une douleur | to endure
la froidure | die Kälte | le froid (mot ancien) | the cold
l'ennui (m.) | tiefer Kummer | ici : un grand chagrin (sens ancien) | deep sorrow
larmoyer | weinen | pleurer | to weep
maint grief tourment | manche schwere Qual | beaucoup de douleurs graves | many a grievous torment
verdoyer | grünen | devenir vert, reprendre vie | to turn green
""", """
Quel est le thème du poème ? | les contradictions de l'amour | une maladie ; un voyage en mer | Liebe macht zugleich glücklich und unglücklich. | Love brings joy and pain at once.
Qui parle ? | une femme amoureuse | un médecin ; un soldat | Hier spricht das Ich der Dichterin. | The poet speaks in the first person.
Que signifie « ennuis » ici ? | de grandes peines | un manque d'activité ; des amis | Früher war das Wort viel stärker. | The word used to be much stronger.
Combien de syllabes a chaque vers ? | dix | huit ; douze | Es sind Zehnsilber. | They are ten-syllable lines.
""", """
« Je vis, je meurs » | l'antithèse | Elle montre un amour qui bouleverse tout. | Elle annonce un crime. ; Elle montre l'indifférence. | Der Gegensatz zeigt den Aufruhr der Gefühle. | The contrast shows emotional turmoil.
« je me brûle et me noie » | l'hyperbole, avec le feu et l'eau | Elle rend la passion physique et violente. | Elle décrit un accident réel. ; Elle fait rire du poète. | Feuer und Wasser machen die Leidenschaft körperlich. | Fire and water make passion physical.
""", "Dans ce sonnet, Louise Labé exprime les contradictions de l'amour. Dès le premier vers, l'antithèse « Je vis, je meurs » résume son trouble. Les images du feu et de l'eau, dans « je me brûle et me noie », donnent à la passion une violence physique. Le rythme rapide des verbes traduit l'instabilité des sentiments. L'amour apparaît donc comme une force qui prive l'être humain de tout repos.", """
En quoi ce poème est-il lyrique ? | Il est écrit à la première personne et il exprime des sentiments intimes et intenses.
Pourquoi est-il important que l'auteur soit une femme ? | Au XVIe siècle, la poésie amoureuse est surtout écrite par des hommes. Louise Labé fait entendre le désir d'une femme.
""")
X('horla', 1, 'Guy de Maupassant', "Le Horla (début, extraits)", '1887', 0,
"Ce récit fantastique a la forme d'un journal intime. Tout commence dans le calme. | Diese fantastische Erzählung hat die Form eines Tagebuchs. Alles beginnt ganz ruhig. | This fantastic tale takes the form of a diary. Everything begins calmly.", """
8 mai. — Quelle journée admirable ! J'ai passé toute la matinée étendu sur l'herbe, devant ma maison, sous l'énorme platane qui la couvre, l'abrite et l'ombrage tout entière.

[...]

12 mai. — J'ai un peu de fièvre depuis quelques jours ; je me sens souffrant, ou plutôt je me sens triste.
""", """
admirable | wunderbar | très beau, que l'on admire | wonderful
étendu | ausgestreckt | allongé | stretched out
le platane | die Platane | un grand arbre | the plane tree
abriter | schützen | protéger | to shelter
la fièvre | das Fieber | une température trop haute du corps | fever
souffrant | unwohl | un peu malade | unwell
""", """
Quelle est la forme du récit ? | un journal intime | une lettre ; une pièce de théâtre | Es gibt Datumsangaben und ein Ich. | There are dates and an “I”.
Comment se sent le narrateur le 8 mai ? | heureux et calme | malade ; furieux | „Quelle journée admirable !“ | “Quelle journée admirable !”
Que se passe-t-il le 12 mai ? | Un malaise apparaît. | Il part en voyage. ; Il se marie. | Fieber und Traurigkeit. | Fever and sadness.
Quel effet produit ce changement ? | Il inquiète le lecteur. | Il fait rire. ; Il termine l'histoire. | Die Ruhe bekommt einen Riss. | The calm begins to crack.
""", """
« la couvre, l'abrite et l'ombrage » | le rythme ternaire | Il crée une impression de protection et de paix. | Il montre une tempête. ; Il décrit une prison. | Drei Verben erzeugen Schutz und Frieden. | Three verbs create protection and peace.
« souffrant, ou plutôt je me sens triste » | la correction (« ou plutôt ») | Elle montre un mal difficile à nommer. | Elle prouve qu'il ment. ; Elle donne un diagnostic médical. | Er findet kein genaues Wort für sein Leiden. | He cannot quite name his trouble.
""", "Le début du « Horla » oppose deux états. Le 8 mai, l'exclamation « Quelle journée admirable ! » et le rythme ternaire « la couvre, l'abrite et l'ombrage » installent la paix. Quatre jours plus tard, la correction « souffrant, ou plutôt [...] triste » révèle un mal difficile à nommer. La forme du journal fait suivre ce changement de l'intérieur. Maupassant prépare ainsi l'hésitation fantastique.", """
Pourquoi choisir la forme du journal intime ? | Le lecteur partage les pensées du narrateur jour après jour, sans savoir s'il est malade, fou ou réellement menacé.
Qu'est-ce que le fantastique ? | C'est l'hésitation entre une explication rationnelle et une explication surnaturelle.
""")
X('dormeur', 1, 'Arthur Rimbaud', "Le Dormeur du val", '1870', 1,
"Rimbaud écrit ce sonnet pendant la guerre de 1870. Lisez jusqu'au dernier vers. | Rimbaud schreibt dieses Sonett während des Krieges von 1870. Lies bis zum letzten Vers. | Rimbaud writes this sonnet during the war of 1870. Read to the very last line.", """
C'est un trou de verdure où chante une rivière
Accrochant follement aux herbes des haillons
D'argent ; où le soleil, de la montagne fière,
Luit : c'est un petit val qui mousse de rayons.

Un soldat jeune, bouche ouverte, tête nue,
Et la nuque baignant dans le frais cresson bleu,
Dort ; il est étendu dans l'herbe, sous la nue,
Pâle dans son lit vert où la lumière pleut.

Les pieds dans les glaïeuls, il dort. Souriant comme
Sourirait un enfant malade, il fait un somme :
Nature, berce-le chaudement : il a froid.

Les parfums ne font pas frissonner sa narine ;
Il dort dans le soleil, la main sur sa poitrine
Tranquille. Il a deux trous rouges au côté droit.
""", """
la verdure | das Grün | les plantes vertes | greenery
les haillons (m.) | die Lumpen | de vieux vêtements déchirés | rags
luire | leuchten | briller | to shine
le cresson | die Kresse | une plante verte qui pousse dans l'eau | watercress
la nue | der Himmel | les nuages, le ciel (poétique) | the sky
le glaïeul | die Gladiole | une haute fleur | the gladiolus
bercer | wiegen | balancer doucement un enfant | to rock
la narine | das Nasenloch | l'ouverture du nez | the nostril
""", """
Quelle impression donne la première strophe ? | une nature vivante et lumineuse | une ville en guerre ; une nuit froide | Fluss, Sonne, Grün. | River, sun, greenery.
Que semble faire le soldat ? | dormir | chanter ; combattre | Das Verb „dormir“ kehrt immer wieder. | The verb “dormir” keeps coming back.
Que découvre-t-on à la fin ? | Le soldat est mort. | Le soldat se réveille. ; Le soldat est un enfant. | Zwei rote Löcher: Schusswunden. | Two red holes: bullet wounds.
Que dénonce le poème ? | l'horreur de la guerre | la paresse des soldats ; la pollution | Ein junger Mann liegt tot in der schönen Natur. | A young man lies dead in beautiful nature.
""", """
« Il a deux trous rouges au côté droit » | la chute | Elle révèle brutalement la mort du soldat. | Elle décrit un uniforme. ; Elle montre qu'il va guérir. | Der letzte Vers enthüllt plötzlich den Tod. | The last line suddenly reveals death.
« Pâle », « il a froid », « enfant malade » | des indices de plus en plus inquiétants | Ils préparent la chute sans la dévoiler. | Ils prouvent que c'est l'hiver. ; Ils rendent le soldat ridicule. | Kleine Hinweise bereiten den Schluss vor. | Small clues prepare the ending.
""", "Rimbaud construit son sonnet sur un contraste. La nature est vivante et lumineuse : la rivière « chante » et la lumière « pleut ». Le soldat semble dormir, mais des indices inquiètent le lecteur : il est « pâle », il « a froid ». Le dernier vers révèle la vérité avec une phrase très simple, « Il a deux trous rouges au côté droit ». Cette chute transforme le tableau paisible en dénonciation de la guerre.", """
Comment Rimbaud prépare-t-il la chute ? | Il répète le verbe « dormir », mais il ajoute des indices de mort : la pâleur, le froid, l'immobilité.
Pourquoi ce poème est-il efficace contre la guerre ? | Il ne fait pas de discours. Il oppose la beauté de la nature à la mort absurde d'un jeune homme.
""")
X('montaigne', 2, 'Michel de Montaigne', "Essais, I, « De l'amitié » (extrait)", '1580-1595', 0,
"Montaigne parle de son ami Étienne de La Boétie, mort jeune. Orthographe modernisée. | Montaigne spricht von seinem jung verstorbenen Freund Étienne de La Boétie. Rechtschreibung modernisiert. | Montaigne speaks of his friend Étienne de La Boétie, who died young. Spelling modernised.", """
Si on me presse de dire pourquoi je l'aimais, je sens que cela ne se peut exprimer, qu'en répondant : « Parce que c'était lui ; parce que c'était moi. »
""", """
presser | drängen | demander avec insistance | to press
cela ne se peut exprimer | das lässt sich nicht ausdrücken | on ne peut pas l'exprimer (ordre ancien) | it cannot be expressed
ne ... que | nur | seulement | only
""", """
De quoi parle Montaigne ? | d'une amitié unique | d'un amour malheureux ; d'une dispute | Es geht um La Boétie. | It is about La Boétie.
Peut-il expliquer cette amitié ? | Non, elle dépasse les raisons. | Oui, par l'intérêt. ; Oui, par la famille. | „Cela ne se peut exprimer“. | “Cela ne se peut exprimer”.
À quel genre appartient le texte ? | l'essai | la comédie ; la fable | Der Autor denkt frei über ein Thema nach. | The author reflects freely on a subject.
Quel mouvement représente Montaigne ? | l'humanisme | le romantisme ; le naturalisme | Der Mensch steht im Mittelpunkt. | The human being is at the centre.
""", """
« Parce que c'était lui ; parce que c'était moi » | le parallélisme | Il place les deux amis à égalité. | Il montre leur rivalité. ; Il explique une cause pratique. | Gleicher Satzbau: Beide Freunde sind gleich wichtig. | Same structure: both friends are equal.
« cela ne se peut exprimer » | l'aveu d'une limite du langage | Il montre la profondeur de cette amitié. | Il montre que l'auteur a oublié. ; Il montre un manque de culture. | Die Freundschaft ist größer als Worte. | The friendship is greater than words.
""", "Montaigne cherche à dire ce qui ne peut pas s'expliquer. Il reconnaît d'abord une limite du langage : « cela ne se peut exprimer ». La réponse qu'il donne ensuite n'est pas une vraie cause, mais un parallélisme : « Parce que c'était lui ; parce que c'était moi ». Les deux amis y occupent la même place. L'amitié repose donc sur la rencontre unique de deux personnes, et non sur l'intérêt.", """
Pourquoi cette phrase est-elle devenue célèbre ? | Elle est très simple et dit pourtant l'essentiel : une véritable amitié n'a pas besoin de raison.
Qu'est-ce qu'un essai chez Montaigne ? | C'est une réflexion libre où l'auteur se prend lui-même comme sujet d'étude pour mieux comprendre l'homme.
""")
X('cid', 2, 'Pierre Corneille', "Le Cid, acte I, scène 6 (début des stances)", '1637', 1,
"Rodrigue doit venger son père. Mais l'offenseur est le père de Chimène, la femme qu'il aime. | Rodrigue soll seinen Vater rächen. Aber der Beleidiger ist der Vater von Chimène, der Frau, die er liebt. | Rodrigue must avenge his father. But the offender is the father of Chimène, the woman he loves.", """
Percé jusques au fond du cœur
D'une atteinte imprévue aussi bien que mortelle,
Misérable vengeur d'une juste querelle,
Et malheureux objet d'une injuste rigueur,
Je demeure immobile, et mon âme abattue
Cède au coup qui me tue.
""", """
percé | durchbohrt | traversé par une arme | pierced
jusques à | bis zu | jusqu'à (forme ancienne) | right to
une atteinte | ein Schlag | ici : un coup | a blow
la querelle | der Streit | ici : une cause à défendre | the quarrel
la rigueur | die Härte | ici : la dureté du sort | harshness
abattu | niedergeschlagen | sans force, découragé | downcast
""", """
Quel est le problème de Rodrigue ? | Il doit choisir entre l'honneur et l'amour. | Il a perdu une bataille. ; Il veut devenir roi. | Rache am Vater der Geliebten. | Revenge on his beloved's father.
Est-il seul en scène ? | Oui, c'est un monologue. | Non, il parle au roi. ; Non, il parle à Chimène. | Die Stanzen sind ein Monolog. | The stances are a monologue.
Est-il vraiment blessé ? | Non, c'est une image de sa douleur. | Oui, par une épée. ; Oui, par une flèche. | Die Wunde ist seelisch. | The wound is emotional.
Quel mot montre qu'il ne peut pas agir ? | immobile | juste ; cœur | „Je demeure immobile“. | “Je demeure immobile”.
""", """
« Percé jusques au fond du cœur » | la métaphore de la blessure | Elle rend la douleur morale presque physique. | Elle raconte un combat réel. ; Elle fait rire le public. | Seelischer Schmerz wird wie eine Wunde gezeigt. | Emotional pain is shown as a wound.
« juste querelle » / « injuste rigueur » | l'antithèse | Elle exprime le conflit entre le devoir et l'amour. | Elle montre que Rodrigue ment. ; Elle décrit deux procès. | Der Gegensatz zeigt Pflicht gegen Liebe. | The contrast shows duty versus love.
""", "Dans ce monologue, Corneille montre un héros paralysé par un dilemme. La métaphore « Percé jusques au fond du cœur » donne à sa douleur la violence d'une blessure. L'antithèse entre « juste querelle » et « injuste rigueur » résume le conflit : l'honneur lui ordonne de se venger, l'amour le lui interdit. L'adjectif « immobile » traduit son impuissance. Le spectateur assiste ainsi à une lutte intérieure.", """
Qu'est-ce qu'un dilemme cornélien ? | C'est un choix impossible entre deux devoirs ou deux sentiments, ici l'honneur et l'amour, où chaque solution fait souffrir.
Quel est l'intérêt des stances ? | Le changement de rythme des vers traduit l'émotion et le trouble du personnage.
""")
X('phedre', 2, 'Jean Racine', "Phèdre, acte I, scène 3 (extrait)", '1677', 1,
"Phèdre avoue à sa nourrice qu'elle aime Hippolyte, le fils de son mari. | Phèdre gesteht ihrer Amme, dass sie Hippolyte liebt, den Sohn ihres Mannes. | Phèdre confesses to her nurse that she loves Hippolyte, her husband's son.", """
Je le vis, je rougis, je pâlis à sa vue ;
Un trouble s'éleva dans mon âme éperdue ;
Mes yeux ne voyaient plus, je ne pouvais parler ;
Je sentis tout mon corps et transir et brûler.
""", """
rougir | erröten | devenir rouge | to blush
le trouble | die Verwirrung | une forte émotion qui fait perdre le calme | turmoil
éperdu | außer sich | bouleversé, qui a perdu le contrôle | distraught
transir | vor Kälte erstarren | être saisi par le froid | to freeze
""", """
Quel moment Phèdre raconte-t-elle ? | sa première rencontre avec Hippolyte | son mariage ; la mort de Thésée | „Je le vis“: der erste Blick. | “Je le vis”: first sight.
Que ressent-elle ? | un coup de foudre qui la rend malade | de la colère ; de l'ennui | Liebe wie eine Krankheit. | Love like an illness.
Pourquoi cet amour est-il interdit ? | Hippolyte est le fils de son mari. | Hippolyte est pauvre. ; Hippolyte est son frère. | Er ist ihr Stiefsohn. | He is her stepson.
Quel temps domine au premier vers ? | le passé simple | le futur ; le conditionnel | Vis, rougis, pâlis: kurze, plötzliche Ereignisse. | Vis, rougis, pâlis: brief, sudden events.
""", """
« Je le vis, je rougis, je pâlis » | le rythme ternaire de verbes très courts | Il traduit la rapidité du coup de foudre. | Il montre son indifférence. ; Il ralentit l'action. | Drei kurze Verben: Alles geht blitzschnell. | Three short verbs: everything happens in a flash.
« et transir et brûler » | l'antithèse du froid et du feu | Elle montre une passion qui détruit le corps. | Elle décrit le climat grec. ; Elle montre qu'elle guérit. | Kälte und Feuer: Die Leidenschaft zerstört sie. | Cold and fire: passion destroys her.
""", "Racine décrit la naissance de l'amour comme une maladie. Les trois verbes courts « Je le vis, je rougis, je pâlis » traduisent la rapidité du coup de foudre. Phèdre perd ensuite l'usage de ses sens : elle ne voit plus et ne peut plus parler. L'antithèse « et transir et brûler » montre un corps livré à des forces contraires. La passion apparaît donc comme une fatalité que l'héroïne subit.", """
En quoi Phèdre est-elle un personnage tragique ? | Elle est victime d'une passion qu'elle n'a pas choisie et dont elle a honte. Elle est à la fois coupable et innocente.
Comment Racine respecte-t-il la bienséance ? | La passion n'est pas montrée sur scène : elle est racontée, dans une langue noble.
""")
X('pascal', 2, 'Blaise Pascal', "Pensées (fragment du « roseau pensant »)", '1670', 0,
"Pascal, savant et philosophe, réfléchit à la faiblesse et à la grandeur de l'homme. | Pascal, Wissenschaftler und Philosoph, denkt über Schwäche und Größe des Menschen nach. | Pascal, scientist and philosopher, reflects on human weakness and greatness.", """
L'homme n'est qu'un roseau, le plus faible de la nature ; mais c'est un roseau pensant. Il ne faut pas que l'univers entier s'arme pour l'écraser : une vapeur, une goutte d'eau suffit pour le tuer. Mais quand l'univers l'écraserait, l'homme serait encore plus noble que ce qui le tue, parce qu'il sait qu'il meurt ; et l'avantage que l'univers a sur lui, l'univers n'en sait rien.
""", """
le roseau | das Schilfrohr | une plante mince qui pousse près de l'eau | the reed
l'univers (m.) | das Universum | tout ce qui existe | the universe
écraser | zerquetschen | détruire en appuyant très fort | to crush
la goutte | der Tropfen | une toute petite quantité de liquide | the drop
quand (+ conditionnel) | selbst wenn | même si | even if
""", """
Pourquoi l'homme est-il un roseau ? | parce qu'il est fragile | parce qu'il est grand ; parce qu'il vit au bord de l'eau | Das Schilf ist schwach und dünn. | The reed is weak and thin.
Qu'est-ce qui fait sa grandeur ? | la pensée | la force ; la richesse | „Un roseau pensant“. | “Un roseau pensant”.
Que sait l'homme, que l'univers ignore ? | qu'il meurt | qu'il est immortel ; que l'eau est dangereuse | Er hat ein Bewusstsein. | He is conscious.
Quel est le type de texte ? | un texte argumentatif | un conte ; une lettre d'amour | These, Beispiel, Begründung. | Thesis, example, reasoning.
""", """
« un roseau pensant » | la métaphore paradoxale | Elle unit la faiblesse et la grandeur de l'homme. | Elle décrit une plante magique. ; Elle montre la force du corps. | Schwach wie Schilf, groß durch Denken. | Weak as a reed, great through thought.
« mais c'est un roseau pensant » | le connecteur d'opposition « mais » | Il fait passer de la faiblesse à la grandeur. | Il ajoute un exemple. ; Il conclut l'histoire. | Es wendet die Schwäche in Größe. | It turns weakness into greatness.
""", "Pascal définit l'homme par un paradoxe. La métaphore du « roseau » souligne d'abord sa fragilité, confirmée par l'exemple de la « goutte d'eau » qui peut le tuer. Cependant, le connecteur « mais » renverse l'argument : ce roseau est « pensant ». L'homme est plus noble que l'univers, car il a conscience de sa mort. Sa grandeur vient donc de la connaissance de sa propre faiblesse.", """
Quelle est la thèse de Pascal ? | L'homme est physiquement faible, mais sa pensée lui donne une dignité supérieure à celle de l'univers.
Quel lien peut-on faire avec le XVIIe siècle ? | Beaucoup d'auteurs de cette époque observent la nature humaine et combattent l'orgueil.
""")
X('giton', 2, 'Jean de La Bruyère', "Les Caractères, portrait de Giton (extraits)", '1688-1696', 0,
"La Bruyère dessine le portrait d'un homme et ne donne la clé qu'à la fin. | La Bruyère zeichnet das Porträt eines Mannes und nennt den Schlüssel erst am Ende. | La Bruyère paints a man's portrait and gives the key only at the end.", """
Giton a le teint frais, le visage plein et les joues pendantes, l'œil fixe et assuré, les épaules larges, l'estomac haut, la démarche ferme et délibérée. [...] Il est riche.
""", """
les joues pendantes | die Hängebacken | des joues lourdes qui tombent | drooping cheeks
assuré | selbstsicher | sûr de soi | self-assured
l'estomac haut | die Brust herausgestreckt | la poitrine en avant | chest thrust out
la démarche | der Gang | la manière de marcher | the walk
délibéré | entschlossen | décidé | determined
""", """
Quelle impression donne Giton ? | un homme sûr de lui | un homme timide ; un homme malade | Fester Blick, breite Schultern, fester Gang. | Steady gaze, broad shoulders, firm walk.
Quelle est la clé du portrait ? | Il est riche. | Il est savant. ; Il est amoureux. | Der letzte Satz erklärt alles. | The last sentence explains everything.
Que critique l'auteur ? | le pouvoir de l'argent en société | la mode des vêtements ; la médecine | Geld gibt ihm seine Sicherheit. | Money gives him his confidence.
Comment appelle-t-on un auteur comme La Bruyère ? | un moraliste | un trouvère ; un surréaliste | Er beobachtet die Sitten. | He observes manners.
""", """
« le teint frais, le visage plein [...], l'œil fixe et assuré » | l'accumulation de détails physiques | Elle montre un homme qui occupe toute la place. | Elle montre sa modestie. ; Elle fait un portrait vague. | Die Aufzählung zeigt einen Mann, der viel Raum einnimmt. | The list shows a man who takes up all the space.
« Il est riche. » | la phrase très courte, en chute | Elle explique d'un coup tout le comportement. | Elle ajoute un détail inutile. ; Elle félicite Giton. | Der kurze Schluss erklärt sein ganzes Verhalten. | The short ending explains all his behaviour.
""", "La Bruyère construit son portrait comme une énigme. Il accumule d'abord des détails physiques : « le visage plein », « les épaules larges », « la démarche ferme ». Tous suggèrent l'assurance d'un homme qui prend beaucoup de place. La dernière phrase, très courte, donne la clé : « Il est riche ». Le lecteur comprend que cette assurance ne vient pas du mérite, mais de l'argent. Le portrait devient ainsi une satire sociale.", """
Pourquoi l'auteur attend-il la fin pour dire que Giton est riche ? | Le lecteur observe d'abord un comportement, puis il en découvre la cause. La critique est plus frappante.
Ce portrait est-il encore actuel ? | Oui, car on peut encore observer que l'argent donne de l'assurance et attire le respect.
""")
