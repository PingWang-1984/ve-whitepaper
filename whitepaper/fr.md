# VE · La vérité d’un énoncé

Veritas Enuntiationis · P. Wang · 1.1.0 · 2026-12-15

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [Français](fr.md) · [Español](es.md)

## Résumé · Traduction automatique, le texte chinois fait foi

Deux inspecteurs examinent la même boîte. On regarde à travers un trou et ne voit pas de boule rouge. L'autre ouvre le couvercle, enlève le diviseur, vérifie chaque compartiment et ne trouve aucune boule rouge. Tous les deux peuvent dire honnêtement que je n'ai vu aucune boule rouge.

VE (Veritas Enuntiationis) propose une procédure pour statuer sur les allégations de vérité. Identifier le référent d'une assertion, vérifier si l'objet ou la relation existe dans le domaine spécifié au moment spécifié et enregistrer les conditions d'observation. Si un essai ne peut être effectué, indiquez où il s'est arrêté.

> Une proposition est vraie si et seulement si elle est ancrée dans une entité qui existe réellement dans le domaine correspondant.

L'axiome énonce les conditions de la vérité. VE demande quels motifs un observateur fini a pour juger une affirmation vraie. Un objet peut exister longtemps avant que quiconque en obtienne la preuve. VE distingue les temps d'existence, d'observation et de jugement.

Les quatre domaines décrivent comment les esprits finis comprennent l'existence. Les rapports donnent des résultats distincts dans les domaines de l'entité, du symbolique et de l'observation. Le domaine du réel marque ce que ces résultats laissent inexploré. La réalisation d'une mesure d'un atome ne nous en dit rien.

La première tâche d'ingénierie est d'accepter une phrase, de vérifier les assertions atomiques, d'identifier les preuves manquantes et de répéter un jugement quand de nouvelles observations arrivent. Les chapitres 8 à 14 développent la théorie et la conception future d'un référentiel de vérité et d'un hypergraphe de vérité. Il ne s'agit pas non plus d'une condition préalable à un jugement unique.

Mots-clés · évaluation de la vérité, ancrage, chaînes de phénomènes, quatre domaines, circulaire, référentiel de vérité, hypergraphe de vérité

## 1. Pourquoi la vérité importe-t-elle ?

### 1.1 La vulnérabilité de la cognition humaine

Quelqu'un qui a toujours cru que tout le monde devait se marier peut citer les attentes des parents, les coutumes locales et de nombreux mariages heureux. Demandez ce que veut dire "must" et la revendication doit être reformulée.

Mes parents s'attendent à ce que je me marie. Dans cette communauté, les personnes célibataires font face à l'exclusion. Tout le monde devrait se marier, propose une norme. Même si les deux descriptions sont vraies, elles n'impliquent pas la norme. Nous devons identifier ses valeurs ou ses institutions et déterminer qui elles gouvernent.

Le langage nous permet d'hériter de l'expérience que nous n'avons jamais vécue. Nous pouvons hériter d'une conclusion et perdre les conditions dont elle dépend. VE commence par récupérer ces conditions.

### 1.2 Comment les hallucinations de l'IA amplifient le problème

Un modèle de langage peut transformer « ici, on le fait souvent » en « ici, il faut le faire » et inventer un historique plausible de la règle. Le récit peut sembler complet même si aucune obligation n’est attestée.

La génération rapide facilite la répétition de locaux non vérifiés. Un deuxième article cite le premier et un troisième cite le second. Les lecteurs peuvent compter trois sources indépendantes même si aucune nouvelle observation n'a été faite.

### 1.3 De la croyance individuelle au jugement public

Les gens se trompent de croyance pour la connaissance. Les chercheurs peuvent considérer les citations comme des reproductions. Les institutions peuvent confondre les rapports internes et le monde qu'elles décrivent. Les conclusions circulent alors que les chemins par lesquels elles ont été testées deviennent difficiles à reconstruire.

Qui était impliqué, quand et selon quelle observation? Que pouvait vérifier une autre personne en suivant le même chemin? Quelles parties seulement la personne concernée peut-elle confirmer?

## 2. Que peuvent répondre les outils existants?

### 2.1 La portée de la vérification des faits

Un rapport dit qu'A était présent, donc A a présidé la réunion. ► Trouver A sur la liste de présence et confirmer que la réunion a eu lieu laisse toujours la relation principale non testée. Qui l'a présidée ? Nous avons besoin de documents qui identifient le déroulement réel de la réunion.

La valeur d'un contrôle partiel dépend de sa cible. Après vérification des entités individuelles, vérifier les prédicats, la direction, la portée et les prémisses implicites. VE énumère explicitement ces relations.

### 2.2 Recherche et récupération-augmenté génération

Retrieval-augmented generation (RAG) permet à un modèle de consulter du matériel externe. Un document récupéré concerne-t-il cette réunion? Est-ce qu'il enregistre un plan ou ce qui s'est réellement passé ? Plusieurs documents partagent-ils une source?

Un ordre du jour peut nommer A comme président prévu pendant que le procès-verbal est pris en charge par B. Les deux documents peuvent être exacts. Distinguer le plan de l'événement avant de déclarer une contradiction. Récupération de matériel. Tests d'arbitrage qui prétend qu'il le soutient.

### 2.3 Inférence valide et vrais prémisses

Tout le monde présent présidait la réunion.Le mot A était présent.Le mot A présidait la réunion.Un participant qui ne présidait pas réfute la première hypothèse.

Cet argument ne peut plus établir la conclusion. A a peut-être encore présidé la réunion. Vérifie ce que A a fait. Une fausse prémisse, une inférence invalide et une fausse conclusion sont trois problèmes différents.

### 2.4 Les limites de la cohérence

Des déclarations mutuellement cohérentes peuvent provenir d'un seul projet erroné. La cohérence aide à exposer les contradictions, mais ne peut établir que l'événement signalé s'est produit. VE trace des dépendances pour distinguer l'observation indépendante, la répétition et la preuve circulaire.

## 3. Où commence VE

### 3.1 De la cohérence à l'ancrage

Quand vous êtes sûr qu'une déclaration est vraie, qu'avez-vous établi exactement?

Considérez ce sceau est valide. ► Inspectez le sceau physique pour en vérifier l'existence. Consulter les règles, autorisations et périodes de validité applicables pour en établir l'effet juridique. Seul son utilisateur peut confirmer si le voir était rassurant. Une phrase peut provoquer trois tests différents.

L'ancrage est une correspondance traçable entre une assertion et un objet ou une relation particulier. Identifiez le référent, donnez des critères pour le reconnaître et précisez quelle preuve justifierait ou écarterait l'affirmation. Seul un nom fournit des candidats.

### 3.2 Ce que VE s'engage à faire

Chaque jugement devrait laisser un document qu'un lecteur peut suivre de la proposition, de sa décomposition, de ses prémisses, de ses preuves et de l'intervalle pour lequel il détient.

Les tests publics doivent indiquer leurs méthodes et leurs limites. Un tiers peut vérifier les paroles de quelqu'un, mais ne peut pas confirmer ses sentiments en son nom. Le chapitre 7 décrit la procédure. L'annexe C donne une brève liste de contrôle.

### 3.3 VE et théories de la vérité

Ces questions localisent l'EV par rapport à d'autres approches. Ce ne sont pas des comptes rendus complets de ces théories.

|Approche|Autre question à poser à VE|
|---|---|
|Correspondance|Comment les autres peuvent-ils localiser le fait et vérifier la correspondance?|
|Cohérence|Quelles preuves peuvent être vérifiées indépendamment des croyances qui s'appuient mutuellement?|
|Pragmatisme|Quelles affirmations la réussite pratique appuie-t-elle?|
|Redondance|Si c'est vrai, quelle preuve faut-il que le reste de l'énoncé?|
|Convention de Tarski T|Une fois que les conditions sémantiques sont précisées, comment un juge peut-il obtenir, enregistrer et examiner des preuves?|

VE se concentre sur ce que la personne qui rend un jugement peut faire. Qu'est-ce qui a été testé exactement ?

## 4. Axiomes de base

### 4.1 L’axiome de VE

> Une proposition est vraie si et seulement si elle est ancrée dans une entité qui existe réellement dans le domaine correspondant.

Le référent de l'entité dépend du domaine. Le domaine des entités comprend Wu et Li. Les constructions symboliques et les expériences de première personne ont leurs propres critères d'existence.

« Le chat est sur le tapis » mobilise trois points d’ancrage. Le chat et le tapis existent physiquement et ont chacun des déterminations théoriques identifiables par une chaîne de phénomènes. Montrer ce chat et décrire les traits qui le distinguent sont deux façons de désigner le même animal. Le troisième ancrage est l’espace occupé dans ce cas précis. L’attribut spatial est une entité théorique qui renvoie à l’espace lui-même.

Si le tapis recouvre le chat, les trois ancrages subsistent mais la valeur de vérité peut changer. Ici, « sur » signifie que le corps repose sur la face supérieure du tapis. La hauteur apparente dans une image ne suffit pas à établir ce contact porteur.

