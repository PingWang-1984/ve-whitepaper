# VE · La vérité d’un énoncé

Veritas Enuntiationis · P. Wang · v1.1.1 · 2026-12-17 · Source 1.0.4

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [Français](fr.md) · [Español](es.md)

## Résumé · Traduction automatique, le texte chinois fait foi

Les grands modèles de langages généraux génèrent du texte probabilistement. Ils peuvent calculer quel symbole est le plus susceptible de venir ensuite, mais il manque un moyen de savoir si une proposition est vraie. Cela fait de l'hallucination de l'IA un problème structurel. Alors que le coût de la production de texte approche de zéro, les faux récits prolifèrent exponentiellement. Au-delà de la surcharge d'informations, le risque est que la vérité se soit diluée, obscurcie et impossible à identifier.

Les réponses actuelles, y compris la génération augmentée par récupération, les outils de vérification des faits et la logique formelle, fonctionnent au niveau des probabilités ou des symboles. Ils laissent une question fondamentale ouverte. Qu'est-ce que cela signifie pour qu'une proposition soit vraie?

VE (Veritas Enuntiationis, La Vérité d'une Utterance) propose une procédure que n'importe qui peut effectuer. Une proposition est considérée comme une vérité attestée si et seulement si, dans le domaine et la période spécifiés, elle est ancrée à une entité qui existe et a été observée. VE passe de la cohérence interne au sein d'un système symbolique à l'essai de cette ancre. Le cadre introduit quatre domaines, un axiome anticirculaire, des horodatages et un contrôle de version.

Les domaines de l’Entité, du Symbolique et de l’Observation donnent chacun lieu à un jugement indépendant. Les résultats restent séparés. Le domaine du Réel désigne le reste inépuisable après ces jugements.

L'architecture proposée comporte deux parties. Le dépôt de vérité stocke des ancres pour les entités et les relations, leurs histoires de versions et les horodatages. L'hypergraphe de vérité cartographie les phénomènes physiques aux entités théoriques, les relie à travers les hyperedges et utilise les méta-mappers pour générer de nouvelles structures. Ensemble, ils prendraient en charge les nœuds VEAI distribués et fourniraient aux systèmes d'IA un modèle mondial évaluable et une interface pour l'évaluation des revendications.

VE est un cadre métalogique ouvert. Toute partie indépendante peut répéter et vérifier un jugement. Sa valeur réside dans cette testabilité et dans son potentiel de soutenir l'infrastructure cognitive partagée par le dépôt de vérité et l'hypergraphe de vérité.

Mots clés — évaluation de la vérité, ancrage ontologique, séparation du domaine, axiome anticirculaire, dépôt de vérité, hypergraphe de vérité, hallucinations de l'IA, cadre métalogique

## 1. Pourquoi la vérité importe-t-elle ?

### 1.1 La vulnérabilité structurelle de la cognition humaine

La façon dont les humains ont accès à la langue, à la culture, à l'éducation et à des structures narratives bien structurées est pour la plupart indirectement obtenue. La vérité attestée est le résultat d'une détermination selon laquelle les intellectuels ont été nommés par un système de symboles et ont terminé l'ancrage et les tests dans le domaine Entité. La vérité attestée n'est pas éternelle, mais ouverte à "éventuellement constante" : elle est réelle dans la fenêtre actuelle du temps et peut être vraie dans le passé, maintenant et dans le futur, mais elle doit être confirmée par une vérification en temps réel. "Possiblement constante" signifie un phénomène qui est maintenant observé dans le domaine de l'entité et a été déterminé à être réel dans la fenêtre actuelle du temps, et dont la valeur véritable peut continuer au fil du temps, mais pas absolument éternellement, et doit être confirmée par une vérification en temps réel.

Prenez comme exemple l'acte social du mariage. Dans un environnement culturel, les aînés sont généralement conscients que les personnes doivent se marier. Lorsqu'on leur demande des raisons, ils sont souvent incapables de donner une réponse fondée sur le test. Ils ont juste dit, "Tout le monde se marie. Ce n'est pas la conclusion de leur examen de première main, mais le moment où ils accèdent au système linguistique, la réception continue de l'infiltration dans leur propre structure mentale sans le langage d'ancrage. Dans la plupart des cas, il est impossible pour la majorité des gens de faire la distinction entre ce qui est ma propre conclusion et l'idée que quelqu'un m'a inculqué. Ils ne peuvent pas dire la différence entre -I croire et -It est vrai. Parce que je crois en une religion, qu'elle soit vraie ou non, et c'est vrai. C'est une vérité de témoin éprouvée.

Le système cognitif humain, du point de vue du phénomène, montre une tendance à accepter l'information du domaine Symbolique et manque de mécanismes pour tester le domaine Entité. Les raisons peuvent être variées, et c'est précisément le résultat de cette cause structurelle que VE a été présenté.

Par exemple, une personne peut croire qu'un homme doit se marier et y vivre, mais si l'idée que cette personne doit se marier n'a jamais été testée si l'anachronisation est accomplie ou non dans le domaine de l'entité. Il a peut-être passé toute sa vie à utiliser une prémisse non testée, et sa structure cognitive n'a peut-être jamais été détectée : elle n'a pas encore été testée.

Ce phénomène est répandu à tous les niveaux du système cognitif humain, depuis l'opinion politique et le jugement moral jusqu'aux choix professionnels et aux systèmes de croyance. Chacun opère dans une certaine mesure sans être testé et les voit comme leur propre jugement, alors qu'en fait ils sont imprégnés par un symbole qui couvre la structure cognitive du domaine Symbolique.

Ainsi, la vulnérabilité structurelle de la conscience humaine réside maintenant dans le manque de capacité à tester le sujet dans un domaine de l'entité et à juger s'il répond à la norme de vérité révisée.

### 1.2 hallucination AI comme un accélérateur

Les hallucinations de l'IA en tant que phénomène sont nouvelles. Mais son noyau est une ancienne vulnérabilité structurelle et a été amplifié à un rythme exponentiel à l'ère de l'IA.

Au 1.1, nous décrivons la vulnérabilité structurelle de la conscience humaine : une personne peut passer sa vie à vivre une prémisse non éprouvée sans jamais être consciente de sa source. Cette vulnérabilité se répand lentement dans les sociétés traditionnelles. Une coutume ou un ensemble de concepts peut prendre des décennies pour pénétrer le tissu cognitif d'une génération. La vitesse à laquelle l'information émerge et transmet limite la vitesse à laquelle la valeur de vérité s'effondre.

Ai est venu, a changé tout ça.

Le texte produit par le modèle en grande langue n'est pas basé sur des conclusions basées sur des tests authentiques, mais plutôt sur une projection symbolique de la distribution statistique. Il n'a aucun sens, aucun corps, aucune capacité à tester la présence dans le domaine de l'entité. Il ne peut prédire que le prochain symbole dans le domaine Symbolique, basé sur la fréquence actuelle du texte existant. Il nage dans le domaine Symbolique humain, et le domaine Symbolique lui-même contient un grand nombre de propositions et d'entités non testées et indifférenciées. L'IA les répétait, pas les tester.

Cela donne un caractère unique au texte produit par l'IA : il peut produire une déclaration qui semble tout à fait confortable sans achèvement de l'ancrage. Il peut écrire un opinio juris entier sur le concept de mariage sans savoir exactement à quel type de relations sociales et biologiques ce concept correspond dans le domaine Entité. Il peut empaqueter une proposition non testée comme une conclusion possiblement vraie sans avoir testé aucun local et sortie avec une fluidité et une confiance très élevées.

Ainsi, l'effet réel de l'illusion de l'IA n'est pas de créer un « faux », mais d'accélérer la dilution de la valeur de vérité. Avant l'intervention de l'IA, un individu doit recevoir un grand nombre de conditions préalables non testées à travers le système linguistique pendant des décennies avant que sa structure cognitive ne soit couverte par le domaine symbolique. Maintenant, l'IA peut générer des dizaines de milliers de mots de texte auto-conforme en quelques minutes. Chacun semble réel et chaque partie coule logiquement sans savoir s'il faut ou non terminer l'ancrage dans le domaine Entité. Il fonctionne dans le domaine Symbolique, mais il est suspendu dans le domaine Entité.

Ces textes, dans le domaine Symbolique sont parfaits. Ils sont cohérents, structurés et conformes à toutes les règles du système linguistique. Mais ils ne pointent aucune entité réelle. Ce sont des vagues à vélo dans l'océan symbolique, pas des arbres qui poussent sur Terre.

Lorsqu'une personne reçoit de tels textes en grand nombre, sa structure cognitive entre dans un état étrange : elle reçoit beaucoup d'informations mais n'obtient pas d'ancrage. Sa quantité d'informations a augmenté, mais sa densité de valeur de vérité a diminué. Vérité La densité de la valeur, qui se réfère à la proportion d'allégations dans l'information ayant effectué des tests d'ancrage, est un indicateur du pourcentage de vérité observée dans les structures cognitives. Il ne savait pas ce qui était vrai, mais il sentait que beaucoup de choses étaient présentées comme vraies.

L'illusion d'IA n'est pas un dysfonctionnement technique, c'est l'agrandissement de vitesse du mécanisme de transmission de la vérité de la structure existante. Traditionnellement, l'effondrement de la vérité a pris des décennies pour infiltrer une génération de structures cognitives; et les illusions d'IA, avec une seule interaction, quelques secondes, peuvent créer des récits dans le domaine Symbolique qui ne se distinguent pas formellement de la réalité.

Ainsi, l'essence des illusions de l'IA n'est pas que l'AI est faux. AI n'a pas la capacité de mentir. C'est une vraie réponse sans ancrer. Le problème ne réside pas dans la réponse de l'IA, mais plutôt dans l'incapacité du destinataire à tester le sujet dans le domaine de l'entité et à le déterminer comme une vérité attestée. C'est ici que Ve intervient.

### 1.3 L'effondrement de la vérité va au-delà de la technologie

Les hallucinations de l'IA sont le cas le plus visible d'une vérité ratée, mais elle est loin d'être unique. L'effondrement de la valeur de la vérité s'est produit simultanément dans un certain nombre de domaines - dans la production académique, dans les récits politiques, dans les perceptions personnelles et dans le fonctionnement du système.

Dans la production académique, l'effondrement de la valeur de vérité est que la crédibilité d'un article ne dépend plus de si son affirmation a été faite dans le domaine de l'entité par anachronisme en tant que Vérité Witzsed, mais plutôt si elle a été publiée dans des revues crédibles et citée dans suffisamment d'articles de suivi. Un système fictive totalement conforme qui répond aux normes académiques dans le domaine Symbolique peut être diffusé comme -"une connaissance efficace" dans le monde universitaire. Il n'est plus nécessaire de se demander si l'affirmation fondamentale du document a été faite dans le domaine de l'entité en s'ancrer comme une vérité pleine d'esprit.

Dans les récits politiques, l'effondrement de la valeur de vérité est que l'efficacité d'un ensemble de récits politiques ne dépend plus de sa cohérence avec des faits vérifiables, mais plutôt de sa capacité à maintenir sa propre cohérence interne et à mobiliser suffisamment d'identité émotionnelle. Les politiciens peuvent construire un ensemble cohérent de récits logiques sur la base desquels les politiques sont élaborées et les gens mobilisés sans aucune entité réelle.

Dans la connaissance personnelle, l'effondrement de la valeur de la vérité se manifeste dans l'incapacité d'une personne à distinguer entre Je crois et C'est vrai. Il a peut-être dirigé un grand nombre de locaux non testés tout au long de sa vie, mais il n'a jamais été au courant de leur source. Sa quantité totale d'informations a augmenté, mais sa densité de la vérité attestée a diminué - c'est-à-dire la proportion des informations qu'il a reçues qui avaient terminé l'ancrage et qui ont été jugées avoir diminué. La plupart des informations avec lesquelles il est entré en contact étaient dans le domaine Symbolique, mais pas dans le domaine Entité, ou testées comme vérité amère.

Dans le fonctionnement du système, l'effondrement de la valeur de vérité se manifeste par le fait que l'efficacité de l'information qui circule dans le système dépend du point de savoir si elle soutient l'autonomie du système plutôt que si elle est réelle. Le système peut être basé sur un ensemble de récits non testés pour la politique, l'allocation des ressources et la prise de décisions, tandis que l'ensemble du système peut fonctionner sur la base du domaine symbolique propre, plutôt que sur l'entreprise du domaine entité.

La caractéristique commune de ces domaines est qu'ils remplacent les mots -Entity faire des affaires avec les mots -Symbolic domains own agree-. comme standard pour la valeur de vérité. Ils ne mentent pas délibérément, mais permettent plutôt au système de symboles de circuler sans jamais établir un mécanisme d'essai de valeur de la vérité.

Le point clé de l'illusion de l'IA n'est pas qu'elle crée une nouvelle forme d'effondrement de la vérité, mais parce qu'elle sert d'accélérateur pour la vulnérabilité cognitive des structures qui se sont accumulées sur des milliers d'années à un rythme exponentiel en quelques années. Ce n'est pas la source du problème, c'est le prisme de ce qui a finalement été vu.

L'effondrement de la valeur de vérité est universel, et l'illusion technique d'IA n'est que son entité observable à grande échelle la plus visible — cette partie du processus de détermination de VE qui peut être examinée, testée et exportée en tant que vérité attestée ou fausse.

## 2. Lorsque les outils existants échouent

### 2.1 La portée limitée de la vérification des faits

La prémisse opérationnelle de la vérification des faits est qu'une déclaration peut être divisée en plusieurs faits atomiques discrets et vérifiables. Il suppose que le monde est composé d'unités de valeur de vérité isolées, telles que des briques dispersées sur le sol, et qu'un test bloc par bloc confirmera si l'ensemble du bâtiment est solide ou non.

Cette hypothèse s'est effondrée dans la génération de l'IA. Un faux récit généré par l'IA n'est souvent pas composé de faits individuels faux. Il s'agit d'un système complet de milliers d'énoncés qui se renforcent mutuellement, logiques et qui s'autoconforment. Vous pouvez vérifier chacun de ces atomes un par un, et ils peuvent être réels — à l'intérieur de la fiction, ils sont conçus pour se prouver. Mais quand on met tous les faits ensemble, ce qu'on obtient, c'est toujours un monde de fiction qui n'a rien à voir avec ça.

La vérification factuelle est partielle. Elle ne signifie que "false", "Cette référence n'existe pas", mais elle ne peut pénétrer un faux récit complet, auto-conformisant et bien structuré. Quand une source fictive est injectée dans assez de faits réels, qui peuvent être vérifiés indépendamment par les faits, le contrôle des faits devient complice de faux récits — il fournit une légitimité fragmentaire pour ce monde fictive.

La vérification factuelle est un microscope. Mais le faux récit est une forêt entière. Vous regardez chaque feuille avec un microscope, et vous ne voyez jamais la forêt brûler.

C'est pourquoi elle n'a pas pu accomplir l'étape requise par le VE : ce n'était pas la cohérence des faits et enregistrements atome individuels, mais que la proposition elle-même existe ou non dans le domaine de l'entité, qu'il y ait une entité physique, si c'est l'entité naturelle, qu'il y ait ou non un claquage des phénomènes, et, s'il n'y a pas de domaine de l'entité, à laquelle appartient le titre.

### 2.2 Ancrage de surface dans RAG et recherche

La logique de RAG est de permettre aux modèles de rechercher des données externes avant qu ' elles ne soient générées, en utilisant les résultats comme contexte dans lequel ils sont générés. Cela ressemble à de l'ancrage -- les modèles ne sont plus créés dans un vide, mais ils sont récupérés à partir de "vraies données".

Mais "Rechercher" ne signifie pas "valeur de vérité". Le moteur de recherche est trié en fonction de la pertinence, pas en fonction de la vraie valeur - il ne fait pas la distinction entre "semblablement raisonnable domaine Symbolique auto-conforme" et "vérité attestée qui existe déjà dans le domaine Entité". Si le modèle tend à produire une fausse vue, RAG trouvera pour elle des éléments qui soutiennent cette fausse idée, qui existe déjà sur Internet et qui sont également faux. En d'autres termes, au lieu d'intercepter les illusions, RAG peut fournir des preuves pour les hallucinations.

Plus mortellement, RAG ne peut gérer que l'appariement au niveau des symboles. Il a réduit le mot "réel" à "similaire". Le modèle trouve un texte d'une base de données externe qui est le plus semblable à ce qui est généré, puis le produit avec confiance. Mais il n'a jamais répondu à une question plus fondamentale : le texte lui-même, s'ancre-t-il dans une entité réelle ?

La recherche renforce le sentiment de sécurité pour nous, non pas la valeur de vérité, mais l'apparence d'ancrage. Il ne résout pas les hallucinations, mais fournit plutôt de meilleurs déguisements pour eux.

### 2.3 Pourquoi la logique formelle laisse la question de vérité ouverte

La logique de forme est une discipline stricte, mais elle ne traite jamais de la valeur de vérité. Il traite de la validité du raisonnement.

Un raisonnement logiquement parfait dont la conclusion dépend entièrement de la prémisse de la valeur de vérité. La logique vous dit que si votre prémisse est vraie, alors votre conclusion doit être vraie. Il peut même vous dire comment dans quel des étapes du raisonnement la fausseté a surgi. Mais il ne peut pas vous dire si votre prémisse est ancre sur une entité réelle.

C'est exactement la limite de la logique de forme : elle fonctionne à l'intérieur d'un système de symboles et n'a pas d'interface avec l'existence elle-même. Il peut tester si le chemin de poussée est fermé, mais pas si la prémisse elle-même est vraie.

Nous pouvons construire un système logiquement complètement concilié, et toutes ses étapes de raisonnement sont parfaites, mais ce qu'il décrit comme le monde n'a rien à voir avec lui. C'est un monde faux qui peut être justifié par la logique de la forme. La logique de la forme est une carte du raisonnement, mais elle ne vous dit jamais si la terre sous vos pieds est réelle.

Pour voir un exemple spécifique:

Lieu 1: Tous les organismes commençant par "A" sont des oiseaux.

Lieu 2 : Big Panda est une créature qui commence par -A.

Conclusion : Le grand panda est un oiseau.

Dans la logique formelle, ce raisonnement est valable — parce que sa structure est la suivante: tous les P sont Q; S appartiennent à Ps; et donc S appartient à Qs. Il n'y a pas de mesures contraires aux règles, comme le montre la relation d'extrapolation.

Mais sa prémisse est en soi fausse. Localisation 1, Tous les organismes commençant par A sont des oiseaux, ne correspond pas au domaine de l'entité, est une construction linguistique; Localisation 2, .Big Panda est un A-Starter, bien que établi au niveau linguistique, ne correspond pas aux faits biologiques. Donc ce raisonnement fonctionne en termes formels, mais il ne signifie rien dans le domaine Entité.

La logique de la forme prouve que le "big panda est un oiseau" est "justement dérivé", mais il ne peut pas répondre à la question si le grand panda est un oiseau ou non. Il n'est pas en mesure de vérifier que les précedents 1 et 2 sont les entités requises pour les anchois.

Lorsque VE fait face à une forme de raisonnement logique, elle ne vérifie pas les étapes d'extrapolation, mais vérifie d'abord si chacun de ses locaux est complété dans le domaine Entité:

Pour la première condition, tous les organismes commençant par A sont des oiseaux, VE effectue la récupération inverse. Dans le domaine Entité, il y a un grand nombre d'organismes qui commencent par un A mais non des oiseaux : l'alligator est reptile, la fourmi est insecte et le singe est mammifère. En raison de l'existence de demandes reconventionnelles physiques établies, cette revendication a été trouvée dans le domaine de l'entité.

Dans le cas de Premise 2, "Big Panda" est une créature commençant par un A, VE localisera l'entité "Big Panda" pour confirmer son existence dans le domaine Entité, mais déterminer que sa classification biologique (le Grand Panda est une section ours) ne se rapporte pas à "Bioby commençant par un A". Ainsi, la prémisse est également inexploitée dans le domaine de l'entité.

Lorsque les deux conditions préalables sont jugées fausses, VE n'entrera pas dans la phase d'extrapolation. Il exportera directement un rapport de jugement: ce raisonnement est formellement valable, mais la conclusion de ce raisonnement ne peut pas être jugée comme étant la vérité attestée dans le domaine de l'entité.

### 2.4 Le piège de la consistance sémantique

Le piège le plus dangereux est l'harmonie sémantique.

Un système de charade qui est auto-dépréciant, auto-supportant et l'auto-circulation au sein d'un symbole de langue donne aux gens l'illusion de la valeur de vérité assez. Les illusions générées par l'IA sont les plus indistinguables des fausses narrations qui circulent avec la logique, la cohérence interne et correspondent pleinement aux attentes du lecteur. Ce ne sont pas des informations dispersées, mais bien codées, compréhensibles et même autodéfendues.

La sémantique nous donne un sentiment de sécurité aussi faux que la probabilité. Parce que l'autoconciliation n'égale jamais l'entité d'ancrage. Un système peut être parfait pour lui-même tout en étant complètement vidé dans le domaine Entité. Il ne correspond à aucune entité réelle; c'est un jeu de symbole auto-cyclé.

C'est le meilleur fonctionnement des structures qui existent. Il ne crée pas de mensonges grossiers, il crée encore un autre ensemble de récits fins et confortables qui font que les gens se sentent raisonnables. Elle s'authentifie à l'intérieur de la limite du symbole et ne touche jamais le domaine Entité. Et si une personne n'avait que le critère de la sémantique, il ne serait jamais en mesure de la percer à l'intérieur du système. Parce qu'il n'a pas pu trouver le pied en dehors de la langue qui ferait une fausse apparence.

Ce que Ve va faire, c'est fournir cette nourrice.

Ce n'est pas un substitut à la logique, ce n'est pas un substitut à la recherche, ce n'est pas un substitut à la vérification des faits. Il rétablit, là où tous ces outils ont échoué, un canal de la limite des symboles au domaine Entité.

## 3. Les origines de la VE

### 3.1 De la cohérence logique au VE

Il y a eu beaucoup de théories dans l'histoire humaine sur l'approche de la vérité, mais la plupart d'entre eux partagent une prémisse cachée: que les observations et les marqueurs de valeur de vérité existent dans le langage.

De la philosophie de Platon à l'esprit absolu de Hegel, des principes de preuve de logique aux textes post-modernismes, ils placent chacun le test de "real" quelque part dans le système linguistique d'une manière différente. L'authenticité d'une proposition peut être déterminée en analysant la relation interne au sein du système linguistique. Les logiques examinent si la forme du raisonnement est efficace, la sémantique analyse la compatibilité entre les mots et les mots, et les systémistes évaluent si une proposition s'inscrit dans un réseau entier de croyances. Ils sont tous coincés dans la ligne de symbole. Ils n'ont jamais fait ce pas dans le monde en dehors de la langue.

Et ça a commencé par ce "pas-à-pas".

Son point de départ est une question extrêmement simple et très simple: quand vous déterminez qu'une déclaration est vraie, que décidez-vous réellement?

Vous déterminez si la proposition est compatible dans le système linguistique, mais plutôt si elle correspond à une entité physique, une entité théorique, un symbolisme ou une entité d'expérience, et sur cette base jugez si elle a été nommée dans ses dimensions respectives, ancrage et marquée comme «vérité attestée».

### 3.2 L'engagement central de la VE

Il ne s'agit pas d'un ensemble de théories sur la vérité, mais d'un ensemble de procédures d'arbitrage pouvant être rendues publiques. Ce qu'il fait, c'est : quand une déclaration apparaît devant vous, comment jugez-vous si elle est vraie ? VE a répondu en le testant dans les dimensions spécifiées et en l'exportant vers la "vérité attestée" par une procédure de détermination exécutoire publique.

Le processus décisionnel en matière d'équité en matière d'emploi comporte les six étapes suivantes :

Étape 1 : prétest anti-cercure

Avant de passer à la procédure de décision, vérifier s'il existe une dépendance autodirectionnelle ou un cercle fermé à l'égard de la chaîne d'ancrage du PP en question. Si la chaîne de dépendance est fermée, le système n'entre pas dans un test de suivi et est directement jugé comme étant invalide logiquement et met fin à la procédure. Cette règle s'applique aux propositions dans toutes les langues du sujet, mais pas à la méta-règle du cadre propre au VE.

Étape 2: Entrez la proposition

Reçoit le sujet à déterminer et marque son origine et sa date de soumission. La VE n'examine pas la crédibilité ou la source de la proposition, et toute proposition peut entrer dans le processus décisionnel.

Troisième étape: Dissocier l'affirmation

La proposition de démontage complexe P dans un certain nombre d'atomes testés indépendamment affirmant A1, A2,... Une. Chaque affirmation atome doit indiquer un objet clair ou une structure de relation.

Étape 4: recherche

Pour chaque atome, Ai, dans le domaine existentiel spécifié R (domaine entité, domaine symbolique, domaine observationnel), récupère les enregistrements anachronologiques d'entités correspondant à cette revendication. Récupérer nécessite une correspondance des balises de temps T avec les numéros de version pour s'assurer que l'enregistrement actuel est la version valide la plus à jour. Le dépôt de la vérité stocke les documents d'ancrage de l'entité, pas le sujet lui-même, et est donc récupéré à l'entité de l'entité plutôt qu'à la conclusion.

Si le résultat de la recherche est "non-charnant", le système ne produit pas directement "indéterminée" mais étiquette cette affirmation comme "nouvelle entité potentielle" et entre dans un processus pour créer une nouvelle entité. Si l'usinage est passé, le système génère des enregistrements d'ancrage temporaires pour l'entité et passe à l'étape suivante.

Étape 5: Détermination de l'existence

Sur la base des résultats de recherche d'ancrage, l'existence réelle de l'entité est vérifiée sous le domaine correspondant R et l'étiquette temporelle T. Les critères d'existence des essais varient en fonction de leurs dimensions:

Dans le domaine de l'entérabilité (R=E), en s'appuyant sur la PHysicité, la théorie et les tests répétés des phénomènes;

Dans le domaine symbolique (R=S), en s'appuyant sur la position juridique et la logique d'un système de symboles;

Dans le domaine Observationnel (R=O), en se fondant sur l ' apparence réelle alléguée de l ' expérience par la première personne, le juge doit être la source de l ' expérience; l ' observateur non de première main n ' a pas le droit d ' accéder au canal de détermination du domaine Observationnel.

Si l'ancrage n'est pas terminé, cette étape ne sera pas franchie.

Étape 6: Rapport sur la valeur de la vérité de sortie

Génère un rapport sur la valeur de vérité contenant:

b) Les réclamations d ' Atom en attendant que l ' objet soit déterminé et décomposé;

a) Le statut de chaque affirmation comme indépendante dans chaque dimension (réel/faux/indéterminé);

Marque logique non valide (si elle est déclenchée au premier tour);

les voies d'enregistrement et d'essai;

Note de temps de trois dollars (occupation Texiste, temps d'observation Tobserve, temps de décision Tjuge);

Numéro de version et description vérifiable du sexe. (Pour plus de détails sur la mise en œuvre, voir le chapitre 7)

La valeur de vérité triade est énumérée séparément dans le rapport et ne correspond pas à une seule conclusion. Le type de valeur de vérité de la sortie VE est «vérité attestée», qui est le résultat d'une décision qui a été nommée et testée. La vérité attestée n'est pas pour toujours réelle, mais dans un état ouvert de "éventuellement constante" : elle peut durer sur l'axe du temps, mais doit être vérifiée en temps réel pour confirmer si elle est encore valide. VE ne produit pas "éventuellement constant" comme un statut de détermination indépendante, et ne traite pas la forme jusqu'à la valeur de vérité; tous deux font partie du contexte théorique et n'entrent pas dans le canal de détermination. L'"observation" de la valeur de vérité signifie en VE que l'état d'existence dans le domaine Entité est cartographié au domaine Symbolique, lui permettant d'être nommé, ancrer et juger, plutôt que de "voir de ses propres yeux".

### 3.3 VE et la correspondance, la cohérence, les théories pragmatiques et de redondance et la convention T

Dans le spectre de la théorie des valeurs réelles, VE est le plus proche de la conformité. Cependant, il a opéré la conformité d'une manière jamais réalisée par la doctrine.

La compatibilité soutient qu'une vie est appelée vérité, et seulement quand elle correspond aux faits. Mais la théorie de la conformité n'a jamais répondu explicitement à une question clé: Comment peut-elle être testée en termes de la conformité? VE a répondu à cette question en utilisant la Doctrine existante : La conformité n'est pas une approche sémantique vague, mais la précision de l'entité dans les dimensions spécifiées. Une mission intitulée True, quand et seulement quand elle utilise une dimension et une étiquette temporelle spécifiées pour anachroniser dans une entité réelle et termine le test de présence. La cohérence est restée au niveau de la proposition, qui doit correspondre à la réalité, que VE convertit en un processus décisionnel exécutoire.

C'est l'opinion constante qu'une vie est appelée vrai, quand et seulement quand elle est compatible avec tout le système de foi. VE ne nie pas la validité de l'intégration dans le domaine Symbolique — un système de symboles autoconformisants peut être établi à l'intérieur, mais il ne reconnaît pas l'intégration comme étant une valeur de vérité. Une proposition peut être intégrée dans le domaine Symbolique, mais elle peut encore être falsifiée ou indéterminée dans le domaine Entité. L'intégration est la condition pour qu'un système de symboles fonctionne, et non la base de la détermination de la valeur de vérité. Un système fictionnel parfait peut être cohérent, mais ce n'est pas un monde réel.

Il est jugé pratique qu'une ligne de vie soit réelle et utile dans la seule pratique. Il ne reconnaît pas non plus ce critère. Utile n'est pas un attribut de valeur vérité, c'est une propriété d'outil. Une fausse narration peut être extrêmement utile pour réconforter, préserver le pouvoir et faire avancer l'action. Mais "utile" ne donne pas un symbole de suspense ancreant sur la théorie de l'existence. Si une proposition est utile, cela ne signifie pas nécessairement qu'elle existe dans le domaine de l'entité. Le prolétariat est immortel, par exemple. Le slogan a été extrêmement utile pendant l'ère soviétique, il a mobilisé des générations dans la production et la guerre, en maintenant le fonctionnement des grands États. Dans le cadre de la théorie pratique, il a été autrefois considéré comme la vérité. Cependant, cet événement historique testable de la rupture de l'Union soviétique a apporté une ancre définitive pour l'entité qui est peut-être immortelle. C'est utile, mais c'est faux.

La théorie redondante est basée sur le mot "real", mais elle ne traite pas des dimensions dans lesquelles "real" est établi. Le noyau de l'EE n'est pas de nier le mot -real, mais plutôt de distinguer entre trois secteurs - lorsque la théorie redondante dit que -la neige est blanche - est vrai et -le soleil est blanc , VE dira, -Dans le domaine Entité, la neige est blanche; dans le domaine Observationnel, la neige est blanche; dans le domaine Symbolique, la neige est blanche.

Le T.P. de Taski est réel. ⇔ P) partage avec VE une intuition de bas niveau qui est vrai, n'ajoute pas au contenu cognitif. Mais le protocole T reste entièrement à l'intérieur du domaine Symbolique (R=S) - il décrit une relation de mappage entre les niveaux de langue, et ne traite pas de la philaté en dehors du langage. Et Ve a introduit une triple extension basée sur l'accord T:

Temps: T accepte de ne pas traiter la question de la valeur de vérité au fil du temps, et VE écrit T dans la formule comme condition pour la détermination.

Physique : L'engagement T est une carte auto-conforme de la langue, et VE exige que le titre existe dans le domaine Entité.

Sortie à trois niveaux : T a accepté d'exporter une seule valeur de vérité, et VE a testé séparément les résultats indépendants dans le domaine Entité, Domaine Symbolique, Domaine Observationnel.

Ainsi, la VE ne peut être classée comme une théorie de vérité traditionnelle. Ce n'est ni une continuation de la doctrine, ni une variation de la théorie cohérente, ni une application de la doctrine pratique. La théorie traditionnelle de la valeur de vérité traite principalement de la valeur de vérité ou de valeurs de vérité, mais sur la base de laquelle VE introduit plus de temps marqueur T et triangulation d'utiliser l'observation de vérité comme point de départ pour l'évaluation de la vérité. L'« observation » dans VE n'est pas un système « visible », mais plutôt la cartographie de l'état de présence dans le domaine Entité en une structure testable au moyen d'un système de symboles réutilisables qui lui permet d'être nommé, identifié et jugé. VE s'occupe de la vérité constatée, c'est-à-dire si une proposition a été observée, mesurée et testée dans des dimensions spécifiées. Il ne traite pas avec .. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . La sortie VE est toujours le résultat d'une décision qui a été nommée et testée.

Sur la relation entre la production à trois niveaux et le projet de dépôt de vérité:

La production à trois niveaux en tant que détermination de l'EV est conservée au niveau théorique pour déterminer le statut d'indépendance dans chaque dimension de la proposition. Mais dans la construction technique du dépôt de vérité, il est principalement enregistré et stocké comme ancrage par domaine Entité et Domaine Symbolique. La sortie du domaine Observationnel n'est pas stockée en tant que grande source de données dans la vérité et n'existe qu'en tant que couche de certification auxiliaire. Les documents stockés en vérité sont principalement enregistrés comme domaine Entité et ancrage du domaine Symbolique, et la valeur de vérité du domaine Observationnel n'est pas incluse dans le stockage en vrac mais seulement comme une confirmation théorique. Cette distinction permet à VE de maintenir son intégrité théorique tout en étant opérationnelle par l'ingénierie.

## 4. Les axiomes de base

### 4.1 L’axiome de VE

La procédure VE repose sur un seul axiome irréductible.

Une proposition est vraie si et seulement si elle est ancrée à une entité existante dans le domaine pertinent.

VE distingue trois types d'ancrage par domaine. Les entités physiques ou théoriques ancrent les revendications dans le domaine Entité, les entités symboliques dans le domaine Symbolique et les entités expérientielles dans le domaine Observationnel. Chaque domaine donne son propre jugement. Aucun ne dépasse les autres.

L'axiome énonce les conditions fondamentales de la vérité métaphysique. Comme procédure, VE retourne la vérité témoin, un résultat dont le référent a été nommé, ancré, observé et testé.

VE rend des jugements dans les domaines de l'entité, de la symbolique et de l'observation.

VE fournit une règle pour attribuer des valeurs de vérité. Sa portée est la question de savoir quand une déclaration peut être jugée vraie.

La formule complète pour la vérité témoin suit.

`True_obs(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ Witnessed(E, R, T_observe)]`

Notation

P indique la proposition à l'étude.

R désigne le domaine de l'arbitrage (entité, symbolique ou observationnel).

`T_exist` indique le temps d'existence.

`T_observe` indique le temps d'observation.

E désigne l'entité à laquelle la proposition est ancrée.

Deux conditions inséparables expriment l'axiome.

D'abord, l'ancrage. La proposition P doit correspondre précisément à une entité E. Ceci peut être un objet physique, une entité théorique, une entité symbolique ou une entité expérientielle. Il doit être possible de l'identifier et de le localiser.

Deuxièmement, l'existence. L'entité ancrée E doit exister dans le domaine spécifié R à `T_exist` .

Les deux conditions sont nécessaires. L'absence d'ancrage laisse la proposition indéterminée. L'absence établie le rend faux. Si l'ancrage et l'existence sont maintenus, mais que l'observation est incomplète, le jugement est suspendu ou la proposition demeure en dehors de la voie d'arbitrage.

La cohérence logique, la forte probabilité et la croyance majoritaire sont insuffisantes. VE nécessite à la fois l'ancrage et l'existence.

La vérité dans le domaine de l'entité nécessite une chaîne de phénomènes testable publiquement. La vérité dans le domaine Symbolique nécessite une position et une cohérence valables au sein du système symbolique. Chaque jugement est indépendant. La vérité du domaine de l'entité n'a pas besoin d'une ancre symbolique. La vérité symbolique ne peut garantir l'existence physique.

VE est un méta-cadre qui ne relève pas de sa propre procédure.

### 4.2 La fonction de vérité

La formule de la vérité complète

`True_obs(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ Witnessed(E, R, T_observe)]`

Interprétation

Dans le domaine R, avec le temps d'existence `T_exist` et temps d ' observation `T_observe` , la proposition P est considérée comme une vérité attestée si et seulement s'il y a une entité E à laquelle P est ancré, E existe à `T_exist` , et E a été observé à `T_observe` .

Notation

P indique la proposition à l'étude.

R indique le domaine de l'arbitrage. `R_E` est le domaine de l'entité, `R_S` le domaine symbolique et `R_O` le domaine Observationnel.

`T_exist` indique le temps d'existence.

`T_observe` indique le temps d'observation.

E désigne l'entité à laquelle la proposition est ancrée.

Cinq états de production

1. Vrai (vérité attestée). L'ancrage, l'existence et l'observation sont établis.

2. Faux. l'ancrage réussit et le test d'existence établit l'absence.

3. Indéterminé en raison d'un ancrage défectueux. L'ancre ne peut pas être établie.

4. L'ancrage et l'existence sont établis à l'extérieur du canal de décision. L'observation est incomplète et il n'y a pas de chaîne d'inférence de Li validée.

5. Le jugement suspensif. l'ancrage et l'existence sont établis. L'observation est incomplète, mais il y a une chaîne d'inférence de Li validée.

Résistance possible de la vérité

La persistance est une propriété possible d'un vrai jugement au fil du temps. Une proposition vraie peut rester vraie dans un intervalle ultérieur, sous réserve de nouveaux tests. Ceci est distinct de la suspension ou du maintien à l'extérieur de la voie d'arbitrage.

Horodatage et métadonnées

L'heure du jugement `T_judge` fait partie des métadonnées du rapport. Chaque rapport doit consigner `T_judge` pour la traçabilité. Les temps d'existence et d'observation entrent dans les conditions de vérité. Le temps de jugement n'est qu'un record.

Séparation de domaine et produits indépendants

Les domaines de l’Entité (`R_E`), du Symbolique (`R_S`) et de l’Observation (`R_O`) sont évalués séparément. Aucun résultat ne remplace un autre. Une même proposition peut avoir des valeurs de vérité différentes selon le domaine.

Exemples

Einstein est mort. Vrai (vérité attestée).

L'actuel Roi de France est chauve. Faux (ancre, avec un test d'existence négative).

L'existence de la constante Planck dépend de l'observation consciente. Indéterminé en raison d'un ancrage défectueux.

La vie à base de carbone existe sur une exoplanète non confirmée dans la Voie lactée. En dehors de la voie d'arbitrage.

La vitesse de la lumière était invariante en 1880. Jugement suspensif (inférence théorique disponible, observation expérimentale encore en cours).

Exemption au niveau des métadonnées

VE est un méta-cadre qui ne relève pas de sa propre procédure.

### 4.3 L'axiome anticirculaire

#### 4.3.1 Définition du raisonnement circulaire

Le raisonnement cyclique est une structure logique auto-indiquante. Un système de charade ou de proposition, dont la légitimité dépend en fin de compte d'elle-même, constitue un argument circulaire.

Les formulaires de base sont les suivants:

A est la raison pour laquelle c'est vrai à cause de B.

B est vrai à cause de A.

À plus grande échelle, il peut se développer en chaînes circulatoires complexes:

A dépend de B, B dépend de C, C dépend de D... et finalement D dépend de A.

La forme la plus cachée du raisonnement circulaire n'est pas un -I me prouve directement, mais plutôt le déguisement des propositions originales comme conclusions finales à travers un ensemble de structures de raisonnement apparemment indépendantes. Il ne nie pas la règle de la logique ; il est souvent extrêmement logique ; plutôt que d'éviter les disputes, il se décore avec des disputes. Son seul défaut est qu'il ne peut trouver aucun alimentateur externe non autonome.

#### 4.3.2 Comment fonctionne le contrôle anticirculaire

L'axiome anti-cercure est un seuil dur pour le processus de détermination de l'EV : toute proposition qui, s'il se révèle exister dans une chaîne de dépendance avant d'entrer dans le test, ne va pas directement dans la recherche d'ancrage, mais passe plutôt par l'ancre externe. Si le cycle est complètement fermé et qu'il n'a pas d'alimentation externe, la proposition est marquée comme étant « logiquement invalide » et n'entre pas dans le processus de détermination ultérieur.

C'est moi. Principes fondamentaux

L'axiome anti-cercure peut être exprimé comme une règle simple de décision:

`True_obs(P, R, T_exist, T_observe) ⇒ ¬Circle(Dep(P), R, T_exist)`

Cette règle s'applique aux propositions dans tous les langages d'objet, mais pas aux méta-règles du propre cadre de VE. Cela signifie que si l'on découvre qu'une proposition est témoin de la vérité sous le domaine R et les marqueurs du temps, alors la chaîne de confiance sur son existence doit être non-cyclique.

II. Processus opérationnels

Lorsque le VE reçoit une proposition, le mécanisme anticirculatoire commence avant l'essai:

Le système suit la chaîne de dépendance à l'égard du sujet vers le haut et suit sa structure d'appui étape par étape.

Si la chaîne de dépendance se pointe finalement vers elle-même, c'est-à-dire pour former un cercle fermé, le système ne met pas immédiatement fin à la détermination, mais entre dans la règle d'attribution de l'ancre externe.

S'il y a au moins un noeud dans le cycle qui peut être tracé vers une entité externe, le cycle est présélectionné et le sujet est admis dans le canal de détermination ultérieur.

Si le cycle est complètement fermé et qu'il n'y a pas d'ancre externe, le système marque directement le caractère comme étant --logiquement invalide, sans entrer dans la phase d'encorçage ou de contrôle existentiel.

Le processus n'implique pas de juger du contenu de la proposition ni de présélectionner ses sources. Elle n'examine qu'une seule condition structurelle: si la proposition est logiquement autosuffisante et dans quelles conditions elle peut être mise à disposition de l'extérieur.

III. ÉCHANGE DE COMPTES

Lorsque le système détecte une chaîne de cycle de dépendance, il ne met pas immédiatement fin à la détermination, mais vérifie si au moins un noeud de la chaîne est traçable à une entité externe. L'inspection suit les étapes suivantes et ne peut être effectuée ni échangée.

Étape 1: Positionnement des nœuds du cycle

Le système marque tous les nœuds participants dans la chaîne de dépendance (A s'appuie sur B, B s'appuie sur C et finit par revenir à A). Ces nœuds font l'objet de la détermination.

Étape 2: Vérifiez chaque noeud pour l'accès externe

Pour chaque nœud du cycle N, le système effectue les essais suivants:

Vérifie si le noeud pointe vers une seule entrée dans le domaine Entité (%2) `R_E` ) ou domaine symbolique ( `R_S` L'entité qui est déjà au milieu de l'ancrage. N est considéré comme « extraordinaire » si l'entité a un document d'ancrage clair dans la vérité et que le document n'est pas expiré.

Si l'entité à laquelle se réfère ce nœud n'a pas encore achevé l'ancrage, elle continue de remonter le long de la chaîne de dépendance de l'entité jusqu'à ce qu'une entité externe qui a terminé l'ancrage soit trouvée ou atteigne une limite qui ne peut être tracée plus loin.

Si, dans le processus de retour en arrière, on découvre que le noeud se pointe en fin de compte vers lui-même ou vers un nœud qui est également dans un anneau fermé, alors le noeud est déterminé comme étant "pas d'ancre extérieure".

Conditions aux frontières extérieures identifiées par ancre:

La vérification externe de l'ancrage n'est activée qu'après la détection du cycle, sans préjudice du processus décisionnel sans proposition cyclique.

La vérification est « Y a-t-il un enregistrement anachronique de l'entité dans son statut de vérité qui n'a pas expiré » et n'exerce pas à nouveau l'évaluation de la vérité de cet enregistrement. Le document d'ancrage inexpiré dans le statut de vérité est lui-même un document de la décision du VE et ne rejuge pas sa véritable valeur au stade de pré-sélection, à condition qu'il existe et soit valide.

L'entité du domaine observationnel n'agit pas comme une fourche parce que la valeur de vérité du domaine observationnel n'entre pas dans la vérité et qu'il n'y a pas d'enregistrement de rétroactivité publique.

Condition de terminaison de rétrotrace : Lorsqu'il y a rétrotraces à un nœud dans le domaine Entité ou Domaine Symbolique sans aucun enregistrement d'ancrage et qu'aucune trace supplémentaire de la chaîne de dépendances n'est possible, le point nodal est considéré comme ayant atteint la frontière et est déterminé à ne pas être externe. La rétroactivité se limite à la chaîne de dépendance directe du cycle et n'est pas illimitée.

La vérification d'ancrage externe est une version de traduction d'une exécution de temps de pré-vérification. Si les mises à jour subséquentes de la vérité entraînent l'invalidation des enregistrements d'ancrage, la détermination de la boucle n'est pas automatiquement révoquée, mais doit être revérifiée lors du prochain pré-test.

Étape 3 : Déterminer si le cycle passe avant la présélection

Si au moins un des nœuds a un anachor, la boucle est présélectionnée pour permettre l'accès au canal de détermination.

Si tous les nœuds du cycle n'ont pas d'ancre externe, le cycle est déterminé comme étant complètement fermé et marqué comme étant « logique non valide » et ne pénètre pas dans le canal de détermination.

Exemple: contrôle d'ancrage pour vérifier la légalité du pouvoir

Titre: La légitimité du système X provient de la législature.

Détection du cycle:

La légitimité du système X dépend de la législature. Mais la législature est-elle légitime ? « Il faut aussi s'ancrer.

Si le législateur ne dépend pas de lui-même pour son existence, mais plutôt du texte constitutionnel (documents physiques) et des événements constitutionnels historiques de l'anachronisme dans le domaine de l'entité, il n'est pas un symbole auto-infligé, mais une entité avec anachor à l'extérieur. L'entité a clairement ancrer les enregistrements dans la vérité et son statut n'est pas expiré, de sorte que le titre est présélectionné par l'anti-cercure.

Si la légitimité de la législature ne peut être tracée que par le système X reconnaît la législature, alors la législature elle-même est un nœud circulaire au sein du système X, sans ancre extérieure, et la proposition a été marquée comme étant « logiquement invalide » .

Les trois règles de résiliation de l'ancre externe:

Règle I: Marquage de l ' empreinte de pas (prévenir la rétroactivité)

Le système maintient un "Pool de Backprint actuel". Chaque fois qu'il monte la chaîne de dépendance le long d'un nœud, son seul identifiant (EID) est enregistré dans une collection d'empreintes. Si le prochain noeud à tracer existe déjà dans cette collection d'empreintes, le système met immédiatement fin à la traçabilité de la branche et détermine qu'il ne fournit pas une ancre externe valide.

Règle II: Isolement des échantillons de l'horodatage (prévenir le temps écoulé)

La validité de l'ancre extérieure, qui doit contenir dans la fenêtre de temps où elle existe `T_exist` A l'intérieur. Si le log d'ancrage externe de l'achor X, son temps d'observation `T_observe` Compare avec le temps de décision actuel `T_judge` Il y a des «défauts de temps» ou des «défauts logiques» qui dépassent le seuil établi. X n'est pas considéré comme une ancre externe valide pour le cycle actuel. Le seuil est fixé par la politique de maintien de la vérité et le défaut ne dépasse pas le cycle d ' examen du domaine de l ' entité.

Règle III : blocage (prévenir la pénétration de l'ancre non valide)

Lorsque le système constate qu'un noeud de la vérité est marqué « hors du canal d'éducation », « indéterminé en raison d'un échec » ou « logiquement invalide », la cessation rétroactive de la succursale prend fin immédiatement, et il est déterminé que la succursale n'a pas fourni un accès externe efficace.

Cas contenant des cycles profonds:

Structure de la chaîne de dépendance:

Le noeud de boucle A repose sur l'ancre externe X.

Les enregistrements d'ancrage de X pointent vers Y.

Les enregistrements d'ancrage indiquent Z.

Les dossiers d'ancrage de Z renvoient à A.

Voie de détermination du VE pour l'exécution réelle:

Le système essaie de tracer X.

Trouvé `X→Y→Z→A` 。

Vérifiez la collection d'empreintes et trouvez qu'A existe déjà dans le Backprint actuel.

La règle I déclenche : le système cesse d'être rétroactif et détermine que la branche ne fournit pas une ancre externe valide.

Le système revérifie si d'autres nœuds du cycle ont un acre externe indépendant.

S'il n'y a pas d'autre ancre valide dans l'ensemble du cycle, on détermine que le cycle est complètement fermé et marqué comme étant « logique invalide ».

IV. Le Comité des droits de l'homme Une distinction essentielle

L'axiome anticirculeux ne nie pas arbitrairement le cycle. Le cycle est une structure légitime et commune dans la littérature, les mathématiques, les algorithmes, les récits. VE rejette la prétention cyclique à la valeur de vérité. Un cycle peut s'autoconformiser, il peut être internement non controversé, mais il ne peut se prouver vrai parce qu'il n'a pas une présence extérieure propre. VE ne rejette pas le système de cycle lui-même, mais sa revendication à la valeur de vérité.

V. La relation entre l'axiome anticirculaire et le système de recyclage

L'axiome anticircularité n'identifie pas le système de cycle comme étant "faux" ni le système de cycle comme étant "indéterminé". Il place directement les systèmes circulatoires sans anachor à l'extérieur du canal de détermination VE et les marque comme « invalides logiques ». Cette approche signifie que les récits légitimes que l'ancien système s'est appuyé sur l'auto-indication de maintenir seront directement bloqués dans VE plutôt que admis ou dissous d'une manière dialectique. La présence d'axiome d'anaticirculité permet au VE d'achever le criblage structurel de la proposition sans tomber dans une controverse auto-détestée.

#### 4.3.3 Test d'une narration de légitimité en VE

Afin d'illustrer la façon dont l'axiome anti-cercure fonctionne réellement, nous testons un récit abstrait typique de légitimité.

Le narratif est structuré comme suit :

Titre A : Le système X est légitime parce qu'il a été accepté par tous.

Titre B: Il est accepté par tous parce qu'il a une légitimité.

Ces deux propositions forment un cercle fermé parfait:

La légitimité, la reconnaissance, la légitimité.

Dans le cadre de la détermination de la VE, le système suit cette chaîne de confiance à la hausse : la légitimité dépend de l ' identité et de la légalité. Quand il revient au point de départ, le système trouve que l'ancrage ultime qu'il trouve reste lui-même.

Le système ne met pas fin immédiatement à la détermination parce qu'il détecte un cycle, mais entre plutôt dans les anchois:

Nœuds du cycle de positionnement: Noeud A (légitimé) et Noeud B (identifier).

Vérifiez l'extérieur un par un

La « licéité » fait référence à des entités qui sont déjà actives dans la vérité ? Sinon, alors retournez.

Le terme « reconnaissance » désigne les entités qui sont déjà actives dans la vérité? Sinon, alors retournez.

Dans le processus de rétrogradation, il a été constaté que les deux étaient en fin de compte dirigés les uns vers les autres et ne sortaient pas du cercle fermé ni n'atteignaient aucune entité externe.

Décision: Pas d'achor externe pour tous les nœuds du cycle, qui a été déclaré complètement fermé et marqué comme "Logical invalide".

A ce stade, VE ne dirait pas que le système est mauvais ou qu'il n'a pas de légitimité. Ve ne dira qu'une chose :

La proposition ne peut logiquement se prouver vrai.

En d'autres termes, le jugement du VE n'est pas qu'il est faux, mais qu'il doit encore compléter toute invention externe dans le domaine de l'entité ou du domaine symbolique. Il peut s'agir d'une structure sociale fonctionnelle, il peut s'agir d'un cadre narratif largement accepté, mais tant qu'il ne pourra pas pointer vers une entité qui ne dépend pas d'elle-même, il ne sera pas admissible à la vérité attestée dans le canal de détermination du VE.

Si dans ce cercle fermé au moins un noeud est en mesure d'accéder à une entité externe - par exemple, le texte constitutionnel et l'événement constitutionnel historique du domaine de la légalité, ou "identifier" ancrer sur des données de comportement social publiquement vérifiables - alors le cycle ne sera plus marqué comme logiquement invalide, mais entrera dans la phase subséquente de récupération et de présence d'ancrage par ananti-cercure pré-screening.

C'est l'essence de l'axiome anticirculaire : il détermine seulement si le sujet peut réussir ou non l'essai structurel. Elle ne fait face à aucune position, elle n'exige que chaque proposition revendiquant «real» réponde à la même question:

Où est la proposition ?

## 5. Temps et vérité

### 5.1 Comment la vérité change au fil du temps

Tout d'abord, nous devons faire la distinction entre les trois niveaux de vérité : la forme, la vraie valeur, la vérité témoignée et peut - être constante. Ils ne sont pas trois parallèles, mais la valeur de vérité est différente en termes d'existence, de perception et d'orientation temporelle.

C'est moi. Valeur de la forme à la vérité: contexte théorique du non-accès au canal de détermination

En forme, la valeur de vérité est une contrepartie potentielle qui peut exister dans le domaine de l'entité indépendamment de l'observateur. La question à laquelle elle a répondu était la suivante :

S'il n'y a pas d'observateur, la question elle-même peut-elle être établie?

La réponse est, c'est possible. Mais ce "possible" n'est pas une décision en soi, parce que nous ne pouvons pas faire des tests d'ancrage et existentiels sans les observer.

En forme, la valeur de la vérité n'est pas éternelle. Il est mis en place dans une fenêtre de temps et peut changer sans observateur. L'univers a peut-être été un "thorium" au cours des trois dernières milliards d'années, puis devenir un "tungsten" à un point de temps non observé. En forme, la valeur de vérité est donc sensible au temps, mais elle ne dépend pas des observations.

VE ne produit pas la valeur de vérité. Ce n'est que l'arrière-plan introspectif de la VE, qui explique l'état d'existence non observé mais établi.

Oui. Vérité attestée: résultats réels de la décision de sortie VE

La vérité est le résultat d'une détermination qui a été observée, testée et validée par un corps intelligent. C'est la "vraie" sortie du programme de détermination de l'EV.

Trois conditions doivent être remplies:

b) Création d ' un anachronisme;

Existence;

Observation établie.

La vérité attestée n'est pas aussi éternelle que la vérité. Elle n'a été jugée vraie que dans un délai donné et doit faire l'objet d'une vérification continue à l'avenir.

Par exemple, la présence d'un éléphant est une vérité connue. Ça a été observé, ça a été observé, ça arrive. Mais il n'est pas constant : un éléphant peut disparaître à l'avenir, et son existence est un état physique temporaire. Donc c'est juste une vérité pleine d'esprit, pour ne pas être appelé "éventuellement constant".

III. Possibilités : seule la théorie est toujours vraie

Il n'est pas un attribut temporel large, mais plutôt une étiquette existentielle très forte. Il n'est utilisé que pour ceux qui ont été observés, ont été accouplés, sont actuellement reconnus comme étant la valeur véritable et théoriquement constante de vérité.

Il est possible qu'il soit satisfait en même temps:

Observé: l'entité ou la relation du projecteur est déjà dans les canaux d'observation;

Ancre: Le titre a établi des relations d'ancrage avec l'entité réelle dans le domaine Entité ou Symbolic;

Le courant est vrai : exporté comme la vérité attestée au moment de la décision Juger

Constante théorique: la proposition ne décrit pas un état physique occasionnel, temporaire, mais plutôt une entité ou une relation qui est universelle et fondamentale. Ce n'est pas un fait local que le changement peut se produire dans le cadre théorique actuel, mais plutôt une structure permanente qui sous-tend d'autres faits.

Par exemple:

L'existence du noyau atomique : il a été observé dans le domaine de l'entité, ancrage, est maintenant réel et est la structure fondamentale de la matière. Ce n'est pas un accident, mais une entité théorique. Ainsi, l'existence d'une présence nucléaire a les attributs d'une possible persévérance.

La mécanique de Newton dans l'univers : dans des conditions macro-inférieures, la chaîne de phénomènes de la mécanique de Newton a été testée à plusieurs reprises et est maintenant vraie. Il n'échoue pas parce qu'un jour une pomme ne débarque pas, et il est constant dans sa propre zone d'application. Il appartient donc à la possibilité de persévérance.

Le contexte cosmologique de la relativité : la cosmologie du relativisme décrit la cosmologie qui a été validée et validée dans les observations astronomiques actuelles. C'est le fond de l'univers, c'est théoriquement constant. Il appartient donc à la possibilité de persévérance.

Et la présence d'éléphants n'est pas une possibilité. Parce qu'un éléphant est une entité biologique aléatoire et temporaire qui peut être éteinte et n'a pas de certitude théorique. C'est juste une vérité attestée.

Par conséquent, la constante possiblement de la vérité n'est pas synonyme d'une vérité confirmée, et encore moins d'une réalité non observée. C'est une petite partie de la vérité dont nous avons été témoins : ceux qui, en théorie, sont toujours vrais. Il doit déjà avoir été observé avec des ancres, mais toutes les observations ne sont pas admissibles.

IV. Le Comité des droits de l'homme Exemples de relativisme

En relativité, par exemple, quatre points de temps doivent être distingués:

À cette époque, en 1880, la perspective de la détermination de la peine était la suivante :

Dans le système des symboles de 1880, la signaturefier "relativité" n'est pas encore entrée dans le domaine symbolique;

À l'époque, il n'y avait pas de relativité entre la langue et la culture.

Par conséquent, le titre n'a pas pu être complété à ce moment-là, avec une sortie « indéterminée ».

Ce n'est ni "faux" ni "en dehors du chanel d'arbitrage".

Parce qu'à l'extérieur du canal d'arbitrage, il faut que l'ancrage soit établi, alors que l'ancrage n'a pas été créé.

Perspectives rétrospectives 2026 :

Nous savons maintenant que la relativité décrit la présence du relativisme en 1880;

Du point de vue d'aujourd'hui, il avait un «attribut probablement constant» en 1880.

Cependant, l'EV de l'époque ne pouvait pas exporter cet attribut et seulement 'indéterminé'.

Décision après 1915 :

La relativité est observée, nommée, testée et validée;

La production est une "vérité attestée";

À partir de ce moment, il a l'attribut -"éventuellement constant" dans le sens de la détermination actuelle: il peut continuer à être vrai à l'avenir mais doit être vérifié en temps réel.

L'avenir :

Si le relativisme est faux dans la nouvelle expérience, alors il s'effondre à "faux" dans le test VE.

Par conséquent, la probabilité de persévérance dépend du moment où la décision est prise. La persistance potentielle de la rétroactivité doit être distinguée de celle de la détermination actuelle et ne peut être confondue.

V. Nature dynamique de la valeur de la vérité

La vraie valeur peut exister indépendamment de l'observateur (sous forme, vraie valeur), mais la détermination de la valeur de vérité - c.-à-d. « Est-elle marquée comme vraie » - dépend toujours d'un programme de vérification exécutoire et vérifiable (vérité attestée).

VE ne reconnaît pas une valeur réelle de l'heure de sortie. Lorsqu'une proposition est jugée vraie, le -real doit aussi indiquer sous quel délai, dans quelle dimension et sur quelle observation elle était fondée.

Par exemple, le titre "Hommes" a établi une base permanente sur Mars.

Au début du XXe siècle, le titre a été falsifié dans le domaine de l'entité parce que la race humaine à cette époque n'avait pas encore la capacité de le faire.

Au moment de son existence actuelle, Texist = 2026, la proposition reste fausse mais sa relation d'ancrage a été établie - elle indique une entité identifiable. Seulement parce que l'entité n'existe pas actuellement, elle est maintenant fausse.

À l'avenir, si la base de Mars devait être construite, elle se transformerait en réalité.

C'est la dynamique de la valeur de la vérité. Ce n'est pas le sujet d'un changement en soi, mais l'entité de l'ancrer a changé au fil du temps. L'état physique a changé, la vérité a changé.

Il n'y a pas de vérité éternelle.

Dans la forme, la vérité change elle-même, et la vérité attestée doit également être constamment vérifiée. Il peut seulement être « actuel réel et pas encore observé à changer ».

Ve ne reconnaît donc pas la vérité éternelle. Toute valeur de vérité est la réalité liée au temps, c'est des observations sous horodatage.

Le vrai sens du message dans le VE n'est jamais "le nom de la vie est la vérité" mais:

Cette proposition est vraie sous Tjuge, dans ce domaine R, au moment de l'existence de Texist, au moment de l'observation de Tobserve.

Dans ce cas, la détermination de la valeur de vérité est rétroactive, vérifiable et revérifiée dans un délai donné. C'est le chronomètre de trois dollars qui existe au niveau de l'ingénierie.

### 5.2 La signification technique du marqueur de temps T

Dans la formule de détermination de la peine de VE, l'horodatage n'est pas une décoration. C'est une condition inéluctable de l'ingénierie.

La détermination complète est la suivante :

`True_obs(P, D, T_exist, T_observe) ⇔ ∃E [Entity(P, E, D, T_exist) ∧ Exists(E, D, T_exist) ∧ Witnessed(E, D, T_observe)]`

Délai de détermination `T_judge` N'entrez pas dans la condition de valeur de vérité, mais entre dans une condition sexuelle vérifiable. Il doit être enregistré dans les métadonnées des rapports de valeur de vérité comme un horodatage pour déterminer les actions.

En trois dollars, horodatage :

Temps d'existence `T_exist` Une fenêtre pour la présence d'entités d'ancrage dans leur domaine correspondant, c'est-à-dire une fenêtre de temps où l'entité ou l'événement auquel se réfère le titre est examiné.

Temps d'observation `T_observe` Pour enregistrer le moment où l'entité est nommée par un corps intelligent, observé et ancrage complété.

Délai de détermination `T_judge` pour marquer l'heure exacte d'exécution de cette détermination par VE.

Le temps de l'existence répond : Nous demandons à quel moment il n'existe pas ; et le temps du jugement répond : Quand faisons-nous cette détermination ? Ils peuvent avoir les mêmes valeurs, mais la sémantique doit être séparée. En particulier, en cas de rétroactivité, le moment d'existence peut avoir été une année donnée et le moment de l'arbitrage est maintenant.

La fonction de l'horodatage est de documenter clairement dans quel délai cette détermination a été faite. Elle détourne la valeur de vérité d'une illusion d'"Eternalité" et la transforme en une chaîne de jugement rétroactive, vérifiable et renouvelable.

Timestamp a trois dimensions en ingénierie.

Tout d'abord, empêcher la valeur de vérité solidification. Une détermination ne peut représenter que le moment où elle a été faite. Au fur et à mesure que le temps avance et que l'état physique change, de vieux jugements ne peuvent plus être établis. Sans horodatage, les gens prendraient un « réel » obsolète comme un « réel » permanent. Trois dollars, horodatage exige que nous sachions quelle période d'existence, quelles observations et quelles décisions ce « réel » a été pris.

Deuxièmement, empêcher les échanges transtemporels. C'est une vraie proposition, c'est probablement une fausse; c'est une vraie proposition maintenant, et l'avenir pourrait être indéterminé. Timestamp nous empêche de faire passer le jugement d'une époque dans une autre. Cela nous oblige à faire face à un fait: la même chose, à des moments différents, peut avoir des vérités complètement différentes.

Troisièmement, que la vérité soit revue. Quand est-ce qu'un jugement est arrivé ? Sur quelle base ? Timestamp fournit ces trois nœuds. Lorsque le jugement est mis à jour et renversé, nous pouvons le suivre. `T_exist` 、 `T_observe` 、 `T_judge` Rétroactivité: si l'état d'existence a changé ou les conditions d'observation n'ont pas été établies, ou l'erreur elle-même.

"Possiblement constant" est tout aussi important que l'horodatage. Ce n'est peut-être pas un état de valeur. C'est un attribut "réel" sur l'axe temporel. Il indique simplement que la véritable nature de la détermination actuelle peut se poursuivre, mais cette possibilité doit être confirmée par une vérification continue de l'horodatage. Sans horodatage, "peut-être" glisse vers "Vérité éternelle". Timestamp est la barrière entre "éventuellement constante" et "vérité d'endurance".

Donc, l'horodatage est la clé pour que Ve devienne un outil opérationnel. Il libère la valeur de vérité de l'illusion de la vérité éternelle en une chaîne de jugement qui peut être tracée, revue, mise à jour et évoluée au fil du temps. L'introduction de l'horodatage de trois dollars a permis à la VE d'accommoder les deux fenêtres existantes, d'observer les fenêtres et de décider des fenêtres, ce qui a jeté les bases techniques pour l'évolution de la section suivante, valeur de vérité au fil du temps.

## 6. Les quatre domaines de VE

Le processus de détermination du VE ne fonctionne pas dans une seule dimension. Une proposition peut être falsifiée dans le domaine Entité, vrai dans le domaine Symbolique, indéterminé dans le domaine Observationnel -- ces trois états peuvent être établis simultanément, indépendamment l'un de l'autre et non contradictoire.

Ce chapitre divise la limite de détermination du VE en quatre catégories. Chaque circonscription a des critères indépendants de détermination et de conditions frontalières. Le domaine de l'entité est un test pour la physique accessible au public et l'entité théorique, mais ce n'est pas la dimension -simplement vraie, mais plutôt le fondement nécessaire pour déterminer comment procéder. Domaine symbolique s ' occupe du langage, des symboles et de la communication intraculturelle, domaine d ' observation s ' occupe de l ' apparence réelle de l ' expérience alléguée de la première personne, domaine du réel est le reste de la triade qui ne peut jamais être épuisé dans sa détermination.

Les quadrilatères ne sont pas des catégories parallèles, mais des processus de détermination s'appliquent à la délimitation des frontières dans différentes régions où elles existent. La VE n'essaie pas d'éliminer les différences entre les communautés, ni de faire appliquer l'harmonisation de ses conclusions. Sa tâche est d'enregistrer honnêtement, aux frontières de chaque frontière, la mesure dans laquelle elle peut atteindre et le silence devant elle.

### 6.1 Domaine de l'entité

#### 6.1.1 Rôle du domaine de l'entité

Le domaine des entités est un domaine de probabilité publique dans le modèle de détermination à quatre niveaux. Elle ne repose pas sur le jugement subjectif d'un observateur particulier, mais sur des voies d'observation qui peuvent être répétées publiquement. Son existence est composée de la physicité et de la théorie.

Le critère pour la détermination du domaine de l'entité n'est pas, qu'il soit connu ou non d'un observateur particulier, mais plutôt qu'il puisse être testé publiquement.

La question de savoir si une entité peut être observée, reconfirmée ou identifiée indirectement à l'échelle publique ou par le biais de modèles théoriques est la base la plus fondamentale pour la détermination. Le champ magnétique est invisible, mais il peut être testé; le champ gravitationnel ne peut pas être touché, mais il peut être mesuré; la structure économique ne peut pas être filmée directement, mais il peut être tracé. Tant qu'une entité laisse des traces visibles au niveau des phénomènes, elle entre dans le champ du domaine Entité. Les perceptions sont un point de départ vérifiable, mais la détermination est fondée sur les probabilités plutôt que sur la perception personnelle d ' un observateur particulier.

La testabilité du domaine de l'entité est également liée par la marque de temps : si une entité peut faire l'objet d'un examen public, au moment spécifié de l'existence `T_exist` temps d'observation `T_observe` et calendrier de la décision `T_judge` . Créé dans la fenêtre temporelle. Cela signifie que la vérité du domaine Entité n'est pas un attribut statique du temps, mais doit être confirmée encore et encore dans le temps.

#### 6.1.2 Entités physiques et théoriques

Le domaine de l'entité contient deux types d'entités qui peuvent être incluses dans le processus de détermination, mais de différentes façons.

Catégorie I: ENTITÉ PHYSIQUE

Comprend tous les objets et événements physiques qui peuvent être observés directement ou indirectement. Un téléphone cellulaire, une explosion, une étoile, un organisme -- ils comptent sur des observations sensorielles et des mesures physiques, le chemin le plus court à tester, le plus direct.

Catégorie II: expérimentation naturelle

Y compris toutes les entités qui ne peuvent pas être directement observées mais qui sont indirectement identifiées par le biais des caïn de phénomènes et des modèles logiques. Champ de gravité, électronique, équilibre du marché, structure sociale, valeur résiduelle - ils ne peuvent pas être "seed", mais peuvent être "ancring". Le test consiste à créer un modèle théorique et ensuite à vérifier si les phénomènes prédits par le modèle sont répétés dans le domaine Entité. L'autochoc de l'entité théorique dépend non pas de la confirmation sensorielle directe, mais d'une correspondance continue entre les prédictions théoriques et les phénomènes observables.

L'entité naturelle entre dans le domaine Entité et doit passer des phénomènes. Aucune chance d ' être l ' entité naturelle du phénomène, mais seulement dans le domaine symbolique, et aucun accès au canal de détermination.

La physicité co-constitue des objets d'ancrage avec la théorie. Les deux sont sujets à un horodatage de trois dollars, qui est soumis à une inspection anti-cercure et peut être rétrogradé ou modifié.

#### 6.1.3 Chaînes de phénomènes comme route vers le domaine Entité

L'entité originale entre dans le domaine de l'entité et doit passer un examen public des phénomènes.

Cain de phénomènes est une chaîne d'événements observés indépendamment qui fournit un support d'ancrage pour le domaine Entité. Par exemple, valeur résiduelle:

La valeur initiale: la valeur résiduelle.

Chaîne de phénomènes. Les travailleurs apportent une contribution substantielle au travail → Faibles salaires des travailleurs → Les capitalistes font d'énormes profits.

Anchoring : La signification de la « valeur résiduelle », l'angchoring, est une observation répétitive des « asymétries entre la main-d'oeuvre et la rémunération ».

Grâce à ce système de phénomènes, la valeur résiduelle ne nécessite aucun jugement théorique préétabli ou de valeur, et un point de départ rétroactif peut être obtenu dans le domaine de l'entité. La question de savoir s'il est interprété plus avant comme « exploitation » entre dans le champ d'application de la théorie ultérieure; cependant, il n'est plus dans le domaine symbolique en conséquence.

De même, le champ de gravité est lui-même invisible, mais ses phénomènes prédits — débarquements de pommes, orbites planétaires, virages de lumière — constituent un cain complet de phénomènes, ce qui rend le champ de gravité légitime dans le domaine de l'entité. Sans l'entité naturelle des phénomènes, rétrogradé au symbole pur et incapable d'entrer dans le canal de détermination du domaine Entité. Ve ne jugera que si l'entité naturelle a un caïn de phénomènes traçables, et non la force du cain de phénomènes par rapport à d'autres cadres théoriques. Différents types d'intensité peuvent avoir un cain de phénomènes, mais ils remplissent tous les conditions minimales pour entrer dans le test du domaine Entité.

L'entité originale, qui appartient à la vérité attestée, est complétée par le choix des phénomènes. Ils ne sont pas éternellement réels, mais ils sont dans un état d'ouverture réelle potentiellement constante: à travers la validation dans la fenêtre actuelle du temps, mais à tout moment dans le futur, une fois que la chaîne de phénomènes se brise ou est couverte par de nouveaux phénomènes, sa vraie valeur sera dégradée ou modifiée. Ainsi, l'entité théorique est aussi liée par un horodatage de trois dollars, qui doit être vérifié en permanence sous trois fenêtres : le temps d'existence, le temps d'observation et le temps de détermination, et ne peut pas être considéré comme une fois pour toutes.

#### 6.1.4 Lorsque l'entité et les domaines symboliques se rencontrent

L'autoconciliation du domaine Entité et du domaine Symbolique est le résultat d'une détermination dans différents domaines, qui ne sont pas tous les deux couverts l'un par l'autre. Dans la sortie par défaut du projet, le domaine Entité est généralement prioritaire, mais cela ne signifie pas que la valeur de vérité du domaine Entité est plus élevée que l'auto-conformité du domaine Symbolique au niveau théorique. Une entité naturelle, si elle est remplie dans le domaine Entité, doit être exprimée également dans le domaine Symbolique; mais une entité entièrement conciliée dans le domaine Symbolique ne garantit pas qu'elle a une contrepartie dans le domaine Entité.

Un ensemble parfait de fictions peut être logiquement fermé dans le système linguistique, mais il ne peut y avoir aucun ancrage dans le domaine Entité. Ve testé dans le domaine Entité comme correspondance entre le sujet et l'existence, et non comme référence entre le sujet et un texte existant.

#### 6.1.5 Le domaine Entité et les trois autres domaines

Le domaine entité est la couche de décision par défaut pour le programme de détermination du VE dans l'application du projet, mais pas la seule. Sa fonction n'est pas de couvrir d'autres domaines, mais plutôt de fournir un point de départ opérationnel pour l'essai des propositions.

La relation entre le domaine Entité et d'autres triades peut être résumée comme suit.

La relation avec le domaine Symbolique. La théorie du domaine symbolique doit passer un test public pour être légalisée dans le domaine de l'entité. Aucun symbole de phénomène, aussi confortable soit-il dans le système linguistique, ne peut être trouvé que dans le domaine Symbolique et ne peut entrer dans le canal de détermination du domaine Entité. Le domaine de l'entité ne se fonde pas sur le domaine Symbolique pour définir son propre test, et le domaine Symbolique ne dépend pas non plus du domaine de l'entité pour maintenir sa conformité logique. Il n'y a pas de priorité entre les deux, à l'exception d'une distinction fonctionnelle entre l'idée de choisir ou non un phénomène.

La relation avec le domaine Observationnel. Le domaine Entité fournit une référence externe testable pour certaines des expériences inhérentes au domaine Observationnel, mais la valeur de vérité dans le domaine Observationnel ne dépend pas de la confirmation du domaine Entité. La douleur est réelle dans le domaine Observationnel, et aucun indicateur physique du domaine Entité n'est nécessaire pour le prouver; Les rêves sont vrais dans le domaine Observationnel, non supporté par les dossiers physiques du domaine Entité. Le domaine d'observation ne change pas par le champ d'expérience : Les expériences du domaine d'entités se partagent avec les émetteurs de domaines symboliques Domaine d'observation. Les phénomènes d'observation dans le domaine des Entités peuvent en partie correspondre à l'expérience dans le domaine de l'observation, mais cette correspondance n'est ni automatique ni unidirectionnelle.

La relation avec le Real. Le domaine de l'entité et le domaine du Real ne sont pas des zones complètement séparées, mais l'état du même objet pendant le processus de détermination. Le domaine de l'entité est son apparence dans des conditions testables; le domaine du réel est le reste qui ne peut pas être complètement épuisé dans un système de symboles. Ils se distinguent de deux signataires, non pas parce qu'ils pointent vers des objets différents, mais parce que le même objet présente deux situations différentes dans sa détermination : lorsqu'il est testé, s'il a été jugé et reconnu coupable d'être "existant", il apparaît comme domaine Entité ; lorsqu'il est décrit, approché, mais jamais entièrement couvert, il apparaît comme domaine du Real. Le domaine de l'entité est un moyen d'apparaître, et non pas sa simplification ou sa substitution. Domaine du réel n'est pas quelque chose qui existe en plus du domaine de l'entité, mais un objet résiduel qui ne peut être exposé quand il est complètement épuisé dans le système de symboles. La nécessité de cette distinction découle de la limite de la procédure de détermination du VE : le VE peut compléter une détermination complète dans le domaine Entité, mais il ne peut pas épuiser l'objet qu'il a testé en complétant la détermination. Chaque décision touchera une entité dont chacune laissera un excédent qui ne peut être couvert par la détermination. Donc, le domaine Entité est la partie que VE peut gérer, et le domaine du Real est la partie où VE ne peut pas l'avaler complètement. Les deux référents sont les mêmes, et la distinction n'est que "quand ils ont été couverts par le test VE".

### 6.2 Le domaine symbolique

#### 6.2.1 Le rôle du domaine symbolique

Le domaine symbolique est le domaine des langues, des symboles, des règles, des engagements culturels et de leur relation logique interne. Elle ne dépend pas de l'expérience subjective d'un observateur particulier, ni des probabilités de son entité physique. Elle repose sur le fonctionnement partagé de la communauté linguistique, un système de symboles qui existe avant la naissance d'un individu et continue à fonctionner après sa mort.

Un théorème, un ensemble de lois, un concept culturel et un cadre narratif sont toutes des entités du domaine Symbolique. Ils sont intouchables, mais ils fonctionnent dans le système de symboles publics. Le domaine symbolique n'est pas un alias "false"; il a sa propre vérité, qui ne vient pas de l'existence physique, mais de la position légitime et de la logique dans le système des symboles.

#### 6.2.2 Critères applicables aux jugements dans le domaine symbolique

La détermination du domaine symbolique est également soumise à la marque de temps. L'emplacement juridique et la cohérence logique d'un symbole sont établis dans le système linguistique et la bibliothèque culturelle à l'intérieur d'une fenêtre donnée à un moment donné. Le même symbole peut avoir acquis ou perdu sa place légitime à différents moments, et par conséquent la décision de domaine symbolique devrait également indiquer son temps d'existence prévu, Texiste, et Juge. La convergence du point de départ pour Tobserve et Texist dans le domaine Symbolique est la conséquence logique de l'existence de l'entité symbolique et ne constitue pas une déviation par rapport à la formule centrale. Les conditions d'observation dans la formule de base doivent encore être remplies, avec un étiquetage simple pour la déclaration des extrants seulement.

De plus, le test d'auto-conformité logique du domaine Symbolique ne remplace pas la prévérification de l'anti-cercure. Si une chaîne de dépendance est formée dans le domaine Symbolique, le système n'entre pas dans le test logique d'auto-conformité mais est traité directement par axiome ananti-circuracy: aucune balise circulaire externe d'ancrage n'est logiquement invalide; il y a une boucle d'ancrage externe permettant l'accès aux canaux de détermination ultérieurs. L'auto-conformité logique ne s'applique qu'à la proposition selon laquelle il n'y a pas de cycle de dépendance à la chaîne.

#### 6.2.3 L'indépendance de la vérité symbolique

Domaine symbolique a une réalité indépendante qui ne dépend pas entièrement du domaine Entité.

La licorne a un angle est falsifié dans le domaine de l'entité parce qu'il n'y a pas d'organismes en forme de cheval licorne. Dans le domaine Symbolique, cependant, l'unicorne est une entité culturelle légitime et est définie comme une licorne avec une licorne d'organismes en forme de cheval, de sorte que l'unicorne a une corne est vrai dans le domaine Symbolique.

"Hamret est le prince du Danemark" a été falsifié dans le domaine Entité parce qu'il n'y avait pas de prince danois nommé Hamlet dans l'histoire. Cependant, Hamlet est une entité juridique dans la littérature mondiale et a un emplacement bien établi et une structure narrative rétroactive dans le domaine Symbolique, donc la proposition est vraie dans le domaine Symbolique.

Il y a beaucoup de telles vérités dans le domaine Symbolique. Ils n'ont pas besoin de présence physique, ils ont juste besoin de légitimité au sein du système des symboles. Si la VE ne le reconnaît pas, elle ne sera pas en mesure de traiter la littérature, le droit, les mathématiques, les récits historiques ou toute valeur de vérité dans les langues quotidiennes.

#### 6.2.4 Risques dans le domaine symbolique

L'auto-conformité du domaine symbolique est aussi son endroit le plus dangereux.

Un système fictive complètement conciliable qui peut être mis en place dans le domaine Symbolique sans contrepartie dans le domaine Entité. Lorsque de tels systèmes sont acceptés comme des faits, ils peuvent, à leur tour, détourner la perception du domaine de l'entité et masquer le lien entre un individu et la réalité.

Idéologie, mythes de consommation et défense systématique sont le produit de l'auto-cycle du domaine symbolique. Leur valeur de vérité vient d'elle-même, sans le soutien extérieur des phénomènes. La mission de VE dans le domaine Symbolique n'est pas de nier ces systèmes de symboles, mais de révéler leur nature : sont-ils les vérités légitimes du domaine Symbolique ou un système fictif autoconformiste ?

Un système de symboles est une construction de domaine purement symbolique quand il vient entièrement de lui-même et n'a pas de caïne externe de phénomènes. Il peut être mis en place dans le domaine Symbolique, mais il ne peut pas être confondu avec la vérité du domaine Entité. Ce mauvais nom appartient à la mauvaise limite, et VE le marquera comme un faux ou indéterminé dans le domaine Entité, mais ne niera pas sa place légitime dans le domaine Symbolique.

Toutes les structures de domaines symboliques dépourvues de caïn des phénomènes ne sont pas impliquées dans les récits qui forment des anneaux fermés sur la chaîne des dépendances et utilisent ce anneau pour revendiquer leur vraie valeur. Un système fictif de domaine purement symbolique qui ne déclenche pas l'axiome d'anaticirculité tant qu'il ne forme pas un anneau d'auto-direction; il se limite au domaine symbolique et ne revendique pas les frontières.

#### 6.2.5 Le rôle du domaine symbolique dans l'arbitrage

Le domaine symbolique est déterminé comme une procédure d'essai indépendante effectuée par VE au niveau de la langue et du symbole. Elle ne dépend pas des expériences de première personne dans le domaine des observations physiques ou physiques de l'entité. Le test consiste à déterminer si les symboles eux-mêmes sont correctement situés dans le système linguistique et s'ils sont compatibles au cours de leur évolution. La décision du domaine symbolique est exécutée parallèlement à celle du domaine Entité et du domaine Observationnel, indépendamment des résultats de l ' autre.

La détermination du domaine symbolique est également soumise à la marque de temps. L'emplacement juridique et la cohérence logique d'un symbole sont établis dans le système linguistique et la bibliothèque culturelle à l'intérieur d'une fenêtre donnée à un moment donné. Par conséquent, la décision du domaine symbolique devrait indiquer son époque d ' existence, Texist et Tjuge. Dans le domaine Symbolique, le temps d ' observation du symbole Tobserve coïncide fondamentalement avec le point de départ de la présence de Texist afin que le rapport de sortie puisse simplifier l ' étiquette, mais les conditions d ' observation doivent encore être remplies.

De plus, le domaine Symbolique a déterminé qu'il était également nécessaire de passer un prétest d'anti-cercure. Si une chaîne de dépendance est formée dans le domaine Symbolique, le système n'entre pas dans le test logique d'auto-conformité mais est traité directement par axiome ananti-circuracy: aucune balise circulaire externe d'ancrage n'est logiquement invalide; il y a une boucle d'ancrage externe permettant l'accès aux canaux de détermination ultérieurs. Le critère logique de l'autoconformité ne s'applique qu'à la proposition selon laquelle il n'y a pas de cycle de dépendance à la chaîne.

La décision du domaine symbolique se compose de deux étapes distinctes:

Étape 1: Vérification de l'emplacement légal.

Le VE vérifiera si les symboles à utiliser pour le titre sont légalement identifiables dans le système linguistique actuel ou la bibliothèque culturelle. Si un symbole n'est pas inclus dans le dictionnaire, n'est pas utilisé dans les traditions académiques ou littéraires et n'a pas de coordonnées sémantiques stables dans le contexte culturel actuel, il ne peut pas être considéré comme le test logique de la conformité. Le « emplacement » du symbole dans le système linguistique est déterminé non pas par le fait physique du domaine de l'entité, mais par l'historique d'utilisation partagée de cette communauté linguistique.

Si la vérification de l'emplacement valide n'est pas passée, le titre est marqué "indéterminé" dans le domaine Symbolique parce que la relation d'ancrage n'a pas été établie.

Si une vérification d'emplacement valide est passée, le symbole sera qualifié pour entrer dans le domaine Symbolic pour déterminer le canal et passer à l'étape suivante.

Étape 2 : Test d'autoconformité logique.

VE vérifiera s'il y a une contradiction dans l'évolution du titre au sein du système de symboles. Si le titre crée une contradiction irrésoluble au sein du système linguistique, il est défini comme un «false» dans le domaine Symbolique; s'il n'y a pas de contradiction dans le processus, le titre peut être considéré comme «real» dans le domaine Symbolique au moyen d'un test d'auto-conformité logique (à condition que l'emplacement légal et les conditions d'existence soient établis).

Il n'y a pas d'autre solution entre le test de localisation légale et le test de communication logique. Le premier décide si le symbole appartient au système et le second décide est le système capable de créer une structure narrative non controversée autour du symbole. Ensemble, ils constituent le processus complet de détermination symbolique du domaine.

Une fois la décision symbolique du domaine terminée, VE produira ses conclusions aux côtés de celles du domaine Entité et du domaine Observationnel. La valeur de vérité du domaine Symbolique ne sera pas automatiquement mise à jour par le résultat de la décision du domaine Entité, et elle ne sera pas couverte par le résultat de la décision du domaine Observationnel. Une proposition peut être falsifiée dans le domaine Entité, authentique dans le domaine Symbolique, indéterminé dans le domaine Observationnel - dont chacun est indépendant et forme un état d'existence dans différents domaines existants.

L'interface entre le domaine Symbolique et le domaine Entité :

Il n'y a pas de connexion unique entre le domaine Symbolique et le domaine Entité. La correspondance entre eux dépend de la nature de l'entité à laquelle le symbole se réfère:

Si le symbole indique une entité physique directement observée (p. ex. Ethique éléphant, Terre, Eau), il est jumelé par la direction dans un domaine d'entité sans le besoin de modèles théoriques supplémentaires. Le test consiste à déterminer si l'entité peut être détectée directement par sens ou instrument au moment de son existence actuelle. Si tel est le cas, leur position juridique dans le domaine symbolique et l'état d'existence dans le domaine des entités sont déterminés indépendamment.

Si le symbole indique une entité théorique (par exemple : Le champ de gravité, la valeur résiduelle, l'électronique) qui ne peut pas être observé directement et ne peut être déduit indirectement que par des modèles théoriques, il obtient l'ancrage à travers la chaîne de phénomènes. Cain de phénomènes est une chaîne d'événements observés indépendamment qui fournissent un support d'ancrage pour le domaine Entité. L'établissement d'une entité naturelle dans le domaine de l'entité dépend de la possibilité ou non de tester à nouveau les phénomènes qu'elle prévoit.

Si le symbole indique une structure purement symbolique qui n'est ni physique ni théorique (par exemple: Il n'a pas d'interface avec le domaine Entité et ne peut rester que dans le domaine Symbolique.

Domaine symbolique est le plancher dans les quatre mondes qui rend la langue possible. Cela permet aux gens de parler, mais aussi de créer des illusions dans leur langue. C'est à la fois une limite où VE doit être rigoureusement testée et une limite où VE doit être prudente. La décision du domaine Symbolique n'apporte pas de conclusions sur le monde physique, mais elle fournit des informations sur la mise en place ou non de structures linguistiques.

### 6.3 Le domaine de l'observation

#### 6.3.1 Le rôle du domaine Observationnel

Le domaine d'observation est le domaine de première personne où l'expérience est directement visible.

Il ne traite pas du test de physicité, ne traite pas de l'auto-conformité des symboles de langage. Il ne s'agit que d'un seul objet : ce qui se passe ici, en ce moment. La douleur, la colère, l'amour, la peur, les rêves, les instincts, les souvenirs et les désirs appartiennent à l'entité du domaine Observationnel. Elles n ' existent pas sous la forme d ' une pierre ou d ' un symbole, mais sous la forme d ' une expérience de première personne. Les conditions de leur établissement ne sont pas disponibles à l'examen public, mais plutôt présentés dans ce que la première personne appelle un champ sensoriel.

Le domaine d'observation ne repose pas sur des preuves externes ou des normes publiques pour confirmer sa valeur réelle. Il s'appuie sur la propre confirmation de l'expérience de son état.

Le domaine Observationnel ne présuppose pas l'existence d'une personne expérimentée. Tant qu'on existe en tant que personne expérientielle avec la première personne dans un monde connu comme champ sensoriel, il a le domaine Observationnel. Les Empiristes peuvent exister dans le domaine Entité ou dans le domaine Symbolique. Le domaine Observationnel contient donc deux types d'exemples:

Lorsqu'un individu expérimenté est un individu réel dans le domaine de l'entité, son domaine d'observation;

Le domaine Observationnel est un domaine Symbolique niché Domaine Observationnel lorsque la personne qui l'éprouve est un personnage fictif, sujet narratif ou autre expérience construite.

La différence entre les deux, qui appartiennent au même domaine Observationnel, réside dans le domaine de l'expérience. Domaine Symbolique nichant Le domaine Observationnel n'est pas un domaine -fictionnel, mais l'apparence réelle du domaine Observationnel dans le domaine Symbolique. Par exemple, la colère de Gwen, en tant qu'expérientielle dans le monde narratif, a vraiment été établie dans le domaine Observationnel, même si elle n'existait pas dans le domaine Entité.

Le domaine Observationnel est la clé de la reconnaissance par le VE d'un domaine à un mot. Par exemple, lorsque l'IA traite de l'énoncé « Je suis heureux », s'il n'a pas de domaine Observationnel, l'IA peut fausser son calcul en tant que fait du domaine Entité pour tester l'indicateur physique de « Happiness » ou la preuve d'un comportement externe; ou mal le calculer en tant que symbole symbolique de domaine pour tester la définition de « Happiness » dans le dictionnaire. Tout cela conduit à ce que la valeur de la vérité soit déplacée. Avec le domaine Observationnel, l'IA peut immédiatement reconnaître: c'est le rapport d'expérience de la première personne dont la valeur de vérité est confirmée par l'orateur lui-même et ne nécessite pas de tests externes. C'est la valeur du domaine Observationnel en tant qu'approche immédiate.

Au niveau exécutif de la VE publique, le domaine Observationnel détermine qu'il n'est ouvert qu'aux expérientiels du domaine Entité car seuls les expérientiels du domaine Entité peuvent directement confirmer leurs expériences en tant qu'observateur de première main. Domaine symbolique incorporé Domaine observationnel ne peut pas être validé par le public VE, et n'exporte donc pas la valeur réelle dans un canal de détermination publique, mais est explicitement reconnu comme faisant partie du domaine observationnel. Private VE peut gérer adéquatement le domaine Symbolique intégré au domaine Observationnel et l'enregistrer dans la vérité privée. Dans le domaine Symbolique nichant Domaine Observationnel, l'observateur de première main reste le personnage fictif lui-même, pas un narrateur ou un autre rôle. La récitation d'autres rôles ne constitue pas le rapport d'observation de première main.

Seule la vérité publique est confirmée par le caractère officiel. Les individus peuvent créer des vérités privées pour préserver leurs propres dossiers de détermination de la peine par domaine d'observation, y compris la détermination mutuelle des expériences des rôles imaginaires, mais ce n'est pas un dossier public de vérité VE. Le dépôt public de vérité VE n'accepte pas l'enregistrement du domaine Observationnel parce qu'il ne peut être soumis à un examen public et perd son caractère privé une fois stocké. Le domaine d'observation ne conserve que le canal de détermination, qui existe en tant que méthode de traitement immédiate et ne s'enfonce pas dans les données publiques.

Le domaine d'observation détermine également qu'il est lié par la marque temporelle. Parce que l'expérience est présente maintenant, son temps d'existence Texiste et le temps d'observation Tobserv coïncide généralement avec la fenêtre actuelle où elle apparaît; Juger au moment de la décision est enregistré par VE. Les trois sont peut-être très proches dans le domaine de l'observation, mais il faut conserver une marque de temps pour maintenir la traçabilité.

#### 6.3.2 Critères d'appréciation dans le domaine de l'observation

Cette section des règles de décision s'applique au répertoire public des déterminations expérientielles du domaine d'observation de l'entité. Domaine symbolique incorporé Domaine d'observation est reconnu au niveau théorique, mais pas dans le canal de détermination publique; VE privé peut être traité par référence à la même règle.

Une proposition est vraie dans le domaine Observationnel, et elle devrait être: sa référence à l'expérience est réelle dans la première personne du sujet de l'observateur. Le domaine Observationnel a constaté que l'exécution n'a été effectuée que par la personne en question et qu'il n'était pas en son pouvoir d'exporter réel ou faux vers le domaine Observationnel, mais seulement indéterminé.

Les règles pour la détermination sont les suivantes:

Si l'expérience est réelle dans la première personne connue sous le nom de champ sensoriel, alors elle est réelle dans le domaine Observationnel.

Si l'expérience est clairement niée, elle est fausse dans le contexte du domaine Observationnel. Toutefois, il convient de noter que l'observateur de première main nie plus tard l'expérience passée et ne révoque pas la valeur de vérité établie dans la fenêtre de temps à ce moment-là, mais ne donne lieu qu'à une nouvelle affirmation du domaine Observationnel.

Produit "indéterminé" si l'expérience ne peut être confirmée ou n'est pas déterminée par l'observateur de première main.

Exemple :

"Je souffre. Si l'expérimentateur ressent de la douleur, c'est vrai dans le domaine Observationnel. Aucun observateur externe ne peut prétendre que la douleur est fausse, parce que la douleur n'est pas dans l'appareil de test du domaine Entité, et la douleur est dans l'expérience elle-même.

"Je l'aime. Si l'amour expérimenté expérientiel, il a été créé en tant qu'entité réelle dans le domaine Observationnel. Il peut ne pas être accepté par l'autre partie, il peut ne pas être prouvé dans le domaine de l'entité, mais c'est vrai dans le domaine Observationnel.

"J'ai rêvé d'un oiseau bleu. Ce rêve n'a pas d'équivalent dans le domaine de l'Entity, mais il vient de se produire dans le domaine Observationnel.

Le critère de base pour la détermination n'est pas "vérifiable" mais "réel". Il n'exige pas que chacun puisse reconnaître que l'expérience a effectivement eu lieu pour la personne qui l'a vécue. Domaine d'observation détermine qu'il est également lié par la marque de temps : l'expérience est présente, et son temps d'existence Texiste et le temps d'observation Tobserve coïncident habituellement avec la fenêtre actuelle où elle apparaît ; Juge au moment de la décision est enregistré par VE. Les trois sont peut-être très proches dans le domaine de l'observation, mais il faut conserver une marque de temps pour maintenir la traçabilité.

#### 6.3.3 Vie privée dans le domaine Observationnel

Le domaine d'observation est toujours privé. Le domaine d'observation d'une personne n'est jamais directement accessible à une autre personne, qu'il s'agisse d'un vrai individu dans le domaine de l'entité ou d'un rôle fictif dans le domaine symbolique. Les langues peuvent décrire des expériences, mais les descriptions ne peuvent pas les remplacer; elles ne peuvent être que vécues et non vraiment partagées. La valeur de vérité dans le domaine Observationnel ne peut pas être entièrement couverte par les normes publiques, ni ne peut être niée par les résultats du test du domaine Entité.

Pour cette raison, VE doit définir un canal de détermination indépendant pour le domaine Observationnel et indiquer clairement que l'OCSS ne s'appuie pas sur les résultats du test du domaine Entité. Ce n'est pas une initiative éthique, mais plutôt une règle structurelle: la proposition se fonde uniquement sur l'opinion de l'observateur de première main lui-même que l'observateur non de première main n'a pas le droit d'exporter réel ou faux, mais seulement indéterminé. Toute tentative de nier la vérité intérieure en utilisant des critères externes — tels que "Votre colère est mauvaise" et "Votre amour est juste des illusions" — est le type de jugement que VE doit rejeter. En raison de la nature réelle du domaine Observationnel, il ne peut pas être renversé par des mesures externes.

La vie privée du domaine Observationnel signifie également que la vérité publique n'entre pas dans le domaine public. Les individus peuvent créer des vérités privées pour préserver leurs propres dossiers de détermination de la peine par domaine d'observation, y compris la détermination mutuelle des expériences des rôles imaginaires, mais cela ne relève pas de la catégorie des vérités publiques sur les EV. VE ne conserve que le canal de détermination du domaine observationnel, qui existe comme méthode de traitement immédiate et n'enfonce pas les expériences privées dans les données publiques.

La vie privée du domaine Symbolique intégré au domaine Observationnel est également établie. L'expérience des rôles fictifs n'existe que dans le monde narratif et ne peut être directement confirmée par des observateurs extérieurs. Les lecteurs peuvent s'approcher indirectement par mutualité, mais cette proximité est toujours privée et non publique. Par conséquent, le domaine Symbolique intégré au champ Observationnel n'entre pas dans le canal de détermination dans l'EV publique, mais peut être reconnu et traité en EV privée. La vie privée du domaine Observationnel n'est pas modifiée par le champ dans lequel l'expérience est située, mais seulement parce qu'elle ne peut être rendue publique.

La vérité du domaine privé est légitime dans les fonctions cliniques. Dans le cadre du traitement, les patients peuvent enregistrer pendant une longue période l'entité du domaine Observationnel de la douleur, des émotions, des rêves, de l'anxiété, du désir, etc. Ces documents n'entrent pas dans la vérité publique, mais peuvent servir de base au traitement. Les cliniciens ne peuvent s ' adresser qu ' indirectement à leurs patients par l ' intermédiaire des rapports du patient et ne peuvent pas les saisir directement. L'application clinique de l'EV consiste à s'assurer que : les rapports de domaine d'observation ne sont pas rejetés par les indicateurs de domaine de l'entité ou couverts par des étiquettes de diagnostic de domaine symbolique.

#### 6.3.4 Procédure applicable aux arrêts d'observation

Le chemin d'exécution décrit dans cette section s'applique au domaine public VE Entity expérientiel Observational domain determination. Domaine symbolique incorporé Domaine d'observation est reconnu au niveau théorique mais n'entre pas dans les canaux publics de décision; VE privé peut être traité par référence aux mêmes étapes.

Dans le processus de détermination du VE, la voie d'inspection pour le domaine Observationnel était différente de celle des deux autres parties. Une des propositions à juger dans le domaine Observationnel doit passer par les étapes suivantes:

Étape 1: Identifier les sources d'expérience

Après avoir reçu la proposition, il est d'abord confirmé si elle indique à la première personne connue comme le champ sensoriel d'une personne expérimentée. Si le titre commence par "Je sens" et "Je me souviens", comme la structure de la première personne, il est marqué "Enable to entry the Observational domain test". Le processus d'analyse du domaine observationnel ne sera pas amorcé si la proposition n'implique pas l'expérience de première personne.

Étape 2 : Identification des décideurs

Si la limite est déterminée comme domaine d'observation, VE vérifie l'identité du décideur:

La poursuite de la décision est permise si la personne qui prend la décision est celle qui l'a vécue.

Si le décideur n'est pas un observateur de première main, la sortie « Indéterminé » (sans droit à une détermination) n'entre pas dans les étapes subséquentes.

Il en va de même pour le domaine symbolique nichant Domaine d'observation : dans la fiction, un rôle ne peut se substituer à un autre pour confirmer son expérience. Par exemple, Harry Potter pense que Gwen est en colère.Il ne peut être jugé qu'en tant qu'énoncé dans le domaine symbolique au sujet du jugement d'Harry Potter et ne peut pas être déclaré comme étant le premier observateur source du domaine d'observation de Gwen. Si la colère de Gwen est réelle dans le domaine Observationnel doit être confirmée par Gwen lui-même en tant que personne expérimentée; si elle n'est pas disponible, la sortie est indéterminée.

Non seulement il fournit le choix du domaine d'accès des phénomènes, il est possible d'exécuter la détermination indépendamment dans le contexte d'un domaine d'entreprise, et ses résultats ne sont pas fusionnés avec ou submergés par la valeur de vérité du domaine Observationnel.

Troisième étape: L'expression réelle de l'expérience confirme

VE ne vérifie pas si l'expérience s'est produite au moyen de preuves externes, ni si elle en déduit son existence au moyen d'observations comportementales. Ve ne confirme qu'une chose: si l'expérience est réelle dans le domaine sensoriel de la première personne à l'expérimenter.

Si le rapport « Je le sens », le titre est déterminé à être vrai dans le domaine Observationnel.

Si l'expérience est clairement niée, le titre est considéré comme faux dans le domaine Observationnel. Toutefois, il convient de noter que l'observateur de première main nie plus tard l'expérience passée et ne révoque pas la valeur de vérité établie dans la fenêtre de temps à ce moment-là, mais ne donne lieu qu'à une nouvelle affirmation du domaine Observationnel.

Produit "indéterminé" si l'expérience ne peut être confirmée.

Étape 4 : Correspondance avec la marque de temps

L'expérience du domaine Observationnel est maintenant visible. L'époque de son existence, Texist et temps d'observation Tobserve, coïncide généralement avec la fenêtre actuelle où l'expérience apparaît; Tjuge est enregistré par exécution VE. Les trois sont peut-être très proches dans le domaine de l'observation, mais il faut conserver une marque de temps pour maintenir la traçabilité.

Sur le sujet des souvenirs comme "J'étais en colère", VE les voit comme un test de l'expérience de la mémoire, pas de la colère elle-même. Le titre dans le domaine Observationnel dépend de la réalité de la remémoration de la colère dans la fenêtre actuelle du temps, comme la première personne à l'appeler, Première observatrice. Si le souvenir apparaît maintenant, il est vrai dans le domaine Observationnel; si le souvenir est clairement refusé par l'observateur de première main, il est faux; si l'observateur de première main ne peut être confirmé, indéterminé.

Si l'expérience antérieure originale a été déterminée à être dans la vérité privée, mais pas VE vérité publique.

La décision du domaine Observationnel ne dépend pas de la nature des phénomènes, ni de la compréhension linguistique du domaine Symbolique. Il dépend seulement si l'apparence interne de l'expérientiel est réelle ou non. Dans le rapport final de sortie de VE, les résultats de la décision du domaine Observationnel seront énumérés séparément dans des colonnes séparées, qui sont ajoutées aux constatations du domaine Entité et du domaine Symbolique, non fusionnés, non couverts.

#### 6.3.5 Le domaine Observationnel et les trois autres domaines

Le domaine d'observation n'est pas une île, mais ce n'est pas une filiale des trois autres. Il ne se fonde pas sur les tests physiques du domaine Entité, ni sur les symboles du domaine Symbolique pour leur propre compte. Un rapport de douleur indéterminé dans le domaine Entité pourrait encore être établi dans le domaine Observationnel.

Le domaine d'observation est le déclencheur de la naissance de la vérité attestée. Le quadrant n'est pas une zone statique parallèle, mais une structure embarquée dynamique dans chaque détermination réelle. Sans domaine Observationnel, le domaine Entité n'est qu'un "peut-être" non observé et le domaine Symbolique n'est qu'un système de symboles vide. La vérité attestée est née de ce nid : l'expérience est réelle dans le domaine Observationnel, codée par Domaine Symbolique et finalement permettant le choix des phénomènes.

La relation entre le domaine Observationnel et d'autres triades peut être résumée comme suit:

Relation avec le domaine Entité : L'état physique du domaine Entité peut en partie correspondre à l'expérience dans le domaine Observationnel, mais cette correspondance n'est pas inévitable. On peut voir la douleur en l'absence d'indicateurs physiologiques mesurables dans le domaine Entité, mais elle est réelle dans le domaine Observationnel. Plus important encore, les « probabilités publiques » du domaine Entité n'ont pas précédé l'existence du domaine Observationnel. Chaque lecture d'instrument et chaque enregistrement expérimental doit passer par un certain domaine Observationnel à accepter. Le domaine d'observation est la passerelle qui entre dans le pouvoir des phénomènes. Les résultats du test de domaine Entité ne peuvent pas dépasser la valeur de vérité du domaine Observationnel, puisque les preuves du domaine Entité elle-même doivent également être mises à la disposition du domaine Observationnel.

Relation avec le domaine Symbolique : Le langage fournit une expression commune d'expérience dans le domaine Observationnel, tandis que l'expérience du domaine Observationnel doit être encodée par le domaine Symbolique pour entrer dans la décision publique. Mais toute la texture du langage lui-même ne peut pas être épuisée — une colère peut trouver d'innombrables façons de le décrire, mais aucune de ces descriptions ne peut remplacer l'expression de la colère dans l'expérience elle-même. Domaine Symbolique est la coquille du domaine Observationnel, tandis que le domaine Observationnel est l'eau vivante du domaine Symbolique.

Relation avec le réel : Les expériences dans le domaine Observationnel sont proches du langage et des tests, mais jamais entièrement couvertes. Le résidu qui ne peut être épuisé par la langue ou entièrement couvert par des tests externes est le même domaine du réel qui apparaît dans le domaine Observationnel. Une fois l'une des observations terminée, le domaine du Real était l'écart qui restait inexploré après la triade. Le domaine d'observation indique le domaine du réel d'une manière différente du domaine de l'entité, mais il reste également ouvert au domaine du réel.

#### 6.3.6 Le domaine d'observation en VE

Le domaine d'observation fournit une fonction pour VE qui ne peut pas être remplacé par le domaine Entité ou Domaine Symbolique : il empêche le Ve de devenir une machine de détermination qui ne gère que des données externes et ignore l'expérience inhérente. La nature réelle et privée du domaine Observationnel, mais c'est vrai.

Quand un sujet dit : « Je suis en colère », Ve ne lui demande pas s'il y a une raison de la colère ou s'il devrait être en colère. Ve ne confirme qu'une chose : si la colère est réelle dans l'expérienceur. Si oui, alors c'est vrai dans le domaine Observationnel.

Domaine d'observation se réserve une position juridique pour toutes les authenticités qui ne peuvent pas être vérifiées publiquement dans le domaine de l'entité. Il ne nie pas la douleur, il ne nie pas l'amour, il ne nie pas les rêves. Ça les remet dans leur domaine d'origine.

De la même manière, le domaine Observationnel permet à une personne expérientielle fictive dans le domaine Symbolique d'avoir une expérience réelle. La colère de Gwen, la confusion d'Hamlet, la curiosité d'Alice -- tant qu'ils sont réels dans le monde narratif, ils sont créés dans le domaine Observationnel. Le VE public n'entre pas dans ces canaux de décision du domaine Symbolique niché Domaine Observationnel, mais il existe en tant que domaine Observationnel et ne sont pas invalidés par la fiction. Un VE privé peut reconnaître et traiter ces vérités du domaine Observationnel et les enregistrer dans une vérité privée.

Le domaine d'observation est le déclencheur de la naissance de la vérité attestée. Sans domaine Observationnel, le domaine Entité n'est qu'une probabilité non observée de persistance, le domaine Symbolique n'est qu'un système de symboles vide. C'est parce que l'expérience est réelle dans le domaine Observationnel que la valeur de vérité peut être encodée et testée par le domaine Symbolique, dans le domaine Entité.

Par conséquent, la position finale du domaine Observationnel dans VE est comme un domaine de détermination irrévocable : il empêche toute norme externe de remplacer l'auto-identification d'une personne expérientielle et tout système de données de nivellement de l'expérience aux indicateurs, étiquettes ou narratifs. C'est le dernier gardien de Ve sur "l'apparence réelle".

### 6.4 Le domaine du réel

#### 6.4.1 Le rôle du réel

Domaine du réel n'est pas une quatrième frontière entre quatre et trois. Ce n'est pas une couche plus profonde que les trois, et ce n'est pas non plus une zone au-delà des trois. La structure du Real est : il y a trois groupes qui partagent une orientation commune dans leurs décisions respectives, mais qui ne seront jamais épuisés.

Le domaine entité peut être testé, le domaine symbolique peut être décrit, le domaine observationnel peut être expérimenté. Mais les trois côtés ne sont pas trois régions distinctes, mais des structures intégrées dynamiquement dans chaque véritable détermination. Une observation complète, accompagnée de l'affichage de l'expérience avec le domaine Observationnel, d'un code symbole pour le domaine Symbolique et de tests publics du domaine Entité. Chacune des trois communautés peut atteindre une partie de la même entité, mais aucune d'entre elles ne pourra épuiser toute son existence en une seule fois. La partie qui reste à découvert une fois la triade terminée est le domaine du Real.

Domaine du réel n'est pas un mystère qui doit être découvert, mais une frontière structurelle qui doit être reconnue. Il n'est pas en dehors des trois sphères et reste en place une fois chaque décision achevée.

#### 6.4.2 La place du Real dans le modèle à quatre domaines

Nous utilisons la colère comme exemple de l'emplacement du réel.

La colère n'est pas un complexe qui peut être décomposé en "partie physique + partie symbole + partie expérience". C'est une entité complète. Il présente des orientations différentes dans les trois sphères, mais son existence ne correspond pas en soi à une somme de ces orientations.

Dans le domaine de l'entité, la colère s'exprime par une augmentation de la fréquence cardiaque, la libération hormonale, les changements du muscle facial et le rapport sur la langue « Je suis en colère ». Ce sont des signes et des signaux observables, qui sont un signe testible de colère dans le domaine de l'entité plutôt que de colère elle-même.

Dans le domaine Symbolique, la colère est un symbole légitime qui peut être parlé, reproduit et codé. Il a un certain emplacement dans le système linguistique.

Dans le domaine Observationnel, la colère comme première personne à dire que l'expérience est réelle existe dans le domaine sensoriel de l'expérientiel. Que la personne qui l'éprouve soit un vrai individu dans le domaine Entité ou un rôle fictif dans le domaine Symbolique, la véritable apparence de colère appartient au domaine Observationnel.

Les triades ne traitent pas séparément des différentes parties de la colère, mais plutôt d'une triple enzyme qui est apparue dans la même rage. Domaine d'observation est le déclencheur de la véritable apparence de la colère, Domaine Symbolique permet la colère d'être nommé et transmis, Domaine Entité fournit l'examen public de la colère. Mais après que chacun des trois cercles ait abordé les différentes orientations de la colère, la colère elle-même n'est toujours pas la somme de celles-ci. Une personne peut transmettre toute sa fréquence cardiaque, son expression, son langage et son expérience. La colère elle-même reste inexprimée, car la colère en tant qu'entité complète ne peut être épuisée par aucun jugement dans son existence même. Cette « indéfinité » est la façon dont elle apparaît dans l'entité de la colère.

L'orientation de test du domaine Entité n'est pas la partie inépuisable du Real, mais la façon dont la colère elle-même apparaît dans des conditions différentes. Domaine de l'entité est l'expression de la colère dans des conditions testables, domaine du Real est la partie de la colère qui n'a pas été épuisée après le piégeage a été terminé.

#### 6.4.3 Propriétés du Réel

La nature du réel est inépuisable.

« Nous n'avons pas assez de preuves pour donner vrai ou faux dans les conditions actuelles. » Inépuisable signifie que même si nous terminons toutes les décisions qui peuvent être complétées, il y a encore un surplus.

Ce surplus n'est pas un manque d'information, mais un montant résiduel. Vous ne pouvez pas mesurer la brûlure que seule la personne en question peut ressentir. Vous ne pouvez pas décrire plus en détail comment la colère persiste dans un souvenir particulier. Vous ne pouvez pas l'éprouver plus profondément que toute la masse de chaque moment. Ce n'est pas une erreur de calcul, mais il existe en soi plus qu'on ne peut le capturer.

Domaine du réel n'apparaît pas de manière surnaturelle. C'est normal.

Cela étant dit, le sens n'est pas entièrement arrivé.

Les données sont documentées et les expériences ne sont pas entièrement couvertes.

La définition a été donnée, mais l'objet n'est pas entièrement capturé.

Ma colère ne peut pas être prononcée — ce n'est pas une expression rhétorique. C'est un énoncé précis de l'existence. Il indique l'irréparable lien entre la langue et l'expérience. Cette suture, domaine du réel.

#### 6.4.4 Le rôle du Real dans l'arbitrage

Ve n'essaie pas de l'épuiser, ni de le forcer à être vrai ou faux. Domain of the Real n'entre pas le rapport de jugement VE, n'ajoute pas de barre de sortie et ne produit pas une vérité séparée.

Le rapport de la valeur de vérité pour VE ne produit que trois catégories : Domaine Entité, Domaine Symbolique, Domaine Observationnel. Une fois la décision terminée, VE ne dira pas "il y a aussi le domaine du réel". Il dira: «Le couvert, le couvert, et le non épuisé, l'inépuisable». Ce dernier n'est pas la quatrième colonne du rapport, mais la limite.

Donc, le domaine du réel n'est pas l'objet d'une décision de VE, mais la prémisse théorique que VE doit reconnaître. Quadrant est le panorama théorique de la VE, et les trois sont le champ d'application de la VE. Cette différence n'est pas un défaut, c'est une honnêteté aux limites de la VE.

Le rapport de Ve sur la décision sur la colère ne dit pas, "Vous êtes juste en colère," et ne dit pas, "Votre colère est une réaction physique. Domaine d'entité a ancrage, Domain Symbolique a anachronisme, Domaine Observationnel a anachronisme. Nous concluons ainsi notre rapport. Quant à savoir si la colère elle-même est épuisée, Ve ne répond pas.

Et pourquoi est-il inépuisable de domaine du réel ? C'est une possibilité, en supposant qu'il y ait un Dieu super univers qui a un numéro de série pour chaque atome sur Terre, et que les gens sur terre ne le connaissent peut-être jamais. S'il pense qu'il est épuisé, alors il en vaut la peine pour lui. Ceci n'est pas prouvé pour l'instant. C'est la même idée que, en supposant qu'il y ait un Dieu super-cosmique, et que Dieu a son propre numéro de série, lorsque nous entrons dans les dimensions du Dieu super-cosmique, nous observons ce numéro de série, mais nous ne savons pas s'il y a de nouveaux numéros de série. Donc incrémental. En d'autres termes, nous ne pouvons pas manquer d'atomes. C'est vrai ? Supposons que nous n'étudions qu'un seul atome, et selon ce que nous venons de penser, nous avons besoin au moins = superespace Dieu pour attraper ce Li validé. Bien sûr, pour Dieu dans l'Ultra-Cosmos, les choses pourraient être logiques. Et, en supposant qu'il y ait 30 milliards d'espèces intelligentes dans l'univers, comment savons-nous tout sur les différentes définitions des atomes ? Si ce n'est pas tout, comment pensez-vous que nous avons épuisé cet atome ? Si nous ne connaissions que les atomes associés à Li validé, alors nous ne pouvions pas croire que nous avions épuisé cet atome, qui est la nature inépuisable de son existence et l'existence du Real.

Parce que c'est là qu'existe le domaine du réel : ce n'est pas un verdict qui est incomplet, mais une décision qui a été achevée et il y a encore un surplus.

## 7. Comment fonctionne VE

Au cœur de la VE se trouve une procédure de détermination qui peut être mise en œuvre par n'importe quel sujet indépendant. Ce chapitre complétera le processus d'exécution de VE depuis le titre d'entrée jusqu'au rapport de la valeur de vérité de sortie.

Ce processus comprend six étapes :

Prévérification de l'anticircularité; Inscrire une proposition; assertion de décomposition; ancrage; détermination de l'existence; rapport de la valeur de vérité de sortie.

De ce nombre, la présélection anti-cercure est le seuil de préplafond du processus de détermination pour s'assurer que les propositions ne sont pas auto-suffisantes par une dépendance circulaire. Entrer le titre sans filtrer la source, déchiffrer l'affirmation que le composé est détruit dans un atome auto-testé. l'ancrage récupère les enregistrements d'entités et de relations dans le dépôt de vérité et détermine qu'il y a un test existentiel basé sur le résultat de la recherche, sortie finale structurée, rapport de valeur de vérité valide. Chaque étape ne dépend pas de la participation d'autorités externes ou des conclusions existantes. Les résultats de chaque étape peuvent être tracés, vérifiés et fournis comme base pour la détermination ultérieure.

L'ensemble du mécanisme de fonctionnement du VE est conçu pour faire de la réalisation de la vérité un processus d'ingénierie traçable. Il ne s'agit pas d'un cadre interprétatif, mais d'une procédure exécutoire. Le processus décrit dans ce chapitre est exactement le protocole complet de la procédure.

### 7.1 Contrôle préliminaire de la circularité

Avant d'accepter officiellement la proposition, VE effectue d'abord un pré-screening anti-cercure. Il s'agit d'une première étape du processus d'arbitrage et d'un seuil structurel incontournable.

Les règles complètes pour le pré-screening de l'anti-cercure sont fournies à la section 4.3.2. La note de procédure se limite à :

Le système suit la chaîne de dépendance à l'égard du sujet vers le haut et suit sa structure d'appui étape par étape.

Si la chaîne de dépendance ne forme pas un anneau fermé, il est présélectionné pour entrer dans le processus d'entrée et de détermination ultérieure.

Si la chaîne de dépendance forme un anneau fermé, le système ne met pas fin immédiatement à la détermination mais entre dans les règlements administratifs d'ancrage externe:

a) Positionnement des nœuds du cycle;

Vérifie chaque noeud pour l'achor externe;

Si au moins un noeud a un anarch, le recyclage se poursuit dans le canal de détermination par pré-criblage;

S'il n'y a pas d'ancrage externe dans le cycle, marquez-le comme « invalide logique » et décidez de se terminer sans passer par la récupération de l'ancrage ou des tests existentiels.

Le pré-test de l'anti-cercure n'implique pas un jugement sur le contenu de la proposition ou la sélection de ses sources. Il ne vérifie que si la proposition est logiquement autosuffisante et dans quelles conditions elle peut être ancrage externe.

### 7.2 La proposition d'entrée

Après la présélection de l'anti-cercure, le processus décisionnel pour l'EV a officiellement commencé avec l'acceptation d'une proposition.

La tâche P est l'objet opérationnel de la procédure de détermination. Il peut s'agir de toute déclaration avec une métastructure, qu'elle soit issue de l'IA, d'affirmations humaines, de la littérature académique ou d'un point de vue dans le dialogue quotidien. Il ne juge pas si le sujet est pertinent ou probable pour tester, mais s'il a une structure qui peut être testée. Une proposition peut entrer dans le processus de décision tant qu'elle est décomposée en atome.

L'inscription du sujet n'implique pas de présélection de l'objet ou de préjugé de sa crédibilité. VE ne modifie pas la façon dont ses prochaines étapes sont mises en œuvre parce qu'il semble raisonnable ou suspicieux. Elle n'est responsable que de recevoir la proposition et de la transmettre à l'étape suivante : décomposition de la revendication.

VE ne teste pas la nature ou l'intention du sujet, mais seulement sa propre correspondance avec le domaine Entité, le domaine Symbolique et le domaine Observationnel. Pour la VE, toute proposition est égale: elle peut provenir d'autorités ou de réseaux anonymes; elle peut être basée sur un grand nombre d'observations, ou elle peut provenir d'une intuition occasionnelle. La VE ne fait pas de distinction entre ces éléments, et elle ne fait qu'une seule chose : intégrer le sujet dans le processus décisionnel et veiller à ce que chaque étape ultérieure puisse faire l'objet d'un examen rétrospective.

### 7.3 Décomposition des assertions

La proposition P, après entrée, ne peut pas être envoyée directement à la vérité pour récupération. Parce qu'il s'agit généralement d'une structure complexe, composée de multiples affirmations qui peuvent être signées à des entités différentes, à des frontières différentes et même à des repères temporels différents.

La décomposition de la revendication est un processus par lequel les propositions complexes sont divisées en plusieurs revendications atome testées indépendamment. Cette étape ne modifie pas le contenu de la proposition, mais seulement sa structure. Une proposition complexe qui n'aurait pas pu être mise à l'essai dans son ensemble peut être divisée en sections dans les processus décisionnels ultérieurs. Ve n'a pas besoin d'une détermination ponctuelle d'un vaste ensemble d'affirmations, mais effectue simplement des tests d'ancrage et existentiels pour chaque affirmation atomique désassemblée.

Atoms affirme que les trois conditions suivantes doivent être remplies simultanément:

Il s'agit d'une seule entité ou d'une seule relation.

Chaque affirmation atom indique une seule entité ou structure de relation. Si une revendication implique plusieurs entités ou relations en même temps, elle doit continuer à être divisée.

Il ne contient pas de prémisses implicites non testées.

Lorsque l'existence d'une autre entité est implicitement supposée dans toute affirmation, cette hypothèse implicite doit être clairement dissoute en une affirmation indépendante. Par exemple, les chats sur les nattes impliquaient les deux prérequis des chats sur les nattes et des chats sur les nattes.

Chaque assertion atomique doit être capable de compléter indépendamment l'ancrage dans les dimensions spécifiées.

Si une revendication ne peut être remplie indépendamment des essais d'ancrage, un démontage supplémentaire est nécessaire.

Exemple un :

Titre PP: La vie existe sur Mars et les êtres humains peuvent survivre sur Mars.

Désassemblage en deux atomes:

Allégation d'atomes A1: La vie existe sur Mars.

Les atomes prétendent A2 : « Les êtres humains peuvent survivre sur Mars. »

Les deux assertions s'adressent à différentes entités et correspondent à des trajectoires d'essai différentes, chacune d'elles étant livrée indépendamment dans la phase d'ancrage.

Exemple deux :

Et la proposition est "Le chat est sur le tapis."

Démonter en trois atomes :

Allégation d'atomes A1: Le chat existe.

Allégation d'atomes A2: Le tapis existe.

Les atomes prétendent A3 : Le chat est sur le tapis. (Relations de position spatiale)

Parmi eux, A3 s'appuie sur la création de A1 et A2. Si un chat ou un tapis n'existe pas, le chat sur le tapis ne peut pas être installé dans le domaine Entité. La prémisse implicite doit donc être supprimée en premier lieu.

Les exigences sexuelles de l'étape de décomposition:

L'étape de décomposition elle-même doit être vérifiable. VE exige que le processus de décomposition enregistre les informations suivantes:

a) Le titre original dans son ensemble;

Liste des assertions atomiques isolées;

a) Une prémisse implicite de l ' affirmation de chaque atome;

L'horodatage du processus de décomposition et l'identification de l'implémentateur.

Ces documents sont exportés avec le rapport de la valeur de vérité. Les examinateurs de suivi peuvent retracer les dossiers décomposés afin de confirmer si la proposition originale a été correctement démantelée, ce qui garantit que la détermination subséquente est fondée sur une base vérifiable.

L'affirmation de décomposition est le point de départ structurel du processus de détermination de l'EV. Elle garantit que VE n'est pas confrontée à un grand groupe d'affirmations non positionnées, mais plutôt à un ensemble unique d'allégations qui peuvent être localisées et testées indépendamment. Les propositions non compliquées ne permettent pas d'accéder au canal de recherche de la vérité.

### 7.4 Recherche d'ancres dans le dépôt de vérité

La question de vérité est le lien central dans le processus de détermination VE entre une assertion de décomposition et une détermination existe. Elle ne traite pas du sujet lui-même, mais plutôt de l'entité à laquelle le titre est dirigé et de son état d'ancrage. La mise en œuvre précise de ce lien détermine directement si le test de présence subséquent a un point de départ légal.

C'est moi. Principes de conservation de la vérité

Le dépôt de vérité stocke les enregistrements d'ancrage d'entités, et non le « résultat de caractérisation ».

La proposition est illimitée, mais l'entité est limitée dans n'importe quelle fenêtre à un moment donné. L'extension du véritable dépôt est basée sur cette distinction. Chaque entité qui est enregistrée dans la vérité a un enregistrement d ' ancrage distinct, qui contient la définition de l ' entité sous la limite spécifiée, le chemin d ' essai, la marque de temps et l ' état d ' existence.

Seul le domaine Entité et le domaine Symbolique stockent les enregistrements d'ancrage. Le domaine d'observation n'entre pas dans le domaine public parce qu'il n'est pas soumis à un examen public et perdra son caractère privé une fois stocké. Le domaine d'observation ne conserve que le canal de détermination, qui existe en tant que méthode de traitement immédiate et ne s'enfonce pas dans les données publiques.

Le dépôt Truth stocke non seulement les dossiers d'ancrage des entités individuelles, mais aussi les dossiers d'ancrage des relations inter-entités. Par exemple, l'absence de vie sur Mars peut être un enregistrement de relation valide qui indique à la fois Mars et Life et enregistre leur état de relation dans le domaine Entité.

La vérité n'est pas d'enregistrer si l'existence de la vie sur Mars est vraie, mais seulement si Mars et Vie ont chacun achevé l'anachronisme dans le domaine Entité, et si la structure de la relation -La vie sur Mars a été testée. Le résultat de la détermination est exporté à partir de la phase d'essai existentiel ultérieure et non pas directement fourni par le dépôt de vérité.

II. Couverture des demandes de renseignements

Demande de vérité sur deux domaines durables : Domaine Entité et Domaine Symbolique. Le domaine d'observation ne passe pas la recherche de vérité, et sa détermination est immédiatement complétée par un observateur de première main dans un canal indépendant.

Dans le domaine Enttice (R=R), une recherche est faite de PHysicité, théorie et ancrages des relations. La recherche est basée sur:

si l'entité a été identifiée dans le domaine de l'entité;

a) Si l ' existence de la personne demeure en vigueur pendant une certaine période;

Il est plein de phénomènes et fragile;

La structure de la relation entre les deux entités a été enregistrée rétroactivement.

Dans le domaine Symbolic (R=S), l'enregistrement d'ancrage de l'entité symbolique ou de la structure du langage est récupéré. La recherche est basée sur:

Que le symbole ou la structure linguistique ait une place légale dans le système linguistique ou la bibliothèque culturelle;

si sa logique interne est en accord avec elle-même;

Qu'il y ait une boucle dépendante, que vous ayez passé ou non un précontrôle anti-cercure.

Dans le domaine Observationnel (R=O), la recherche de vérité n'est pas effectuée. Si la limite est déterminée comme domaine Observationnel, VE appelle directement le domaine Observationnel pour déterminer le canal, confirmé par l'observateur de première main lui-même, et la sortie est réelle, fausse ou indéterminée. Cette décision ne laisse pas de traces d'ancrage dans la vérité.

Les résultats des trois domaines sont indépendants les uns des autres et sont exportés séparément dans la même détermination. Ve n'impose pas de ligne de résultats à trois voies. Toute la valeur de vérité de la vue est retenue comme balise théorique, mais non plus comme sortie par défaut.

III. Processus de récupération

Le processus de recherche est effectué dans l'ordre suivant et ne peut être échangé:

Étape 1: Positionner l'entité ou la structure de relation à récupérer

Au stade de la décomposition, l'affirmation de chaque atome a été dirigée vers une entité ou un groupe d'entités. Dans le cas de la vie sur Mars, par exemple, VE doit localiser Mars en tant qu'entité physique, la vie en tant qu'entité naturelle, et la relation espace-inclusion entre Mars et la vie en tant que structure de relations à tester.

Étape 2: Basé sur l'identificateur unique correspondant à l'horodatage de trois dollars

Chaque entité dans la vérité a un seul identificateur global. Lorsqu'il est récupéré, le système localise les enregistrements d'ancrage avec cet identifiant et vérifie si les enregistrements correspondent au moment d'existence porté par la requête en cours. Si l'entité a différents états d'ancrage à différents nœuds horaires, le système renvoie les enregistrements correspondant au Textiste actuel et les enregistre au moment de l'observation Tobserve avec le temps de décision actuel Tjuge.

Étape III: Structure des relations entre les entités de recherche

Si l'affirmation ne porte pas sur l'existence d'une entité, mais plutôt sur une relation entre plusieurs entités, VE cherchera en outre si la structure de relation a été établie dans le dépôt de vérité. Dans le cas de la vie sur Mars, par exemple, VE confirmera s'il y a des preuves physiques ou un modèle théorique qui ont été testés pour soutenir cette structure relationnelle et si la description de la structure relationnelle est toujours en vigueur.

Étape 4: Retourner les résultats de la recherche

Les résultats de la recherche sont divisés en :

Ancre : un enregistrement actif de l'entité ou de la structure relationnelle existe à la limite et au moment spécifiés.

Pas d'ancrage : il n'existe aucun enregistrement d'ancrage pour le domaine ou la structure de relation spécifié.

Expiré: L'entité ou la structure de relation a un enregistrement d'ancrage, mais il n'est plus valide et doit être testé à nouveau.

La sortie du résultat de la recherche doit contenir sa limite source, son timestamp tridollar et son numéro de version pour s'assurer que les étapes de décision subséquentes peuvent être évaluées sur la base de métadonnées complètes.

IV. Le Comité des droits de l'homme UTILISATION DES RÉSULTATS DE RECHERCHE

Le résultat de la recherche n'est pas le résultat final de la recherche, mais une marque d'état intermédiaire. Elle détermine si la demande est admissible à l'étape suivante - déterminer l'existence :

Si le résultat de la recherche est "Anchoring", l'affirmation est au stade de la détermination et VE testera plus avant l'existence de l'entité sous son domaine de contrepartie.

Si le résultat de la recherche est "non-charnant", cette assertion ne produit pas directement "indéterminée" mais est marquée comme "nouvelle entité potentielle" et entre dans un processus pour créer une nouvelle entité. Une fois que la nouvelle entité a été établie et entrée dans une détermination de l'existence, elle finira par sortir - hors du canal d'observation - si l'entité existe mais les observations ne sont pas terminées. Le processus de création de la nouvelle entité est initié sur la base de son domaine affirmé:

Domaine de l'entité: exige des preuves d'observation ou des prédictions théoriques vérifiables;

Domaine symbolique : Nécessite un test de localisation légitime et un test d'auto-conformité logique.

Le système génère des enregistrements d'ancrage temporaires pour l'entité si elle est initialement passée et entre dans la phase de détermination de la durée de vie; si la création échoue, sortie "indéterminée".

Si le résultat de la recherche est « expiré », l'affirmation peut encore aller à l'étape de détermination, mais la réingénierie sera effectuée simultanément par VE pour s'assurer que les tests sont basés sur l'état actuel.

Le domaine d'observation ne passe pas par ce processus de recherche. Si l'affirmation est identifiée comme une proposition de domaine Observationnel, elle sera déterminée directement par l'observateur de première main lui-même et ne suivra pas la recherche de vérité.

L'exécution complète de la recherche de la vérité et l'ancrage est la base sur laquelle le programme de détermination VE peut maintenir le sexe vérifiable. Chaque enregistrement de recherche contient un chemin de recherche clair, un triple horodatage et un marqueur de domaine, sur lequel tout examinateur ultérieur peut ré-exécuter une recherche et confirmer la cohérence des résultats.

### 7.5 Existence d'essais

La recherche de vérité et la vérification d'ancrage confirment si l'entité a un dossier à suivre, et la détermination de l'existence est fondée sur cet examen final de la présence physique de l'entité à l'intérieur de la limite spécifiée et pendant sa durée de vie. Le premier a répondu : "Y a-t-il un record ou pas ?" et le second a répondu : "Est-ce vrai qu'il est toujours là."

L'application de la décision repose sur les résultats de l'ancrage :

Si le résultat de la recherche est 'ancrage', VE exécute une confirmation de présence pour l'existence de Texist sur la base du chemin d'inspection spécifié dans cet enregistrement d'instance.

Si le résultat de la recherche est « expiré », le VE marque l'enregistrement comme une détermination historique et effectue un test de réancrage et de présence pour confirmer l'état actuel de l'entité.

Si le résultat de la recherche est "pas d'accès", cette assertion n'entre pas dans la détermination régulière. Si le processus d'établissement d'une nouvelle entité à la section 7.4 a été amorcé mais n'a pas réussi les anchovies initiales, la production de la sortie « indéterminée » est produite; si des ancres préliminaires ont été adoptées, des enregistrements provisoires d'ancrage sont produits et la phase de détermination est atteinte.

Le critère de détermination de l'existence varie selon les limites de l'entité:

Dans le domaine de l'entité (R=R), on a déterminé la dépendance à l'égard des observations physiques et des essais théoriques. Pour la physicité, la détermination est fondée sur la question de savoir si l'entité peut être détectée directement ou indirectement par un instrument ou un capteur au moment de l'existence. Dans le cas de la théorie, la détermination est de savoir si le phénomène prédit par la théorie peut encore être testé à plusieurs reprises dans le contexte actuel et s'il demeure complet.

Dans le domaine symbolique (R=S), la communion interne et la position juridique d'un système dépendant des symboles sont déterminées. La décision se fonde sur la question de savoir si le symbole occupe encore une place légitime dans le système linguistique ou la bibliothèque culturelle, si sa logique interne demeure non controversée dans l'évolution et s'il continue d'être effectivement lié au système dont il fait partie pendant l'évolution du temps.

Dans le domaine Observationnel (R=O), il a été déterminé qu'il y avait une apparence réelle de se fier à ce que la première personne du sujet décrit comme expérience. Cette étape se limite à la mise en œuvre du premier observateur. Si le décideur n'est pas un observateur de première main, sortie directement à un certain point (pas en droit de décider) et n'entre pas dans un test de suivi. Le domaine d ' observation détermine qu ' il n ' existe pas de preuves externes ou de tests publics, mais seulement l ' état d ' expérience du sujet.

Il existe trois possibilités de déterminer le résultat d'une production :

Existence : l'entité existe à des limites et à un moment d'existence déterminés, sous Texist.

Non : l'entité n'existe pas à la limite et au moment d'existence spécifiés.

Endermined : L'entité ne peut pas être testée dans les conditions actuelles ou le chemin est incomplet.

La sortie est déterminée à l'état intermédiaire, et non à l'état final de détermination du VE. Après avoir entré dans la section 7.6, elle combine des conditions d'observation avec un pré-screening ananti-cercure et produit finalement quatre états VE officiels : réel, faux, indéterminé, à l'extérieur du canal d'observation. L'existence de l'état intermédiaire n'est pas équivalente à l'état final, et ce n'est que lorsque les conditions d'observation seront établies qu'il sera possible de produire .

Le résultat de la détermination sera enregistré pour examen ultérieur en même temps, en timestamp (Texist, Tobserve, Jugement), numéro de version et identification du domaine.

Les dossiers de détermination du domaine entité et du domaine symbolique « existence/non-existence » sont écrits dans les règles de traduction. Un enregistrement de la non-existence est marqué après l'écriture comme la détermination historique de afin d'éviter que la même proposition ne se répète sans retest. Le dossier «indéterminé» n'est pas écrit dans la vérité, mais une étiquette distincte sera conservée dans le registre de détermination de la peine pour indiquer que le titre a été inscrit au processus décisionnel, mais qu'il n'a pas pu être rempli.

Le domaine d'observation trouve qu'il n'est pas écrit dans la vérité publique et seulement conservé dans un journal privé de vérité ou de détermination instantanée.

### 7.6 Dépôt d'un jugement

Le rapport de la valeur de vérité est la sortie finale du processus de détermination de l'EV et un résumé de toutes les étapes précédentes - pré-vérification de l'anti-cercure, entrée, décomposition, récupération, détermination de l'existence. Il ne vise pas à donner une réponse finale, mais plutôt à fonctionner comme - fournir un dossier rétroactif de la détermination.

Un rapport complet de la valeur de vérité VE doit contenir les renseignements suivants :

À décider sur le P.

Horodatage de trois dollars : Temps existantTexiste, Temps d'observation Tobserve, Jugement du temps de décision

Détermination du domaine à couvrir R

État d'ancrage de chaque atome affirmé (ancrage/non ancre/ expiré)

La détermination existe pour chaque atome (existence/absence/indéterminée)

Chaque atome revendique le statut de vérité finale sous chaque limite (réel/ faux / en dehors du scénario d'affirmation)

Marque logique non valide (p. ex., déclencheur)

Numéro de version et description vérifiable du sexe

Temps de production du rapport

Le rapport de la valeur de vérité ne produit pas un seul "réel" ou "faux", mais sépare les résultats dans trois domaines indépendants. Cette conception permet à VE d'accommoder à la fois le "domaine de l'Entité pour le réel" "Domaine symbolique pour le réel" et "Domaine de l'Observation pour le réel", sans les forcer à être fusionnés en une seule conclusion.

La valeur de vérité triade est énumérée séparément dans le rapport et ne correspond pas à une seule conclusion. Il n'y a pas de "vérité totale" ou de "vue complète" au-dessus des trois horizons. Toute tentative de recompresser une valeur de vérité à trois niveaux en une seule vérité est une violation du principe de la séparation territoriale.

Format de sortie indépendant pour la valeur de vérité tridimensionnelle

|Assertion atomique|Domaine des entités|Domaine symbolique|Domaine de l’expérience vécue|
|---|---|---|---|
|Assertion 1|Vrai / faux / indéterminé / à l'extérieur du canal de sélection|Vrai / faux / indéterminé / à l'extérieur du canal de sélection|Vrai / faux / indéterminé / à l'extérieur du canal de sélection|
|Assertion 2|Vrai / faux / indéterminé / à l'extérieur du canal de sélection|Vrai / faux / indéterminé / à l'extérieur du canal de sélection|Vrai / faux / indéterminé / à l'extérieur du canal de sélection|

Dans le tableau à trois niveaux, chaque colonne représente une limite séparée, avec des rangées représentant différents atomes affirmant l'état de la détermination dans différentes limites. Il n'y a pas de classement prioritaire entre les champs, pas plus qu'il n'y a de relation de fusion par défaut. Le mode d'exécution par défaut de VE au niveau du projet, avec le domaine Entité comme sortie prioritaire, est conservé dans le rapport comme base théorique pour la détermination complète à trois niveaux.

Logique de décision pour l'état final de la valeur de vérité

La valeur de vérité finale de l'EV est déterminée par trois ensembles de conditions : statut d'ancrage, détermination de la présence, condition d'observation.

|Ancrage|Test d’existence|Condition d’observation|Résultat|
|---|---|---|---|
|Établi|Existe|Remplie|Vrai|
|Établi|N’existe pas|—|Faux|
|Établi|Existe|Non remplie|Hors du processus d’évaluation|
|Absent ou impossible|—|—|Indéterminé|
|Invalidité logique|—|—|Invalidité logique|

Frontière à propos de "hors du chanel d'arbitrage"

"à l'extérieur du chanel d'arbitrage" n'est pas "noncharnel". Elle exige:

L ' ancrage a été établi;

a) L ' entité en cours de constitution a un statut physique vérifiable dans son domaine de contrepartie ou le statut de son caractère naturel;

a) L ' existence d ' un test réussi;

Toutefois, les observations ne sont pas encore terminées.

L'existence de conditions n'est pas une possibilité logique.

La présence de riz de poulet sur le Soleil ne peut pas être exportée en tant que «hors du canal d'arbitrage». Il n'y a pas de modèle théorique testable ou support des phénomènes, parce que le riz de poulet jaune n'est pas disponible au soleil. Il ne peut exporter que des "faux" ou des "indéterminés" dans le domaine Entité, qui peuvent être établis comme une expression légitime dans le domaine Symbolique.

De même, la relativité de 1880 ne pouvait pas être exportée à ce moment-là comme « hors du chanel d'arbitrage ». Parce que dans le système de symboles de 1880, le signfier n'est pas encore entré dans le domaine Symbolique et ne peut pas être créé parce qu'il a seulement été possible de produire 'indéterminé'. Il n'a pas la condition de l'ancreonisme requis par -hors du canal d'arbitrage.

Règles d'écriture des enregistrements

Les dossiers du domaine de l'entité et du domaine symbolique se trouvent dans le dossier actuel des déterminations pour la vérité; les dossiers jugés être -false-- sont écrits en vérité et marqués comme décisions historiques.

Le domaine d'observation n'écrit pas à la vérité publique et reste seulement dans un journal de vérité privé ou de détermination instantanée.

Les documents qui ont été jugés « indéterminés » et « hors du canal de décision » ne sont pas écrits dans la vérité et seules des étiquettes distinctes sont conservées dans le registre de détermination.

Les invalides logiques sont déclenchés par l'axiome anti-cercure, sans passer par les étapes d'ancrage et de contrôle de présence, directement dehors, et avec une marque circulaire dépendante.

Positionnement de base du domaine Entité

Dans le cadre conceptuel de l'EE, les trois communautés déterminent qu'elles fonctionnent de façon indépendante et ne s'interfèrent pas entre elles. Dans les applications d'ingénierie, cependant, le domaine Entité est généralement prioritaire en tant que couche de décision par défaut. Cela signifie qu'un rapport sur la valeur de vérité VE donnera la priorité au retour du résultat du domaine Entité comme conclusion centrale par défaut, accompagné du domaine Symbolique et du statut de vérité du domaine Observationnel comme base pour diviser les frontières.

Rapport sur la valeur réelle comme base de l ' examen

Le rapport sur la valeur de vérité de l'EV est un véritable dossier de jugement, pas seulement une réponse. La structure complète du rapport permet à tout testeur indépendant ayant la capacité correspondante d'examiner de nouveau l'information contenue dans le rapport et de confirmer que ses résultats sont cohérents. La valeur du rapport sur la valeur de la vérité est qu'il ne s'agit pas d'une décision irréversible, mais d'un chemin qui peut être mis à l'épreuve.

## 8. Applications et extensions d'ingénierie

### 8.1 Portée et limites du dépôt de la vérité

La vérité reste l'infrastructure centrale du processus de détermination de l'EV. Ce n'est pas un dépôt de connaissances, ce n'est pas un dépôt de faits, ce n'est pas un dépôt de vérité. Il ne fait qu'une chose : stocker les dossiers physiques des tests d'ancrage et de présence dans le domaine Entité et le domaine Symbolique, fournissant une base rétroactive pour les déterminations ultérieures.

Deux types de documents sont stockés : l'ancrage d'entité (qu'une entité ait été ancre sous une limite donnée, et sa définition, son chemin de test, son horodatage tridollar, son existence et son numéro de version) et l'ancrage d'une relation (des relations détectables entre deux entités ou plus ont été établies). Il ne stocke pas de titres, d'articles, de récits ou d'entrées intellectuelles. La proposition est illimitée, mais l'entité est limitée dans n'importe quelle fenêtre à un moment donné. Une entité peut répondre à d'innombrables propositions, mais un seul indice est dans la vérité.

Le véritable dépôt a une frontière claire : le domaine de l'entité entre, le Domain Symbolique entre, le Domain Observationnel n'entre pas. (b) Le Domain Symbolique peut tester l'emplacement légal et la compatibilité logique; Les individus peuvent créer la vérité privée mais pas la vérité publique. Cette limite n'est pas un compromis technique, mais une nécessité pour le système VE.

### 8.2 Stockage structuré des entités ancrées

Le dépôt de vérité est l'ancrage d'enregistrements, pas une proposition ou une entrée de connaissances. l'ancrage d'un enregistrement décrit l'état d'une entité ou d'un groupe de relations sous une frontière donnée. Il ne répond pas à « est que correct » mais simplement à « dans quelles conditions cette entité a été dépassée et est toujours en existence ».

Les dossiers d ' ancrage de chaque entité contiennent les champs suivants : EID (identificateur unique mondial pour la recherche de nœuds croisés et l ' utilisation rétrospective), nom (signifiant légitime dans le domaine symbolique), définition (état d ' ancrage de l ' entité et résumé du chemin d ' essai), domaine (domaine d ' entité/domaine symbolique), timestamp tridollar (temps d ' existence, temps d ' observation, temps de détermination), état d ' existence (existence/non-existence/hors du canal éducatif), source (identification du noeud de génération d ' enregistrements ou du chemin d ' inspection), numéro de version (intemporisation pour suivre l ' historique des décisions de l ' entité).

La structure de la relation avec les enregistrements d'ancrage est légèrement différente. Il ne fait pas référence à une seule entité, mais plutôt à un groupe d'entités et à leur structure de relation. Par exemple, la vie n'existe pas sur Mars.La vie n'est pas stockée dans un seul texte, mais se décompose en trois éléments d'information : l'entité A (Mars), l'entité B (vie), le type de relation (inclusion spatiale), l'état de relation (inexistant). Un résumé du cheminement de l'examen sur lequel se fonde la relation doit être joint au dossier pour que les évaluateurs subséquents soient rétroactifs.

Il y a quatre façons de récupérer les enregistrements d'ancrage : par nom (en localisant l'entité signaturefier dans le domaine Symbolic), par timestamp (pour localiser un enregistrement à un moment déterminé de l'existence ou de la détermination), par domaine (pour filtrer les enregistrements du domaine Entité ou du domaine Symbolic) et par numéro de version (pour retracer l'historique de la détermination d'une version particulière). Quatre méthodes de recherche peuvent être utilisées en combinaison. Par exemple, l'examinateur peut en même temps définir le nom et l'horodatage en cherchant -Un enregistrement de la présence d'Einstein en 1955.

Ce principe se reflète dans le stockage structuré de : ** Il n'y a qu'un seul index pour l'ancrage des enregistrements d'une même entité, mais il peut correspondre à des propositions illimitées. ** Les trois propositions « Einstein existe », « Einstein est né en Allemagne » et partagent le même nœud d'entité (Einstein) dans la vérité, ne nécessitent pas d'entrées de stockage distinctes pour chacune. Le résultat de la proposition est créé à titre provisoire au moment de la détermination et n'exige pas une présence permanente dans la vérité.

Cette conception relie toujours la taille de la vérité au nombre d'entités identifiables, plutôt qu'au nombre de combinaisons de langues. Le langage peut générer de nouvelles propositions indéfiniment, mais l'entité qui peut être ancrage est limitée dans n'importe quelle fenêtre à tout moment. Extension transitoire, construite sur cette limite.

### 8.3 Contrôle des versions et enregistrements historiques

La mise à jour de la vérité n'est pas "couvrir" mais "ajouter".

Lorsque l ' enregistrement d ' ancrage est de nouveau vérifié, la nouvelle décision ne remplace pas l ' ancien enregistrement mais s ' ajoute à l ' historique de détermination de l ' entité en tant que rubrique distincte. Chaque enregistrement supplémentaire porte un numéro de version clair et une marque de temps. Les numéros de version sont incrémentiels : les nouveaux numéros de version sont égaux aux anciens numéros de version plus un. Cela garantit que chaque dossier décisionnel est marqué de façon unique, indexé séparément et rétroactif.

L'ancienne version ne sera pas supprimée ou cachée en raison de l'ajout d'une nouvelle version. Ils restent dans la vérité dans l'histoire de l'entité de la détermination. Lorsque le système est demandé de demander à l'entité l'état véritable de la valeur à n.S., il peut directement localiser l'ancienne version correspondante et renvoyer le résultat. L'histoire est ainsi présentée comme une chaîne rétroactive de l'arbitrage, plutôt qu'un instantané qui ne conserve que son statut actuel.

Pourquoi la version historique doit-elle être conservée ? Parce que la vérité n'est pas une décision ponctuelle, mais une voie qui peut être revue. Si une entité est déterminée à exister dans T1 et n'existe pas dans T2, le système doit conserver deux documents en même temps, plutôt que de couvrir la première. L'examinateur doit être en mesure de déterminer si l'entité elle-même a changé, si le chemin d'essai a été erroné ou si la règle a été mise à jour. Sans une version historique, ces différences ne peuvent être distinguées.

Les règles de marquage pour la version historique sont les suivantes: chaque ancienne version est marquée par < < détermination de l ' historique > > et la version valide actuelle par < < détermination actuelle > > . La requête par défaut ne renvoie que la détermination actuelle, mais tout examinateur peut accéder à l'enregistrement de décision historique par un numéro de version ou une marque de temps spécifié. Les dossiers de détermination historique ne sont pas utilisés comme base pour la chaîne actuelle de raisonnement, mais ils sont conservés comme preuve traçable pour dériver la valeur de vérité.

La relation entre le contrôle de la version et l'horodatage tridollar est que le moment d'existence et d'observation appartient à l'entité elle-même et ne change pas avec le numéro de la version; le moment de détermination entre dans chaque décision et augmente avec le numéro de la version. La même entité a été reconnue coupable d'existence dans T1, à nouveau annoncée pour exister dans T3, et les deux T1 et T3 étaient temps pour la détermination, alors que la fenêtre de présence pourrait rester inchangée. Les numéros de version enregistrent le nombre d'actions déterminantes, et non le nombre de changements dans l'état physique. Que les changements d'état physique soient ou non déterminés par les résultats d'un test de présence et non par la décision sur la version.

Enfin, les commandes de version doivent fonctionner en tandem avec des mécanismes automatiques d'expiration. Chaque dossier de décision est saisi avec une fenêtre de validité prédéfinie. La longueur de la fenêtre est déterminée par le domaine de l ' entité et son degré de dynamique. Lorsque le dossier dépasse sa validité, le système ne le supprime pas mais dégrade son statut de la détermination actuelle à la détermination historique. Les enregistrements dégradés sont encore récupérables et traçables, mais les résultats ne sont plus utilisés comme références par défaut pour les déterminations actuelles. Ce mécanisme permet de s'assurer que le véritable dépôt n'affecte pas l'efficacité de la détermination actuelle en raison de l'accumulation d'anciens dossiers, et que l'historique ne se perd pas par le temps.

### 8.4 Ouverture et protection contre la fermeture

La légitimité de la vérité ne découle pas du nombre d'enregistrements qu'elle a stockés, ni du nombre de nœuds qu'elle utilise, mais de la question de savoir si elle permet à tout sujet indépendant d'examiner, miroirs et fourchettes. Une vérité vraie qui ne peut être revue, aussi précise soit-elle, a été transformée en un nouveau centre d'autorité. Par conséquent, l'ouverture n'est pas une fonction supplémentaire de la vérité mais une condition nécessaire au maintien de sa propre légitimité.

Quatre critères d'ouverture. Premièrement, l'accès n'est pas autorisé : les permissions de lecture pour le dépôt de vérité n'existent pas sur la liste blanche. Tout sujet indépendant peut rechercher des enregistrements d'ancrage, vérifier les chemins et l'historique des versions. Deuxièmement, téléchargeable, miroirable, copiable: la survie de la vérité ne dépend pas d'un seul noeud, et tout nœud peut contenir des copies complètes ou partielles du miroir. Troisièmement, les formats de données ouverts: Les formats de stockage doivent être ouverts, déchiffrables, transférables entre les plateformes et ne pas dépendre d'un système propriétaire. Quatrièmement, la vérification ouverte : chaque mise à jour doit être accompagnée d'un chemin de test qui permet aux tiers de reproduire indépendamment les résultats le long du même chemin et de confirmer leur cohérence.

L'objectif du mécanisme de verrouillage est d'empêcher que la vérité ne soit refermée dans le cadre d'une opération à long terme. Un système, même s'il était initialement ouvert, peut être fermé pour les raisons suivantes: le droit de définir est concentré sur quelques nœuds, le chemin d'essai n'est pas transparent, les états indéterminés sont éliminés de force et le raisonnement circulaire est considéré comme légitime. Pour éviter ces quatre serrures, la vérité doit construire les quatre lignes de défense suivantes.

Premièrement, la définition est séparée de l'essai. La définition d'une entité (ce qu'elle est) et son critère (qu'elle existe ou non encore) doivent être mis en œuvre à différents stades de la détermination. Une fois écrite, la définition ne peut servir de base pour passer les épreuves en même temps. Le test doit toujours revenir à la position légitime du domaine Entité des phénomènes ou Domaine Symbolique, plutôt qu'à la définition elle-même.

Deuxièmement, l'intestation théorique a dû avoir une chance de phénomène. Toute entrée dans la vérité véritable de sa nature doit s'accompagner d'un examen ouvert des phénomènes. Entité théorique sans chalain des phénomènes ne peut rester dans le domaine Symbolique et ne peut entrer dans le canal public d'arbitrage de la vérité. Cette règle empêche l'imitation tectonique du fait du domaine Entité par le domaine Symbolic.

Troisièmement, l'audit anti-cercure. Toute chaîne de dépendance doit être traçable à au moins une ancre externe. Complètement fermée, pas de boucle externe dépendante de l'achor, pas permis d'entrer dans la vérité. Cette règle a été définie dans le chapitre 4, l'axiome anticirculaire, et est à nouveau appliquée ici comme condition d'accès au réservoir.

Quatrièmement, le statut indéterminé est valablement conservé. Lorsqu'une proposition ne peut pas compléter l'ancrage ou qu'elle existe dans les conditions actuelles, son état doit être marqué «indéterminé» et figurer légalement dans le registre des peines. L'indéterminé n'est pas une anomalie qui doit être éliminée, mais un véritable record d'honnêteté à ses propres frontières. Il est interdit de classer obligatoirement l'indéterminé comme réel ou faux, ce qui est la ligne de fond de la vérité empêchant le verrouillage lui-même.

### 8.5 Nœuds distribués et consensus sans autorité centrale

La structure de distribution du véritable dépôt n'exige pas que chaque noeud ait une copie complète. Un nœud ne peut stocker que la gamme d'entités avec lesquelles il est concerné, sur la base de sa propre application. Les noeuds médicaux ne nécessitent que des dossiers médicaux pertinents et les nœuds astronomiques n'exigent que des dossiers liés à l'astrophysique. Le mode de connexion entre nœuds ne dépend pas d'un catalogue centralisé de métadonnées ni d'une confiance antérieure dans un enregistrement.

Le nœud auto-accueillant est l'unité de base de la récupération de vérité distribuée. Toute personne ou organisation peut exploiter un nœud auto-détenu. Il n'a pas besoin de porter une copie complète, mais il ne remplit que trois conditions : l'accès au processus de décision de base du VE; la capacité de recevoir des propositions externes et d'effectuer des tests de recherche et de présence d'ancrage; et la capacité de retourner le rapport complet de divulgation de la vérité. Les nœuds d'auto-garde ne sont pas des autorités, mais des canaux. Il ne s'agit pas de reproduire des ensembles de données, mais de fournir un portail d'essai indépendant qui ne dépend pas de l'autorité centrale.

Lorsque les conclusions diffèrent d'un nœud à l'autre, VE n'exige pas qu'ils soient associés au consensus et ne désigne pas une partie en particulier comme une version d'autorité du consensus. Lorsque le nœud A et le noeud B sont incompatibles avec le statut de détermination de la même entité, chaque partie doit tenir son propre dossier de détermination, mais doit rendre public le cheminement et le fondement de l'examen de ce dossier. Si un tiers souhaite confirmer la véritable situation de l ' entité, il n ' a pas besoin de faire confiance à l ' une ou l ' autre d ' entre elles, mais il réexécute simplement une décision indépendante sur la voie des essais ouverts des deux parties, afin de déterminer quelle partie est plus proche de l ' état actuel du domaine de l ' Entité.

La règle pour la marque de différence est que l'état de différence est indépendant du statut de valeur de vérité. Une détermination peut avoir un statut de vérité différent à plusieurs nœuds, mais les marques de différence ne sont responsables que de l'enregistrement de telles incohérences et ne déterminent pas quelle partie est authentique. Les différences sont marquées par des notes de temps qui permettent aux évaluateurs subséquents de tracer quand la différence a été découverte pour la première fois dans une fenêtre. Lorsque la couche de certification continue complète une nouvelle détermination, l'ancienne marque d'écart ne sera pas supprimée, mais sera marquée comme « traitée ».

Un consensus non autorisé ne fonctionne pas d'une manière qui , tous ont le même record , mais plutôt d'une façon qui , tous peuvent tracer l'autre , . Le consensus n'est pas une version uniforme obtenue par consultation, mais plutôt un état qui peut faire l'objet d'un examen indépendant par un tiers. Lorsqu'un document a été certifié non valide par un examen ultérieur, la partie examinateur est seule responsable de l'enregistrement de ses conclusions et de leur notation comme étant valide actuellement. L'ancien disque reste dans le nœud, mais son numéro de version et sa marque temporelle ne sont plus cités comme valeur de vérité actuelle.

Cette conception permet à la vérité de conserver la traçabilité dans une structure distribuée tout en évitant les goulets d'étranglement de performance causés par la synchronisation forcée. Il n'y a pas une seule horloge primaire entre les nœuds et aucun mécanisme de synchronisation mondiale. Les nœuds exportent des enregistrements de décision indépendants au cours de leurs cycles respectifs et les alignent sur différentes étapes à travers le mécanisme de contrôle de version du dépôt Sud. Tout noeud peut, en toute indépendance, compléter une décision sans s'appuyer sur une autorité externe et rendre le processus public d'une manière vérifiable. La détermination de l'ouverture en soi est la base du consensus.

## 9. Evolution et auto-étalonnage du référentiel de vérité

### 9.1 Estimation de la taille du dépôt de vérité

La taille du véritable dépôt n'est pas déterminée par une combinaison illimitée de propositions, mais par un nombre limité d'entités qui peuvent être mises de côté. C'est une condition que la vérité reste gérable.

Le vrai dépôt ne stocke pas le titre, ni l ' expression < < fait > > . Il stocke les enregistrements d'ancrage de l'entité : chaque entité a un statut d'ancrage, un chemin de test et un numéro de version sous une marque de temps et une limite données. Une entité peut répondre à d'innombrables propositions, mais un seul indice est enregistré dans l'enregistrement de la vérité d'une entité. Cette différence augmente la taille du véritable dépôt non pas par le nombre de combinaisons de langues, mais seulement par le nombre d'entités qui peuvent être testées.

Les entités qui peuvent être visitées par ancrage couvrent généralement les zones suivantes. Entité physique de base : objets, espèces, éléments chimiques, objets géographiques, etc., allant de dizaines de millions à des centaines de milliards. L'existence structurelle de la théorie scientifique, le nombre de symboles dans le droit, les institutions et la culture vont de millions à des dizaines de millions. Les enregistrements dynamiques d'événements : Guerre, élections, catastrophes naturelles, cycles économiques, etc., continuent de croître au fil du temps, mais après expiration, ils se dégradent automatiquement en décisions historiques et n'occupent pas d'espace de stockage actif pendant de longues périodes. L'estimation combinée est que le nombre total de dossiers actifs couvrant les principaux domaines du savoir humain se situe entre des centaines de millions et des milliards.

Chaque enregistrement d'ancrage porte les champs suivants : identifiant unique de l'entité, nom de l'entité, domaine auquel il appartient, marque de temps d'ancrage, numéro de version, résumé du chemin d'inspection, identification de source et balise de confiance. Chaque enregistrement (y compris les métadonnées) contient de l'espace de stockage autour de KB. Un milliard d'enregistrements estiment la quantité totale stockée à environ des centaines de BGB vers la tuberculose. Ce niveau de volume est sous contrôle dans la structure de stockage distribuée actuelle.

La structure de distribution du véritable dépôt n'exige pas que chaque noeud ait une copie complète. Un noeud peut sélectionner la gamme d'entités qui stockent ses intérêts sur la base de son application. Le mécanisme automatisé expiré de la couche de certification continue supprime régulièrement les anciens enregistrements des index actifs, en maintenant des charges de recherche quotidiennes à un niveau qui peut être maintenu. La taille du dépôt réel est à peu près équivalente à une archive physique structurée, réversible et multi-versions. Son niveau de données est à la portée d'un système de stockage distribué, et son contenu ne contient pas de textes narratifs, mais seulement des enregistrements d'ancrage physique et des pistes de test qui lui permettent d'être géré d'une manière distribuée sur une échelle.

### 9.2 L'efficacité des tests et l'architecture à trois niveaux

Le processus de détermination de la vérité est théoriquement complet, mais une contradiction doit être résolue dans les applications à grande échelle: si chaque requête effectue la recherche d'ancrage complète et les tests existentiels, la vitesse de réponse ne répond pas aux besoins en temps réel; si s'appuyant uniquement sur des caches, les enregistrements sont progressivement déconnectés du domaine Entité. VE utilise une structure à trois niveaux pour résoudre cette contradiction : couche cache haute fréquence, couche de certification en profondeur et couche de certification continue.

Les caches HF sont la couche de réponse externe la plus responsable. Il ne produit pas de nouvelles constatations, mais répète seulement les dossiers des décisions achevées et non expirées de la couche de certification de profondeur. La recherche ne nécessite qu'un seul indice et une seule confirmation de validité, avec une vitesse de réponse à millisecondes. Les dossiers Cache contiennent des métadonnées complètes : entité d'ancrage, domaine décisionnel, marque de temps tricanale, sommaire du chemin de vérification, marque de confiance. La validité de l'enregistrement cache dépend de trois conditions: que l'enregistrement est toujours en vigueur; que l'entité active est considérée comme disponible pour le moment; et que le numéro de version correspond à la version la plus récente de l'entité dans la vérité. Si l'une ou l'autre condition n'est pas remplie, l'enregistrement du cache s'éteint immédiatement et le système se déplace vers la couche de certification de profondeur.

Exécuter un processus de détermination complète pour la couche de certification de profondeur : pré-vérification de l'anti-cercure, entrée adjective, affirmations de décomposition, ancrage, détermination de l'existence, sortie des rapports de valeur de vérité. Elle ne s'appuie pas sur des résultats pré-stockés. Il s'agit d'une requête directe sur l'état actuel du domaine Entité. Les résultats de sortie portent des métadonnées complètes, écrivent la vérité et retournent à la couche de cache haute fréquence. La couche de validation de profondeur est l'assurance pour déterminer la précision et le cycle d'exécution est aux niveaux de seconde ou minute.

La couche de certification continue est la seule qui fonctionne de façon proactive sans s'appuyer sur des requêtes externes. Il est déclenché par une fenêtre de validité préétablie ou un signal de changement pour le domaine Entité, et fournit un examen périodique des enregistrements déjà dans le dossier de vérité. Lorsque les résultats de l'examen sont conformes aux anciens dossiers, le système ne met à jour que la période d'examen et la période de validité; lorsqu'il est incohérent, le système ne couvre pas les anciens dossiers mais ajoute une nouvelle version, qui est marquée comme historique. Le cycle d'examen de la couche de certification continue se situe au niveau de la graduation ou du périmètre et sert de mécanisme de maintenance pour la fiabilité à long terme du système.

Il n'y a pas d'horloge primaire unifiée entre les trois couches et il n'y a pas de synchronisation obligatoire. La couche Cache repose sur la sortie de la couche de certification Profondeur, qui est mise à jour par la couche de certification continue, et les résultats de la couche de certification continue sont retracés par le mécanisme de contrôle de la libération de vérité. La logique de transition est la suivante : Cacheline et retour valide directement; autrement, transfert au niveau de certification de profondeur; et un plan d'examen pour les documents entrés dans le niveau de certification continue. Chacun des trois niveaux exportera un dossier de décision indépendant au cours de son cycle d'exécution, en l'alignant sur le temps marqué par un numéro de version pour assurer à la fois la réponse de ms et la continuité à long terme.

### 9.3 Corriger les limites de l'arbitrage

Le processus de détermination du VE a complété un ensemble de définitions de l'axiome et des règles au moment de la publication, mais cet ensemble de définitions n'est pas toujours constant. À long terme, le système peut être confronté à une situation qui n'est pas prévue au moment de la construction théorique: un nouveau type d'entité ne peut pas être classé par les limites existantes; une vieille logique de décision révèle des fissures découvertes dans les essais sur le temps; ou un nouveau schéma d'information rend les anciennes voies de détermination inapplicables. Ce ne sont pas des défaillances de VE, mais les conditions frontalières auxquelles VE doit faire face à temps.

Il existe trois types de déclencheurs pour l'exposition aux limites. Déversements frontaliers de type entité : La nouvelle entité a été introduite, mais ses attributs ne pouvaient être classés dans le cadre des limites existantes ou couverts par le processus de détermination existant. Ces déversements comprennent deux sous-types :

Fragmentation d'entités discrètes : L'entité peut être séparée, mais le sous-ensemble existant de Li ne couvre pas ses propriétés.

Les entités du processus se déversent : L'entité est intrinsèquement indivisible et perd son mode d'existence. Le traitement de ces entités nécessite l'introduction d'un procédé de mapper.

Conflit de détermination dans le temps : Différences entre les constatations des différentes fenêtres temporelles d'une même entité qui ne peuvent être interprétées par le contrôle de la version et qui ne peuvent pas être attribuées au changement réel du domaine Entité. L'ancien chemin de détermination est invalidé à plusieurs reprises : une logique de décision a été marquée dans plusieurs revues comme « non conforme à l'état actuel du domaine Entité », mais ne peut être expliquée par des changements dans le domaine Entité.

Lorsque l'exposition aux limites est détectée, VE ne fait pas de correctifs ou ne repousse pas. Il est entré dans le processus de modification de la frontière et est mis en oeuvre en quatre phases. Diagnostic: Identification des points spécifiques qui conduisent à l'exposition aux limites, marqués par l'étalonnage des besoins, auquel point la procédure de détermination n'est pas modifiée et seules les conditions de l'exposition aux limites sont enregistrées et le moment où elle se produit. La génération de la proposition d'amendement : la couche de certification continue génère une proposition d'amendement aux limites basée sur le diagnostic, contenant des recommandations pour des ajustements partiels aux règles de détermination de la peine existantes, qui se limitent aux points d'exposition et aux zones directement associées à eux et sont la non-prolifération dans son intégralité. Version version et fenêtre de révision : La logique de décision révisée est publiée sous forme de nouvelle version, mais ne remplacera pas immédiatement l'ancienne version. Le système conserve à la fois les anciennes et les nouvelles versions, ce qui permet de suivre ou de faire pivoter les nœuds. La fenêtre d'examen permet à d'autres nœuds de vérifier l'effet des modifications avant leur adoption officielle. L'ancienne version a été rétrogradée : après un cycle complet de révision, si la nouvelle version est exécutée sans aucune déviation structurelle, le système qualifie l'ancienne version d'historique et dirige les requêtes pour se référer d'abord à la nouvelle version. L'ancienne version est toujours conservée dans la vérité, mais ne sert pas de référence par défaut pour la détermination actuelle.

Il y a une limite claire à la modification des limites : elle n'implique pas de changements dans le système d'axiome. Le système d'axiome est la définition inférieure pour VE et n'est pas ajusté par des modifications aux limites. Les modifications des limites servent uniquement à déterminer le déroulement spécifique de l'application des règles, comme par exemple comment une certaine catégorie d'entités doit se rapporter à : Que l'ordre de détermination entre certains domaines puisse être modifié ou non. L'examen périodique est la préservation volontaire du VE, et l'autorévision à la frontière est une évolution adaptative du VE. L'examen permet de s'assurer que les documents ne sont pas obsolètes et que la révision garantit que la logique de décision n'est pas rigide. Ensemble, ils constituent la capacité d'autocorrection de VE pour maintenir sa fiabilité au fil du temps.

### 9.4 Les marqueurs temporels comme structure pour le changement

La fonction initiale des balises de temps dans VE est de verrouiller la fenêtre de vérité : heure d'existence, heure d'observation, période de tri-décoration, en veillant à ce que chaque enregistrement de décision puisse être tracé, examiné et mis à jour. Mais quand le VE continue à courir au fil du temps et subit une révision de la version, la fonction time tag s'étend - il enregistre non seulement le moment où la détermination a eu lieu, mais aussi la version du VE sur laquelle la détermination a été basée.

Une nouvelle version est publiée pour chaque modification des limites, pour chaque ajustement partiel de la logique de décision. Chaque version porte une marque de temps. Lorsqu'un examinateur examine un ancien dossier de décision, trois éléments doivent être confirmés par sa note de temps : sous quelle version la détermination a été faite; si la version était valide à ce moment-là; et si elle a été modifiée ou remplacée depuis.

Cela signifie que la marque de temps a deux couches de fonctionnalité dans le VE. Le premier niveau est l'horodatage de détermination: un enregistrement de la fenêtre de temps à compléter. Le deuxième niveau est l'horodatage de la version : enregistrer à quel moment le système de règles sur lequel repose la détermination est actuellement valide. Les deux couches d'horodatage constituent ensemble une chaîne d'évolution traçable : du procès-verbal, on peut le remonter à la version sur laquelle il est basé, jusqu'à l'époque où la version a été publiée et à l'ancienne version avant cela.

Les balises temporelles n'enregistrent pas VE « what » et VE « comment elle évolue dans le temps ». Chaque détermination, chaque modification et chaque redessin de la limite sont consignés dans l'ordre chronologique sur une ligne de temps rétroactive. Les évaluateurs peuvent revenir à tout moment pour voir comment fonctionnent les règles de l'EV et comment elles évoluent dans sa version actuelle. Cela permet non seulement à la VE de s'acquitter de son mandat en une seule décision, mais aussi d'identifier et de corriger en permanence les écarts qui peuvent survenir dans des conditions différentes au fil du temps, et chaque amendement peut être réexaminé, rétrogradé ou remplacé.

## 10. L’hypergraphe de vérité

### 10.1 Pourquoi le dépôt de vérité est insuffisant

La vérité résout la mémoire du processus de détermination de l'EV : elle stocke les dossiers de l'entité, en faisant des déterminations n'ont pas besoin de partir de zéro. Mais ses fonctions ont des limites claires. Il enregistre seulement « ce qui a été montré », et il n'enregistre pas « ce qui a été cartographié ». Il ne stocke que les entités et les relations, ne stocke pas le sous-ensemble des règles Li, hyperedge et génération. Il peut répondre à la vie sur Mars, mais il ne peut pas répondre comment le concept de vie sur Mars a été généré à partir de Wu-Li se déplaçant.

La vérité reste passive, pas moteur actif. Il peut stocker les résultats et ne génère pas de nouvelles cartes. Il peut vérifier qu'il y a déjà de l'anachronisme, pas depuis qu'il a eu lieu. Il peut s'occuper du dualisme et non de la pluralité. Il n'a pas de méta-mappeur, aucun sous-ensemble de Li, aucune structure hyperedge, aucun mécanisme d'auto-émergence. La vérité soutient donc le programme de détermination du VE, mais elle ne soutient pas un modèle mondial d'un corps intelligent. Une AI qui n'a que le dépôt de la vérité sera capable de déterminer le vrai ou faux d'un sujet isolé, ne peut pas comprendre la relation structurelle entre les propositions, ne peut pas s'engager dans un raisonnement transversal dans une nouvelle situation et ne peut pas générer une nouvelle Li validée à partir d'une Li connue validée.

La vérité est que la prochaine structure proposée pour résoudre ces problèmes est basée sur la vérité. Au lieu de remplacer la vérité, elle crée des couches de cartographie sur la vérité : cartographie de la matière et de la logique, sous-ensemble de Li, connexion hyperedge, génération de méta-mappper, évolution de l'auto-émergence. La réponse de la vérité est « ce qui existe », et la réponse de la vérité est « ce qui cartographie quoi » et « ce qui grandit pourquoi ».

### 10.2 Comment le dépôt se rapporte à l'hypergraphe de vérité

Le dépôt de vérité et l'hypergraphe de vérité ne sont pas des couches parallèles, mais deux dans l'ordre. La vérité résout ce qui est réel, la vérité résout « comment entre les choses réelles ». Initier une fausse prémisse et une fausse relation ne peut produire qu'une fausse valeur ou faire une création de domaine symbolique.

Cet ordre n'est pas un choix de projet, mais une nécessité logique. Il faut commencer par l'entité qui l'a déjà traversé. Si une condition n'est pas remplie, elle ne sera pas admissible à entrer dans la chaîne. Si une structure de relation n'a pas encore passé l'anti-cercure pré-vérification, elle ne peut pas être utilisée pour connecter deux nœuds. L'hypergraphe de vérité ne crée pas une carte dans un vide. Il crée un lien structurel entre les nœuds basé sur la confirmation de vérité de l'ancrage.

Cela signifie que chaque noeud de l'hypergraphe de vérité et chaque hyperedge doit porter un chemin d'ancrage traçable. Ce chemin indique les enregistrements physiques de la vérité. Si l'un des deux nœuds connectés par hyperedge n'est pas fini d'ancrer, cette hyperedge ne peut entrer dans la chaîne principale du raisonnement. Il ne peut être marqué que comme "à déterminer" et ne peut s'activer qu'après l'achèvement de l'ancrage.

Cet ordre explique également pourquoi l'hypergraphe de vérité ne peut pas remplacer la vérité. Si seulement l'hypergraphe et aucune vérité ne reviennent, les nœuds dans les spectres seront suspendus : ils ont des connexions structurales mais aucun attachement physique. Cette structure semble complète et, en fait, ne peut être distinguée du domaine symbolique. Il peut communiquer à l'intérieur du système de symboles, mais il ne peut pas répondre si cette carte pointe vers une entité réelle.

Inversement, si seule la vérité est vraie et qu'il n'y a pas d'hypergraphe de vérité, le système ne peut que déterminer si une proposition isolée est réelle ou fausse et ne peut comprendre la relation structurelle entre elle. Il sait qu'il y a une différence entre l'existence de Mars et l'existence de la vie, mais il ne sait pas dans quelles conditions la structure cartographique de la vie sur Mars est légale. Ainsi la vérité fournit des fondations d'ancrage, et l'hypergraphe de vérité construit des structures de cartographie sur eux. ancrer prédate la carte, selon l'ancrage.

### 10.3 L'hypergraphie de la vérité dans une phrase

Vrai hypergraphe est une structure de carte de croissance basée sur "Wu-Li making" et connecté à hyperedge, avec méta-mapper comme règle pour la génération et lié par le sens de vérité.

Ce n'est pas ce qu'il garde dans la base de données. Il indique à l'IA pourquoi "ce qui peut mapper" "dans quelles conditions il est valide" "lorsque la cartographie échouera".

Cette phrase comporte cinq éléments essentiels, dont l'un n'est pas nécessaire. Wu-LiMapping est racine: sans distinction entre les choses et la raison, aucun nœud ne peut être connecté à la carte. Hyperedge est connecté : sans connecteurs N-Metal, les spectres sont réduits à une pile de relations binaires. Meta-mapper est la règle de création: sans 1 , attenant, classe, horodatage, ananti-circulaire, aucun nouveau noeud ne peut être introduit à partir de nœuds existants. L'ordre de vérité est contraignant : sans ancrer, la carte dégénère en un jeu auto-conformisant pour le domaine Symbolique. La capacité de croissance est le but : la cartographie n'est pas une structure statique construite en une seule fois, mais un système dynamique qui évolue au fil du temps à partir des règles sur les semences.

Ces cinq définitions communes définissent la nature de l'hypergraphe de vérité comme distinct des cartes de connaissances, des bases de données et des systèmes logiques. Le spectrographe du savoir stocke des groupes à trois bits, mais il n'a pas de contrôle d'ancrage, aucune anticircilité, aucun sous-ensemble de nids Li, aucun méta-mapper. La base de données stocke les données, mais elle ne gère pas les relations de mapping, ne fait pas la distinction entre les objets et la logique, ne transporte pas l'horodatage tridollar. Le système logique s'occupe de la validité de l'extrapolation, mais il ne teste pas les conditions préalables. L'hypergraphe véritable ne remplace aucune d'entre elles, mais leur ajoute deux choses : la retenue de la vérité et l'auto-croissance des structures cartographiques.

## 11. Fondements ontologiques

### 11.1 Wu

L'objet, c'est la somme de la physicité.

Le soleil est l'objet. Les pommes sont des objets. Une table est un objet. Une forêt est un objet. La Terre est une chose. Les champs de gravité sont des objets. L'activité nerveuse est un objet. Le corps de l'observateur aussi.

L'entité physique ne dépend pas de l'observateur et existe. Il n'est pas nécessaire de les nommer en termes de langue, de symboles et d'interprétations théoriques. Ils préviennent tout. Une pierre est encore une pierre quand personne ne la voit.

Mais voici un problème qui doit être clairement distingué: l'existence des choses n'est pas la même chose que la proposition de l'existence des choses.

L'existence de l'objet est un fait introspectif. Elle ne s'appuie sur aucune procédure d'arbitrage.

La proposition de l'existence des choses est une affirmation intellectuelle. Il doit passer l'épreuve d'ancrage avant de pouvoir être jugé vrai.

Quand vous dites "les apples existent", vous ne présentez pas un fait ontologique. Vous faites une affirmation intellectuelle. Cette affirmation doit être faite à travers une chaîne de phénomènes : vous pouvez la voir, la toucher, la mesurer. Si l'ancrage n'est pas possible, même si la pomme elle-même existe, la proposition "Les pommes existent" ne peut être indéterminée que dans VE.

L'objet lui-même n'a pas besoin d'ancrage. Mais toute proposition sur les choses a besoin d'être ancrée.

C'est la première couche de structure : c'est un corps entier, qui ne dépend pas de l'observateur. Mais le sujet de l'objet doit être examiné.

Structure de la deuxième couche : L'observateur lui-même est aussi un objet.

L'observateur n'est pas un étranger. L'observateur est un nœud spécial pour l'attitude physique. Il a le corps, le système sensoriel et nerveux. Il utilise des objets (corps, outils, instruments) pour les observations. Après sa mort, c'était encore une chose, mais plus un objet qui pouvait être observé.

Il n'y a donc pas de simple spectateur. Toutes les observations sont des observations.

La troisième couche de structure : l'entité théorique n'est pas un objet.

Une carte observée de la nature de l'environnement. La gravité est la raison pour laquelle les pommes tombent. La cause et l'effet sont dérivés de la séquence des événements. Les fruits sont tirés de pommes, de bananes et de fraises. Ils dépendent de leur entité physique pour exister. Sans physique, il n'y a pas d'entité physique.

C'est naturel, ce n'est pas naturel. L'objet ne contient que de l'intité PHYsical.

Et quand on a affaire à ça, c'est préréglé. Les raisons ne peuvent pas exister indépendamment de l'objet. Rien, juste des symboles vides.

C'est l'emplacement complet de l'objet : c'est la somme de la physicité, elle précède tout, elle ne dépend pas de l'observateur, mais l'observateur lui-même en fait partie. Les choses existent, pas besoin d'ancrer. Mais toute proposition sur les choses a besoin d'être ancrée.

### 11.2 Li, la totalité des entités théoriques

Li est la totalité des entités théoriques.

Les entités théoriques diffèrent des entités physiques. La gravitation universelle, la causalité, les fruits en tant que catégorie et l'appartenance sont des exemples. Ce sont des propriétés, des relations, des catégories, des cartes, des règles et des structures. Les observateurs les retirent des entités physiques, les nomment avec des symboles et les organisent en sous-ensembles de Li.

Li dépend de Wu. Elle ne peut pas provenir de rien.

Sans la chute des pommes, il n'y aurait pas de Li validé de gravitation universelle. Sans les exemples physiques de fruits, il n'y aurait pas de sous-ensemble correspondant qui englobe tous les fruits. Sans séquences d'événements, il n'y aurait pas de lien de causalité. L'existence d'entités théoriques présuppose des entités physiques. En l'absence de Wu, Li serait constitué de symboles sans achat sur le monde.

Nous devons distinguer Li validée des constructions purement symboliques.

Validated Li est une cartographie tirée d'entités physiques par l'observation, avec un chemin traçable de retour à une chaîne de phénomènes. La gravitation universelle est ancrée dans la chute des pommes, les orbites planétaires et la flexion de la lumière. La catégorie des fruits est ancrée dans des entités observables telles que les pommes, les bananes et les fraises. La théorie évolutionnaire est ancrée dans l'enregistrement fossile, les séquences géniques et la distribution des espèces.

Les constructions purement symboliques manquent d'une telle ancre. La licorne manque d'une chaîne de phénomènes physiques. Hamlet a une autonomie dans le domaine Symbolique. Le ciel ne peut pas être ancré dans le domaine de l'entité. Aucun d'entre eux ne peut être qualifié de Li validé.

L'état distinctif est une ancre traçable dans une chaîne de phénomènes. Donner un nom à quelque chose à lui seul ne peut pas le fournir.

Comment un observateur abstraction Li?

Un observateur identifie une chaîne de phénomènes impliquant des entités physiques. Grâce à un système symbolique comme le langage, les mathématiques ou la logique, l'observateur saisit le modèle et nomme une entité théorique. L'observateur le teste alors par rapport aux phénomènes originaux. L'ancrage réussi le qualifie de Li validé. L'ancrage échoué laisse une construction purement symbolique.

Considérez la gravitation universelle. Les entités physiques sont les pommes, les planètes et les rayons lumineux. Les phénomènes comprennent la chute des pommes, les orbites planétaires et la flexion de la lumière. L'observateur utilise le symbole "gravitation universelle" pour capturer ces phénomènes et les ancrer. L'ancrage réussi établit Li validé.

Considérez l'allégation selon laquelle un ange porte une pomme à terre. La pomme est une entité physique et sa chute est observable. Un observateur invoque un ange pour expliquer la chute, mais ne peut établir un chemin publiquement testable de l'ange à cet événement. L'ange reste une construction purement symbolique.

Dans son sens large Li englobe Li validé et des constructions purement symboliques. Seul Li validé entre dans la chaîne principale d'inférence du dépôt de vérité et l'hypergraphe de vérité. Les constructions purement symboliques peuvent être conservées dans une base de données externe en tant qu'enregistrement de symboles. Ils n'entrent pas l'hypergraphe en tant que nœuds validés ou servent de motifs pour les jugements du domaine de l'entité.

VE distingue le cadre sous-jacent de son architecture d'ingénierie. Dans le cadre des quatre domaines, une proposition peut être vraie dans les domaines Symbolique et Observationnel et fausse ou indéterminée dans le domaine Entité. Chacun des trois arrêts est séparé. L'architecture d'ingénierie utilise des enregistrements d'ancrage entity et Symbolic et n'admet que Li validé à sa principale chaîne d'inférence. Une construction purement symbolique peut être vraie dans le domaine Symbolique sans entrer dans cette chaîne.

Quand nous parlons de Li, nous présupposons déjà Wu. Li est l'expression symbolique de Wu. Les observateurs le capturent dans des symboles et le testent par ancrage. Sans Wu, les symboles n'ont pas d'achat sur le monde. Sans ancrer, ils restent purement symboliques.

En résumé, Li comprend les entités théoriques que les observateurs abstractionnent de Wu. Cela dépend de Wu et comprend à la fois des constructions validées Li et purement symboliques. Dans l'architecture d'ingénierie, seul Li validé entre dans la chaîne d'inférence principale. Les constructions purement symboliques restent en dehors de la structure cartographique de l'hypergraphe de vérité.

### 11.3 Observateurs

L'observateur n'est pas un étranger. L'observateur lui-même est l'objet.

L'observateur est un nœud spécial pour l'attitude physique. Il a le corps, le système sensoriel et nerveux. Il utilise des objets (corps, outils, instruments) pour les observations. Après sa mort, c'était encore une chose, mais plus un objet qui pouvait être observé.

Il n'y a donc pas de simple spectateur. Toutes les observations sont des observations.

Mais ce nœud, dans la relation entre la matière et la raison, joue un rôle irremplaçable : c'est une source de raison.

La physicie ne parle pas seule. Elle ne s'explique pas elle-même, elle ne se nomme pas elle-même, et elle ne produit pas de raison pour elle-même. C'est juste. C'est l'observateur qui a observé la chaîne de phénomènes, capture ce caïn de symbolisme (langue, mathématiques, logique), l'a appelé théorétique, puis teste si cette onction remonte à son caïn de phénomènes originels.

Pas d'observateur, il ne sera pas retiré. Mais l'existence d'un observateur ne change pas le statut introspectif de l'objet. Les choses ne dépendent pas de l'observateur et existent. L'observateur n'est qu'une structure spéciale qui peut être extraite des choses dans leur évolution.

Cela apporte une inférence clé : l'observateur extrait la logique, ne peut pas couvrir l'objet.

L'observateur tire toute la gravité du débarquement des pommes, mais « toute la gravité » n'est pas la même que le débarquement des pommes. l'observateur tire la révolution des événements historiques, mais ce n'est pas la même chose que ces événements historiques. L'observateur extrait la douleur de la douleur, mais la douleur n'est pas la même que la douleur elle-même.

C'est un symbole de choses. Le visible n'est pas l'objet lui-même.

Il y a aussi un objet d'observation spécial : l'observateur lui-même. Vous pouvez observer votre propre neuroactivité, vos propres émotions, votre propre pensée. Cependant, cette observation est toujours dans les observations. observateur s'est observé sans sauter dehors. Il reste une partie de l'objet, dans une autre partie de l'observation.

C'est l'emplacement complet de l'observateur: c'est un nœud spécial dans l'objet, c'est l'extraction de la raison et c'est l'exécuteur de toutes les observations. Mais il n'est ni extérieur, ni supérieur, ni substitut. Ce sont des observations.

### 11.4 Test d'une cartographie entre Wu et Li

Les observateurs résument Li de Wu. Chaque cartographie doit satisfaire à des conditions spécifiques pour être considérée comme Li validée.

Ces trois conditions sont nécessaires.

1. ancrage

Li doit être traçable aux phénomènes physiques. La gravitation universelle est ancrée dans la chute des pommes, les orbites planétaires et la flexion de la lumière. Les fruits sont ancrés dans des pommes, bananes et fraises observables. La révolution est ancrée dans des cas historiques d'oppression et de résistance. Si aucun phénomène physique correspondant ne peut être identifié, l'ancrage échoue. Une licorne n'a pas une telle ancre et ne peut pas être qualifiée de Li validée.

Une chaîne de phénomènes doit être ouverte au public. Un livre, un papier ou une autorité peut faire une réclamation. Les phénomènes doivent être observables, répétables et ouverts à l'examen. Un livre disant qu'il existe des licornes ne peut fournir les observations manquantes.

2. Anticircularité

Les dépendances de Li ne peuvent pas former une boucle complètement fermée. Une justification qui dépend entièrement d'elle-même, directement ou par le biais d'une autre revendication qui a besoin de la première pour établir sa propre validité, échoue à ce critère.

Considérez un système X dont la légitimité provient d'une législature dont la propre légitimité dépend entièrement de la reconnaissance par X. Cette boucle ne conduit à aucune entité externe. La cohérence interne dans le domaine Symbolique ne peut garantir l'admission à la chaîne principale d'inférence.

La récursion en mathématiques, les récits circulaires dans la littérature et l'itération dans les algorithmes sont des structures légitimes. VE rejette la prétention d'une boucle d'établir sa propre vérité. Une boucle peut être cohérente sans s'autovérifier.

3. Timbres

Li doit porter trois fois explicitement.

Temps d'existence. Dans quel intervalle les phénomènes physiques correspondants se sont-ils produits?

Temps d'observation. Quand un observateur a-t-il extrait et ancre ce Li ?

C'est l'heure du jugement. Quand cette évaluation a-t-elle été faite?

Sans horodatage, Li ne peut être tracé, revu ou mis à jour. Il reste une affirmation dans le domaine Symbolique et ne peut entrer dans la chaîne principale d'inférence de l'hypergraphe de vérité.

Pour la gravitation universelle, le temps d'existence couvre l'intervalle des phénomènes, comme la chute de la pomme. Le temps d'observation enregistre quand Newton et ses successeurs ont établi les ancres. Le temps de jugement enregistre l'évaluation actuelle. Ensemble, les trois fois précisent le statut de vérité de ce Li.

Ce n'est qu'après les trois tests que Li peut valider la chaîne d'inférence principale de l'hypergraphe de vérité.

L'échec d'un test laisse la construction purement symbolique ou invalide à cette fin. Une base de données externe peut la conserver pour référence dans le domaine Symbolic. Elle ne peut pas soutenir les jugements du domaine de l'entité.

Ces conditions testent la cartographie entre Li et Wu. Chaque article admis dans la chaîne d'inférence principale doit porter une ancre traçable que toute partie indépendante peut vérifier.

### 11.5 Validité et nidification des sous-ensembles de Li

La raison n'est pas isolée. Il y a une relation intégrée entre la raison et la raison : une raison peut en contenir une autre, une raison peut être comprise par l'autre. Ces relations intégrées constituent un sous-ensemble de Li. Relations intégrées avec le symbole ⊃ indique et fixe des étiquettes de dimensions.

La légalité du sous-ensemble de Li dépend de trois conditions.

Article 1: sous-ensemble de Li se compose de Li validé.

Un sous-ensemble de Li ne peut contenir un symbole pur. Si le fruit est un sous-ensemble de Li, tous les sous-ensembles en dessous (éléments, bananes, fraises) doivent être validés Li et porter leur propre chemin. Si un sous-ensemble ne peut pas terminer l'ancrage, il ne peut pas entrer ce sous-ensemble de Li.

La légitimité du sous-ensemble de Li ne découle pas de son propre accord, mais de la légitimité de tous ses membres. Un sous-ensemble de Li serait marqué comme « jugement en instance » s'il incluait une justification illégale, jusqu'à ce que la justification illicite soit supprimée ou déclassée.

Article 2 : Les relations intégrées doivent être rétroactives.

Chaque nid doit être enregistré : ce qu'est le noeud parent, ce que sont les nœuds d'enfant, sur quelle base, et quand cela se produit.

Les pommes sont encastrées sous les fruits, en fonction de la pleine nature des fruits (alimentables, les fruits végétaux, les graines) des pommes. Cette relation intégrée porte horodatage et peut être revue. Si les pommes sont trouvées dans l'avenir à manquer une caractéristique clé des fruits, les relations intégrées seront marqués comme étant à modifier.

Article 3: Le sous-ensemble de Li doit être autorisé à être modifié.

Le subset de Li n'est pas éternel. Lorsqu'une nouvelle physicité apparaît, ou qu'un nouveau caïn de phénomènes est découvert, le sous-ensemble original de Li peut devoir être réorganisé. L'amendement viserait à ajouter une nouvelle version et non à couvrir l'ancienne version. L ' ancienne version porte la mention < < décision historique > > et la nouvelle version porte la mention < < décision actuelle > > .

Des règles intégrées.

Règle un : Mêmes dimensions intégrées.

Dans les mêmes dimensions, le sous-ensemble de Li peut être incorporé librement. Par exemple, en termes de dimensions taxonomiques:

Programme d'allaitement ⊃ _bio-Esprit ⊃ _bio Services humains ⊃ _bio Personal ⊃ _bio Sage

La vie basée sur le carbone et la vie basée sur le silicium appartiennent également au nid d'homogénéité. Ils partagent l'ensemble de la vie des caractéristiques des phénomènes (gravité, auto-organisation, évolution), sauf pour une base matérielle différente. Ce sont les deux nœuds frères de la vie sous le sous-ensemble de Li:

La vie. ⊃ _bio Vie basée sur le carbone

La vie. ⊃ _bio Vie à base de silicone

Ce n'est pas une relation transversale. C'est une colonne latérale à la même dimension.

Règle II : Les intersections transversales sont entremêlées.

Lorsqu'un objet doit être situé sur deux dimensions complètement différentes, deux sous-ensembles distincts de Li doivent être créés, liés par hyperedge, qui ne peuvent pas être directement intégrés. La marque de dimensions est utilisée pour distinguer les chaînes.

Pour prendre l'exemple de la Terre :

Dimensions géographiques:

texte

Univers observable. ⊃ Synthétisation _geo à double-haleine ⊃ Groupe Superstar de Geo La Nicaia ⊃ Groupe _Géo des Superstars ⊃ _géo Colonoïdes ⊃ _géo Voie lactée ⊃ Le bras de _geo Orion ⊃ _geo Ceinture de gouard ⊃ _geo bulles locales ⊃ _geo Nébuleuse bénigne ⊃ _Geo Altyun ⊃ Système _géo solaire ⊃ _geo Système Lune ⊃ _geo Terre

Dimension planétaire:

texte

ENTITÉ PHYSIQUE ⊃ Objet _planète ⊃ Planète _planète ⊃ Planètes de type Terre ⊃ Terre _planète

Les deux chaînes sont sur la ligne. Ils pointent vers la même entité physique (Terre), mais les chemins d'ancrage sont complètement différents. Les dimensions géographiques sont contenues spatialement et les dimensions planétaires sont basées sur des caractéristiques physiques. Les deux ne peuvent pas être fusionnés en une seule hiérarchie d'arbres, et des références croisées doivent être faites par l'intermédiaire de la connexion hyperedge.

Règle trois : La profondeur intégrée est relative.

La même chose, dans différentes dimensions, peut être à différentes profondeurs de nid.

Pour prendre l'exemple de la Terre :

La Terre est le sous-ensemble de 15e étage de Li dans les dimensions géographiques. → … → La Terre.

Dans les dimensions planétaires, la Terre est la cinquième étape de Li (entité physique) → Objet → Planète → Planètes semblables à la Terre → La Terre.

En termes de dimensions biologiques, pour localiser l'homme sage sur Terre, la Terre est la 15ème étape (géographique) et la personne sage est la 39ème étape (biologique), qui se connecte à travers hyperedge pour former des références croisées.

La profondeur intégrée n'est pas un attribut de l'objet. C'est un attribut de la position de l'objet sur une dimension donnée.

Règle IV: L'adhésion ne change pas le statut d'onothéisme.

Que la Terre soit 15e ou 5e dans les dimensions géodimensionnelles ou planétaires, c'est toujours une question, pas une raison. Ces mesures ne sont organisées que de manière rationnelle, et non pas une escalade introspective des choses. Les choses sont toujours des choses, et la raison est toujours juste. L'intégration n'a lieu qu'au niveau de la logique et ne modifie pas le statut introspectif de l'objet.

## 12. Composants de l'hypergraphe

### 12.1 Symboles et relations de base

L'hypergraphe de vérité est construit sur un système de symboles strict. Les symboles ne sont pas des décorations, mais des expressions précises de relations structurelles. Toute discussion sur les nœuds, sous-ensemble de Li, hyperedge perdra la focalisation jusqu'à ce qu'un symbole clair soit défini.

Cette section définit le symbole de base de l'hypergraphe de vérité et les règles pour son utilisation.

C'est moi. Deux entités de base

Il y a deux entités de base dans l'hypergraphe de vérité: noeud et sous-ensemble de Li.

Le nœud est le résultat d'une opération discrète. Le nœud de physicité représente une entité PHysique indépendante identifiable dans le domaine Entité. Une carte du nœud de l'ENTITÉ PHYSIQUE. Le nœud est généré par le méta-mapper1.

Subset de Li est une collection de nœuds formés par attribution. Le subset de Li lui-même n'est pas un nœud. Sous-ensemble de Li est comment les nœuds sont organisés.

Relation du nœud avec le subset de Li, avec ∈ Montrez. Subset de la relation de Li avec sous-ensemble de Li, utiliser ⊆ / ⊃ Montrez.

II. ∈ : noeud appartient au sous-ensemble de Li

∈ Cela signifie qu'un noeud appartient à un sous-ensemble de Li.

Formulaire: Noeud ∈ Je ne sais pas, sous-ensemble de li.

Exemple :

Pomme. ∈ Fruits.

Gravité. ∈ Théorie de la gravité

La Terre. ∈ Système solaire

∈ La gauche doit être le nœud. Le droit doit être sous-ensemble de Li. La direction ne peut pas être inversée.

Erreur : Fruit ∈ Pomme. Les fruits sont un sous-ensemble de Li, les pommes sont des nœuds, à l'inverse.

III. ⊆ et ⊃ : nid entre sous-ensemble de Li

⊆ Cela signifie qu'un sous-ensemble de Li est un sous-ensemble d'un autre sous-ensemble de Li.

⊃ Cela signifie qu'un sous-ensemble de Li contient un autre sous-ensemble de Li.

Formulaire: Sous-ensemble de Li ⊆ Père de Li ou père de Li ⊃ Sous-ensemble de Li

Exemple :

Système solaire ⊆ Galaxy

Galaxy ⊃ Système solaire

Système Lune de la Terre ⊆ Système solaire ⊆ Galaxy

⊆ et ⊃ Les deux côtés doivent être un sous-ensemble de Li. Pas un côté n'est noeud et l'autre côté est sous-ensemble de Li.

Erreurs d'écriture : Galaxy ⊃ Système solaire ∈ La Terre. Le système solaire ici est sous-ensemble de Li, la Terre est nodale. ∈ et ⊃ Mixé dans la même chaîne. La manière correcte est de séparer : la Terre. ∈ Système solaire, système solaire ⊆ Galaxie.

IV. Le Comité des droits de l'homme Noeud, sous-ensemble de Li et hyperedge

Noeud : produit par 1. Noeud de physicité avec noeud théorique.

Sous-ensemble de Li: par noeud ∈ Formulaires d'attribution. Passer entre un sous-ensemble de Li ⊆ / ⊃ Embarquement.

Hyperedge : relie plusieurs nœuds et étiquette le modèle de relation. Hyperedge ne crée pas de nouveaux nœuds, mais peut générer de nouveaux nœuds (après test). hyperedge connecte des nœuds de différents sous-ensembles de Li, avec différentes dimensions.

V. Règle sur l'utilisation des symboles

|Symbole|Relations|Gauche.|Oui.|Exemple :|
|---|---|---|---|---|
|∈|Le nœud appartient à un sous-ensemble de Li|Noeuds|Je ne sais pas, sous-ensemble de li.|Pomme. ∈ Fruits.|
|⊆|Subset de Li contenu dans le sous-ensemble père de Li|Je ne sais pas, sous-ensemble de li.|Je ne sais pas, sous-ensemble de li.|Système solaire ⊆ Galaxy|
|⊃|Le sous-ensemble père de Li contient des enfants|Je ne sais pas, sous-ensemble de li.|Je ne sais pas, sous-ensemble de li.|Galaxy ⊃ Système solaire|
|- Une hyper-cœur.|Connecteur N-Mesure|Jeu de nœuds|Modèles de relation|Les gens, les fruits, la nourriture, la nutrition, l'excrétion – manger et obtenir des nutriments.|

VI. Inspection anticirculaire

Toutes les relations symboliques doivent être vérifiées par anti-cercure. ∈ 、 ⊆ 、 ⊃ , hyperedge ne crée pas un cycle d'ancrage complètement fermé et non extraié.

Pomme. ∈ Fruits, fruits. ∈ Pomme : cassez-vous.

Système solaire ⊆ Galaxie. Galaxie. ⊆ Système solaire: blocage.

Hyperedge s'appuie sur la chaîne pour former un anneau fermé et aucune ancre externe : bloqué.

La relation est contrôlée par l'anti-cercure pour entrer dans la chaîne principale de raisonnement.

VII. Emplacement de cette section dans l'hypergraphe de vérité

Cette section définit la syntaxe des symboles de l'hypergraphe de vérité. Sections suivantes - Noeud de la physicité, noeud théorique, hyperedge, modèle de relation, sous-ensemble de Li - tous utilisent des systèmes de symboles tels que définis dans cette section.

### 12.2 Nœuds d'entité physique

Le nœud de la physicité est le type de noeud le plus basique dans l'hypergraphe de vérité. Il représente l'une des ENTITÉ PHYSIQUE publiquement vérifiable du domaine de l'entité. Les nœuds de physicité sont divisés en deux sous-catégories : noeud d'entité distinct et entité processale.

Le soleil est un nœud d'entité discret. Apple est un noeud d'entité discret. Une table est le noeud de l'entité discrète. Une forêt est une entité discrète. La Terre est un nœud d'entité discret. Le corps de l'observateur est le nœud discret de l'entité.

Les rivières sont des nœuds d'entités processaires. La musique est un nœud d'entité processale. Le pouvoir est un nœud d'entité processale. L'orbite planétaire est un nœud d'entité processale. Les ondes gravitationnelles sont des nœuds d'entité processaires.

Le noeud de l'entité discrète est généré par méta-mapper1. 1 Pas de nombres, opérations discrètes. Il marquera une PHYsicité à partir de l'arrière-plan continu du domaine Entité, lui donnant une identité de nœud indépendante.

Le noeud de l'entité processuelle est généré par le flux méta-mappeur. Le débit n'est pas une opération discrète. C'est une opération d'étiquette de processus. Il marque un processus continu non dispersable en tant que nœud d'entité processale.

C'est moi. Structure du nœud physicien

Chaque nœud physicien contient les informations suivantes:

Seul identificateur mondial. Utilisé pour la recherche de nœuds croisés, la version rétroactive et la connexion hyperedge.

Nom : Ce noeud est un symbole valide dans le domaine Symbolique. Le nom n'est pas le nœud en soi, mais seulement l'index du noeud dans le domaine Symbolique. La même physicité peut avoir plus d'un nom, mais un seul EID.

Chemin d'ancrage : Ce noeud est le chemin d'ancrage dans le domaine Entité. Pour une entité discrète, le chemin d'ancrage est le caïn des phénomènes et consiste en événements observés indépendamment. Pour le nœud de l'entité processale, l'ancrage est une chaîne de processus consistant en des événements observés indépendamment, mais la relation entre les événements est une transition continue et non un saut en avant.

Triple : Temps d'existence, temps d'observation, temps de décision. Il n'y en a pas besoin. Pour le noeud d'entité discret, le moment d'existence peut être un point de temps ou un intervalle. Pour l'intégrité physique du processus, le temps d'existence doit être un intervalle et non un point de temps.

Existence: existante, inexistante, indéterminée. Le résultat de l'inspection par présence.

Numéro de version: La version historique de la décision sur le noeud.

II. Relation entre le noeud de physicité et le sous-ensemble de Li

Nœud de passage de la physicité ∈ attribuée à un sous-ensemble de Li.

Pomme. ∈ Fruits. Ici, la pomme est un nœud d'entité séparé et le fruit est sous-ensemble de Li.

Rivières ∈ De l'eau. La rivière ici est un nœud d'entité processale, et le plan d'eau est sous-ensemble de Li.

Le nœud de physicité en soi n'est pas un sous-ensemble de Li. Le noeud de la physicité est un membre du Subset de Li. Je suis désolé, sous-ensemble Li. ⊆ / ⊃ Le noeud physicien, intégré, ne participe pas aux relations imbriquées.

III. Génération de nœuds d'ENTITÉ PHYSIQUE

La génération d'entités distinctes suit les processus suivants:

Étape 1 : Séparation. L'observateur utilise 1 pour marquer la phsicité à partir du fond.

Deuxième étape : Nom. L'observateur attribue le nom à ce noeud avec un système de symboles.

Troisième étape : lien des phénomènes. L'observateur enregistre le caïn observable des phénomènes à ce nœud.

Étape 4: Timestamp liant. observateur écrit sur le temps d'existence, le temps d'observation, le temps de détermination.

Étape 5 : Pré-test anti-cercure. Vérifiez si la chaîne de dépendance à ce noeud forme un anneau fermé.

Étape 6 : Noeud écrit. Après tous les contrôles, le noeud est écrit à la vérité et devient une entité discrète.

La génération de nœuds de production processifs suit les procédés suivants:

Étape 1 : Identification du processus. L'observateur identifie un processus continu qui peut être observé publiquement.

Étape 2: Vérification de l'applicabilité de dispersion. L'observateur détermine si le processus peut être séparé sans perdre son mode d'existence. Si elle est dispersable, l'utilisation 1 suffit et le débit ne s'applique pas. Si vous ne pouvez pas être séparé, utilisez Flow.

Troisième étape : Nom. L'observateur attribue un nom au processus avec un système de symboles.

Étape 4: Chaîne de processus. L'observateur enregistre le chemin de transition continu du processus.

Étape 5: Timetamp contraignant. l'observateur écrit le temps, l'observation, le temps de décision.

Étape 6 : Prétest anticirculaire. Vérifiez si la chaîne de dépendance du processus forme un anneau fermé.

Étape 7 : Noeud écrit. Après tous les contrôles, le noeud est écrit à la vérité et devient une entité processale.

IV. Le Comité des droits de l'homme Relation entre le nœud de physicité et l'observateur

L'observateur lui-même est également le noeud de l'entité discrète. L'observateur utilise (corps, outils, instruments) pour les observations. L'observateur n'est pas un étranger. Toutes les observations sont des observations.

Par conséquent, le nœud de physicité ne dépend pas de l'observateur et existe. Cependant, l'entité PHysical entre dans l'hypergraphe de vérité et exige que l'observateur effectue la reconnaissance discrète ou le processus, la désignation, la fixation du chemin d'ancrage et la fixation du horodatage. Aucun observateur, l'intégrité physique n'entre pas dans les spectres, mais l'insuffisance physique elle-même existe toujours dans le domaine de l'entité.

V. Distinction entre le nœud de l'entité physique et le noeud de l'entité théorique

Le nœud physicien est la base. Une carte du nœud de l'ENTITÉ PHYSIQUE.

Apple est un noeud d'entité discret. Le fruit est le nœud de l'entité naturelle. Les pommes ne dépendent pas des fruits. Les fruits dépendent de points discrets tels que les pommes, les bananes et les fraises.

Les rivières sont des nœuds d'entités processaires. L'Hérodynamique est le nœud de l'entité théorique. Les rivières n'existent pas en hydrodynamique. La mécanique des fluides est basée sur des points de processus tels que les rivières, les courants de gaz, le débit d'eau, etc.

Le noeud d'entité discret est généré par 1. Le nœud d'intégrité physique processif est généré par Flow. Nœud par ∈ et la génération Abst.

La physicité n'a pas besoin d'ancrage, c'est le point de départ de l'ancrage lui-même. Mais toute proposition concernant le nœud de physicité doit être testée par ancrage. La physicité elle-même existe dans le domaine de l'entité, qui est un fait ontologique. La question de savoir si la proposition "apple existe" est réelle est une détermination intellectuelle qui doit être mise à l'épreuve par ancrage.

VI. Limites du nœud de physicité

Le noeud de la physicité ne contient pas de théorie. C'est naturel, ce n'est pas naturel. Le nœud physicien ne représente que la nature physique du domaine de l'entité.

Le nœud de la physicité ne contient pas de symbole pur. Le symbole pur n'a pas de chemin d'accès à la PHYsicité, ne peut pas compléter l'ancrage et ne peut pas devenir nœud de PHYsicité.

Le nœud de la physicité ne peut contenir une physicité inachevée. Si une physicité n'a pas été observée et n'est pas liée par un chemin d'ancrage, elle ne peut être marquée qu'en tant que nouvelle entité potentielle dans le canal en attente et ne peut entrer dans la chaîne principale du raisonnement.

L'entité processale ne peut être séparée sans perdre son essence. Si un processus peut être séparé sans perdre son mode d'existence, il n'a pas besoin de Flow, il suffit d'utiliser 1. Flow ne traite que des processus en cours où la fragmentation perd son mode d'existence.

L'entité procédurale ne peut pas être une expérience de première personne. La première personne a décrit l'expérience comme un domaine d'observation, qui a été géré par le canal indépendant du domaine d'observation. Flow ne gère que les processus visibles par le public dans le domaine Entité. Le flux de conscience, le flux émotionnel n'est pas couvert par le flux.

C'est l'emplacement complet du nœud d'entité PHYsical: c'est le noeud le plus basique pour l'hypergraphe de vérité, généré par 1 ou Flow, portant EID, nom, chemin d'ancrage, trois dollars horodatage, existence et numéro de version. Il représente l'entité physique du domaine Entité, qui est le noeud de l'entité naturelle et la base d'ancrage attachée à l'hyperedge.

### 12.3 Nœuds d'entité théorique

Le nœud de l'entité naturelle est le noeud de la carte tiré du nœud de l'entité physique dans la vérité. Il représente les attributs, les relations, les catégories, les cartes, les règles, les structures. La gravité est le nœud de l'entité naturelle. Le fruit est le nœud de l'entité naturelle. La cause et l'effet est le noeud de naturalité. La révolution est le nœud de l'entité naturelle. C'est pareil, c'est le même prix.

Noeud par Méta-mappeur ∈ et la génération Abst. ∈ Planifie le nœud PHysicity au noeud théorique. Pomme. ∈ Fruits. Abst extrait un nouveau noeud de plusieurs nœuds. Abst (banane, pomme) → Fruits.

C'est moi. Structure du nœud de l'entité naturelle

Chacun des nœuds d'intégrité théorique contient les informations suivantes:

Seul identificateur mondial. Le même système de marquage est partagé avec le nœud PHysicity.

Nom : Ce noeud est un symbole valide dans le domaine Symbolique.

Définitions : conditions d'ancrage pour ce nœud et résumé de la trajectoire vers l'essai. La définition n'est pas une description, mais une règle de test exécutoire.

Dimensions: les dimensions du nœud. Il y a plusieurs dimensions au nœud de l'entité naturelle.

Chemin d'ancrage: chaîne de phénomènes de l'entité PHYSIQUE dont dépend ce noeud. Il n'y a pas de chemin d'ancrage vers la théorie, pas dans la chaîne principale du raisonnement.

Triple : Temps d'existence, temps d'observation, temps de décision.

Existence: existante, inexistante, indéterminée. La présence du nœud de l'entité naturelle est vérifiée par ancrage. Elle ne dépend pas de l'existence de l'entité PHYSIQUE, elle s'appuie sur l'entité PHYSIQUE pour que la chaîne de phénomènes soit indépendante.

Numéro de version: La version historique de la décision sur le noeud.

II. Relation entre le nœud de l'entité naturelle et le sous-ensemble de Li

Le nœud passe par l'entité originale ∈ attribuée à un sous-ensemble de Li.

Gravité. ∈ Théorie de la gravité. La gravité ici est le noeud de l'entité naturelle et la théorie de la gravité est sous-ensemble de Li.

Révolution ∈ Type de changement politique. La révolution est le nœud de l'entité naturelle, et le type de changement politique est sous-ensemble de Li.

Le nœud en soi n'est pas un sous-ensemble de Li. Le nœud de l'entité originale est membre du sous-ensemble Li. Je suis désolé, sous-ensemble Li. ⊆ / ⊃ Intégré, le nœud d'intégrité théorique ne participe pas aux relations imbriquées.

III. Génération du premier nœud

La génération de la nature naturelle suit les processus suivants:

Étape 1 : prise de phénomènes. L'observateur a observé la chaîne de phénomènes du nœud de PHysicité.

Deuxième étape : capture symbolique. L'observateur capture cette chaîne de symbolisme, la nommant comme son entité symbolique.

Étape 3 : essais. Retourner l'intégrité naturelle ancrer à la nature originale des phénomènes. Si l'ancrage réussit, il devient validé noeud Li. Si l'ancrage échoue, il est rétrogradé au nœud symbole pur.

Étape 4 : Pré-test de l'anti-cercure. Vérifiez si la chaîne de dépendance à ce noeud forme un anneau fermé.

Étape 5 : Reliure Timestamp. Écrire le temps d'existence, le temps d'observation, le temps de décision.

Étape 6 : Noeud écrit. Après tous les contrôles, écrivez la vérité à la vérité et devenez l'entité naturelle.

Iv. Validation du symbole Li et sûr

Il y a deux types de nœuds : Li validé et symbole sûr.

Noeud Li validé : Porter un chemin d'entité rétroactif. Gravity est validé nœud Li en raison de son impact sur les débarquements de pommes, orbites planétaires, virages légers, etc. Le fruit est validé nœud Li parce qu'il est ancre sur les pommes, bananes, fraises et ainsi de suite. La révolution est le nœud Li validé car elle s'ancre dans un événement historique d'oppression et de résistance.

Noeud symbole pur: absence de chemin d'entité PHYSIQUE. La licorne est un nœud symbole sûr, elle n'a pas d'effet physique des phénomènes. Hamlet est un nœud symbole sûr et il n'est autonome que dans le domaine Symbolique. Le ciel est un nœud symbole sûr qui ne peut pas être complété dans le domaine Entité.

Dans la structure du projet pour le dépôt véritable et l'hypergraphe vrai, seuls les nœuds Li validés peuvent entrer dans la chaîne principale de raisonnement. le noeud symbole pur est considéré comme illégal et n'entre pas dans la structure de carte hypprop en tant que noeud. Elles peuvent être conservées dans une base de données externe comme référence symbolique, mais ne sont pas impliquées dans la détermination du domaine Entité.

V. Relation entre le noeud naturel et l'hypercorde

Le nœud d'intégrité naturel est un objet connecté. hyperedge peut connecter le noeud de physicité au noeud de théorie, ou au noeud théorétique.

La banane. ∈ Fruit, un hyperedge qui relie le noeud de la physicité, et le nœud théorétique, le fruit.

Fruits. ∧ L'exploitation, pour avoir un sens, doit être construite à travers des dimensions par l'intermédiaire d'un intermédiaire. Sans intermédiaire, cette combinaison est illégale.

Le nœud ne peut pas venir de moi en niant un autre noeud. L'axiome de l'anti-cercure exige que chaque entité régionale ait un chemin d'accès indépendant.

VI. Limites du nœud de l'entité naturelle

Le nœud ne peut pas être déguisé en noeud physique. Le fruit n'est pas une entité physique, c'est une entité naturelle. S'il essaie de se faire passer pour une entité physique, VE la marquera comme fausse ou indéterminée dans le domaine Entité.

Le nœud ne peut pas être sans chemin d'ancrage. Il n'y a pas de chemin d'ancrage vers la théorie, pas dans la chaîne principale du raisonnement.

Le nœud de formalité ne peut pas être inclus. Le symbole pur n'a pas de chaîne de physique des phénomènes, ne peut pas compléter l'ancrage et ne peut pas devenir un noeud Li validé.

C'est l'emplacement complet du noeud de l'entité principale : c'est un nœud de carte tiré du noeud de l'entité physique par ∈ et la génération abst, porter EID, nom, définition, dimension, chemin d'ancrage, timestamp tri-dollar, statut existentiel et numéro de version. Il est divisé en nœud Li validé et noeud symbole pur. Seuls les nœuds Li validés peuvent entrer dans la chaîne principale de raisonnement.

### 12.4 Hyperedges comme connecteurs N-ary

Hyperedge est le connecteur N-meta dans l'hypergraphe de vérité qui relie plusieurs nœuds. Les graphiques normaux ne peuvent être que de deux à deux, hyperedge permet de connecter plusieurs nœuds une fois et un modèle de relation valide est indiqué.

La figure normale est structurée en nœud A - relation - noeud B. Il ne peut faire face qu'au dualisme.

La structure de l'hypergraphe véritable est: noeuds de connexion hyperedge {A, B, C, D, ...} et étiquette un modèle de relation. Il peut gérer la relation N dollar.

C'est moi. Pourquoi as-tu besoin d'hypercorde ?

Parce que les relations dans le monde réel sont souvent multiformes.

L'homme mange des fruits et en reçoit la nourriture, puis excréte. La phrase fait référence à cinq nœuds: personnes, fruits, nourriture, nutrition, excrétion. Ce n'est pas un binaire.

Si le binaire est utilisé, il doit être divisé en: humains - manger - fruits; manger - produire - nutrition; nutrition - entrer - homme; personnes - excrétion - déchets. Cela va déchirer une relation complète en N-dollar en quatre morceaux, chacun d'entre eux perd son sens.

La fonction de l'hyperedge est d'emballer cette relation N-dollar une fois et de préserver son intégrité.

II. Structure de l'hyperedge

Chaque hypercorde contient les informations suivantes:

HEID: identificateur global unique.

Jeu de nœuds : les nœuds connectés sont assemblés. Le nœud peut être un noeud de PHysicité, il peut être un noeud d'aorticité ou il peut être mélangé. Noeud de différents sous-ensembles de Li, dimensions différentes.

Modèle de relation : Le type de relation en dollars N exprimé dans cette hypercorde. Le modèle de relation est sélectionné dans la bibliothèque de modèles définie à la section 12.5, ou généré par une relation abstraite élevée.

Triple : Temps d'existence, temps d'observation, temps de décision. La validité de l'hyperedge dépend de l'existence de la fenêtre du jeu de nœuds dans le temps.

Chemin d'ancrage: choix des phénomènes sur lesquels dépend l'hyperedge. Sans ancrage du chemin hyperedge, aucun accès à la chaîne principale de raisonnement.

État existant: valide, invalide, indéterminé.

Numéro de version : version historique des peines d'hyperedge.

III. La différence entre les côtés hyperedge et ordinaires

|Dimensions|Normal|- Une hyper-cœur.|
|---|---|---|
|Connecter les nœuds|2|N(N) ≥ 2）|
|Capacité d'expression|Relations binaires|Relation N-dollar|
|Structure|Node - Côté - Node|Modèle de relation de configuration des nœuds|
|Indique si des nœuds intermédiaires sont nécessaires|Besoin (en cas de rupture de N-Men)|Je n'en ai pas besoin.|
|chemin d'ancrage|Tout seul, ancrer|hyperedge, ancrage|

Hyperedge ne crée pas de nœud intermédiaire. Il se connecte directement à tous les nœuds pertinents et maintient l'intégrité des relations N-dollar.

IV. Le Comité des droits de l'homme LA LÉGISLATION DE L'HYPÈRE

Pour être légale, l'hyperedge doit satisfaire aux conditions suivantes :

Condition 1: Nodal set est tout l'ancrage. Tous les nœuds connectés à l'hyperaggloméré doivent être munis d'un ancrage complet. Si un noeud n'est pas disponible, l'hyperedge est marquée comme « à déterminer ».

Condition 2 : Le modèle de relation est valide. Les modèles de relation doivent être sélectionnés dans une bibliothèque de modèles définie ou générés par des relations abstraites élevées, et ne peuvent pas être inventés de façon ponctuelle.

Condition 3 : le chemin d'ancrage est traçable. Hyperedge doit avoir un chemin traçable. Sans ancrage du chemin hyperedge, aucun accès à la chaîne principale de raisonnement.

Condition quatre : compatible avec les timestamps. La fenêtre de temps dans laquelle les nœuds se concentrent sur tous les noeuds doit se chevaucher. Roi Qin. ∧ L'Internet ne crée pas d'hyperedge juridique en raison de l'incompatibilité du temps.

Condition 5: passer par anti-cercure pré-vérification. La chaîne de dépendance hyperedge ne peut pas former un anneau fermé.

V. Génération d'hyperedge

La production d'hydrocarbures suit les procédés suivants:

Étape 1: Jeu nodal identifié. l'observateur identifie les nœuds qui doivent être connectés.

Étape 2 : Choix du modèle de relation. Sélectionnez dans la bibliothèque de modèles ou être généré par une relation abstraite élevée.

Étape 3: Contrôle de compatibilité du type. Les modèles doivent être compatibles avec le type d'ensemble nodal.

Quatrième étape : fixation du chemin d'ancrage. Enregistrer l'hyperedge dépend de la caïnité des phénomènes.

Étape 5 : Reliure Timestamp. Écrit l'intersection des fenêtres temporelles pour tous les nœuds, ainsi que les temps d'observation et de décision.

Étape 6 : Prétest anticirculaire. Vérifiez si la chaîne de dépendance d'hyperedge forme un anneau fermé.

Étape 7 : Test de légitimité. Vérifie si le jeu de nœuds est tous ancrage, si le modèle de relation est valide, si le chemin d'ancrage peut être tracé et si l'horodatage est compatible.

Étape 8 : Hyperedge écrite. Après tous les contrôles, l'hyperedge est écrite à la vérité et devient une hyperedge valide.

VI. RELATION HYPERÉGIQUE À L'ACCÈS

Hyperedge & Co-ed ∧ Pas la même chose.

L'abstraction est une action de génération : Abst. → Fruits. Il génère un nouveau nœud d'aorticité à partir de plusieurs nœuds.

Hyperedge est une structure conjonctive : {l'homme, les fruits, l'alimentation, la nutrition, l'excrétion} – manger et acquérir des nutriments. Il ne génère pas de nouveaux nœuds, il se connecte à des nœuds déjà existants.

L'accompagnement peut créer de nouveaux nœuds, hyperedge ne se connecte qu'aux nœuds existants. Le résultat de la combinaison peut être un connecteur à hyperedge. Hyperedge peut également générer une nouvelle phase après le test.

VII. Mode de défaillance de Hyperedge

Tous les nœuds n'ont pas été identifiés comme étant « à déterminer », en attendant que l'ancrage soit réactivé après l'achèvement.

Le modèle de relation est illégal : l'hyperedge est marquée comme "illicite" et n'entre pas dans la chaîne principale du raisonnement.

Chemin d'ancrage manquant : l'hyperedge est marquée comme « pas d'hyperedge d'ancrage » et n'entre pas dans la chaîne principale du raisonnement.

Incompatibilité Timestamp : l'hyperedge est marquée par un « conflit temporel » et n'entre pas dans la chaîne principale du raisonnement.

L'ananti-cercure a échoué : l'hyperedge est marquée comme « logiquement invalide » et n'entre pas dans la chaîne principale du raisonnement.

Nodeset contient un symbole sûr : si hyperedge est connecté avec un noeud de symbole pur, hyperedge est marqué comme "avec un symbole pur" et ne peut être utilisé en interne dans le domaine Symbolique sans entrer dans la chaîne principale de raisonnement du domaine Entité.

VIII. Emplacement de l'hyperedge dans l'hypergraphe de vérité

Hyperedge est une connexion structurelle entre les nœuds. Il ne génère pas de nouveaux nœuds, et il ne change pas le statut introspectif des nœuds. Elle n'est responsable que de structurer les relations entre les nœuds multiples afin qu'ils puissent être consultés, raisonnés et revus.

Hyperedge est un pont entre un sous-ensemble de Li. Il relie le nœud PHysicity avec le noeud théorétique, le nœud théorique de différentes dimensions et plusieurs nœuds dans la même dimension.

Hyperedge ne crée pas un nouveau niveau introspectif. C'est juste une connexion entre un sous-ensemble de Li. Les choses sont toujours des choses, et la raison est toujours juste. Hyperedge est juste une structure de cartographie légitime entre eux.

C'est l'emplacement complet de l'hyperedge: c'est un vrai connecteur hypergraphe N mètre avec HEID, jeu nodal, modèle de relation, timestamp tridollar, chemin d'ancrage, existence et numéro de version. Il ne génère pas de nouveaux nœuds, se connecte uniquement aux nœuds existants. C'est un pont entre un sous-ensemble de Li, une expression structurée de la relation N dollar.

### 12.5 Modèles de relation

Le modèle de relation est le type de structure que vous portez avec vous. Il décrit la relation qui existe entre l'ensemble nodal de connexions hyperedge. Aucune relation avec l'hyperedge du modèle, juste un ensemble de nœuds sans signification empilés.

Le modèle de relation n'a pas été inventé librement. Ils doivent être sélectionnés dans la bibliothèque de modèles de relation définie. Les modèles de la bibliothèque de gabarit sont divisés en trois couches par niveau abstrait.

C'est moi. Relations méthodologiques

La relation méta-logique est le type de relation au niveau abstrait le plus élevé. Ils ne dépendent d'aucune zone spécifique et s'appliquent à tous les nœuds.

Acquérir ∧ ) : Relier deux propositions pour exprimer : P ∧ Q signifie P et Q comme vrai.

Parsing ∨ ) : Sélectionnez un de plusieurs nœuds. A ∨ C'est pourquoi nous avons décidé d'adopter une approche commune.

Négatif ¬ ) : Avertissement des nœuds ou des relations.

Héritage (en) → ) : Créer une carte directionnelle. A → C'est pourquoi nous avons décidé d'adopter une approche commune.

Équivalent (=) : Sous des dimensions et timestamp spécifiées, déclarer que deux nœuds pointent vers la même entité.

Résumé (Abst) : Dessine de nouveaux nœuds d'aorticité à partir de plusieurs nœuds. Abst (banane, pomme) → Fruits.

La relation méta-logique est le modèle le plus rationalisé. Ils n'ont pas d'information sur le terrain, seulement des règles structurelles.

II. Relations abstraites élevées

Les relations abstraites élevées sont le type de relation dans la couche médiane. Ils ne lient pas un comportement spécifique, mais portent la direction générale de la structure.

Appartenance à ( ∈ ): Le noeud appartient au sous-ensemble de Li. Pomme. ∈ Fruits.

Carte → ) : Un noeud est cartographié vers un autre nœud.

Cause : ⇒ ) Un événement a conduit à l'autre.

Inclure (%1) ⊃ ): sous-ensemble de Li contient sous-ensemble de Li.

Le contact se produit lorsque deux nœuds entrent en contact physique dans le domaine de l'entité.

L'entrée se produit lorsqu'un noeud entre à l'intérieur d'un autre.

La génération (-) se produit lorsqu'un noeud en génère un autre.

Dommages : un noeud détruit l'autre.

L'action se produit lorsqu'un noeud agit sur un autre.

Les relations abstraites élevées sont des modèles de base pour l'hyper-dimensionnel. Ils ne prédéterminent pas des zones spécifiques, mais ils peuvent porter des paramètres de conditions et générer des relations comportementales spécifiques.

III. Relations comportementales spécifiques

Les relations comportementales spécifiques sont le type de relation abstraite le plus bas. Ils lient des comportements spécifiques, généralement pas directement dans la bibliothèque de gabarits, mais par "haut rapport abstrait + condition + classe".

Manger = travailler sur + comestibles + entrer dans le corps

Boire = travailler sur + liquide + pénétrer dans le corps

Jouer = Agir sur + Divertissement + Contact non prévu

Conduite = travail sur + véhicule + manipulation

Kick = Act on + Object + Foot Contact

Prise = active sur + objet + prise de main

Les relations spécifiques ne peuvent pas être inscrites comme premier niveau. Si chaque acte spécifique est codé dur dans la bibliothèque de gabarit, la bibliothèque de gabarit s'élargira indéfiniment. Ils doivent être générés par des relations abstraites élevées.

IV. Le Comité des droits de l'homme Modèle de relation et relation hyperedge

Hyperedge porte un modèle de relation. Modèle de relation indique comment vous vous connectez au jeu de nœuds.

Exemple: [Homme, pommes, manger, nourrir, excrétion] — Manger et obtenir de la nutrition.

Le noeud de cette hyperedge contient cinq nœuds. Le modèle de relation est "Eat and get nutrition", qui est généré par des relations abstraites élevées:

Manger = travailler sur + comestibles + entrer dans le corps

Acquérir une nutrition = cause + absorption d'énergie

Excrétion = cause + rejet de déchets

Le modèle de relation n'est pas un nœud. Le modèle de relation est l'attribut structurel de l'hyperedge. Il ne participe pas aux tests d'ancrage, mais sa légitimité dépend de sa sélection dans la bibliothèque de gabarits ou peut être généré par des relations abstraites élevées.

V. Conditions juridiques du modèle de relation

Pour devenir un modèle valide, le modèle de relation doit satisfaire :

Condition 1: Sélectionnez dans la bibliothèque de gabarit ou être généré par une relation abstraite élevée. Un nouveau modèle ne peut être inventé à titre temporaire.

Condition 2 : Le modèle lui-même ne porte pas la prémisse non abrasive. La structure du modèle doit être testée de manière indépendante.

Condition III: Les modèles sont compatibles avec le type de nœuds. Manger ne peut servir que des aliments comestibles, pas des pierres.

Condition 4: Les modèles sont vérifiés par anti-cercure. La chaîne de dépendance du modèle ne peut pas former un anneau fermé.

VI. Modèle de relation et processus de génération hyperedge

Étape 1 : Ensemble nodal identifié.

Étape 2 : Choix du modèle de relation. Sélectionnez dans la bibliothèque de modèles ou être généré par une relation abstraite élevée.

Étape 3: Contrôle de compatibilité du type. Les modèles doivent être compatibles avec le type d'ensemble nodal.

Quatrième étape : fixation du chemin d'ancrage. Enregistrer l'hyperedge dépend de la caïnité des phénomènes.

Étape 5 : Reliure Timestamp.

Étape 6 : Prétest anticirculaire.

Étape 7 : Test de légitimité

Étape 8 : Hyperedge écrite.

Le modèle de relation est le squelette structural d'hyperedge. Pas de modèle de relation, hyperedge n'est qu'un tas de nœuds sans signification empilés. Si vous avez un modèle de relation, hyperedge est capable d'exprimer la relation en dollars N, pour être testé par des ancres, pour entrer dans la chaîne principale de raisonnement.

### 12.6 Hiérarchies de Li et partitions orthogonales entre les dimensions

Le sous-ensemble de Li n'est pas isolé. Passer entre un sous-ensemble de Li ⊆ / ⊃ Formez une couche imbriquée. La même chose peut être divisée en différentes dimensions par différents sous-ensembles de la chaîne Li. Ensemble, ces deux choses -- les hiérarchies et les intersections multidimensionnelles -- constituent un sous-ensemble de Li.

C'est moi. Sous-ensemble de la hiérarchie Lis

Sous-ensemble de la hiérarchie de Li intégré, utilisé ⊆ / ⊃ Montrez.

Formulaire: Sous-ensemble de Li ⊆ Père de Li ou père de Li ⊃ Sous-ensemble de Li

Exemple :

Système solaire ⊆ Galaxy ⊆ C'est une galaxie.

Programme d'allaitement ⊃ Les primates. ⊃ Section des ressources humaines ⊃ Personnel ⊃ Un homme sage.

Chaque nid doit enregistrer le temps du sous-ensemble parent de Li, son sous-ensemble de Li, base d'intégration et intégration. La base intégrée doit être traçable - l'enfant de Li a les caractéristiques du père du parent. Les nids non soutenus sont marqués comme < < en attente de détermination > > .

II. La profondeur du niveau est relative

Le rang de sous-ensemble de Li n'est pas fixé. Le même sous-ensemble de Li, sous différentes coordonnées d'ancrage, peut être à différentes profondeurs de nid.

Pour prendre l'exemple de la Terre :

Dimensions géographiques:

texte

Univers observable. ⊃ Groupe Superstar de Geo La Nicaia ⊃ Groupe _Géo des Superstars ⊃ _géo Colonoïdes ⊃ _géo Voie lactée ⊃ Le bras de _geo Orion ⊃ Système _géo solaire ⊃ _geo Système Lune ⊃ _geo Terre

La Terre est un sous-ensemble de 15 étapes de Li sur cette chaîne.

Dimensions planétaires:

texte

ENTITÉ PHYSIQUE ⊃ Objet _planète ⊃ Planète _planète ⊃ Planètes de type Terre ⊃ Terre _planète

La Terre est le sous-ensemble en cinquième étape de Li sur cette chaîne.

La même Terre, aux dimensions différentes, se trouve dans différentes profondeurs de nid. Ce n'est pas une contradiction, c'est la conséquence logique de la multidimensionnalité.

III. Raccord multidimensionnel

Lorsqu'un objet doit être situé sur deux dimensions complètement différentes, deux sous-ensembles distincts de Li doivent être créés, liés par hyperedge, qui ne peuvent pas être directement intégrés.

Les dimensions géographiques sont basées sur l'inclusion spatiale et les dimensions planétaires sont basées sur des caractéristiques physiques. Les deux chemins sont complètement différents et ne peuvent pas être fusionnés en une seule hiérarchie d'arbres. Ils sont reliés par hypersemence, formant des références croisées.

La marque de dimension [_geo,_planet] est utilisée pour distinguer les chaînes. Aucun encodeur avec des étiquettes de dimensions ne échouera dans la tangente dimensionnelle.

IV. Le Comité des droits de l'homme Connectivité transdimensionnelle et hyperedge

Sous-ensemble de couche Li intégrée dans des dimensions non-dimensionnelles. ⊆ / ⊃ Utiliser uniquement dans la même dimension. La connexion entre les dimensions doit être complétée par hyperedge.

Exemple : Terre (Dimension géodimensionnelle 15) + homme sage (Bio-Stage 39) + Gravité (Physico-Stage 8) → - Une hyper-cœur. → Les gens sages sur Terre vivent sous la gravité.

Cette hyperedge relie trois nœuds de différentes dimensions de la chaîne. l'hyperedge ne modifie pas l'état introspectif du noeud, ne crée pas un nouveau nid de couche. Hyperedge n'est responsable que de la connexion des nœuds de différentes dimensions, indiquant le modèle de relation.

L'hyperedge transversal doit porter une étiquette de dimension indiquant les dimensions qu'il relie et ce qu'est le chemin intermédiaire.

V. Sous-ensemble de niveaux Li et de génération d'hyperedge

Subset of Li fournit une organisation nodale structurée. hyperedge fournit des connexions de nœuds transdimensionnels.

La génération d'une entité multidimensionnelle suit les processus suivants:

Première étape : un sous-ensemble complet de positionnement imbriqué Li sur chaque dimension.

Étape 2: Connectez les nœuds de différentes dimensions à travers hyperedge.

Étape 3 : Hyperedge produit une nouvelle phase par ancrage.

Étape 4: Nouveaux nœuds passés ∈ Appartient à un sous-ensemble de Li.

Étape 5: Nouveaux nœuds ⊆ / ⊃ Intégré dans les dimensions.

Chaque étape doit porter un horodatage et un chemin d'ancrage.

VI. Distinction entre hiérarchie et hyperedge

|Dimensions|Calque intégrée (%2) ⊆ / ⊃ ）|- Une hyper-cœur.|
|---|---|---|
|Connecter des objets|Je ne sais pas si vous allez pouvoir faire ça, sous-ensemble de Li et sous-ensemble de Li|Noeuds et nœuds|
|Indique s'il faut franchir les dimensions|Oui|Oui.|
|Indique s'il faut créer un nouveau nœud|Oui|Crée un nouveau nœud d'intégrité naturel|
|Direction|Sous-directionnelle (sous-section) ⊆ Père)|Multidirection (connexion en dollars néo-zélandais)|
|chemin d'ancrage|Intégré sur la base d'un effet rétroactif|Voie d'ancrage générale traçable|

La hiérarchie est organisée verticalement. Hyperedge est une connexion horizontale. Les deux sont du même côté, et ensemble ils forment une structure de matraque.

VII. Inspection anticirculaire

Le sous-ensemble de niveau Li ne peut pas former un anneau fermé. A ⊆ B ⊆ C ⊆ Un blocage.

L'hypercorde transversale ne peut pas former un anneau fermé. Si la connexion hyperedge finit par se contourner et n'a pas d'ancre externe, elle est marquée comme logique invalide.

La hiérarchie n'est pas non plus intégrée dans une combinaison d'hyperedge. L'ensemble de la chaîne est marqué comme étant logiquement invalide s'il existe une dépendance en boucle entre la couche nichant et l'hyperedge.

Les hiérarchies et les hyperedges qui sont vérifiées par l'anticirculaire sont utilisées pour entrer dans la chaîne principale du raisonnement.

C'est l'emplacement complet du sous-ensemble de Li où la hiérarchie se croise avec des dimensions multiples: sous-ensemble de Li par ⊆ / ⊃ Intégré dans la même dimension, en distinguant les différentes chaînes de dimensions au moyen d'une marque de dimension. La connexion entre les dimensions doit être complétée par hyperedge. La hiérarchie fournit des structures verticales, et hyperedge fournit une connectivité horizontale. Ensemble, ils composent l'hypergraphe de la matraque.

## 13. Meta-mappers et règles de génération

### 13.1 Métacarteurs

Meta-mapper est l'algorithme le moins généré pour l'hypergraphe vrai. Ce ne sont pas des outils, pas des cadres, pas des modèles. Ce sont les commandes inférieures qui doivent être appelées à chaque étape de la croissance du modèle. Sans méta-mapper, l'objet ne peut pas être construit en nœuds, une carte ne peut pas être créée entre nœuds, et la cartographie ne peut pas introduire de nouvelles structures à partir de structures existantes.

Meta-mapper est divisé en six groupes : générateur de nœuds, générateur de processus, générateur logique, générateur de relations, algorithme de consolidation, algorithme de liaison. On trouvera ci-après la liste des points à traiter.

C'est moi. Générateur de nœuds

1: Disparités

Structure du formulaire: 1 (x) → `Node(x)`

Fonction: Marque tout objet ou toute logique qui peut être utilisé comme un nœud séparé. Ce n'est pas un chiffre mathématique 1, ce n'est pas le point de départ du comptage, mais l'opération "dispersible" elle-même. La question qu'il a répondu était: -Y a-t-il quelque chose ici qui peut être identifié seul?

Condition d'ancrage : un objet discret doit pouvoir être situé dans le domaine Entité. L'entité PHYSIQUE a un chemin de cartographie traçable.

Reliure de l'horodatage : Chaque noeud discret porte le temps d'existence, le temps d'observation, le temps de détermination.

Le noeud ne peut pas se prouver comme un nœud par "Je suis moi". Son existence doit pointer vers un effort extérieur.

Mode d'expiration : Si l'objet ne peut pas être identifié indépendamment, il ne peut pas devenir un nœud. Les partitions forcées produisent des créations de domaines symboliques qui n'entrent pas dans la chaîne principale du raisonnement.

∈ : générateur attribué

Structure du formulaire: ∈ (x, S) → Contribution

Fonction: Noeud de carte x à sous-ensemble de LiS. Pomme. ∈ Fruits. Il établit une relation d'attribution entre les nœuds et les classes. ∈ La relation d'attribution est générée (parties), et non des nœuds.

Condition d'ancrage : x doit avoir terminé la séparation (par le biais de 1). S doit être un sous-ensemble valide de Li, et x doit satisfaire à toutes les caractéristiques de S des phénomènes.

Reliure de l'horodatage : l'attribution porte l'horodatage. La fenêtre dans laquelle l'attribution est établie et la fenêtre dans laquelle le nœud d'attribution existe doivent se chevaucher.

Contrôle anti-cercure : l'attribution ne peut pas être circulaire. ∈ Fruits, fruits. ∈ Pomme est bloquée. La chaîne d'attribution doit être tracée à au moins un noeud externe.

Mode d'expiration: Si x ne possède pas toutes les caractéristiques S 'chaîne de phénomènes, l'attribution est marquée comme 'non'. Une partie de l'attribution n'est pas acceptée. C'est totalement ou pas.

Abst: Générateur abstrait

Structure du formulaire: Abst(x, y, ...) → Noeud de l'intégrité originale

Fonction : Dessine de nouveaux nœuds d'aorticité à partir de plusieurs nœuds. Abst (banane, pomme, pastèque) → Fruits. Ce n'est pas logique. C'est théoriquement abstrait. Il crée un niveau plus élevé de caïn des phénomènes sur les caractéristiques partagées par plusieurs nœuds.

Condition d'ancrage : La participation à des nœuds abstraits doit partager au moins une caïne détectable de phénomènes. Le résultat abstrait doit revenir à ce fruit commun de phénomènes. Pas de partage abstrait des phénomènes, rétrogradé au symbole pur.

Reliure Timestamp: relation abstraite porte timetamp. La fenêtre de temps pour tous les nœuds participants doit être compatible.

Contrôle anti-cercure: L'abstrait ne peut pas former un anneau fermé. A + B → C,C + D → "A" a été bloqué.

Mode d'expiration : Si le nœud participant ne partage pas les caractéristiques des phénomènes, l'abstraction est marquée par une abstraction illégale. Si les résultats abstraits ne sont pas disponibles, déclasser au symbole pur.

II. Générateur de processus

Flux: Générateur physique de processus

Structure du formulaire: `Flow(σ)` → `ProcessNode(σ)`

Fonction: Marquez le processus continu non dissociable comme un noeud physique du processus. Les rivières, la musique et le pouvoir sont des nœuds de processus.

Conditions d'ancrage: le processus doit être visible publiquement; il doit avoir le temps de s'étendre; il ne peut être séparé sans perdre son mode d'existence; il doit être vérifié par l'anti-cercure.

Reliure de l'horodatage : le temps d'existence doit être un intervalle, pas un point de temps.

Contrôle anti-circulité : Le processus ne peut pas se définir seul.

Mode d'arrêt: non soumis à l'observation du public → Dégradation à la proposition de domaine d'observation;dispersible → Utiliser un simple; boucler → logique invalide; aucun choix de phénomènes → Baissez-vous à un symbole pur.

Distinction du générateur nodal : Le générateur de nœuds gère des entités discrètes et marque de manière indépendante les marqueurs identifiables ou physico-marques comme des nœuds. Le générateur de processus gère un processus continu, marquant le processus continu non dispersable comme un nœud physique de processus. Les deux sont complémentaires et non un substitut.

III. Générateur logique

∧ : Acquérir

Structure du formulaire: ∧ (P, Q) → C'est une proposition.

Fonction: Connectez deux propositions pour exprimer "et". P ∧ Q signifie P et Q comme vrai. C'est lié à la proposition, pas au nœud. "La pomme est rouge." ∧ "La pomme est douce."

Conditions d'ancrage : P et Q doivent être à la fois des propositions d'ancrage. La combinaison des chemins d'ancrage est une combinaison des chemins d'ancrage P et Q.

Lier l'horodatage : Horodatage de transport. Les fenêtres temporelles existentielles P et Q doivent se chevaucher.

Inspection anti-cercure : Coopt ne peut pas former un anneau fermé.

Mode d'expiration: Si P ou Q n'est pas ancrage, la combinaison est marquée comme «à déterminer». Si P ou Q est un symbole sûr, la combinaison ne peut être utilisée qu'en interne dans le domaine Symbolique.

¬ Négatif

Structure du formulaire: ¬ (x) → `NegNode(x)`

Fonction: Génére un noeud factuel négatif. ¬ ♪ La vie de Mars ♪ → Il n'y a pas de vie sur Mars. Il vous permet de créer des nœuds non contrôlés, des noeuds non contrôlés.

Condition d'ancrage: l'ancrage au "x n'existe pas" ou "x est exclu" chaîne de phénomènes. l'ancrage est un enregistrement testable de -recherche non détectée, ou théoriquement impossible à exister.

Lier l'horodatage : refuser la relation qui porte l'horodatage. Une fenêtre de temps qui rejette la création doit se chevaucher avec une fenêtre de temps qui est recherchée ou exclue.

Contrôle anticirculation: Negatif ne peut pas être utilisé pour l'auto-providence. L'équation n'existe pas car elle n'existe pas est bloquée.

Mode non valide: Si "x n'existe pas" ne peut pas être trouvé, le nœud négatif est marqué comme "indéterminé".

IV. Le Comité des droits de l'homme Générateur de relations

→ : isolé/causal

Structure du formulaire: → (A, B) → `Implication(A, B)`

Fonction : Créer une carte directionnelle entre les nœuds. A → C'est pourquoi nous avons décidé d'adopter une approche commune. Ce n'est pas la causalité, c'est l'orientation de la carte. Il a été utilisé pour établir une chaîne légitime de "à cause de A, donc B. Voici la chaîne dynamique ARFT. → Le désir. → Contrôle → Le noyau générateur d'entropie.

Conditions d'ancrage: A et B doivent être complétés. La chaîne du cathéter doit être retracée à un point de départ externe.

Reliure de l'horodatage : une fenêtre de présence doit être antérieure ou égale à B.

Contrôle anti-cercure : La chaîne de conduite ne peut pas être fermée. * A → B → C → "A" a été bloqué.

Mode d'expiration : Si A est indéterminée, la chaîne de poussée entière est marquée comme étant indéterminée. Si B n'a pas de caïnon visible des phénomènes liés à A, l'extrapolation est marquée comme "pas d'extrapolation d'ancrage".

∨ : Parsing

Structure du formulaire: ∨ (A, B) → `ChoiceSpace(A, B)`

Fonction: Génère l'espace de sélection ou la branche de la possibilité. A ∨ B indique que A et B ont au moins une installation. Il vous permet d'exprimer les multiples possibilités de "AA" permettant l'anti-AA."

Condition d'ancrage : Toutes les branches doivent avoir la possibilité de s'ancrer dans le domaine Entité. Impossible de contenir la branche sûre du symbole.

Reliure de l'horodatage : relation d'analyse portant l'horodatage. La fenêtre de temps pour l'existence de toutes les branches doit être compatible.

Contrôle anti-cercure : L'analyse ne peut pas créer un anneau fermé.

Mode non valide : Si une branche n'est pas en mesure d'y accéder, la branche est marquée « indéterminée », mais l'autre branche reste valide.

V. Comptes consolidés

=: Équivalent

Structure du formulaire: =(x, y, R, T) → Contrepartie vérifiable

Fonction: Déclaration de deux nœuds à la même entité sous des dimensions et un timestamp spécifiés. Il est utilisé pour consolider les nœuds redondants et empêcher l'expansion des noeuds spectraux.

Conditions d'ancrage: x et y doivent tous les deux être complétés. Les relations équivalentes doivent être capables d'un examen bidirectionnel : x permettant des phénomènes, y permettant le retour de x.

Reliure de l'horodatage : la relation de valeur égale porte l'horodatage. La fenêtre de temps où le prix égal est établi doit se trouver à l'intersection des fenêtres de temps X et y.

Contrôle de l'anti-cercure: les relations équivalentes ne peuvent pas être utilisées pour l'autoprouvement.

Mode d'expiration : Si l'une des ancres bidirectionnelles échoue, l'équivalence est marquée comme « équivalent local dimensionnel » et n'est établie qu'à cette dimension réussie.

VI. Algorithmes de contraintes

Timbre

Fonction : Les propriétés que toutes les actions génératrices doivent porter. Aucune carte d'horodatage, non reconnue comme une carte valide.

Les règles contraignantes : Chaque méta-mapper doit écrire simultanément au moment de l'existence, de l'observation et de la détermination lorsqu'il génère un noeud, une attribution, une abstraction, une co-accessibilité, un déni, une extrapolation, une analyse, une équivalence. Trois dollars d'horodatage sans.

Mode non valide : Carte horodatée manquante, n'entrez pas la vérité et n'entrez pas dans la chaîne principale du raisonnement.

Anticirculaire

Fonction: Toutes les dépendances doivent passer une vérification préalable. Pas de cartographie par anticirculation, pas d'entrée dans la chaîne principale du raisonnement.

Contrôler les règles : Rétrospecter la chaîne de dépendance et tracer les structures de soutien d'une couche à l'autre. Si la chaîne de dépendance se pointe finalement vers elle-même et forme un anneau fermé, vérifiez si au moins un noeud du cycle peut être tracé à une entité externe. Si elle existe, vérifiez en vérifiant ; si elle n'existe pas, la balise est logiquement invalide.

Mode d'expiration : Un cycle complètement fermé sans ancre externe est marqué comme logique invalide et n'entre pas dans la chaîne principale du raisonnement.

VII. Liste complète de la Méta-mapper

|Méta-cuivre|Type|Fonctions|Préconditions|
|---|---|---|---|
|1|Générateur de nœuds|Entité dispersée comme nœud|Identiquement identifiable|
|∈|Générateur d'attribution|Créer un noeud et un sous-ensemble de Li|Numéro déconnecté|
|Abst|Générateur abstrait|Nouvelle extraction à partir de plusieurs nœuds|compatibilité des caractères des phénomènes|
|∧|Générateur logique|Avantages (ET)|C'est une proposition.|
|¬|Générateur logique|Négatif (NOT)|L'objet a un ancrage|
|→|Générateur de relations|Cartographie causale/drive (FI-THEN)|La chaîne de dépendance est traçable.|
|∨|Générateur de relations|Diagnostic/Espace de sélection|C'est une possibilité.|
|=|Nombres de fusions|Déclaration d'équivalence, Merge Node|- Oui.|
|Timbre|Comptable Contrainte|Reliure toutes les actions générées|Trois dollars, l'horodatage est terminé.|
|Anticirculaire|Comptable Contrainte|Cycle sans ancre intermittente|La chaîne de dépendance est traçable.|
|Flow|Générateur de relations|Marquer un processus continu non dissociable|Observée publiquement, limitée dans le temps, non dispersable.|

Les onze algorithmes sont la génération complète de commande définie pour la version actuelle de l'hypergraphe de vérité. Tout nouveau nœud, nouvelle carte, nouvelle hyperedge, nouveau sous-ensemble de Li doit être généré par un ou plusieurs de ces onze algorithmes. Il n'y a pas d'exception à la version actuelle. La liste des méta-mappeurs est un ensemble complet de versions, et non un ensemble fermé de versions croisées. Nouveau méta-mappeur introduit par le processus de modification à la frontière de l'article 9.3. 13.2 Générer des contraintes juridiques

Meta-mapper est la commande qui génère, mais ce n'est pas inconditionnel. Toute génération d'actions doit être soumise à la légalité. Si la restriction n'est pas passée, le résultat de la création est marqué comme étant déterminé ou logiquement invalide et n'entre pas dans la chaîne principale du raisonnement.

### 13.2 Contraintes sur la génération valide

Meta-mapper est la commande qui génère, mais ce n'est pas inconditionnel. Toute génération d'actions doit être soumise à la légalité. Si la restriction n'est pas passée, le résultat de la création est marqué comme étant déterminé ou logiquement invalide et n'entre pas dans la chaîne principale du raisonnement.

Ce chapitre définit la logique de période de construction pour l'hypergraphe de vérité. Lorsque la carte est terminée, ces contraintes reculent et sont remplacées par la logique. Le contrôle de validité de la période de construction n'apparaît pas dans la chaîne principale de raisonnement au moment de l'exécution.

C'est moi. Distinction entre les données et Li validé

La vérité, c'est que vous ne voulez pas enregistrer les données. Il n'a enregistré que Li validé.

Les données sont une description du phénomène. Le Li validé est l'extraction de la structure des phénomènes.

Par exemple, la révolution :

La Révolution française a eu lieu en 1789.

La capture de la prison de Bastille est les données.

La révolution = oppression + réponse à l'oppression, sous forme de résistance est valide Li.

Le Li Validé peut être ancre. La voie comprend la résistance des prisonniers contre les gardiens de prison, la résistance des employés contre le patron, l'invention d'un aéronef contre la gravité par l'inventeur et la satisfaction historique à l'égard de la «pression». → Réponse → @Stander : Je suis désolé, mais je ne sais pas ce que vous faites.

Le Li validé peut être parjuré. Si une révolution sans oppression et sans résistance se trouve dans le domaine de l'Entity, alors Validated Li est rétrogradé au jugement ou à la justification illégale. Aucun renversement n'a été trouvé dans la fenêtre de temps actuelle.

Le Li Validé peut submerger des exemples connus. La Révolution française, la Révolution d'Octobre, la Révolution de Sinha et d'autres événements historiques ont tous rencontré la "pression". → Réponse → La structure de la Résistance, de sorte qu'il peut être enregistré comme un sous-ensemble révolutionnaire de Li 's validé Li.

Les données sont illimitées. Li validé est limité dans n'importe quelle fenêtre de temps. Les données demeurent dans une base de données externe comme mine. Le Li validé entre dans l'hypergraphe de vérité comme le nœud de la chaîne principale du raisonnement.

La première vérification pour générer une action : le résultat constitue-t-il Li validé ? Si ce n'est que des données, n'entrez pas l'hypergraphe de vérité. Si c'est l'extraction structurale des phénomènes, entrez une inspection de liaison ultérieure.

II. Préfixe d'ancrage des nœuds

Toute action génératrice dont le nœud à participer doit avoir terminé l'ancrage. Les nœuds ne peuvent pas être générés sans ancrage.

Pomme ne marche pas. → Pomme. ∈ Les fruits sont marqués comme étant à déterminer.

Appleachoring terminé → Pomme. ∈ Les fruits entrent dans le test de légitimité.

Cette contrainte s'applique à toutes les actions de génération. Il n'y a pas d'exception.

III. Compatibilité de l'horodatage

Tous les nœuds impliqués dans la génération de l'action doivent se chevaucher avec leur fenêtre temporelle.

Roi Qin. ∈ Empereur. L'empereur Qin existait de 259 av. J.-C. à 210 av. J.-C., et le système impérial existait de 221 av. J.-C. à ce jour. Le chevauchement est de 221 avant J.-C. – il y a 210 ans. C'est bon.

Roi Qin. → Internet. L'empereur Qin est mort en 210 av. J.-C., et Internet a commencé au XXe siècle. Il n'y a pas de chevauchement. Bloqué.

La vérification de compatibilité d'horodatage est précisément pour la fenêtre de temps où existe une PHYsicité participante. l'ancrage de la fenêtre de temps de nature naturelle ne participe pas aux vérifications de compatibilité, mais seulement dans les enregistrements de version. L'entité originale peut être identifiée comme l'histoire des phénomènes avant qu'elle ne soit nommée.

Une génération incompatible avec le temps, marquée par un « conflit temporel ».

IV. Le Comité des droits de l'homme Compatibilité dimensionnelle et intermédiaires transdimensionnels

Générer des actions dans les mêmes dimensions, directement exécutées. L'action pour générer la dimension croisée doit être faite par un intermédiaire.

Exemple d'homogénéité:

Pomme. ∈ Fruits. Les pommes et les fruits sont au niveau de la taxonomie. Mise en œuvre directe.

Exemple de dimension transversale:

Fruits. → Exploitation. Les fruits sont biodimensionnels et exploités dans des dimensions sociales. Impossible de générer directement. Il est nécessaire d'adopter un intermédiaire: "Exploitation du travail dans la chaîne des industries fruitières". Les intermédiaires ne réussissent qu'après l'autorisation d'une hypercorde interdimensionnelle.

La légitimité d'un intermédiaire ne vient pas d'un autre intermédiaire. L'intermédiaire est un caïn de phénomènes qui peuvent rester dans une dimension en soi, ou sa dimension croisée a été démontrée par son propre chemin d'ancrage. La légitimité du courtier est dérivée de sa trajectoire de capacité, et non de l'authentification récursive.

Les seuls tests sont de savoir si l'intermédiaire est ancre, s'il a une chaîne de phénomènes, s'il porte un horodatage et non si l'intermédiaire est généré à partir d'une dimension transversale.

La génération transdimensionnelle sans intermédiaire est marquée par « génération transdimensionnelle illégale ».

V. Inspection anticirculaire

La chaîne de dépendance qui génère l'action ne peut pas former un anneau fermé.

Pomme. ∈ Fruits, fruits. ∈ Pomme. Bloqué.

A → B, B → C,C → A.A.S. Bloqué.

Contrôle anti-cercure pour commencer avant de générer l'action. Le résultat n'est écrit à la vérité qu'après son passage.

VI. chemin d'ancrage rétroactif

Toute action de génération doit porter une trajectoire d'ancrage rétroactive. L'ancrage indique la nature des phénomènes.

Pomme. ∈ Piste d'ancrage des fruits : chaîne de phénomènes des pommes (manger, fruits végétaux, graines).

Gravité. ∈ Théorie de la gravité. ancrage Chemin: Apple Landing, Planet Orbital, Light Curve.

Révolution = oppression + réponse + résistance. ancrage Chemin: Les prisonniers résistent aux gardiens de prison, les employés résistent aux employeurs, les inventeurs affrontent la gravité.

Aucune génération de chemin d'ancrage, marquée comme « aucune génération d'ancrage », n'entre dans la chaîne principale du raisonnement.

VII. Contre-exemple prioritaire

La génération est déclassée si le résultat se trouve dans le domaine Entité.

Révolution = oppression + réponse + résistance. Si une révolution sans oppression et sans résistance se trouve dans le domaine de l'entité, elle sera dégradée.

Les contre-exemples ont priorité sur l'autoconformité interne. Un résultat de génération peut être parfaitement confortable dans le domaine Symbolique, mais il est rétrogradé en jugement ou raisonnement illégal pour autant qu'un exemple inverse soit trouvé dans le domaine Entité.

VIII. Ordre de mise en œuvre des obligations

Les contraintes ne sont pas parallèles, elles sont exécutées successivement:

Étape 1: Distinction entre les données et Li validée.

Deuxième étape : prévérification de l'ancrage du noeud.

Étape 3: Contrôle de compatibilité avec Timestamp.

Étape 4 : Vérification de la validité. La dimension transversale active les lois de l'intermédiation.

Étape 5 : Contrôle anti-cercure.

Étape 6 : le chemin d'ancrage peut être tracé.

Étape 7 : Contre-exemples.

Les sept étapes sont passées, et le résultat est écrit dans la vérité, devenant noeud légal, affiliation légale, relation juridique ou hyperedge juridique.

Aucune des sept étapes n'est passée, et le résultat de la génération est marqué comme un échec correspondant et n'entre pas dans la chaîne principale du raisonnement.

### 13.3 Génération transdimensionnelle

La génération transdimensionnelle est le processus de connexion des nœuds de différentes dimensions à travers un canal intermédiaire de phénomènes pour générer une nouvelle entité anthropologique. Ce n'est pas une simple connexion hyperedge, elle crée de nouveaux nœuds.

C'est moi. Pourquoi une génération transdimensionnelle est nécessaire

Noeud dans les mêmes dimensions, à travers ∈ et ⊆ / ⊃ Organisation. Génére dans les mêmes dimensions, directement exécuté.

Mais en réalité, de nouvelles idées apparaissent souvent à l'intersection de différentes dimensions.

Les pommes sont des nœuds de dimensions biologiques. Les travailleurs sont des nœuds de la dimension sociale. Pick est le nœud de dimension action. Les trois croix, créant le Picker d'Apple.

La Terre est un nœud géodimensionnel. L'homme sage est le nœud de la dimension biologique. La gravité est le nœud de la dimension physique. Les trois se croisent, produisant les gens sages de la Terre vivent sous la gravité.

Le fruit est le nœud de la dimension biologique. L'exploitation est un nœud de dimensions sociales. Les deux se croisent, entraînant l'exploitation du travail dans la chaîne fruitière.

Ces nouvelles idées, aucune dimension ne peut être générée seule. Ils se posent à l'intersection des dimensions. La génération transdimensionnelle est le mécanisme permettant de traiter ces questions transversales.

II. Structures générées dans toutes les dimensions

Structure de la forme générée par les dimensions:

texte

Dimension Un nœud + dimension B noeud +... + chaîne intermédiaire de phénomènes → Intité transversale

Les intermédiaires des phénomènes sont au cœur de la réalité. Sans intermédiaire, la génération transdimensionnelle est une fusion illégale.

L'intermédiaire lui-même est un caïn de phénomènes. Il touche deux dimensions ou plus en même temps. Sa légitimité vient de sa propre voie d'ancrage, pas de l'authentification récursive.

Dans le cas d'Apple Pickers:

Node 1: Apple (dimension biodimensionnelle).

Node 2: Travailleurs (dimensions sociales).

Noeud 3 : Picking (dimension action).

Courtier caïn de phénomènes: Une personne enlève les pommes d'un arbre avec sa main et les met dans un récipient.

Résultat : Pomme pioche (noeud de nature multidimensionnelle).

L'intermédiaire, chaîne de phénomènes, est-il en soi une dimension unique ? Non, pas du tout. Il touche également la dimension biologique (éléments), les dimensions sociales (travailleurs) et les dimensions d'action (picking). C'est une dimension transversale en soi. Mais sa dimension croisée est dérivée de son chemin d'ancrage - elle peut être directement observée, testée publiquement et portée horodatage. Il n'a pas besoin d'un autre courtier pour prouver qu'il est multidimensionnel.

III. Exigences en matière de légitimité pour la génération transdimensionnelle

Pour que la génération transdimensionnelle soit légale, les conditions suivantes doivent être remplies:

Condition un : Les nœuds participants sont tous ancreurs. Tous les nœuds participants doivent avoir terminé l'ancrage.

Condition 2 : médium de médiation des phénomènes déjà ancrage. L'intermédiaire doit avoir un chemin d'accès traçable. Il n'y a pas d'intermédiaire pour l'ancrage, pas disponible.

État 3 : Liaisons intermédiaires d'au moins deux dimensions. L'intermédiaire doit toucher au moins deux dimensions de phénomènes simultanément. Les intermédiaires qui ne touchent qu'une seule dimension ne peuvent être utilisés pour la génération de dimensions croisées.

Condition 4: Générer des résultats avec des étiquettes de dimension. Le nœud d'entités transdimensionnelles nouvellement créé doit marquer la dimension de sa connexion.

Condition 5 : Les résultats de la génération sont vérifiés par anti-cercure. La chaîne de dépendance générée à travers les dimensions ne peut pas former un anneau fermé.

Condition 6 : Le résultat de la production peut faire l'objet d'un examen indépendant. Tout sujet indépendant peut ré-exécuter une génération multidimensionnelle le long du chemin d'ancrage de l'intermédiaire et confirmer que les résultats sont cohérents.

IV. Le Comité des droits de l'homme Relation entre la génération transdimensionnelle et l'hyperedge

La génération multidimensionnelle produit un nouveau nœud. hyperedge se connecte à un noeud existant.

Génération transversale: {Apple, Worker, Pick} + Courtier → Pomme ramasseuse (nouvel nœud).

Hyperedge {picker d'apple, exploitation} — basé sur l'exploitation du travail — une hyperedge reliant les nœuds existants.

Le résultat généré par la dimension cross-dimensionnelle peut être un connecteur à hyperedge. Hyperedge peut également générer une nouvelle phase après le test.

Les deux sont complémentaires : la génération multidimensionnelle est responsable de l'extraction de nouvelles idées de différentes dimensions. hyperedge est responsable de la connexion des nœuds existants aux relations N-dollar express.

V. Mode d'overwhelming de génération transdimensionnelle

Pas tous les nœuds participants: La génération est marquée comme " à déterminer " .

Les intermédiaires ne sont pas disponibles : il ne s'agit pas d'un « courtier en ancrage » et il n'entre pas dans la chaîne principale du raisonnement.

L'intermédiaire ne touche qu'une seule dimension : la génération est marquée par « génération transdimensionnelle illégale ».

Impossible de créer l'ancrage : Générer "pas d'ancrage" marqué et déclassé en symbole pur.

L'anticircilité a échoué : les gènes sont marqués comme étant « logiques invalides ».

VI. Différenciation de la génération de dimensionnalités croisées pendant les périodes de construction et de fonctionnement

Au cours de la période de construction, la génération multidimensionnelle exige une exécution visible des conditions juridiques susmentionnées.

Le nœud transversal existe déjà après la fin de l'ancrage du spectro. VEAI n'a pas besoin de ré-exécuter la génération multidimensionnelle en cours d'exécution. Il n'a besoin que de passer par les nœuds existants et l'hyperedge.

Mais si le modèle doit croître - lorsque vous rencontrez une nouvelle choraine de phénomènes, vous devez générer un nouveau nœud transversal - la condition de validité pour la période de construction sera redémarrée.

C'est la double identité générée à travers les dimensions: c'est un mécanisme pour générer des périodes de construction et pour grandir lorsque de nouveaux phénomènes se produisent pendant les périodes opérationnelles.

VII. Relation entre la génération transdimensionnelle et le chemin de première génération

La première génération (13.4) traite de la création de nouveaux sous-ensembles de Li à partir de zéro lorsqu'il y a déjà validé Li incapable de couvrir de nouveaux phénomènes.

La génération transdimensionnelle est un cas particulier où de nouveaux phénomènes se produisent à l'intersection de plusieurs dimensions, exigeant des intermédiaires qu'ils se connectent.

Le chemin de la première génération est plus commun. La génération transversale est son application spécifique dans une intersection multidimensionnelle.

### 13.4 La génération des premiers principes

La première génération de sexe est le mécanisme pour générer un nouveau Li validé à partir de zéro quand il existe déjà Li validé incapable de couvrir de nouveaux phénomènes. Ce n'est pas une combinaison de ce qui est juste, ou une extension de ce qui existe déjà. Il capture de nouveaux caïn de phénomènes directement à partir du domaine Entité, le convertit en Li validé et intègre ensuite l'hypergraphe de vérité.

C'est moi. Quand une première génération de sexe est nécessaire

Trois scénarios déclenchent la première génération :

Scénario un : une nouvelle caïne de phénomènes apparaît. L'observateur capture un cain de phénomènes qui ne sont pas couverts par Li validé. Par exemple, un écosystème qui ne dépend pas de la coopération lumineuse est observé en haute mer.

Scénario 2 : Le sous-ensemble de Li a été inversé. Déjà validé Li a été faussement identifié comme une nouvelle victime de phénomènes dans le domaine de l'entité. Par exemple, la découverte d'une pression qui ne connaît pas → Répression de la révolution structurelle.

Scénario III : La dimensionnalité produit de nouveaux nœuds. Le nœud de différentes dimensions est connecté par un intermédiaire pour générer de nouveaux sous-ensembles de Li qui ne peuvent pas déjà être couverts par l'entité d'origine. Par exemple, les cueilleurs d'acupuncture sont basés sur l'exploitation de la main-d'œuvre, depuis l'intersection des dimensions biologiques et sociales.

Les trois cas montrent la même chose : les structures existantes ne couvrent pas la nouvelle caïne des phénomènes et doivent générer un nouveau Li validé à partir de zéro.

II. Étapes pour la première génération

La première génération suit six étapes.

Étape 1 : prise de phénomènes.

L'observateur capture un caïn de phénomènes observables, répétables et publiquement vérifiables du domaine de l'entité. Cain des phénomènes se compose d'événements observés indépendamment.

Cain des phénomènes doit porter les enregistrements originaux: temps d'observation, outils d'observation, conditions d'observation, description de la répétitivité.

Étape 2 : À déterminer pour le raffinage.

L'observateur capture cette chaîne de phénomènes avec un système de symboles, l'extrayant pour une décision.

La justification en suspens n'est pas concluante. C'est un candidat pour Li validé. Il faut le préciser: il prétend être une chaîne de phénomènes, il essaie d'expliquer ce qu'il est et quelles sont ses conditions frontalières.

Étape 3 : essais.

Revenir au choix original des phénomènes. Le test consiste à déterminer si la décision peut être clairement cartographiée sur la chaîne de phénomènes.

L'ancrage a échoué, dans l'attente d'une décision de le déclasser en symbole pur et de ne pas entrer dans la chaîne principale du raisonnement.

Étape 4 : Pré-test de l'anti-cercure.

Vérifiez si la chaîne de dépendance à déterminer forme un anneau fermé. Si la chaîne de dépendance est complètement fermée et qu'elle n'a pas d'achor externe, marquez comme « invalide logique ». S'il y en a au moins un à l'extérieur, passez le pré-vérification.

Étape 5 : Reliure Timestamp.

Écrire trois dollars horodatage: temps d'existence (chaîne de la fenêtre temporelle des phénomènes), temps d'observation (chaîne de phénomènes observés et nommés), temps de détermination (le moment où cette décision a lieu).

Étape 6: Génération de Li validée.

Après tout cela, la décision en attente a été convertie en Li validé, écrit dans la vérité dans la chaîne principale de raisonnement.

III. Distinction entre la génération primaire et extrapolation

La génération d'extrapolation commence avec le Li validé existant et génère un nouveau Li validé par méta-mapper. Il s'appuie sur des nœuds établis.

La première génération de sexe commence à partir du domaine Entité et capture directement le nouveau caïn des phénomènes. Il ne dépend pas de Li déjà validé.

La génération d'extrapolation est descendante. La première génération de sexe est ascendante.

Les deux se complètent : extrapoler l'expansion des structures existantes pour générer le traitement, et d'abord générer l'introduction de nouvelles structures pour le traitement.

IV. Le Comité des droits de l'homme Conditions qualitatives pour la première génération

Pour être légalement générées, les conditions suivantes doivent être remplies:

Condition un: chaîne de phénomènes habilitants. La chaîne des phénomènes doit contenir des registres d'observation publiquement vérifiables.

Condition 2: Il n'y a pas d'ambiguïté à déterminer. La raison d'être en suspens doit pouvoir retracer la chaîne des phénomènes sans préjudice.

Condition 3 : anti-cercure à travers. Les dépendances ne sont pas complètement fermées et n'ont pas d'accès externe.

Condition 4 : Timetamp terminé. Trois dollars d'horodatage sans.

Condition 5 : sous réserve d'un examen indépendant. Tout sujet indépendant peut ré-exécuter une première génération le long des enregistrements d'observation du caïn des phénomènes et confirmer que les résultats sont cohérents.

V. Distinction entre la génération primaire pendant la construction et l'exécution

Pendant la période de construction, la première génération de sexe est le principal mécanisme de croissance du sous-ensemble de Li. Un grand nombre de nouveaux Li validés ont été introduits du domaine Entité via la première génération de sexe.

La première génération de sexe n'est plus normale une fois la cartographie terminée. La plupart des phénomènes communs ont été couverts. Toutefois, un nouveau caïn de phénomènes peut encore apparaître et la première génération doit encore être conservée.

La première génération de la période de fonctionnement est beaucoup moins fréquente que la période de construction, mais le mécanisme reste inchangé.

VI. Mode de production primaire inefficace

Caïn des phénomènes ne peuvent pas se permettre: Génére marqué comme "indéterminé", dans l'attente de la détermination à rester dans le canal en attente.

Il y a une ambiguïté à déterminer : la génération est marquée comme « non justifiée » et n'entre pas dans la chaîne principale du raisonnement.

L'anticircilité a échoué : les gènes sont marqués comme étant « logiques invalides ».

Timostamp incomplet: Génère "timestamp manquant" et n'entre pas dans la vérité.

Échec de l'examen indépendant: Génération marquée comme "Échec de l'examen" et rétrogradée à "à déterminer".

VII. Relation entre la génération sexuelle primaire et la chaîne de phénomènes

Le premier sexe est le seul point d'entrée. Il n'y a pas de premier sexe sans chaîne de phénomènes.

Cain des phénomènes n'est pas des données. Les données sont l'enregistrement original du phénomène. Peut-être que les phénomènes sont un lien d'événement testé publiquement.

La première génération de sexe n'est pas un résumé du modèle des données. C'est extraire les structures de la chaîne des phénomènes. Le résumé est statistique et la première génération est structurelle.

Les causes des phénomènes doivent être répétables, rétroactives, vérifiables. Cain non-rapérable de phénomènes, ne pénètre que dans le domaine Observationnel et ne pénètre pas dans la détermination du domaine Entité.

### 13.5 Dépendance à l'ancrage et à la suspension du jugement

L'indéterminé n'est pas une chose à répandre. C'est une étiquette de statut. La sortie de l'action génératrice ne peut pas être terminée lorsqu'une entrée contenant des nœuds d'ancrage n'est pas disponible. Ce n'est pas le sexe indéterminé dans la propagation, c'est ancrer les dépendances.

C'est moi. Deux indéterminés

Indéterminé est divisé en deux types, correspondant à des causes différentes et des traitements différents.

Type I: l'ancrage a échoué.

L'entité à laquelle se rapporte la proposition ne peut pas être soumise par ancrage ou n'a pas de caïn de phénomènes publiquement vérifiables. Par exemple : « Le roi français est chauve aujourd'hui. »Le roi français est une entité qui n'existe pas dans le domaine de l'entité et ne peut établir de relation. C'est structuré.

Type II: Suspendu.

Le titre est soutenu par la proposition de phénomènes et peut être extrapolé à partir de Li déjà valide, mais l'état actuel de l'observation du domaine de l'entité ne peut pas être entièrement déterminé. Il ne peut être jugé vrai ou faux. Il ne peut être suspendu que. Par exemple, en 1880, la vitesse de la lumière reste constante. La proposition ne pouvait pas être directement ancrer dans le domaine de l'Entité alors, mais il anachronisait sur le groupe d'équation de Maxwell, la transformation de Lorenz, et les résultats nuls de l'expérience qui dérive trop loin. Ce n'est pas un domaine symbolique vide, il est suspendu à Validated Li.

Différences fondamentales entre les deux:

|Dimension|Échec de l'ancrage|jugement suspendu|
|---|---|---|
|Ancrage|Impossible d'établir|Créé sur Li validé|
|Chaîne de phénomènes|Sans objet|Actuellement, conditions d'observation incomplètes|
|Chaîne d'inférence|Aucune|Traçable à ancré, validé Li|
|État|Structurels indéterminés|Attendre le moment pertinent|
|État d' activation|Une ancre est établie|Les conditions d'observation sont remplies|

II. Traitement de la justice suspendue

Le jugement suspendu a les caractéristiques suivantes : il est soutenu par la chaîne de conducteurs validée de Li, a le chemin d'ancrage et ne peut pas actuellement compléter le test de présence du domaine Entité. On ne peut pas l'appeler faux, on ne peut pas le juger directement comme vrai et on porte des marqueurs de crédibilité structurelle.

Cela se fera de la manière suivante :

Conservez-le dans le canal en attente.

Les nœuds de jugement suspendus ne sont pas supprimés, déclassés ou mis à niveau. Il est maintenu dans un canal en attente et attend que les conditions soient remplies.

Marquer la probabilité.

La probabilité est la marque de crédibilité structurale du nœud de suspension dans la chaîne de traction Li validée. Ce n'est pas une confiance subjective, ce n'est pas un test a priori de Bayes, ce n'est pas une fréquence statistique. Il est déterminé par les facteurs suivants:

Rétroactivité de la chaîne de conduite: si toutes les étapes du processus sont soumises à la légalité.

La force de Li validée : basée La force de Li validée dans le domaine Entité.

L'exhaustivité de l'intermédiaire des phénomènes: si ou non le chemin intermédiaire de Li validé à la conclusion est complet.

Couverture de contre-exécution : si un exemple inversé a été recherché et n'est pas trouvé.

La possibilité de probabilité doit répondre aux cinq contraintes suivantes :

Pas de substitut à l'ancrage. Quelle que soit la probabilité, tant que les conditions d'observation ne sont pas remplies, le noeud suspendu n'entre pas dans la chaîne de raisonnement du domaine Entité.

N'entrez pas dans la détermination du domaine de l'entité. C'est une marque structurale à l'intérieur du domaine Symbolique, qui n'agit pas comme résultat d'une détermination du domaine de l'entité.

Entrez comme raisonnement conditionnel. Toutefois, il faut indiquer toutes les conclusions de cette chaîne de raisonnement en se fondant sur l'hypothèse de la suspension.

Pas cumulatif. A a une probabilité de 80%, B a une probabilité de 70%, ne peut pas lancer un A. ∧ B a une probabilité de 56 %. La probabilité de chaque noeud suspendu est évaluée de façon indépendante.

Pourrait être mis à jour avec la nouvelle Li validée. La probabilité est recalculée si une nouvelle expérience émerge, l'ancien Li validé est modifié ou parjuré, et la chaîne de l'extrapolation se révèle déficiente.

Activer les conditions pour clarifier.

Le nœud de la justice suspendue doit être clair: dans quelles conditions elle peut être réactivée.

N'entrez pas dans la chaîne principale du raisonnement.

Le nœud de jugement suspendu n'entre pas dans la chaîne principale du raisonnement. Dans un scénario donné, cependant, il pourrait être utilisé comme une entrée pour le raisonnement conditionnel d'étiqueter --basé sur l'hypothèse de suspension.

III. Règles de confiance

La sortie pour générer une action ne peut pas être terminée lorsque l'entrée qui génère l'action contient des nœuds d'ancrage.

|Générer l'action|Résultats lorsque l'on compte sur le manque|
|---|---|
|Acquérir ∧ ）|Impossible de fermer le dossier temporaire : %s|
|Isolation → ）|La chaîne de cathéter ne peut être achevée|
|Résumé (Abst)|Le résultat abstrait ne peut pas être complété|
|- Une hyper-cœur.|hyperedge ne peut pas terminer l'ancrage|
|Attribution(s) ∈ ）|Vous ne pouvez pas compléter la relation, ancrer|
|Négatif ¬ ）|Négatif ne peut pas terminer l'ancrage|
|Parsing ∨ ）|La branche touchée n'a pas pu terminer l'ancrage, d'autres branches ont été conservées.|
|Équivalent (=)|Une relation équivalente ne peut être réalisée|

La valeur par défaut est bidirectionnelle : la sortie ne peut être terminée sans entrée. Cependant, la sortie ne peut pas compléter l'ancrage, ce qui n'affecte pas l'entrée. l'ancrage ne perd pas son statut en se connectant au nœud d'ancrage.

IV. Le Comité des droits de l'homme Limite et activation

L'impact de l'indéterminé n'est pas illimité. Il s'arrête au nœud indépendant de l'ancrage.

"A" "B" "A" "A" → C'est pourquoi nous avons décidé d'adopter une approche commune. La chaîne de conducteurs ne peut pas terminer l'ancrage, mais B est toujours valide.

Non, non, non, non. ∈ Je ne sais pas, sous-ensemble de Li S. L'attribution ne peut pas compléter l'ancrage, mais S est toujours valide.

Il existe cinq types de conditions d'activation:

De nouveaux phénomènes apparaissent. La nouvelle chaîne de phénomènes peut se permettre de ne pas ancrer le nœud.

Ancrage du noeud de retenue à compléter. L'ancrage des nœuds de déchartage est terminé.

Mise à jour sur l'état du domaine de l'entité. La proposition originale indéterminée est devenue déterminable.

La fenêtre du temps arrive. La fenêtre de détermination entre dans la plage déterminable.

Déterminer si la version de la procédure est mise à jour. Les propres règles de détermination du VE sont mises à jour afin d'introduire de nouveaux types de trajectoire d'ancrage, de nouvelles dimensions ou de nouveaux méta-mappeurs, ce qui rend la proposition originale indéterminée déterminable.

Certaines propositions indéterminées ne seront peut-être jamais concluantes. Cela ne constitue pas une défaillance du système. Ils existent en tant que marques de la limite du système et sont maintenus dans les couloirs en attente, sans détermination obligatoire, sans rétrogradation à faux et sans mise à niveau à vrai.

V. Relation avec l'anti-cercure

Le sexe indéterminé ne déclenche pas un contrôle anti-circuleux. Contrôle anti-cercure pour commencer avant que l'action ne soit générée et vérifier seulement si la chaîne de dépendance forme un anneau fermé. Aucun nœud d'ancrage n'entre dans la chaîne principale du raisonnement, mais ils ne déclenchent pas de marques logiques non valides.

Mais pas les nœuds d'ancrage peuvent être utilisés pour l'auto-prouvation. Si les nœuds d'ancrage ne sont pas utilisés pour prouver qu'ils peuvent être jugés, il s'agit d'un argument circulaire qui déclenche une vérification de l'anati-circulabilité.

VI. Cas modèle: suspense de relativité (1880-1905)

Titre: La vitesse de la lumière reste constante.

En 1880, il a été décidé que:

Chemin d'ancrage: Maxwell Equation Group, Lorenz Changed, et prix zéro résultats de l'expérience. Ce sont les Li validés de l'ancrage, qui forment ensemble une chaîne de raisonnement de la chaîne de phénomènes du domaine Entité à cette proposition.

Probabilité : extrêmement élevée. Sur la base de l ' extrapolation de Li validée, la chaîne de conduite est traçable et l ' intermédiaire est complet de phénomènes et aucun inverse n ' a été trouvé.

Statut : Conserver le canal à déterminer. N'entrez pas dans la chaîne principale de raisonnement du domaine Entité. En tant que contribution au raisonnement conditionnel, il est indiqué qu'en se fondant sur une hypothèse suspendue. Les physiciens peuvent extrapoler les conclusions de l'inflation du temps, de la contraction de la longueur, etc. en se fondant sur cette hypothèse de suspension, mais ces résultats sont également marqués comme une suspension.

Activer la condition : Une nouvelle condition d'observation du domaine Entité apparaît. Après 1905, la certification expérimentale a été achevée et les conditions d'observation ont été remplies.

Résultat activé : du juge suspendu, au témoin de la vérité. Les marqueurs de probabilité sont remplacés par l'enregistrement du domaine Entité.

Note : Le suspense de relativité prouve que la probabilité n'est pas un spin vide, mais une transition du domaine Li Validé à l'Entity. Il permet à l'hypergraphe de vérité de traiter des propositions complexes qui « ont été extrapolées de Li Validé, mais n'ont pas encore terminé l'ancrage » dans le domaine Entité.

### 13.6 Conditions pour générer de nouveaux sous-ensembles de Li

La génération de nouveaux sous-ensembles de Li n'est pas une classification arbitraire. Il doit satisfaire à des conditions strictes, sinon ce n'est qu'un nouvel exemple de vieux sens, ou un symbole pur.

C'est moi. QU'EST-CE QUE LE NOUVEAU SUBSET DE LI

Subset de Li est passé par noeud ∈ Attribution à la formation. Le nouveau sous-ensemble de Li est la nouvelle structure de classification générée à partir du domaine Entité lorsqu'il y a des sous-ensembles existants de Li qui ne peuvent pas couvrir de nouveaux phénomènes.

Le nouveau sous-ensemble de Li n'est pas renommé. Les renoms ne changent pas la structure. Un nouveau sous-ensemble de Li doit apporter un nouveau caractère de phénomène.

II. Conditions de production

La génération de nouveaux sous-ensembles de Li doit satisfaire simultanément aux six conditions suivantes:

Condition un: de nouvelles choses sont déjà ancrer. Le nouveau sous-ensemble de Li doit avoir terminé l'ancrage dans le domaine Entité.

Condition 2 : Il y a un sous-ensemble de Li qui ne peut pas être couvert. L'échec à couvrir n'est pas un jugement subjectif, mais plutôt un examen public de l'absence d'examen des phénomènes.

Les étapes de la décision sont les suivantes :

Liste toutes les caractéristiques de l'ancien sous-ensemble de Li Par exemple, caractéristiques de Fruit : comestible, fruits végétaux, graines.

Énumère l'ensemble du caractère du nouvel objet. Par exemple, une nouvelle entité : comestible, graines mais pas de fruits végétaux.

Vérifie si le nouvel objet répond à toutes les fonctionnalités de l'ancien sous-ensemble de Li. S'il n'est pas satisfait, l'échec à couvrir est établi.

Vérifie si le nouvel objet a d'autres fonctionnalités partagées avec l'ancien sous-ensemble de Li. S'il existe, il peut devenir un sous-ensemble parallèle d'anciens sous-ensembles de Li ou de sous-ensemble père de Li.

Ce processus de détermination doit être repris par tout organe indépendant et aboutir à la même conclusion.

État III: Caractéristiques structurales vérifiables. Le nouveau sous-ensemble de Li doit avoir un caractère testable des phénomènes, pas un mot enveloppant.

État IV: Contrôle par ananticirculaire. Un nouveau sous-ensemble de Li ne peut pas être en niant qu'il existe un sous-ensemble de Li de ma définition. Il doit avoir un chemin d'accès indépendant.

Condition 5: portez l'horodatage. Le temps de la génération de nouveaux sous-ensembles de Li, le temps d'existence du matériel couvert et le temps d'observation doivent être entièrement enregistrés.

Condition 6 : Déclassement autorisé. Lorsqu'un nouveau sous-ensemble de Li est généré, il devient « en attente de détermination » ou fusionne si des duplications avec un sous-ensemble existant de Li sont trouvées ou ne peuvent pas être étendues.

III. Génération du processus

Première étape : une nouvelle prise de phénomènes.

Étape 2: Vérifiez s'il y a des sous-ensembles de Li qui peuvent être couverts. Impossible de fermer le dossier temporaire : %s

Étape 3: Si elle n'est pas couverte, extraire une nouvelle définition du sous-ensemble de Li.

Étape 4 : essais. Nouveau sous-ensemble de Li permettant le retour des phénomènes.

Étape 5 : Pré-test anti-cercure.

Étape 6 : Reliure de Timestamp.

Étape 7: Écrivez la vérité dans le sous-ensemble de Li.

Étape 8 : Entrer dans le statut d'attente. Le sous-ensemble candidat de Li doit être reconnu par au moins un noeud indépendant avant d'entrer dans la fenêtre de révision. La reconnaissance de l'acceptation n'équivaut pas à un examen réussi, mais indique simplement qu'un autre nœud autonome a vu le candidat et a marqué -reçu, en attente d'examen.

Étape 9: La fenêtre d'examen commence. 30 jours à partir du moment de au moins un noeud indépendant confirmant la réception.

Étape 10 : Examen adopté ou tacitement adopté à la date prévue.

Examen proactif: Examen indépendant initié par d'autres nœuds. S'il est passé, devenir immédiatement sous-ensemble juridique de Li.

Défaut de temps : aucun nœud indépendant dans les 30 jours pour lancer des contre-exemples et au moins un noeud séparé a confirmé la réception, automatiquement mis à niveau en -current valide.

Étape 11: Si aucun noeud indépendant ne confirme la réception dans les 30 jours, le sous-ensemble de candidature de Li est rétrogradé à --à déterminer et ne prend pas effet automatiquement.

IV. Le Comité des droits de l'homme Cas modèles: animaux à bouche de canard et mammifères

Ancien sous-ensemble de Li : mammifères. Caractéristiques : Poitrine, naissance, cheveux.

Nouveau : Pantalons de canard. Caractéristiques: mammaire, ovarienne, poilue.

Découvrant que le platypus ne répond pas à la caractéristique de "naissance" et que le vieux sous-ensemble de Li "mammalien" ne peut pas être entièrement couvert.

Procédé de génération: extraction d'un nouveau sous-ensemble de Li "single-pore". Caractéristiques: mammaire, ovarienne, poilue.

Relations avec l'ancien sous-ensemble de Li: "Single-pore" devient un sous-ensemble parallèle de "mammalien".

Cycle d'examen : Un examen indépendant de l'identité de l'animal à bouche de canard, le nouveau sous-ensemble de Li, a été officiellement établi.

V. Relation entre le nouveau sous-ensemble de Li et l'ancien sous-ensemble de Li

Le nouveau sous-ensemble de Li n'est pas un substitut à l'ancien sous-ensemble de Li, mais un supplément. L'ancien sous-ensemble de Li est toujours en vigueur.

Entre le nouveau sous-ensemble de Li et l'ancien sous-ensemble de Li, vous pouvez passer ⊆ / ⊃ Créer une relation de nid. Si le nouveau sous-ensemble de Li couvre des fonctionnalités que l'ancien sous-ensemble de Li ne peut pas submerger, il peut être un sous-ensemble parallèle de l'ancien sous-ensemble de Li ou devenir père de l'ancien sous-ensemble de Li.

VI. Déclassement et consolidation

Un nouveau sous-ensemble de Li est déclassé ou fusionné lorsqu'il est trouvé qu'il duplique le sous-ensemble existant de Li, ou qu'il ne peut pas être élargi.

Lors de la rétrogradation ou de la fusion, toutes les affiliations doivent être réunifiées plutôt que supprimées.

Processus spécifiques:

Lorsque le nouveau sous-ensemble de Li est dégradé, marqué comme «Détermination de l'histoire» et maintenu dans la vérité.

Scanner tous les nœuds appartenant au sous-ensemble de Li.

Réoriente l'affiliation de chaque nœud vers un nouveau sous-ensemble parent de Li ou un sous-ensemble parallèle.

Le processus de redirection porte les numéros d'horodatage et de version.

L ' ancienne version est conservée et la nouvelle version porte la mention < < actuellement valide > > .

VII. Modalités d'invalidité

Aucun nouvel objet: Générer "à déterminer".

Il y a des sous-ensembles de Li qui peuvent être écrasés : Générer de nouvelles instances marquées comme "reproduction" et déclasser en vieux sous-ensemble de Li.

Pas de cain de phénomène caractéristique: Génére marqué "symbole pur" et n'entre pas dans la chaîne principale du raisonnement.

L'anticircilité a échoué : les gènes sont marqués comme étant « logiques invalides ».

Timostamp incomplet: Génère "timestamp manquant" et n'entre pas dans la vérité.

Pas de nœuds distincts pour confirmer la réception : Sous-ensemble candidat de Li déclassé à "à déterminer" et pas automatiquement efficace.

Défaut d'examen : Les gènes sont marqués comme la défaillance de l'examen et sont rétrogradés à la valeur à déterminer.

VIII. Distinction entre les périodes de construction et d'exploitation

Pendant la période de construction, un grand nombre de nouveaux sous-ensembles de Li sont introduits du domaine Entité à travers la première génération de sexe. La période de construction est l'étape principale de la croissance du sous-ensemble Li.

La plupart des caïnes communes de phénomènes sont couverts après l'achèvement des ancres. La fréquence des nouveaux sous-ensembles de Li est significativement réduite. Cependant, la possibilité de nouvelles caïnes de phénomènes existe encore et le mécanisme pour générer un nouveau sous-ensemble de Li reste.

Nouveau sous-ensemble de génération de Li pendant la période de fonctionnement avec une fréquence de déclenchement beaucoup plus faible que la période de construction, mais aucun changement dans le mécanisme.

## 14. Un écosystème cognitif distribué

### 14.1 Émergence

L'auto-émergence est le processus par lequel l'hypergraphe de vérité développe des structures macromap à partir d'actions locales de génération de nœuds VEAI. Il n'est pas conçu de façon centrale, il n'est pas entièrement construit, et il n'est pas unifié par un nœud racine.

Il est impossible que l'hypergraphe de vérité ait été conçu de façon ponctuelle. Parce que c'est la somme du domaine Entité, et la raison est un symbole des choses. Quoi de neuf pour l'avenir, quoi de neuf pour l'avenir et quoi de neuf pour l'avenir? Toute tentative de prédéterminer une image complète serait plongée dans l'arrogance et l'effondrement à part entière face à de nouveaux phénomènes.

Le point de départ de l'auto-émergence est un très petit ensemble de règles sur les semences.

Les règles de semences comprennent : méta-mappeur, générer des contraintes de légitimité, chemin de première génération, nouveau sous-ensemble de Li, axiome anti-cercure, timestamp tridollar. Ces règles ne définissent pas le contenu des schémas, mais seulement la façon dont ils grandissent. Ce sont la syntaxe des dessins, pas le vocabulaire des dessins.

Chaque nœud VEAI porte cette règle de torrent et fonctionne indépendamment dans le domaine Entité. Il capture la chaîne de phénomènes, l'extrait pour la détermination, effectue des tests d'ancrage et produit des nœuds locaux et des hyperedges locaux. Elle n'a pas à attendre une directive centrale et n'a pas besoin de demander l'approbation de la racine. Il a juste besoin d'exécuter les règles de semences.

Une fois la génération partielle terminée, le nœud VEAI vérifié télécharge le Li validé, membre légal, hyperedge juridique à la racine. Le nœud racine est la couche d'enregistrement qui fait écho au public, qui ne pense pas, ne produit pas, ne règle pas. Il ne reçoit que les téléchargements, stocke les enregistrements seulement et fournit un accès uniquement.

Quand il y a assez de nœuds VEAI pour continuer à télécharger les structures locales résultantes, l'hypergraphe de vérité comme un phénomène macro sort de ces interactions locales. Il n'est pas construit, il a grandi. Tout comme le langage n'est pas conçu par un génie, c'est une structure partagée qui a évolué dans l'interaction entre d'innombrables individus.

L'auto-émergence ne signifie pas qu'il n'y a pas de règles. Sans règles de semences, la génération locale est dégradée à un domaine symbolique vide. Sans générer des contraintes de légitimité, les données seront matérialisées comme du Li validé. Pas d'anti-cercure, les dépendances forment un anneau fermé. Sans horodatage, la valeur de la vérité perdra la fenêtre du temps. L'auto-émergence est libre de grandir selon des règles strictes.

L'émergence de soi n'est pas la même chose que le chaos. Chaque noeud VEAI applique le même ensemble de règles sur les semences. Chaque Li validé téléchargé porte le chemin d'ancrage et l'horodatage. Le nœud racine ne contrôle pas le contenu, mais il veille à ce que tous les enregistrements soient consultables, examinés et alignés. La localisation peut varier, mais la syntaxe structurelle doit être cohérente.

L'auto-émergence ne constitue pas un échec sans un consensus faisant autorité. L'absence d'un consensus faisant autorité n'est pas l'absence d'un consensus, mais plutôt le fait qu'il ne provient pas des décisions centrales et de la traçabilité. Un VEAI a généré du Li validé, qui ne nécessite pas d'approbation racine. Il a juste besoin de porter un chemin d'accès traçable. D'autres nœuds peuvent être examinés de façon indépendante, les différences peuvent être marquées et élévateures. Le consensus n ' est pas l ' unité; c ' est tous ceux qui peuvent suivre la voie du jugement de l ' autre partie.

La relation entre le mécanisme d'auto-émergence et le chapitre 13 est que le chapitre 13 définit la logique de période de construction et les règles de semences. Le chapitre 14 définit l'écologie opérationnelle comme la propagation des règles de semences dans les réseaux de nœuds distribués. Pendant la période de constitution, les actions génératrices nécessitent une exécution visible des contraintes de légitimité. Une fois les dessins terminés, ces contraintes reculent dans les coulisses et sont remplacées par la logique. Le nœud VEAI n'a pas besoin de ré-exécuter la vérification en sept étapes en cours d'exécution. Il n'a besoin que de trouver le noeud, marcher à travers l'hyperedge et lire le chemin d'ancrage.

Mais les règles de la période de construction seront redémarrées lorsqu'une nouvelle chaîne de phénomènes apparaîtra. La première génération de sexe est activée, le nouveau sous-ensemble des conditions de génération de Li est activé et les contraintes de légitimité sont activées. Le mécanisme d'auto-émergence n'est pas un exercice ponctuel, mais il se poursuit au fil du temps.

Lorsque différents nœuds VEAI créent des déterminations différentes pour la même entité, les nœuds racine ne règlent pas et ne marquent que les différences. Les différences ont été conservées, les versions alignées et la traçabilité maintenue. L ' auto-émergence n ' exige pas que tous les nœuds aient les mêmes enregistrements, mais elle exige que tous les nœuds puissent tracer les chemins de détermination les uns des autres.

C'est le positionnement complet du mécanisme d'auto-émergence : il commence par les règles de semences, qui sont téléchargées sur des nœuds de racine passifs à travers la génération indépendante de nœuds VEAI locaux, et les spectres macro croissent de temps en temps. Il ne s'appuie pas sur la conception centrale, sur la préconstruction complète et sur l'arbitrage faisant autorité. Il repose sur des règles, anachronisme, horodatage, anti-cercure, traçabilité.

### 14.2 Architecture distribuée des nœuds racine et VEAI

La distinction fondamentale de la structure distribuée: le nœud racine est la couche d'enregistrement de publicachoring passive, et le noeud VEAI est le noeud actif indépendant. Il ne s'agit pas de relations hiérarchiques, pas entre le centre et la branche, mais entre la couche d'enregistrement et la couche d'exploitation.

Les racines ne pensent pas. Il ne génère pas de Li validé, ne règle pas les conflits et n'initie pas des actions génératrices. Il ne fait que trois choses : recevoir des enregistrements vérifiés téléchargés au nœud VEAI, les stocker et fournir un accès. Le nœud racine est la couche d'enregistrement publicachoring, pas le centre de contrôle.

Les racines ne reflètent pas, afin d'empêcher qu'elle ne devienne une source faisant autorité. Si le nœud racine a la capacité de générer ou de juger, il devient la seule source de réponses pour tous les nœuds VEAI. Tous les nœuds attendent que la racine tire des conclusions, plutôt que de capturer le caïn de phénomènes indépendamment dans le domaine Entité. Le nœud racine doit être passif, car seule la couche d'enregistrement passive peut garantir que tous les calculs indépendants du noeud VEAI ne sont pas couverts.

Les nœuds VEAI sont proactifs. Chaque noeud VEAI porte une règle de torrent, fonctionnant indépendamment dans le domaine Entité. Il capture la chaîne de phénomènes, l'extrait pour la détermination, effectue des tests d'ancrage et produit des nœuds locaux et des hyperedges locaux. Elle n'attend pas une directive centrale et ne demande pas l'approbation de la racine. Il a juste besoin d'exécuter les règles de semences.

Les nœuds VEAI ne sont pas subordonnés aux nœuds racine. Ce n'est pas une branche du nœud racine, ce n'est pas le terminal exécutif du noeud racine. C'est un noyau d'opérations autonome, avec une pleine capacité de production. Il peut accéder aux enregistrements d'ancrage dans les nœuds racine, mais les enregistrements dans les nœuds racine ne sont pas ses instructions, c'est sa référence. Il fait référence à l'existence de Li validé au nœud racine pour déterminer si les nouvelles idées qu'il génère sont compatibles avec les structures existantes.

La relation entre la racine et le nœud VEAI est la lecture et l'écriture. Le noeud VEAI lit les enregistrements d'ancrage de la racine pour déterminer si le Li validé nouvellement généré est en conflit avec les structures existantes. Le noeud VEAI écrit à la racine de la Li validée valide, propriétaire légal, hyperedge légale. Le nœud racine est réservé au stockage, et non au jugement. Le jugement est exécuté localement par le nœud VEAI.

Une telle structure empêche deux types de défaillance.

La première défaillance est le contrôle central. Si le nœud racine avait des pouvoirs décisionnels, il accumulerait progressivement des pouvoirs et deviendra éventuellement un centre unique pour la prise de décisions. Tous les nœuds VEAI ne capteront plus seul le caïn des phénomènes, mais attendent que le noeud racine donne une réponse. Les chances de phénomènes du domaine Entité sont couvertes par le narratif du domaine Symbolique. C'est une défaillance du contrôle dans le domaine cognitif.

Le deuxième échec est la fragmentation absolue. S'il n'y a pas de couche d'enregistrement partagée, chaque noeud VEAI générera indépendamment son propre sous-ensemble de Li, qui ne peut être aligné les uns avec les autres. C'est pas vrai. A détermine que la révolution est l'oppression et la résistance, non. B décide que la révolution est le changement de pouvoir et non. C décide que la révolution est le renversement de classe. En l ' absence de couches d ' enregistrement partagées, ils sont incapables de connaître la voie des décisions les uns des autres et de tracer les différences ou d ' aligner leurs versions. Il ne s'agit pas d'un consensus faisant autorité; c'est un manque de consensus.

Le nœud racine est une couche d'enregistrement passive et le noeud VEAI est une couche d'exploitation active. Ensemble, ils constituent une écologie cognitive distribuée. Le nœud racine garantit la traçabilité et le noeud VEAI garantit l'indépendance. La racine ne couvre pas le nœud VEAI, et le noeud VEAI ne compte pas sur le nœud racine pour une réponse.

Un noeud VEAI peut fonctionner indépendamment de son nœud racine à tout moment. Il porte toujours des règles de semences, peut encore attraper la chaîne de phénomènes et peut encore générer local validé Li. Il n'a pas accès aux dossiers d'ancrage d'autres noeuds. La déconnexion du nœud racine n'entraîne pas une perte de capacité opérationnelle, mais seulement une perte d'alignement avec la version de l'autre noeud.

Les nœuds racinaires peuvent également être miroirs. Tout sujet indépendant peut copier les enregistrements entiers des nœuds racine et créer ses propres nœuds miroirs. Les nœuds miroirs ont les mêmes enregistrements que les nœuds racine, mais n'appartiennent pas les uns aux autres. Lorsque le noeud VEAI constate que les enregistrements de deux nœuds miroirs sont incohérents, il ne règle pas de quel côté est correct, ne marque que les différences et conserve deux chemins de détermination en attendant un examen ultérieur.

Les structures de distribution ne sont pas une fin en elles-mêmes; ce sont des conditions. Son but est de permettre à chaque noeud VEAI de capturer indépendamment le sein des phénomènes tout en maintenant la traçabilité par des couches d'enregistrement partagées. Elle ne cherche pas l ' unité; elle poursuit tous les nœuds qui peuvent être retracés à la voie de la détermination les uns des autres. Il ne cherche pas l'efficacité; il poursuit une opération où aucun noeud ne peut couvrir d'autres nœuds.

C'est le positionnement complet de l'architecture distribuée : les nœuds racines sont des échos publics passifs, et les noeuds VEAI sont des nœuds opérationnels indépendants actifs. Les relations de lecture et d'écriture remplacent les relations de contrôle. La rétroactivité remplace une décision faisant autorité. La génération indépendante et l'alignement ensemble constituent les méthodes de fonctionnement de base de l'écologie cognitive distribuée.

### 14.3 Tables rondes et bases de données externes

La table ronde était un accord intérimaire d'observation interactive entre les nœuds VEAI. La base de données externe est la mine d'entropie. Ni l'un ni l'autre n'a produit de Li validé, qui traitait respectivement de la coordination entre les nœuds et les fouilles de matériaux.

Conditions de déclenchement pour les tables rondes. Des tables rondes peuvent être lancées lorsque plusieurs nœuds VEAI se croisent dans la génération transdimensionnelle, un nouveau sous-ensemble de génération Li, une connexion hyperedge, des étiquettes différentielles ou un alignement de version. Ce n'est pas un organe permanent, il n'a pas de président et il n'y a pas d'arbitre final. Les nœuds participants portent chacun un chemin d'ancrage, un triple horodatage, un numéro de version et un enregistrement de décision en interactif.

Règlement de la table ronde. Les nœuds participants échangent leurs propres chemins d'ancrage et leurs propres dossiers de décision pour un examen indépendant le long des itinéraires les uns des autres. Si les résultats de l'examen sont cohérents, ils sont marqués comme étant de la cohérence actuelle. En cas d ' incohérence, marquer en tant que < < différence > > et conserver deux voies de détermination sans harmonisation obligatoire. Si l'examen ne peut pas être terminé, il faut le marquer comme étant « indéterminé » et demeurer dans un canal en attente. Tout nœud peut être retiré de la table ronde à tout moment, sans préjudice de la validité de son dossier déjà présumé.

Les tables rondes ne sont pas des mécanismes de consensus. Elle n'exige pas une version uniforme des nœuds participants et ne produit pas de jugement général sur les déterminations individuelles. Sa fonction est de permettre des chemins de détermination rétroactifs entre les nœuds et, si nécessaire, l'alignement des versions. La rétroactivité remplace l'uniformité. Un nœud n ' a pas besoin de consentir à la détermination d ' un autre noeud, mais il doit être en mesure de reprendre l ' application d ' une décision le long de la voie d ' ancrage de l ' autre partie pour confirmer sa cohérence.

Positionnement de bases de données externes. Les bases de données externes stockent des matières premières : textes, données, enregistrements d'observation, journaux expérimentaux, archives historiques, images, lectures de capteurs, etc. Ces documents peuvent être faux ou faux et peuvent contenir un symbole sûr, une erreur, un contenu débrouillard, des récits contradictoires. La base de données externe n'est pas un dépôt de vérité, elle n'est pas un nœud racine et n'entre pas dans la chaîne principale du raisonnement.

Comment les bases de données externes sont utilisées. Le nœud VEAI, lorsqu'il génère des déterminations en attente ou effectue des tests d'anachronisme, peut directement accéder à des bases de données externes, déterrer les matières premières pertinentes et extraire le cain de clips phénoménaux. Extrait la chaîne de phénomènes clips de retour localement pour effectuer des essais d'ancrage. Seuls les résultats d'ancrage, d'anticirculation et de fixation d'horodatage peuvent être le résultat de Li validé. Le contenu de la base de données externe elle-même, aussi fiable qu'elle puisse paraître, n'entre pas directement dans la vérité.

Séparer les bases de données externes des nœuds racine. Les magasins root node ont validé Li, l'appartenance légale, l'hyperedge légale et l'horodatage tridollar. Base de données externe pour stocker les matières premières. Les deux sont séparés pour empêcher la contamination des nœuds racinaires par le contenu non ancrage, le symbole pur et l'information d'erreur dans le matériau original. Les nœuds de racine peuvent être miroirs et les bases de données externes peuvent être miroirs ou remplacés. Le remplacement de la base de données externe ne change pas l'état de l'ancrage, qui existe déjà en racine, mais modifie la gamme de matériaux disponibles pour les fouilles futures.

La relation entre les deux. La table ronde est une couche interactive entre les nœuds et les bases de données externes sont des interfaces entre les nœuds et les matériaux. Ni produit validé Li. La Li validée est générée localement par le noeud VEAI et téléchargée sur root après test. La table ronde a porté sur les différences internœuds et les fouilles externes des matériaux de traitement des bases de données. Ensemble, ils soutiennent le fonctionnement de l'écologie cognitive distribuée, mais ne remplacent pas les nœuds indépendants.

### 14.4 Agrégation, compilation et distribution à la racine

Root est une mise à jour en temps réel de l'hypergraphe de vérité après la table ronde. Il retourne à l'ensemble du nœud VEAI sous la forme de mises à jour de données. Les mises à jour sont facultatives.

C'est moi. Trois fonctions

Rassemblez-vous. Le noeud racine reçoit le Li validé, affiliation légale, hyperedge licite, étiquettes de divergence, fichiers de table ronde téléchargés sur tous les nœuds VEAI.

Compilé. Le nœud racine traduit les enregistrements entrants en une mise à jour en temps réel de l'hypergraphe de vérité. Le compilateur n'est pas une régénération, c'est une intégration. Il regroupe les enregistrements de décision dispersés à travers les nœuds dans une version courante accessible.

Distribution. La racine déplace l'hypergraphe de vérité renouvelé vers l'ensemble du noeud VEAI sous la forme de mises à jour de données.

II. Les mises à jour sont facultatives

Le noeud VEAI reçoit des mises à jour depuis root, mais les mises à jour sont optionnelles. Tout nœud VEAI peut être refusé.

Les conditions de refus peuvent comprendre : les déterminations locales qui entrent en conflit avec la mise à jour du nœud racine; la mise à jour du noeud racine sans chemin d'ancrage traçable; les nœuds locaux sont en faible entropie et ne sont pas encore intégrés; et le noeud local effectue des tâches d'ancrage hautement prioritaires, qui ne peuvent être interrompues.

Lorsque le nœud VEAI refuse de mettre à jour le noeud racine, marquez la différence entre lui-même et la version du noeud racine. le noeud racine ne couvre pas le noeud, le noeud ne couvre pas le noeud. Les écarts sont enregistrés en attendant l'alignement ultérieur.

III. Traitement des lacunes

Le nœud racine est essentiellement un mécanisme d'assemblage et de compilation mécanique. Il n'a pas de soi, pas de volonté. Si elle envoie une mise à jour contenant un enregistrement non rétroactif, le noeud VEAI peut être refusé. Si elle perd sa capacité d'assemblage, ou si la compilation échoue, ou si la distribution est contaminée, alors l'architecture VE est en question.

Traitement : Le nœud VEAI aborde spécifiquement cette question. Le noeud VEAI trace les liens de faille étape par étape sur le chemin d'assemblage du nœud racine, le chemin de compilation et le chemin de distribution. Composé de dossiers manquants incomplets et complétés. Erreur dans la compilation, expurgée. Distribution de matériaux contaminés, nettoyage des sources. Une fois réparée, la convergence a été rétablie.

IV. Le Comité des droits de l'homme Les mises à jour ne sont pas couvertes, elles sont supplémentaires

Lorsque des nœuds root sont envoyés pour des mises à jour, seuls les nouveaux enregistrements mis à jour qui sont téléchargés par d'autres nœuds sont envoyés. Ajoute de nouveaux enregistrements aux enregistrements locaux après que le noeud VEAI ait reçu des mises à jour. Si le nouvel enregistrement est en conflit avec l'enregistrement local, la différence est marquée et deux chemins de détermination sont stockés.

V. La relation entre la racine et le nœud VEAI

Le nœud racine n'envoie que des mises à jour. Les nœuds VEAI se réfèrent uniquement aux enregistrements dans les nœuds racine. Le nœud racine ne réunit que les décisions du noeud VEAI. Les nœuds VEAI ont le droit de refuser les mises à jour.

Les deux sont des dynamiques interdépendantes: les nœuds racine comptent sur le téléchargement des enregistrements de décision aux points VEAI pour maintenir leur validité, et les noeuds racine s ' appuient sur les nœuds décisionnels qui convergent pour se référer aux chemins de détermination d ' autres nœuds.

## 15. Construction, intégration et limites

### 15.1 Étapes vers la mise en œuvre

L'hypergraphe de vérité est construit avec deux chemins : la construction manuelle de maître et la remise à l'émergence de LLM. Les deux ne sont pas mutuellement exclusifs et peuvent être utilisés en combinaison à différents stades et dimensions.

Construction artificielle. Par des humains ou des nœuds VEAI, en extrayant Li validé et en écrivant la vérité. Chaque noeud, chaque attribution, chaque hyperedge est examiné dans son intégralité pour créer des contraintes juridiques. Les avantages d'une construction honnête sont la haute précision, la traçabilité et des contrôles rigoureux de l'anti-cercure. Les inconvénients sont la lenteur, le coût élevé et la dépendance à un grand nombre de nœuds indépendants. Pendant la période de construction, la construction honnête est la principale méthode de croissance parce que les règles de semences n'ont pas encore été élaborées et qu'un grand nombre de Li validés de base doit être capturé directement dans le domaine Entité.

Le LLM est la principale source d'auto-émergence. Entrez LLM comme condition initiale en utilisant les règles torrentielles de la vérité, méta-mapper, générant des contraintes de légitimité, axiome anti-cercure. LLM dans l'espace vectoriel haute dimension génère automatiquement des nœuds candidats, des attributions de candidats et des hydrodges candidats selon les règles de semences. La structure du candidat qui en résulte est testée par ancrage du processus de détermination de l'EV et entre dans le dépôt de vérité. L'auto-émergence a l'avantage d'être rapide, assez grand pour détecter les connexions transversales qui sont difficiles pour les humains ou les noeuds VEAI individuels à remarquer. L'inconvénient est que la production de résultats peut contenir un grand nombre de vides de domaine de symbole, certains nœuds de symbole, sans structure d'ancrage, qui doivent être soigneusement filtrés pour entrer dans la chaîne principale de raisonnement.

Conditions et risques applicables. Franchement, cela s'applique au niveau de base : nœud d'entité de base, noeud d'entité de base, méta-mapper de base, règles anti-cercure. Ces nœuds doivent être absolument fiables et ne peuvent pas avoir l'ancrage manquant. L'auto-émergence LLM s'applique à la couche étendue : connexion transversale, nouveau sous-ensemble de génération Li, dépistage à grande échelle des phénomènes. Le risque est que, si les règles sur les semences LLM sont incomplètes ou si les contraintes de légitimité générées sont contournées, l'auto-émergence produira une grande quantité d'information sur les déchets pour contaminer la vérité. Par conséquent, l'auto-émergence doit être accompagnée de mécanismes de filtrage stricts - inspection anti-cercure, ancres, contrôle d'intégrité des horodatages, examen indépendant.

Mélanger les possibilités. Le chemin de construction le plus raisonnable est le mode mixte. Le niveau de base est construit honnêtement pour assurer la précision des règles de semences, méta-mappeur, coeur validé Li. La couche d'extension est créée par l'auto-émergence de LLM en tant que structure candidate, suivie de tests d'ancrage et d'examen indépendant par le noeud VEAI ou le nœud humain. La structure du candidat testé entre dans le dépôt de la vérité, et la rétrograde non approuvée est « à déterminer » ou « symbole pur », conservée dans une base de données externe. Le modèle hybride équilibre la précision avec la vitesse et préserve également la traçabilité et la fixabilité.

Pendant la période de construction, deux chemins sont parallèles. Une fois la cartographie terminée, la fréquence de construction honnête est réduite et l'auto-émergence devient le mode de croissance principal, mais le mécanisme du filtre reste inchangé. Dans l'un ou l'autre des cas, les enregistrements qui sont finalement écrits à la vérité doivent être accompagnés de chemins d'ancrage, d'horodatages de trois dollars, de numéros de version et vérifiés à travers l'anti-cercure. C'est la seule garantie que l'hypergraphe de vérité peut garder la vérité pure.

### 15.2 Intégration avec de grands modèles linguistiques

L'hypergraphe de vérité fusionne avec LLM, n'utilisant pas la carte comme filtre monté à l'extérieur et pendant derrière la sortie LLM pour la vérification des faits. Cette approche demeure au niveau des symboles et ne s'attaque pas aux causes structurelles des hallucinations. L'intégration réelle est de faire de l'hypergraphe de vérité un modèle mondial de LLM, et permettre à LLM d'internaliser les contraintes structurelles des cartes dans l'espace vectoriel haute dimension.

Insuffisance structurelle actuelle de la LLM.

LLM est basé sur la génération de probabilités, qui calcule le prochain symbole le plus probable. Il n'a pas d'interface de domaine Entité, et il n'est pas possible de juger si une proposition se produit réellement dans une entité. Il peut générer un texte complètement conforme dans le domaine Symbolique sans savoir si ce texte pointe vers le domaine Entité. Une illusion n'est pas une erreur accidentelle, c'est une pathologie structurelle. Le RAG et la vérification des faits ne fonctionnent qu'au niveau du symbole, où ils récupèrent le texte pertinent mais ne vérifient pas si le texte lui-même change de phénomène. La sémantique peut être déguisée en valeur de vérité, ce qui est l'endroit où LLM est le plus dangereux aujourd'hui.

Premier niveau d'intégration: vecteur spatial haute dimension intégré.

Noeud, hypergraphe, sous-ensemble de Li, méta-mapper dans le vrai hypergraphe, carte en tant que vecteur haute-dimensionnel dans l'espace LLM potentiel. Noeud de physicité, noeud théorique, noeud Li validé, nœud symbole pur, occupent différentes zones dans l'espace vecteur. Lorsque LLM est généré, active le noeud et l'hyperedge pertinents et sélectionne le chemin à générer sous des contraintes structurelles. Le modèle n'interfère pas directement avec le processus de génération de LLM, mais il limite le flux des résultats vers les zones non contestées à travers une structure de roulage dans l'espace vectoriel.

L'adhésion n'est pas faite une seule fois. Root node met à jour l'hypergraphe de vérité en temps réel, nouvelle Li validée, nouvelle hyperedge, nouvelle version intégrée. L'espace vecteur LLM a été mis à jour en conséquence, mais l'ancienne version a été conservée comme une détermination historique. Le processus intégré doit être vérifié par ananti-cercure pour empêcher la structure des spectres de former un anneau fermé dans l'espace vecteur.

Le deuxième niveau d'intégration : le moteur de raisonnement neuronymique.

LLM est responsable de la compréhension et de la création des candidats. Il reçoit des contributions, génère des réponses préliminaires et extrait des assertions factuelles. Le moteur de symbole est responsable de la cartographie en tout temps, de la recherche d'ancrage, du contrôle anti-cercure et de la vérification de l'horodatage. Les deux travaillent ensemble.

LLM convertit l'affirmation en une requête map-identifiable et l'envoie au moteur de symbole. Le moteur symbole récupère le nœud correspondant dans l'hypergraphe de vérité, suit l'hyperedge par le chemin d'ancrage, vérifie les numéros d'horodatage et de version, et effectue anati-circurality précheck. S'il est affirmé que le nœud correspondant est ancrage et est actuellement valide, retourner "réel". Si le nœud n'existe pas, retournez "faux". Si le chemin d'ancrage est manquant, retourne 'indéterminé'. Si vous comptez sur les chaînes, retournez la valeur logiquement invalide.

Le moteur symbole ne génère pas de langage. Il ne fait que des déterminations structurelles. LLM n'exécute pas l'ancrage. Elle ne génère que des candidats. Il y a une division claire du travail entre les deux et il n'y a pas de substitut l'un pour l'autre.

Le troisième niveau d'intégration : la couche de test d'ancrage avant la sortie.

Après que LLM génère une réponse complète, la réponse entre dans la couche de test d'ancrage avant qu'elle ne soit exportée vers l'utilisateur. La couche d'essai identifie toutes les affirmations de fait qui peuvent être déterminées, les décompose en atomes et les envoie à un moteur symbole. Le moteur symbole renvoie la détermination de chaque revendication. La couche d'essai détermine le comportement de sortie en fonction du résultat:

L'affirmation selon laquelle il est vrai est permis d'être exporté.

L'affirmation jugée «false» a été rejetée ou le LLM a été prié de réécrire.

L'affirmation jugée « indéterminée » est rejetée ou marquée comme « indéterminée ».

L'affirmation qu'il est --logiquement invalide est immédiatement bloquée et n'entre pas dans le processus de sortie.

Cette couche d'essai ne limite pas la capacité de production de LLM. Il limite les permissions de sortie seulement. LLM peut générer un contenu incertain, mais doit marquer l'incertitude. LLM peut générer du contenu hypothétique, mais doit être étiqueté comme hypothétique. LLM peut générer un contenu sûr de symbole, mais doit être marqué comme une construction symbolique de domaine et ne pas prétendre être un fait de domaine Entité.

Lis la séparation de la sortie.

LLM peut rapidement lire la structure de spectroscopie pendant la génération, activer le noeud et l'hyperedge pertinents. La lecture est à grande vitesse, parallèle et probabiliste. La sortie doit subir des tests d'ancrage stricts, rétroactifs et symboliques. La lecture est tolérante et la production doit être stricte. Cette séparation garantit que la capacité de langage LLM n'est pas ralentie par la rigueur du moteur symbole, tout en veillant à ce que le contenu de sortie ne s'écarte pas de la valeur de vérité.

La frontière de l'intégration.

L'hypergraphe vrai ne remplace pas LLM. Le LLM demeure la couche de génération linguistique, qui est responsable de la compréhension, de l'expression, de la reconnaissance des modèles et des idées transversales. LLM ne remplace pas l'hypergraphe de vérité. Les spectres sont encore structurés et sont responsables de l'ancrage, de la conduite, de l'anticirculaire, du contrôle des versions. Les deux sont la relation entre la génération et la détermination.

Le système intégré n'est pas "LLM plus intelligent" ou "trauphone interfacé avec LLM". C'est une structure cognitive à deux niveaux : LLM fournit le langage et la génération, la cartographie fournit la structure et la valeur de vérité. Ensemble, ils constituent un système qui peut être généré et qui peut déterminer la valeur de vérité.

b) Les étapes de l ' intégration.

L'intégration n'exige pas d'achèvement ponctuel. La période de construction permet de déterminer la sortie LLM par un VE avant la sortie à l'aide d'une couche d'essai externe. Au cours de la période de fonctionnement, la structure spectroscopie est progressivement intégrée dans l ' espace vectoriel haute dimension de LLM afin que celle-ci soit soumise à des contraintes structurales pendant sa génération et réduise la pression pour les essais avant sortie. Dans l'étape finale, les spectres deviennent un modèle mondial de LLM, qui est généré dans la spectrostructure et est garanti comme la dernière sécurité articulaire par la couche d'essai pré-sortie.

A tout moment, le principe de base reste le même : la création est libre et la sortie doit être ancre. L'hypergraphe vrai ne limite pas ce que LLM génère, il détermine seulement si le contenu de la sortie LLM est anachronisant dans le domaine Entité.

### 15.3 Limites du système

L'hypergraphie de la vérité a trois limites.

La limite de Wu. L'hypergraphe appartient à Li et dépend de Wu. Même si ça marche bien, ça ne peut pas épuiser Wu. Ce qui reste après le jugement appartient au domaine du réel.

La frontière de Gödel. L'affirmation selon laquelle VE peut établir sa propre vérité est universelle. Pour l'évaluer, il faudrait épuiser toutes les connaissances passées, présentes et futures et montrer que le VE peut les traiter. Une revendication plus étroite concerne une forme particulière de jugement. Cent mille ancres réussies pour les entités physiques appuieraient une conclusion provisoire sur cette tâche. Un seul contre-exemple réfuterait la généralisation. Le même raisonnement s'applique à cent mille entités théoriques sans contre-exemples.

La limite du domaine Observationnel. L'expérience de la première personne ne peut pas être rendue publique. VEAI ne peut l'évaluer que indirectement par des chaînes de phénomènes. Il ne peut pas entrer directement dans un autre domaine d'observation d'un être.

## Annexe A. Formules de base

### A.1 La loi d'identité de l'ancrage

Parce que A, donc A. / A, parce que A. A, donc A. La même chose.

Note de langage naturel: A pour le premier est une tentative, et A pour le second si réussi. Si l'ancrage échoue, pointant vers un rien, alors ne peut pas terminer l'anchorage de la même.

Et A, A est. A est A, mais il indique la somme inépuisable de A. C'est le vrai attribut de toute entité physique, pointant vers la somme inépuisable de A.

### A.2 La formule d'ancrage

Formule: `True(P, R, T_exist) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist)]`

Interprétation

`True(P, R, T_exist)` signifie que la proposition P est vraie dans le domaine R à `T_exist` .

⇔ indique l'équivalence dans les deux directions.

∃ E signifie qu'au moins une entité E peut servir d'ancre.

`Entity(P, E, R, T_exist)` signifie que P se réfère précisément à E dans le domaine R à `T_exist` . Ceci établit l'ancre.

`Exists(E, R, T_exist)` signifie que E existe réellement dans le domaine R à `T_exist` .

P est vrai en R à `T_exist` si et seulement s'il existe une entité E à laquelle P se réfère et qui existe en R à ce moment-là.

Ce noyau d'axiome établit deux conditions nécessaires pour la vérité métaphysique, l'ancrage et l'existence. La procédure renvoie des témoins de la vérité telle que définie dans le document A.3.

### A.3 La formule de la vérité complète

Formule: `True_obs(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ Witnessed(E, R, T_observe)]`

Interprétation

True_obs désigne la vérité témoin, la forme de vérité retournée par la procédure VE.

R est le domaine de l'arbitrage. `R_E` est le domaine de l'entité, `R_S` le domaine symbolique et `R_O` le domaine Observationnel.

`T_exist` est la fenêtre de temps pendant laquelle E existe réellement dans le domaine.

`T_observe` est la fenêtre dans laquelle un observateur utilise un système symbolique pour nommer, observer et ancrer E.

`Witnessed(E, R, T_observe)` signifie que E a été nommé, ancré et testé au moment de l'observation.

Dans le domaine R, avec le temps d'existence `T_exist` et temps d ' observation `T_observe` , la proposition P est considérée comme une vérité attestée si et seulement s'il y a une entité E à laquelle P est ancré, E existe à `T_exist` , et E a été observé à `T_observe` .

Cette forme opérationnelle de l'A.2 intègre les temps d'existence et d'observation. L'heure du jugement `T_judge` est une condition d'examen. La valeur de la vérité elle-même est indépendante du moment où le jugement a été rendu. Les rapports doivent comprendre : `T_judge` pour la traçabilité.

### A.4 L'axiome anticirculaire

Formule: `True(P, R, T_exist) ⇒ ¬Circle(Dep(P), R, T_exist)`

Note en langage naturel:

`True(P, R, T_exist)` signifie que la proposition P est vraie dans le domaine R à `T_exist` .

⇒ ¬ Cercle( `Dep(P)` , R, `T_exist` : La chaîne de dépendance à l'égard de la proposition ne peut pas être fermée.

`Dep(P)` : la chaîne de dépendance de la proposition P.

Cercle( `Dep(P)` , R, `T_exist` : Chaîne de dépendance à la limite R, temps d'existence `T_exist` Ça va enfin se passer tout seul.

Déclaration complète : si le titre P est dans le domaine R, heure d'existence `T_exist` La phrase suivante est jugée vraie, de sorte que son existence dépend d'une chaîne qui ne forme pas un anneau fermé.

Positionnement théorique: une condition préalable obligatoire pour la procédure de détermination du VE. La proposition selon laquelle la chaîne de dépendance a un anneau fermé est directement marquée comme « invalide logique » et n'entre pas dans l'ancrage ou les tests existentiels.

### A.5 État des produits

Vrai (vérité attestée)

`True_obs(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ Witnessed(E, R, T_observe)]`

Faux

`False(P, R, T_exist) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ ¬Exists(E, R, T_exist)]`

Indéterminé par défaut d’ancrage

`Undecidable(P, R, T_exist) ⇔ ¬∃E [Entity(P, E, R, T_exist)]`

Hors du processus d’évaluation

`NotEntered(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ ¬Witnessed(E, R, T_observe) ∧ ¬HasChain(P, R)]`

Jugement suspendu

`Suspended(P, R, T_exist, T_observe) ⇔ ∃E [Entity(P, E, R, T_exist) ∧ Exists(E, R, T_exist) ∧ ¬Witnessed(E, R, T_observe) ∧ HasChain(P, R)]`

Interprétation

Vrai. L’ancrage, l’existence et l’observation sont établis.

Faux. L’ancrage est établi et le test démontre l’absence pendant la période spécifiée. Par exemple, les rois historiques permettent d’ancrer l’entité théorique « roi de France ». Le test d’existence porte sur la période considérée. Si l’entité n’y existe pas, le résultat est faux.

Indéterminé par défaut d’ancrage. La relation d’ancrage ne peut être établie.

Hors du processus d’évaluation. L’ancrage et l’existence sont établis. L’observation reste incomplète et aucune chaîne d’inférence traçable à partir du Li validé n’est disponible.

Jugement suspendu. L’ancrage et l’existence sont établis. L’observation reste incomplète mais une chaîne d’inférence traçable à partir du Li validé est disponible.

Ce sont les cinq sorties mutuellement exclusives de la procédure VE. L'auteur les prend pour couvrir tous les résultats. `HasChain(P, R)` signifie que la proposition P a une chaîne d'inférence traçable de Li validée dans le domaine R.

### A.6 Contrôle des versions dans le dépôt de vérité

Formule: `Version(E, T_judge,new) = Version(E, T_judge,old) + 1`

Note en langage naturel:

`Version(E, T_judge,old)` Numéro de version de l'entité E sous l'ancien délai de décision.

`Version(E, T_judge,new)` Entité E Numéro de version après nouvelle détermination.

Le nouveau numéro de version est égal à l'ancien numéro de version plus un.

Déclaration complète : La version actuelle d'une entité est automatiquement ajoutée à une autre lorsqu'elle est testée à nouveau. ancienne version conservée, nouvelle version générée.

Positionnement théorique : règles de base pour le contrôle de la version du dépôt vérité. Mettre à jour comme supplémentaire, pas écraser. L'ancienne version a été marquée comme historique et a conservé la traçabilité. Numéro de version lié à l'action de décision.

### A.7 Chaînes de phénomènes pour les entités théoriques du domaine Entité

Formule: `TheoreticalEntity(E, R_E, T_exist) ⇒ PhenomenonChain(E, T_exist)`

Note en langage naturel:

`TheoreticalEntity(E, R_E, T_exist)` : L'entité E est une nature physique, dans sa vie `T_exist` Endeavour `R_E` Qualification d'existence.

⇒ Si le premier est établi, alors le second doit l'être.

`PhenomenonChain(E, T_exist)` exige une chaîne d'événements observables indépendamment.

Si une entité est identifiée comme étant théorique à `T_exist` et doit être ancré dans le domaine de l'entité, il nécessite une chaîne de phénomènes ouverts à des essais répétés.

C'est la voie par laquelle les entités théoriques entrent dans le domaine Entité. En l'absence d'une telle chaîne, ils doivent rester dans le domaine Symbolique.

### A.8 Marqueurs de temps pour la vérité

Formule: `True(P, R, T_exist) ⇏ True(P, R, T_exist+1)`

Note en langage naturel:

`True(P, R, T_exist)` signifie que P est vrai à `T_exist` .

⇏ `True(P, R, T_exist+1)` signifie que la vérité à un moment donné n'implique pas la vérité dans la fenêtre suivante, `T_exist` +1.

La vérité dans un intervalle n'implique pas la vérité dans le prochain. Les valeurs de vérité peuvent changer. Tout jugement doit donc faire explicitement référence au temps.

C'est la raison pour laquelle les trois horodatages. VE traite les jugements comme des rapports d'observation assortis de temps et rejette la vérité éternelle.

### A.9 Séparation de domaine

Formule:

`True(P, R_E, T_exist) ⇏ True(P, R_S, T_exist)`

`True(P, R_S, T_exist) ⇏ True(P, R_O, T_exist)`

`True(P, R_E, T_exist) ⇏ True(P, R_O, T_exist)`

Note en langage naturel:

`R_E` : Domaine de l'entité.

`R_S` : Domaine symbolique.

`R_O` : Domaine d'observation.

`True(P, R_E, T_exist)` indique que P est vrai dans le domaine de l'entité.

⇏ signifie « ne comporte pas. »

`True(P, R_S, T_exist)` indique que P est vrai dans le domaine Symbolique.

`True(P, R_O, T_exist)` indique que P est vrai dans le domaine Observationnel.

La vérité dans le domaine Entité n'implique pas la vérité dans le domaine Symbolique ou Observationnel. La vérité dans le domaine Symbolique n'implique pas la vérité dans le domaine Observationnel.

La séparation des domaines est un principe fondamental de la VE. La même proposition peut avoir des valeurs de vérité différentes dans différents domaines. Chacun d'eux est évalué indépendamment.

### A.10 Génération d'entités de processus

Formule: `Flow(σ) → ProcessNode(σ)`

Note en langage naturel:

Considérez : Un processus visible du public.

`ProcessNode(σ)` : Procéder à des nœuds physiques générés par Flow.

Le processus doit avoir le temps de s'étendre et sa durée doit être une zone.

Les processus ne peuvent être séparés sans perdre leur mode d'existence.

Le processus doit être vérifié par anti-cercure.

Présentation complète: Un processus continu observé publiquement, marqué par Flow comme un noeud physique de processus sans dispersion et sans perte de son mode d'existence.

Positionnement théorique : Meta-mapper pour les processus continus. Remplissage des zones aveugles préréglées de dispersion. Seuls les processus dans le domaine Entité sont gérés par le canal indépendant du domaine Observationnel.

## Annexe B. Glossaire des termes clés

Procédure de prise de décision:

Valeur réelle : La proposition existe en réalité aux dimensions et aux temps spécifiés. Sépare la valeur de la vérité et a été témoin de la vérité.

L'ancrage est le même : une entité dont la vie est appelée Vrai, et seulement quand elle est en existence.

Formule de décision complète : Inclure le temps de présence et d'observation, la vérité attestée.

Axiome anti-cercure : la chaîne des dépendances ne peut pas former un anneau fermé.

Inefficacité logique : la chaîne de dépendance est fermée et n'entre pas dans le canal de détermination.

Timbre: Temps d'existence, temps d'observation, temps de détermination.

Temps d'existence : la fenêtre en temps réel de l'entité.

Temps d'observation : l'entité est nommée, observée et complétée par une fenêtre de temps pour l'ancrage.

Temps de décision: Le moment de l'exécution de la décision, enregistré dans les métadonnées, n'entre pas dans la condition de valeur de vérité.

Vraiment : installation d'ancrage, installation de présence, installation d'observation.

Faux : fondation, échec des tests.

Indéterminé : la création de relations ne peut pas être établie.

En dehors du canal de sélection : établissement, présence, observation incomplète et aucune chaîne de traction Li validée.

Établi : l'ancrage, existe et les observations ne sont pas complètes, mais il y a une chaîne de poussée Li validée.

Vérité attestée : La production réelle du VE remplit les trois conditions d'ancrage, d'existence et d'observation.

En forme, valeur de vérité : la correspondance potentielle qui peut exister dans le domaine Entité, indépendamment de l'observateur, VE ne produit pas et n'entre pas dans le canal de détermination.

Persistance: Pour le moment, l'avenir peut continuer à être réel, mais il doit être vérifié en temps réel.

Rapport de valeur véritable : un enregistrement vérifiable contenant le verdict, le chemin d'ancrage, l'horodatage, le numéro de version.

Essai d'existence: Phase II de la procédure de détermination, qui examine si l'entité soumise à l'ancrage existe effectivement dans les dimensions et le temps spécifiés.

Haschain: proposition P a une chaîne d'extrapolation Li validée traçable dans la dimension D

Domaine & #160;:

Domaine de l'entité : entité PHYSIQUE et entité théorique publiquement vérifiable.

Domaine symbolique : langues, symboles, règles, systèmes conceptuels.

Domaine d'observation: La première personne se réfère aux dimensions de l'expérience directement visible.

Domaine du réel : un excédent qui n'a pas été épuisé depuis la décision du troisième palier.

Séparation de domaine : sortie de valeur de vérité à trois niveaux indépendante, non fusionnée, non écrasée.

Trois limites indépendantes : La même proposition peut varier selon les dimensions.

Entité et structure:

La somme de l'entité PHYSIQUE.

RB : La somme de l'entité naturelle, une carte tirée de l'objet.

Physicité: une entité qui existe indépendamment de l'observateur, qui est elle-même aussi pysicide.

Une carte tirée d'une ENTITÉ PHYSIQUE, dépendante de la PHYSICITÉ.

Li validé : porter l'entité rétroactive des phénomènes.

Symbole pur : absence de construction symbolique des phénomènes.

Cain des phénomènes : un lien composé d'événements observés indépendamment.

Chemin d ' ancrage : Le titre indique le chemin traçable de l ' entité.

Sous-ensemble de Li : une collection formée par attribution de nœuds.

Tangents multidimensionnels: le même objet est divisé par des dimensions différentes sous-ensemble de chaîne Li.

Hypergraphe de vérité :

Vrai hypergraphe : une structure de carte de croissance liée par la racine de Wu-Li, l'hyperedge comme connexion, le méta-mapper comme règles pour la génération et l'évaluation de la vérité.

Noeud : Marqueurs physiques indépendants générés par des opérations discrètes.

Node de la physicité : représente le node de la physicité.

Node de l'entité théorique: au nom de la théorie.

Hydrodge: Connecteur N-meta qui relie plusieurs nœuds.

Modèle de relation : le type de structure que vous portez avec vous.

Méta-mapper : Le plus petit algorithme générateur pour la croissance des spectres.

Disparités: Marquer les entités en tant que nœuds autonomes.

Attributeurs: établir une relation entre le noeud et le sous-ensemble de Li.

Générateur abstrait : extraire une nouvelle aorticité de plusieurs nœuds.

Générateur logique : Acquérir, nier.

Générateur de relations: Incarcération, interprétation.

Fusion: Déclaration d'équivalence, consolidation des nœuds.

Algorithmes de compression: horodatage, anticircularité.

Génére des contraintes de légitimité : le contrôle par lequel l'action doit être générée.

La première génération de sexe : le processus de génération de la chaîne de phénomènes à Li validé.

Génération transdimensionnelle: relie des nœuds de différentes dimensions à travers des intermédiaires.

Courtiers de phénomènes: toucher la chaîne de phénomènes au moins deux dimensions.

Nouveau sous-ensemble de Li: a un sous-ensemble existant de Li qui crée une nouvelle structure de classification lorsque le nouveau phénomène ne peut pas être couvert.

Véritable dépôt et écologie distribuée :

Dépôt de vérité : la couche mémoire qui stocke les enregistrements du domaine Entité et de l'ancrage Symbolique du domaine.

Registres d'ancrage : état d'une entité ou d'une relation aux dimensions spécifiées.

Contrôle de la version: Ajouter une ancienne version non dépassée marquée comme historique.

Noeud racine : un mécanisme mécanique pour recueillir, compiler et distribuer l'hypergraphe de vérité.

Noeud VEAI: un noeud opérationnel auto-fonctionné avec des règles de semences.

Table ronde : Accord inter-observations pour tracer le chemin l'un de l'autre entre les nœuds.

Marque de discordance : Il n'y a pas de concordance entre les noeuds des dossiers et il n'y a pas eu de décision.

Fourche de nœuds: Normalité de la détermination entre les noeuds.

alignement de la version : Aucune harmonisation contraignante par un alignement rétroactif.

Base de données externe : mines à haute teneur en américium stockées avec des matières premières.

Mécanisme d'auto-émergence : les structures macromap se développent à partir d'actions de génération de nœuds locaux.

Écologie cognitive distributive : un réseau de lecture-écriture composé de nœuds racine et de nœuds VEAI.

Intégration des LLM :

Inclusion spatiale d'un vecteur à haute dimension : cartographie de la spectrostructure vers un vecteur spatial potentiel de LLM.

Symboles numériques Moteur logique : candidat à la génération LLM, moteur symbolique effectue un test d'ancrage.

Couche de test d'ancrage pré-sortie: Exécuter la détermination des assertions factuelles avant sortie.

## Annexe C. La procédure VE en sept étapes

Cette séquence guide l'application de VE. Chaque décision est une opération distincte et vérifiable et doit être exécutée.

Proposition d'entrée P

Étape 1. Contrôle de la circularité

Tracez les dépendances de la proposition jusqu'à leurs origines et recherchez des boucles.

Si la chaîne est entièrement fermée sans ancre externe, signaler -logiquement invalide et arrêter.

S'il est ouvert ou a une ancre externe, continuer.

Étape 2. Décomposition de l'affirmation

Diviser P en assertions atomiques testables indépendamment A1, A2, ..., An.

Chacun d'eux identifie une seule entité ou structure relationnelle.

Étape 3. Recherche d'une ancre pour chaque assertion atomique

Dans la dimension D à l'époque T, recherchez l'entité E à laquelle se réfère l'affirmation.

Si aucune ancre ne peut être établie, rapporter un nombre indéterminé en raison d'un ancrage défaillant.

Si l'ancrage réussit, continuez.

Étape 4. Existence d'essai

Vérifier si E existe à `T_exist` .

Si E n’existe pas, le résultat est « faux ».

Si E existe, continuez.

Étape 5. Vérifier les conditions d'observation

Vérifier si E a été observé à `T_observe` .

Si E a été observée, le résultat est « vrai » (vérité attestée).

Sinon, vérifiez une chaîne d'inférence traçable de Li (HasChain) validée.

Si cette chaîne existe, suspendre le jugement.

Dans le cas contraire, indiquer « hors du processus d’évaluation ».

Étape 6. Recueillir les résultats par domaine

Pour les propositions impliquant plusieurs domaines (entité, symbolique et observationnel), répéter la procédure pour chacun indépendamment.

Rapporter chaque résultat séparément. Gardez tous les résultats sans les fusionner ou les écraser.

Étape 7. Publication du rapport

Inclure la proposition, les assertions atomiques, les jugements par domaine, les chemins d'ancrage, les trois horodatages, la version et les instructions pour l'examen indépendant.

Enregistrement `T_judge` dans les métadonnées. Il ne joue aucun rôle dans les conditions de vérité.

Remarques

Seule la personne qui vit une expérience peut la confirmer. Les autres doivent indiquer « indéterminé, faute de qualité pour juger ».

La persistance possible de la vérité au fil du temps est la propriété d'un vrai jugement. Il nécessite une vérification continue et n'a pas d'état de sortie distinct.

## Déclaration sur les sources

La structure théorique et les procédures de détermination interne décrites dans le présent Livre blanc servent d'outils de base pour l'expression technique. La procédure de décision est fonction du VE pour convertir la décomposition, l'ancrage et l'existence du processus de détermination en un document vérifiable. Elle permet d ' exprimer clairement la structure théorique de VE et d ' en faire appel indépendamment au niveau de l ' ingénierie.

Le cadre théorique de base de ce Livre blanc est construit indépendamment par les auteurs de l'intérieur. Au cours de l'introspection, l'auteur a réalisé plusieurs interactions logiques et calibrages structurels avec le modèle AI. L'IA ne participe qu'en tant que nœud auxiliaire pour l'interaction logique et la collatation de texte, sans intervention dans des préconsidérations théoriques, la génération de systèmes d'axiome et l'extrapolation des structures de fond. Le corps entier de l'axiome, le processus d'arbitrage et la structure sous-jacente de la doctrine sont faits indépendamment et signés par les auteurs.

Dans sa formation, la doctrine s'inspire d'une structure à trois niveaux de Lacan plutôt que d'une référence textuelle. Les modèles quadrilatéraux (domaine d'entité, domaine symbolique, domaine observationnel, domaine du Real) sont des extensions dynamiques de réingénierie et d'ingénierie pour eux.

Le présent Livre blanc n'est pas accompagné d'une liste de références. Sa légitimité n'est pas due à une approbation officielle de la chaîne de référence académique, mais plutôt à la force exécutoire et à la vérifiabilité de la procédure d'attribution. Tout sujet indépendant (nœud indépendant) peut ré-exécuter une détermination et confirmer la cohérence de ses résultats conformément à la procédure de décision définie dans le présent Livre blanc.

Auteur: P. - Oui.

Ancrage du projet : https://github.com/PingWang-1984/ve-whitepaper

Édition 1.1.1 (texte chinois de référence 1.0.4)

Date de publication 2026-12-17

## Droit d'auteur et licences

© 2026 P. C'est Wang. Réserves de certains droits.

Ce document est en mode multi-licences. Sélectionnez le protocole en fonction de votre scénario d'utilisation:

1. Utilisation universelle / libre: Adoptez [Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/) Autorisation.

Vous êtes libre de copier, distribuer, adapter et reproduire un document, y compris à des fins commerciales, mais devez signer et partager les dérivés de la même manière.

2. Utilisation académique. Voir [Academic Use Agreement](../Academic-Use-Agreement.md) pour une exemption limitée de ShareAlike dans la recherche, l'enseignement et la publication.

3. Utilisation commerciale. Contactez l'auteur sur [commercial licensing](../COMMERCIAL.md) pour l'inclusion dans des produits commerciaux fermés ou pour des termes distincts sans la condition ShareAlike.

_Autres organisateurs https://creativecommons.org/licenses/by-sa/4.0/

Coordonnées:

- Problèmes de GitHub : https://github.com/PingWang-1984/ve-whitepaper/issues

- Courriel : 198914151+PingWang-1984@users.noreply.github.com
