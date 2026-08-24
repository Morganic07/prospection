# Pitch de présentation, entretien du lundi 2026-08-24 15h (Cédric Hartland et Olivier Albiez)

> Réponse à « présentez-vous ». Deux à trois minutes, parcours couvert dans l'ordre du dossier de
> compétences envoyé le 17/08, et pour chaque étape ce que j'en remets en œuvre dans la mission :
> un tech lead software qui accompagne une squad (conception, stratégie de test, tenue sous pression,
> montée en compétences). Version du 23/08 au soir, remplace le pitch « craft » du même jour.

## 1. Le pitch, à dire tel quel (version parlée, environ 2 min 45)

> **Ce qui me fait avancer, c'est d'en apprendre plus sur moi.** Et ça passe par les autres. Je me mets
> en situation difficile, au bord de la falaise, parce que c'est là que je vois ce que je vaux. Et plus
> je me connais, mieux je lis les gens avec qui je travaille.
>
> Un exemple de ce week-end. J'ai lancé une mesure de mutation sur mon propre code. Elle a attrapé mes
> tests trop lâches, deux fois dans la même soirée. J'ai appris que je me relisais moins bien que je le
> croyais.
>
> **Mon parcours, c'est trois fois cette histoire-là.** Je fais du logiciel depuis 1999, pas en ligne
> droite : il y a eu des détours, les achats, du management IT.
>
> **Je commence chez Thales, en 99.** Huit ans de C embarqué critique. Le MMR, un récepteur d'aide à
> l'atterrissage. DO-178B, niveau DAL A, le plus critique. J'ai défendu le dossier de certification
> devant l'EASA, à Cologne. Les déviations comprises. Une déviation, c'est un écart qu'on assume
> devant une autorité qui peut dire non. J'y apprends à décider quel niveau de preuve va où.
>
> Ensuite le produit, de 2005 à 2007. Mes premières armes en management. La norme sol-bord change en
> pleine route, sur du DAL A déjà prouvé. Analyse d'impact, pas de page blanche. Et NATS et Airbus sur
> le dos, tous les jours. Moi, garant du coût et du calendrier. Mon outil, c'était le tableau blanc.
> Estimation le matin, réalisé le soir, l'écart visible par tous. Parce qu'on ne savait pas estimer le
> reste à faire. Le jour où Airbus a voulu mes équipes sur ses chaînes de montage, j'ai négocié. Puis
> j'ai dit non, devant le patron des programmes. La pression s'arrêtait à ma porte.
>
> **Deuxième temps, Safran puis ArianeGroup.** Je passe côté programme, sans lâcher le code. La
> GADIRS, la centrale inertielle de l'A400M. J'y fais entrer de l'itératif dans du certifié. Le code
> maquette sorti de la spec était inutilisable. J'ai tranché un redesign, en acceptant la dette
> documentaire. Et j'ai mis l'effort sur les interfaces, là où une erreur coûte le plus. Ensuite dix
> ingénieurs sur Ariane 6. Et en 2012, en plein management, je reprends un diplôme à l'ISAE-SUPAERO.
> Parce que je refusais d'être un manager qui ne comprend plus son équipe.
>
> **Troisième temps. Depuis deux ans, je code à plein temps. Avec des agents.** Je spécifie, je relis,
> je refuse. Un SaaS en production, que je déploie moi-même. Du serving de modèles chez un éditeur
> cyber, avec une couche qui rend le moteur interchangeable.
>
> Je travaille avec un framework que j'enrichis et que je modifie. Et la question arrive tout de suite.
> Est-ce que je fais confiance au code produit ? Et aux tests produits ? Non. Pas du tout. Mais je ne
> vais pas relire tout le code. Ni tous les tests. Alors j'explore. Et j'ai mis le score de mutation
> dans le workflow. On casse le code exprès, et on regarde ce qui reste vert. Ce week-end, sur un dépôt
> client, je suis passé de 60 à 96 pour cent. Une suite verte ne me suffit plus.
>
> Et comme CTO à temps partagé, je monte des offres sur des briques open source. Le client n'achète
> pas du code. Il achète l'assemblage et la maîtrise.
>
> J'améliore tout ça avec un framework que je construis, et en lisant ceux qui creusent le sujet, Matt
> Pocock par exemple. Ce qui me manque, c'est la communauté. C'est ce que je rejoins avec Devoteam.
>
> **Ce que je viens faire chez vous, c'est la rencontre des trois.** La discipline de preuve.
> L'arbitrage sous pression, avec le calendrier à mon nom. Et deux ans d'agents au quotidien. Le mot craft, je l'ai pris il y a trois
> semaines, en lisant votre fiche. Il met des mots sur ces années-là. En DO-178, la discipline était
> une exigence. Le craft, c'est la même discipline, choisie.