On(c,m,s,Te) associe le chat c, le tapis m, l’espace s et le temps Te. La relation encode les rôles, le sens et les conditions du test. E désigne la configuration spatiale ainsi identifiée. La décrire n’exige pas de postuler une quatrième entité indépendante.

L'axiome concerne la vérité métaphysique. Une procédure peut faire état de la vérité observée et d'autres constatations dans des conditions déterminées. Un objet peut exister sans nom. Notre capacité à justifier une revendication à ce sujet dépend de la façon dont nous l'appelons, l'observons et le testons.

### 4.2 La fonction de vérité

Que P soit une affirmation sans ambiguïté, R son domaine, Te le temps de l'existence et Au temps de l'observation. Après le contrôle de la circulaire, la vérité observée a la condition suivante.

`True_obs(P,R,Te,To) ⇔ ∃E [Entity(P,E,R,Te) ∧ Exists(E,R,Te) ∧ Witnessed(E,R,Te,To)]`

Entité spécifie l'objet ou la configuration et les critères pour l'identifier. Il affirme qu'il obtient à l'heure cible. Les témoins ont besoin d'éléments de preuve obtenus à To qui étayent cette affirmation au sujet de Te. Les deux fois doivent être récupérables à partir du dossier.

Une photographie peut être examinée plus tard. Expliquez comment cela se produit sur les lieux au moment de l'exposition. Le voir aujourd'hui ne peut pas établir que la scène persiste aujourd'hui. T_judge les enregistrements lorsque le jugement a été rendu et est en dehors de la condition de vérité.

#### Trois résultats et leurs motifs

Pour chaque lecture on distingue trois résultats, vrai, faux ou indéterminé. Un affichage simplifié peut séparer les assertions confirmées des autres. Le détail doit distinguer réfutation et insuffisance des preuves pour savoir s’il faut retirer une assertion ou poursuivre les observations.

|Preuves|Résultat|Précisions requises|
|---|---|---|
|Preuves positives identifiées et suffisantes|Vrai|Voie et portée de l'observation|
|Référencement identifié et exclusion suffisante|Faux|Méthode, portée et durée de l'exclusion|
|Référent indéterminé|Indéterminé|Essais d'identification|
|Existence non établie ni exclue|Indéterminé|Pourquoi le test d'existence est incomplet|
|Déduction vérifiable, observation en attente|Indéterminé|Suspendre le jugement et préciser la déduction et le test.|

Inscrivez les deux raisons lorsque les deux dernières lignes s'appliquent. Suspension conserve une prédiction vaut la peine de poursuivre sans attribuer une probabilité. Une observation authentique peut suffire lorsqu'elle répond pleinement à la question.

Commencez par l'atome positif. Il n'y a pas de boule rouge dans la boîte, test pour une boule rouge dans cette boîte en même temps. Trouver quelqu'un rend l'original faux. Une exclusion adéquate le rend vrai. L'incertitude laisse aussi la négation indéterminée.

### 4.3 L'axiome anticirculaire

#### 4.3.1 Qu'est-ce qui invalide un argument circulaire ?

Si A repose uniquement sur B et B seulement sur A, après les dépendances nous renvoie au début. Une centaine de nouvelles intervenantes n'apportent aucun soutien indépendant.

VE examine les motifs de preuve. La récursion, le mouvement périodique et l'interaction mutuelle sont des sujets légitimes. Une chaîne complètement fermée sans ancre indépendante échoue au contrôle préliminaire comme logiquement invalide. Cette conclusion concerne l'argumentation. Elle ne peut pas en elle-même faire fausser la proposition.

#### 4.3.2 Comment vérifier la circularité

Tracer les dépendances depuis l'affirmation jusqu'aux prémisses, sources et observations. À chaque cycle, inspectez chaque noeud pour trouver les branches menant à des preuves indépendantes. Vérifiez chaque cycle sur lequel dépend la conclusion.

|Vérifier|Procédure|
|---|---|
|Traverse|Enregistrez les nœuds sur chaque chemin. Arrêter une branche de revisiter un noeud et examiner les branches restantes.|
|Indépendance|Une ancre doit soutenir de façon indépendante les prémisses pertinentes. Elle ne peut pas compter pour sa validité sur la conclusion à l'intérieur du cycle.|
|Domaine et heure|Les ancrages publics doivent appartenir à l'entité ou au domaine symbolique. Vérifiez l'heure cible, l'heure d'observation, la version et la validité. L'expérience privée ne peut remplacer un dossier public.|
|Invalidation|Les documents incomplets, périmés ou logiquement invalides ne peuvent servir de motifs. Marquez le matériel manquant explicitement.|

A dépend de B, B de A, et B cite également X. Si X conduit à travers Y et Z de retour à A, la boucle a simplement grandi. Si X prend en charge indépendamment la prémisse pertinente, le cycle peut passer la vérification préliminaire. Il reste encore à tester l'affirmation.

#### 4.3.3 Tester une revendication de légitimité

L'Institution X est légitime parce que tout le monde l'accepte.L'argument s'arrête à la vérification préliminaire.

Une enquête indépendante peut établir qu'une partie d'un échantillon a exprimé son approbation au cours d'un intervalle. L'extension de ce champ à tous nécessite des preuves de couverture. De l'approbation à la légitimité, nous avons besoin d'une norme énoncée. Une source indépendante ne résout que la dépendance qu'elle supporte.

## 5. Temps et vérité

### 5.1 Comment la vérité peut changer

Les objets changent. Les preuves dont nous disposons changent également. Enregistrez ces modifications séparément.

A neuf ans, une boîte contient une boule rouge. A dix, quelqu'un l'enlève. À midi, un inspecteur récupère les deux enregistrements. Les jugements pour neuf et pour la période qui suit le renvoi peuvent différer parce que les revendications concernent des périodes différentes.

Tenez-en neuf. Un diviseur obscurcit la première vue. Un autre enregistrement simultané révèle la balle. Les preuves disponibles ont changé. La réévaluation n'a pas entraîné de deuxième changement à la case à neuf.

Il est possible qu'invariant de ce point de vue, il s'agit d'une proposition soutenue que sa théorie suggère peut-être continuer à respecter dans les limites indiquées. Cela n'ajoute pas de nouveau verdict. Des essais ultérieurs peuvent en réduire la portée. Une conclusion passée ne garantit pas une confirmation future.

### 5.2 Trois horodatés

|Heure|Notation|Question|
|---|---|---|
|Existence|T_exist|À quel instant ou au-delà de quel intervalle l'objet ou la relation obtient-il?|
|Observation|T_observe|Quand les preuves de cet intervalle ont-elles été obtenues?|
|Arrêt|T_judge|Quand la décision a-t-elle été prise et avec quelles versions des règles et du matériel?|

Pour un enregistrement effectué à 9 heures et examiné à midi, identifiez l'observateur. Consigner séparément la capture et l'inspection. Marquez explicitement les observations absentes. Ne remplacez jamais le temps de production de rapports.

Quelles preuves les enquêteurs avaient-ils en 1880 ?Qu'est-ce que nous pouvons vérifier sur 1880 aujourd'hui ? Des expériences ultérieures peuvent éclairer un test rétrospectif sans faire partie des preuves historiques disponibles alors.

## 6. Les quatre domaines

> Les observateurs Finites appartiennent au monde même qu'ils cherchent à comprendre.

Nous ne pouvons pas sortir de l'univers pour l'observer. Les gens utilisent des corps et des instruments pour observer, le langage pour décrire et peuvent ressentir la douleur directement. Une future AI dotée de ces capacités resterait elle-même une partie du monde physique.

Que peut-on tester publiquement? Qu'est-ce qui tient dans un système symbolique? Que peut seulement confirmer la personne qui l'a vécue? Qu'est-ce qui reste inexploré après les trois jugements? Les quatre domaines délimitent ces questions. Le domaine des entités comprend Wu et Li. Les domaines symboliques et observationnels ont leurs propres critères.

### 6.1 Le domaine des entités

#### 6.1.1 Essais publics

VE suppose que l'univers existe et que nous qui l'observons en faisons partie. Chaque observation réelle présuppose ce monde. L'existence de l'univers seul ne peut établir qu'un objet particulier existe. Cette question appelle une observation.

Un autre observateur bien équipé devrait être en mesure d'identifier le référent, d'examiner la méthode, d'obtenir ou de vérifier les dossiers et de déclarer si le résultat est d'accord. Des dossiers indépendants sur la survie peuvent appuyer l'examen d'un événement non renouvelable.

#### 6.1.2 Entités physiques et théoriques

Wu est la totalité des entités physiques. Li est la totalité des entités théoriques. La même pomme existe physiquement et peut être comprise comme une entité théorique spécifiée par des attributs testables. La distinction nous permet de nous demander comment l'objet existe et ce qui fonde notre récit théorique.

Une entité théorique doit ramener à travers une chaîne de phénomènes des propriétés ou des processus physiques. Pour un champ gravitationnel, expliquez comment sa description théorique se rapporte au mouvement mesurable. Le nommer n'établit pas le lien.

