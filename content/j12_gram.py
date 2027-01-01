# Ausbau Jahr 1 und 2, Version 0.2: Grammatik, Fachbegriffe, Stilmittel. Letzte Spalte immer Englisch.
from j12_wort import R, e
TOPICS = []
def T(id, y, t, rule, items):
    t = R(t)[0]; r = R(rule)[0]; e(t[1], t[2]); e(r[1], r[2]); I = R(items)
    for c in I: e(c[4], c[5])
    TOPICS.append(dict(id=id, y=y, t=t[:2], rule=r[:2], items=[dict(s=c[0], a=c[1], o=[x.strip() for x in c[2].split(';')], w=[c[3], c[4]]) for c in I]))
T('eer', 1, "Finales en -é, -er, -ez | Endungen -é, -er, -ez | Endings -é, -er, -ez",
"Remplacez par « vendre » ou « vendu » : si « vendre » convient, écrivez -er ; si « vendu » convient, écrivez -é. Avec « vous » : -ez. | Ersetze durch „vendre“ oder „vendu“: Passt „vendre“, schreibe -er; passt „vendu“, schreibe -é. Bei „vous“: -ez. | Replace with “vendre” or “vendu”: if “vendre” fits, write -er; if “vendu” fits, write -é. With “vous”: -ez.", """
Il a ___ toute la nuit. | marché | marcher ; marchez | On peut dire « il a vendu ». | Man kann „il a vendu“ sagen. | You can say “il a vendu”.
Elle veut ___ la vérité. | raconter | raconté ; racontez | On peut dire « elle veut vendre ». | Man kann „elle veut vendre“ sagen. | You can say “elle veut vendre”.
Vous ___ trop vite. | parlez | parler ; parlé | Sujet « vous » : -ez. | Subjekt „vous“: -ez. | Subject “vous”: -ez.
Avant de ___, relisez votre texte. | terminer | terminé ; terminez | Après une préposition : infinitif. | Nach Präposition: Infinitiv. | After a preposition: infinitive.
Le héros est ___ par son ami. | trompé | tromper ; trompez | On peut dire « il est vendu ». | Man kann „il est vendu“ sagen. | You can say “il est vendu”.
Ils sont partis sans ___. | manger | mangé ; mangez | « Sans » + infinitif. | „Sans“ + Infinitiv. | “Sans” + infinitive.
Il faut ___ les mots importants. | souligner | souligné ; soulignez | « Il faut » + infinitif. | „Il faut“ + Infinitiv. | “Il faut” + infinitive.
Une fois le texte ___, posez votre stylo. | corrigé | corriger ; corrigez | On peut dire « le texte vendu ». | Man kann „le texte vendu“ sagen. | You can say “le texte vendu”.
""")
T('artic', 1, "Les articles : du, de la, de, le | Artikel: du, de la, de, le | Articles: du, de la, de, le",
"Quantité indéfinie : du, de la, des. Après une négation ou une quantité : de. Après aimer, préférer, détester : le, la, les. | Unbestimmte Menge: du, de la, des. Nach Verneinung oder Mengenangabe: de. Nach aimer, préférer, détester: le, la, les. | Indefinite quantity: du, de la, des. After a negation or a quantity: de. After aimer, préférer, détester: le, la, les.", """
Il y a ___ eau dans le verre. | de l' | l' ; d' | Quantité indéfinie devant une voyelle. | Unbestimmte Menge vor Vokal. | Indefinite quantity before a vowel.
Il n'a pas ___ courage. | de | du ; le | Après « pas » : de. | Nach „pas“: de. | After “pas”: de.
J'aime ___ poésie. | la | de la ; de | Aimer + article défini. | Aimer + bestimmter Artikel. | Aimer + definite article.
Il faut ___ patience pour écrire. | de la | la ; de | Quantité indéfinie, féminin. | Unbestimmte Menge, weiblich. | Indefinite quantity, feminine.
Beaucoup ___ lecteurs admirent ce roman. | de | des ; les | Après une quantité : de. | Nach einer Mengenangabe: de. | After a quantity: de.
Dans la langue soignée, on écrit : « Il compose ___ beaux poèmes. » | de | des ; les | Devant un adjectif placé avant le nom : de. | Vor einem Adjektiv, das vor dem Nomen steht: de. | Before an adjective placed before the noun: de.
Ce n'est pas ___ silence, c'est du mépris. | du | de ; le | Après « ce n'est pas », on garde du, de la, des. | Nach „ce n'est pas“ bleibt du, de la, des. | After “ce n'est pas”, du, de la, des stay.
Elle déteste ___ mensonge. | le | du ; de | Détester + article défini. | Détester + bestimmter Artikel. | Détester + definite article.
""")
T('pqp', 1, "Le plus-que-parfait | Das Plusquamperfekt | The pluperfect",
"Il exprime une action terminée avant une autre action du passé : avais / étais + participe passé. | Es drückt eine Handlung aus, die vor einer anderen vergangenen Handlung abgeschlossen war: avais / étais + Partizip. | It expresses an action completed before another past action: avais / étais + past participle.", """
Quand je suis arrivé, il ___ déjà parti. | était | est ; avait | Il est parti avant mon arrivée ; « partir » se conjugue avec être. | Er ging vor meiner Ankunft; „partir“ bildet man mit être. | He left before I arrived; “partir” takes être.
Elle a retrouvé la lettre qu'elle ___ perdue. | avait | a eu ; était | La perte vient avant. | Das Verlieren kommt vorher. | The loss comes first.
Il était triste parce qu'il ___ son ami la veille. | avait quitté | quitte ; quittera | Cause antérieure. | Frühere Ursache. | Earlier cause.
Le roi remercia le chevalier qui l'___. | avait sauvé | sauve ; sauvera | D'abord sauvé, puis remercié. | Erst gerettet, dann gedankt. | First saved, then thanked.
Nous ___ déjà mangé quand ils sont arrivés. | avions | aurons ; étions | Action terminée avant l'arrivée. | Handlung vor der Ankunft beendet. | Action finished before the arrival.
Les soldats ___ entrés avant l'aube. | étaient | avaient ; ont | « Entrer » se conjugue ici avec être. | „Entrer“ bildet man hier mit être. | “Entrer” takes être here.
Je n'ai pas reconnu la ville : tout ___. | avait changé | changera ; change | Le changement est antérieur. | Die Veränderung war vorher. | The change came earlier.
Il raconta ce qu'il ___ la veille. | avait vu | voit ; verrait | Il a vu avant de raconter. | Er sah es, bevor er erzählte. | He saw it before telling.
""")
T('compar', 1, "Comparatif et superlatif | Komparativ und Superlativ | Comparative and superlative",
"Plus / moins / aussi ... que. Bon → meilleur, bien → mieux, mauvais → pire. Superlatif : le plus, la moins. | Plus / moins / aussi ... que. Bon → meilleur, bien → mieux, mauvais → pire. Superlativ: le plus, la moins. | Plus / moins / aussi ... que. Bon → meilleur, bien → mieux, mauvais → pire. Superlative: le plus, la moins.", """
Ce roman est ___ que le premier. | meilleur | plus bon ; mieux que | Bon → meilleur. | Bon → meilleur. | Bon → meilleur.
Elle écrit ___ que son frère. | mieux | meilleur ; plus bien | Bien (adverbe) → mieux. | Bien (Adverb) → mieux. | Bien (adverb) → mieux.
Il est aussi courageux ___ son père. | que | comme ; de | Aussi ... que. | Aussi ... que. | Aussi ... que.
C'est la scène la ___ célèbre de la pièce. | plus | meilleure ; mieux | Superlatif : la plus + adjectif. | Superlativ: la plus + Adjektiv. | Superlative: la plus + adjective.
Il y a ___ personnages dans la nouvelle que dans le roman. | moins de | moins ; le moins | Devant un nom : moins de. | Vor einem Nomen: moins de. | Before a noun: moins de.
La situation est encore ___ que je ne le craignais. | pire | plus mal ; mauvaise | Mauvais → pire. | Mauvais → pire. | Mauvais → pire.
Plus il avance, ___ il a peur. | plus | le plus ; que | Plus ..., plus ... | Plus ..., plus ...: je mehr, desto mehr. | Plus ..., plus ...: the more, the more.
C'est l'élève ___ timide de la classe. | le plus | plus ; le meilleur | Superlatif avec article. | Superlativ mit Artikel. | Superlative with article.
""")
T('adv', 1, "Adjectif ou adverbe | Adjektiv oder Adverb | Adjective or adverb",
"L'adjectif décrit un nom, l'adverbe précise un verbe ou un adjectif. L'adverbe est invariable : lentement, vraiment. | Das Adjektiv beschreibt ein Nomen, das Adverb ein Verb oder ein Adjektiv. Das Adverb bleibt unverändert: lentement, vraiment. | The adjective describes a noun, the adverb a verb or an adjective. The adverb never changes: lentement, vraiment.", """
Il marche ___. | lentement | lent ; lente | Il précise le verbe : adverbe. | Beschreibt das Verb: Adverb. | It describes the verb: adverb.
C'est une réponse ___. | franche | franchement ; franc | Il décrit le nom : adjectif féminin. | Beschreibt das Nomen: weibliches Adjektiv. | It describes the noun: feminine adjective.
Elle chante ___. | bien | bonne ; bon | Avec un verbe : bien. | Beim Verb: bien. | With a verb: bien.
Il parle ___ allemand. | couramment | courant ; courante | courant → couramment. | courant → couramment. | courant → couramment.
Ce texte est ___ long. | vraiment | vrai ; vraie | Il précise un adjectif : adverbe. | Beschreibt ein Adjektiv: Adverb. | It describes an adjective: adverb.
Le narrateur décrit ___ la maison. | précisément | précis ; précise | précis → précisément. | précis → précisément. | précis → précisément.
Elles sont ___ contentes. | très | beaucoup ; bonnes | Très + adjectif. | Très + Adjektiv. | Très + adjective.
Il répond ___ et s'en va. | brièvement | bref ; brève | bref → brièvement. | bref → brièvement. | bref → brièvement.
""")
T('fonct', 1, "Classes et fonctions | Wortarten und Satzglieder | Word classes and functions",
"La classe dit ce que le mot est (nom, verbe, adjectif). La fonction dit son rôle dans la phrase (sujet, complément). | Die Wortart sagt, was das Wort ist (Nomen, Verb, Adjektiv). Die Funktion sagt, welche Rolle es im Satz hat (Subjekt, Objekt). | The class says what the word is (noun, verb, adjective). The function says its role in the sentence (subject, object).", """
« Le roi parle à son fils. » « Le roi » est ___. | sujet | complément direct ; attribut | Qui parle ? Le roi. | Wer spricht? Der König. | Who speaks? The king.
« Elle lit une lettre. » « Une lettre » est ___. | complément direct | sujet ; complément indirect | Elle lit quoi ? Une lettre. | Was liest sie? Einen Brief. | What does she read? A letter.
« Il parle à son fils. » « À son fils » est ___. | complément indirect | complément direct ; sujet | Parler à quelqu'un. | Parler à jemandem: indirektes Objekt. | Parler à someone: indirect object.
« Le ciel est sombre. » « Sombre » est ___. | attribut du sujet | complément direct ; sujet | Il décrit le sujet après « être ». | Es beschreibt das Subjekt nach „être“. | It describes the subject after “être”.
« Demain, je partirai. » « Demain » est ___. | complément de temps | sujet ; complément direct | Quand ? Demain. | Wann? Morgen. | When? Tomorrow.
Dans « une vieille maison », « vieille » est ___. | un adjectif | un adverbe ; un nom | Il décrit le nom « maison ». | Es beschreibt das Nomen „maison“. | It describes the noun “maison”.
Dans « il marche vite », « vite » est ___. | un adverbe | un adjectif ; un nom | Il précise le verbe « marche ». | Es beschreibt das Verb „marche“. | It describes the verb “marche”.
Dans « nous le voyons », « le » est ___. | un pronom | un article ; un adverbe | Il remplace un nom. | Es ersetzt ein Nomen. | It replaces a noun.
""")
T('ponct', 1, "La ponctuation | Die Zeichensetzung | Punctuation",
"Les deux-points annoncent une explication ou une citation. Les guillemets français sont « ». Pas de virgule entre le sujet et le verbe. | Der Doppelpunkt kündigt eine Erklärung oder ein Zitat an. Französische Anführungszeichen sind « ». Kein Komma zwischen Subjekt und Verb. | The colon announces an explanation or a quotation. French quotation marks are « ». No comma between subject and verb.", """
Quel signe annonce une citation ? ___ | les deux-points | la virgule ; le point d'exclamation | Il déclare : « Je pars. » | Beispiel: Il déclare : « Je pars. » | Example: Il déclare : « Je pars. »
Quel signe termine une question directe ? ___ | le point d'interrogation | le point ; la virgule | Que voulez-vous ? | Beispiel: Que voulez-vous ? | Example: Que voulez-vous ?
Pour supprimer un passage dans une citation, on écrit ___. | [...] | ??? ; !!! | Les crochets montrent la coupure. | Die eckigen Klammern zeigen die Auslassung. | The square brackets show the cut.
Quelle phrase est correcte ? ___ | Le héros de ce roman part seul. | Le héros de ce roman, part seul. ; Le héros, de ce roman part seul. | Pas de virgule entre le sujet et le verbe. | Kein Komma zwischen Subjekt und Verb. | No comma between subject and verb.
Où ne faut-il pas de virgule ? ___ | Je sais que tu viens. | Je sais, que tu viens. ; Je sais que, tu viens. | Pas de virgule avant « que » après un verbe comme « savoir ». | Kein Komma vor „que“, anders als im Deutschen. | No comma before “que” after a verb like “savoir”.
Quelle énumération est correcte ? ___ | la peur, la colère et la honte | la peur la colère, et la honte ; la peur et, la colère et la honte | Virgule, puis « et » sans virgule. | Komma, dann „et“ ohne Komma. | Comma, then “et” without a comma.
Dans un dialogue de roman, un changement de personnage est marqué par ___. | un tiret | une parenthèse ; un astérisque | — Tu viens ? — Oui. | Beispiel: — Tu viens ? — Oui. | Example: — Tu viens ? — Oui.
Quel signe relie deux phrases proches par le sens ? ___ | le point-virgule | le trait d'union ; l'apostrophe | Il pleut ; nous restons. | Beispiel: Il pleut ; nous restons. | Example: Il pleut ; nous restons.
""")
T('inter', 2, "L'interrogation | Die Frage | Asking questions",
"Langue soutenue : inversion (Que veut-il ?). Langue courante : est-ce que. Question indirecte : pas d'inversion, pas de point d'interrogation. | Gehoben: Umstellung (Que veut-il ?). Alltag: est-ce que. Indirekte Frage: keine Umstellung, kein Fragezeichen. | Formal: inversion (Que veut-il ?). Everyday: est-ce que. Indirect question: no inversion, no question mark.", """
Pourquoi le héros ___ ? | fuit-il | il fuit-il ; est-ce que fuit | Sujet nominal + inversion avec il. | Nomen + Umstellung mit il. | Noun + inversion with il.
___ pense l'auteur de la guerre ? | Que | Quoi ; Est-ce que | Inversion : que pense l'auteur. | Umstellung: que pense l'auteur. | Inversion: que pense l'auteur.
___ est-ce que tu lis ? | Qu' | Quoi ; Que | Qu'est-ce que. | Qu'est-ce que. | Qu'est-ce que.
On se demande ___. | s'il dit la vérité | s'il dit-il la vérité ; est-ce qu'il dit la vérité | Question indirecte : ordre normal. | Indirekte Frage: normale Wortstellung. | Indirect question: normal word order.
Y a-___-il une solution ? | t | l ; s | Un t entre deux voyelles. | Ein t zwischen zwei Vokalen. | A t between two vowels.
___ sont les thèmes du roman ? | Quels | Quelles ; Qu'elles | « Thèmes » : masculin pluriel. | „Thèmes“ ist männlich, Mehrzahl. | “Thèmes” is masculine plural.
À ___ parle le poète ? | qui | que ; lesquels | Une personne : à qui. | Eine Person: à qui. | A person: à qui.
Dans une dissertation, on écrit : « ___ » | Dans quelle mesure le progrès est-il utile ? | Le progrès, c'est utile ou pas ? ; Le progrès, ça sert à quoi ? | Style soutenu avec inversion. | Gehobener Stil mit Umstellung. | Formal style with inversion.
""")
T('passif', 2, "La voix passive | Das Passiv | The passive",
"Être + participe passé accordé avec le sujet + par. On peut aussi employer « on » ou un verbe pronominal. | Être + Partizip, angeglichen an das Subjekt + par. Man kann auch „on“ oder ein reflexives Verb nehmen. | Être + past participle agreeing with the subject + par. You can also use “on” or a pronominal verb.", """
La pièce ___ écrite par Molière. | a été | a ; est été | Passé composé passif. | Passé composé im Passiv. | Passive passé composé.
Les personnages sont ___ par la peur. | dominés | dominé ; dominer | Accord avec « les personnages ». | Angleichung an „les personnages“. | Agreement with “les personnages”.
Le roi est aimé ___ son peuple. | de | avec ; à | Avec un sentiment, on peut employer « de ». | Bei Gefühlen kann „de“ stehen. | With feelings, “de” can be used.
« On a volé la cassette. » → La cassette ___. | a été volée | a volé ; est voler | Accord au féminin. | Weibliche Angleichung. | Feminine agreement.
La vérité ___ découverte demain. | sera | sera été ; aura | Futur passif : sera + participe. | Futur Passiv: sera + Partizip. | Future passive: sera + participle.
Ce livre ___ facilement. | se lit | est lisant ; lit | Verbe pronominal de sens passif. | Reflexives Verb mit passivem Sinn. | Pronominal verb with passive meaning.
« La jalousie détruit Othello. » → Othello est détruit ___ la jalousie. | par | à ; pour | L'agent est introduit par « par ». | Der Urheber steht mit „par“. | The agent follows “par”.
Les lettres ___ brûlées par la reine. | furent | fut ; ont | Passé simple passif, pluriel. | Passé simple im Passiv, Mehrzahl. | Passive passé simple, plural.
""")
T('dblpr', 2, "Deux pronoms dans la phrase | Zwei Pronomen im Satz | Two pronouns in a sentence",
"Ordre : me, te, se, nous, vous + le, la, les + lui, leur + y + en. À l'impératif : donne-le-moi. | Reihenfolge: me, te, se, nous, vous + le, la, les + lui, leur + y + en. Beim Imperativ: donne-le-moi. | Order: me, te, se, nous, vous + le, la, les + lui, leur + y + en. In the imperative: donne-le-moi.", """
Il me donne le livre. → Il ___ donne. | me le | le me ; lui le | Me avant le. | Me vor le. | Me before le.
Elle dit la vérité à son père. → Elle ___ dit. | la lui | lui la ; le lui | La avant lui. | La vor lui. | La before lui.
Je parle de mon projet à mes amis. → Je ___ parle. | leur en | en leur ; les en | Leur avant en. | Leur vor en. | Leur before en.
Donne-moi la lettre ! → Donne-___ ! | la-moi | moi-la ; me-la | Impératif : le, la, les d'abord. | Imperativ: le, la, les zuerst. | Imperative: le, la, les first.
Il nous montre les photos. → Il ___ montre. | nous les | les nous ; nous leur | Nous avant les. | Nous vor les. | Nous before les.
Il a vu des fantômes dans la maison. → Il ___ a vu. | y en | en y ; les y | Y avant en. | Y vor en. | Y before en.
Ne me le ___ pas ! | dis | dis-le ; disant | Impératif négatif : pronoms avant le verbe. | Verneinter Imperativ: Pronomen vor dem Verb. | Negative imperative: pronouns before the verb.
Je voudrais offrir ce livre à ma mère. → Je voudrais ___ offrir. | le lui | lui le ; la lui | Avant l'infinitif, le puis lui. | Vor dem Infinitiv, erst le, dann lui. | Before the infinitive, le then lui.
""")
T('subord', 2, "Cause, but, conséquence, concession | Grund, Zweck, Folge, Einräumung | Cause, purpose, consequence, concession",
"But : pour que, afin que + subjonctif. Concession : bien que, quoique + subjonctif. Cause et conséquence : indicatif. | Zweck: pour que, afin que + Subjonctif. Einräumung: bien que, quoique + Subjonctif. Grund und Folge: Indikativ. | Purpose: pour que, afin que + subjunctive. Concession: bien que, quoique + subjunctive. Cause and consequence: indicative.", """
Il parle fort ___ tout le monde l'entende. | afin que | parce que ; puisque | But + subjonctif. | Zweck + Subjonctif. | Purpose + subjunctive.
Il a parlé si fort ___ tout le monde l'a entendu. | que | pour que ; bien que | Si ... que : conséquence. | Si ... que: Folge. | Si ... que: consequence.
___ il soit jeune, il est très sage. | Bien qu' | Parce qu' ; Puisqu' | Concession + subjonctif. | Einräumung + Subjonctif. | Concession + subjunctive.
L'excursion est annulée ___ la pluie. | à cause de | parce que ; grâce à | Cause négative + nom. | Negativer Grund + Nomen. | Negative cause + noun.
___ votre aide, j'ai réussi. | Grâce à | À cause de ; Parce que | Cause positive + nom. | Positiver Grund + Nomen. | Positive cause + noun.
Il s'entraîne ___ réussir. | pour | pour que ; afin que | Même sujet : pour + infinitif. | Gleiches Subjekt: pour + Infinitiv. | Same subject: pour + infinitive.
Il ment, ___ que personne ne le croit plus. | si bien | bien ; afin | Si bien que : conséquence. | Si bien que: Folge. | Si bien que: consequence.
Il est parti sans que nous le ___. | sachions | savons ; saurons | Sans que + subjonctif. | Sans que + Subjonctif. | Sans que + subjunctive.
""")
T('tout', 2, "Tout, même, quelque, chaque | Tout, même, quelque, chaque | Tout, même, quelque, chaque",
"Tout s'accorde devant un nom : toute la nuit, tous les jours. Comme adverbe, il est presque invariable : ils sont tout étonnés. Chaque est toujours au singulier. | Tout passt sich vor einem Nomen an: toute la nuit, tous les jours. Als Adverb bleibt es fast unverändert: ils sont tout étonnés. Chaque steht immer in der Einzahl. | Tout agrees before a noun: toute la nuit, tous les jours. As an adverb it hardly changes: ils sont tout étonnés. Chaque is always singular.", """
___ les personnages mentent. | Tous | Tout ; Toutes | Masculin pluriel. | Männlich, Mehrzahl. | Masculine plural.
Il a lu ___ la pièce. | toute | tout ; toutes | « La pièce » : féminin singulier. | „La pièce“ ist weiblich, Einzahl. | “La pièce” is feminine singular.
___ acte contient cinq scènes. | Chaque | Chaques ; Chacun | Chaque + nom singulier. | Chaque + Nomen in der Einzahl. | Chaque + singular noun.
« Ils sont ___ étonnés » (= complètement étonnés). | tout | toutes ; toute | Adverbe : complètement. | Adverb: ganz. | Adverb: completely.
Elle porte les ___ vêtements qu'hier. | mêmes | même ; mêmement | Devant un nom pluriel : mêmes. | Vor Nomen in der Mehrzahl: mêmes. | Before a plural noun: mêmes.
___ le roi a peur. | Même | Mêmes ; Le même | Adverbe : aussi, contre toute attente. | Adverb: sogar. | Adverb: even.
Il a écrit ___ lignes seulement. | quelques | quelque ; quels | Un petit nombre : quelques. | Eine kleine Anzahl: quelques. | A small number: quelques.
___ des deux frères défend son honneur. | Chacun | Chaque ; Chacune | Pronom, sans nom juste après. | Pronomen, ohne Nomen direkt danach. | Pronoun, with no noun right after it.
""")
T('format', 2, "La formation des mots | Wortbildung | Word formation",
"Un préfixe change le sens : in- (contraire), re- (de nouveau), pré- (avant). Un suffixe change souvent la classe du mot : -able, -eur, -ment. | Eine Vorsilbe ändert den Sinn: in- (Gegenteil), re- (noch einmal), pré- (vorher). Eine Nachsilbe ändert oft die Wortart: -able, -eur, -ment. | A prefix changes the meaning: in- (opposite), re- (again), pré- (before). A suffix often changes the word class: -able, -eur, -ment.", """
Le contraire de « juste » est ___. | injuste | déjuste ; rejuste | in- : contraire. | in-: Gegenteil. | in-: opposite.
Le contraire de « possible » est ___. | impossible | inpossible ; dépossible | Devant p, b, m : im-. | Vor p, b, m: im-. | Before p, b, m: im-.
« Relire » signifie ___. | lire de nouveau | ne pas lire ; lire avant | re- : de nouveau. | re-: noch einmal. | re-: again.
Ce qu'on peut accepter est ___. | acceptable | acceptif ; accepteur | -able : possible. | -able: möglich. | -able: possible.
Le contraire de « légal » est ___. | illégal | inlégal ; délégal | Devant l : il-. | Vor l: il-. | Before l: il-.
Un préjugé est une opinion formée ___. | avant de connaître | après réflexion ; à plusieurs | pré- : avant. | pré-: vorher. | pré-: before.
La personne qui lit est un ___. | lecteur | lisable ; lecture | -eur : celui qui agit. | -eur: wer etwas tut. | -eur: the one who acts.
Le contraire de « faire un nœud » est « ___ un nœud ». | défaire | infaire ; préfaire | dé- : action inverse. | dé-: umgekehrte Handlung. | dé-: reverse action.
""")
T('niv', 2, "Les niveaux de langue | Sprachebenen | Levels of language",
"Familier : entre amis. Courant : à l'école, au travail. Soutenu : dans la littérature et la dissertation. | Umgangssprachlich: unter Freunden. Standard: in Schule und Beruf. Gehoben: in Literatur und Dissertation. | Informal: among friends. Standard: at school and work. Formal: in literature and essays.", """
« Bouquin » est un mot ___. | familier | courant ; soutenu | Courant : livre. | Standard: livre. | Standard: livre.
Le mot soutenu pour « maison » est ___. | demeure | baraque ; appart | Baraque est familier. | Baraque ist umgangssprachlich. | Baraque is informal.
« J'ignore où il est » est une phrase ___. | soutenue | familière ; vulgaire | Courant : je ne sais pas. | Standard: je ne sais pas. | Standard: je ne sais pas.
Le mot courant pour « flotte » (familier) est ___. | eau | onde ; aqua | Onde est poétique. | Onde ist poetisch. | Onde is poetic.
« T'as vu ? » devient en langue soutenue : ___ | As-tu vu ? | T'as pas vu ? ; Vu ? | On évite « t'as ». | „T'as“ vermeidet man. | Avoid “t'as”.
Un synonyme soutenu de « mourir » est ___. | périr | crever ; clamser | Crever est familier pour une personne. | Crever ist bei Menschen derb. | Crever is coarse for a person.
Le mot soutenu pour « peur » est ___. | effroi | trouille ; pétoche | Trouille est familier. | Trouille ist umgangssprachlich. | Trouille is informal.
Un auteur utilise le langage familier pour ___. | rendre un personnage vivant et réaliste | montrer qu'il écrit mal ; respecter la grammaire classique | C'est un choix de style. | Das ist eine Stilentscheidung. | It is a choice of style.
""")