**Pourquoi l'ouverture ne dit plus « vingt-cinq ans » (corrigé par François le 24/08)** : le parcours
n'est pas continu, il y a eu les achats et du management IT pur. Rectifier son propre chiffre à la
baisse devant Albiez fait gagner du crédit ; le laisser découvrir le trou en creusant le CV en fait
perdre. Ça ne contredit pas le dossier envoyé (« 25 ans d'ingénierie logicielle »), ça le précise. Si
le chiffre net est demandé : treize ans de logiciel certifié entre 1999 et 2012, plus deux ans à plein
temps depuis 2024. **Point ouvert** : la période exacte des achats, à faire dire par François.

**Chute alternative pour ce bloc**, si on veut finir plus haut : « La confiance, je ne la donne pas.
Je la mesure. » Elle est plus forte, mais elle recouvre la réponse préparée à « ce code est-il du clean
code ? ». Ne pas la dire deux fois : soit ici, soit là.

**L'ouverture est un pari, tenu par une règle** (choix de François le 24/08) : ouvrir sur qui il est
plutôt que sur son CV, parce qu'ils cherchent une personne. Trois phrases d'introspection au maximum,
puis le fait concret. Albiez est ex-Smartesting, très concret ; passé vingt secondes sans preuve, il
creuse dans le vide et ça bascule côté développement personnel. Ne pas filer l'image de la falaise : la
poser et passer. Le pivot « mon parcours, c'est trois fois cette histoire-là » transforme le CV en
démonstration au lieu d'une liste.

**Règles de diction** (demandées par François le 24/08) : phrases courtes, une idée par phrase. Les
points valent des respirations : les tenir, ne pas enchaîner. Ce qui a été coupé de la version longue
et qui reste disponible si on creuse : le moteur documentaire et ses 1 400 questions, le déroulé de
story de refactoring (section 8), le détail des briques open source, la formation des équipes
fournisseurs sur la GADIRS.

## 2. Ce que chaque bloc met en œuvre pour la mission (pour toi, pas à réciter)

| Bloc du parcours | Ce qu'il prouve | Axe de la mission qu'il sert |
|---|---|---|
| MMR, DAL A, déviations devant l'EASA | décider le niveau de preuve, le défendre | axe 3 tests, critère bloquant de couverture |
| MMR produit : norme sol-bord qui change sur du DAL A prouvé | analyse d'impact sur du logiciel certifié, pas de réécriture | axe 3, et le sujet radar de 5 M de lignes (on ne refait pas, on instruit l'impact) |
| NATS et Airbus au quotidien, garant coût et calendrier, colocalisation négociée puis refusée devant le patron des programmes SA, équipe défendue chez les managers | tenir des acteurs aux intérêts divergents sous contrainte de délai ; la pression s'arrête au lead | axe 2 « écosystèmes pressurisants », mot pour mot |
| Tableau blanc quotidien : estimation le matin, réalisé le soir | le reste à faire rendu visible quand on ne sait pas l'estimer ; la pression va sur un écart affiché, pas sur les personnes | axe 2, et le germe de la chaîne critique (tampon visible) |
| GADIRS : itératif en certifié, standards remontés des débriefs, redesign tranché | arbitrer qualité / délai, nommer la dette, accompagner une équipe vers une nouvelle façon de faire | axes 1 et 2, phrase d'Albiez « pas de choix, pas de design » |
| SCADE / Simulink | confiance dans du code qu'on n'a pas écrit, depuis 2009 | fil directeur vers les agents |
| Ariane 6, dix ingénieurs | encadrement direct | axe 2 |
| ISAE-SUPAERO en 2012 | apprendre en cours de carrière, la preuve et non le discours | axe 1 |
| SaaS, serving LLM, moteur documentaire | conception, hexagonale, deux régimes de test, évaluation mesurée | fiche de poste (conception, tests) |
| Mutation 60 à 96 % | la preuve qu'une suite verte ne suffit pas | axe 3, et la dette notée par le jury simulé |
| Craft découvert début août | honnête, et retourné en force | les deux hommes du craft en face |
| Framework, publications (Matt Pocock), la communauté qui manque | j'améliore la génération seul, je viens chercher les pairs | manifeste : « une communauté de professionnels » ; raccord avec SoCraTes et le blog de Hartland |