#### 6.1.3 Chaînes de phénomènes

Une chaîne de phénomènes relie une entité théorique à des événements et des mesures contrôlables indépendamment. Indiquer les observations attendues, les conditions, les enregistrements réels et les écarts qui nécessiteraient un réexamen.

Beaucoup d'explications conviennent à une pomme qui tombe. Si deux d'entre eux prédisent les mêmes documents, ils ne peuvent à eux seuls décider entre eux. Gardez cette limitation visible.

#### 6.1.4 Où commence le domaine symbolique

Écrivez le mot chinois pour pomme sur papier. L'encre, la signification du mot et la pomme sur la table sont des cibles distinctes. L'effacement de l'encre laisse la pomme intacte. Une entrée de dictionnaire ne prouve rien au sujet du contenu de la table.

#### 6.1.5 Les trois autres domaines

Quelqu'un soulève une pomme, voit sa couleur et dit : « C'est rouge. » L'acte implique un processus physique, une expérience et un nom. Nous pouvons mesurer la lumière réfléchie dans des conditions contrôlées et demander quelle classification de couleur la personne utilise. Aucun des deux tests n'accorde l'accès à l'expérience de cette personne ou n'épuise la pomme.

### 6.2 Le domaine symbolique

#### 6.2.1 Portée d'un système de symboles

Les mots, la notation mathématique, les règles institutionnelles, les personnages fictifs et les complots peuvent être examinés ici. Spécifiez la langue, les règles, le travail ou l'édition. Les caractères partageant un nom peuvent différer d'une oeuvre à l'autre.

#### 6.2.2 Position et cohérence reconnues

Localiser l'objet dans le système choisi. Vérifier les définitions, les règles et le contexte. Pour établir qu'un événement s'est produit dans une histoire, trouvez un support textuel. Le seul fait d'être à l'abri de la contradiction ne peut établir que l'auteur l'a écrit.

#### 6.2.3 Indépendance de la vérité symbolique

Dans une histoire qui définit les licornes comme des chevaux d'une seule corne, la définition soutient les licornes ont une seule corne.

#### 6.2.4 Risques de construction symbolique

Un symbole peut avoir une histoire, une définition précise et de nombreuses descriptions mutuellement cohérentes. Compter les descriptions comme des observations indépendantes confond les types de preuves.

#### 6.2.5 Procédure

Réparez le système et la version, identifiez le référent et vérifiez les règles et le texte. Évaluer séparément toute revendication supplémentaire concernant des objets physiques ou des événements dans le domaine de l'entité.

### 6.3 Le domaine de l’expérience vécue

#### 6.3.1 Expérience de première personne

Qu'est-ce qui m'arrive maintenant ? La douleur, la colère, les rêves, les souvenirs et les désirs peuvent tous être vécus directement. J'ai rêvé que l'eau de mer inondait la pièce peut être exacte même si la chambre restait sèche.

#### 6.3.2 Confirmation

La personne concernée juge l'intervalle spécifié. La confirmation que l'expérience s'est produite donne vrai, la confirmation de son absence donne faux, et l'incertitude donne indéterminé. Un rappel ultérieur est un nouveau rapport. Il n'efface pas un précédent.

#### 6.3.3 Vie privée

A dit qu'ils étaient dans la douleur et A a ressenti la douleur différent dans qui peut les confirmer. Un enregistrement autorisé peut appuyer le premier. Ni les enregistrements ni les indicateurs physiologiques ne font d'un tiers le sujet de l'expérience. Le dépôt public exclut les documents d'expérience privée.

#### 6.3.4 Procédure

Identifier le sujet, le contenu et le moment de l'expérience. Une tierce partie signale un manque d'accès à la première personne. Les sujets peuvent confirmer immédiatement ou tenir des dossiers privés. La grammaire de la première personne est un indice. À l'intérieur d'une citation peut se référer à quelqu'un d'autre.

#### 6.3.5 Expérience dans un monde symbolique

VE permet des sujets d'expérience au sein d'un récit. Supposons que Gwen se sente en colère dans l'histoire mais un autre personnage croit son calme. Les deux revendications peuvent tenir. L'un concerne l'expérience de Gwen et l'autre un jugement sur elle.

Une procédure publique peut vérifier comment le texte représente Gwen sans occuper son poste de première personne. L'empathie pendant la lecture appartient au lecteur. Distinguer l'expérience du personnage, le récit de l'auteur et l'expérience du lecteur.

#### 6.3.6 Observation et domaine d'observation

La vérité observée peut être rapportée dans les trois domaines adjudicables. Le domaine d'observation concerne uniquement l'expérience de la première personne. Reconnaître un rapport d'expérience ne peut établir qu'un modèle lui-même possède cette expérience.

### 6.4 Le domaine du réel

#### 6.4.1 Ce qui reste inexploré

Spécifiez une mesure sur un atome avec un instrument, des limites de précision et d'erreur. Avons-nous obtenu suffisamment de preuves pour répondre à la question? L'atome pourrait-il avoir des propriétés dont nous n'avons jamais pensé nous poser la question ?

La première réponse peut être oui. Elle ne règle pas la deuxième question.

#### 6.4.2 Une expérience de réflexion sur les numéros de série

Imaginez que Dieu a attribué à chaque atome un numéro de série et que des atomes numérotés et non numérotés donnent des résultats identiques sous toutes les observations actuellement disponibles. Les mesures présentes peuvent-elles exclure de tels nombres? S'ils ne le peuvent pas, qu'est-ce qui justifierait de dire que les chiffres existent?

Imaginez une civilisation avec un langage inconnu pour les atomes. La traduction peut révéler des termes différents pour une propriété ou une capacité à distinguer des états identiques à nos instruments. Comparez ce que chaque civilisation peut réellement discriminer.

#### 6.4.3 L'état d'inépuisabilité

VE prend l'inépuisabilité des choses physiques comme prémisse concernant la connaissance finie. Les numéros de série illustrent les limites de l'observation sans établir leur existence. Un nouveau mot n'a pas besoin de nommer une nouvelle propriété physique.

L'observateur est responsable de la partie visée par les éléments de preuve. Le succès d'un test ne peut établir que tout ce qui concerne l'objet a été épuisé.

#### 6.4.4 Limites d'un rapport

Considérez encore la colère. Nous pouvons enregistrer les changements corporels, analyser le mot et laisser le sujet confirmer l'expérience. VE appelle ce qui reste inépuisé par ces descriptions le domaine du réel.

Il n'y a pas de quatrième colonne du verdict. Identifiez les preuves manquantes lorsqu'il est absent. Précisez la question à laquelle vous avez répondu lorsqu'un test réussit. Ni l'une ni l'autre de ces tâches n'exige d'attribuer la vérité à tout ce qui reste.

## 7. Comment fonctionne VE

La procédure commence par une proposition et se termine par un rapport analytique sur ses affirmations. Un exemple s'exécute tout au long.

> L’actuel roi de France est chauve.

### 7.1 Vérification préliminaire de la circularité

Préserver la peine et ses motifs connus. Tracer leurs dépendances. Le titre «King» ne peut pas en soi établir un titulaire actuel. Lorsqu'un noeud se répète, vérifier les ancres indépendantes au point 4.3.2 avant de décider de s'arrêter.

### 7.2 Entrez la proposition

Fixez "présent" au moment prévu, ici 2026. Nous nous posons des questions sur un titulaire réel du bureau et séparément sur le titre dans la langue. Un rôle de scène ou une figure historique nécessiterait une lecture différente.

### 7.3 Décomposition de l'affirmation

|Numéro d'identification|Assertion atomique|Essai et conditions préalables|
|---|---|---|
|A1|La France a un roi régnant en 2026.|Vérifier le rôle, le pays et la période d'un titulaire réel.|
|A2|Ce titulaire est chauve.|Identifier une personne particulière par l'intermédiaire de A1 avant de tester cet attribut.|
|A3|Le Roi de France est un titre historique identifiable.|Localisez-le dans l'usage historique et linguistique.|

A3 vérifie la langue de la phrase. Il établit que le titre est significatif mais ne peut établir A1 ni remplacer A2.

Préserver la négation, les quantificateurs, les conditions et la direction. Tout le monde n'est pas d'accord pour dire qu'on ne peut pas se décomposer en "Tout le monde n'est pas d'accord".

### 7.4 Rechercher les ancres

Pour les affirmations publiques, recherchez des identifiants, des domaines, des heures et des versions. Vérifier les rôles et l'orientation des participants en matière de relations. Pour les expériences suivre 6.3 sans consulter un dossier public d'expériences privées.

|Résultat|Prochaine étape|
|---|---|
|Enregistrement valide|Vérifiez si sa définition et son parcours de test s'appliquent ici.|
|Pas de correspondance|Essayez une nouvelle ancre. Inscrire une pièce d'identité provisoire ou expliquer l'échec.|
|Enregistrement expiré|Conserver la version précédente et vérifier l'ancrage et l'existence à nouveau.|

