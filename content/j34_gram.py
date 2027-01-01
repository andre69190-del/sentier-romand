# Ausbau Jahr 3 und 4, Version 0.3: Grammatik, Fachbegriffe, Stilmittel. Hängt an die Listen aus j12_gram.py an.
import j12_gram as JG
from j12_wort import R, e
from j12_gram import T
T('condi', 3, "Les emplois du conditionnel | Der Gebrauch des Conditionnel | Uses of the conditional",
"Il exprime une hypothèse, une politesse, une information non confirmée, ou le futur dans le passé : Il a dit qu'il viendrait. | Er drückt eine Annahme, Höflichkeit, eine unbestätigte Nachricht oder die Zukunft aus Sicht der Vergangenheit aus: Il a dit qu'il viendrait. | It expresses a hypothesis, politeness, unconfirmed news, or the future seen from the past: Il a dit qu'il viendrait.", """
Il promit qu'il ___ le lendemain. | reviendrait | reviendra ; revienne | Futur dans le passé. | Zukunft aus Sicht der Vergangenheit. | Future seen from the past.
Selon un journal, le ministre ___ malade (information non confirmée). | serait | soit ; fût | Le conditionnel marque la prudence. | Der Conditionnel zeigt Vorsicht. | The conditional shows caution.
Avec plus de temps, elle ___ un roman entier. | écrirait | écrit ; ait écrit | Hypothèse : si elle avait plus de temps. | Annahme: wenn sie mehr Zeit hätte. | Hypothesis: if she had more time.
Je ___ parler au directeur, s'il vous plaît. | voudrais | veuille ; voulus | Politesse. | Höflichkeit. | Politeness.
S'il avait su la vérité, il ___ . | serait parti | sera parti ; soit parti | Si + plus-que-parfait → conditionnel passé. | Si + Plusquamperfekt → Conditionnel passé. | Si + pluperfect → past conditional.
On ___ croire que l'auteur approuve son personnage. | pourrait | puisse ; put | Pour nuancer une interprétation. | Um eine Deutung vorsichtig zu formulieren. | To qualify an interpretation.
Au cas où il ___, fermez la fenêtre. | pleuvrait | pleuve ; pleut | Au cas où + conditionnel. | Au cas où + Conditionnel. | Au cas où + conditional.
Les témoins affirmaient que la guerre ___ bientôt. | finirait | finira ; finisse | Verbe principal au passé. | Hauptverb in der Vergangenheit. | Main verb in the past.
""")
T('subjp', 3, "Subjonctif présent ou passé | Subjonctif Präsens oder Vergangenheit | Present or past subjunctive",
"Subjonctif présent : action en même temps ou après. Subjonctif passé (aie / sois + participe) : action déjà terminée avant. | Subjonctif présent: Handlung gleichzeitig oder später. Subjonctif passé (aie / sois + Partizip): Handlung schon vorher abgeschlossen. | Present subjunctive: action at the same time or later. Past subjunctive (aie / sois + participle): action already completed.", """
Je suis heureux que tu ___ hier soir. | sois venu | viennes ; es venu | Action terminée avant : subjonctif passé. | Vorher abgeschlossen: Subjonctif passé. | Completed earlier: past subjunctive.
Il faut que vous ___ ce livre pour demain. | lisiez | ayez lu hier ; lisez | Action à venir : subjonctif présent. | Künftige Handlung: Subjonctif présent. | Future action: present subjunctive.
Bien qu'elle ___ toute la nuit, elle est fatiguée. | ait dormi | dorme ; a dormi | Bien que + subjonctif ; action passée. | Bien que + Subjonctif; vergangene Handlung. | Bien que + subjunctive; past action.
C'est le plus beau poème que je ___ . | connaisse | connais ; connaîtrai | Après un superlatif : subjonctif. | Nach Superlativ: Subjonctif. | After a superlative: subjunctive.
Je doute qu'il ___ la vérité dans sa lettre d'hier. | ait dit | dise ; a dit | Douter que + subjonctif ; hier = passé. | Douter que + Subjonctif; gestern = vergangen. | Douter que + subjunctive; yesterday = past.
Elle cherche un ami qui ___ garder un secret. | sache | savait ; saura-t-il | Qualité recherchée, pas encore trouvée. | Gesuchte Eigenschaft, noch nicht gefunden. | A quality sought, not yet found.
Quoi qu'il ___, je le soutiendrai. | fasse | fait ; fera | Quoi que + subjonctif. | Quoi que + Subjonctif. | Quoi que + subjunctive.
Le fait qu'il ___ hier surprend tout le monde. | ait menti | mente ; mentir | Subjonctif passé : hier. | Subjonctif passé: gestern. | Past subjunctive: yesterday.
""")
T('pronav', 3, "Le participe des verbes pronominaux | Das Partizip bei reflexiven Verben | Participles of pronominal verbs",
"Le participe s'accorde si « se » est complément direct : elle s'est lavée. Pas d'accord si « se » est indirect : elles se sont parlé. | Das Partizip wird angeglichen, wenn „se“ direktes Objekt ist: elle s'est lavée. Nicht, wenn „se“ indirekt ist: elles se sont parlé. | The participle agrees if “se” is the direct object: elle s'est lavée. Not if “se” is indirect: elles se sont parlé.", """
Elles se sont ___ pendant des heures. | parlé | parlées ; parlés | Parler à quelqu'un : « se » est indirect. | Parler à jemandem: „se“ ist indirekt. | Parler à someone: “se” is indirect.
Emma s'est ___ dans la forêt. | perdue | perdu ; perdues | « Se » est direct : Emma. | „Se“ ist direkt: Emma. | “Se” is direct: Emma.
Ils se sont ___ des lettres. | écrit | écrits ; écrites | Le complément direct « des lettres » est après. | Das direkte Objekt „des lettres“ steht danach. | The direct object “des lettres” comes after.
Les lettres qu'ils se sont ___ sont belles. | écrites | écrit ; écrits | « Qu' » (les lettres) est avant : accord. | „Qu'“ (die Briefe) steht davor: Angleichung. | “Qu'” (the letters) comes before: agreement.
Elle s'est ___ les mains. | lavé | lavée ; lavées | Le complément direct « les mains » est après. | Das direkte Objekt „les mains“ steht danach. | The direct object “les mains” comes after.
Les deux amants se sont ___ à la gare. | rencontrés | rencontré ; rencontrées | Rencontrer quelqu'un : direct. | Rencontrer jemanden: direkt. | Rencontrer someone: direct.
Les années se sont ___ sans changement. | succédé | succédées ; succédés | Succéder à : « se » est indirect. | Succéder à: „se“ ist indirekt. | Succéder à: “se” is indirect.
Elles se sont ___ de cette histoire. | souvenues | souvenu ; souvenus | Verbe toujours pronominal : accord avec le sujet. | Immer reflexives Verb: Angleichung an das Subjekt. | Always pronominal: agrees with the subject.
""")
T('lequel', 3, "Dont, duquel, auquel, ce dont | Dont, duquel, auquel, ce dont | Dont, duquel, auquel, ce dont",
"Dont remplace « de + nom ». Après une préposition : lequel, laquelle. À + lequel = auquel. De + lequel = duquel, surtout après « au cours de, à côté de ». | Dont ersetzt „de + Nomen“. Nach Präposition: lequel, laquelle. À + lequel = auquel. De + lequel = duquel, vor allem nach „au cours de, à côté de“. | Dont replaces “de + noun”. After a preposition: lequel, laquelle. À + lequel = auquel. De + lequel = duquel, mainly after “au cours de, à côté de”.", """
Le sujet ___ il pense sans cesse l'inquiète. | auquel | dont ; duquel | Penser à → auquel. | Penser à → auquel. | Penser à → auquel.
La scène au cours de ___ il avoue est centrale. | laquelle | dont ; que | Après « au cours de » : laquelle. | Nach „au cours de“: laquelle. | After “au cours de”: laquelle.
C'est exactement ce ___ j'ai besoin. | dont | que ; à quoi | Avoir besoin de → ce dont. | Avoir besoin de → ce dont. | Avoir besoin de → ce dont.
Les moyens ___ il réussit sont discutables. | grâce auxquels | grâce dont ; grâce lesquels | Grâce à + lesquels = grâce auxquels. | Grâce à + lesquels = grâce auxquels. | Grâce à + lesquels = grâce auxquels.
Un auteur ___ les romans sont traduits partout. | dont | que ; duquel les | Les romans de l'auteur → dont. | Die Romane des Autors → dont. | The author's novels → dont.
Le fleuve à côté ___ il a grandi. | duquel | dont ; auquel | À côté de + lequel = duquel. | À côté de + lequel = duquel. | À côté de + lequel = duquel.
Ce ___ l'auteur s'oppose, c'est l'injustice. | à quoi | que ; dont | S'opposer à → ce à quoi. | S'opposer à → ce à quoi. | S'opposer à → ce à quoi.
La lettre dans ___ elle avoue tout a disparu. | laquelle | dont ; que | Préposition « dans » + laquelle. | Präposition „dans“ + laquelle. | Preposition “dans” + laquelle.
""")
T('explet', 3, "Le « ne » sans négation | Das „ne“ ohne Verneinung | “Ne” without negation",
"Après avant que, à moins que, craindre que, plus ... que, un « ne » peut apparaître. Il ne nie rien et reste facultatif. | Nach avant que, à moins que, craindre que, plus ... que kann „ne“ stehen. Es verneint nichts und ist freiwillig. | After avant que, à moins que, craindre que, plus ... que, “ne” may appear. It negates nothing and is optional.", """
« Partons avant qu'il ne pleuve. » Cela veut dire : ___ | Partons avant la pluie. | Partons s'il ne pleut pas. ; Partons après la pluie. | « Ne » n'est pas une négation ici. | „Ne“ ist hier keine Verneinung. | “Ne” is not a negation here.
« Je crains qu'il ne vienne. » Il va peut-être ___. | venir | rester chez lui ; oublier | La peur porte sur sa venue. | Die Angst betrifft sein Kommen. | The fear is that he will come.
« Je crains qu'il ne vienne pas. » Je voudrais ___. | qu'il vienne | qu'il reste absent ; qu'il parte | « Ne ... pas » est une vraie négation. | „Ne ... pas“ ist eine echte Verneinung. | “Ne ... pas” is a true negation.
« Il est plus riche qu'il ne le dit. » Il dit qu'il est ___. | moins riche | plus riche ; très riche | La réalité dépasse ses paroles. | Die Wirklichkeit übertrifft seine Worte. | Reality exceeds his words.
À moins qu'il ___ malade, il viendra. | ne soit | n'est ; ne sera | À moins que (+ ne) + subjonctif. | À moins que (+ ne) + Subjonctif. | À moins que (+ ne) + subjunctive.
« Il ne cesse de parler. » Il parle ___. | sans arrêt | jamais ; rarement | Avec cesser, oser, pouvoir, « ne » seul nie. | Bei cesser, oser, pouvoir verneint „ne“ allein. | With cesser, oser, pouvoir, “ne” alone negates.
« Je n'ose le dire. » signifie : ___ | Je n'ose pas le dire. | Je le dis souvent. ; J'ose le dire. | Négation littéraire sans « pas ». | Literarische Verneinung ohne „pas“. | Literary negation without “pas”.
« Il n'a ni ami ni maison. » Il a ___. | aucun des deux | un ami seulement ; les deux | Ni ... ni : double négation. | Ni ... ni: weder ... noch. | Ni ... ni: neither ... nor.
""")
T('adjpl', 3, "La place de l'adjectif change le sens | Die Stellung des Adjektivs ändert den Sinn | Adjective position changes meaning",
"Avant le nom, le sens est souvent figuré ; après le nom, il est concret : un grand homme (célèbre), un homme grand (de haute taille). | Vor dem Nomen ist der Sinn oft übertragen, danach konkret: un grand homme (berühmt), un homme grand (groß gewachsen). | Before the noun the meaning is often figurative; after it, concrete: un grand homme (famous), un homme grand (tall).", """
Un homme célèbre et admirable est « ___ ». | un grand homme | un homme grand ; un homme de taille | Avant le nom : sens figuré. | Vor dem Nomen: übertragener Sinn. | Before the noun: figurative.
Un homme sans argent est « ___ ». | un homme pauvre | un pauvre homme ; un homme pauvrement | Après le nom : sens concret. | Nach dem Nomen: konkreter Sinn. | After the noun: concrete.
« Un pauvre homme » est quelqu'un qui ___. | fait pitié | n'a pas de travail ; est jeune | Avant le nom : pitié. | Vor dem Nomen: Mitleid. | Before the noun: pity.
« Mon ancienne école » est une école où je ___. | n'étudie plus | vais encore ; veux aller | Avant : qui ne l'est plus. | Davor: ehemalig. | Before: former.
« Un château ancien » est un château ___. | très vieux | que j'ai vendu ; moderne | Après : qui a beaucoup d'années. | Danach: sehr alt. | After: very old.
« Ma propre chambre » est une chambre ___. | qui est à moi | bien nettoyée ; toute neuve | Propre avant : qui m'appartient. | Propre davor: eigen. | Propre before: own.
« Un certain charme » signifie : ___ | un peu de charme | un charme sans aucun doute ; aucun charme | Certain avant : indéfini. | Certain davor: unbestimmt. | Certain before: indefinite.
« Une preuve certaine » est une preuve ___. | sûre | possible ; quelconque | Certain après : sûr. | Certain danach: sicher. | Certain after: sure.
""")
T('paron', 3, "Les mots que l'on confond | Leicht verwechselbare Wörter | Easily confused words",
"Certains mots se ressemblent, mais ont un sens différent : éminent / imminent, collision / collusion, conjecture / conjoncture. | Manche Wörter sehen ähnlich aus, bedeuten aber Verschiedenes: éminent / imminent, collision / collusion, conjecture / conjoncture. | Some words look alike but differ in meaning: éminent / imminent, collision / collusion, conjecture / conjoncture.", """
Le danger est ___ : il va arriver très bientôt. | imminent | éminent ; immanent | Éminent : remarquable. | Éminent heißt „herausragend“. | Éminent means “outstanding”.
Ce mot fait ___ à un mythe grec. | allusion | illusion ; élision | Illusion : fausse apparence. | Illusion heißt „Täuschung“. | Illusion means “false appearance”.
L'auteur critique la société de manière ___, sans le dire clairement. | implicite | explicite ; illicite | Explicite : dit clairement. | Explicite heißt „ausdrücklich“. | Explicite means “stated clearly”.
Ce témoin est ___ : il dit la vérité. | véridique | verdict ; vertical | Véridique : qui dit vrai. | Véridique heißt „wahrheitsgetreu“. | Véridique means “truthful”.
Il a ___ une peine de prison. | encouru | accouru ; parcouru | Encourir une peine : risquer une peine. | Encourir une peine: eine Strafe riskieren. | Encourir une peine: to face a penalty.
Le roman ___ une impression de tristesse. | dégage | engage ; déguise | Dégager une impression. | Dégager une impression: einen Eindruck vermitteln. | Dégager une impression: to give off an impression.
La fin du roman est ___ : on peut l'interpréter de deux façons. | ambiguë | ambitieuse ; ambiante | Ambitieux : qui veut réussir. | Ambitieux heißt „ehrgeizig“. | Ambitieux means “ambitious”.
Il faut ___ cette affirmation par une citation. | justifier | rectifier ; gratifier | Justifier : donner des raisons. | Justifier heißt „begründen“. | Justifier means “to give reasons for”.
""")
T('impsub', 4, "Reconnaître l'imparfait du subjonctif | Das Imparfait du subjonctif erkennen | Recognising the imperfect subjunctive",
"Ce temps littéraire se trouve dans les textes anciens : qu'il fût, qu'il eût, qu'il parlât. Aujourd'hui, on dit : qu'il soit, qu'il ait, qu'il parle. | Diese literarische Zeit steht in älteren Texten: qu'il fût, qu'il eût, qu'il parlât. Heute sagt man: qu'il soit, qu'il ait, qu'il parle. | This literary tense appears in older texts: qu'il fût, qu'il eût, qu'il parlât. Today we say: qu'il soit, qu'il ait, qu'il parle.", """
« Il fallait qu'il fût courageux. » En français courant : qu'il ___ courageux. | soit | est ; sera | Fût = être. | Fût kommt von être. | Fût comes from être.
« Bien qu'elle eût peur » = bien qu'elle ___ peur. | ait | a ; aura | Eût = avoir. | Eût kommt von avoir. | Eût comes from avoir.
« Je voulais qu'il parlât. » Le verbe est à l'imparfait du ___. | subjonctif | indicatif ; conditionnel | -ât avec accent circonflexe. | -ât mit Zirkumflex. | -ât with a circumflex.
Quelle forme est un passé simple ? ___ | il fut | qu'il fût ; qu'il soit | Pas d'accent au passé simple. | Kein Akzent im Passé simple. | No accent in the passé simple.
« Il eût aimé partir » signifie : ___ | Il aurait aimé partir. | Il a aimé partir. ; Il aimera partir. | Eût + participe peut valoir un conditionnel passé. | Eût + Partizip kann einen Conditionnel passé ersetzen. | Eût + participle can stand for a past conditional.
« Avant qu'il ne vînt » vient du verbe ___. | venir | voir ; vaincre | Vînt = venir. | Vînt kommt von venir. | Vînt comes from venir.
« Quoiqu'il fît froid » vient du verbe ___. | faire | finir ; fuir | Fît = faire. | Fît kommt von faire. | Fît comes from faire.
Dans votre dissertation, employez plutôt le subjonctif ___. | présent | imparfait ; plus-que-parfait | Il est toujours accepté aujourd'hui. | Das ist heute immer richtig. | It is always accepted today.
""")
T('valpre', 4, "Les valeurs du présent et de l'imparfait | Funktionen von Präsens und Imparfait | Values of the present and the imperfect",
"Présent : d'énonciation (maintenant), de narration (rend le passé vivant), de vérité générale. Imparfait : description, habitude, action en cours. | Präsens: Sprechmoment, Erzählpräsens (macht Vergangenes lebendig), allgemeine Wahrheit. Imparfait: Beschreibung, Gewohnheit, laufende Handlung. | Present: moment of speaking, narrative present (brings the past to life), general truth. Imperfect: description, habit, action in progress.", """
« L'homme n'est qu'un roseau. » Présent de ___. | vérité générale | narration ; futur proche | Valable en tout temps. | Gilt immer. | Always valid.
« Il ouvre la porte. Soudain, un cri retentit », dans un récit au passé : présent de ___. | narration | vérité générale ; politesse | Il rend l'action plus vivante. | Es macht die Handlung lebendiger. | It makes the action more vivid.
« Chaque soir, il marchait au bord du lac. » Imparfait ___. | d'habitude | de politesse ; d'hypothèse | « Chaque soir ». | „Chaque soir“ zeigt Wiederholung. | “Chaque soir” shows repetition.
« Le ciel était gris, l'air ne bougeait pas. » Imparfait de ___. | description | répétition ; politesse | Il présente le décor. | Es zeigt den Hintergrund. | It presents the setting.
« Je t'écris de ma chambre. » Présent ___. | d'énonciation | de vérité générale ; historique | Au moment où l'on parle. | Im Moment des Sprechens. | At the moment of speaking.
« Il lisait quand on frappa. » L'imparfait montre une action ___. | en cours | terminée ; future | Le passé simple l'interrompt. | Das Passé simple unterbricht sie. | The passé simple interrupts it.
Dans une fable, la morale est souvent au présent de ___. | vérité générale | narration ; futur | Elle vaut pour tous. | Sie gilt für alle. | It applies to everyone.
« Si j'étais riche... » L'imparfait exprime ___. | une hypothèse | une habitude ; une description | Si + imparfait. | Si + Imparfait: Annahme. | Si + imperfect: hypothesis.
""")
T('releve', 4, "Mettre en relief | Etwas hervorheben | Emphasis",
"C'est ... qui met en relief le sujet, c'est ... que les autres éléments. Ce qui ..., c'est ... attire l'attention sur une idée. | C'est ... qui hebt das Subjekt hervor, c'est ... que alles andere. Ce qui ..., c'est ... lenkt den Blick auf eine Idee. | C'est ... qui stresses the subject, c'est ... que other elements. Ce qui ..., c'est ... draws attention to an idea.", """
C'est l'orgueil ___ perd le héros. | qui | que ; dont | « L'orgueil » est sujet. | „L'orgueil“ ist Subjekt. | “L'orgueil” is the subject.
C'est dans la solitude ___ il trouve la paix. | qu' | où ; dont il | C'est + complément + que. | C'est + Ergänzung + que. | C'est + complement + que.
___ frappe le lecteur, c'est le silence. | Ce qui | Ce que ; Ce dont | Sujet de « frappe ». | Subjekt von „frappe“. | Subject of “frappe”.
___ l'auteur dénonce, c'est l'hypocrisie. | Ce que | Ce qui ; Ce dont | Complément direct de « dénonce ». | Direktes Objekt von „dénonce“. | Direct object of “dénonce”.
___ il est question ici, c'est de la liberté. | Ce dont | Ce que ; Ce qui | Il est question de. | Il est question de. | Il est question de.
C'est de cette erreur ___ vient le drame. | que | dont ; d'où | Pas « c'est de ... dont ». | Nicht „c'est de ... dont“. | Not “c'est de ... dont”.
Quelle phrase met « Hugo » en relief ? ___ | C'est Hugo qui écrit ces vers. | Hugo écrit ces vers. ; Ces vers sont écrits. | C'est ... qui. | C'est ... qui. | C'est ... qui.
Non seulement il ment, ___ il accuse un innocent. | mais encore | et aussi que ; ou bien | Non seulement ... mais encore. | Non seulement ... mais encore: nicht nur, sondern auch. | Non seulement ... mais encore: not only, but also.
""")
T('citer', 4, "Intégrer une citation | Ein Zitat einbauen | Integrating a quotation",
"La phrase complète, avec la citation, doit rester correcte. Mettez entre crochets ce que vous changez : « [il] » ; coupez avec [...]. | Der ganze Satz mit Zitat muss korrekt bleiben. Änderungen in eckige Klammern: „[il]“; Auslassungen mit [...]. | The whole sentence, with the quotation, must stay correct. Put changes in square brackets: “[il]”; mark cuts with [...].", """
Quelle phrase est correcte ? ___ | Le poète dit que le jour « sera comme la nuit ». | Le poète dit que « Triste, et le jour pour moi ». ; Le poète « sera comme la nuit » dit. | La phrase entière se lit bien. | Der ganze Satz liest sich richtig. | The whole sentence reads correctly.
Pour changer « je » en « il » dans une citation, on écrit ___. | [il] | (il) ; *il* | Les crochets montrent la modification. | Eckige Klammern zeigen die Änderung. | Square brackets show the change.
Après deux-points, une citation complète commence par ___. | une majuscule | une minuscule ; un tiret | Il déclare : « Je pars. » | Beispiel: Il déclare : « Je pars. » | Example: Il déclare : « Je pars. »
Une citation doit toujours être suivie d'___. | une analyse | une autre citation ; un résumé de l'histoire | Elle ne prouve rien toute seule. | Allein beweist sie nichts. | On its own it proves nothing.
Pour citer deux vers à la suite, on les sépare par ___. | une barre oblique | un point ; deux-points | Vers 1 / Vers 2. | Vers 1 / Vers 2. | Line 1 / Line 2.
« Comme l'___ l'adjectif "pâle", le soldat est mort. » | indique | indiquent ; indiqué | Le sujet est « l'adjectif ». | Das Subjekt ist „l'adjectif“. | The subject is “l'adjectif”.
Quelle introduction est la plus précise ? ___ | La métaphore « mes ailes » suggère | On voit que l'auteur dit ; Il y a une phrase qui est | Nommez le procédé et l'effet. | Nenne Stilmittel und Wirkung. | Name the device and the effect.
Copier une phrase d'un livre sans guillemets est ___. | un plagiat | une allusion ; un pastiche | Il faut toujours citer la source. | Man muss immer die Quelle nennen. | You must always cite the source.
""")
T('connec', 4, "Des connecteurs précis | Genaue Verbindungswörter | Precise connectors",
"Or introduit un fait qui change le raisonnement. En effet explique. D'ailleurs ajoute un argument. Toutefois corrige. | Or bringt eine Tatsache, die die Überlegung verändert. En effet erklärt. D'ailleurs fügt ein Argument hinzu. Toutefois schränkt ein. | Or introduces a fact that changes the reasoning. En effet explains. D'ailleurs adds an argument. Toutefois qualifies.", """
Tous les hommes sont mortels. ___ Socrate est un homme. Donc Socrate est mortel. | Or | Car ; Ou | Étape du raisonnement. | Schritt im Gedankengang. | A step in the reasoning.
Le narrateur n'est pas fiable. ___, il se contredit deux fois. | En effet | Or ; Toutefois | Il explique ce qui précède. | Erklärt das Vorherige. | Explains what precedes.
___ que l'œuvre choque, elle fait réfléchir. | Outre | Malgré ; Faute | Outre que : en plus. | Outre que: abgesehen davon, dass. | Outre que: in addition to the fact that.
___ d'être un héros, Meursault semble indifférent à tout. | Loin | À force ; Afin | Loin de : pas du tout. | Loin de: weit davon entfernt. | Loin de: far from.
Le poème paraît simple ; ___, sa structure est complexe. | en réalité | par exemple ; de même | Opposition entre apparence et réalité. | Gegensatz zwischen Schein und Wirklichkeit. | Contrast between appearance and reality.
Hugo défend les misérables ; ___, Zola décrit les mineurs. | de même | en revanche ; néanmoins | Ressemblance. | Ähnlichkeit. | Similarity.
___ de preuves, on ne peut pas conclure. | Faute | Grâce ; À cause | Faute de : parce qu'il manque. | Faute de: mangels. | Faute de: for lack of.
Il a tant souffert ___ il ne croit plus à rien. | qu' | car ; pour qu' | Tant ... que : conséquence. | Tant ... que: so sehr, dass. | Tant ... que: so much that.
""")
T('alleger', 4, "Alléger ses phrases | Sätze einfacher machen | Lightening sentences",
"Évitez trop de « qui », « que », « il y a », « faire ». Utilisez un nom, un adjectif ou un verbe précis. | Vermeide zu viele „qui“, „que“, „il y a“, „faire“. Nimm ein Nomen, ein Adjektiv oder ein genaues Verb. | Avoid too many “qui”, “que”, “il y a”, “faire”. Use a noun, an adjective or a precise verb.", """
« un homme qui ne parle pas beaucoup » → un homme ___ | taciturne | parlant ; bavard | Un adjectif précis suffit. | Ein genaues Adjektiv genügt. | One precise adjective is enough.
« Il y a une opposition entre... » → Une opposition ___ entre... | apparaît | il y a ; est là | Verbe plus précis. | Genaueres Verb. | A more precise verb.
« faire un crime » → ___ un crime | commettre | mettre ; réaliser | Verbe usuel avec « crime ». | Übliches Verb bei „crime“. | The usual verb with “crime”.
« parce qu'il est jaloux » → ___ jalousie | par | pour ; de la | Par + nom : cause. | Par + Nomen: Grund. | Par + noun: cause.
« avoir un rôle » → ___ un rôle | jouer | faire ; donner | Jouer un rôle. | Jouer un rôle: eine Rolle spielen. | Jouer un rôle: to play a part.
« la chose qui est importante » → ___ | l'essentiel | le truc ; la chose importante chose | Un nom suffit. | Ein Nomen genügt. | One noun is enough.
« un roman qui a été écrit par Zola » → un roman ___ Zola | de | à ; avec | La préposition suffit. | Die Präposition genügt. | The preposition is enough.
« dire son opinion » → ___ son opinion | exprimer | parler ; causer | Verbe précis. | Genaues Verb. | A precise verb.
""")
T('verban', 4, "Construire les verbes d'analyse | Analyseverben richtig bauen | Using verbs of analysis",
"Témoigner de, relever de, faire allusion à, renvoyer à, s'apparenter à, souligner + nom, montrer que + phrase. | Témoigner de, relever de, faire allusion à, renvoyer à, s'apparenter à, souligner + Nomen, montrer que + Satz. | Témoigner de, relever de, faire allusion à, renvoyer à, s'apparenter à, souligner + noun, montrer que + clause.", """
Cette lettre témoigne ___ une grande solitude. | d' | à ; sur | Témoigner de. | Témoigner de. | Témoigner de.
Le titre fait allusion ___ la Bible. | à | de ; sur | Faire allusion à. | Faire allusion à. | Faire allusion à.
Ce procédé relève ___ l'ironie. | de | à ; pour | Relever de : appartenir à. | Relever de: gehören zu. | Relever de: to belong to.
L'image renvoie ___ enfance du poète. | à l' | de l' ; sur l' | Renvoyer à. | Renvoyer à. | Renvoyer à.
L'anaphore ___ la colère du narrateur. | souligne | témoigne ; insiste | Souligner + nom, sans préposition. | Souligner + Nomen, ohne Präposition. | Souligner + noun, no preposition.
L'auteur insiste ___ la fragilité humaine. | sur | à ; de | Insister sur. | Insister sur. | Insister sur.
La ville est comparée ___ un monstre. | à | comme ; que | Comparer à. | Comparer à. | Comparer à.
Le roman se compose ___ trois parties. | de | en ; par | Se composer de. | Se composer de. | Se composer de.
""")
T('fautes', 4, "Les fautes que l'on repère | Fehler, die auffallen | Mistakes that stand out",
"Pallier un défaut (sans à), malgré + nom, se rappeler quelque chose, se souvenir de quelque chose, après que + indicatif. | Pallier un défaut (ohne à), malgré + Nomen, se rappeler quelque chose, se souvenir de quelque chose, après que + Indikativ. | Pallier un défaut (without à), malgré + noun, se rappeler quelque chose, se souvenir de quelque chose, après que + indicative.", """
Il faut pallier ___ manque. | ce | à ce ; de ce | Pallier + complément direct. | Pallier + direktes Objekt. | Pallier + direct object.
Je me rappelle ___ scène. | cette | de cette ; à cette | Se rappeler + complément direct. | Se rappeler + direktes Objekt. | Se rappeler + direct object.
Après qu'il ___ parti, elle pleura. | fut | soit ; serait | Après que + indicatif. | Après que + Indikativ. | Après que + indicative.
___ sa peur, il avance. | Malgré | Malgré que ; Bien que | Malgré + nom. | Malgré + Nomen. | Malgré + noun.
C'est une histoire basée sur des faits réels, ou mieux : ___ sur des faits réels. | fondée | battue ; faite | « Fondé sur » est plus soigné. | „Fondé sur“ ist gepflegter. | “Fondé sur” is more formal.
Il a ___ erreurs que son frère. | fait autant d' | autant fait des ; fait autant des | Autant de + nom. | Autant de + Nomen. | Autant de + noun.
Le personnage s'est ___ compte de son erreur. | rendu | rendue ; rendus | Se rendre compte : participe invariable. | Se rendre compte: Partizip bleibt unverändert. | Se rendre compte: the participle never changes.
Ces deux œuvres sont ___ différentes. | tout à fait | toutes à fait ; tout-à-fait | Sans trait d'union, invariable. | Ohne Bindestrich, unveränderlich. | No hyphen, invariable.
""")
T('repris', 4, "Éviter les répétitions et les pronoms ambigus | Wiederholungen und unklare Pronomen vermeiden | Avoiding repetition and unclear pronouns",
"Reprenez un nom par un synonyme, un terme général ou un pronom clair. Celui-ci désigne le dernier nommé. | Nimm ein Nomen mit Synonym, Oberbegriff oder klarem Pronomen wieder auf. Celui-ci meint den zuletzt Genannten. | Refer back with a synonym, a general term or a clear pronoun. Celui-ci means the last one mentioned.", """
« Zola publie Germinal en 1885. ___ décrit une grève. » | Ce roman | Il s' ; Celui | Terme général clair. | Klarer Oberbegriff. | A clear general term.
« Rodrigue parle à don Diègue. ___ lui demande de le venger. » (= don Diègue) | Celui-ci | Il ; Le | Celui-ci : le dernier nommé. | Celui-ci: der zuletzt Genannte. | Celui-ci: the last one mentioned.
Pour ne pas répéter « Baudelaire », on peut écrire ___. | le poète | le monsieur ; Charles | Reprise neutre et correcte. | Neutrale, richtige Wiederaufnahme. | A neutral, correct reference.
Hugo et Zola sont engagés : ___ par ses discours, le second par un article. | le premier | l'un second ; celui | Le premier ... le second. | Le premier ... le second. | Le premier ... le second.
« Il rêve de gloire. ___ rêve le perdra. » | Ce | Se ; Cet | Démonstratif masculin. | Männliches Demonstrativwort. | Masculine demonstrative.
« Les personnages mentent. ___ mensonges créent le comique. » | Leurs | Leur ; Ses | Plusieurs personnes, plusieurs mensonges. | Mehrere Personen, mehrere Lügen. | Several people, several lies.
« Il aime la poésie et le théâtre. ___ le passionnent. » | Ces deux genres | Ce deux genres ; Ces deux genre | Terme général au pluriel. | Oberbegriff in der Mehrzahl. | A general term in the plural.
Le meilleur synonyme de « montrer » dans une analyse est ___. | révéler | regarder ; afficher | Révéler un sens caché. | Révéler: einen verborgenen Sinn zeigen. | Révéler: to reveal a hidden meaning.
""")
T('homsub', 4, "Quel que, quelque, quoique, quoi que | Quel que, quelque, quoique, quoi que | Quel que, quelque, quoique, quoi que",
"Quel que soit (en deux mots) devant être. Quoique = bien que. Quoi que = quelle que soit la chose que. | Quel que soit (zwei Wörter) vor être. Quoique = obwohl. Quoi que = was auch immer. | Quel que soit (two words) before être. Quoique = although. Quoi que = whatever.", """
___ soit son âge, il doit répondre. | Quel que | Quelque ; Quelle que | « Âge » est masculin. | „Âge“ ist männlich. | “Âge” is masculine.
___ soient les raisons, le crime reste un crime. | Quelles que | Quelque ; Quels que | « Raisons » : féminin pluriel. | „Raisons“: weiblich, Mehrzahl. | “Raisons”: feminine plural.
___ pauvre, il est généreux. | Quoique | Quoi que ; Quel que | Quoique = bien que. | Quoique = obwohl. | Quoique = although.
___ tu dises, je partirai. | Quoi que | Quoique ; Quelque | Quelle que soit la chose que tu dises. | Was auch immer du sagst. | Whatever you say.
Il a vécu ___ temps à Genève. | quelque | quel que ; quelques | Un certain temps. | Eine gewisse Zeit. | Some time.
Il ne lit pas ___ : il lit moins. | davantage | d'avantage ; avantage | Davantage = plus. | Davantage = mehr. | Davantage = more.
Ce choix n'a pas ___ pour lui. | d'avantage | davantage ; avantage de | D' + avantage (nom). | D' + avantage: Vorteil. | D' + avantage: benefit.
___ à la fin, elle surprend. | Quant | Quand ; Qu'en | Quant à : en ce qui concerne. | Quant à: was ... betrifft. | Quant à: as for.
""")