## 3. Version courte (45 secondes), si on demande « en deux mots »

> Huit ans de logiciel embarqué certifié chez Thales, jusqu'au DAL A devant l'EASA, puis le produit sous
> la pression quotidienne de NATS et d'Airbus, garant du coût et du calendrier. Quinze ans côté
> programme chez Safran et ArianeGroup sans lâcher le code : la GADIRS de l'A400M en itératif, dix
> ingénieurs sur Ariane 6, un diplôme de l'ISAE-SUPAERO repris en 2012. Depuis deux ans je code à plein
> temps avec des agents : un SaaS en production, du serving de modèles sur site en hexagonale, et ce
> week-end un score de mutation passé de 60 à 96 pour cent sur un dépôt client. J'améliore cette
> génération par un framework que je construis, nourri des publications de gens comme Matt Pocock ; ce
> qui me manque, c'est la communauté, et c'est ce que je rejoins avec Devoteam. Ce que je viens faire ici, c'est tenir la même discipline de preuve,
> choisie cette fois, dans une squad qui produit du code avec des agents.

## 4. Les chiffres à avoir en tête, et rien d'autre

| Chiffre | Ce que c'est |
|---|---|
| 25 ans | ingénierie logicielle, 1999 à aujourd'hui |
| 8 ans | embarqué critique chez Thales (1999-2007), dont le logiciel MMR 1999-2005 |
| 13 ans | logiciel certifié (1999-2012) si on demande, jamais « quinze » |
| 2009-2012 | GADIRS, responsable métier logiciel critique |
| 2005-2007 | MMR côté produit : NATS et Airbus, coût et calendrier à mon nom |
| 10 | ingénieurs encadrés, Ariane 6 |
| 1 400 | questions du protocole d'évaluation du moteur documentaire |
| 60 à 96 % | score de mutation, dépôt client iTrust, une journée |
| 100 % MC/DC | critère d'arrêt imposé en DAL A, pas choisi |

## 5. Les cinq pièges des trois premières minutes

1. Ne jamais nommer l'outil agentique. Décrire le mécanisme : des agents distincts tiennent les rôles
   d'une équipe, et le seul canal entre eux, ce sont des documents versionnés.
2. Ne jamais dire « je ne code pas ». Le verbe du dossier est « je code à plein temps, avec des agents ».
3. Ne pas dire « full stack », ni TDD, ni « accompagnement de pratiques » chez ORPI ou Cronite : je
   forme, je n'ai pas installé de pratiques. Les équipes de dev encadrées, c'est Thales, Safran, Ariane.
4. Un seul aveu, le craft découvert, et il est retourné dans la même phrase. Forums et TDD non installé
   ne sortent que si on les demande.
5. Le SaaS : dire soi-même que le code est généré dès que la slide arrive, sans parler
   d'autofinancement ni de Bubble.

## 6. Si on creuse « Matt Pocock »