D'où vient le premier disque ? Supposons un observateur exempt d'hallucination dans ce cas, une caméra fonctionnelle et une vue identifiable de la Terre. Une image authentique peut supporter -La Terre existait lorsque l'image a été capturée.- Aucune entrée précédente pour la Terre ou une nouvelle preuve de l'univers n'est requise.

Ce sont des hypothèses explicites. Si tout ce que nous avons est une image étiquetée "Terre" et ne peut pas distinguer une photographie d'une simulation, enregistrez cet écart. Lorsqu'il y a une raison précise de douter d'une observation, rouvrez l'étape pertinente.

### 7.5 Existence d'essais

Un titre peut identifier un rôle historique. Pour vérifier la présence d'un titulaire en 2026, examiner l'institution et ses titulaires pendant cet intervalle. Les anciens titulaires aident à identifier le rôle.

Établissement distinctif, exclusion suffisante et incapacité de décider entre eux au moment visé. Signaler le troisième comme indéterminé. Expliquez pourquoi le test d'existence demeure incomplet et quels sont les matériaux manquants.

Considérez une prévision d'une occultation basée sur un modèle orbital testé et des données d'observation. Nous pouvons vérifier le modèle, les conditions initiales et la dérivation à l'avance. La question de savoir si cet événement s'est réellement produit reste indéterminée. Signalez-le comme suspendu et indiquez le temps, l'emplacement et l'observation prévus. Même une prévision bien fondée attend l'observation. Les données manquantes ne peuvent pas établir la non-occurrence.

### 7.6 Signaler le verdict

L'exemple de calibrage ne suppose aucun titulaire en 2026 pour illustrer comment fonctionne une prémisse d'existence. Une enquête réelle exigerait des dossiers institutionnels et des dossiers de tenure vérifiables.

|Assertion|Domaine|Résultat|Motif|
|---|---|---|---|
|A1 Le poste est occupé|Entités|Faux|La fonction est identifiée mais vacante dans cet exemple.|
|A2 Le titulaire est chauve|Entités|Sans objet|A1 est faux. Aucune personne n’a été identifiée pour ce test.|
|A3 Le titre existe|Symbolique|Vrai|Le titre a un sens précis dans ce contexte.|

« Sans objet » signale une vérification omise et n’attribue aucune valeur de vérité à A2. Il n’y a pas d’assertion sur une expérience vécue. Si la phrase suppose un titulaire actuel, elle est fausse dans le domaine des entités. Le résultat symbolique reste compatible avec cette conclusion. Consigner séparément toute autre lecture.

#### Rapport minimal

Conserver la phrase, la source, la lecture, les atomes et les dépendances. Pour chaque élément, indiquer son domaine, son ancrage, ses critères d'identification, sa méthode, ses preuves et ses limites. Enregistrez les trois fois, enregistrez et règlez les versions, les étapes reproductibles et les raisons des vérifications manquantes.

Signalez chaque domaine séparément. Une interface peut mettre au premier plan le domaine de l'entité sans écraser les autres.

#### Où vont les dossiers

La première étape n'a besoin que de la phrase, des atomes, des dossiers d'ancrage et de l'histoire des jugements. Réévaluer à l'arrivée de la preuve, en conservant des dossiers antérieurs. Les arguments incomplets, suspendus ou non valides ne peuvent pas donner de motifs affirmatifs. Les sujets confirment les expériences immédiatement ou les gardent privés.

Dans VE Engine 0.1, regrouper sous « indéterminé » l’échec de l’ancrage, la suspension et le cas hors du circuit d’évaluation, en gardant les motifs. L’attente d’une révision indique l’avancement, « sans objet » un test omis et l’invalidité logique un défaut de l’argument. Il ne s’agit pas de nouvelles valeurs de vérité.

## 8. Structure et ouverture du référentiel de vérité

### 8.1 Objet et limites

C'est un design futur. Un jugement initial peut partir d'observations brutes. Un dépôt partagé devient utile lorsque les ancres sont réutilisées et que les dépendances entre les jugements doivent être tracées.

La case A existe-t-elle ? Quelle est sa taille ? La balle rouge est dedans ? Les trois questions peuvent réutiliser un identifiant. Les dimensions et la position de la bille nécessitent encore des essais séparés.

Stocker les ancres d'entités et de relations testées dans le dépôt. Entreposez les propositions, les atomes, les ancres et les jugements séparément, liés par des identifiants. Une phrase peut donner plusieurs atomes et chaque atome des jugements multiples. Préserver les rapports précédents. Relier le matériel externe et les observations originales par provenance.

### 8.2 Stockage structuré des ancres

|Champs|Sommaire|
|---|---|
|Identité|EID unique, nom, domaine, type et critères pour distinguer les namesakes.|
|Définition|Critères de reconnaissance. En ce qui concerne les relations, il y a le type, les participants et l'ordre des rôles.|
|Essai|Méthode, portée, source, état de l'existence, limites d'observation et voie d'examen indépendante.|
|Heure et versions|Trois timestamps, péremption, version d'enregistrement, version de règle et prédécesseur.|

Recherche par nom, heure, domaine ou identifiant. Même les noms correspondants nécessitent des vérifications de définitions et de temps. L'enregistrement des participants dans une relation diffère de la réalisation d'inférences sur une connexion multidirectionnelle.

### 8.3 Historique des versions

Annexer les examens sous l'identificateur existant. Conservez des preuves et des constatations antérieures, expliquant les changements. Lorsque l'enregistrement original concernait un objet différent, créer des enregistrements séparés au lieu de réaffecter silencieusement un identifiant.

Arrêter la réutilisation automatique à l'expiration. L'expiration nécessite un examen sans impliquer la disparition. Si le dernier disque n'est pas valide, ne revenez jamais silencieusement à un record positif antérieur.

### 8.4 Ouverture et portabilité

Lorsque les lecteurs ne voient que le verdict, sans savoir qui a jugé quoi, quand et pour quels motifs, le dépôt risque de devenir une autorité. Les dossiers publics nécessitent quatre capacités.

|Capacité|Ce qu'un examinateur indépendant peut faire|
|---|---|
|Demande|Lisez les ancres publiques, les pistes de test et l'historique sans être membre désigné.|
|Miroir|Copier la totalité ou une partie des dossiers pour un examen hors ligne.|
|Migrate|Parse les formats publiés et l'échange des enregistrements entre les implémentations.|
|Vérifier|Tracer les mises à jour et expliquer l'accord ou le désaccord.|

Séparer la définition d'un objet de l'établissement de son existence. Les entités théoriques exigent des chaînes de phénomènes. Vérifiez chaque structure de support pour vérifier la circularité. Documenter les essais incomplets. Indiquer les limites de l'examen public si le matériel ne peut pas être publié.

### 8.5 Nœuds distribués et consensus sans autorité centrale

Les individus et les organisations peuvent gérer leurs propres nœuds. Un noeud peut travailler de façon indépendante dans sa portée choisie s'il soutient les jugements, les questions et les rapports.

Si deux nœuds ne sont pas d'accord sur une balle rouge, cochez d'abord la case et le temps. Ensuite, comparez la couverture, l'occlusion, les changements de contenu et les versions d'enregistrement. Les votes ne peuvent combler aucune de ces lacunes.

Enregistrez lorsque l'écart a surgi, les versions et les deux chemins. Ajouter une résolution tout en conservant le désaccord. Les nœuds peuvent s'aligner asynchronement.

Au minimum, chaque partie doit savoir vérifier le jugement de l'autre. Même lorsque le désaccord persiste, ils devraient être en mesure de localiser l'étape à laquelle il s'est produit.

## 9. Evolution et recalibrage

### 9.1 Estimation du stockage

Définir les entités, les relations et les versions entretenues par un nœud. Avec des enregistrements N actifs en moyenne d'octets B, le stockage actif brut est de N × B.

Un milliard d'enregistrements à 2 Ko chacun nécessite environ 2 To en unités décimales, à l'exclusion des index, des versions historiques, des sauvegardes, des répliques et des preuves originales. Cet exemple évalue la capacité sans prétendre mesurer toutes les connaissances humaines. Les comptes de relation peuvent croître plus rapidement que les comptes d'entités.

### 9.2 Trois niveaux de vérification

|Calque|Déclenchement et responsabilité|
|---|---|
|Cache d'accès fréquent|Réutiliser les enregistrements inexpirés lorsque l'objet, la relation, le domaine, le temps et la version correspondent.|
|Vérification approfondie|Répétez le test sur une absence, l'expiration, les conditions modifiées ou le différend.|
|Vérification continue|Vérifiez à nouveau l'expiration ou les modifications externes, annexez des versions et invalidez les caches affectés.|

Un cache réduit les coûts de récupération sans prolonger la validité. Mesurer séparément la latence, réutiliser les documents expirés et réévaluer les coûts.

### 9.3 Révision des limites d'une procédure

