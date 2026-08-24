# Récits pour l'entretien Olivier Albiez (CortAIx Factory)

> Matière donnée par François le 2026-08-10 au soir, après l'appel de Pierre.
> Format attendu par Olivier : trois axes, questions comportementales. On répond en récits vécus,
> pas en principes.

## Les trois axes d'Olivier

1. **Stratégie d'apprentissage** (comment on fait monter une équipe)
2. **Gestion des relations en écosystèmes pressurisants** (au pluriel : tenir des acteurs aux
   intérêts divergents sous contrainte de délai)
3. **Stratégies de test mises en place** (avec le critère bloquant : quel niveau de couverture,
   pourquoi ce niveau, et quel autre schéma en prenant du recul)

## Le récit maître : la GADIRS chez Safran, DAL A certifiée en itératif

**Il couvre les trois axes à lui seul.** Faits donnés par François :

- Équipement **GADIRS**, chez **Safran**, niveau **DAL A** (le plus critique : défaillance
  catastrophique), sous **DO-178B** (confirmé par François le 10/08). Conséquences normatives :
  **critère d'arrêt à 100 % de couverture MC/DC**, traçabilité bidirectionnelle exigence vers
  vérification, indépendance exigée sur une partie des objectifs.
- **Cycle de développement itératif et incrémental**, avec des **développeurs internes ET des
  fournisseurs**, pour raccourcir les cycles.
- Le compromis trouvé : **assumer une dette documentaire** pendant les itérations, à condition que
  la **traçabilité soit tenue en continu**. Outillage : **Synergy** (gestion de configuration) et
  **DOORS** (exigences) comme colonne vertébrale, chaque évolution rattachée à son exigence et à sa
  vérification même sans document formel produit.
- **Formation des équipes, y compris côté fournisseurs**, parce que la rigueur devait être tenue au
  quotidien par ceux qui codaient, pas contrôlée en fin de cycle.

**Lecture par axe** :
- Axe 1 : former ses propres équipes et des fournisseurs à un référentiel exigeant.
- Axe 2 : coordonner interne et fournisseurs sous contrainte de certification et de délai, avec des
  intérêts qui divergent.
- Axe 3 : la vérification comme discipline contractuelle, et la réponse à la question du recul.

**La chute, qui répond au critère bloquant sur la couverture** (formulation corrigée le 10/08 après
précision de François, l'ancienne version se contredisait) : commencer par le régime, pas par le
refus du chiffre. En DAL A le critère d'arrêt EST 100 % de MC/DC, et ça ne se discute pas. Le point
qui compte est ce que ce chiffre veut dire : **les tests sont dérivés des exigences, et la
couverture structurelle sert de révélateur**. Ce qui reste non couvert est soit un test manquant,
soit une exigence manquante, soit du code mort ou désactivé à justifier. Le pourcentage est une
conséquence, pas un objectif. Hors certification : garder le raisonnement, abandonner le chiffre
unique, moduler par criticité, et traiter un trou de couverture comme une question à instruire
plutôt que comme un score à remonter.

**⚠️ Piège de formulation** : ne JAMAIS ouvrir par « je ne pilote pas par un pourcentage », la
GADIRS contredit la phrase suivante.

## Axe 1, stratégie d'apprentissage : les autres munitions

- **Formateur aujourd'hui** sur les techniques d'aide au codage par l'IA (ORPI, Cronite,
  ClaudeCoder). Se confronter en permanence à des équipes et des contextes inconnus.
- **Formation de ses propres équipes à la DO-178** à l'époque Safran.
- **ISAE-SUPAERO en logiciel embarqué**, prise en cours de carrière : se remettre à niveau
  volontairement.
- **Ce qu'il faut assumer** : pas d'habitué des conférences type **SoCraTes**, explicitement
  importante pour Olivier. Réponse honnête, versant transmission mis en avant, et intérêt réel pour
  le format open space.

## Axe 2, écosystèmes pressurisants : les autres munitions

- **Équipe de 10 chez Safran**, projet de réduction du temps de développement (-30 %).
- **Déploiement de pratiques multi-entités** : MTU à Brême et d'autres entités du groupe Safran.
- **Sujet DRSF au départ d'ArianeGroup** : la DGA demandant à héberger les développements logiciels
  dans ses locaux. Écho direct au contexte de classification de la mission.

## Axe 3, stratégies de test : les autres munitions

- Culture de la **non-régression comme condition de livraison**, pas comme préférence d'équipe
  (Ariane 6, calculateurs de navigation).
- Sur le **legacy** (leur sujet du radar de 5 millions de lignes) : harnais de **tests de
  caractérisation**, **coutures**, **remplacement progressif**, plutôt qu'une réécriture d'un bloc.
- **Évaluation pilotée par les données** : moteur documentaire évalué sur plus de 1 400 questions
  de référence. C'est du data driven testing, à ne PAS confondre avec du TDD si le sujet est
  raconté.
- **Honnêteté à tenir** : les tests sont pratiqués systématiquement, mais le cycle TDD strict est
  une pratique en cours de remise en route, pas dix ans de rituel quotidien. Ne pas bluffer.

## Précisions données par François le 10/08 au soir (à ne pas déformer)

### La chaîne d'outillage réelle chez Safran

| Rôle | Outil |
|---|---|
| Exigences | **DOORS** |
| Traçabilité et **couverture des exigences** | **Reqtify** |
| Vecteurs de test décrivant le comportement | écrits par des **équipes indépendantes** |
| Gestion de configuration | **Synergy** |

Contexte : **atelier de développement G4+**, l'**atelier logiciel interne de Safran** (confirmé par
François le 10/08).

**⚠️ Nuance à tenir absolument : ce n'était PAS du TDD.** Les vecteurs décrivaient le comportement
attendu, mais ils étaient réalisés par des équipes indépendantes, comme l'exige la DO-178B en
DAL A. Objectif : la **preuve**, pas la conception. Le TDD, lui, fait écrire le test au développeur
avant son code, pour obtenir un retour immédiat sur le découpage, en acceptant le risque qu'il teste
ses propres angles morts. Présenter les vecteurs G4+ comme du TDD serait faux et se verrait
immédiatement face à un coach craft.

**Ce qui reste vrai et transposable** : la description du comportement existe avant le code. Qui
l'écrit dépend de ce qu'on cherche, la preuve ou la vitesse de conception.

### Les deux angles forts que ça donne

1. **La couverture des exigences comme « autre schéma »** (réponse à la question bloquante
   d'Olivier) : Reqtify mesurait quelle exigence est vérifiée par quel test, et ce qui reste
   orphelin. Ce n'est plus une théorie, c'est un outil pratiqué.
2. **L'analyse d'impact**, l'angle le plus original du dossier : avec la traçabilité tenue, une
   exigence qui change dit immédiatement quels tests rejouer. Le logiciel non certifié a gagné en
   vitesse et perdu ça : on relance toute la suite parce qu'on ne sait plus ce qui dépend de quoi.
   Ouvre directement sur le Model-Based Testing d'Olivier (Smartesting), où le modèle qui change
   régénère les tests.

### La question à lui poser sur ce terrain

« Sur des projets où l'indépendance de vérification est imposée, comment vous articulez ça avec le
TDD ? » C'est une vraie tension, rarement résolue, et elle est pile dans son domaine.

## Profil d'Olivier Albiez (sources publiques, 10/08 au soir)

**Coach software craftsmanship et agile**, co-gérant du collectif **Azaé** (Strasbourg) depuis 2015,
signataire des manifestes Agile et Artisans du Logiciel. LinkedIn : `olivieralbiez`. Son CV est
public sur azae.net (les coordonnées personnelles qui y figurent ne sont pas recopiées ici).

- **Chez Thales depuis 2018** : d'abord Digital Factory comme coach craft, aujourd'hui CortAIx.
  **Co-auteur du handbook « Systèmes d'information » de Thales.**
- Ce qu'il y fait : accompagnement craft, **formations TDD, BDD, clean code, architecture
  hexagonale, DDD, stratégie de test**, audits de code, accompagnement des Head of Disciplines vers
  la posture de manager coach, coaching individuel, résolution de conflits.
- Parcours dev : **Ubisoft 1999-2001** (Rayman II PC et PS2, protection logicielle, optimisation
  d'un moteur d'1 M de lignes), **Ariane Ingénierie 2001-2006** (installe TDD et XP sur des projets
  en difficulté), **Smartesting 2006-2013 responsable R&D** sur **CertifyIt, du Model-Based
  Testing**, **Deliverous 2014** (premier hébergeur Docker français).
- Langages : java, go, python, ruby, C, C++, Haskell, Lisp. DEA d'informatique, 1re année de thèse
  aux Mines de Paris. Anglais : technique.
- Conférences : circuit Agile Tour et FlowCon. Titres : « Voyage au centre du code », « Vous
  arrive-t-il d'infliger de l'aide ? », « La zemblanité », « Protocoles de prise de décision »,
  « La rémunération dans une entreprise agile ou libérée ».
- Univers de référence : management 3.0, entreprise libérée/opale, intelligence collective, codev,
  collectif Ajiro (« organisations saines et humaines »).

**Les quatre conséquences pour l'entretien** :
1. **Zéro récitation** : il enseigne ces définitions. Parler uniquement d'expérience vécue.
2. **Le Model-Based Testing est son terrain** : sa question « quel autre schéma » vient
   probablement de là. La réponse « couverture des exigences » en est la cousine.
3. **Posture de coach attendue, pas de chef** : « infliger de l'aide » = l'aide non demandée abîme.
4. **Le standard d'ingénierie est le sien** : demander ce qu'il couvre et ses angles morts, ne pas
   arriver en disant ce qu'il faut changer.

**Ne pas montrer qu'on a épluché son CV** : une allusion suffit (« vous venez du monde du test basé
sur les modèles »).

## L'angle « craft à l'ère des agents » (à ne pas sortir en ouverture)

**Thèse** : plus le code est produit par des agents, plus les pratiques craft deviennent
l'interface de contrôle. Quand on ne relit plus chaque ligne, il reste le test, le critère
d'acceptation et la frontière.