C'est **Matt**, pas Tom. Éducateur TypeScript, auteur en 2026 du dépôt `mattpocock/skills`, le pack de
compétences le plus installé pour Claude Code (plus de 170 000 étoiles GitHub en juillet 2026) : `/tdd`,
`/diagnose` (débogage systématique), `/grill-with-docs` (raffinement du modèle de domaine), plus Sand
Castle, un framework TypeScript pour orchestrer des agents de code en parallèle dans des bacs à sable.
Son atelier « AI Coding for Real Engineers » (AI Engineer 2026, avril) défend la même thèse que la
tienne : du TDD et une discipline d'ingénierie appliqués aux agents, contre le vibe coding.

**Ce qui est vrai chez toi (dit le 23/08) : tu as lu ses posts, pas testé ses skills.** Donc à l'oral :
« je lis ce qu'il publie » et jamais « j'utilise ses skills ». Si on demande « vous les avez essayés ? »,
la réponse est non, avec la raison honnête : tu construis le tien, et tu lis les autres pour le
confronter. C'est exactement la phrase d'avant sur la communauté qui manque.

## 7. Ajout de François le 23/08 au soir : les conditions de développement du MMR

Dit par lui : problème d'interopérabilité sol-bord (la renormalisation en cours de développement, déjà
dans le dossier), expérience de management, défendre les équipes dans le bureau des managers, le client
Airbus qui demandait la colocalisation de ses équipes sur les chaînes de montage et près du BE, pression
quotidienne de NATS et d'Airbus, garant du coût et du calendrier. Inséré dans le premier temps du pitch
(2005-2007) et dans le tableau, c'est la matière la plus directe pour l'axe 2.

Confirmé par François le 23/08 au soir : NATS = National Air Traffic Services, le contrôle aérien
britannique. La colocalisation a été **négociée, puis refusée devant le patron des programmes SA**
(Systèmes Aéroportés, à dire en toutes lettres si on demande). C'étaient ses **premières armes** en
management, et l'acte de management quotidien était la **méthode des tableaux blancs** : le reste à
faire ne s'estimait pas correctement, donc estimation le matin, réalisé en fin de journée, l'écart
visible par tous. Si Albiez creuse sur la colocalisation : l'option écartée (accepter, équipe éclatée
entre chaîne de montage, BE et Thales), le critère (tenir coût et calendrier, dont François était
garant, avec une équipe qui se parle), le prix (dire non à son client, devant son propre patron).

## 8. Le déroulé d'une story de refactoring sur mon propre code (ajouté le 23/08 au soir)

C'est la réponse détaillée à « concrètement, comment vous travaillez » (Hartland) ou à la question TDD
d'Albiez. Le pitch n'en porte qu'une phrase ; ce déroulé se sert quand on le demande, étape par étape,
au présent. Vécu le soir même sur le dépôt client.

1. **Branche dédiée par story**, et un worktree git séparé quand une autre session occupe le checkout
   principal.
2. **Test rouge d'abord** : le test qui échoue sur le comportement visé, avant de toucher au code.
   Pour un module de verdict : les listes de tags et la divergence figées ; pour un bug : le cas qui
   le reproduit.
3. **Correctif minimal**, sans élargir le périmètre. Un comportement douteux découvert en route est
   documenté comme constat, jamais corrigé en douce.
4. **Suite complète** hors bout en bout (environ 1 650 tests, 26 secondes) plus pyflakes.
5. **Rejeu de mutation incrémental** sur les fonctions touchées, sous plafond mémoire, et lecture des
   seuls mutants posés sur les lignes du diff. **Chaque survivant réel est tué par un test ajouté ou
   justifié en une ligne prouvée** (équivalent, bruit de log). C'est le critère de sortie, pas un
   seuil chiffré. Ce rejeu a attrapé mes propres tests trop lâches deux fois dans la même soirée.
6. **Rapport de story** : le changement, la preuve, le score.
7. **Merge request, CI sur runner, fusion fast-forward dans main seulement après CI verte.** Détail à
   garder pour soi sauf question : pas de jeton d'API sur la machine, la MR est créée par options de
   push, et c'est voulu.