Les règles de révision lorsqu'un objet défie la classification, les changements en réalité ne peuvent pas expliquer des constatations incompatibles au fil du temps ou le même chemin échoue à plusieurs reprises. Si des notes isolées perdent la structure temporelle identifiant une mélodie, revoyez la représentation.

Enregistrez les conditions d'anomalie et de reproduction, proposez une correction locale, conservez les deux versions pour un examen indépendant et archivez l'ancienne règle une fois le changement validé. Les nœuds peuvent modifier les procédures dans ce domaine sans acquérir le pouvoir de réécrire les axiomes.

### 9.4 Timbres et changements de règles

Les arrêts de version sont séparés des règles. Préserver à la fois les preuves et les règles en vigueur à l'époque permet aux examinateurs de distinguer les changements dans l'objet, la preuve et la méthode.

## 10. L’hypergraphe de vérité

### 10.1 Pourquoi utiliser un graphe?

Récupérer des entrées sur Mars et la vie ensemble n'établit pas la vie sur Mars. Définir comment reconnaître la vie, la zone et la période à l'étude, et si les documents appuient la connexion spatiale et temporelle proposée.

Supposons qu'un nouveau processus affiche certains signes de vie, mais qu'il manque une fonctionnalité requise par une catégorie existante. Devrions-nous la réviser, créer une catégorie ou reporter l'adhésion? Comment les concepts sont-ils formés, corrigés et liés aux jugements affectés par une révision?

### 10.2 Dépôt et hypergraphie

Le dépôt conserve les enregistrements vérifiables. L'hypergraphe rend les connexions, l'adhésion, les dépendances et les dérivations explicites. Ils peuvent partager les identifiants et le stockage tout en servant différentes demandes.

|Question|Où chercher|
|---|---|
|Qui a testé cela, quand et en utilisant quelle version?|Les dossiers d'ancrage et l'historique des versions.|
|Quels rôles lient ces participants dans une relation?|Hyperedges et modèles liés à l'enregistrement de la relation.|
|Qu'est-ce qui devrait être retesté si la preuve échoue?|Voies de dépendance vers les nœuds et hyperarêtes affectés.|

Un registre de relations peut énumérer de nombreux participants. L'hypergraphe prend également en charge la traversée par rôle, les liens entre les dimensions et les contrôles de dépendance. Le nombre de champs n'explique pas à lui seul la distinction entre les relations binaires et multidirectionnelles.

### 10.3 Définition

> Un hypergraphe de vérité est une structure extensible de cartes entre Wu et Li, liées par des hyperarêtes, générées par des méta-mappers et limitées par l'évaluation de la vérité.

Anchor une cartographie avant de compter sur elle en inférence. Un lien proposé peut précéder la recherche d'un test, mais reste un candidat jusqu'à ce qu'il soit vérifié. Le lien ne peut servir de preuve.

## 11. Fondements ontologiques

### 11.1 Wu

Une pomme invisible est-elle encore sur l'arbre ? Pouvons-nous juger cette pomme sur l'arbre ? La première question concerne un objet, la seconde une assertion et ses motifs. Leurs conditions de réponse peuvent différer.

Wu comprend toutes les entités physiques, y compris les corps d'observateurs, leurs instruments et les processus physiques en cours. Les choses peuvent précéder leurs noms et leurs théories.

> Une chose elle-même n'a pas besoin d'ancre. Chaque proposition à ce sujet le fait.

### 11.2 Li

Li est la totalité des entités théoriques. Les symboles expriment Li. Distinguer le signe de son référent. Les mots champ gravitationnel peuvent être mal orthographiés ou effacés. La révision de la théorie nécessite l'identification d'un problème dans les mesures, le raisonnement ou les conditions d'application.

Les constructions purement symboliques sont exclues de Li. La généalogie et l'histoire cohérente d'un personnage fictif peuvent régler des questions textuelles. Une entité théorique nécessite un lien séparément vérifiable avec des phénomènes physiques. Conserver les candidats insuffisamment soutenus à l'extérieur de Li.

La méthode de validation de la valeur de l'indice indique qu'une détermination a réussi les essais requis pour l'inférence dans des conditions spécifiées. Retirez une demande lorsqu'elle dépasse cette portée.

### 11.3 Observateurs

> Dans chaque observation, les choses physiques observent les choses physiques.

Les observateurs utilisent des corps, des instruments et des signes pour extraire Li de phénomènes. Ils peuvent étudier eux-mêmes. Enquêter sur l'activité neurale, expliquer le mot « douleur » et confirmer la douleur actuelle sont trois actes différents.

Les gens peuvent extraire différentes déterminations du même phénomène. L'un étudie la maturité, l'autre la trajectoire d'une pomme qui tombe. Il n'est pas non plus nécessaire d'épuiser tous les biens pour faire un jugement vérifiable.

### 11.4 Test d'une cartographie entre Wu et Li

Une explication peut tenir compte de chaque cas connu sans fournir un test indépendant. Pour soutenir l'inférence dans le domaine de l'entité, une cartographie doit satisfaire à trois conditions.

|État|Question pour examen|
|---|---|
|Ancrage|Quels sont les événements ou mesures testables indépendants qui soutiennent cette cartographie? Qu'y aurait-il de différent si l'explication était erronée?|
|Non-circularité|Les motifs peuvent-ils être indépendants? Pouvons-nous encore identifier les observations sans explication?|
|Timbres|Quand le phénomène s'est-il produit, quand la preuve a-t-elle été obtenue et quand le jugement a-t-il été rendu?|

Supposons que quelqu'un dise qu'un ange a guidé la pomme tombée. Les comptes concurrents peuvent citer l'automne. Si l'ange est défini uniquement par la chute et utilisé pour expliquer ce même événement, il manque de soutien indépendant. Une narration peut utiliser cette allégation. Ce seul dossier ne peut pas le soutenir dans l'inférence publique.

### 11.5 Validité et nidification des sous-ensembles de Li

Les sous-ensembles de Li organisent les nœuds selon des critères déterminés. Chaque mission a besoin d'une dimension, de conditions d'adhésion, d'une chaîne de phénomènes et d'une version. Suivre les affectations qui changent avec une catégorie parent.

La classification des surfaces comme rouge nécessite un éclairage, des mesures et des seuils. Un résultat que les changements sous un autre feu peuvent exposer des conditions incomplètes. Créer une nouvelle classe immédiatement pourrait masquer le problème de mesure.

Le drapeau a échoué et les conclusions dépendantes. Si une condition de définition échoue, examiner le sous-ensemble pertinent. Conserver l'ancienne structure pour expliquer pourquoi des jugements antérieurs avaient été rendus ou avaient besoin d'être corrigés.

## 12. Composants de l'hypergraphe

### 12.1 Symboles et relations de base

Identifier séparément une pomme en particulier, la catégorie de pommes et la catégorie de fruits. Fixez la dimension et la version avant de lire l'exemple de notation.

|Notation|Sens|Exemple|
|---|---|---|
|x ∈ S|Appartenance à un sous-ensemble de Li|Spécimen a ∈ Pommes|
|S ⊆ T|Tout élément de S appartient à T|Pommes ⊆ Fruits|
|T ⊃ S|T contient strictement S|Fruits ⊃ Pommes|
|H(V, R)|Le modèle R relie les participants V|A cueille la pomme a dans le verger B|

De l'adhésion à a dans les pommes et l'inclusion des pommes dans les fruits, en déduire que a appartient aux fruits. Vérifiez d'abord que Apples appartient à la même classification dans les deux utilisations. Un aliment et une marque portant le même nom ne peuvent pas concéder cette inférence.

### 12.2 Nœuds d'entité physique

Chaque nœud marque un objet ou un événement identifiable. Enregistrez son identifiant, ses critères de reconnaissance, son intervalle d'existence, sa source d'observation et sa version d'ancrage. Différents noms peuvent se référer à un objet et un nom à différents objets. Vérifier l'identité dans les deux sens avant de fusionner.

Une liste de notes perd l'ordre, les intervalles et la durée dans une mélodie. Utilisez Flow pour préserver l'intervalle de processus, les conditions de continuité de l'identité et la séquence originale pour l'examen.

### 12.3 Nœuds d'entité théorique

Enregistrez les phénomènes sources, les règles, la portée et les falsificateurs potentiels. Distinguer la première dénomination d'une relation à partir du moment où elle peut avoir tenu. Une théorie ultérieure peut guider un test rétrospectif.

### 12.4 Hyperedges et rôles des participants

Une pomme cueillie a de l'arbre C dans le verger B. Il s'agit d'une personne, d'un emplacement, d'un arbre et de fruits. Une visite du verger, de l'arbre portant des fruits et de la pomme pourrait être vraie à différentes occasions.

Une hyperarête lie les rôles dans un même événement. L'échange de rôles peut changer le sens tout en conservant des nœuds identiques. Enregistrez HEID, participants et rôles, modèle, trois horodatages, chemin d'ancrage, validité et version.