**Preuve côté François** : méthode BMAD (agents jouant les rôles d'une équipe agile) et création du
module `bmad-secu` parce que la passe de revue sécurité manquait au catalogue.

**Le module TEA (Test Architect Enterprise) de BMAD, qui valide la thèse** : sa raison d'être
affichée est que **les tests générés par l'IA se dégradent**. Agent « Murat », 9 workflows.
Recoupements avec le monde certifié :

| Workflow TEA | Ce qu'il fait | Équivalent chez François |
|---|---|---|
| `test-design` | risques notés probabilité × impact (échelle jusqu'à 9, seuil ≥6), priorités P0-P3, plan de couverture + NFR | la logique des DAL : l'effort de preuve suit la conséquence de la défaillance |
| `trace` | matrice exigences → tests → code, puis décision de gate (PASS/FAIL/CONCERNS/WAIVED) | **Reqtify**, sans la licence |
| `atdd` | tests d'acceptation avant implémentation, phase rouge | BDD avec la discipline du rouge |
| `nfr-assess` | audit des preuves NFR contre des seuils | dossier de certification |

Autres workflows : `framework` (Playwright/Cypress), `ci`, `automate`, `test-review` (score 0-100),
`teach-me-testing` (7 sessions). Modes d'engagement : No TEA, **TEA Solo** (projet non-BMAD),
**TEA Lite** (`automate` seul, ~30 min), TEA Academy, Integrated. **Donc utilisable sur un projet
existant ou en cours**, en autonome. Réserve : `test-design` en mode système attend un document
d'architecture, et TEA ne remplace pas les tests de caractérisation préalables sur du legacy.

**La phrase** : le certifié avait la traçabilité et les gates, payés par une lourdeur documentaire ;
l'agile les a abandonnés pour la vitesse ; les outils d'agents les ramènent parce qu'ils redeviennent
automatisables. François a pratiqué la version la plus lourde et travaille avec la plus légère.

**La nuance anti-naïveté** : le scoring de risque de ces méthodes reste un dire d'expert au seuil
conventionnel, là où la criticité aéronautique est dérivée d'une analyse de sécurité démontrable.
Outil pour structurer la conversation sur le risque, pas pour clore le débat.

## Le récit du parcours : la bonne formulation (rectifiée le 11/08)

**Première version (10/08), trop sévère** : basée sur `profil_linkedin.md`, qui ne liste que les
postes salariés, j'avais conclu que « le fil du code depuis 1999 » ne tenait pas. **C'était une
lecture incomplète** : le `ME.md` du repo contient les preuves du fil continu, et elles sont
solides.

**Les preuves à dégainer** (source : ME.md, section « L'histoire à raconter ») :
- **1999-2005** : dev embarqué C professionnel chez Thales, brevet US 20020041203 A1.
- **2005-2023, les années management** : formation diplômante **ISAE-SUPAERO développement logiciel
  embarqué EN COURS DE CARRIÈRE (2012-2013)**, certificat ENSTA, projets perso versionnés (scraper
  Binance public en 2020, robots de trading algorithmique 2023-2024, fork Quivr 2023).
- **2024-2026** : 40+ dépôts en 2 ans, app.deers.fr et chat.deers.fr en production, serveurs MCP,
  plugins Claude Code publics.

**Formulation à tenir face à Olivier** :

> J'ai piloté des programmes pendant des années sans jamais lâcher le code. En 2012, en pleine
> période de management, j'ai repris une formation diplômante à l'ISAE-SUPAERO en développement
> logiciel embarqué, parce que je refusais de devenir un manager qui ne comprend plus ce que fait
> son équipe. Et depuis deux ans, je code à plein temps.

**Pourquoi c'est son meilleur argument sur l'AXE 1** : quelqu'un qui reprend une formation
diplômante en dev au milieu d'une carrière de manager est la démonstration vivante de ce
qu'Olivier cherche à installer dans ses équipes. Ce n'est pas un discours sur l'apprentissage,
c'est une preuve.

**Ce qui reste vrai de la mise en garde** : ne pas s'appuyer sur les INTITULÉS DE POSTE pour
raconter la continuité (ils racontent le pilotage), mais sur ces preuves-là. Et l'écart avec la
fiche demeure sur le mot **full stack** avec framework front : c'est ce que le dossier de
compétences réadapté (dû à Pierre lundi 17/08) doit traiter.

## Leur sujet : refaire un radar de 5 millions de lignes

### La méthode, en cinq temps

1. **Décider ce qu'on ne touche pas.** On ne refactore pas un système, on refactore les zones où le
   changement est fréquent.
2. **Mesurer avant de coder.** Croiser complexité et fréquence de modification (historique du dépôt)
   pour sortir les **hotspots** ; ajouter le **couplage temporel** et la carte de connaissance.
3. **Remplacement progressif** : **strangler fig** par défaut, **branch by abstraction** pour les
   composants internes, **bulle de contexte** + couche anticorruption. Jamais de réécriture d'un
   bloc (gèle les évolutions, fait redécouvrir à la main des règles métier non documentées).
4. **Le filet** : tests de caractérisation, approval testing, et surtout **exécution en parallèle**
   sur le critique (ancien et nouveau tournent ensemble, l'ancien fait foi, on compare avant bascule).
5. **Découper par capacité métier** (contextes bornés) et accepter que l'organisation suive
   (**loi de Conway**).

Le craft opère en dessous, à l'échelle du module, et il est ce qui empêche la nouvelle base de
redevenir du legacy dans cinq ans.

### Juger un code généré : trois familles de métriques

Précaution : **le code généré déjoue les métriques classiques** (bien nommé, bien formaté,
complexité basse, linters au vert).

- **Statique** : la **duplication** en premier signal (l'agent régénère au lieu de réutiliser),
  couplage, cycles, **tests d'architecture** qui rendent les frontières exécutables, chaîne de
  sécurité + vérifier que les paquets importés existent réellement.
- **Dynamique** : le **score de mutation** (seule mesure qui démasque un test généré tautologique),
  tests de propriété, **équivalence différentielle** quand le neuf remplace de l'existant.
- **Dans le temps** : le **taux de réécriture** du code généré dans les semaines qui suivent (le
  plus honnête), et les quatre métriques de livraison.

**La métrique que personne ne pose** : quelle part du code fusionné a été réellement lue par un
humain. Un code que personne n'a lu est du legacy le jour de sa naissance.

### Le Code Health d'Adam Tornhill et son serveur MCP (référence, pas invention)

Idée de François validée par l'état de l'art : **CodeScene a publié un serveur MCP CodeHealth en
open source**, local, qui expose les signaux de santé du code à l'agent pendant qu'il code.

- **Code Health** : note de 1 à 10 de la **difficulté cognitive à comprendre le code pour un
  humain**. 25 à 30 facteurs selon le langage : code smells établis (God Class, Brain Method,
  violations DRY) + facteurs organisationnels (congestion des développeurs, distribution de la
  connaissance), normalisés contre une base de codebases réelles.
- Tornhill est une **référence établie de la culture d'Olivier** (*Your Code as a Crime Scene*,
  *Software Design X-Rays*). Le citer place François dans sa culture, et vaut mieux qu'une idée
  personnelle non sourcée.
- **CodeScene a publié des benchmarks sur le refactoring agentique de legacy** : à lire avant
  l'entretien, l'article le plus directement utile du dossier.
  https://codescene.com/blog/making-legacy-code-ai-ready-benchmarks-on-agentic-refactoring

**Deux prudences** : produit commercial (MCP local donc compatible réseau maîtrisé, mais usage en
classifié = installation sur site + accord, à poser en question) ; chiffres de bénéfice annoncés par
l'éditeur, à citer comme les siens.

**L'intention de François derrière l'idée** : instruire les agents à comprendre ce qu'ils génèrent
pour les itérations suivantes. Un agent ne duplique pas parce qu'il code mal, il duplique parce
qu'il est amnésique. Le MCP devient une prothèse de mémoire structurelle : où sont les abstractions
existantes, quelles frontières ne pas franchir, ce que la dernière passe a dégradé. C'est la
connaissance tacite d'un développeur senior, rendue interrogeable, et ça touche les trois axes
d'Olivier à la fois (apprentissage, test, design).

**Comment le poser** : en question, jamais en solution. « Est-ce que vous avez tenté quelque chose
dans ce sens ? » Un coach craft qui entend proposer un outil avant l'écoute du contexte entendra
qu'on lui inflige de l'aide.

## Récits validés par François le 10-11/08 (formulations à dire telles quelles)

### 🌟 Le radioaltimètre analogique passé en numérique (LA meilleure anecdote du dossier)

Rôle : **tech lead software faisant fonction** sur le projet.

> On a fait ce qu'il faut faire : des tests de caractérisation pour reproduire le comportement
> existant, y compris ses bizarreries, parce qu'on ne savait pas lesquelles étaient des défauts et
> lesquelles étaient des fonctionnalités. On avait raison sur la méthode, et on est quand même
> tombés dans un piège. L'analogique lissait naturellement les relevés, par inertie physique. Le
> numérique remontait fidèlement la moindre irrégularité du sol. Techniquement il était plus juste,
> et le pilote était stupéfait : il voyait sauter une valeur qui pour lui avait toujours été stable.

**La leçon** : les tests de caractérisation figent ce que le système **fait**, pas ce que
l'utilisateur **attend**. En changeant de technologie on perd des **exigences implicites** jamais
écrites, parce qu'elles étaient des effets de bord de l'implémentation (ici, le lissage).

**Pourquoi elle est en or** : elle raconte la LIMITE des tests de caractérisation, pas seulement
leur usage ; elle est mémorable (un personnage, une surprise, une chute) ; et elle tombe pile sur
leur sujet, puisque François a déjà refait un capteur analogique en numérique quand eux veulent
refaire un radar. Un coach craft n'a probablement pas cette leçon en stock.

**Trois usages selon ce qu'Olivier creuse** : (1) refactoring, le filet de caractérisation doit être
complété par une validation d'usage avec le vrai utilisateur, tôt ; (2) spécification, les exigences
les plus dangereuses sont celles que personne n'a écrites parce qu'elles allaient de soi (argument
BDD dans son intention d'origine) ; (3) IA, un agent qui régénère du code reproduit la fonction et
perd les propriétés émergentes non spécifiées.

**Où la placer** : axe 3, ou sur la question du radar. Pas au début : c'est la cartouche la plus
mémorable, elle mérite un moment d'écoute réelle.

**⚠️ POINT OUVERT, demandé deux fois à François, toujours sans réponse** : comment ça s'est
terminé ? Lissage numérique réintroduit, spécification révisée, ou pilotes formés au nouveau
comportement ? La chute change la morale de l'histoire.

### BDD : les MOPS d'interopérabilité air-sol

> Je suis co-auteur des Minimum Operating Performance Specifications pour l'interopérabilité air-sol
> du système d'atterrissage. Le vrai travail était de faire écrire, par des acteurs qui ne parlaient
> pas le même langage, une définition vérifiable de ce que veut dire réussir. C'est exactement
> l'intention du BDD, sans l'outillage.

**Ce qui le rend supérieur à un exemple BDD classique** : une spécification d'interopérabilité est
un contrat entre organisations qui ne se font pas confiance, parfois concurrentes. Le BDD en équipe
fait s'accorder trois personnes du même bord.

**Pont de vocabulaire** : c'est la conversation des « trois amigos » (métier, dev, test), jouée
entre industriels et autorités. Critère commun : si on ne sait pas comment vérifier qu'on a réussi,
la phrase ne rentre pas dans le document.

**Preuve publique disponible** : sujet BBC News sur ce système, « How microwaves are helping planes
land » (cf. profil_linkedin.md). Une allusion suffit.

**Point de forme à vérifier** : le terme consacré dans le domaine est *Minimum Operational
Performance Standards*. Sans effet devant Olivier (craft, pas aéro), à ajuster si l'entretien
s'élargit à des gens de chez Thales.

### DDD : l'aveu tenu, sans se sous-vendre

> C'est le module dont je maîtrise le moins le vocabulaire canonique, autant le dire tout de suite.
> En revanche j'ai rencontré le problème qu'il adresse, deux fois. Quand j'ai rapatrié une activité
> de développement de Lisbonne à Paris, l'actif réel du transfert était le langage métier de
> l'équipe, pas le code : c'est ce que le DDD appelle le langage omniprésent, et personne ne l'avait
> écrit. Et sur un moteur de recherche documentaire fiscal, tout le travail consistait à réconcilier
> la question de l'usager avec le langage de l'administration : deux contextes qui nomment
> différemment la même réalité, et une traduction à construire entre eux plutôt qu'un vocabulaire
> unique à imposer.

**Dosage** : ne pas maîtriser le vocabulaire canonique et ne pas connaître le problème sont deux
choses différentes. La nuance protège.

**Trois notions suffisent si on creuse** : langage omniprésent, contexte borné, couche
anticorruption. Solides et peu nombreuses valent mieux que dix approximatives face à quelqu'un qui
enseigne le sujet.

### Architecture hexagonale : la couche model-agnostic du serving LLM

> Sur le serving LLM on-premise, j'ai posé une couche d'abstraction qui rend le modèle
> interchangeable sans toucher aux usages, avec un routage par criticité vers un modèle plus
> puissant sur les cas complexes. Dit dans le vocabulaire de l'hexagonale, le modèle est un
> adaptateur derrière un port secondaire, et le métier ignore qui répond. J'en ai fait sans en dire
> le nom.

**La question qui suivra, et il la posera** : « et vous testiez comment ? » Parce que l'intention
d'origine de Cockburn est la **testabilité**, pas l'interchangeabilité. La réponse :

> L'abstraction m'a donné deux régimes de test bien séparés. D'un côté le comportement du système,
> testable avec un double à la place du modèle, sans GPU et sans latence. De l'autre la qualité des
> réponses, qui demande le vrai modèle et passe par des pipelines d'évaluation en continu. Beaucoup
> d'équipes mélangent les deux et se retrouvent avec une suite lente qui ne teste rien de fiable.

**La réserve honnête à sortir soi-même** (dire où le motif peut se corrompre vaut mieux que de le
présenter sans faille) :

> Le point sur lequel je me surveille, c'est le routage par criticité. C'est une règle métier, donc
> sa place est dans le domaine. Si elle glisse dans l'adaptateur, on garde le schéma et on perd le
> bénéfice, ce qui est exactement le défaut que Cockburn signale lui-même.

## Le mode d'emploi d'Olivier (rapporté par Michel, 11/08)

### Son style
- **Questions directes et très simples**, puis il creuse **jusqu'où on comprend le sujet** (méthode socratique). Répondre à la hauteur de la question : une phrase, un exemple, puis se taire.
- **Personne n'a jamais touché ses limites à lui.** Conséquence stratégique : inutile d'essayer de tenir jusqu'au bout, il descendra toujours plus bas. **Ce qui est évalué, c'est le comportement au moment où on ne sait plus.** Le nommer, montrer la méthode pour aller chercher, puis retourner la question (« et vous, comment vous voyez ça ? »). Un coach adore quelqu'un qui apprend PENDANT l'entretien. Zéro bluff : face à quelqu'un d'aussi profond, ça se voit à la seconde.
- **Il privilégie une tête bien faite**, mais **il faut bien expliquer les démarches**.
- **L'entretien se jouera sur les NOMENCLATURES.** Employer les bons termes naturellement, au milieu d'un exemple, jamais en récitation d'ouverture.

### 🔑 Sa phrase de mise en défaut, récurrente
> « Pour qu'il y ait du design, il faut qu'il y ait du choix. S'il n'y a pas de choix, il n'y a pas de design. »

Sa question sera donc toujours, sous une forme ou une autre : **« et vous aviez envisagé quoi d'autre ? »** Parade systématique : n'énoncer aucune solution sans ses options écartées, le critère qui a tranché, et ce qui a été sacrifié. C'est la structure d'un ADR — et François en écrit (repo iTrust, ADR-001).

Alternatives préparées : couche d'abstraction LLM (vs appel direct à l'API ; critère : dépendance fournisseur et obsolescence des modèles ; prix : une indirection à maintenir) ; GADIRS en itératif (vs cycle en V ; critère : le délai ; prix : dette documentaire assumée) ; radioaltimètre (vs réimplémentation d'après la spec ; critère : on ignorait quelles bizarreries étaient des défauts ; prix : on a figé des comportements non voulus).

**Réponse à garder si on est poussé sur un point suivi par convention** : « Là je n'ai pas conçu, j'ai appliqué la convention, et c'était délibéré : l'enjeu ne méritait pas une décision. Savoir où on ne conçoit pas fait partie du design. »

### Ce qu'il cherche à voir
1. **Prendre une décision et savoir la défendre.**
2. **Comment accompagner une équipe vers une nouvelle architecture.**
3. **En quoi c'est bien, en quoi c'est mal** — le TDD par exemple. Test anti-zélote : il ne veut pas de fanatique. Connaître le débat du *test-induced design damage* (DHH) et la réponse d'Uncle Bob (*TDD Harms Architecture*) place immédiatement.

### Ses questions types, rapportées
- « Tu as une équipe, ils doivent changer d'architecture et ils ne la connaissent pas. Que fais-tu pour les accompagner ? »
- « Environnement Java, ils ont dû faire du Golang. Comment rendre les équipes autonomes le plus vite possible ? » (le vrai sujet : **désapprendre Java**, pas apprendre Go — risque d'écrire du Java en Go)
- **Mise en situation** : « il faut qu'on délivre cette itération, ordre de livrer, on sacrifie les tests. » (croisement des axes 2 et 3 ; ne jamais dire non, dire oui et ce qu'on ne garantit plus ; le premier levier est le PÉRIMÈTRE, pas la qualité ; tracer la dette avec une date)
- **fake / stub / mock / spy / dummy** à savoir distinguer (ligne de partage : vérification d'état contre vérification d'interaction).
- **Design patterns** : vocabulaire, pas catalogue. Ancrer dans son propre code (adaptateur, stratégie, chaîne de responsabilité, décorateur, façade) et savoir dire ceux qu'on évite (singleton = état global, hiérarchies profondes, fabriques posées avant d'avoir deux implémentations).
- **Polymorphisme** à réviser : sous-typage, paramétrique, ad hoc, structurel (Go). Le lien craft : remplacer une conditionnelle par du polymorphisme (catalogue Fowler), et c'est le mécanisme de l'inversion de dépendance — sans lui, pas d'hexagonale. Liskov comme critère de légitimité d'une hiérarchie. Et le choix : quand les cas sont stables et fermés, un branchement explicite se lit mieux.

### Sa conviction sur l'apprentissage
**Bloquer une demi-journée par semaine** pour des katas et du travail ensemble. Son analogie : former un dev, c'est comme un pompier qui se forme, sur le temps de travail.

**Le prolongement que François peut apporter (plus fort que le pompier)** : l'aéronautique a institutionnalisé l'entraînement hors production. Un pilote fait des heures de simulateur sur des pannes qu'il ne verra jamais, et c'est réglementaire — précisément parce que ce temps sauterait sinon à la première tension de planning. **Le vrai sujet n'est pas d'instaurer le créneau, c'est de le défendre quand le PO débarque** : le présenter comme de la réduction de risque, et si on le sacrifie, le tracer comme une dette datée.

### La nomenclature que François peut APPORTER à un formateur de vocabulaire
**Vérification et validation.** Vérification : avons-nous construit le produit conformément aux exigences ? Validation : avons-nous construit le bon produit ? Beaucoup de développeurs les confondent. Et c'est **exactement la morale du radioaltimètre : vérification parfaite, validation ratée.** Le meilleur coup possible de cet entretien.

## François a signé le Manifeste du Software Craftsmanship (dit le 2026-08-17)

Munition directe pour l'axe 1 (stratégie d'apprentissage) et pour la ligne « communauté de professionnels », face à un interlocuteur qui est coach craft professionnel et pour qui le forum SoCraTes compte.

**À dire, et à ne pas dire.** Devant un coach craft, annoncer une signature appelle mécaniquement la question suivante : « et concrètement, qu'est-ce que ça change dans votre pratique ? » Le manifeste ne se brandit donc pas comme un badge, il s'amène **collé à un choix vécu**. Exemple prêt : la ligne « pas seulement des logiciels opérationnels, mais aussi des logiciels bien conçus » se prouve avec la refonte hexagonale de mcp-gmail, où le service marchait déjà en production et où le chantier a été décidé quand même, parce que la duplication à l'octet près pour servir une deuxième boîte annonçait la suite.

**Attribution, à ne pas se tromper devant lui.** Le manifeste n'est pas l'œuvre du seul Robert C. Martin. Il sort d'un sommet de **décembre 2008 près de Chicago** (Libertyville, organisé par **Micah Martin**, 8th Light), a été **rédigé par Doug Bradbury** à partir du matériel du sommet, et publié en **mars 2009**. Robert C. Martin, Corey Haines et Ron Jeffries en sont des initiateurs et signataires. Dire « le manifeste d'Uncle Bob » devant un coach craft est le genre d'approximation qui se fait relever ; dire « le manifeste de 2009, issu du sommet de Chicago » ne coûte rien et se tient.

**Les quatre lignes** (formulation à revérifier mot pour mot sur manifesto.softwarecraftsmanship.org/#/fr-fr avant de la citer) : pas seulement des logiciels opérationnels, mais aussi des logiciels bien conçus ; pas seulement l'adaptation au changement, mais aussi l'ajout constant de valeur ; pas seulement les individus et leurs interactions, mais aussi une communauté de professionnels ; pas seulement la collaboration avec le client, mais aussi des partenariats productifs.

**Piste à vérifier avant d'en faire un argument** : François mentionne un MCP créé par Uncle Bob. La recherche du 17/08 ne le confirme pas. Ce qui existe publiquement, c'est un skill Claude **tiers** (« Uncle Bob Craft », mcpmarket) construit à partir de ses livres, pas un outil de lui. En revanche, une déclaration de lui circule et vaut le détour si elle se confirme : il ne lirait plus le code produit par des agents, remplaçant la revue par du **test de mutation**, la **complexité cyclomatique** et l'**analyse de dépendances**. Source secondaire seulement à ce stade (startupfortune, page inaccessible en lecture directe) : à confirmer sur cleancoder.com ou son compte public avant de la citer en entretien. Si elle tient, elle branche directement sur la section « juger un code généré : trois familles de métriques » plus haut, et sur l'angle craft à l'ère des agents.

## Positionnement assumé : « je ne suis pas craft, je veux un code IA maintenable » (François, 17/08)

Dit par François lui-même : il n'appartient pas au mouvement craftsmanship, son objectif est d'obtenir de l'IA un code propre et maintenable par les équipes. À dire avant qu'Olivier ne le découvre, parce que sa phrase de mise en défaut sert justement à débusquer le zélote qui récite.

**La formulation.**

> Je ne viens pas du mouvement craft. Je viens du logiciel critique, où la qualité n'était pas un choix d'équipe mais une exigence de certification : on ne discutait pas la couverture, on la prouvait. Aujourd'hui mon problème a changé de nature. Une partie du code est écrite par une machine, et je dois pouvoir dire si l'équipe pourra encore le maintenir dans deux ans. C'est là que vos outils deviennent les miens : sans design clair, sans tests qui disent quelque chose, sans mesure du couplage et de la complexité, je n'ai aucun moyen de juger ce que l'IA a produit.

Ce que ça fait : le craft cesse d'être une identité à revendiquer et devient l'instrument de mesure. Le code généré rend la discipline plus nécessaire, pas moins, et un coach craft entend cet argument.

**La dose.** Une fois, quand il ouvre sur l'apprentissage ou sur les tests. Pas de thèse centrale sur l'IA : la mission a été recadrée en pur software le 10/08 et François a acté que l'IA ne serait pas son quotidien.

**La mécanique est celle du récit DDD** déjà validé : nommer la limite, dire ce qu'on vient chercher, ne pas s'excuser. Même réflexe que son refus du 12/08 de répondre à une question formulée sur Go, langage qu'il ne pratique pas.

## Forums et communautés tech : point blanc assumé (François, 17/08)

François ne participe ni aux forums ni aux communautés tech. C'est un critère d'Olivier (SoCraTes explicitement), mais de deuxième rang : le critère bloquant reste la couverture de test à trois détentes. Ne rien fabriquer, la relance suivante demanderait lequel, quand, et ce qu'il y a pris.

**La réponse.**

> Non, je ne fréquente ni les forums ni les communautés. Ma confrontation aux autres pratiques passe ailleurs. Je forme et j'accompagne des équipes qui n'ont jamais le même contexte ni les mêmes contraintes que la précédente, et j'apprends en construisant, sur des sujets choisis pour combler un manque précis. Ces dernières semaines, c'est Kubernetes, le durcissement de cluster et la chaîne CI, montés pour de vrai sur ma propre infra, pas lus. Ce qui me manque, c'est le miroir des pairs. C'est une des choses que je viens chercher ici.

Pourquoi elle tient : les labs sont réels, datés et validés sur preuves (`formations/outils-factory/progression.md`) ; elle montre une pratique d'apprentissage délibérée à quelqu'un dont le métier est la stratégie d'apprentissage des équipes ; et elle fait du manque une raison de venir.

**À ne pas faire** : promettre d'aller à SoCraTes pour lui plaire. La question reviendra dans six mois. Si l'envie est réelle, c'est un sujet d'après-embauche.

## GADIRS / A400M : le cadre méthodologique arbitré (dicté par François le 17/08, après le point Michel)

Récit servi à Michel Kettenhoven et validé par lui. C'est la meilleure démonstration d'arbitrage du dossier, parce qu'il contient une décision coûteuse, assumée, et un dispositif qui la rend tenable.

**Le contexte.** Programme GADIRS pour l'A400M. Il a fallu modifier le cadre méthodologique pour tenir ensemble la qualité et les délais : introduire de l'agilité dans du développement critique, ce qui n'est pas le régime naturel de ce type de programme.

**Le dispositif.** Création de standards, enrichis par les débriefs d'équipe, et vérifiés au plus tard lors des phases de revue de conception. Les standards ne descendent pas d'en haut, ils remontent de la pratique, et la revue est le point de contrôle, pas le point de départ.

**La question qui a forcé la décision.** Que fait-on du code maquette développé à partir de la spécification de haut niveau ? Réponse : inutilisable en l'état, impossible à réutiliser.

**L'arbitrage.** Trancher pour une phase de redesign, après la revue intermédiaire, en sachant qu'elle générerait de la **dette documentaire au niveau de la conception**. La dette est choisie, nommée, et située : sur la documentation de conception, pas sur le code ni sur la preuve.

**Ce qui rend l'arbitrage tenable.** Un gros focus sur les interfaces entre fonctions, avec un outil de **génération des interfaces avec les fournisseurs, centralisé**, qui permet d'anticiper les problèmes de version entre composants logiciels. Autrement dit : on accepte de la dette là où elle se rattrape, et on met l'effort là où une erreur coûte le plus, à l'intégration.

**Pourquoi ce récit est le bon face à Olivier.** Il répond d'avance à sa phrase de mise en défaut : il y avait un choix, il a été tranché sur des critères, et le prix est nommé. Il montre aussi qu'un cadre méthodologique se modifie quand le programme l'exige, ce qui est exactement ce qu'on attend d'un lead qui doit tenir entre un coach craft et un PO qui réclame la release.

**Tranché par François le 17/08** : le programme s'écrit **GADIRS**, pour **GNSS Air Data Inertial Reference System**, sur l'**A400M**. Il l'a mené **de 2009 à 2012**, en arrivant chez Safran, au poste de **responsable métier logiciel critique**. L'ancienne mention « GADIRU » du dossier est erronée. Repère de date utile : la livraison du premier appareil de série à l'Armée de l'air est du 30 septembre 2013, donc postérieure à sa période.

## Notes techniques pour Olivier, dictées par François le 2026-08-17 (relecture du dossier de compétences)

### Le fil directeur, en trois temps

Formulation validée, à servir dès qu'on parle du code généré :

> J'ai commencé par générer du code sous contrainte de preuve : SCADE et Simulink sur le GADIRS, où le modèle produit le code et où la qualification porte sur la chaîne de génération autant que sur le résultat. Puis j'ai passé deux ans avec des générateurs sans contrainte, les modèles de langage, qui produisent vite et sans rien garantir. Ce que j'installe aujourd'hui, l'hexagonale en amont et le TDD ensuite, c'est le retour de la contrainte, par une autre porte.

**Vocabulaire à éviter** : « retour vers le craft ». François n'y était pas avant. Ce qui revient, c'est la contrainte de preuve, connue par la certification et formalisée autrement par le craft.

### Model based design sur le GADIRS

Certaines fonctions applicatives étaient générées depuis des modèles **SCADE** et **Simulink**. C'est la racine du fil ci-dessus : la question « comment faire confiance à du code que je n'ai pas écrit » est traitée par François depuis 2009, avec des outils qualifiés pour ça, quinze ans avant que l'IA la pose à tout le monde.

### Bubble, 2023 (hors dossier, matière orale seulement)

Application de vente de paniers maraîchers en livraison, développée sur **Bubble.io** en 2023. Décision de François le 17/08 : **ne pas l'afficher dans le dossier de compétences** (no-code, contre-productif sur un poste de tech lead software). Sert à l'oral, comme maillon du fil : un modèle visuel qui produit l'application, la version grand public du model based design. Attention, l'application est liée au dossier One Farm To Go, donc au litige en cours : parler de l'application, jamais du litige.

### Le SaaS de prospection : le code est généré

Le front Next.js et le back ont été produits en IA générative. **Rien de tout ça n'est écrit dans le dossier** (un dossier de compétences ne dit pas comment le code a été tapé), mais François l'annonce lui-même à l'oral dès que la slide arrive, sans attendre la question : celui qui le dit garde la main, celui qui le laisse deviner la perd. **Ne pas parler d'autofinancement** (décision du 17/08) : c'est un résultat d'entrepreneur, hors sujet pour un coach craft.

Question qui suivra, à préparer : est-ce que ce code est maintenable, et comment tu le sais. C'est là que l'absence de TDD se voit le plus, et c'est ce qui justifie que ce soit le chantier suivant.

### Pourquoi Node.js et Express (note demandée par François)

**Poser la distinction d'entrée** : JavaScript est le langage, Node.js l'environnement d'exécution, Express le framework web. Trois objets différents, et le dire évite la confusion la plus courante sur ce terrain.

**Le choix.** Le front est en Next.js et TypeScript. Node.js côté serveur donne un seul langage sur les deux moitiés, des types partagés entre client et serveur, et aucune rupture de contexte. La charge du produit est dominée par des attentes réseau (API de prospection, paiement, modèles de langage), pas par du calcul : le modèle non bloquant de Node est fait pour ça.

**La limite, assumée.** Node exécute le JavaScript sur un seul fil : tout travail gourmand en processeur y bloque le reste. D'où les files de tâches et les workers séparés, qui sortent le travail lourd du fil principal. Et le typage vient de TypeScript, à la compilation, pas du runtime.

**L'alternative écartée.** Python avec FastAPI, que François pratique par ailleurs. Critère qui a tranché : le front étant déjà en TypeScript, deux langages auraient coûté deux écosystèmes, deux jeux de modèles et deux chaînes d'outils, pour une application développée par une seule personne.

### Plateforme : nginx et Traefik ne se remplacent pas

Ils sont en série sur le VPS : nginx sur 443 avec les certificats, puis le NodePort 30080 de Traefik, puis l'Ingress, puis le Service. servicelb a été désactivé à l'installation de k3s précisément pour que nginx garde 80 et 443. nginx sert par ailleurs tous les vhosts hors cluster. Savoir où chacun se place est ce qui distingue celui qui a monté la chaîne de celui qui l'a lue.

### Kubernetes durci : la nuance à tenir à l'oral

La mention du dossier vient du **lab du 10 août 2026**, documenté sur preuves dans `projets/formation-outils-factory/` : ServiceAccounts dédiés sans jeton monté, NetworkPolicies en refus par défaut avec trois flux et un pod intrus effectivement bloqué, Pod Security Standards en restricted avec refus d'admission observé puis mise en conformité, sondes et preStop après un trou de service au rollout (mesuré ensuite à 127 requêtes et zéro échec). C'est réel, daté et vérifiable, **mais c'est son infrastructure et cela date de trois semaines** : le dire, sinon un client entend « a durci des clusters en production ».

### Les publics accompagnés ne sont pas des développeurs

Dentistes, directions informatiques de groupes (Groupe MP), agences, industrie. Aucune équipe de développement produit. La slide de formation a donc été **supprimée** du dossier et la mention descendue en une ligne de compétences, avec la formulation exacte : « formation à l'IA générative auprès de professionnels et de directions informatiques (santé, immobilier, industrie) ». Jamais « équipes techniques », qui fait entendre des ingénieurs.

Formule pour l'oral, si Olivier creuse le « j'accompagne des équipes sur leurs pratiques de dev » du mail du 07/08 à Aurore : **« je forme des publics techniques et métier à l'IA générative ; les équipes de développement que j'ai encadrées, c'était chez Thales et Safran. »**

### MMR : la certification, et la meilleure preuve d'arbitrage du dossier

**MMR** = Multi-Mode Receiver, le récepteur multimode d'aide à l'atterrissage. François en a eu la charge au niveau **logiciel** (1999-2005) puis au niveau **produit** (2005-2007). Certification **DO-178B, niveau DAL A** (le plus critique). Le **dossier et les déviations ont été défendus devant l'EASA à Cologne**.

Ce qu'il en retient comme fait saillant : la **renormalisation de l'interopérabilité air-sol et son impact sur le développement logiciel**. Une norme externe change en cours de développement, sur un produit au niveau de criticité maximal, et il faut mesurer ce que ça déplace dans du logiciel déjà écrit et déjà prouvé. C'est de l'analyse d'impact sous contrainte de preuve, et ça recoupe le récit sur la co-rédaction des MOPS validé le 10/08.

**Pourquoi la déviation est l'argument décisif face à Olivier** : une déviation est un écart au référentiel qu'on assume et qu'on va justifier devant une autorité qui peut refuser. Sa phrase de mise en défaut est « pour qu'il y ait du design il faut qu'il y ait du choix ». François a fait exactement cela, avec l'EASA en face. Personne ne peut lui répondre qu'il n'a jamais eu à défendre un arbitrage.

### Jalons programme sur le GADIRS

La **tenue des jalons programme** était sous sa responsabilité. C'est ce qui rend l'arbitrage crédible : il ne conseillait pas sur la méthode, il portait le calendrier et décidait quand même où allait la rigueur. Parallèle direct avec le poste, où la pression vient du produit et de la release, et où Olivier cherche quelqu'un qui fasse tampon avec lui.

### La ligne « CI/CD » de la trame Devoteam, et ce qu'elle porte vraiment (17/08)

La trame du CV Analyzer impose cinq rubriques dans l'encadré technique de chaque slide, dont une nommée « CI/CD ». Relecture de François : sept réalisations affichaient ce label, aucune ne parlait d'intégration continue (MLOps, évaluation, vérification DO-178B...). Devant un coach craft, un label faux se voit. Correctif appliqué : la rubrique s'appelle **« Vérification »** partout où il n'y a pas de chaîne CI, et dit ce qui a réellement prouvé que ça marchait. Elle reste **« CI/CD » sur le seul SaaS**, avec ce qui existe dans le dépôt :

- **GitHub Actions déclenché sur pull request** : construction sur deux versions de Node, lint, contrôle de types, tests avec couverture, validation des messages de commit (commitlint).
- **Pre-commit** (husky et lint-staged) : lint et typage rejoués avant chaque commit.
- **Publication** par semantic-release.
- **Déploiement scripté** : construction locale, archive, redémarrage pm2, rechargement nginx. Scripté et **manuel**, donc pas de « déploiement continu » à revendiquer, et ne pas le dire à l'oral non plus.

Une partie de cet outillage vient du squelette SaaS de départ. Ce qui est à François : il tourne, sur son code, avec ses tests. S'il est interrogé dessus, le dire dans cet ordre.

## Profil de Cédric HARTLAND (sources publiques, 20/08 au soir)

**L'orthographe est « Hartland », avec un H.** François l'a rapporté « Artland » : sous cette forme, ni le web
ni LinkedIn ne renvoient quoi que ce soit. Retrouvé par recherche LinkedIn sur les variantes.
Profil : `linkedin.com/in/hartland`. Localisation Issy-les-Moulineaux, comme le site CortAIx. Relation au 2e
degré de François, une relation partagée.

### Ce qu'il est

- **Head of Discipline & Software Lead at CortAIx Factory (Thales), depuis juin 2026.** Avant cela, **Head of
  Discipline - Software engineering chez Thales depuis septembre 2022**. Il est donc dans la maison depuis
  quatre ans, et il tient la discipline logicielle, pas une ligne de produit.
- Description qu'il donne lui-même de son poste actuel : approfondir le leadership d'ingénierie dans la
  pratique, aider les équipes à livrer, et **conduire l'adoption de façons de travailler centrées sur les
  agents IA**.
- **Docteur en informatique et IA (Paris-Sud, 2005-2009)** : apprentissage pour le contrôle robotique
  autonome, réseaux de neurones à mémoire, reservoir computing, stratégies évolutionnaires. Publications et
  conférences au Canada, en Chine, en Italie. Ce n'est pas un manager qui a découvert l'IA en 2023.
- **Enseignant de Software Craftsmanship à l'EPITA depuis octobre 2022** (filière apprentissage), toujours en
  cours. Et avant Thales : **TDD Technical Leader puis Scrum Master chez CAST** (2010-2017), Head of
  Engineering chez FuturMaster (migration monolithe vers microservices), Engineering Manager chez Talentsoft
  puis PlayPlay.
- En parallèle depuis mars 2026, **CEO de Noosia**, un SaaS de développement de compétences inspiré des
  mécaniques de jeu free-to-play, avec des agents IA.
- Compétences qu'il affiche lui-même sur ses deux postes actuels : **Claude Skills, GitHub Copilot, Anthropic
  Claude, AI Agents**, software craftsmanship. Il pratique les mêmes outils que François au quotidien.
- Certifications LinkedIn Learning orientées recrutement et management de managers (Hiring Your Team,
  Onboarding New Hires, Managing New Managers, Delegating Tasks, 360-Degree Feedback).
- Anglais professionnel courant, chinois élémentaire, français natif.
- Une recommandation reçue de Frédéric Canonne, qu'il a managé 2 ans et demi : « pour la 1re fois de ma
  carrière, j'ai eu un manager qui était également un coach ». Même registre qu'Olivier Albiez.

### Son blog, Flow & Skills (depuis septembre 2025)

`https://flow-and-skills.vercel.app/`, devise « Grow Potentials, drive Performance ». Douze articles connus,
et la ligne est nette. À lire avant lundi, au moins les trois premiers :

- **« The AI Amplifier: Why It Multiplies Your Team's Strengths and Its Debt Alike »** (07/06/2026). Sa phrase :
  **« AI is a multiplier, and a multiplier has a sign. »** L'IA amplifie ce qui est déjà là, bonnes pratiques
  comme dette, selon les fondations existantes.
- « Reading the Radar: How AI Became an Engineering Discipline in Twelve Months » (23/02/2026).
- « The Full Circle: 20 Years Ago I Studied AI » (19/02/2026).
- « Why Technical Debt is Really Collaboration Debt » (02/11/2025), « Code as Shared Space » (23/11/2025),
  « Knowledge Silos as Organizational Debt » (01/12/2025), « Discovering InnerSource » (15/12/2025).
  Fil conducteur : la qualité de code n'est pas du perfectionnisme, c'est une condition de la collaboration.
- « The Four Pillars of Software Craftsmanship » (16/11/2025), « The 1968 Software Crisis Never Ended »
  (09/11/2025).

### Ce que ce profil change pour l'entretien

- **L'hypothèse « patron métier hors du registre craft » est fausse, et je l'avais écrite hier soir.** Cédric
  Hartland enseigne le craftsmanship, a été référent TDD, et écrit sur les quatre piliers du craft. François
  aura donc **deux hommes du craft en face**, pas un coach et un manager de production. Toute la matière des
  11 sujets de Michel garde sa valeur, et le mock contre le stub peut très bien tomber.
- **L'IA n'est pas un à-côté du poste, c'est le sujet de celui qui pilote la discipline.** Le dossier notait
  jusqu'ici, d'après Olivier, que l'IA appliquée à l'outillage était un sujet en cours sans aide, et François
  avait acté que l'IA ne serait pas son quotidien. Ce n'est pas contradictoire mais ce n'est plus le même
  poids : le Head of Discipline conduit l'adoption des façons de travailler centrées agents. La question
  « qu'est-ce que tu fais concrètement avec des agents dans ton travail de développement » est probable, et
  François a une réponse que peu de candidats ont.
- **Le pont le plus solide est sa propre thèse : l'IA amplifie ce qui est déjà là.** C'est exactement la
  position que François tient depuis le début (obtenir de l'IA un code propre et maintenable par les
  équipes, pas de la vitesse brute). Elle se raconte avec le copilote iTrust et avec les tests de
  caractérisation : sans filet, l'agent amplifie la dette.
- **Ne pas réciter son blog.** Le citer une fois, sur le fond, comme un point d'accord vérifié, et enchaîner
  sur du vécu. Face à quelqu'un qui enseigne le craft, la posture déjà retenue vaut double : François
  n'appartient pas au mouvement craftsmanship, il en prend ce qui rend le code des équipes maintenable.

## La spirale d'apprentissage de Hartland, et la question du transfert vers le vrai code (20/08)

Lue dans son article « Why I'm Building Noosia » (`flow-and-skills.vercel.app/posts/why-im-building-noosia`),
le 08/03/2026, celui qui annonce sa société Noosia.

### Le schéma

Titre exact de la figure : « The Learning Spiral: four stations from Discovery to Mastery, with THE GAP
where most people give up ». Quatre stations, parcourues en spirale ascendante et non en cercle :

1. **Discovery** : on démarre enthousiaste, l'ignorance donne une sensation de liberté.
2. **The Valley / Frustration**, marquée THE GAP : « Most people stop here. They conclude the skill isn't
   for them. » C'est le point d'abandon, et c'est la cible explicite de son produit.
3. **Conscious Competence** : « You can do it, but it takes focus. Every step is deliberate. »
4. **Mastery** : « The skill becomes part of you: second nature. »

La dimension spirale : à chaque changement de contexte on rentre à nouveau dans le cycle, un cran plus haut.
La gamification de Noosia vise la vallée, pas le contenu : « make the effort feel like progress, celebrate
the small wins that keep you going when the valley feels deep ».

### D'où il le tire, dit par lui-même

**Il cite ses sources en note de bas de page**, ce qui est en soi une information sur le personnage :
les quatre stations viennent des **Four Stages of Competence de Noel Burch** (années 1970), la dimension
spirale du **Spiral Curriculum de Jerome Bruner** (1960) et du **Shu Ha Ri** japonais, le parallèle
technologique du **Hype Cycle de Gartner**. Et il conclut : « **The synthesis is my own.** » Il ne
revendique donc que l'assemblage, ce qui est exact et honnête.

Conséquences pour l'oral :
- Ne jamais parler de « votre modèle » comme s'il l'avait inventé : il a écrit le contraire.
- Le registre qui lui parle est celui des sources nommées. Devant lui, attribuer ce qu'on emprunte.
- **Absent de sa liste : Dreyfus** (les cinq stades, novice à expert, 1980), qui est pourtant le modèle
  le plus utilisé dans le monde craft (repris par Andy Hunt dans « Pragmatic Thinking and Learning »).
  C'est une contribution possible à la conversation, jamais une correction : la différence utile est que
  Dreyfus décrit ce qui change dans la perception du praticien (le novice suit des règles, l'expert lit
  la situation), là où Burch décrit ce que le praticien sait de son propre niveau.

### Le lien direct avec les dojos et les katas

Sa vallée et le dojo décrivent le même moment. Un dojo se définit comme un endroit où se tromper ne coûte
rien : c'est un dispositif de traversée de la vallée. Et la règle « jamais d'évaluation dans un dojo » se
justifie par son schéma à lui, puisque la vallée est le moment où quelqu'un est objectivement au plus bas
de sa courbe. L'évaluer là revient à le pousser dehors.

Le trou de son modèle est aussi le trou connu des katas, et c'est le même : le passage du problème jouet
au problème réel, ce qu'il appelle l'écart entre « I heard about this » et « I can actually do this ».
Il l'écrit comme sa question de vingt ans. **C'est donc la question sur laquelle arriver avec une réponse
construite, et pas une liste de katas.**

### La réponse à préparer : comment faire redescendre l'entraînement dans le vrai code

Le principe qui tient tout : **plus le support d'entraînement est réel, meilleur est le transfert et plus
faible est la sécurité.** On ne maximise pas les deux, on choisit où on met le curseur, et on le déplace
avec le temps. Un groupe qui débute a besoin de sécurité, donc de katas classiques ; un groupe installé
supporte son propre code, qui transfère sans effort. Le signe qu'il est temps de bouger le curseur :
quelqu'un propose spontanément son propre code pour la séance suivante.

Quatre dispositifs concrets, du plus fort au plus léger :

1. **Le kata maison.** Prendre la classe du dépôt de l'équipe qui a fait mal cette semaine, la réduire à
   un extrait autonome qui tourne sans base ni réseau, et la jouer en randori sur une branche jetable.
   Le transfert n'est plus à faire, le code est le leur, et il garde les noms du domaine, ce qu'un kata
   jouet n'a jamais. C'est aussi le moment où l'on découvre ce qui empêche vraiment de tester chez eux.
2. **Le billet de retour.** Le code du kata est jeté, donc la séance ne peut pas finir sur du code. Elle
   finit sur une phrase écrite qui répond à « où retrouve-t-on ce cas chez nous », et cette phrase devient
   un vrai ticket au backlog, avec un nom dessus. Sans ce billet, il ne reste rien le lendemain.
3. **Le point de revue temporaire.** Le geste travaillé entre dans la grille de revue de code pour un mois,
   avec une date de sortie annoncée. Exemple : « pas de double de test sur du code que nous possédons ».
   La pratique passe ainsi du dojo au flux normal de l'équipe, sans créer une règle éternelle de plus.
4. **Le pair de suivi.** Dans la semaine, le même binôme rejoue le geste sur du vrai code, une heure. Le
   dojo entraîne le geste, le pair le pose en production.

Comment savoir que ça a pris, sans inventer d'indicateur : **une pratique apparaît en revue de code sans
que personne ne l'ait demandée**, et quelqu'un d'autre que l'animateur propose le kata suivant. Ce sont
les deux seuls signaux honnêtes ; tout le reste est de la mesure de façade.

**Ancrage personnel de François, à utiliser** : en DO-178B DAL A, la revue n'est pas une bonne pratique,
c'est un dispositif obligatoire et documenté. C'est donc chez Thales le vecteur le plus naturel pour
faire redescendre une pratique, parce que le rituel existe déjà et qu'il est tracé.

## Le Manifeste du Software Craftsmanship (texte intégral)

Écrit à Libertyville (Illinois) en décembre 2008, publié en mars 2009, plus de 30 000 signataires.
Site officiel : `manifesto.softwarecraftsmanship.org`. Olivier Albiez en est signataire (relevé le 10/08),
et Cédric Hartland enseigne cette matière à l'EPITA. Le texte se copie librement, mais **uniquement en
entier** : c'est la seule condition posée par ses auteurs, donc il est reproduit tel quel ici.

### Version originale

> As aspiring Software Craftsmen we are raising the bar of professional software development by practicing
> it and helping others learn the craft. Through this work we have come to value:
>
> - Not only working software, but also **well-crafted software**
> - Not only responding to change, but also **steadily adding value**
> - Not only individuals and interactions, but also **a community of professionals**
> - Not only customer collaboration, but also **productive partnerships**
>
> That is, in pursuit of the items on the left we have found the items on the right to be indispensable.

### Traduction française

> En tant qu'aspirants Artisans du Logiciel, nous relevons le niveau du développement logiciel
> professionnel en le pratiquant et en aidant les autres à apprendre le métier. Ce travail nous a amenés
> à valoriser :
>
> - Non seulement des logiciels opérationnels, mais aussi **des logiciels bien conçus**
> - Non seulement l'adaptation aux changements, mais aussi **l'ajout constant de valeur**
> - Non seulement les individus et leurs interactions, mais aussi **une communauté de professionnels**
> - Non seulement la collaboration avec les clients, mais aussi **des partenariats productifs**
>
> C'est-à-dire qu'en recherchant les éléments de gauche, nous avons trouvé les éléments de droite
> indispensables.

### Ce qu'il faut en retenir pour l'oral

- **La forme est le fond.** Le manifeste Agile de 2001 oppose (« plutôt que »). Celui du craft **ajoute**
  (« non seulement, mais aussi »). Il ne corrige pas l'agilité, il la prolonge en refusant qu'elle serve
  d'excuse à livrer du code sale. C'est le seul point de structure à connaître, et il suffit à montrer
  qu'on a lu le texte plutôt qu'une liste de pratiques.
- **Le manifeste ne contient ni TDD, ni pair programming, ni SOLID.** Ces pratiques sont des moyens que la
  communauté s'est donnés, pas le texte lui-même. Confondre les deux est le marqueur de celui qui récite.
- **La troisième ligne est celle qui coûte à François** : la communauté de professionnels. Il ne fréquente
  ni forums ni communautés tech, c'est un critère explicite d'Olivier (SoCraTes). Le dire simplement,
  sans rien fabriquer, et enchaîner sur ce qu'il fait à la place : transmission en interne, formation,
  encadrement d'équipes chez Thales et Safran.
- **La quatrième ligne est celle qui le sert le mieux** : partenariats productifs plutôt que simple
  collaboration client. C'est exactement la posture d'un lead qui fait tampon entre un PO qui réclame la
  release et une équipe sous pression, et c'est le besoin nommé par Olivier le 11/08.
- **La position de François reste celle déjà arrêtée** : il n'appartient pas au mouvement craftsmanship,
  son objectif est d'obtenir de l'IA un code propre et maintenable par les équipes. Connaître le texte
  sert à parler la même langue, pas à se réclamer d'une appartenance. Face à un signataire et à un
  enseignant du sujet, la revendication serait immédiatement testée.

## La revue de code comme dispositif d'apprentissage : les preuves Google (20/08)

Matière retenue par François le 2026-08-20, à sortir si on lui demande **comment il fait monter en
compétences une squad**. C'est l'axe 1 d'Olivier, et c'est aussi le terrain de Hartland, qui écrit que
la dette technique est une dette de collaboration et que le code est un espace partagé.

### La réponse en une phrase

Je ne fais pas monter une équipe par du catalogue de formation. Je fais de la **revue de code** le lieu
de l'apprentissage, parce que c'est le seul rituel qui existe déjà tous les jours et que personne n'a
besoin d'y être convoqué.

### Le précédent qui donne du poids : la readability de Google

- **Origine artisanale, à raconter comme telle** : dans les débuts de Google, Craig Silverstein, employé
  numéro trois, s'asseyait avec chaque nouvel arrivant pour relire ligne à ligne son premier commit
  important. Le dispositif industriel d'aujourd'hui est la mise à l'échelle de ce geste, pas une
  invention de direction des ressources humaines.
- **Aujourd'hui** : environ **20 % des ingénieurs** participent au processus, et **1 à 2 %** seulement
  sont habilités à accorder la certification pour un langage. C'est un mentorat à l'échelle de
  l'entreprise, adossé à la revue, qui diffuse les idiomes, la conception d'interface, la documentation
  et la couverture de test.
- **L'argument massue, parce qu'il est mesuré et non déclaré** : les modifications proposées par un
  ingénieur certifié demandent **statistiquement moins de temps de revue**. C'est un des très rares
  dispositifs d'apprentissage en entreprise dont l'effet soit chiffré autrement que par un communiqué.
- Autour, le même écosystème : permanences hebdomadaires d'experts, système interne de questions et
  réponses, listes de diffusion par sujet, raccourcis d'adresses mémorisables pour retrouver un
  document, et **analyseurs statiques qui automatisent les règles au lieu de les répéter en revue**.
  Ce dernier point compte : une règle qu'un outil peut vérifier ne doit plus occuper un humain.

### Le programme g2g, et le point de bascule qui décide de tout

Le programme **g2g** (Googler to Googler) repose sur plus de **7 000 volontaires** qui enseignent,
encadrent en tête-à-tête ou conçoivent des supports. Il couvrirait près de **80 % de la formation
interne** de l'entreprise.

**Ce qui le fait tenir n'est pas l'enthousiasme, c'est la contrepartie** : chez Google, enseigner compte
dans les attentes de progression de carrière aux niveaux seniors, et il existe des primes entre pairs.
Sans cette contrepartie, un réseau de ce type repose sur du bénévolat pur et s'éteint à la première
période chargée. C'est le levier organisationnel qui rend possible le levier humain, et c'est le seul
point de la démonstration qu'un responsable peut décider seul.

**À dire tel quel si on demande ce qu'un tech lead peut faire concrètement** : décompter le temps
d'accompagnement du plan de charge, et le faire apparaître dans l'évaluation. Tant que transmettre
coûte à celui qui transmet, aucun dispositif ne survit à un trimestre tendu.

### Ce que ça donne dans une squad de huit, qui n'est pas Google

Trois transpositions, à énoncer sans jamais présenter Google comme un modèle à copier (l'échelle n'a
rien à voir, et le dire soi-même désamorce l'objection) :

1. **Un référent hors ligne hiérarchique pour le nouvel arrivant.** Chez Google, le mentor du nouveau
   n'est ni son manager, ni son référent technique, ni un membre de son équipe. La séparation est le
   dispositif : elle crée un endroit où poser une question bête sans que la réponse compte dans une
   évaluation.
2. **La revue comme lieu formatif, avec un point daté.** Un geste travaillé entre dans la grille de
   revue pour un mois, avec une date de sortie annoncée. C'est le dispositif 3 du plan de descente des
   katas plus haut dans ce document, et Google en est la version industrielle.
3. **La rotation de celui qui relit.** Ce qui casse le silo n'est pas la règle écrite, c'est le fait que
   deux personnes différentes lisent le même code dans le mois.

### Les raccords à tenir à l'oral

- **Avec la vallée de Hartland** : c'est exactement le moment où la revue doit être formative et non
  évaluative. Quelqu'un dans la vallée est objectivement au plus bas de sa courbe ; le noter là revient
  à le pousser dehors. Même justification que la règle « jamais d'évaluation dans un dojo ».
- **Avec ses articles** : « Knowledge Silos as Organizational Debt » et « Code as Shared Space ». La
  revue est le lieu où le silo se casse, ou bien celui où il se documente. Point d'accord vérifiable,
  à citer une fois et à quitter aussitôt pour du vécu.
- **Ancrage personnel, le plus fort du dossier** : en DO-178B DAL A, la revue n'est pas une bonne
  pratique, c'est un dispositif obligatoire et tracé. François a donc déjà tenu la revue comme
  discipline contractuelle, et pas comme un rituel d'équipe qu'on abandonne quand le planning serre.
  Chez Thales, c'est le vecteur le plus naturel pour faire redescendre une pratique.

### Les précautions

- **Ne pas donner ces chiffres comme un audit externe.** Ils viennent de sources Google : le chapitre
  « Knowledge Sharing » de *Software Engineering at Google*, le site re:Work, et l'essai « Readability:
  Google's Temple to Engineering Excellence » de Modern Descartes. Le seul élément de nature différente
  est l'effet mesuré sur le temps de revue, qui est une mesure interne publiée.
- **Ne pas enchaîner les trois chiffres à la suite.** Un seul suffit à l'oral, et c'est celui du temps de
  revue, parce qu'il porte sur un effet et pas sur un volume.

## Le blog de Hartland lu pour de vrai : six articles, et ce qu'ils ouvrent (21/08)

`https://flow-and-skills.vercel.app/`, devise « Grow Potentials, drive Performance », douze articles
en anglais. Six lus intégralement le 2026-08-21 : les trois derniers publiés, plus les deux qui
touchent directement à la revue de code et celui sur les quatre piliers du craft.

**Règle de conversation, rappelée** : le citer une fois, sur le fond, comme un accord vérifié, puis
enchaîner sur du vécu. Réciter son blog devant lui serait le pire usage possible de cette lecture.

### 1. « The AI Amplifier » (07/06/2026), son article le plus récent et le plus engageant

Sa thèse, à connaître mot pour mot parce qu'il la répète : **« AI does not add a capability to your
team. It multiplies the one you already have »**, et **« a multiplier has a sign »**. Il l'adosse
explicitement à l'effet Matthieu : l'IA amplifie les fondations existantes, bonnes pratiques comme
dette.

Quatre axes d'amplification qu'il détaille : vitesse contre capacité de revue, contexte contre
hallucination, tests contre régressions, et expérience (l'avantage est inégal, il penche vers les
seniors). Deux formules à retenir : le piège est de confondre **« generating code with building
software »**, et la documentation n'est plus un « overhead » mais un **« substrate »** que l'agent
consulte.

Sa conclusion : les équipes qui gagnent font **« the boring, foundational work first »**.

**Chiffres qu'il avance** (six réponses sécurisées sur dix avec un prompt naïf contre dix sur dix
avec discipline, 70 % de régressions en moins avec du TDD par agents, temps jusqu'à la pull request
divisé par deux mais attente en revue multipliée par 4,6, seniors cinq fois plus productifs que les
juniors, vulnérabilités open source en hausse de plus de 100 % sur un an). **Ne pas les reprendre à
son compte** : je n'ai pas vérifié leurs sources. En revanche, le « 4,6 fois plus long en revue » est
le chiffre qui sert le mieux la conversation, parce qu'il dit que le goulot s'est déplacé vers la
revue, ce qui est exactement le terrain de François.

**L'ouverture, et c'est la meilleure du dossier** : sa thèse et celle de François sont la même, et
François l'a vécue avant de la lire. Le copilote iTrust et les tests de caractérisation le montrent :
sans filet, l'agent amplifie la dette. Dire l'accord en une phrase, puis raconter.

### 2. « Reading the Radar » (23/02/2026)

Lecture des trois derniers volumes du **ThoughtWorks Technology Radar** (octobre 2024, avril 2025,
novembre 2025). Ce qu'il en retient est un rythme en trois temps, qu'il rapproche du cloud, du DevOps
et des microservices : **« Explosion. Structuring. Consolidation. »** Le volume 31 signalait les
« coding assistance antipatterns » (sur-dépendance au code généré, érosion de la compréhension du
développeur), le 32 marque le passage de « try everything » à « engineer it properly », le 33
consolide autour du **context engineering** et de l'adoption du protocole MCP d'Anthropic.

Détail qui dit qui il est : il précise pourquoi le radar vaut quelque chose, **« ThoughtWorks doesn't
talk to vendors »**. Il juge une source avant de s'en servir.

**Sa conclusion, qui est une question déguisée pour un candidat** : « you're choosing which practices
to adopt, which protocols to invest in, which antipatterns to avoid. These choices compound. »
Attendre une question du type « qu'est-ce que tu as choisi d'adopter, et qu'est-ce que tu as choisi
d'écarter ». François a une réponse rare : il utilise MCP au quotidien (serveurs maison, dont
mcp-gmail et toubib), donc il n'est pas en train de lire le radar, il est dans la case consolidation.

### 3. « The Full Circle » (19/02/2026)

Récit personnel : chercheur en IA il y a vingt ans (réseaux récurrents, bandits manchots dynamiques,
optimisation stochastique), enseignant à Polytechnique, parti en 2010 parce que **« research and
engineering needed a bridge »** qu'il ne voyait pas. Quinze ans de trajectoire d'ingénierie et de
management, puis retour. Le point remarquable : **docteur en IA, il s'est réinscrit à une formation
« Build Your AI Agent »** chez Join Lion, et il écrit que c'était « necessary ». Ses trois
conclusions : **« Pragmatism beats theory »**, les rencontres avec des praticiens accélèrent
l'apprentissage, et **« It's time to stop exploring and start shipping »**.

**Ouverture directe pour François** : c'est le même geste que l'ISAE-SUPAERO pris en cours de
carrière. Un homme qui assume de se remettre en position d'apprenant reconnaîtra celui qui l'a fait
aussi. À placer si la conversation va sur le parcours, jamais comme une comparaison flatteuse.

### 4. « Knowledge Silos as Organizational Debt » (01/12/2025), le raccord avec notre axe 1

Il définit le silo comme **« critical system information held by a single person or very small
group »**, et le qualifie de **« form of technical and human debt that accumulates silently until
crisis reveals it brutally »**. Le cadre est le **bus factor**, présenté comme de la gestion du
risque, pas comme du confort d'équipe. Quatre motifs nommés : interruption, goulot, régression,
et pourrissement de la documentation.

Ses dispositifs : pair programming avec ses variantes (Strong-Style, Ping-Pong, Evil Twin, Silent),
rotation ciblée sur les systèmes critiques, et **revue asynchrone avec les Conventional Comments**,
dont les étiquettes sont PRAISE, SUGGESTION, ISSUE, QUESTION, NITPICK et **TEACHING**.

**C'est le point le plus fort de toute cette lecture.** Il a littéralement une étiquette
« enseignement » dans sa grille de revue de code. La section précédente de ce document (la revue de
code comme dispositif d'apprentissage, readability et g2g) n'est donc pas une thèse à lui vendre :
c'est une thèse qu'il tient déjà, et sur laquelle François arrive avec un précédent mesuré qu'il
n'a probablement pas en tête (l'effet sur le temps de revue). **Enchaîner ainsi** : d'accord sur le
principe, et voici le seul chiffre que je connaisse qui le prouve.

Réserve honnête : il s'appuie sur les rapports **Accelerate / State of DevOps** sans en tirer de
chiffre précis. Ne pas lui prêter de données qu'il n'a pas données.

### 5. « Code as Shared Space » (23/11/2025)

Métaphore de la colocation, rangée ou non, et la question qu'il pose : **« What kind of codebase will
you create for those who share it with you? »** Trois lecteurs de tout code : soi-même dans six mois
sans contexte, les collègues actuels, les mainteneurs futurs inconnus. Sa position sur la lisibilité :
**« developers spend far more time reading code than writing it »**. Il rejette le « Not My Problem » :
**« Anyone can improve any code »**, **« Leave code better than you found it »**.

Et la phrase qui ferme la boucle avec l'axe 1 : **« Use pull requests as teaching tools »**, en
expliquant le pourquoi et pas seulement le quoi.

### 6. « The Four Pillars of Software Craftsmanship » (16/11/2025)

Utile parce que François a signé le manifeste tout en assumant qu'il n'appartient pas au mouvement.
Les quatre piliers, avec ses définitions :

1. **Caring** : « recognizing that our work matters beyond the immediate task ».
2. **Practice** : « deliberate, focused work on specific skills in safe environments where failure is
   expected ». C'est la définition du dojo, dans ses mots.
3. **Learning** : « continuous learning isn't optional, it's essential for staying relevant ».
4. **Sharing** : « Knowledge locked in your head helps only you. Knowledge shared becomes team
   knowledge ». C'est g2g, dans ses mots.

Il ajoute que « these pillars form a reinforcing system » et qu'on commence par le plus naturel.

**Ce que ça permet de dire sans se renier** : la position déjà retenue (« je ne suis pas craft, je
veux un code IA maintenable par les équipes ») ne s'oppose à aucun des quatre piliers. Deux d'entre
eux, Practice et Sharing, sont exactement ce que François fait comme formateur. Si la question de
l'appartenance au mouvement tombe, répondre par les piliers plutôt que par l'étiquette.

### Les trois questions probables, et où sont les réponses

1. **« Qu'est-ce que tu fais concrètement avec des agents dans ton travail de développement ? »**
   Probable, parce que c'est son mandat chez Thales. Réponse : le copilote iTrust, les tests de
   caractérisation comme filet, les serveurs MCP maison. Voir les sections dédiées plus haut.
2. **« Comment tu fais monter en compétences une squad ? »** Axe 1 d'Olivier. Réponse : la section
   « La revue de code comme dispositif d'apprentissage » de ce document, à raccorder aux Conventional
   Comments et à « Use pull requests as teaching tools ».
3. **« Qu'est-ce que tu as choisi d'adopter, et qu'est-ce que tu as écarté ? »** Sortie naturelle de
   « Reading the Radar ». Préparer un choix assumé de chaque côté, avec la raison.

## Le craft est un objectif en cours, pas un point blanc (François, 21/08). Corrige le positionnement du 17/08

**Ce que François a dit** : le craftsmanship est un objectif pour lui **depuis qu'il en a fait la
découverte en découvrant la mission**. Il s'est informé, et il a commencé à se poser la question de
son applicabilité à sa méthode agentique de production de logiciel.

C'est plus fort que la formulation arrêtée le 17/08 (« je ne suis pas craft »), qui le **sous-vend**.
Les deux ne se contredisent pas, mais l'ordre change : on ne commence plus par ce qu'il n'est pas.

### La chronologie, datée et vérifiable dans le cerveau

| Date | Trace |
|---|---|
| 2026-08-05 | Fiche de poste CortAIx reçue d'Aurore. Découverte du sujet craft |
| 2026-08-12 | Formation `craft-olivier` créée sur les 6 sujets inconnus de la liste Michel, cours OOP donné |
| 2026-08-17 | **Signature du Manifeste du Software Craftsmanship** |
| 2026-08-18 | Quiz OOP validé (70 %), domaine réorganisé en 15 leçons, cours SOLID et Gang of Four donnés |
| 2026-08-20 | Quiz SOLID entamé, leçon M4.L3 « Dojos et katas » ajoutée, katas BowlingGame et FizzBuzz joués |

Dix-sept jours entre la découverte et l'entretien, dont dix de travail effectif. Ce n'est pas un
intérêt déclaré, c'est un dispositif avec des traces datées et des scores.

### Pourquoi c'est la meilleure carte du dossier devant CES deux-là

Ils évaluent une **stratégie d'apprentissage**. François peut la **démontrer en direct sur lui-même**
au lieu de la raconter sur des équipes d'il y a quinze ans. Il est littéralement dans la vallée du
schéma de Hartland, sur le sujet même de l'entretien, et il peut dire où il en est, ce qui a été dur
(héritage contre composition inversé deux fois, corrigé) et ce qui n'est pas acquis. Un candidat qui
récite le craft ne peut pas faire ça.

Cela règle aussi le piège du multiplicande (section suivante) : ce que l'IA multiplie chez lui n'est
pas une pratique installée, c'est un apprentissage en cours à rythme mesurable.

### La formulation (v2 du 22/08, retenue : François a demandé l'amélioration, pas dicté ses mots)

> J'ai découvert le craft en lisant cette fiche de poste, début août. Ce qui m'a retenu, c'est qu'il
> mettait des mots sur des années de logiciel certifié : en DO-178, la conception et les tests
> n'étaient pas un choix d'équipe, c'était une exigence, avec une autorité en face. Le craft, c'est la
> même discipline, choisie. Alors je m'y suis mis : principes objet, SOLID, Gang of Four, deux katas,
> et j'ai signé le manifeste. Dix jours de travail, pas une pratique installée, je ne vais pas le
> présenter autrement. Et j'arrive avec une question que je ne sais pas trancher. Je produis du
> logiciel avec des agents qui travaillent chacun sur un récit isolé, avec le seul contexte qu'on
> leur a donné. Un agent qui ne voit pas le dépôt entier ne peut pas améliorer ce qu'il ne voit pas.
> Comment on tient un design émergent dans ces conditions ?

Environ quarante-cinq secondes à l'oral. Ce que la v2 corrige par rapport à la v1 du 21/08 :

- **Elle n'ouvre plus sur « je ne viens pas du craft ».** La découverte est dite comme un fait, pas
  comme un manque.
- **Le pont anti-opportunisme est au milieu, pas en chute** : le craft a mis des mots sur ce que la
  certification imposait de l'extérieur. Il ne prétend pas « je savais déjà », il dit « je l'ai fait
  sous contrainte, je découvre qu'on peut le choisir ». **« La même discipline, choisie » répond mot
  pour mot à la phrase de mise en défaut d'Olivier** (« pour qu'il y ait du design il faut qu'il y
  ait du choix »). C'est le pivot de la réponse.
- **Le manifeste est cité en dernier de la liste, pas en premier.** Signer est le geste le plus
  facile ; en tête de liste il ressemble à une case cochée.
- **La question finale est concrète**, tirée de la méthode agentique (l'agent qui ne voit pas le
  dépôt), au lieu du « code que je n'écris pas à la main », plus vague.
- **Elle finit sur la question, sans « c'est ce que je viens chercher ici »** : cette chute sert déjà
  à la réponse sur les forums, deux fois dans le même entretien ça s'entend.

Si François veut le nombre d'années plutôt que « des années » : MMR logiciel puis produit 1999-2007,
GADIRS 2009-2012, soit treize ans dans le logiciel certifié. Ne pas dire quinze.

**Le seul risque est l'opportunisme** (« il s'y met parce que le poste l'exige »), et il s'entend à
cent mètres. Ce qui le tue est la chute sur la question d'applicabilité, qui montre que le sujet a
débordé la candidature. Elle doit donc rester la chute, jamais un ornement ajouté après coup.

**Décompte volontairement écarté de la formulation** : « une leçon validée sur quinze » est exact mais
se sous-vend, et le détail interne n'apporte rien à l'oral.

## Le piège du multiplicande : ce que la phrase de Hartland fait à François (21/08)

Objection soulevée par François lui-même : « AI multiplies the one you already have » lui est
défavorable, puisqu'il n'a pas de pratique quotidienne d'un langage, seulement des notions. Elle est
juste, et elle est **retournable en question de mise en défaut** : « très bien, et qu'est-ce qu'elle
multiplie chez vous ? »

**Le point de lecture à rétablir, il est textuel** : la phrase est « AI does not add a capability to
**your team** ». Le sujet est l'équipe. Ses quatre axes le confirment, trois sur quatre sont des
propriétés du dépôt et de l'organisation (capacité de revue, qualité du contexte et de la
documentation, présence de tests), un seul est individuel (l'expérience). Le multiplicande dont il
parle n'est pas la vélocité d'un développeur.

**Mais ne pas esquiver au niveau individuel.** Réponse qui ne se dérobe pas :

> Je la prends au niveau où il l'écrit, celui de l'équipe. Et sur mes propres mains, elle est sévère
> avec moi : je n'écris pas du Java ni du Go tous les jours, j'en ai des notions. Ce que je pratique
> quotidiennement, c'est la conduite d'agents sur du vrai code. Ce qu'elle multiplie chez moi, c'est
> ma capacité à refuser un diff, parce que je viens d'un monde où on ne discutait pas la couverture,
> on la prouvait.

**Attention à la dose d'aveux.** C'est la même mécanique que DDD et que les forums. La troisième fois
dans le même entretien, ça fait beaucoup. Choisir lequel sort en premier, et que ce soit le craft
découvert, parce qu'il est le plus structurant et qu'il ouvre sur la question d'applicabilité.

**À poser soi-même plutôt qu'à subir** : « quelle part de code attends-tu du lead sur cette squad ? »
Si Hartland cherche quelqu'un qui code tous les jours, l'écart est réel et aucune formulation ne le
comble. Mieux vaut le savoir en séance que l'apprendre après.

## La méthode agentique de François : ce qu'on en dit, et ce qu'on n'en dit pas (21/08)

**🔴 Consigne de François : ne JAMAIS nommer l'outil à l'oral** (c'est BMAD). On décrit le mécanisme,
jamais le produit. Nommer un outil déplace la conversation sur l'outil et invite au jugement de
l'outil ; décrire une organisation du travail garde la conversation sur la conception.

### La description, en trois phrases

> J'utilise depuis plusieurs mois une méthode agentique pour produire du logiciel. Le travail est
> découpé en rôles tenus par des agents distincts, et le seul canal entre eux, ce sont des documents
> versionnés dans le dépôt : un cadrage, une architecture, puis des récits utilisateur qui embarquent
> chacun le contexte dont l'agent a besoin pour le développer isolément, sans relire le projet entier.

Elle tombe dans son vocabulaire à lui : c'est du **context engineering**, le concept qu'il identifie
comme la consolidation de 2025 dans « Reading the Radar ». Il n'aura pas à traduire.

### Les trois questions d'applicabilité, par ordre de rendement

1. **🌟 Celle à poser. Le design émergent contre le contexte partiel.** Ce découpage rend
   l'architecture amont : elle est décidée dans un document avant la première ligne. Or le craft tient
   que la conception émerge du code par refactorings successifs. Et un agent qui exécute un récit
   isolé ne voit que le contexte injecté : **il ne peut pas améliorer ce qu'il ne voit pas, et il
   duplique ce qu'il ne connaît pas**. Formulation : « comment tenir un design émergent quand celui
   qui écrit n'a jamais le contexte complet ? » Vraie, non résolue, au croisement de ses deux sujets,
   et elle met François en position de pair.
2. **En réserve, pour l'axe 3 (tests).** Si l'agent écrit le test et le code dans le même mouvement,
   le test ne prouve plus rien : il constate ce que le code fait, il ne dit pas ce qu'il devrait
   faire. François a du **vécu documenté** dessus (cinq façons dont une suite verte ment, observées
   sur ses propres projets). C'est sa meilleure munition contemporaine sur l'axe test, là où la GADIRS
   a quinze ans.
3. **Faible, à ne sortir que s'il ouvre.** Si une part des lecteurs du code sont des agents, les
   critères de lisibilité changent-ils ? Il a **déjà une réponse publiée** (la documentation devient un
   « substrate »), donc la question lui offrirait un terrain qu'il maîtrise. Peu de rendement.

**La dose.** La mission a été recadrée en pur software le 10/08 et François a acté que l'IA ne serait
pas son quotidien. Cette question se pose **une fois**, au moment où la conversation va sur la
conception ou sur l'apprentissage, jamais comme thèse centrale.

## Comment François planifie : chaîne critique de Goldratt, un seul indicateur (dit le 22/08)

**Dit par François** : il planifie en utilisant les principes de la chaîne critique de Goldratt, avec
un indicateur simple, la **consommation du buffer du chemin critique**.

C'est de la matière pour l'**axe 2** (tenir en écosystème pressurisé, délais) et pour la question
« comment tu pilotes une squad sous pression » : une réponse de méthode, pas de caractère.

Rappel de ce que recouvre la méthode, pour tenir le vocabulaire si on creuse (Goldratt, *Critical
Chain*, 1997, application de la théorie des contraintes au projet) :

- On retire les marges cachées de chaque tâche (chacun les gonfle pour se protéger, puis les consomme
  par le syndrome de l'étudiant et la loi de Parkinson) et on les **regroupe en un tampon unique en
  fin de chaîne critique**, plus des tampons d'alimentation là où des chemins secondaires rejoignent
  la chaîne. La chaîne critique tient compte des ressources, pas seulement des dépendances.
- On ne pilote pas les dates des tâches, on pilote **le tampon** : l'indicateur est le pourcentage de
  tampon consommé rapporté au pourcentage de chaîne critique réalisée (la « fever chart » :
  vert, on avance plus vite qu'on ne consomme ; rouge, l'inverse). Un seul chiffre à lire, qui dit si
  le projet dérive avant qu'aucune date ne soit ratée.
- Le multitâche est l'ennemi : une tâche commencée se finit, la relève est prévenue à l'avance.

**Ce que ça donne à l'oral, et pourquoi ça parle à Albiez** : c'est une réponse à « comment tu tiens
une équipe sous pression sans la cramer ». On ne met pas la pression sur les personnes, on la met sur
un tampon partagé et visible ; les marges ne sont plus cachées dans les estimations individuelles,
donc personne n'a à se défendre. C'est l'articulation exacte entre l'axe 2 (pression) et l'axe 1
(apprentissage) : une équipe qui n'a pas à mentir sur ses estimations est une équipe où on peut
dire qu'on ne sait pas.

**Raccord au vécu** : c'est cohérent avec la GADIRS en itératif (dette documentaire assumée, mais
traçabilité tenue en continu : on protège le chemin critique, pas le rituel) et avec le poste en
souffrance décrit par Michel le 11/08 (plusieurs départs à cause de la pression). À dire en une
phrase si la question vient, et donner l'indicateur : c'est le détail qui montre une pratique, pas une
lecture.

**À ne pas faire** : dérouler la théorie des contraintes. Nommer Goldratt une fois, donner l'indicateur,
revenir au vécu.

## Pondération de la mission, lecture Raichu du 22/08 (question de François)

Question de François : la pondération porte-t-elle davantage sur la gestion de projet et d'équipe,
avec le craft comme prérequis rédhibitoire ?

**Oui sur le poids, non sur « rédhibitoire » au sens d'une pratique craft installée.** Ce qui est
exigé, c'est le langage et le jugement du craft, pas la vélocité dans un langage.

- Michel (11/08) : un lead à qui déléguer, « bien câblé », qui tient la pression ; poste en
  souffrance, départs, **candidats au bon profil technique non retenus**. Le filtre est la tenue et
  l'encadrement.
- Les trois axes d'Olivier : deux de pilotage humain, un de tests qui porte le seul critère bloquant
  explicite (couverture à trois détentes). « L'entretien se jouera sur les nomenclatures ». Le craft
  est **ce avec quoi on évalue**, pas **ce qu'on évalue**.
- Ce qu'il cherche à voir : décider et défendre, accompagner vers une architecture inconnue, dire en
  quoi une pratique est bonne et mauvaise. Trois compétences de lead, aucune au clavier.

**Rédhibitoire pour de vrai** : le bluff, une solution sans ses options écartées, une nomenclature
fausse. Pas l'absence de pratique quotidienne.

**Deux nuances** : Hartland fait monter le poids du craft (Head of Discipline, enseigne, pilote
l'adoption des agents, juge le fond), mais dans le registre conception et collaboration, qui est le
registre lead. Et la part de code attendue du lead reste l'inconnue qui peut tout renverser : à leur
demander en séance.

**Conséquence** : jouer le lead qui a pris le craft comme langage, pas le craftsman. Chaîne critique,
readability, vérification contre validation, déviation devant l'EASA : du lead dit dans leur
vocabulaire.

**Limite** : on n'a pas la grille, vraisemblablement écrite par Albiez. Inférence à partir du rapport
de Michel et des profils publics.

## Pair et mob : le « pair reviewing » des exigences sur la GADIRS (dit par François le 22/08)

**Fait donné par François, à ne pas déformer** : sur la GADIRS, il a pratiqué le **pair reviewing**
des exigences, en binôme pilote et copilote. Le **pilote (driver) conduisait la revue des exigences**,
le **copilote (navigateur) suivait la revue et était prêt à modifier les exigences** au fil de l'eau.
C'était possible parce que **le niveau atomique de gestion de configuration était l'exigence, pas le
document entier** (une exigence = un objet versionné dans DOORS, rattaché à sa vérification via
Synergy, cf. la chaîne d'outillage plus haut) : on peut donc corriger une exigence pendant la revue
sans rouvrir tout le PRD.

**Pourquoi ça compte** : « pair et mob » est l'un des 11 sujets de Michel, rangé jusqu'ici dans « à
réviser via les récits », sans récit propre. En voilà un, vécu, antérieur à la découverte du craft,
et sur un objet que les deux interlocuteurs ne s'attendent pas à entendre : les exigences, pas le code.
Il dit aussi quelque chose de précis sur la conception d'un processus : la granularité de la
configuration décide de ce qu'on peut faire à deux en séance.

**Comment le dire** : le nommer comme François le nomme, **pair reviewing**, pas pair programming.
Les rôles sont les mêmes (pilote, navigateur), l'objet est différent. À sortir quand Albiez ou Hartland
parlent de pair, de revue, ou de bus factor (Hartland range le pair et la revue dans ses dispositifs
contre les silos, avec ses variantes Strong-Style, Ping-Pong, Evil Twin, Silent ; ne pas les citer,
les reconnaître s'il les nomme).

**Formulation possible (non validée)** :

> Du pair, j'en ai fait avant de savoir que ça s'appelait comme ça, mais sur des exigences. Sur la
> GADIRS on relisait en binôme : un pilote qui conduit la revue, un navigateur qui suit et qui corrige
> l'exigence en séance. C'était possible parce que notre unité de configuration était l'exigence, pas le
> document. La granularité décide de ce qu'on peut faire à deux.

**Raccord à l'axe 1** : c'est de la transmission (le navigateur apprend la revue en la suivant) et
du contrôle croisé en même temps, ce que la readability de Google fait sur le code. Et le critère de
Wenger (le temps des expérimentés passé avec les nouveaux vaut mieux qu'une formation longue) s'y
applique tel quel.

**Ne pas surjouer** : ce n'est ni du TDD ni du mob programming sur du code. Si on demande « et sur le
code ? », répondre par les katas joués depuis le 20/08 et le dispositif de descente dans le vrai code,
sans prétendre à une pratique installée.

## Mob programming : pas fait, mais une expérience conduite chez ArianeGroup (dit par François le 22/08)

**Faits donnés par François, à ne pas déformer** :
- Il **n'a pas fait de mob programming**. Le dire d'emblée si la question vient.
- Il a **conduit chez ArianeGroup** (Ariane 6, période 2016-2023, Development Supplier Manager puis
  responsable des achats Flight Control, cf. knowledge.md) une expérience où **tous les experts
  travaillaient ensemble pour trouver une solution et la développer** : chacun prenait la parole pour
  donner ses idées et **voir leurs effets sur les autres parties du programme Ariane 6**.
- L'image qu'il y associe : **la salle de contrôle des moteurs lors des tirs Ariane 6**, tous les
  experts face à leur console, intervenant en groupe jusqu'à la mise à feu.

**Ce que ça donne, et la limite à tenir soi-même.** Le point commun avec le mob est exact : un seul
problème, tous les cerveaux dessus en même temps, chacun voit immédiatement l'effet de son idée sur
les autres parties, et une seule sortie commune. C'est précisément ce que le mob vend (pas d'attente
de revue, pas de transfert de contexte, décision de conception prise à plusieurs en direct). La
différence, à nommer avant qu'Albiez ne la nomme : en mob, **le clavier tourne** et le pilote est un
exécutant des idées du groupe ; en salle de contrôle, chacun reste à sa console dans son domaine et il
y a un directeur de tir. L'analogie porte sur le travail collectif en temps réel sur un état partagé,
pas sur la rotation des rôles.

**Formulation possible (non validée)** :

> Du mob programming, je n'en ai pas fait. Ce que j'ai conduit qui s'en rapproche, c'est chez
> ArianeGroup : tous les experts dans la même pièce sur un problème, chacun dit son idée et on voit tout
> de suite ce qu'elle fait aux autres parties du programme, et on repart avec une solution commune. Ça
> m'a rappelé la salle de contrôle des moteurs au tir : tous face à leur console, et on intervient en
> groupe jusqu'à la mise à feu. Ce qui manque par rapport au mob, c'est le clavier qui tourne ; ce qui
> est pareil, c'est qu'on décide à plusieurs sur un état que tout le monde voit.

**Pourquoi c'est une bonne carte** : Albiez cherche « comment accompagner une équipe », pas « as-tu
fait du mob ». Une expérience collective conduite sur un programme de lanceur, racontée avec sa limite
nommée, vaut mieux qu'un mob déclaré. Et la salle de contrôle est une image que personne d'autre
n'apportera dans cet entretien.

**Précaution** : ne pas laisser l'image prendre toute la place. Deux phrases sur la salle de contrôle,
puis revenir à la question posée (comment on installe ça dans une squad : le dojo, le pair, la revue).

### Les trois piliers du mob (dit par François le 22/08)

**Dit par François** : pour que le mob programming fonctionne, il faut que chacun considère les
autres avec **bienveillance, attention et respect**, les trois piliers.

**À savoir pour l'attribuer** : c'est, mot pour mot, la règle de Woody Zuill, l'inventeur du mob
programming chez Hunter Industries : « treat each other with kindness, consideration, and respect ».
Bienveillance, attention (consideration, au sens d'égards), respect. Devant Albiez ou Hartland, qui la
connaissent, la dire en la rattachant à Zuill est une marque de culture ; la dire sans le nommer peut
passer pour une reformulation maison. Une demi-phrase suffit : « la règle de Zuill, bienveillance,
attention, respect ».

**Raccord** : ces trois piliers sont la version « règle de séance » de la sécurité psychologique
(Edmondson, projet Aristote) déjà présente dans le dossier, et ils expliquent pourquoi la salle de
contrôle des moteurs fonctionne : personne n'y prend la parole contre quelqu'un, chacun intervient dans
son domaine et est écouté. C'est le pont naturel entre l'expérience ArianeGroup et la question « comment
on installe ça dans une squad » : la règle de séance d'abord, le dispositif ensuite.

## La branche jetable pour s'approprier un code : vécu sur la GADIRS (dit par François le 23/08)

**Fait donné par François**, en relisant la réponse simulée à la question d'Albiez « un monolithe en
couches, ils passent en hexagonal, que fais-tu la première semaine » : **on avait ça sur la GADIRS**.
Pour s'approprier un code, **on le faisait tourner en y faisant des modifications sur une branche
jetable**, et **on levait des CR (Change Requests, vocabulaire Synergy) qui venaient alimenter le
backlog**.

**Pourquoi ça change la réponse** : le jury de la simulation avait relevé que le dispositif d'axe 1
(branche jetable, séance qui finit sur un ticket) était dit au ton du vécu alors qu'il n'avait tourné
qu'avec des agents sur iTrust. Ce n'est plus vrai : **la version avec une équipe humaine existe, sur la
GADIRS**, et elle est antérieure à tout le reste. La correction prioritaire numéro 3 du verdict
(« requalifier l'axe 1 ») devient : « avec une équipe sur la GADIRS, puis avec des agents sur iTrust ».
Même geste, deux fois, à quinze ans d'écart : c'est exactement le genre de continuité qu'Albiez
cherche.

**Le mot juste, tranché par François le 23/08 : CR, Change Request.** Le vocabulaire de la GADIRS
était celui de Synergy : ce qu'on levait depuis la branche jetable, c'étaient des **CR (Change
Requests)**, qui alimentaient le backlog. Dire CR, jamais PR : devant Albiez et Hartland, PR sera
entendu comme pull request, qui n'existait pas dans cet outillage, et la relance arriverait sur un
outil qu'on n'avait pas. Et c'est une nomenclature de plus à apporter : le Change Request tracé de
Synergy est l'ancêtre du ticket, avec un numéro, un état et un rattachement à l'exigence.

**Formulation possible (non validée)** :

> Ce réflexe, je l'ai depuis la GADIRS. Pour s'approprier un code qu'on ne connaissait pas, on le faisait
> tourner en le modifiant sur une branche jetable, et tout ce qu'on découvrait partait en Change
> Requests dans Synergy, qui alimentaient le backlog. La branche mourait, les CR restaient. Je l'ai refait cette
> année avec des agents sur iTrust, même principe : la séance ne finit pas sur du code, elle finit sur
> un ticket.

**Raccord** : c'est le dispositif 1 et 2 du plan de descente des katas dans le vrai code (le kata maison
sur branche jetable, le billet de retour), déjà dans ce dossier, mais désormais adossé à un précédent
d'équipe. Et la GADIRS reste le récit maître qui couvre les trois axes.

## Avec quoi François teste, projet par projet (vérifié dans les dépôts le 23/08)

Question de François : « dans mes projets, notamment parsing, qu'est-ce qui est utilisé pour les tests
unitaires ? JUnit ? ». Non : JUnit est l'outil du monde Java, et aucun de ses projets n'est en Java.
Relevé dans les dépôts :

| Projet | Langage | Outil de test | Volume |
|---|---|---|---|
| parsing-copilot, backend | Python (FastAPI) | **pytest**, avec pytest-asyncio, httpx pour le client de test, coverage ; `pytest.ini` et `requirements-test.txt` | 55 fichiers, 699 fonctions de test |
| parsing-copilot, frontend | React (JSX) | **Vitest** (`vitest run`), Testing Library (react, user-event, jest-dom), jsdom, couverture v8 ; Playwright présent pour le bout en bout | 3 fichiers |
| stream-interview | Python | pytest | 167 tests au 21/08 |
| code-health-maison (toubib) | Python | pytest | |
| katas BowlingGame et FizzBuzz | JavaScript | le lanceur du `package.json` (voir ci-dessus) | |

**À l'oral** : dire « pytest côté Python, Vitest avec Testing Library côté React ». Si quelqu'un dit
JUnit, c'est qu'il pense Java ; répondre que le principe est le même (un lanceur, des assertions, des
fixtures) et que le vocabulaire des doubles (fake, stub, mock, spy) ne dépend pas de l'outil. Les 699
fonctions de test du backend parsing-copilot sont le chiffre à avoir en tête : c'est le dépôt où les
« cinq façons dont une suite verte ment » ont été observées.

## TDD : la réponse lisible (23/08, après relecture de la simulation par François)

La réponse simulée était trop compressée (« le cycle strict rouge-vert-refactor, je le remets en
route… »). Décodée, puis réécrite pour l'oral.

**Ce que chaque élément veut dire**
- Rouge-vert-refactor : le cycle TDD. Un test qui échoue, le minimum de code pour qu'il passe, puis
  nettoyage sans changer le comportement. Par petits pas.
- « Je le mets en place » (jamais « je le remets en route ») : pratique de quelques semaines, sur des
  katas puis sur le code de François.
- Le bien : un **signal de conception immédiat**. Écrire le test avant le code oblige à décider comment
  le code sera appelé ; si le test est pénible à écrire, le découpage est mauvais, et on le sait tout de
  suite. Le filet de régression vient en second.
- Le mal, quatre cas : **l'exploratoire** (on ne sait pas encore quoi tester), **la performance** (un
  test unitaire ne pilote pas une optimisation), **le legacy sans tests** (d'abord des tests de
  caractérisation qui figent le comportement actuel, bizarreries comprises, c'est le radioaltimètre ;
  le TDD vient après), et **le dommage de conception nommé par DHH** (David Heinemeier Hansson, 2014,
  « TDD is dead » et « test-induced design damage » : à vouloir tout tester unitairement, on fragmente
  et on mocke partout, l'architecture en souffre ; Uncle Bob et Kent Beck ont répondu). Connaître ce
  débat est le test anti-zélote d'Albiez.
- La question retournée : en DO-178 DAL A, **celui qui vérifie n'est pas celui qui développe** ; en TDD
  le développeur écrit ses propres tests. Vraie tension entre les deux mondes, bonne question à poser.

**Formulation pour l'oral, une trentaine de secondes**

> Le TDD, je le mets en place, depuis quelques semaines, sur des katas puis sur mon code. Ce qu'il
> m'apporte, c'est un signal de conception immédiat : si le test est pénible à écrire, c'est le
> découpage qui est mauvais, et je le vois avant d'avoir écrit le code. Là où il marche mal : quand
> j'explore et que je ne sais pas encore ce que je veux, sur la performance, et sur du legacy sans
> tests, où il faut d'abord caractériser ce que le code fait avant de toucher. Et il y a le débat de
> DHH sur le dommage de conception : à vouloir tout tester unitairement, on mocke partout et
> l'architecture en souffre. Je viens d'un monde où celui qui vérifie n'est pas celui qui développe ;
> comment vous articulez ça avec le TDD ?

**DHH, pour mémoire** : David Heinemeier Hansson, créateur de Ruby on Rails et cofondateur de
Basecamp. En avril 2014 (RailsConf, puis le billet « TDD is dead. Long live testing ») il a forgé
« test-induced design damage » : à vouloir tout tester isolément et vite, on fragmente le code et on
mocke partout, et l'architecture en souffre. Réponses : Kent Beck et Martin Fowler dans les discussions
« Is TDD Dead? » (mai-juin 2014), Uncle Bob dans « Test Induced Design Damage? » et « When TDD doesn't
work ». Pas de vainqueur, c'est ce qui en fait le test anti-zélote. À l'oral, « le débat lancé par DHH,
le créateur de Rails » suffit.

## « Depuis deux ans je ne code pas moi-même » : le fait, sa formulation, et la question de confiance qui suit (dit par François le 23/08)

**Fait donné par François** : depuis deux ans, il ne code pas lui-même, il utilise l'IA générative
pour coder. Il anticipe la question qui en découle : quelle confiance a-t-il dans le code généré
comme étant du clean code.

### Le verbe change tout

Dit comme un aveu (« je ne code pas moi-même »), c'est un lead sans mains, et le jury de la simulation
a compté sept aveux de ce genre en une heure. Dit comme une pratique (« depuis deux ans je produis du
code avec des agents, tous les jours »), c'est exactement ce que Hartland pilote chez Thales, et c'est
une réponse rare. Le fait est le même, le verbe fait la différence. **À loger dans la réponse à la
première question de Hartland** (« qu'est-ce que tu fais concrètement avec des agents ») ou dans la
question sur la part de code, jamais en chute d'un autre récit.

**Formulation (non validée)** :

> Depuis deux ans je produis du code avec des agents, au quotidien, et je ne tape presque plus rien moi-
> même. Ça déplace mon métier : je passe moins de temps à écrire qu'à spécifier, relire et refuser.

### La question qui suit, et la réponse : la confiance ne se donne pas, elle se mesure

La question viendra, d'Albiez ou de Hartland : « et ce code, vous savez que c'est du clean code ? ».
Réponse en trois temps, avec ce que François fait déjà et ce qu'il n'a pas encore.

1. **Je ne lui fais pas confiance, je le vérifie.** C'est le régime DO-178 transposé : on ne discutait
   pas la qualité, on la prouvait. Le craft me donne les instruments de la preuve, c'est pour ça que je
   m'y suis mis.
2. **Les instruments, ceux qui tournent déjà** :
   - des **tests qui disent quelque chose** : caractérisation avant tout refactoring sur de l'existant,
     et la chasse aux suites vertes qui mentent (cinq façons observées sur parsing-copilot : le double
     qui reproduit l'appelant cassé, le faux pris pour une mesure, le test amarré à la prod, le
     `getattr` à défaut vide, le `try/except` qui avale un `NameError` ; `pyflakes` en test comme parade) ;
   - des **tests d'architecture** qui rendent les frontières exécutables (le domaine n'importe rien
     d'externe), parce qu'un agent qui ne voit pas le dépôt entier franchit une frontière sans le savoir ;
   - une **mesure de santé du code** (complexité, couplage, duplication, le Code Health de Tornhill via
     un serveur MCP que j'ai monté, toubib), parce que le code généré déjoue les métriques classiques :
     bien nommé, bien formaté, linters au vert, et dupliqué ;
   - la **relecture du diff**, ligne à ligne, avec le droit de refuser, et les décisions tracées en ADR.
   Le signal que je regarde en premier : **la duplication**. Un agent ne duplique pas parce qu'il code
   mal, il duplique parce qu'il est amnésique.
3. **Ce que je ne sais pas juger seul, et qui est la raison d'avoir une équipe** : l'idiome. Dans un
   langage que je n'écris pas tous les jours, je sais dire si le code est testable, découplé, tracé ; je
   sais moins dire s'il est écrit comme un Java ou un Go natif. C'est là que la revue par l'équipe, la
   readability, n'est pas un luxe : c'est ce qui complète ce que mes instruments ne voient pas.

**Ce qu'il manque encore, à dire si on pousse** : le score de mutation, seule mesure qui démasque un
test généré tautologique, n'a pas encore tourné sur iTrust (cf. verdict de la simulation : le mesurer
ce week-end ou le rétrograder en « prochaine mesure »). Et la métrique que personne ne pose : quelle
part du code fusionné a été lue par un humain. Un code que personne n'a lu est du legacy le jour de sa
naissance.

**Formulation d'oral pour la question de confiance (non validée), une quarantaine de secondes** :

> Je ne lui fais pas confiance, je le vérifie, et c'est exactement pour ça que le craft m'intéresse :
> il me donne les instruments. Des tests qui disent quelque chose, en commençant par caractériser
> l'existant avant de toucher ; des tests d'architecture, parce qu'un agent qui ne voit pas tout le
> dépôt franchit une frontière sans le savoir ; une mesure de santé du code, parce que le code généré
> est bien nommé, bien formaté, et dupliqué ; et la relecture du diff avec le droit de refuser. Ce que je
> ne juge pas bien seul, c'est l'idiome du langage, et c'est pour ça qu'il me faut une équipe qui relit.

**Raccord** : c'est la thèse de Hartland vécue avant d'être lue, « a multiplier has a sign ». Sans ces
instruments, l'agent amplifie la dette ; avec, il amplifie la discipline. Et c'est le positionnement
arrêté le 17/08 (« je veux un code IA maintenable par les équipes »), cette fois avec les instruments
nommés.

## Deux précisions de François avant la seconde simulation (23/08)

- **Sur le code en JavaScript (ou tout langage qu'il n'écrit pas au quotidien)** : « si je dois faire du
  code JS, je n'en serai pas capable aussi bien qu'un expert, ni aussi efficacement qu'avec une IA qui
  assiste au codage ; en revanche je connais les principes : design patterns, SOLID, etc. ». À dire tel
  quel si la question vient, sans s'excuser : la limite est nommée, et ce qu'il apporte est nommé dans
  la même phrase. C'est la réponse à « et si on vous demande d'écrire du JS demain ».
- **Le score de mutation** est **en cours de calcul** sur iTrust (23/08, module bmad-mutation, mutmut).
  Tant que le chiffre n'est pas là, dire « la mesure tourne, j'aurai le chiffre lundi », jamais « la
  seule mesure » sans chiffre.

## Cohérence entre l'oral préparé et le dossier de compétences envoyé le 17/08 (vérifié le 23/08)

Vérifié sur `dossier-competences-DEV-20260817.md` et le texte du pptx envoyé
(`dossier_competences_François_Pina_DEV.pptx`). Trois points à tenir, le reste est cohérent.

1. **« code à plein temps depuis deux ans »** (slide 1 du pptx, accroche du dossier) contre
   « depuis deux ans je ne code pas moi-même ». Pris au mot, c'est une contradiction. Elle disparaît si
   l'oral garde le verbe du dossier : **« je code à plein temps depuis deux ans, avec des agents : je ne
   tape presque plus le code moi-même, je le spécifie, je le relis et je le refuse »**. Ne jamais dire
   « je ne code pas » tout court. Rappel : le mode de production du code (généré) a été volontairement
   laissé hors du dossier le 17/08 ; l'oral le dit, le dossier ne le contredit pas.
2. **« accompagnement d'équipes de développement »** (slides 1 et 2) contre les notes du 17/08 (« je
   forme, je n'ai pas installé de pratiques dans une équipe », publics non développeurs). Tension déjà
   connue, formule d'oral déjà arrêtée : « je forme des publics techniques et métier à l'IA générative ;
   les équipes de développement que j'ai encadrées, c'était chez Thales, Safran et ArianeGroup (dix
   ingénieurs) ». Les récits ajoutés les 22 et 23/08 (pair reviewing GADIRS, expérience collective
   ArianeGroup) donnent enfin de la matière à cette ligne.
3. **Langages : Python (FastAPI), TypeScript (Next.js, React), C, Node.js** listés. Cohérent avec « en
   JS je ne vaux pas un expert ni une IA qui assiste, mais je connais les principes » à condition de ne
   jamais revendiquer l'expertise : le dossier dit ce qu'il utilise, pas ce qu'il maîtrise seul.

**Cohérent sans réserve** : le craft et le TDD ne sont pas dans le dossier (décision du 17/08, faute de
pratique démontrable), ce qui colle avec « découvert début août » ; la couche d'abstraction LLM « faite
avant d'en connaître le nom canonique » dit la même chose ; GADIRS et MMR portent les récits (CR sur
branche jetable, pair reviewing, vérification contre validation) ; ArianeGroup « encadrement d'une
équipe de dix ingénieurs » porte l'expérience collective ; « arbitrage qualité / délai, nommer la dette
qu'on accepte » porte la chaîne critique sans la nommer ; Go absent des langages, position arrêtée.

## Simulation en direct avec Raichu, premier échange (23/08, interrompue pour /clear)

Raichu jouait Hartland et Albiez, François répondait lui-même. Un seul échange joué avant la pause.

**Question de Hartland** : concrètement, que faites-vous avec des agents, sur le dernier dépôt.

**Réponse de François (telle quelle, à retravailler)** : « Au quotidien, j'utilise BMAD, une suite
d'agents qui jouent les rôles d'une équipe agile complète : design, code, test, review, sécurité. Ça m'a
permis de tenir une cadence sur des chantiers qui demandaient normalement quatre personnes. Mais j'ai
appris la leçon sur le dernier dépôt, stream-interview. Les agents ont généré du code qui passait les
tests. Le problème, c'est qu'ils testaient ce qu'eux avaient codé, une boucle fermée. Quand j'ai lancé
le code en réel, des cas que personne n'avait pensé à couvrir ont explosé. Donc maintenant je fais
différemment. J'ai créé un module TEA dans BMAD justement pour ça : avant que l'agent code, il dessine
les risques en fonction de l'impact. Après, la couverture n'est plus un score, c'est une traçabilité
exigence vers test vers code. C'est lourd en apparence, mais ça ramène la discipline du certifié,
automatisée. »

**Ce qui est bien** : le récit stream-interview est vrai, daté, avec une leçon payée (la boucle fermée :
l'agent teste ce qu'il a codé) ; « la discipline du certifié, automatisée » est la bonne chute, elle
relie les deux mondes.

**Deux points à corriger, relevés pour le verdict** :
1. **L'outil a été nommé deux fois (BMAD)**, contre la consigne arrêtée le 22/08 : décrire le mécanisme,
   jamais le produit. Dire : « une méthode agentique où des agents distincts tiennent les rôles d'une
   équipe, et où le seul canal entre eux, ce sont des documents versionnés ».
2. « Une cadence qui demandait normalement quatre personnes » : un chiffre de productivité, invérifiable,
   qui appelle « et qu'est-ce que ça a multiplié, la dette ou la discipline ». Le remplacer par le fait
   (un dépôt, 167 tests, livré seul) et laisser l'examinateur conclure.

**Relance de Hartland posée, sans réponse encore** : où la boucle s'ouvre dans votre module ? La
traçabilité exigence vers test vers code, d'accord ; qui écrit l'exigence ? Si c'est encore un agent,
vous avez ajouté un étage à la même boucle. Et sur stream-interview, le cas qui a explosé en réel,
lequel, et qui aurait dû l'écrire ?

**À préparer avant de reprendre** : la réponse à cette relance. Piste honnête : l'exigence vient du
cadrage écrit par François (la boucle s'ouvre là), les cas qui ont explosé sur stream-interview sont
documentés dans `projets/stream-interview/knowledge.md` (ponctuation absente, jargon déformé,
fragmentation venue de son propre commit), et celui qui aurait dû les écrire, c'est lui, au cadrage :
c'est exactement ce que le module de risques fait maintenant avant le code.

## Matière nouvelle donnée par François les 23 et 24/08, en préparant le pitch d'ouverture

Le pitch lui-même vit dans `pitch-ouverture-20260824.md` (et en artifact :
https://claude.ai/code/artifact/a2662115-294e-4a47-96d3-737527a1d0fe). Ce qu'il a fait remonter de
nouveau, et qui n'était nulle part avant :

**Les conditions de développement du MMR côté produit (2005-2007), ses premières armes en management.**
La renormalisation sol-bord était déjà au dossier ; ce qui manquait, c'est le reste. Pression
quotidienne de **NATS** (National Air Traffic Services, le contrôle aérien britannique) et d'**Airbus**,
François **garant du coût et du calendrier**. L'acte de management quotidien était la **méthode des
tableaux blancs** : le reste à faire ne s'estimait pas correctement, donc estimation le matin, réalisé
en fin de journée, l'écart visible par tous. C'est le germe de sa chaîne critique d'aujourd'hui (la
pression va sur un écart affiché, pas sur les personnes). Et **Airbus a demandé la colocalisation de
ses équipes** sur ses chaînes de montage et près de son bureau d'études : **négociée, puis refusée
devant le patron des programmes SA** (Systèmes Aéroportés). Sa formule : « c'est dans le bureau des
managers que je défendais l'équipe, pas devant elle ». C'est la meilleure munition de l'axe 2, et elle
a la structure qu'Albiez attend (option écartée, critère, prix).

**CTO à temps partagé, offre construite sur des briques open source** (CRM, BI, outils de réservation
par IA, adaptés et configurés pour des entreprises). Le client achète l'assemblage et la maîtrise, pas
du code propriétaire. Raccord possible avec « Discovering InnerSource » de Hartland (15/12/2025),
**mais à ne pas surjouer** : c'est de l'assemblage de composants, pas des pratiques open source entre
équipes internes. Dit par François : « je ne suis pas encore arrivé au point de pouvoir former des
équipes sur du code partagé ». Ne JAMAIS dire « j'ai fait de l'InnerSource » devant l'auteur de
l'article.

**Publications lues : Matt Pocock** (pas Tom). Dépôt `mattpocock/skills`, le pack le plus installé pour
Claude Code, plus Sand Castle et l'atelier « AI Coding for Real Engineers » (avril 2026). **François a
lu ses posts, il n'a pas testé ses skills** : dire « je lis ce qu'il publie », jamais « j'utilise ses
skills ».

**Le raccord mutation / MC/DC, trouvé par François lui-même le 24/08.** Formulation courte retenue :
« Même origine, le test par fautes : une condition bloquée à vrai, c'est déjà un mutant. La différence :
le MC/DC vérifie que les tests exercent la logique, la mutation vérifie qu'ils s'en aperçoivent. Un
mutant ne meurt que si un test échoue pour de vrai. » C'est la couverture comme révélateur, pas comme
objectif, retrouvée hors certification.

**Le déroulé d'une story de refactoring sur son propre code** (dicté le 23/08 au soir) : branche
dédiée, test rouge d'abord, correctif minimal (un comportement douteux est documenté comme constat,
jamais corrigé en douce), suite complète plus pyflakes, rejeu de mutation incrémental sur les seules
lignes du diff avec tri des survivants comme critère de sortie, rapport de story, MR et fusion
fast-forward après CI verte, consignation datée. À l'oral, dire « journal du projet », jamais
« cerveau ».

**L'ordre du bloc agents a été corrigé par François le 24/08**, sa remarque : le chiffre de mutation
arrivait sans cause, l'histoire était décousue. L'ordre juste est le framework, puis la question
(« est-ce que je fais confiance au code produit, et aux tests produits ? Non. Pas du tout. »), puis la
limite (« je ne vais pas relire tout le code ni tous les tests »), puis la parade (le score de mutation
dans le workflow), et le chiffre en dernier, comme preuve.

**« Vingt-cinq ans de logiciel » est faux et ne doit pas ouvrir** (corrigé par François le 24/08) : le
parcours n'est pas continu, il y a eu les achats et du management IT pur. L'ouverture retenue : « Je
fais du logiciel depuis 1999. Pas en ligne droite. Il y a eu des détours, les achats, du management IT.
Trois temps quand même, et les trois me servent pour ce poste. » Rectifier son propre chiffre à la
baisse fait gagner du crédit devant Albiez ; laisser découvrir le trou en creusant le CV en fait
perdre. **Point ouvert : la période exacte des achats.**

## Le brief de dernière minute du 24/08 (Michel et Pierre, avant l'entretien de 15h)

Quatre informations qui déplacent l'entretien, et qui n'étaient dans aucune des deux simulations.

**Olivier Albiez sera seul, Cédric Hartland ne vient pas.** Tombent : les raccords à son blog (l'IA
multiplicateur, les Conventional Comments, la spirale d'apprentissage) et l'InnerSource. Monte : le
raccord mutation / MC/DC, qui devient la meilleure carte du dossier puisque Albiez vient du
Model-Based Testing chez Smartesting. La communauté garde son sens (signataire des manifestes,
sensible à SoCraTes) ; Matt Pocock beaucoup moins.

**La squad est déjà constituée**, elle grossira avec le temps. Les deux simulations tournaient sur
l'hypothèse inverse : le bloc recrutement n'est plus la question du jour, il sert plus tard. La vraie
question devient arriver comme tech lead dans une équipe qui existe, sur du code qu'on ne connaît pas :
le premier geste n'est pas de recruter, c'est de gagner le droit de dire non sur un diff. Munitions
déjà au dossier : la branche jetable et les CR de la GADIRS, et le senior qui refuse.

**Les tech leads précédents sont partis à cause de la pression du PO et du contexte dans son ensemble.
Ils cherchent un profil paratonnerre.** C'est l'information la plus importante, et elle tombe sur la
munition la plus forte : « la pression s'arrêtait à ma porte » n'est plus une jolie phrase du bloc
Thales, c'est la réponse au besoin. **Ne jamais prononcer le mot paratonnerre** ni « je serai votre
bouclier » : c'est leur mot en interne, le reprendre revient à dire au recruteur ce qu'il cherche.
Réponse préparée si on demande pourquoi il tiendrait là où les autres sont partis : ne pas se vendre
comme quelqu'un qui encaisse mieux, mais dire que ceux qui encaissent seuls finissent par partir, et
que le dispositif fait que la pression arrive sur quelque chose de visible (un écart affiché, un
tampon) et non sur les personnes. Image pour soi seulement : un paratonnerre sans prise de terre brûle
la maison.

**Il cherche une personne, l'expertise technique est déjà dans ses équipes.** Le pitch ne change pas,
la façon de le dire change : appuyer sur les gestes humains (le refus de devenir un manager qui ne
comprend plus son équipe, la pression arrêtée à sa porte, le non devant le patron des programmes, le
tableau blanc, les dix ingénieurs, la communauté qui manque), survoler la stack et l'hexagonale, qui
sont des preuves de légitimité et pas le sujet. Risque du jour : sur-jouer la technique et passer pour
quelqu'un qui vient concurrencer ses experts. Phrase de positionnement si l'occasion vient : « Je ne
viens pas être le meilleur technicien de la pièce. Vous les avez déjà. Je viens faire en sorte qu'ils
se relisent, qu'ils se parlent, et que ça tienne quand le calendrier serre. »

**Il est friand de pair et de mob, et les met en place selon le besoin.** Le « selon le besoin » est
le signal : il n'est pas zélote, il veut le critère. Vécu à servir : le pair reviewing des exigences
sur la GADIRS, et l'expérience collective d'ArianeGroup avec sa limite nommée par soi-même (le clavier
ne tournait pas). Vocabulaire : dans un mob il n'y a pas de relecteur, il y a un navigateur et un
clavier qui tourne ; les trois piliers sont ceux de Woody Zuill.

**Les drivers d'apprentissage de François, avec ses mots** (dit le 24/08) : l'apprentissage permanent,
découvrir de nouvelles pratiques, les mettre en place, et partager ses retours en interne. Le troisième
temps est celui que la plupart des candidats n'ont pas, et « standardiser les pratiques de
développement entre équipes » est littéralement l'un des trois axes de la mission d'Olivier : son
driver personnel est le travail d'Olivier, à montrer par le vécu et surtout pas à énoncer ainsi.
Preuves : pratiques déployées en multi-entités chez Safran jusqu'à MTU Brême, formation des équipes et
des fournisseurs à la DO-178, ISAE-SUPAERO repris en 2012, et le cycle complet rejoué en trois semaines
sur le craft. Limite à nommer soi-même : seul aujourd'hui, le partage en interne n'a plus d'interne.

## La stratégie de test dans le framework agentique, formulée le 24/08 (axe 3)

Question de François avant l'entretien : quelle stratégie de test je choisis, sur mon framework. La
réponse, dans l'ordre où elle se raconte, et **jamais en ouvrant par « je ne pilote pas par un
pourcentage »**, que la GADIRS contredirait aussitôt.

1. **Les risques avant le code.** Avant qu'un agent écrive, il dessine les risques en fonction de
   l'impact. C'est ça qui décide où va la preuve, pas un pourcentage à atteindre.
2. **La traçabilité, pas le score.** Exigence, test, code : ce qui n'est pas couvert est soit un test
   manquant, soit une exigence manquante. Le raisonnement de la certification, automatisé. Le chiffre
   est une conséquence.
3. **Deux régimes**, parce qu'on ne vérifie pas de la même façon un composant déterministe et un
   composant probabiliste : tests classiques d'un côté, évaluation continue sur jeu de référence de
   l'autre.
4. **Le critère de sortie est le tri des survivants de mutation sur le diff**, pas un seuil. Chaque
   survivant réel est tué par un test ou justifié en une ligne prouvée.
5. **La faiblesse nommée avant qu'on la trouve** : l'agent teste ce qu'il a codé, c'est une boucle
   fermée. Ce qui l'ouvre, c'est que l'exigence vient de François, au cadrage. C'est le seul endroit
   où un humain écrit ce que le système doit faire, et c'est précisément ce qui a manqué sur
   stream-interview.

Sur Matt Pocock : son `/tdd` va dans le même sens, mais François ne l'a pas testé. Dire « je lis ce
qu'il publie », jamais « je m'en sers ».

## Quatre idiomes JavaScript, en artifact (24/08)

https://claude.ai/code/artifact/0ae7fb63-4d44-4d85-b011-9d5877073960 : le `this` perdu dans un
callback, `forEach` avec `async` qui n'attend rien, la fermeture qui capture la mauvaise variable
(`var` contre `let`), et la mutation d'un objet passé en paramètre. Pour chacun, le code qui casse,
celui qui tient, et pourquoi la lecture ne suffit pas. **Le point commun, qui est la réponse** : aucun
n'est un défaut de conception, et le linter n'en attrape qu'un sur quatre de façon fiable. C'est ce qui
justifie « ce code est relu aussi par quelqu'un qui l'écrit tous les jours, pas seulement par moi ».