8. **Consignation dans le journal du projet** : ce qui a été décidé et pourquoi, daté. À l'oral, dire
   « journal du projet » ou « journal de bord », jamais « cerveau ».

**Pourquoi ce déroulé porte devant ces deux-là** : le test rouge d'abord est du TDD montré, pas
revendiqué ; « documenté comme constat, pas corrigé en douce » est une discipline de périmètre qu'un
coach reconnaît ; le critère de sortie par tri des survivants répond au « quel autre schéma en prenant
du recul » ; et « mes propres tests trop lâches, deux fois ce soir » est le meilleur aveu du dossier,
parce que c'est l'outil qui l'a trouvé, pas l'humilité.

**Le piège** : ne pas le réciter d'un bloc. Servir les étapes 2, 5 et la chute ; le reste vient si on
creuse.

## 9. CTO à temps partagé et open source : le raccord InnerSource (ajouté le 24/08)

Le fait : CTO à temps partagé (NocodeIA+), proposition de valeur construite sur des briques open
source (CRM, BI, outils de réservation par IA), adaptées et configurées pour des entreprises. Le
client achète l'assemblage, l'intégration et la maîtrise, pas du code propriétaire.

Le raccord : Hartland a écrit « Discovering InnerSource » (15/12/2025). Si le sujet vient, la
formulation qui tient :

> L'open source, je le pratique du côté de celui qui assemble : la doc qui fait foi, le code lisible
> par des gens qu'on ne connaît pas, la contribution qu'on accepte ou qu'on refuse. L'InnerSource,
> c'est ces mécaniques ramenées dans l'entreprise, et je vois pourquoi ça répond aux silos : le code
> d'une équipe devient contribuable par les autres. Je n'y suis pas encore : je ne suis pas arrivé au
> point de former des équipes sur du code partagé. C'est une des choses que je viens chercher.

**Trois précautions** :
- Ne JAMAIS dire « j'ai fait de l'InnerSource » : c'est de l'assemblage de composants, pas des
  pratiques open source appliquées entre équipes internes. Hartland a écrit l'article, il corrigera.
- L'aveu « pas encore au point de former des équipes sur du code partagé » ne sort que si on creuse ;
  c'est un bon aveu (il finit sur ce qu'il vient chercher), mais c'en est un de plus, et la règle
  reste un seul aveu offert.
- La réservation par IA est un sujet travaillé avec Morgane : ne pas le mentionner à l'oral, hors
  sujet pour un entretien craft.

## 10. Mutation et MC/DC : le raccord (ajouté le 24/08, version courte)

Si on creuse le score de mutation, servir :

> Le score de mutation m'a rappelé le MC/DC. Même origine, le test par fautes : une condition bloquée
> à vrai, c'est déjà un mutant. La différence : le MC/DC vérifie que les tests exercent la logique, la
> mutation vérifie qu'ils s'en aperçoivent. Un mutant ne meurt que si un test échoue pour de vrai.

C'est le raisonnement de la certification retrouvé : la couverture comme révélateur, pas comme objectif.

## 11. Deux informations du 24/08, avant l'entretien

**Olivier Albiez sera seul**, Cédric Hartland n'est pas là. Tombent : les raccords à son blog (l'IA
multiplicateur, les Conventional Comments, la spirale d'apprentissage) et l'InnerSource. Monte : le
raccord mutation / MC/DC, qui devient la meilleure carte du dossier, Albiez venant du Model-Based
Testing chez Smartesting. La communauté garde son sens (signataire des manifestes, sensible à
SoCraTes) ; Matt Pocock, beaucoup moins.