|Champ|Exemple|
|---|---|
|Relation et rôles|Je choisis. Agent A, emplacement B, arbre source C, objet a.|
|Fenêtre d'événement|09:00 à 09:01 à une date spécifiée avec une horloge commune.|
|Voie d'essai|Suivre la même pomme en continu de branche à main.|
|Invalidation|Un écart de caméra permet la substitution ou l'emplacement, personne et le temps ne peuvent pas être alignés.|

Des ancres manquantes, un modèle inapplicable, des conflits de temps, des motifs non traçables ou une dépendance totalement fermée empêchent l'utilisation comme relation établie.

### 12.5 Modèles de relation

La couche métalogique spécifie la conjonction, la disjonction, la négation et l'implication. Les relations abstraites couvrent la composition, l'inclusion, le contact, l'action et l'orientation. Des modèles de comportement concrets donnent les rôles et les tests nécessaires pour des actes comme la cueillette. Indiquer comment un nouveau modèle est dérivé et ce qui distingue les actions à proximité.

### 12.6 Dimensions des nids et orthogonales

Classer une pomme par variété, par lot de récolte et par propriétaire. Le même objet a des critères distincts pour chaque dimension. Orthogonale signifie qu'il peut être classé séparément sans assumer l'indépendance statistique. La variété ne peut établir la propriété. Liez-les à l'aide de preuves comme la vente et la livraison.

## 13. Meta-mappers et règles de génération

### 13.1 Onze métacarteurs

Les méta-mappers définissent les opérations graphes élémentaires. Les candidats générés doivent réussir les vérifications en 13.2 avant de les réutiliser en inférence.

|Symbole|Fonctionnement|Vérification|
|---|---|---|
|1|Comptage discret|Pouvons-nous distinguer les objets et éviter le double comptage?|
|∈|Membres|L'objet répond-il aux critères de cette version?|
|Abst|Abstraction|Les caractéristiques partagées peuvent-elles être retracées à des exemples et testées contre des contre-exemples?|
|Flow|Processus|Quand commence-t-elle et se termine-t-elle? Quelle structure perdrait la discrétisation ?|
|∧|Conjonction|Les affirmations peuvent-elles se tenir dans les mêmes conditions?|
|¬|Négation|La preuve exclut-t-elle l'affaire ou a-t-on simplement omis de l'observer?|
|→|Cartographie dirigée|Quelle direction et quelles conditions s'appliquent? La causalité a besoin d'éléments de preuve indépendants.|
|∨|Disjonction|Quelles sont les solutions de rechange qui ne sont pas testées ou qui ne le sont pas? Plusieurs peuvent-ils tenir ?|
|=|Équivalence ou fusion|Les deux identifiants conduisent-ils au même objet dans le même domaine et le même temps ?|
|Timbre|Temps de liaison|L'existence, l'observation et le jugement sont-ils distingués?|
|Non-circularité|Vérification de la dépendance|Est-ce que le chemin est fermé ? Y a-t-il une ancre indépendante ?|

Ces opérations appartiennent à la version actuelle. S'ils ne peuvent représenter un objet, enregistrez l'échec, proposez une correction et conservez les versions sous 9.3.

#### La portée de la négation

Aucune balle rouge n'a été trouvée dans la zone visible. Il n'y a pas de boule rouge dans la boîte. Si un diviseur cache la moitié de la boîte, le premier peut être vrai alors que le second reste indéterminé. L'exclusion exige une couverture de la portée pertinente.

### 13.2 Conditions pour une génération valide

Vérifiez cet ordre lors de la construction. Réutiliser les résultats tout en étant valides et revérifier les chemins affectés lorsque les prémisses, les versions ou les preuves changent.

|Étape|Décision|En cas d'échec|
|---|---|---|
|1|Séparer les observations brutes du Li extrait|Préserver les observations sans les promouvoir dans les lois.|
|2|Vérifier les ancrages requis|Énumérez les objets manquants et les tests.|
|3|Heure de vérification|Les relations simultanées ont besoin d'un intervalle de chevauchement. Conflits de drapeaux.|
|4|Vérifier les dimensions et la médiation|Conserver un candidat lorsqu'aucune chaîne ne relie les critères.|
|5|Contrôle de la circularité|Marquer les arguments entièrement fermés qui manquent de soutien indépendant comme logiquement invalides.|
|6|Vérifier la traçabilité|Suspendre la confiance si les sources et les versions ne peuvent pas être récupérées.|
|7|Rechercher des contre-exemples|Affinez, révisez ou retirez la cartographie si un contre-exemple se tient.|

Considérez-Toutes les révolutions impliquent la résistance à l'oppression.- Si la résistance définit les révolutions sélectionnées, la trouver dans tous les exemples ne fait que répéter la définition. Un test empirique nécessite des critères de sélection indépendants et des façons d'identifier l'oppression, la réponse et la résistance.

### 13.3 Génération par dimensions

Une pomme est une classification biologique, un travailleur un rôle social et la sélection d'une action. Voir quelqu'un prendre du fruit d'un arbre et le mettre dans un conteneur relie la personne, l'objet et l'action. L'emploi en tant que ramasseur exige des preuves d'arrangements de travail ou de motifs équivalents.

Une chaîne de phénomènes médiateurs soutient chaque lien supplémentaire. La preuve d'une couche ne peut pas automatiquement combler une lacune dans la suivante.

### 13.4 La génération des premiers principes

Lorsque les classes et les cartes existantes ne représentent pas un phénomène, VE tire une nouvelle explication candidate du phénomène lui-même.

Enregistrer une chaîne contrôlable indépendamment, extraire une explication et préciser ses limites. Testez-le contre la chaîne, vérifiez l'autonomie et la compatibilité du temps. Reliez les trois timestamps et créez des ancrages et des structures graphes après validation.

Pour les relations dérivées de Li validé, listez les prémisses, les règles et les étapes. Une dérivation peut proposer une observation. La compatibilité avec les connaissances existantes ne peut à elle seule établir que l'observation a été faite.

### 13.5 Ancrages et suspensions

L'information la plus utile dans une évaluation incomplète est ce qu'il faut tester ensuite.

|Point d'arrêt|Élément manquant|Quand réessayer|
|---|---|---|
|Échec de l'ancrage|Critères permettant de distinguer l'objet ou la relation|Nouveau matériel ou méthode d'identification.|
|Essai d'existence incomplète|Preuves établissant ou excluant l'existence|Couverture plus étendue, suppression de l'obstruction ou des documents indépendants.|
|Observation manquante|Insuffisance des preuves et absence d'analyse vérifiable|Préciser le temps et la méthode d'observation.|
|Suspension du jugement|Dérivés vérifiables en attente d'observation|Fenêtre d'observation, locaux révisés ou contre-exemple.|

Toutes les lignes sont indéterminées et les raisons peuvent se chevaucher. En cas de suspension, signaler le prélèvement, la portée, les preuves indépendantes, les contre-exemples possibles et les observations nécessaires. Sans un modèle de probabilité étalonné, il est probable qu'il ne peut pas être converti en un nombre.

Une conclusion tirée conditionnellement d'une demande suspendue doit conserver cette qualité. Tester séparément les trajectoires indépendantes. Un écart dans une branche n'a pas besoin d'invalider chaque branche.

### 13.6 Quand former un nouveau sous-ensemble de Li

Vérifier l'identité et la méthode de l'échantillon avant de décider si une ancienne définition est trop étroite, si les preuves sont incomplètes ou si une nouvelle catégorie est nécessaire.

Supposons qu'une classification exige la naissance vivante de tous les mammifères. Le platypus défie cette condition. Le maintien de son statut de mammifère nécessite une révision de l'exclusion des couches d'oeufs. Les monotrémes peuvent être placés dans des mammifères. Le fait de les placer aux côtés des mammifères au même niveau irait à l'encontre de cette adhésion.

#### Six conditions

Vérifiez que l'objet est ancré et que les classes existantes n'expriment pas une distinction pertinente. Vérifier que de nouvelles caractéristiques peuvent être testées indépendamment et que la définition est non circulaire. Remplir les délais et les versions, puis préciser les conditions de déclassement, de fusion et de révision. Un changement de nom à lui seul ne peut pas créer une classe.

#### Présentation et examen

Inclure la définition précédente, le contre-exemple, les critères proposés, les membres touchés et les ancrages. Effectuer des vérifications préliminaires et lier le temps avant d'admettre un candidat. L'accusé de réception par un noeud indépendant indique la réception sans accord.

|Condition|Traitement|
|---|---|
|Aucun accusé de réception indépendant sous 30 jours|Rester en attente, sans activation.|
|Premier accusé indépendant|Ouvrir une seconde période de 30 jours pour l’examen.|
|Examen indépendant favorable|Marquer comme vérifié et publier la démarche et sa portée.|
|Délai écoulé sans contre-exemple valide ni avis favorable|Autoriser un usage provisoire en attendant un examen actif.|
|Contre-exemple valide à tout moment|Suspendre les applications concernées, publier le contre-exemple et demander une correction.|

