# Fiches de match : entretien CortAIx du lundi 24/08, 15h

> Fabriquées le 2026-08-21 par six agents en parallèle sur le corpus validé
> (`recits-entretien-cortaix.md`, les 11 sujets de Michel, `knowledge.md`, `ME.md`, le manifeste,
> le rapport apprentissage). Chaque thème a été relu par un vérificateur adverse (fidélité au
> corpus, pièges interdits, forme). Les thèmes 4 et 6 ont été vérifiés à la main, leur
> vérificateur automatique ayant échoué.
>
> **48 fiches, 16 entrées de glossaire.** Le même contenu est chargé dans le copilote
> (`dossiers/thales-cortaix.json`) : testé, 12 reformulations sur 12 retrouvent leur fiche.
>
> **Mode d'emploi.** L'amorce est le déclencheur de mémoire (5 mots, lisible d'un coup d'œil),
> la phrase est ce qui se dit **telle quelle** pour relancer la parole, l'appui est ce qu'il y a
> derrière si on creuse. Réviser dans cet ordre : les 6 amorces d'un thème d'abord, les phrases
> ensuite, les appuis seulement si le temps le permet.


## 1. Apprentissage et montée en compétences (axe 1 d'Olivier, terrain de Hartland)

### Comment tu fais monter en compétences une équipe ?

**Amorce :** Revue = lieu d'apprentissage

**À dire :** « Je ne fais pas monter une équipe à coups de formations : la revue de code devient le lieu d'apprentissage, c'est le seul rituel qui existe déjà tous les jours. »

**Appui :** Matière retenue par François le 20/08 : la revue de code comme lieu d'apprentissage, seul rituel quotidien déjà en place où personne n'a besoin d'être convoqué. Preuves Google : readability née de Craig Silverstein (employé n°3) relisant ligne à ligne le premier commit important de chaque arrivant ; ~20 % des ingénieurs participent, 1-2 % certifient. UN seul chiffre à l'oral : les modifications d'un certifié demandent statistiquement moins de temps de revue (effet mesuré, pas déclaré). Trois transpositions pour une squad de 8 : mentor hors ligne hiérarchique, point de revue daté (un mois), rotation du relecteur. Ancrage : en DO-178B DAL A la revue est obligatoire et tracée. Précaution : chiffres de sources Google, pas un audit externe ; ne pas les enchaîner.

### Tu as une équipe, ils doivent changer d'architecture et ils ne la connaissent pas. Que fais-tu pour les accompagner ?

**Amorce :** GADIRS : standards remontent, revue contrôle

**À dire :** « Je l'ai vécu sur le GADIRS : les standards ne descendaient pas d'en haut, ils remontaient des débriefs d'équipe, et la revue de conception servait de point de contrôle. »