**La squad est déjà constituée et grossira avec le temps.** Les deux simulations tournaient sur
l'hypothèse inverse : le bloc recrutement (« cinq ou six, pas huit », le candidat qu'on fait relire
plutôt que coder) n'est plus la question du jour, il sert quand la squad grossira. La vraie question
devient **arriver comme tech lead dans une équipe qui existe, sur du code qu'on ne connaît pas** :
le premier geste n'est pas de recruter, c'est de gagner le droit de dire non sur un diff. Les deux
munitions taillées pour ça sont déjà au dossier : la **branche jetable et les Change Requests** de la
GADIRS, et le **senior qui refuse**. La question type d'Albiez « ils doivent changer d'architecture et
ils ne la connaissent pas, que fais-tu ? » passe en tête de liste.

## 12. Pourquoi les tech leads précédents sont partis (24/08, avant l'entretien)

**La pression du PO et le contexte dans son ensemble. Ils cherchent un profil paratonnerre.**

C'est l'information la plus importante du dossier, et elle tombe exactement sur la munition la plus
forte : « la pression s'arrêtait à ma porte » n'est plus une jolie phrase du bloc Thales, c'est la
réponse au besoin. La poser dans le pitch, sans ralentir, et se taire après.

**Ne jamais prononcer le mot paratonnerre**, ni « je serai votre bouclier ». C'est leur mot, en
interne. Le reprendre revient à dire au recruteur ce qu'il cherche, l'erreur déjà relevée en
simulation (« parce que vous ne cherchez pas des mains »). On le montre, on ne l'annonce pas.

**Si Olivier demande pourquoi François tiendrait là où les autres sont partis**, ne pas se vendre
comme quelqu'un qui encaisse mieux :

> Je ne vais pas vous dire que j'encaisse mieux. Ceux qui encaissent seuls finissent par partir, c'est
> ce qui s'est passé. Ce que je fais, c'est que la pression n'arrive pas sur les personnes. Elle arrive
> sur quelque chose de visible : un écart affiché, un tampon qu'on consomme. Sur le MMR c'était un
> tableau blanc, estimation le matin, réalisé le soir, tout le monde le voyait. Le PO ne discute plus
> avec mon ressenti, il discute avec un chiffre. Et quand il faut dire non, je le dis dans son bureau,
> pas devant l'équipe : j'ai dit non à Airbus devant le patron des programmes.

Image à garder pour soi, pas pour lui : un paratonnerre sans prise de terre brûle la maison. Le
dispositif (tableau blanc, tampon de chaîne critique, dette datée) est la prise de terre.

## 13. Il cherche une personne, pas un expert technique (24/08, dernière info avant l'oral)

L'expertise technique est déjà dans ses équipes. Le pitch ne change pas ; la façon de le dire change.
Et on ne réécrit rien à une heure de l'entretien, un texte refait se dit mal.

**Appuyer, en ralentissant et en laissant un silence après** : « je refusais d'être un manager qui ne
comprend plus son équipe », « la pression s'arrêtait à ma porte », « j'ai dit non, devant le patron des
programmes », le tableau blanc et l'écart visible par tous, les dix ingénieurs, la communauté qui
manque.

**Survoler, sauf question** : la stack du SaaS, le détail du serving, l'hexagonale. Ce sont des preuves
de légitimité, pas le sujet. Le risque du jour est de sur-jouer la technique et de passer pour
quelqu'un qui vient concurrencer ses experts.

**La phrase de positionnement, si l'occasion vient** :

> Je ne viens pas être le meilleur technicien de la pièce. Vous les avez déjà. Je viens faire en sorte
> qu'ils se relisent, qu'ils se parlent, et que ça tienne quand le calendrier serre.

Elle se raccorde à ce qui est déjà préparé : « le craftsman installé, je le recrute, pour l'idiome ».

## 14. Pair et mob : il en est friand, et les met en place selon le besoin (24/08)

Le « selon le besoin » est le vrai signal : **il n'est pas zélote, il veut le critère.** Ni « le mob
tout le temps » ni « le mob jamais ».