# Begriff | Bereich | Jahr | fr | de | en (Listen aus dem Genfer Programm)
_N = R("""
l'auteur | Récit | 1 | la personne réelle qui écrit le texte | die echte Person, die den Text schreibt | the real person who writes the text
le destinataire | Récit | 1 | celui à qui le texte s'adresse | derjenige, an den sich der Text richtet | the person the text is addressed to
la scène (récit) | Récit | 1 | un moment raconté en détail, presque en temps réel | ein ausführlich erzählter Moment, fast in Echtzeit | a moment told in detail, almost in real time
le sommaire | Récit | 1 | une longue durée résumée en quelques lignes | eine lange Zeit in wenigen Zeilen | a long period told in a few lines
l'ellipse | Récit | 1 | un moment de l'histoire que le récit ne raconte pas | ein Zeitabschnitt, den die Erzählung auslässt | a moment the narrative leaves out
la description | Récit | 1 | un passage qui fait voir un lieu, un objet ou une personne | eine Stelle, die einen Ort, eine Sache oder eine Person zeigt | a passage that shows a place, an object or a person
l'antihéros | Récit | 1 | un personnage principal sans les qualités d'un héros | eine Hauptfigur ohne Heldeneigenschaften | a main character without heroic qualities
l'adjuvant | Récit | 1 | le personnage ou l'objet qui aide le héros | die Figur oder der Gegenstand, der dem Helden hilft | the character or object that helps the hero
l'opposant | Récit | 1 | le personnage ou l'objet qui s'oppose au héros | die Figur oder der Gegenstand, der dem Helden im Weg steht | the character or object that opposes the hero
le schéma quinaire | Récit | 1 | les cinq étapes d'un récit : situation initiale, élément perturbateur, péripéties, résolution, situation finale | die fünf Schritte einer Erzählung: Ausgangslage, Störung, Ereignisse, Lösung, Endlage | the five stages of a story: opening situation, disruption, events, resolution, final situation
l'épilogue | Récit | 1 | la partie finale, après la fin de l'action | der Schlussteil nach dem Ende der Handlung | the final part, after the action ends
le prologue | Récit | 1 | la partie qui précède le début de l'histoire | der Teil vor dem Beginn der Geschichte | the part before the story begins
le discours direct | Récit | 1 | les paroles rapportées exactement, entre guillemets | wörtlich wiedergegebene Rede in Anführungszeichen | words reported exactly, in quotation marks
le discours indirect libre | Récit | 1 | les paroles ou pensées d'un personnage mêlées au récit, sans guillemets ni « il dit que » | Worte oder Gedanken einer Figur mitten in der Erzählung, ohne Anführungszeichen und ohne „er sagte“ | a character's words or thoughts blended into the narrative, with no quotation marks or “he said”
le roman | Genres | 1 | un long récit imaginaire en prose | eine lange erfundene Erzählung in Prosa | a long imaginary narrative in prose
la nouvelle | Genres | 1 | un récit court avec peu de personnages et souvent une chute | eine kurze Erzählung mit wenigen Figuren und oft einer Pointe | a short narrative with few characters and often a twist
le conte | Genres | 1 | un récit court où le merveilleux est normal | eine kurze Erzählung, in der das Wunderbare normal ist | a short tale in which the marvellous is normal
le fantastique | Genres | 1 | un récit où l'on hésite entre une explication réelle et le surnaturel | eine Erzählung, bei der man zwischen echter Erklärung und Übernatürlichem schwankt | a story where we hesitate between a real explanation and the supernatural
l'épopée | Genres | 1 | un long poème qui raconte les exploits d'un héros | ein langes Gedicht über die Taten eines Helden | a long poem about a hero's feats
la chanson de geste | Genres | 1 | un poème du Moyen Âge sur les exploits guerriers | ein mittelalterliches Gedicht über Kriegstaten | a medieval poem about feats of war
la fable | Genres | 1 | un court récit qui contient une morale | eine kurze Erzählung mit einer Moral | a short tale with a moral
l'autobiographie | Genres | 1 | le récit que quelqu'un fait de sa propre vie | die Erzählung des eigenen Lebens | the story someone tells of their own life
la biographie | Genres | 1 | le récit de la vie d'une autre personne | die Erzählung des Lebens einer anderen Person | the story of another person's life
le e muet | Poésie | 1 | un e qui compte dans le vers seulement devant une consonne | ein e, das im Vers nur vor einem Konsonanten zählt | an e that counts in the line only before a consonant
l'octosyllabe | Poésie | 1 | un vers de huit syllabes | ein Vers mit acht Silben | a line of eight syllables
le décasyllabe | Poésie | 1 | un vers de dix syllabes | ein Vers mit zehn Silben | a line of ten syllables
la césure | Poésie | 1 | la coupe principale à l'intérieur d'un vers | der Haupteinschnitt innerhalb eines Verses | the main break inside a line
l'hémistiche | Poésie | 1 | la moitié d'un vers | die Hälfte eines Verses | half a line of verse
les rimes plates | Poésie | 1 | des rimes disposées AABB | Paarreime: AABB | rhymes arranged AABB
les rimes croisées | Poésie | 1 | des rimes disposées ABAB | Kreuzreime: ABAB | rhymes arranged ABAB
les rimes embrassées | Poésie | 1 | des rimes disposées ABBA | umarmende Reime: ABBA | rhymes arranged ABBA
le rejet | Poésie | 1 | un mot court renvoyé au début du vers suivant | ein kurzes Wort, das an den Anfang des nächsten Verses rutscht | a short word pushed to the start of the next line
la diérèse | Poésie | 1 | deux voyelles voisines prononcées en deux syllabes | zwei benachbarte Vokale werden als zwei Silben gesprochen | two neighbouring vowels pronounced as two syllables
la synérèse | Poésie | 1 | deux voyelles voisines prononcées en une seule syllabe | zwei benachbarte Vokale werden als eine Silbe gesprochen | two neighbouring vowels pronounced as one syllable
le calligramme | Poésie | 1 | un poème dont les mots forment un dessin | ein Gedicht, dessen Wörter ein Bild formen | a poem whose words form a picture
la ballade | Poésie | 1 | un poème du Moyen Âge avec trois strophes, un refrain et un envoi | ein mittelalterliches Gedicht mit drei Strophen, Kehrreim und Geleit | a medieval poem with three stanzas, a refrain and an envoi
le sens propre | Langue | 1 | le sens premier et concret d'un mot | die eigentliche, konkrete Bedeutung | the literal, concrete meaning
le sens figuré | Langue | 1 | un sens imagé : « un cœur de pierre » | eine bildliche Bedeutung: „un cœur de pierre“ | a figurative meaning: “un cœur de pierre”
le champ lexical | Langue | 1 | les mots d'un texte qui se rapportent au même thème | die Wörter eines Textes zum selben Thema | the words in a text related to the same theme
l'énoncé | Langue | 1 | ce qui est dit ou écrit dans une situation donnée | was in einer bestimmten Situation gesagt oder geschrieben wird | what is said or written in a given situation
le niveau de langue | Langue | 2 | familier, courant ou soutenu | umgangssprachlich, Standard oder gehoben | informal, standard or formal
l'isotopie | Langue | 2 | le réseau de sens qui donne son unité à un texte | das Bedeutungsnetz, das einen Text zusammenhält | the network of meaning that gives a text its unity
le protagoniste | Théâtre | 2 | le personnage principal de l'action | die Hauptfigur der Handlung | the main character in the action
la scénographie | Théâtre | 2 | l'organisation de l'espace de la scène : décor, lumière | die Gestaltung des Bühnenraums: Bild, Licht | the design of the stage space: set, lighting
la dramaturgie | Théâtre | 2 | l'art de composer une pièce | die Kunst, ein Stück zu bauen | the art of composing a play
le monologue | Théâtre | 2 | un personnage seul en scène parle à voix haute | eine Figur allein auf der Bühne spricht laut | a character alone on stage speaks aloud
la règle des trois unités | Théâtre | 2 | une seule action, un seul lieu, un seul jour | eine Handlung, ein Ort, ein Tag | one action, one place, one day
la vraisemblance | Théâtre | 2 | la règle classique : l'action doit sembler possible | klassische Regel: Die Handlung muss möglich wirken | classical rule: the action must seem possible
la tragi-comédie | Théâtre | 2 | une pièce à l'action grave, mais au dénouement heureux | ein ernstes Stück mit gutem Ausgang | a serious play with a happy ending
le drame | Théâtre | 2 | une pièce qui mêle le sérieux et le familier | ein Stück, das Ernstes und Alltägliches mischt | a play that mixes the serious and the everyday
le vaudeville | Théâtre | 2 | une comédie légère, pleine de surprises et de quiproquos | eine leichte Komödie voller Überraschungen und Verwechslungen | a light comedy full of surprises and mix-ups
la commedia dell'arte | Théâtre | 2 | un théâtre italien avec masques, types fixes et improvisation | italienisches Theater mit Masken, festen Typen und Improvisation | Italian theatre with masks, stock characters and improvisation
le comique de situation | Théâtre | 2 | on rit de ce qui arrive : quiproquo, surprise | man lacht über das Geschehen: Verwechslung, Überraschung | we laugh at what happens: mix-up, surprise
le comique de caractère | Théâtre | 2 | on rit du défaut d'un personnage | man lacht über den Fehler einer Figur | we laugh at a character's flaw
le comique de mots | Théâtre | 2 | on rit des paroles : répétitions, jeux de mots | man lacht über Worte: Wiederholung, Wortspiel | we laugh at the words: repetition, puns
l'invention | Argumentation | 2 | la recherche des idées et des exemples | die Suche nach Ideen und Beispielen | finding ideas and examples
la disposition | Argumentation | 2 | l'organisation des idées dans un plan | das Ordnen der Ideen in einer Gliederung | arranging ideas in a plan
l'élocution | Argumentation | 2 | la mise en mots, le style | das Formulieren, der Stil | putting into words, style
l'exemple | Argumentation | 1 | un cas précis qui illustre une idée | ein genauer Fall, der eine Idee veranschaulicht | a precise case that illustrates an idea
la citation | Argumentation | 1 | les mots exacts d'un auteur, entre guillemets | die genauen Worte eines Autors in Anführungszeichen | an author's exact words, in quotation marks
le plan analytique | Argumentation | 2 | problème, causes, solutions | Problem, Ursachen, Lösungen | problem, causes, solutions
le thème et le propos | Argumentation | 2 | ce dont on parle, et ce que l'on en dit | worüber man spricht und was man darüber sagt | what one talks about, and what one says about it
la métaphysique | Idées | 2 | la réflexion sur l'être, Dieu et la mort | das Nachdenken über Sein, Gott und Tod | thinking about being, God and death
l'éthique | Idées | 2 | la réflexion sur le bien et le mal | das Nachdenken über Gut und Böse | thinking about good and evil
l'esthétique | Idées | 2 | la réflexion sur l'art et le beau | das Nachdenken über Kunst und Schönheit | thinking about art and beauty
l'idéologie | Idées | 2 | un système d'idées politiques ou sociales | ein System politischer oder sozialer Ideen | a system of political or social ideas
l'idéalisme | Idées | 2 | la doctrine qui donne la première place aux idées | die Lehre, dass Ideen das Wichtigste sind | the doctrine that ideas come first
le matérialisme | Idées | 2 | la doctrine selon laquelle tout est matière | die Lehre, dass alles Materie ist | the doctrine that everything is matter
l'être et le paraître | Idées | 2 | l'opposition entre ce que l'on est et ce que l'on montre | der Gegensatz zwischen Sein und Schein | the contrast between what one is and what one shows
la psychanalyse | Idées | 2 | l'étude de l'inconscient, fondée par Freud | die Erforschung des Unbewussten, begründet von Freud | the study of the unconscious, founded by Freud
""")
NOTIONS = [x[:5] for x in _N]
for x in _N: e(x[4], x[5])
_F = R("""
La mer dansait sous le vent. | la personnification | 1 | La mer agit comme une personne. | Das Meer handelt wie ein Mensch. | The sea acts like a person.
Il est rusé comme un renard. | la comparaison | 1 | « Comme » relie les deux termes. | „Comme“ verbindet beide Teile. | “Comme” links the two terms.
Je meurs de faim ! | l'hyperbole | 1 | On exagère pour insister. | Man übertreibt, um etwas zu betonen. | You exaggerate for emphasis.
Je ne suis pas mécontent de toi. (= Je suis très content.) | la litote | 1 | On nie le contraire pour dire plus. | Man verneint das Gegenteil, um mehr zu sagen. | You deny the opposite to say more.
Mon grand-père s'est éteint cette nuit. (= Il est mort.) | l'euphémisme | 1 | On atténue la réalité. | Man schwächt die Wirklichkeit ab. | You soften reality.
Le jour il espère, la nuit il désespère. | l'antithèse | 1 | Jour / nuit, espérer / désespérer. | Tag / Nacht, hoffen / verzweifeln. | Day / night, hope / despair.
Une douce violence l'emporte. | l'oxymore | 1 | Deux mots opposés côte à côte. | Zwei Gegensätze nebeneinander. | Two opposites side by side.
Il pleurait des larmes de crocodile. (image très usée) | le cliché | 1 | L'image est trop utilisée, elle ne surprend plus. | Das Bild ist abgenutzt und überrascht nicht mehr. | The image is overused and no longer surprises.
Ses paroles sont du miel. | la métaphore | 1 | Image sans « comme ». | Bild ohne „comme“. | An image without “comme”.
J'ai vu la guerre. J'ai vu la faim. J'ai vu la peur. | l'anaphore | 1 | « J'ai vu » ouvre chaque phrase. | „J'ai vu“ steht am Anfang jedes Satzes. | “J'ai vu” opens each sentence.
Elle a lu tout Racine en une semaine. | la métonymie | 2 | L'auteur est nommé pour ses œuvres. | Der Autor steht für seine Werke. | The author stands for his works.
Il cherche un toit pour la nuit. (= une maison) | la synecdoque | 2 | La partie (toit) désigne le tout. | Der Teil (Dach) steht für das Ganze. | The part (roof) stands for the whole.
Le roi des animaux s'approcha. | la périphrase | 2 | L'expression remplace « le lion ». | Der Ausdruck ersetzt „der Löwe“. | The expression replaces “the lion”.
Je t'apprécie, je t'aime, je t'adore ! | la gradation | 2 | Les termes suivent une progression. | Die Begriffe steigern sich schrittweise. | The terms follow a progression.
Blanc bonnet et bonnet blanc. | le chiasme | 2 | L'ordre des mots est croisé. | Die Wortfolge ist gekreuzt. | The word order is crossed.
La Justice, les yeux bandés, tient une balance. | l'allégorie | 2 | L'idée de justice devient un personnage. | Die Idee der Gerechtigkeit wird zur Figur. | The idea of justice becomes a character.
Toute la salle applaudit. | la métonymie | 2 | Le lieu désigne les spectateurs. | Der Ort steht für die Zuschauer. | The place stands for the spectators.
Va, cours, vole ! | la gradation | 2 | Les verbes sont de plus en plus forts. | Die Verben werden immer stärker. | The verbs grow stronger and stronger.
Le billet vert domine l'économie. | la périphrase | 2 | L'expression remplace « le dollar ». | Der Ausdruck ersetzt „der Dollar“. | The expression replaces “the dollar”.
""")
FIGURES = [x[:5] for x in _F]
for x in _F: e(x[4], x[5])