**Appui :** Récit GADIRS servi à Michel Kettenhoven et validé par lui : introduire l'agilité dans du critique = modifier le cadre méthodologique. Standards enrichis par les débriefs d'équipe, vérifiés au plus tard en revue de conception (ils remontent de la pratique, la revue est le point de contrôle, pas le point de départ). Pour diffuser une pratique nouvelle : mob programming (on n'apprend pas le TDD dans un support, on l'apprend à côté de quelqu'un qui le tient), dojo sur branche jetable du dépôt. Parade « pas de choix, pas de design » : itératif vs cycle en V, critère le délai, prix la dette documentaire au niveau de la conception, choisie, nommée, située.

### Environnement Java, ils doivent passer à Golang. Comment tu les rends autonomes le plus vite possible ?

**Amorce :** Go : désapprendre Java, zéro bluff

**À dire :** « Je ne pratique pas Go et je ne vais pas faire semblant. Mais le risque, je le connais : écrire du Java en Go. Le vrai travail, c'est désapprendre. »

**Appui :** Question type rapportée d'Olivier. Le vrai sujet est de DÉSAPPRENDRE Java, pas d'apprendre Go : le risque est d'écrire du Java en Go. Piège 9 absolu : François ne pratique pas Go et refuse de faire semblant, même réflexe que son refus du 12/08 de répondre à une question formulée sur Go. Mode d'emploi validé : nommer la limite, montrer la méthode pour aller chercher, puis retourner la question (« et vous, comment vous voyez ça ? »). Un coach adore quelqu'un qui apprend PENDANT l'entretien ; face à quelqu'un d'aussi profond, le bluff se voit à la seconde.

### Et concrètement, tu installerais ça comment, des katas dans une équipe qui livre ?

**Amorce :** Créneau fixe, kata = diagnostic

**À dire :** « Je pose un créneau fixe au calendrier : un dojo « quand on aura le temps » n'a jamais lieu. L'animation tourne, le kata se choisit sur le défaut observé. »

**Appui :** M4.L3 : créneau fixe et protégé (une heure par semaine ou deux heures toutes les deux semaines, posé au calendrier ; il survit au rush ou il meurt au premier) ; l'animation tourne, sinon c'est le cours du coach ; le kata se choisit sur le défaut observé (équipe qui mocke tout : Trip Service ; legacy : Gilded Rose ; saute le refactor : ping-pong avec gardien du cycle) ; rien ne se discute sans code à l'écran ; JAMAIS d'évaluation dans un dojo, justifié aussi par la vallée de Hartland (au plus bas de sa courbe, l'évaluer = le pousser dehors, cf. recits-entretien-cortaix.md). Piège 7 : la spirale n'est pas « son modèle », il cite Burch, Bruner, Shu Ha Ri et écrit « the synthesis is my own ».

### Une heure par semaine pour huit développeurs, c'est une journée-homme par semaine. Tu justifies ça comment ?

**Amorce :** Simulateur : réglementaire, sinon ça saute

**À dire :** « J'apporte l'exemple du simulateur : le pilote s'entraîne sur des pannes qu'il ne verra jamais, et c'est réglementaire, précisément parce que ce temps sauterait sinon à la première tension. »

**Appui :** Conviction d'Olivier : demi-journée hebdo bloquée pour katas et travail ensemble, analogie du pompier qui se forme sur son temps de travail. Prolongement de François, plus fort : l'aéronautique a institutionnalisé l'entraînement hors production, un pilote fait des heures de simulateur sur des pannes qu'il ne verra jamais, et c'est réglementaire précisément parce que ce temps sauterait sinon à la première tension de planning. Le vrai sujet n'est pas d'instaurer le créneau mais de le DÉFENDRE quand le PO débarque : le présenter comme de la réduction de risque, et s'il est sacrifié, le tracer comme une dette datée. Faute de mesure directe (syllabus M4.L3) : taille des PR, temps de revue, part de tests écrits avant le code, pratiques qui apparaissent spontanément en production.

### Un kata c'est un problème jouet. Comment tu fais passer ça dans le vrai code ?

**Amorce :** Curseur réel/sécurité, quatre dispositifs

**À dire :** « Plus le support d'entraînement est réel, meilleur est le transfert et plus faible la sécurité : je ne maximise pas les deux, je déplace le curseur avec le temps. »

**Appui :** C'est THE GAP de Hartland, sa « question de vingt ans » : arriver avec une réponse construite, pas une liste de katas. Principe : plus le support d'entraînement est réel, meilleur le transfert et plus faible la sécurité ; on ne maximise pas les deux, on déplace le curseur avec le temps. Quatre dispositifs, du plus fort au plus léger : kata maison (la classe qui a fait mal cette semaine, réduite en extrait autonome, jouée en randori sur branche jetable), billet de retour (une phrase « où retrouve-t-on ce cas chez nous » qui devient un vrai ticket), point de revue temporaire avec date de sortie, pair de suivi dans la semaine. Signaux honnêtes : une pratique apparaît en revue sans être demandée, quelqu'un d'autre propose le kata suivant. Tout le reste est mesure de façade.

### Et vous, comment vous apprenez ?

**Amorce :** ISAE-SUPAERO 2012, preuve vivante

**À dire :** « En 2012, en pleine période de management, j'ai repris une formation diplômante à l'ISAE-SUPAERO en logiciel embarqué : je refusais de devenir un manager qui ne comprend plus son équipe. »

**Appui :** Formulation validée du parcours : démonstration vivante de l'axe 1. ISAE-SUPAERO en développement logiciel embarqué repris EN COURS DE CARRIÈRE (2012-2013), en pleine période de management. Plus la formation de ses propres équipes ET des fournisseurs à la DO-178 chez Safran : la rigueur tenue au quotidien par ceux qui codent, pas contrôlée en fin de cycle. Depuis deux ans, code à plein temps. Piège 10 si la question glisse vers les communautés : point blanc assumé, réponse validée (labs Kubernetes réels sur sa propre infra, « ce qui me manque, c'est le miroir des pairs »), ne jamais promettre SoCraTes.

### On envoie les gens en formation et rien ne change au retour. Qu'est-ce que tu ferais différemment ?

**Amorce :** Transfert : manager direct, contrepartie g2g

**À dire :** « Je pars du prédicteur numéro un du transfert : le soutien du manager direct, pas la qualité du cours. Tant que transmettre coûte à celui qui transmet, rien ne tient. »

**Appui :** Rapport apprentissage-en-entreprise (20/08) : le prédicteur le plus fort du transfert n'est pas la qualité du cours, c'est le soutien du responsable hiérarchique direct (Baldwin et Ford 1988, Blume et al. 2010, taux de transfert moyen 10-15 %). Le g2g de Google (plus de 7 000 volontaires, ~80 % de la formation interne, détail dans recits-entretien-cortaix.md) tient par sa CONTREPARTIE : enseigner compte dans les attentes de progression de carrière. Action qu'un tech lead décide seul : décompter le temps d'accompagnement du plan de charge et le faire apparaître dans l'évaluation. Piège : ne JAMAIS citer 70-20-10 comme clé de répartition (enquête années 80, ~200 cadres, informel non mesurable).


## 2. Choix et design (« pas de choix, pas de design »)

### D'accord. Et vous aviez envisagé quoi d'autre ?

**Amorce :** Option, critère, prix. MMR.

**À dire :** « Oui, il y avait une autre option sur la table. Je vous donne les deux, le critère qui a tranché, et le prix qu'on a payé. »

**Appui :** Trois alternatives prêtes, chacune avec critère et prix : couche d'abstraction LLM vs appel direct à l'API (critère : dépendance fournisseur et obsolescence des modèles ; prix : une indirection à maintenir) ; GADIRS itératif vs cycle en V (critère : le délai ; prix : dette documentaire assumée, choisie, nommée et située sur la documentation de conception, pas sur le code ni sur la preuve) ; radioaltimètre en caractérisation vs réimplémentation d'après la spec (critère : on ignorait quelles bizarreries étaient des défauts ; prix : on a figé des comportements non voulus). Atout ultime si on conteste sa capacité d'arbitrage : MMR en DAL A, dossier et déviations défendus devant l'EASA à Cologne, un écart au référentiel assumé devant une autorité qui pouvait refuser. Piège : ne jamais énoncer une solution sans option écartée, critère et prix.

### Et sur ce point-là, précisément, qu'est-ce que vous avez conçu ?

**Amorce :** Pas conçu : convention délibérée

**À dire :** « Là je n'ai pas conçu, j'ai appliqué la convention, et c'était délibéré : l'enjeu ne méritait pas une décision. Savoir où on ne conçoit pas fait partie du design. »

**Appui :** Réponse validée à garder quand on est poussé sur un point suivi par convention, sans décision propre. C'est la parade à sa phrase de mise en défaut « pas de choix, pas de design » : on ne fabrique pas un choix rétroactif, on assume que ne pas concevoir était la décision. Ne pas s'excuser, ne pas broder : répondre à la hauteur de la question, une phrase, puis se taire et le laisser creuser.

### L'architecture hexagonale, vous l'avez pratiquée pour de vrai ?

**Amorce :** LLM : modèle = adaptateur, port secondaire

**À dire :** « Sur le serving LLM on-premise, j'ai posé une couche d'abstraction qui rend le modèle interchangeable sans toucher aux usages. J'en ai fait sans en dire le nom. »

**Appui :** Le serving LLM on-premise : dans le vocabulaire hexagonal, le modèle est un adaptateur derrière un port secondaire, et le métier ignore qui répond. Routage par criticité vers un modèle plus puissant sur les cas complexes. Alternative écartée : appel direct à l'API, plus simple, moins d'indirection ; critère : dépendance fournisseur et obsolescence des modèles ; prix : une indirection à maintenir. Détail qui prouve la lecture de Cockburn : l'hexagone n'a rien à voir avec six ports, c'est la place pour dessiner plusieurs ports. La question suivante sera « et vous testiez comment ? » (fiche suivante).

### Et vous testiez ça comment ?

**Amorce :** Deux régimes : double / évaluation

**À dire :** « L'abstraction m'a donné deux régimes de test bien séparés : le comportement du système avec un double à la place du modèle, et la qualité des réponses avec le vrai modèle. »

**Appui :** L'intention d'origine de Cockburn est la testabilité, pas l'interchangeabilité, et c'est pour ça qu'il pose la question. Deux régimes séparés : le comportement du système avec un double à la place du modèle, sans GPU ni latence ; la qualité des réponses avec le vrai modèle, en pipelines d'évaluation continue. Beaucoup d'équipes mélangent les deux et obtiennent une suite lente qui ne teste rien de fiable. Réserve honnête à sortir soi-même : le routage par criticité est une règle métier, sa place est dans le domaine ; s'il glisse dans l'adaptateur, on garde le schéma et on perd le bénéfice, le défaut que Cockburn signale lui-même. Piège : l'évaluation du moteur documentaire sur plus de 1 400 questions de référence est du data-driven testing, JAMAIS le présenter comme du TDD.

### Quelle différence vous faites entre hexagonale et clean architecture ?

**Amorce :** Hexa frontière, clean cercles

**À dire :** « L'hexagonale prescrit la frontière et rien de l'intérieur ; la clean ajoute les cercles nommés et la règle de dépendance. Je choisis selon la maturité de l'équipe. »

**Appui :** Hexagonale : la frontière seulement, elle ne dit rien de l'architecture interne du domaine. Oignon : ajoute un modèle de domaine explicite au centre. Clean : la plus prescriptive, quatre cercles nommés (entités, cas d'usage, adaptateurs d'interface, frameworks et pilotes) et la règle de dépendance vers l'intérieur, permise par l'inversion des dépendances. Le choix : hexagonale quand on veut la frontière sans imposer l'intérieur, clean quand l'équipe a besoin d'un cadre nommé et partagé ; le critère est la maturité de l'équipe autant que la complexité du domaine. Limite de la clean : sur un service modeste, la gymnastique de traduction entre modèles coûte plus qu'elle ne rapporte.

### Le DDD, vous l'avez pratiqué ?

**Amorce :** Aveu, puis Lisbonne + fiscal

**À dire :** « C'est le module dont je maîtrise le moins le vocabulaire canonique, autant le dire tout de suite. En revanche j'ai rencontré le problème qu'il adresse, deux fois. »

**Appui :** L'aveu tenu, sans se sous-vendre : ne pas maîtriser le vocabulaire canonique et ne pas connaître le problème sont deux choses différentes. Deux rencontres du problème : le rapatriement d'une activité de développement de Lisbonne à Paris, où l'actif réel du transfert était le langage métier de l'équipe, pas le code (le langage omniprésent, que personne n'avait écrit) ; et le moteur de recherche documentaire fiscal, où tout le travail réconciliait la question de l'usager avec le langage de l'administration : deux contextes qui nomment différemment la même réalité, une traduction à construire plutôt qu'un vocabulaire unique à imposer. Si on creuse, trois notions seulement : langage omniprésent, contexte borné, couche anticorruption.

### Les design patterns, vous vous en servez comment ?

**Amorce :** Vocabulaire, pas catalogue ; singleton non

**À dire :** « Pour moi c'est un vocabulaire pour nommer une intention, pas un catalogue. Dans mon serving LLM, le modèle est un adaptateur, l'escalade une chaîne de responsabilité. »

**Appui :** Vocabulaire pour nommer une intention, pas catalogue à appliquer. Ancrés dans son code : adaptateur (le modèle du serving LLM), stratégie, chaîne de responsabilité (l'escalade vers un modèle plus puissant), décorateur, façade. Ceux qu'on évite, et il testera ce point : le singleton, de l'état global déguisé qui tue la testabilité ; la fabrique abstraite posée avant d'avoir deux implémentations réelles, de la flexibilité payée d'avance. Fermeture élégante : une bonne partie des patterns compense des limites des langages de l'époque ; en fonctionnel, la stratégie devient une fonction passée en paramètre et le pattern disparaît.

### Quand est-ce que vous remplacez une conditionnelle par du polymorphisme ?

**Amorce :** Cas fermés : conditionnelle lisible

**À dire :** « Quand les cas sont stables et fermés, je garde le branchement explicite, il se lit mieux. Le polymorphisme se paie en indirection, je le réserve aux cas ouverts. »

**Appui :** Le critère validé : cas stables et fermés = branchement explicite, plus lisible qu'une hiérarchie éclatée dans six fichiers ; cas ouverts qui vont grandir = polymorphisme, payé en indirection. Le lien craft à placer : remplacer une conditionnelle par du polymorphisme est au catalogue Fowler, et le polymorphisme est le mécanisme de l'inversion de dépendance, sans lui pas d'hexagonale. Liskov comme critère de légitimité d'une hiérarchie. Formes à savoir nommer : sous-typage, paramétrique, ad hoc, structurel. Piège : le polymorphisme structurel c'est Go, que François ne pratique pas ; le dire plutôt que faire semblant.


## 3. Pression, delivery, écosystèmes pressurisants (axe 2)

### Il faut livrer cette itération. Ordre de livrer. On sacrifie les tests. Vous faites quoi ?

**Amorce :** Oui. Périmètre d'abord, dette datée

**À dire :** « D'accord, on livre. Mais mon premier levier c'est le périmètre, pas les tests : qu'est-ce qu'on sort de l'itération pour livrer moins, et garanti ? »

**Appui :** LA mise en situation type d'Olivier (croisement axes 2 et 3). Réponse validée : ne jamais dire non. Dire oui, puis jouer le premier levier, le PÉRIMÈTRE, pas la qualité : livrer moins, mais garanti. Ensuite dire explicitement ce qu'on ne garantit plus sur ce qui part, et tracer la dette avec une date. Piège : ne pas se poser en héros qui refuse l'ordre, Olivier cherche quelqu'un qui fasse tampon avec lui, pas un zélote.

### Racontez-moi une fois où vous avez dû arbitrer entre la qualité et le délai.

**Amorce :** GADIRS : dette conception choisie, située

**À dire :** « Sur le GADIRS de l'A400M, j'ai introduit de l'agilité dans du critique en assumant une dette documentaire sur la conception, jamais sur le code ni sur la preuve. »

**Appui :** GADIRS (GNSS Air Data Inertial Reference System), A400M, 2009-2012, responsable métier logiciel critique chez Safran. Agilité introduite dans du DAL A sous DO-178B pour tenir délais et qualité. Le code maquette issu de la spec haut niveau était inutilisable : phase de redesign tranchée après la revue intermédiaire. Dette documentaire choisie, nommée, SITUÉE sur la conception, jamais sur le code ni la preuve. Alternative écartée : cycle en V classique ; critère : le délai ; prix : la dette documentaire. Répond d'avance à « pas de choix, pas de design ».

### Et cette dette, qu'est-ce qui la rendait tenable ? Vous l'avez rattrapée comment ?

**Amorce :** Interfaces centralisées, standards remontent, revue

**À dire :** « Ce qui la rendait tenable, c'est un focus sur les interfaces : un outil centralisé de génération avec les fournisseurs, parce qu'une erreur coûte le plus cher à l'intégration. »

**Appui :** Ce qui rend l'arbitrage GADIRS tenable : gros focus sur les interfaces entre fonctions, avec un outil CENTRALISÉ de génération des interfaces avec les fournisseurs, qui anticipe les problèmes de version entre composants. Logique : accepter la dette là où elle se rattrape, mettre l'effort là où une erreur coûte le plus, à l'intégration. Et les standards ne descendaient pas d'en haut : enrichis par les débriefs d'équipe, vérifiés au plus tard en revue de conception. La revue est le point de contrôle, pas le point de départ.

### La pression, vous la receviez ou vous la portiez ? C'était qui, le responsable du délai ?

**Amorce :** Jalons : calendrier ET rigueur

**À dire :** « Les jalons programme étaient sous ma responsabilité : je portais le calendrier, et c'est moi qui décidais quand même où allait la rigueur. »

**Appui :** La tenue des jalons programme du GADIRS était SOUS SA responsabilité : il ne conseillait pas sur la méthode, il portait le calendrier ET décidait où allait la rigueur. C'est ce qui rend l'arbitrage crédible. Parallèle direct avec le poste : la pression vient du produit et de la release, Olivier cherche quelqu'un qui fasse tampon AVEC lui. Munition voisine : équipe de 10 chez Safran, projet de réduction du temps de développement de 30 %.

### Des acteurs aux intérêts divergents, sous contrainte de délai : vous tenez ça comment ?

**Amorce :** Fournisseurs formés, rigueur au quotidien

**À dire :** « Sur le GADIRS, j'ai formé mes équipes et les fournisseurs au référentiel DO-178 : la rigueur se tient au quotidien, pas en fin de cycle. »

**Appui :** GADIRS : cycle itératif avec développeurs internes ET fournisseurs, sous certification et délai, intérêts divergents. La rigueur devait être tenue au quotidien par ceux qui codaient, pas contrôlée en fin de cycle : d'où la formation des équipes, fournisseurs compris, au référentiel DO-178. Munition écho au classifié de la mission : au départ d'ArianeGroup, sujet DRSF, la DGA (Direction générale de l'armement) demandant à héberger les développements logiciels dans ses locaux. Aussi : déploiement de pratiques multi-entités (MTU Brême).

### Vous bloquez une demi-journée par semaine pour l'entraînement de l'équipe. Le PO veut la récupérer pour tenir la release. Vous faites quoi ?

**Amorce :** Simulateur réglementaire, sinon ça saute

**À dire :** « Je défends ce créneau comme l'aéronautique défend le simulateur : réglementaire, précisément parce que ce temps sauterait à la première tension de planning. »

**Appui :** Conviction d'Olivier : demi-journée hebdo de katas, analogie du pompier. Prolongement de François, plus fort : l'aéronautique a institutionnalisé l'entraînement hors production, le simulateur est réglementaire précisément parce que ce temps sauterait à la première tension de planning. Le vrai sujet n'est pas d'instaurer le créneau, c'est de le DÉFENDRE quand le PO débarque : le présenter comme de la réduction de risque, et s'il est sacrifié, le tracer comme une dette datée. Même mécanique que la mise en situation des tests.

### Comment vous voyez votre place entre le PO qui réclame la release et l'équipe ?

**Amorce :** Ligne 4 : partenariat, le tampon

**À dire :** « La quatrième ligne du manifeste de 2009 dit partenariats productifs, pas juste collaboration : pour moi c'est le lead qui fait tampon entre le PO et l'équipe. »

**Appui :** La quatrième ligne du manifeste : « non seulement la collaboration avec les clients, mais aussi des partenariats productifs ». C'est la posture du lead qui fait tampon entre un PO qui réclame la release et une équipe sous pression, le besoin nommé par Olivier le 11/08. François est signataire. Pièges : attribution correcte, le manifeste vient du sommet de Libertyville, décembre 2008, publié mars 2009, JAMAIS « le manifeste d'Uncle Bob ». Et sa forme : il AJOUTE (« non seulement, mais aussi »), il ne corrige pas l'agilité, il refuse qu'elle excuse le code sale.

### Une exigence qui change en plein développement, alors que tout est déjà testé : vous gérez ça comment ?

**Amorce :** MOPS renormalisées : impact sous preuve

**À dire :** « Je l'ai vécu au niveau maximal : une norme d'interopérabilité renormalisée en cours de développement, sur du DAL A déjà prouvé. La traçabilité me disait exactement quoi rejouer. »

**Appui :** MMR (Multi-Mode Receiver, récepteur multimode d'aide à l'atterrissage), DAL A sous DO-178B, dossier et déviations défendus devant l'EASA à Cologne. Fait saillant : la renormalisation de l'interopérabilité air-sol (les MOPS dont il est co-auteur) en cours de développement, sur du logiciel déjà écrit et déjà prouvé. Analyse d'impact sous contrainte de preuve : avec la traçabilité tenue, une exigence qui change dit immédiatement quels tests rejouer. Ouverture possible vers le Model-Based Testing d'Olivier : le modèle qui change régénère les tests. Piège : les vecteurs G4+ ne sont PAS du TDD.


## 4. Stratégies de test (axe 3, le critère bloquant)

### Quel niveau de couverture de test vous visez, et pourquoi celui-là ?

**Amorce :** GADIRS : MC/DC imposé

**À dire :** « En DAL A, sur la GADIRS, le critère d'arrêt était cent pour cent de MC/DC, et ça ne se discutait pas ; la vraie question, c'est ce que ce chiffre veut dire. »

**Appui :** GADIRS (Safran, A400M), DAL A sous DO-178B : le critère d'arrêt EST 100 % de couverture MC/DC, non négociable. Les tests sont dérivés des exigences ; la couverture structurelle sert de révélateur : ce qui reste non couvert est un test manquant, une exigence manquante, ou du code mort à justifier. Le pourcentage est une conséquence, pas un objectif. Hors certification : garder le raisonnement, abandonner le chiffre unique, moduler par criticité, traiter un trou comme une question à instruire. PIÈGE : ne JAMAIS ouvrir par « je ne pilote pas par un pourcentage », la GADIRS contredirait la phrase suivante.

### Et en prenant du recul, vous voyez quel autre schéma que la couverture structurelle ?

**Amorce :** Reqtify : exigences orphelines, impact

**À dire :** « L'autre schéma, c'est la couverture des exigences : Reqtify me disait quelle exigence est vérifiée par quel test, et surtout ce qui reste orphelin. »

**Appui :** La couverture des EXIGENCES, pratiquée avec Reqtify chez Safran (atelier G4+, DOORS pour les exigences, Synergy en configuration) : quelle exigence est vérifiée par quel test, et ce qui reste orphelin. Deuxième étage : l'ANALYSE D'IMPACT : la traçabilité tenue, une exigence qui change dit immédiatement quels tests rejouer ; le non certifié a gagné en vitesse et perdu ça, on relance toute la suite. Ouvre sur le Model-Based Testing d'Olivier (Smartesting) : une allusion maximum, « vous venez du test basé sur les modèles », jamais son CV.

### Vous récupérez cinq millions de lignes sans tests. Vous commencez par quoi ?

**Amorce :** Legacy : caractériser, coutures, parallèle

**À dire :** « D'abord un harnais de tests de caractérisation : je fige ce que le système fait, bizarreries comprises, parce qu'on ne sait pas encore lesquelles sont des fonctionnalités. »

**Appui :** Le filet d'abord : tests de caractérisation qui figent ce que le système FAIT, bizarreries comprises, approval testing, coutures pour isoler, puis remplacement progressif (strangler fig, branch by abstraction) et exécution en parallèle sur le critique : ancien et nouveau tournent ensemble, l'ancien fait foi. Jamais de réécriture d'un bloc, jamais de correction de bug pendant la caractérisation : on ne sait pas encore quelles bizarreries sont des défauts et lesquelles des fonctionnalités. Mesurer avant de coder : hotspots = complexité croisée avec la fréquence de modification.

### Et ce filet de caractérisation, il vous a déjà trahi ?

**Amorce :** Radioaltimètre : lissage perdu

**À dire :** « Oui : sur un radioaltimètre passé d'analogique en numérique, on avait raison sur la méthode, et on est quand même tombés dans un piège. »

**Appui :** LE récit en or : radioaltimètre analogique passé en numérique, François tech lead faisant fonction. Méthode juste (caractérisation, bizarreries comprises), piège quand même : l'analogique lissait les relevés par inertie physique, le numérique remontait fidèlement chaque irrégularité du sol ; techniquement plus juste, et le pilote stupéfait. Leçon : la caractérisation fige ce que le système fait, pas ce que l'utilisateur attend ; on perd les exigences implicites, effets de bord de l'implémentation. La chute = vérification parfaite, validation ratée. POINT OUVERT : la fin de l'histoire n'est pas documentée, ne pas l'inventer.

### Un mock, un stub, un fake : c'est quoi la différence pour vous ?

**Amorce :** Stub donne, mock exige

**À dire :** « Ce qui les distingue, ce n'est pas leur forme, c'est ce qu'on vérifie avec : le stub donne, le spy note, le mock exige, le fake fait. »

**Appui :** Taxonomie de Meszaros popularisée par Fowler : dummy remplit une signature, stub donne des réponses, spy note ce qu'il reçoit, mock exige et échoue si l'interaction diffère, fake fait (vraie implémentation simplifiée, base en mémoire). Ligne de partage : stub et fake servent la vérification d'ÉTAT, le mock la vérification d'INTERACTION, exactement ce qui sépare les écoles classiciste et londonienne du TDD. Limite : trop de mocks couple les tests à la mécanique interne ; et ne pas simuler ce qu'on ne possède pas : adaptateur possédé, fake derrière, tests de contrat contre le vrai service.

### Le TDD, vous le pratiquez vraiment ? Et en quoi c'est mal ?

**Amorce :** TDD en remise en route

**À dire :** « Honnêtement, le cycle strict rouge-vert-refactor, je suis en train de le remettre en route ; ce que je pratique depuis toujours, c'est le comportement décrit avant le code. »

**Appui :** Zéro bluff : le cycle strict rouge-vert-refactor est en remise en route, pas dix ans de rituel. Les vecteurs G4+ n'étaient PAS du TDD : écrits par des équipes indépendantes, exigence DO-178B, objectif la preuve, pas la conception ; ce qui reste transposable, le comportement décrit avant le code. Anti-zélote : citer le test-induced design damage (DHH) et la réponse d'Uncle Bob (TDD Harms Architecture) ; inadapté à l'exploratoire, à la perf, au legacy sans caractérisation. Puis retourner la question validée : « indépendance de vérification imposée, comment vous articulez ça avec le TDD ? »

### Le BDD, vous en avez fait quelque part ?

**Amorce :** MOPS : trois amigos air-sol

**À dire :** « Sans l'outillage, oui : co-auteur des MOPS d'interopérabilité air-sol, où le vrai travail était de faire écrire une définition vérifiable de ce que veut dire réussir. »

**Appui :** Co-auteur des MOPS (Minimum Operational Performance Standards) d'interopérabilité air-sol du système d'atterrissage : faire écrire, par des acteurs qui ne parlent pas le même langage, une définition vérifiable de ce que veut dire réussir. Supérieur au BDD classique : un contrat entre organisations qui ne se font pas confiance, parfois concurrentes, là où les trois amigos accordent trois personnes du même bord. Critère commun : si on ne sait pas comment vérifier qu'on a réussi, la phrase ne rentre pas dans le document. Limite du BDD : le prendre pour un outil de test ; le bénéfice est dans la conversation.

### Une partie du code est générée par l'IA. Comment vous savez que ses tests valent quelque chose ?

**Amorce :** Mutation démasque le test tautologique

**À dire :** « Une suite verte ne me dit rien sur un test généré : le score de mutation est la seule mesure qui démasque un test tautologique. »

**Appui :** Le code généré déjoue les métriques classiques (bien nommé, complexité basse, linters verts). Le SCORE DE MUTATION est la seule mesure qui démasque un test généré tautologique ; autour : équivalence différentielle quand le neuf remplace l'existant, taux de réécriture dans les semaines qui suivent, et la question que personne ne pose : quelle part du code fusionné a été réellement lue. Pont avec Hartland : « AI is a multiplier, and a multiplier has a sign », citer une fois puis du vécu. PIÈGE : la déclaration d'Uncle Bob sur la revue remplacée par la mutation n'est pas confirmée, ne pas la citer.


## 5. Cycle de vie, CI/CD, legacy, outillage (leur radar de 5 M de lignes)

### On a un radar de cinq millions de lignes à moderniser. Vous commencez par quoi ?

**Amorce :** Radar : hotspots d'abord, jamais bloc

**À dire :** « La première décision, c'est ce qu'on ne touche pas : on refactore les zones qui changent souvent, mesurées sur l'historique du dépôt, jamais le système entier. »

**Appui :** La méthode en 5 temps : 1) décider ce qu'on ne touche pas (on refactore les zones à changement fréquent, pas le système) ; 2) mesurer avant de coder : hotspots = complexité croisée avec la fréquence de modification dans l'historique du dépôt, plus couplage temporel et carte de connaissance ; 3) remplacement progressif : strangler fig par défaut, branch by abstraction pour l'interne, couche anticorruption ; 4) le filet (fiche suivante) ; 5) découper par capacité métier et accepter que l'organisation suive (loi de Conway). Option écartée à nommer (parade « pas de choix, pas de design ») : la réécriture d'un bloc, qui gèle les évolutions et fait redécouvrir à la main des règles métier non documentées.

### Et votre filet de sécurité pendant le remplacement, c'est quoi ?

**Amorce :** Parallèle : l'ancien fait foi

**À dire :** « On fait tourner l'ancien et le nouveau en parallèle sur le critique, l'ancien fait foi. Et j'ai appris la limite de ce filet sur un radioaltimètre. »

**Appui :** Tests de caractérisation, approval testing, et sur le critique l'exécution en parallèle : ancien et nouveau tournent ensemble, l'ancien fait foi, on compare avant bascule. Puis LA meilleure anecdote du dossier : le radioaltimètre analogique passé en numérique (il était tech lead faisant fonction). Caractérisation faite dans les règles, et piège quand même : l'analogique lissait les relevés par inertie physique, le numérique plus juste stupéfiait le pilote. Leçon : la caractérisation fige ce que le système FAIT, pas ce que l'utilisateur ATTEND ; les exigences implicites (effets de bord de l'implémentation) se perdent. C'est la morale vérification parfaite / validation ratée. Fin de l'histoire inconnue : ne pas inventer de chute.

### Concrètement, votre chaîne CI aujourd'hui, elle ressemble à quoi ?

**Amorce :** GitHub Actions ; déploiement manuel assumé

**À dire :** « Sur mon SaaS, GitHub Actions à chaque pull request : lint, typage, tests avec couverture, commitlint. Le déploiement est scripté mais manuel, autant le dire. »

**Appui :** Le SaaS de prospection : GitHub Actions déclenché sur pull request (build sur deux versions de Node, lint, contrôle de types, tests avec couverture, commitlint), pre-commit husky + lint-staged qui rejoue lint et typage, publication par semantic-release. PIÈGE : le déploiement est scripté (build local, archive, pm2, rechargement nginx) mais MANUEL ; jamais dire « déploiement continu ». Une partie de l'outillage vient du squelette SaaS de départ : si interrogé, le dire dans cet ordre (il tourne, sur son code, avec ses tests). Le code du SaaS est généré par IA : l'annoncer soi-même dès que le sujet arrive, celui qui le dit garde la main.

### Vous avez fait du certifié : qu'est-ce que ce monde-là apprend à une chaîne CI/CD moderne ?

**Amorce :** DOORS Reqtify Synergy : gates payés

**À dire :** « Ma chaîne, c'était DOORS pour les exigences, Reqtify pour la couverture d'exigences, Synergy pour la config : de la traçabilité et des gates, payés en lourdeur documentaire. »

**Appui :** La chaîne réelle Safran, atelier logiciel interne G4+ : DOORS pour les exigences, Reqtify pour la couverture d'exigences, Synergy pour la configuration, vecteurs de test écrits par des équipes indépendantes. PIÈGE : ces vecteurs ne sont PAS du TDD (objectif : la preuve, pas la conception) ; ce qui est transposable, c'est que la description du comportement existe avant le code. La phrase de synthèse validée : le certifié avait la traçabilité et les gates, payés par une lourdeur documentaire ; l'agile les a abandonnés pour la vitesse ; les outils d'agents les ramènent parce qu'ils redeviennent automatisables. François a pratiqué la version la plus lourde et travaille avec la plus légère.

### Une exigence change en cours de route : vous rejouez quels tests ?

**Amorce :** Exigence change : quels tests rejouer

**À dire :** « Avec la traçabilité tenue, une exigence qui changeait me disait immédiatement quels tests rejouer. Le logiciel non certifié a gagné en vitesse et il a perdu ça. »

**Appui :** L'angle le plus original du dossier : l'analyse d'impact. Avec la traçabilité tenue (DOORS + Reqtify), une exigence qui change dit immédiatement quels tests rejouer et ce qui reste orphelin. Le logiciel non certifié a gagné en vitesse et perdu ça : on relance toute la suite parce qu'on ne sait plus ce qui dépend de quoi. Ouvre directement sur le Model-Based Testing d'Olivier (Smartesting, CertifyIt) : le modèle qui change régénère les tests. Une allusion maximum : « vous venez du test basé sur les modèles », pas plus. La couverture des exigences est aussi la réponse « autre schéma » à sa question bloquante sur la couverture.

### Comment vous faites confiance à du code que vous n'avez pas écrit ?

**Amorce :** SCADE 2009 : contrainte de preuve

**À dire :** « J'ai commencé par générer du code sous contrainte de preuve, SCADE et Simulink sur le GADIRS en 2009 : la qualification portait sur la chaîne de génération elle-même. »

**Appui :** Le fil directeur validé, formulation à servir dès qu'on parle de code généré : SCADE et Simulink sur le GADIRS (2009-2012, A400M), où le modèle produit le code et où la qualification porte sur la chaîne de génération autant que sur le résultat. Puis deux ans avec des générateurs sans contrainte, les LLM, qui produisent vite sans rien garantir. Ce qu'il installe aujourd'hui (hexagonale en amont, TDD ensuite), c'est « le retour de la contrainte de preuve, par une autre porte ». PIÈGE : jamais « retour vers le craft », François n'y était pas avant. Pont avec la thèse de Hartland (l'IA amplifie ce qui est déjà là) : citer une fois, attribuer, repartir sur du vécu.

### Pourquoi Node et Express sur votre SaaS, et pas Python ?

**Amorce :** Node : un langage, prix mono-thread

**À dire :** « Le front était déjà en TypeScript : un seul langage sur les deux moitiés. J'ai écarté FastAPI, que je pratique, parce que deux langages coûtaient deux écosystèmes. »

**Appui :** Poser la distinction d'entrée : JavaScript le langage, Node.js l'environnement d'exécution, Express le framework. Le choix : front en Next.js/TypeScript, donc un seul langage sur les deux moitiés, types partagés, zéro rupture de contexte ; charge dominée par des attentes réseau (prospection, paiement, LLM), le modèle non bloquant est fait pour ça. La limite, assumée : un seul fil d'exécution, tout calcul lourd bloque le reste, d'où files de tâches et workers séparés ; le typage vient de TypeScript à la compilation, pas du runtime. Alternative écartée : FastAPI, qu'il pratique. Critère : deux langages = deux écosystèmes pour un seul développeur. Structure complète options/critère/prix : parade à « pas de choix, pas de design ».

### Vous parlez de Kubernetes durci dans votre dossier : c'était quoi, ce durcissement ?

**Amorce :** K8s : mon infra, trois semaines

**À dire :** « C'est un lab monté sur ma propre infra il y a trois semaines, pas de la prod client : refus réseau par défaut, et un pod intrus réellement bloqué. »

**Appui :** PIÈGE OBLIGATOIRE : dire d'entrée « sur ma propre infra, il y a trois semaines » (lab du 10/08), sinon on entend de la prod client. Le contenu, réel et vérifiable : ServiceAccounts dédiés sans jeton monté, NetworkPolicies en refus par défaut avec trois flux et un pod intrus effectivement bloqué, Pod Security Standards restricted avec refus d'admission observé puis mise en conformité, sondes et preStop après un trou de service au rollout (mesuré : 127 requêtes, zéro échec). Si on creuse la plateforme : nginx et Traefik en série sur son VPS (nginx en 443 avec les certificats, puis NodePort 30080 de Traefik, Ingress, Service ; servicelb désactivé pour que nginx garde 80/443).


## 6. Agents IA et positionnement personnel (le terrain de Hartland)

### Concrètement, qu'est-ce que tu fais avec des agents IA dans ton travail de développement ?

**Amorce :** BMAD : bmad-secu créé, TEA

**À dire :** « Je fais travailler des agents qui jouent les rôles d'une équipe agile, et quand la passe de revue sécurité manquait au catalogue, j'ai écrit le module moi-même. »

**Appui :** BMAD : des agents jouent les rôles d'une équipe agile (PRD, architecture, stories, dev). Il a créé le module bmad-secu parce que la passe de revue sécurité OWASP manquait au catalogue. TEA (Test Architect) : matrice exigences vers tests vers code avec décision de gate, soit Reqtify sans la licence ; risques notés probabilité fois impact, la logique des DAL. Nuance anti-naïveté à garder : ce scoring reste un dire d'expert au seuil conventionnel, pas une analyse de sécurité démontrable comme en aéronautique.

### Quel est ton rapport au code que tu n'as pas écrit toi-même ?

**Amorce :** SCADE 2009, LLM, contrainte revient

**À dire :** « Je génère du code depuis 2009, SCADE et Simulink sur le GADIRS, sous contrainte de preuve. Les modèles de langage génèrent sans rien garantir, et je réinstalle cette contrainte. »

**Appui :** Le fil directeur validé en trois temps : SCADE et Simulink sur le GADIRS, où le modèle produit le code et où la qualification porte sur la chaîne de génération ; puis deux ans de générateurs sans contrainte, les LLM, qui produisent vite sans rien garantir ; aujourd'hui l'hexagonale en amont et le TDD ensuite, le retour de la contrainte par une autre porte. La question « faire confiance à du code que je n'ai pas écrit » est traitée depuis 2009, quinze ans avant l'IA. PIÈGE : jamais dire « retour vers le craft », François n'y était pas avant.

### Vous vous reconnaissez dans le mouvement craft ?

**Amorce :** Pas craft : logiciel critique

**À dire :** « Je ne viens pas du mouvement craft, je viens du logiciel critique, où la qualité était une exigence de certification. Aujourd'hui, vos outils deviennent les miens. »

**Appui :** Positionnement validé par François le 17/08 : pas une identité, un instrument de mesure du code généré. Il a signé le manifeste : à amener collé au choix vécu mcp-gmail (refonte hexagonale décidée alors que le service tournait en prod, parce que la duplication à l'octet près pour une deuxième boîte annonçait la suite). Attribution exacte : sommet de Libertyville, décembre 2008, publié mars 2009. PIÈGE : jamais « le manifeste d'Uncle Bob », et ne pas revendiquer une appartenance qu'un signataire testerait aussitôt.

### Quel est le principal risque quand une équipe adopte des agents IA ?

**Amorce :** Multiplicateur : un signe. iTrust

**À dire :** « Vous l'avez écrit, un multiplicateur a un signe. Je l'ai vérifié sur un copilote de parsing : sans filet, l'agent amplifie la dette autant que les forces. »

**Appui :** La thèse de Hartland, « AI is a multiplier, and a multiplier has a sign » : point d'accord vérifié, à citer UNE fois puis enchaîner sur du vécu. Le vécu : le copilote de parsing iTrust, où sans filet (tests, frontières, caractérisation) l'agent amplifie la dette existante exactement comme il amplifie les forces. PIÈGE : ne pas réciter son blog, une seule citation, et attribuer ce qu'on emprunte (registre qui lui parle : il cite lui-même ses sources).

### Comment tu juges la qualité d'un code généré par une IA ?

**Amorce :** Duplication, mutation, réécriture. Lu ?

**À dire :** « Le code généré déjoue les métriques classiques, il est propre en surface. Mon premier signal, c'est la duplication, parce qu'un agent régénère au lieu de réutiliser. »

**Appui :** Précaution d'ouverture : le code généré déjoue les métriques classiques (bien nommé, complexité basse, linters verts). Trois familles : statique, la duplication en premier signal (l'agent régénère au lieu de réutiliser), couplage, tests d'architecture, paquets qui existent vraiment ; dynamique, le score de mutation (seule mesure qui démasque un test tautologique), équivalence différentielle ; dans le temps, le taux de réécriture du code généré, le plus honnête. Et la métrique que personne ne pose : quelle part du code fusionné a été réellement lue par un humain.

### Et comment tu empêches un agent de dupliquer ?

**Amorce :** Amnésique : prothèse de mémoire

**À dire :** « Un agent ne duplique pas parce qu'il code mal, il duplique parce qu'il est amnésique. Est-ce que vous avez tenté quelque chose pour lui donner cette mémoire ? »

**Appui :** Un agent ne duplique pas parce qu'il code mal, il duplique parce qu'il est amnésique. Piste : le Code Health de Tornhill (note 1 à 10 de difficulté cognitive pour un humain), et le serveur MCP CodeScene open source, local, comme prothèse de mémoire structurelle : où sont les abstractions, quelles frontières, ce que la dernière passe a dégradé. Tornhill est une référence de leur culture. PIÈGE : à poser EN QUESTION (« vous avez tenté quelque chose dans ce sens ? »), jamais en solution ; Olivier a une conférence qui s'appelle « infliger de l'aide ». En classifié : installation sur site et accord, à poser en question aussi.

### Ton SaaS, il est maintenable ? Comment tu le sais ?

**Amorce :** Généré : l'annoncer. CI réelle

**À dire :** « Ce code est généré, je préfère vous le dire moi-même. Ce qui le tient, c'est la CI sur chaque pull request, et le TDD est mon chantier suivant. »

**Appui :** Annoncer soi-même que le front Next.js et le back sont générés, dès que la slide arrive : celui qui le dit garde la main. Ce qui existe vraiment : GitHub Actions sur pull request (deux versions de Node, lint, types, tests avec couverture, commitlint), husky en pre-commit, semantic-release ; déploiement scripté et MANUEL. PIÈGES : jamais « déploiement continu », jamais l'autofinancement. L'absence de TDD s'y voit le plus, et c'est ce qui justifie que ce soit le chantier suivant.

### Tu participes à des communautés, des conférences, SoCraTes ?

**Amorce :** Manque : miroir des pairs

**À dire :** « Non, je ne fréquente ni forums ni communautés. Ce qui me manque, c'est le miroir des pairs, et c'est une des choses que je viens chercher ici. »

**Appui :** Point blanc assumé, réponse validée : non, la confrontation passe ailleurs, former des équipes toujours nouvelles et apprendre en construisant sur des manques précis. Exemple daté : Kubernetes, durcissement de cluster et chaîne CI, montés pour de vrai il y a trois semaines. PIÈGES : ne jamais promettre d'aller à SoCraTes (la question reviendrait dans six mois) ; préciser « sur ma propre infra, il y a trois semaines », jamais laisser entendre de la prod client. Le manque nommé devient une raison de venir.


## Glossaire du jargon prévisible

| Terme | Ce que c'est | Mon accroche |
|---|---|---|
| **randori** | Format de dojo : le groupe résout un kata en TDD devant un écran partagé, en binôme qui tourne au clavier, et le code est jeté à la fin. | C'est le format que je prévois pour le kata maison : prendre l'extrait du code de l'équipe qui a fait mal cette semaine, le rendre autonome, et le jouer en randori sur une branche jetable, ce qui règle d'un coup la question du transfert vers le vrai code. |
| **code retreat** | Journée d'entraînement communautaire où l'on réécrit plusieurs fois le même problème (souvent le jeu de la vie de Conway) sous contraintes, en jetant le code après chaque session ; format popularisé par Corey Haines. | Je n'y ai jamais participé et je le dis : ma pratique délibérée passe par des labs choisis pour combler un manque précis, comme le durcissement Kubernetes monté sur ma propre infra il y a trois semaines, et ce qui me manque, le miroir des pairs, est une des choses que je viens chercher ici. |
| **ping-pong TDD** | Variante du pair programming : l'un écrit le test qui échoue, l'autre écrit le code qui le fait passer, puis les rôles s'inversent. | Je retrouve cette discipline dans mon pair programming quotidien avec un agent comme copilote : quelqu'un tient le clavier, quelqu'un tient le cap, et je viens de rejouer le Bowling Game et FizzBuzz en TDD pour remettre le cycle strict en route, c'est un chantier en cours, pas dix ans de rituel. |
| **couture (seam)** | Endroit d'un code legacy où l'on peut changer le comportement sans modifier le code lui-même, pour y glisser un test ou une doublure ; le mot vient de Michael Feathers. | Sur un legacy comme leur radar de 5 millions de lignes, c'est là que je commence : trouver les coutures pour poser le harnais de tests de caractérisation avant de toucher à quoi que ce soit, comme on l'a fait sur le radioaltimètre. |
| **approval testing** | On capture la sortie complète du système existant, on la valide en bloc comme référence, et tout écart ultérieur devient une alerte à examiner. | C'est l'outillage du filet que j'ai posé sur le passage du radioaltimètre analogique au numérique : figer ce que le système fait, y compris ses bizarreries, parce qu'on ne savait pas lesquelles étaient des défauts et lesquelles étaient des fonctionnalités. |
| **test de mutation** | On introduit volontairement des petits bugs dans le code et on vérifie que la suite de tests les attrape : un mutant qui survit révèle un test qui ne teste rien. | Pour moi c'est la seule mesure qui démasque un test généré tautologique : le code produit par l'IA met toutes les métriques classiques au vert, et c'est le score de mutation qui dit si la suite prouve quelque chose. |
| **test-induced design damage** | Débat lancé par DHH : à force de fragmenter le code et de mocker partout pour le rendre testable, on abîme la conception ; Uncle Bob a répondu par « TDD Harms Architecture ». | C'est mon garde-fou anti-zélote : je me sers du TDD là où il conçoit, pas partout où il pourrait s'appliquer, et je vérifie l'état par défaut plutôt que les interactions pour que les tests survivent au refactoring. |
| **trois amigos** | La conversation du BDD à trois voix, métier, développeur et testeur, pour s'accorder sur des exemples concrets et vérifiables avant de coder. | Je l'ai jouée entre organisations qui ne se font pas confiance : co-auteur des MOPS d'interopérabilité air-sol du système d'atterrissage, avec le même critère, si on ne sait pas comment vérifier qu'on a réussi, la phrase ne rentre pas dans le document. |
| **strangler fig** | Remplacer un système legacy morceau par morceau, le nouveau enveloppant l'ancien jusqu'à le rendre inutile, au lieu d'une réécriture d'un bloc. | C'est mon défaut sur une refonte, et je sais ce que j'écarte et pourquoi : la réécriture d'un bloc gèle les évolutions et fait redécouvrir à la main des règles métier jamais écrites, exactement la leçon des exigences implicites que le radioaltimètre m'a coûtée. |
| **branch by abstraction** | Poser une abstraction devant un composant, y brancher progressivement la nouvelle implémentation, puis retirer l'ancienne, le tout sur le tronc, sans branche longue. | J'en ai fait le geste sans le nom sur le serving LLM : une couche qui rend le modèle interchangeable sans toucher aux usages, choisie contre l'appel direct à l'API à cause de la dépendance fournisseur, et payée par une indirection à maintenir. |
| **bus factor** | Le nombre de personnes qu'il suffirait de perdre pour bloquer le projet : un bus factor de 1 signale un savoir enfermé dans une seule tête. | En DO-178B DAL A, la revue obligatoire et tracée empêchait précisément la connaissance de rester dans une seule tête, et sur une refonte je le mesure avant de coder, avec la carte de connaissance croisée à l'historique du dépôt. |
| **InnerSource** | Appliquer les pratiques de l'open source à l'intérieur de l'entreprise : le code d'une équipe est ouvert à la lecture et aux contributions des autres équipes. | Le problème m'est connu de l'intérieur : chez Safran j'ai déployé des pratiques entre entités du groupe jusqu'à MTU à Brême, et ce qui circulait mal n'était pas le code, c'était le standard et le langage communs. |
| **Shu Ha Ri** | Les trois étapes d'apprentissage empruntées aux arts martiaux : suivre la règle, puis l'adapter, puis s'en affranchir ; Cédric Hartland le cite parmi les sources de sa spirale d'apprentissage. | Je l'ai vécu avec les standards du GADIRS : les équipes commençaient par appliquer le standard, puis les débriefs le faisaient évoluer, parce que les standards ne descendaient pas d'en haut, ils remontaient de la pratique et se vérifiaient en revue de conception. |
| **zemblanité** | Le contraire de la sérendipité : la découverte malheureuse qu'on aurait pu prévoir, la mauvaise surprise qu'on a soi-même fabriquée (mot de William Boyd, et titre d'une conférence d'Olivier Albiez). | C'est pour l'éviter que je trace la dette avec une date : quand on sacrifie les tests pour livrer, je dis oui, je joue d'abord sur le périmètre, je nomme ce qu'on ne garantit plus, et la dette datée transforme la mauvaise surprise programmée en rendez-vous. |
| **hotspot** | Zone de code à la fois complexe et fréquemment modifiée, repérée en croisant le code avec l'historique du dépôt ; le concept vient d'Adam Tornhill (Your Code as a Crime Scene). | C'est mon deuxième temps sur une refonte : mesurer avant de coder, parce qu'on ne refactore pas un système, on refactore les zones où le changement est fréquent, et le reste on décide explicitement de ne pas y toucher. |
| **Gilded Rose** | Le kata de refactoring le plus connu : un code legacy volontairement embrouillé qu'il faut faire évoluer sans le casser, en posant d'abord un filet de tests sur le comportement existant. | Il rejoue en petit ce que j'ai fait en grand sur le radioaltimètre : caractériser l'existant avant de toucher, bizarreries comprises, et j'en connais la limite pour l'avoir payée, ce filet fige ce que le système fait, pas ce que l'utilisateur attend. |