**Le vécu à servir** : le **pair reviewing des exigences** sur la GADIRS (pilote qui conduit la revue,
navigateur qui corrige l'exigence en séance, possible parce que l'unité de configuration était
l'exigence dans DOORS et non le document). Le nommer ainsi, jamais « pair programming ». Puis
l'expérience collective d'ArianeGroup, avec la limite nommée par soi-même : ce n'était pas du mob, le
clavier ne tournait pas.

**Vocabulaire** : dans un mob il n'y a pas de « relecteur », il y a un navigateur et un clavier qui
tourne. Les trois piliers (bienveillance, attention, respect) sont ceux de Woody Zuill, à lui
attribuer.

**Le critère** : le mob quand la connaissance est dans une seule tête ou qu'on démarre une
architecture que personne ne connaît, parce qu'on paie une fois ce qu'on paierait dix fois en
reprises. Le pair quand un geste précis doit passer d'une personne à une autre. Ni l'un ni l'autre
quand le travail est parallélisable et le périmètre isolé. Le prix, dit sans se cacher : supprimer la
séance rend une demi-journée, pas une semaine.

## 15. Les drivers d'apprentissage de François, avec ses mots (24/08)

**Dit par lui** : l'apprentissage permanent. Découvrir de nouvelles pratiques, les mettre en place, et
partager ses retours en interne. **Et les rapports interpersonnels : ce qui le fait avancer, ce sont
les gens avec qui il travaille.**

**Et le driver de fond, celui qui tient les autres (dit le 24/08)** : en apprendre plus sur lui-même.
Devant un coach c'est la meilleure chose à dire, à une condition : l'ancrer sur ce qu'il a appris,
sinon ça sonne développement personnel. Le cas prêt, et il est du week-end : « le rejeu de mutation a
attrapé mes propres tests trop lâches, deux fois dans la même soirée. J'ai appris que je me relisais
moins bien que je le croyais. » Quelqu'un qui apprend sur lui-même est quelqu'un de coachable, et
c'est le métier d'Olivier.

Le driver des rapports interpersonnels est le plus important le 24/08, vu ce qu'ils cherchent (une personne, pas un expert
de plus). Il ne se déclare pas, il se prouve : le tableau blanc où l'écart était visible par tous, le
non dit devant le patron des programmes pour que l'équipe ne le prenne pas, le senior pris à part
l'après-midi et pas devant les autres, le pair reviewing où quelqu'un corrige en séance sous le regard
d'un autre. **Le dire avec un de ces gestes derrière, jamais seul** : « les rapports interpersonnels me
font avancer » tout court sonne comme une ligne de CV.

**Le raccord le plus fort du dossier** : « standardiser les pratiques de développement entre équipes »
est littéralement l'un des trois axes de la mission d'Olivier chez CortAIx (source : sa fiche
LinkedIn). Le driver personnel de François est le travail d'Olivier. Ne pas le lui dire ainsi, ce
serait lui apprendre son métier ; le montrer par le vécu.

**Les preuves, dans l'ordre où elles portent** : déploiement de pratiques multi-entités chez Safran,
jusqu'à MTU à Brême ; formation des équipes à la DO-178, fournisseurs compris, parce que la rigueur
devait être tenue au quotidien par ceux qui codaient et non contrôlée en fin de cycle ; l'ISAE-SUPAERO
repris en 2012 en pleine période de management ; et le cycle complet rejoué en trois semaines sur le
craft (découvert le 5 août, formation, SOLID, Gang of Four, deux katas, manifeste signé le 17, mesure
de mutation lancée le soir même de la question qui l'a provoquée).

**La limite à nommer soi-même** : aujourd'hui, seul, le partage en interne n'a plus d'interne. C'est
exactement ce qui manque, et ça rejoint la phrase du pitch sur la communauté. C'est là que la
conviction d'Olivier (bloquer une demi-journée par semaine, l'analogie du pompier) reçoit le
prolongement plus fort : **l'aéronautique a institutionnalisé l'entraînement hors production**, un
pilote fait des heures de simulateur sur des pannes qu'il ne verra jamais, et c'est réglementaire
précisément parce que ce temps sauterait sinon à la première tension de planning. Le vrai sujet n'est
pas d'instaurer le créneau, c'est de le défendre quand le PO débarque : réduction de risque, et si on
le sacrifie, une dette datée.