# Begriff | Bereich | Jahr | fr | de | en
_N = R("""
le roman épistolaire | Genres | 3 | un roman composé de lettres | ein Roman aus Briefen | a novel made up of letters
le conte philosophique | Genres | 3 | un récit imaginaire qui sert à défendre des idées | eine erfundene Erzählung, die Ideen vertritt | an imaginary tale used to defend ideas
le roman d'apprentissage | Genres | 3 | un roman qui suit un jeune héros jusqu'à l'âge adulte | ein Roman über das Erwachsenwerden eines jungen Helden | a novel following a young hero into adulthood
le roman historique | Genres | 3 | un roman situé dans une époque passée réelle | ein Roman in einer wirklichen vergangenen Zeit | a novel set in a real past era
le pamphlet | Genres | 3 | un texte court et violent contre une personne ou une institution | eine kurze, scharfe Schrift gegen Personen oder Einrichtungen | a short, fierce text against a person or institution
l'utopie | Genres | 3 | la description d'une société idéale | die Beschreibung einer idealen Gesellschaft | the description of an ideal society
l'apologue | Argumentation | 3 | un court récit qui illustre une leçon | eine kurze Erzählung mit einer Lehre | a short tale that illustrates a lesson
le réquisitoire | Argumentation | 3 | un discours qui accuse | eine Anklagerede | a speech for the prosecution
le plaidoyer | Argumentation | 3 | un discours qui défend | eine Verteidigungsrede | a speech for the defence
l'argument d'autorité | Argumentation | 3 | on s'appuie sur une personne reconnue | man stützt sich auf eine anerkannte Person | relying on a recognised person
le raisonnement par l'absurde | Argumentation | 3 | on montre que l'idée contraire mène à une conclusion impossible | man zeigt, dass das Gegenteil zu Unsinn führt | showing that the opposite leads to nonsense
la déduction | Argumentation | 3 | on part d'une idée générale pour arriver à un cas particulier | vom Allgemeinen zum Einzelfall | moving from a general idea to a particular case
l'induction | Argumentation | 3 | on part de cas particuliers pour arriver à une idée générale | von Einzelfällen zum Allgemeinen | moving from particular cases to a general idea
l'argumentation indirecte | Argumentation | 3 | l'idée est défendue à travers une histoire | die Idee wird durch eine Geschichte vertreten | an idea defended through a story
le registre lyrique | Registres | 3 | il exprime des sentiments personnels | drückt persönliche Gefühle aus | expresses personal feelings
le registre polémique | Registres | 3 | il attaque avec force une idée ou une personne | greift eine Idee oder Person heftig an | forcefully attacks an idea or person
le registre satirique | Registres | 3 | il critique en se moquant | kritisiert durch Spott | criticises through mockery
le registre pathétique | Registres | 3 | il cherche à provoquer la pitié | will Mitleid wecken | seeks to arouse pity
le registre épique | Registres | 3 | il agrandit les héros et leurs combats | vergrößert Helden und ihre Kämpfe | magnifies heroes and their battles
le registre tragique | Registres | 3 | il montre un destin auquel on n'échappe pas | zeigt ein Schicksal, dem man nicht entkommt | shows an inescapable fate
le registre didactique | Registres | 3 | il cherche à enseigner | will belehren | seeks to teach
le quatrain | Poésie | 3 | une strophe de quatre vers | eine Strophe mit vier Versen | a four-line stanza
le tercet | Poésie | 3 | une strophe de trois vers | eine Strophe mit drei Versen | a three-line stanza
l'hexasyllabe | Poésie | 3 | un vers de six syllabes | ein Vers mit sechs Silben | a line of six syllables
l'élégie | Poésie | 3 | un poème triste sur l'amour ou la mort | ein trauriges Gedicht über Liebe oder Tod | a sad poem about love or death
le drame romantique | Théâtre | 3 | une pièce du XIXe siècle qui refuse les règles classiques | ein Stück des 19. Jahrhunderts, das die klassischen Regeln ablehnt | a 19th-century play that rejects classical rules
l'effet de réel | Récit | 3 | un détail qui donne l'impression du vrai | eine Einzelheit, die Echtheit vermittelt | a detail that gives an impression of reality
le portrait en action | Récit | 3 | le caractère se montre par les actes | der Charakter zeigt sich durch Handlungen | character shown through actions
le rationalisme | Idées | 3 | la raison est la source principale de la connaissance | die Vernunft ist die Hauptquelle der Erkenntnis | reason is the main source of knowledge
l'empirisme | Idées | 3 | la connaissance vient de l'expérience | Erkenntnis kommt aus der Erfahrung | knowledge comes from experience
le déisme | Idées | 3 | on croit en Dieu sans suivre une religion précise | Glaube an Gott ohne bestimmte Religion | belief in God without a specific religion
le poème en prose | Poésie | 4 | un texte poétique sans vers ni rimes | ein poetischer Text ohne Verse und Reime | a poetic text without lines or rhymes
l'harmonie imitative | Poésie | 4 | des sons qui imitent un bruit | Klänge, die ein Geräusch nachahmen | sounds that imitate a noise
les correspondances | Poésie | 4 | des liens entre les sens, ou entre le visible et l'invisible | Verbindungen zwischen den Sinnen oder zwischen Sichtbarem und Unsichtbarem | links between the senses, or between visible and invisible
le spleen | Poésie | 4 | chez Baudelaire, un profond dégoût de la vie | bei Baudelaire ein tiefer Lebensüberdruss | in Baudelaire, a deep weariness of life
l'écriture automatique | Poésie | 4 | écrire sans contrôle de la raison | Schreiben ohne Kontrolle der Vernunft | writing without the control of reason
le flux de conscience | Récit | 4 | les pensées notées comme elles arrivent, sans ordre | Gedanken, so notiert, wie sie kommen, ohne Ordnung | thoughts noted as they come, without order
le narrataire | Récit | 4 | celui à qui le narrateur parle dans le texte | derjenige, zu dem der Erzähler im Text spricht | the person the narrator addresses within the text
le narrateur non fiable | Récit | 4 | un narrateur que le lecteur ne peut pas croire entièrement | ein Erzähler, dem man nicht ganz trauen kann | a narrator the reader cannot fully trust
l'intertextualité | Récit | 4 | les liens d'un texte avec d'autres textes | die Bezüge eines Textes zu anderen Texten | a text's links with other texts
l'autofiction | Genres | 4 | un récit de soi mêlé d'invention | eine Erzählung über sich selbst mit Erfundenem | a story of oneself mixed with invention
la dystopie | Genres | 4 | la description d'une société future effrayante | die Beschreibung einer erschreckenden Zukunftsgesellschaft | the description of a frightening future society
le récit de voyage | Genres | 4 | un texte qui raconte un voyage réel | ein Text über eine wirkliche Reise | a text about a real journey
la distanciation | Théâtre | 4 | un procédé qui rappelle au public qu'il est au théâtre | ein Mittel, das dem Publikum zeigt, dass es im Theater ist | a device reminding the audience they are at the theatre
le théâtre dans le théâtre | Théâtre | 4 | une pièce jouée à l'intérieur de la pièce | ein Stück im Stück | a play performed within the play
le signifiant | Langue | 4 | la forme du mot : ses sons ou ses lettres | die Form des Wortes: Laute oder Buchstaben | the form of a word: its sounds or letters
le signifié | Langue | 4 | l'idée que le mot désigne | die Vorstellung, die das Wort bezeichnet | the idea a word designates
les déictiques | Langue | 4 | des mots liés à la situation : je, ici, maintenant | Wörter, die von der Situation abhängen: je, ici, maintenant | words tied to the situation: je, ici, maintenant
l'implicite | Langue | 4 | ce qui est compris sans être dit | was gemeint, aber nicht gesagt ist | what is understood without being said
la phrase nominale | Langue | 4 | une phrase sans verbe conjugué | ein Satz ohne gebeugtes Verb | a sentence without a conjugated verb
la parataxe | Langue | 4 | des phrases courtes placées côte à côte, sans subordination | kurze Sätze nebeneinander, ohne Nebensätze | short sentences side by side, without subordination
l'hypotaxe | Langue | 4 | des phrases longues avec beaucoup de subordonnées | lange Sätze mit vielen Nebensätzen | long sentences with many subordinate clauses
le registre ironique | Registres | 4 | il fait comprendre le contraire de ce qui est dit | meint das Gegenteil des Gesagten | implies the opposite of what is said
l'existentialisme | Idées | 4 | l'homme est libre et se définit par ses actes | der Mensch ist frei und bestimmt sich durch seine Taten | humans are free and define themselves by their acts
le nihilisme | Idées | 4 | l'idée que rien n'a de valeur ni de sens | die Vorstellung, dass nichts Wert oder Sinn hat | the idea that nothing has value or meaning
l'art pour l'art | Idées | 4 | l'art n'a pas d'autre but que la beauté | Kunst hat kein anderes Ziel als Schönheit | art has no aim other than beauty
""")
JG.NOTIONS += [x[:5] for x in _N]
for x in _N: e(x[4], x[5])
_F = R("""
Ô nuit, écoute ma plainte ! | l'apostrophe | 3 | On s'adresse directement à la nuit. | Man spricht die Nacht direkt an. | The night is addressed directly.
Qui oserait défendre un tel crime ? (= personne) | la question rhétorique | 3 | La réponse est déjà connue. | Die Antwort steht schon fest. | The answer is already known.
Des livres, des lettres, des clés, des fleurs, des photos couvraient la table. | l'accumulation | 3 | Une longue liste d'éléments. | Eine lange Reihe von Dingen. | A long list of items.
Tantôt il chante, tantôt il pleure. | le parallélisme | 3 | La même construction est répétée. | Der gleiche Satzbau wird wiederholt. | The same structure is repeated.
Bravo, tu as encore tout cassé ! | l'antiphrase | 3 | Bravo exprime ici un reproche. | „Bravo“ drückt hier einen Vorwurf aus. | “Bravo” expresses a reproach here.
« Je suis la Terre, et je vous demande de m'écouter. » | la prosopopée | 3 | On fait parler une chose ou un absent. | Man lässt eine Sache oder einen Abwesenden sprechen. | A thing or absent person is made to speak.
La liberté est un feu : elle éclaire, elle réchauffe, elle peut brûler. | la métaphore filée | 3 | L'image du feu continue sur plusieurs termes. | Das Bild des Feuers wird fortgeführt. | The image of fire is extended.
Pour gagner la paix, ils préparent la guerre. | le paradoxe | 3 | L'idée semble contraire à la logique. | Der Gedanke scheint der Logik zu widersprechen. | The idea seems to go against logic.
Le vieux monde tremble et la forêt retient son souffle. | la personnification | 3 | La forêt agit comme une personne. | Der Wald handelt wie ein Mensch. | The forest acts like a person.
Vingt ans plus tard, ses cheveux étaient de neige. | la métaphore | 3 | Image sans mot de comparaison : cheveux blancs. | Bild ohne Vergleichswort: weiße Haare. | An image without a comparing word: white hair.
Un parfum vert comme les prairies. | la synesthésie | 4 | Une odeur est décrite par une couleur. | Ein Geruch wird mit einer Farbe beschrieben. | A smell is described by a colour.
Il entre, regarde, sourit, disparaît. | l'asyndète | 4 | Il n'y a pas de mot de liaison. | Es fehlen die Bindewörter. | There are no linking words.
Et le vent, et la pluie, et la nuit, et la peur. | la polysyndète | 4 | « Et » est répété sans nécessité. | „Et“ wird mehr als nötig wiederholt. | “Et” is repeated more than necessary.
Il prit son chapeau et la fuite. | le zeugme | 4 | Un verbe relie un mot concret et un mot abstrait. | Ein Verb verbindet etwas Konkretes mit etwas Abstraktem. | One verb links a concrete and an abstract word.
Je ne dirai pas qu'il est lâche. (= et pourtant on le dit) | la prétérition | 4 | On dit une chose en déclarant ne pas la dire. | Man sagt etwas, indem man erklärt, es nicht zu sagen. | You say something by claiming not to say it.
Six serpents sifflaient sous les sapins. | l'allitération | 4 | Le son « s » est répété. | Der Laut „s“ wird wiederholt. | The “s” sound is repeated.
L'odeur neuve de sa robe. (= la robe est neuve) | l'hypallage | 4 | L'adjectif est attaché à un autre mot que prévu. | Das Adjektiv steht bei einem anderen Wort als erwartet. | The adjective is attached to an unexpected word.
La vie est une route. On y marche, on s'y perd, on y rencontre des ombres. | la métaphore filée | 4 | L'image de la route continue. | Das Bild des Weges wird fortgeführt. | The image of the road is extended.
Il aimait les fleurs, les fleurs l'ennuyaient-elles ? Il vivait pour chanter et chantait pour vivre. | le chiasme | 4 | Vivre, chanter / chanter, vivre : ordre croisé. | Leben, singen / singen, leben: gekreuzte Folge. | Live, sing / sing, live: crossed order.
Nous, les morts, nous vous regardons passer. | la prosopopée | 4 | Les morts prennent la parole. | Die Toten sprechen. | The dead speak.
""")
_F[18][0] = "Il vivait pour chanter et chantait pour vivre."
JG.FIGURES += [x[:5] for x in _F]
for x in _F: e(x[4], x[5])