Les deux chemins peuvent fonctionner ensemble. L'utilisation provisoire ne confère jamais automatiquement le statut de révision. Les versions révisées restent ouvertes aux contre-exemples. L'utilisation d'essai est une règle de collaboration. La preuve détermine les réclamations individuelles. Gardez les versions, les objections et les motifs ouverts à une inspection indépendante.

## 14. Connaissances distribuées

### 14.1 Émergence

Deux nœuds indépendants étudient les mêmes pommes. L'un enregistre la variété et la maturité, l'autre le transport et les dommages. Une fois que leurs lots, temps et identifiants correspondent, ils peuvent demander comment la maturité se rapporte aux pertes sans avoir conçu un graphe complet à l'avance.

VE appelle cette formation de structures partagées à partir de l'émergence des opérations locales. Les nœuds partagent les règles initiales de la cartographie, de la génération, des premiers principes, de la classification, de la circulaire et du temps. La question de savoir si cela produit des structures stables et utiles nécessite des essais.

### 14.2 Nœuds de racine et de VEAI

Les nœuds VEAI observent, proposent, testent et maintiennent les versions locales. Un noeud racine reçoit, agrége, compile et distribue les requêtes d'enregistrements et de réponses. Il n'a pas de pouvoir spécial pour décider des faits pour les autres. Les nœuds peuvent fonctionner hors ligne et comparer les différences après la reconnexion.

### 14.3 Tables rondes et bases de données externes

Les noeuds peuvent convoquer une table ronde temporaire pour concilier les définitions ou examiner les désaccords. Échanger des chemins et répéter les tests les uns des autres. Consigner les conditions d'accord ou conserver les résultats et le premier point de divergence.

Conserver les images, les journaux, les archives et les relevés de capteurs dans les bases de données externes. Les nœuds peuvent extraire des chaînes candidates. La collecte à elle seule ne peut pas qualifier la matière première d'ancre.

### 14.4 Agrégation, compilation et distribution

Les bénéficiaires peuvent refuser les mises à jour progressives, les reporter ou conserver des fourchettes. Comparez les manifestes, les règles de compilation et les versions de distribution lorsque les miroirs ne sont pas d'accord. Ajouter les corrections tout en conservant les documents contestés. Rétroviseur, vérification et remplacement indépendants contre une seule autorité.

## 15. Construction, intégration et limites

### 15.1 Priorités de mise en œuvre

Construisez d'abord une procédure autonome. Avec de petits ensembles d'essais, pouvons-nous reproduire un résultat, localiser le support manquant après avoir retiré des preuves clés et corriger un jugement tout en préservant son histoire quand un contre-exemple arrive?

Entreposez séparément les propositions originales, les atomes, les ancres et les jugements successifs. Les dépôts partagés, les hypergraphies et la coopération entre noeuds sont présentés plus tard. Une fois le processus contrôlable, les modèles de langue peuvent suggérer des classifications et des liens entre les dimensions.

### 15.2 Intégration avec de grands modèles linguistiques

|Calque|Responsabilité|Essai|
|---|---|---|
|Examen des produits|Assertions factuelles distinctes, hypothèses et inconnues.|L'occlusion transforme-t-elle "unseen" en "absent" ?|
|Coopération neurosymbolique|Le modèle suggère des candidats. Une procédure symbolique retrace les prémisses, les ancres et les versions.|L'enlèvement de preuves cruciales peut-il rétablir un verdict indéterminé?|
|Représentations des vecteurs|Explorez les représentations de nœuds, hyperarêtes et versions pour les modèles.|Un modèle persiste-t-il en citant une conclusion remplacée?|

Ces propositions peuvent être testées séparément. Retirez ou corrigez de fausses affirmations factuelles. Les inconnus peuvent apparaître comme des questions ou des hypothèses qualifiées. Citez une fausse proposition de discussion qui diffère de l'affirmer.

### 15.3 Limites du système

Limites concernant les choses physiques. Le graphe conserve Li déjà extrait. Une couverture plus large ne peut pas établir une connaissance exhaustive de Wu.

Autoévaluation. Que veut dire « VE est vrai » ? Si la seule justification est que VE se déclare vrai, la conclusion sert déjà de prémisse. L’autoréférence ne mène pas nécessairement à un paradoxe. Cette boucle sans ancrage indépendant ne permet toutefois aucune autojustification.

Si tout verdict déterminé de VE est censé être correct pour toute proposition applicable, l’affirmation est universelle. Une vérification au cas par cas exigerait d’épuiser les cas. Une seule erreur vérifiée indépendamment dans les conditions prévues suffit à la réfuter. Une preuve générale demanderait un système formel, des hypothèses et un critère de correction. Aucune preuve de ce type n’est donnée ici.

Distinguer exactitude et couverture. Une procédure qui répond toujours « indéterminé » pourrait éviter toute erreur sans être utile. Présenter séparément les nombres de résultats corrects, incorrects et indéterminés ainsi que leurs motifs.

Limites d'accès à la première personne. AI peut reconnaître les rapports d'expérience et tester les faits publics associés. Je ne peux pas lui donner le point de vue de la première personne.

> L’évaluation peut être achevée alors que l’étude de son objet se poursuit.

## Annexe A. Formules et conditions d’exécution

### A.1 Identité dans l'ancrage

> Parce que A, donc A. / A, parce que A. / A, donc A.

Le premier A commence l'identification. Le deuxième indique ce qu'une identification a réussi à renvoyer. L'opération échoue sans référent. La lecture de ce document comme preuve de la proposition A par A conduirait à la circulaire dont il est question au paragraphe 4.3.

L'expression « A » signifie également que les caractéristiques utilisées pour identifier un objet à une occasion ne l'épuisent pas.

### A.2 La formule d'ancrage

`True(P,R,Te) ⇔ ∃E [Entity(P,E,R,Te) ∧ Exists(E,R,Te)]`

P est une assertion désambiguée, R le domaine et E l'objet ou la configuration identifié dans toutes ses conditions. Te, To et Tj abbreviate T_exist , T_observe et T_judge . Gardez le référent fixé tout au long d'un jugement.

### A.3 Vérité observée

`True_obs(P,R,Te,To) ⇔ ∃E [Entity(P,E,R,Te) ∧ Exists(E,R,Te) ∧ Witnessed(E,R,Te,To)]`

L'observation doit correspondre aux exigences relatives à l'objet, au temps et aux essais. La simple existence d'un dossier d'observation ne peut garantir cela.

### A.4 Non-circularité

`True_obs(P,R,Te,To) ⇒ ¬Closed(Dep(P),R,Te)`

Le Dep(P) indique les motifs de l'arrêt. Fermé désigne les dépendances nécessaires qui restent complètement fermées sans ancre indépendante efficace après des contrôles externes. Vérifiez les ancres lorsqu'un cycle apparaît. L'absence de cycles ne peut à elle seule établir la vérité.

### A.5 Tableau des décisions

Le premier est une conclusion négative, le second un état de preuve. Consigner la preuve avant d'appliquer le tableau.

Après vérification préliminaire et contrôle d'accès, enregistrement de l'identification K, soutien suffisant S et motifs suffisants d'exclusion D pour la même lecture. Le soutien et l'exclusion doivent couvrir la portée et le temps cibles et répondre aux critères d'observation du domaine. Non, cela signifie que la vérification n'a pas trouvé de motifs suffisants.

|K|S|D|Verdict|Motif ou action|
|---|---|---|---|---|
|Échec|—|—|Indéterminé|Expliquez pourquoi l'ancrage a échoué.|
|Réussite|Oui|Non|Vrai|Indiquer les éléments à l’appui.|
|Réussite|Non|Oui|Faux|Donnez le chemin de l'exclusion.|
|Réussite|Non|Non|Indéterminé|Préciser les lacunes. Suspendre le jugement si le § 13.5 s’applique.|
|Réussite|Oui|Oui|Indéterminé|Des enregistrements contradictoires. Examiner l'identité, le temps, la méthode et la version.|

Les éléments non vérifiés attendent l'examen et ne peuvent pas par défaut à Non. Marquer un argument circulaire totalement non soutenu comme logiquement invalide et chercher des motifs indépendants. Signaler indéterminé si aucun chemin n'est disponible ou si l'accès à la première personne fait défaut. Marquer un test d'attribut qui n'a pas été utilisé parce que sa prémisse a été exclue comme inapplicable.

### A.6 Version de dépôt

`Version(E, n + 1) = Version(E, n) + 1`

n nombres complétés annexes dans une série. Conserver les horodatages originaux. Les fourchettes nécessitent des identificateurs de nœuds et des versions mères. L'appariement d'entiers ne peut à eux seuls établir l'identité entre les nœuds.

### A.7 Chaînes requises pour les entités théoriques

`Admitted(E,R_E,Te) ⇒ PhenomenonChain(E,Te)`

Cela s'applique aux entités théoriques. Admissibilité des moyens éligibles à l'inférence dans le domaine de l'entité. Une chaîne de phénomènes est nécessaire. L'autre génération et les vérifications d'évaluation doivent également passer.

### A.8 Heure

`True(P,R,t1) ⇏ True(P,R,t2)    [t1 ≠ t2]`

La vérité à un moment donné ne peut établir la vérité à un autre. Les éléments de preuve couvrant un intervalle peuvent étayer des jugements à l'intérieur de celui-ci si les motifs de la couverture sont énoncés.

### A.9 Séparation de domaine

R_E , R_S et R_O indiquer l'entité, les domaines symboliques et d'observation. P_E , P_S et P_O indiquer les lectures d'une expression dans chacune.

`True(P_E,R_E,Te) ⇏ True(P_S,R_S,Te)`

`True(P_S,R_S,Te) ⇏ True(P_O,R_O,Te)`

`True(P_O,R_O,Te) ⇏ True(P_E,R_E,Te)`

La vérité dans un domaine ne peut en elle-même conférer la vérité dans un autre. Expliquez comment les données interdomaines relient un enregistrement source à une affirmation cible et testez-le dans le domaine cible.

### A.10 Génération d'une entité de processus

`Flow(σ) → ProcessNode(σ)`

φ désigne un processus publiquement observable prolongé dans le temps. Utilisez un noeud de processus lorsque des nœuds isolés perdent des relations temporelles essentielles. Consigner l'intervalle, la méthode, les critères de reconnaissance et la chaîne de phénomènes. Contrôlez la circularité. La flèche ici indique la génération.

#### Notation et portée

⇔ indique l’équivalence, ⇒ l’implication, ⇏ l’absence de déduction à partir du seul membre gauche, ¬ la négation, ∧ la conjonction et ∃ la quantification existentielle. Préciser le sens des flèches dans chaque modèle. Distinguer chronologie, dépendance des preuves et implication.

## Annexe B. Termes clés

### B.1 Arrêt et domaines

|Terme|Signification en VE|
|---|---|
|Valeur de vérité|Indique si une assertion tient pour son référent, son domaine et son temps.|
|Vérité métaphysique|La condition dans l'axiome, indépendamment d'un juge particulier obtenant la preuve.|
|Vérité observée|La vérité peut être signalée après ancrage, existence et contrôles d'observation dans le domaine pertinent.|
|Peut-être invariant|Une véritable proposition peut continuer à s'inscrire dans son champ d'application théorique.|
|Domaine des entités|Wu et Li. Les entités physiques et théoriques sont publiquement vérifiables.|
|Domaine symbolique|Signes, institutions, règles formelles et textes explicatifs dans un système déterminé.|
|Domaine de l’expérience vécue|Expérience donnée directement à son sujet.|
|Domaine du réel|Ce qui reste inépuisable par les jugements dans les trois domaines.|
|Ancrage|Identification d'un objet ou d'une relation par des critères explicites et un chemin traçable.|
|Essai d'existence|Vérifier si un objet ou une relation identifié obtient dans l'intervalle cible.|
|Chaîne de phénomènes|Événements, mesures et liens contrôlables indépendamment à la base d'une entité théorique.|
|Ancre extérieure|Un enregistrement indépendant valide soutenant le postulat pertinent en dehors de la boucle.|
|Suspension du jugement|Une raison pour un verdict indéterminé. Une prédiction vérifiable attend l'observation.|
|Trois horodatés|Temps d'existence, d'observation et de jugement.|

### B.2 Limites terminologiques

L'observation décrit comment les preuves sont obtenues. Le domaine d'observation restreint ceux qui peuvent confirmer l'expérience. Un domaine détermine les critères de test. Une dimension se classe généralement à l'intérieur du graphe. Les classifications multiples d'une pomme n'ajoutent pas de domaines.

### B.3 Wu, Li et génération

|Terme|Signification en VE|
|---|---|
|Wu|L’ensemble des entités physiques, y compris les observateurs et leurs instruments.|
|Li|L’ensemble des entités théoriques, à l’exclusion des constructions purement symboliques.|
|Validé Li|Li avec une chaîne de phénomènes contrôlables répondant aux contraintes applicables.|
|Construction purement symbolique|Une construction tenant seulement dans un système de symboles, sans chaîne physique correspondante de phénomènes.|
|Sous-ensemble de Li|Une collection organisée selon une dimension et des critères d'adhésion.|
|Noeud|Un identifiant d'entité dans le graphe. Les nœuds de processus préservent la durée.|
|Hyperedge|Une structure reliant les participants à une relation par rôle.|
|Modèle de relation|Règles pour le type, les rôles, la direction, les conditions et les essais.|
|Méta-cuivre|Une opération générant ou limitant des structures graphes sous 13.1.|
|Chaîne de médiation|Phénomène supportant indépendamment un lien transversal.|

### B.4 Stockage et collaboration

|Terme|Signification en VE|
|---|---|
|Référentiel de vérité|Ancrages d'entités et de relations en version dans les domaines d'entités et symboliques.|
|Hypergraphe de vérité|Une structure extensible de cartes Wu-Li, de membres et d'hyperarêtes limités par l'ancrage.|
|Noeud VEAI|Un nœud informatique local indépendant avec des règles d'évaluation et de génération.|
|Noeud racine|Un nœud partagé reçoit, regroupe, compile et distribue des documents.|
|Table ronde|Un protocole temporaire pour l'échange de chemins, l'examen indépendant et les différences de marquage.|
|Émergence|La génération locale selon des règles initiales communes produit progressivement des cartes plus larges.|
|Alignement des versions|Comparaison des versions et des sources entre les nœuds avec des différences traçables conservées.|

## Annexe C. Procédure rapide

### C.1 De la phrase à la déclaration

|Étape|Décision|Si les conditions échouent|
|---|---|---|
|1 Registre|Enregistrer le texte, la source, le temps cible et le contexte.|Énumérer les autres lectures de références ambiguës.|
|2 Vérification préalable|Dépendances des traces et cycles de contrôle pour les ancres externes.|Marquer un argument complètement clos sans motifs indépendants logiquement invalide.|
|3 Se décomposer|Préserver les quantificateurs, la négation et les prémisses nécessaires lors de l'identification des atomes.|Retournez de nouvelles dépendances pour prévérifier.|
|4 Identifier|Établir le domaine, l'accès, l'objet, la relation et les rôles.|Respecter les limites de la première personne. Essayez de nouvelles ancres après une visite.|
|5 Existence|Vérifiez la couverture et les preuves à l'heure cible.|Expliquez tout test d'existence incomplet.|
|6 Observation|Appliquer A.5 pour soutenir et exclure. Retourne vrai, faux ou indéterminé.|Énumérer les conflits et les prévisions de drapeau en attente d'observation au titre du 13.5.|
|7 Rapport|Lister les résultats par domaine avec les motifs, les versions et les chemins de révision.|Ne jamais combler une lacune en utilisant le verdict d'un autre domaine.|

### C.2 Examen

À neuf heures, il y avait une balle rouge dans la boîte A. Une photographie à travers un trou à neuf montre la moitié avant sans une balle rouge. Une vue complète à cinq derniers neuf ne montre aucune balle rouge.

La première vue manque une partie de la boîte. La seconde ne peut pas régler son contenu cinq minutes plus tôt. Sans preuve excluant les changements intervenant, le résultat pour neuf demeure indéterminé parce que le critère d'existence est incomplet.

Si une autre vue synchronisée à neuf montre une boule rouge derrière le diviseur, ajoutez un nouveau jugement. Préserver l'ancien rapport afin que les évaluateurs puissent voir pourquoi la conclusion a changé.

## Paternité et droits d’auteur

### Origines et déclaration de l'auteur

P. Wang a proposé les axiomes, la procédure et l'architecture de VE. L'auteur a utilisé des modèles d'IA pour examiner les arguments et affiner la structure. AI a aidé à l'édition, à la réécriture et à la traduction. Le texte chinois simplifié régit toutes les traductions.

L'auteur reconnaît l'influence des trois registres de Lacan. Les quatre domaines et critères utilisés ici suivent les définitions du présent document.

Le chapitre 3 présente les questions à l'étude. Des exemples hypothétiques illustrent des tests de procédure et ne constituent pas des constatations empiriques indépendantes.

### Enregistrement de la version

Auteur · P. Wang

Révisé à partir du manuscrit chinois 1.0.4.

Livre blanc 1.1.0 · 2026-12-15

Projet · https://github.com/PingWang-1984/ve-whitepaper

### Droit d'auteur et autorisations

© 2026 P. Wang. Certains droits réservés. Les conditions du texte sont régies par les accords correspondants.

Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0) permet la copie, le partage et l'adaptation, y compris l'utilisation commerciale, sous réserve de ses conditions.

Licence · https://creativecommons.org/licenses/by-sa/4.0/

Pour la recherche, l’enseignement et la publication, consulter [Academic-Use-Agreement.md](../Academic-Use-Agreement.md). Pour les usages hors licence générale, voir [COMMERCIAL.md](../COMMERCIAL.md) et contacter l’auteur.

Débat · https://github.com/PingWang-1984/ve-whitepaper/issues

Personne à contacter 198914151+PingWang-1984@users.noreply.github.com
