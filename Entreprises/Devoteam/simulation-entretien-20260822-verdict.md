# Verdict du jury, simulation CortAIx du 2026-08-22

Jury : relecture du transcript complet contre le dossier de préparation (trois axes d'Albiez, critère bloquant sur la couverture, phrase de mise en défaut « pour qu'il y ait du design il faut qu'il y ait du choix », convictions de Hartland, pièges de formulation identifiés). Les citations sont copiées du transcript sans retouche.

## 1. Verdict global

Recruté avec réserve. Les trois axes d'Albiez ont tenu, le critère bloquant de la couverture a été passé dans l'ordre attendu (le régime DAL A d'abord, le sens du chiffre ensuite, l'autre schéma avec Reqtify en troisième détente), la nomenclature des doubles de test était juste, et les deux examinateurs ont crédité une honnêteté qu'ils n'ont pas eu à arracher. La réserve tient à trois choses : la part de code attendue du lead est restée sans réponse et peut tout renverser ; sept aveux en une heure finissent par dessiner un lead sans mains, à bus factor de un, au craft vieux de dix jours ; et le dispositif d'apprentissage de l'axe 1 a été dit avec le ton du vécu (« presque toujours ») alors qu'il n'a jamais tourné avec une équipe humaine.

## 2. Par axe

### Ouverture et agents (Hartland)

Ce qui a tenu. Une journée datée, un dépôt nommé, des chiffres, une leçon payée : « Un import perdu au refactoring levait un NameError avalé par un try-except, invisible à cinq cent soixante tests. Renvoyé, corrigé, et pyflakes ajouté dans la suite. » L'outil n'a jamais été nommé (consigne tenue). La question du multiplicateur a été prise au niveau de l'équipe sans esquiver le niveau individuel : « ce que ça multiplie chez moi, c'est ma capacité à refuser un diff », et le jour sans filet n'a pas été contourné : « Sans ça, sur un dépôt que je ne connais pas, le signe est négatif, chez moi comme chez un senior. » La question retournée sur la part de code est arrivée au bon moment.

Ce qui a flanché. La chute de la toute première réponse : « Une précision pour être net : je ne tape pas le code moi-même, je conduis les agents, et c'est là que je passe mes journées. » Vraie et nécessaire, mais placée en chute elle a recadré tout le récit iTrust en « pas ses mains » et tendu à Hartland sa question la plus dure dans la minute. Deux formulations non relevées par les examinateurs mais qu'un lead craft peut relever : « Je l'ai déployé temporairement sur la prod et fait tourner de bout en bout, parce que le chemin sandbox n'était pas couvert. » s'entend comme « je teste en production faute d'environnement de recette » ; et « relu avant par trois relecteurs indépendants qui en ont invalidé quatre » laisse croire à trois humains quand ce sont des passes d'agents.

### Axe 1, stratégie d'apprentissage (Albiez)

Ce qui a tenu. Un dispositif concret et complet : kata sur leur propre code, ticket nommé en fin de séance, règle de revue datée, test d'architecture. Le signal de réussite est honnête : « Le signal que ça a pris : la règle apparaît en revue sans que je l'aie demandée. » Le critère de choix a été dit : « Le critère, c'est le lundi suivant : qui sait faire quelque chose seul. » Sur Go, exactement ce que le dossier demandait : « Sur Go, je vous le dis net : je ne le pratique pas. Mais le sujet n'est pas Go, c'est désapprendre Java. », avec l'inquiétude nommée : « rien ne signale du Java écrit en Go ».

Ce qui a flanché. La première option écartée était un homme de paille : « L'option écartée, c'est deux jours de cours puis bascule : plus rapide sur le papier, et personne ne sait le faire le lundi. », et Albiez l'a dit : « c'est la plus facile à écarter ». Les deux vraies concurrentes (l'architecte en binôme, laisser l'équipe choisir) ne sont venues qu'à la relance. Ensuite, du vécu prêté à un dispositif jamais joué avec des humains : « presque toujours l'extrait était trop loin de leur douleur » suppose plusieurs itérations avec des équipes ; et « C'est ce que j'ai fait sur le copilote iTrust, un routeur de deux mille huit cents lignes sorti derrière des ports. » mélange la conduite d'agents et l'accompagnement de cinq développeurs. Enfin « Le prix, une heure par semaine et par personne. » est quatre fois en dessous de la conviction d'Albiez (une demi-journée par semaine), sans argument pour expliquer pourquoi si peu.

### Axe 2, pression (Albiez en responsable produit)

Ce qui a tenu. Pas de non, le périmètre avant la qualité, la dette datée : « Ce que je négocie avec vous maintenant, ce n'est pas les tests, c'est le périmètre. » et « couper les tests ne rend pas trois jours, ça les déplace après la démo, chez le client, c'est la mauvaise surprise qu'on fabrique soi-même. » Face à l'équipe, la prise de responsabilité : « La décision est la mienne : si lundi ça casse, c'est mon nom, pas le leur. », l'organisation : « Et personne sur deux fronts : une personne par fonctionnalité, la plus fatiguée en relecture et intégration, pas de week-end. », ce qu'on ne dit pas, le retour daté : « Mardi je reviens dans votre bureau, vous n'en voulez pas, mais je ne peux pas ne pas vous dire ce qui n'a pas été testé, et je demande une itération sans nouveauté. » Trois options écartées avec leur raison, et une chute juste : « Négocier dans votre bureau, c'est la seule où l'équipe voit son lead plaider pour elle, et c'est ça qui retient les gens, pas le résultat de lundi. »

Ce qui a flanché. Le vocabulaire de méthode a été lu comme un bouclier : « Le tampon de fin de chaîne est déjà consommé, c'est pour ça qu'on est dans votre bureau, et je ne le cache à personne. » a déclenché « je ne veux plus entendre parler de tampon ni de chaîne critique ». À la seconde passe, « Compris, trois complètes lundi. » accepte l'ordre sans redire au PO (Product Owner, le responsable produit), dans son bureau, ce que « complète » ne couvrira pas ; c'est dit à l'équipe et promis pour mardi, donc le PO entend un lead qui plie. La question « la semaine d'après, et celle d'encore après » n'a reçu que mardi (rétro, itération sans nouveauté, entretiens individuels) ; rien pour la suivante. La digression GADIRS allonge une réponse déjà longue.

### Axe 3, tests et critère bloquant (Albiez)

Ce qui a tenu. L'ordre exact que le dossier exigeait, le régime d'abord : « Sur la GADIRS, en DAL A, le critère d'arrêt était cent pour cent de MC/DC, et ça ne se discutait pas. Mais le chiffre n'était pas l'objectif, c'était le révélateur », puis les trois explications d'un trou, la modulation par criticité, et la formule qui tranche : « un trou de couverture est une question à instruire, pas un score à remonter ». L'autre schéma est un outil pratiqué, pas une théorie : « Reqtify me disait quelle exigence est vérifiée par quel test, lesquelles sont orphelines, et quand une exigence changeait, quels tests rejouer. L'agile a gagné en vitesse et perdu ça. » Les doubles de test ancrés dans iTrust, la ligne de partage dite : « La ligne, c'est état contre interaction. », celui qu'on évite avec sa raison : « Le mock, celui qui exige une séquence d'appels et échoue sinon, je l'évite : il couple le test à la mécanique interne, et il ne survit pas au refactoring qu'on était en train de faire. », et une leçon vécue : « Une leçon payée : un FakeAgents reproduisait la signature de l'appelant cassé, tests verts sur du code mort. » Le TDD (Test-Driven Development) avec ses deux faces, DHH nommé, et la question retournée sur l'indépendance de vérification.

Ce qui a flanché. « Et pour un test généré par un agent, la seule mesure qui le démasque, c'est le score de mutation. » est une affirmation forte sans pratique derrière, et Albiez l'a marquée : « Le score de mutation, je le garde sous le coude ». Sur le TDD : « Sur le TDD, honnêtement, le cycle strict rouge-vert-refactor, je le remets en route, je ne vous vendrai pas dix ans de rituel. » ; « remettre en route » promet un passé qui n'existe pas (les vecteurs G4+ n'étaient pas du TDD), et Hartland s'en est servi tel quel : « vous venez de nous dire vous-même que le cycle rouge-vert-refactor, vous le remettez en route ». Les deux cartouches les plus fortes de l'axe, le radioaltimètre et vérification contre validation, ne sont jamais sorties alors que c'était leur place.

### Design émergent et craft récent (Hartland)

Ce qui a tenu. Le comportement au moment où on ne sait plus, exactement celui que Michel décrivait : « Cette question, je ne l'ai pas tranchée, je vous donne ce que j'ai vécu. », un cas réel dans les commits, ce qui manque nommé, et la question retournée : « Comment vous tenez un design émergent quand celui qui écrit n'a jamais le contexte complet ? », qui a fait dire à Hartland « votre question est aussi la mienne depuis que je fais travailler des agents sur des récits isolés, et je n'ai pas une réponse dont je sois fier ». Sur le craft, le recoupement a été pris de face : « Vous recoupez juste, et je ne vais pas le maquiller : j'ai découvert le mot craft dans cette fiche de poste, début août, et derrière il y a dix jours de travail, principes objet, SOLID, deux katas, pas une pratique installée. », avec le pivot prévu : « Ce que je découvre, c'est qu'on peut choisir la même discipline sans l'autorité. » et une fin vérifiable : « En mars, ne me croyez pas : regardez si la règle du domaine sort en revue sans moi, et demandez le score de mutation. »

Ce qui a flanché. « Le bus factor, vous avez raison, il est de un. » est une concession entière là où les ADR du dépôt portent le pourquoi des quatorze décisions ; la phrase suivante, « il ne donne pas le pourquoi des arbitrages, qui vit dans mes échanges », cède plus que la réalité. Sur la vallée : « tenir sans autorité, je n'ai pas encore la preuve, c'est ce que mars dira. » puis, dans la même réponse, « un service à moi qui marchait en production, dont j'ai décidé la refonte hexagonale que personne ne me demandait » : c'est précisément une preuve de tenue sans autorité, donnée juste après avoir dit qu'il n'y en avait pas. « un quiz à soixante-dix pour cent et une inversion héritage-composition corrigée deux fois » se sous-vend : un recruteur retient 70 %, pas la correction. Et le score de mutation revient comme vérificateur de mars sans avoir jamais tourné.

### Clôture

Ce qui a tenu. Deux questions et pas dix, la première posée comme un filtre assumé : « Si vous cherchez quelqu'un qui écrit du Java ou du Go tous les jours avec les autres, l'écart est réel, je ne vais pas le combler avec des formulations, et j'aime mieux le savoir ici que l'apprendre dans trois mois. », la seconde sur le rituel dont tout le reste dépend : « qui relit le code, et qui décide de ce qui part en production quand vous n'êtes ni l'un ni l'autre dans la pièce ? ». Olivier a rendu trois crédits explicites : « que vous avez dit je ne pratique pas Go sans qu'on ait à vous l'arracher, que vous m'avez donné vos options écartées avant que je les demande à partir de la deuxième fois, et que la seule question que vous avez posée deux fois est celle qui pouvait vous coûter le poste ».

Ce qui a flanché. Rien de grave. Les deux questions sont chacune accompagnées de leur justification, ce qui les allonge ; une phrase par question suffit, ils sauront pourquoi on la pose.

## 3. Les pièges dans lesquels le candidat est tombé

1. **Solution avec une seule alternative, la plus facile.** « L'option écartée, c'est deux jours de cours puis bascule ». Correction : donner d'abord la vraie concurrente (laisser l'équipe choisir son entrée, ou l'architecte en binôme), le critère qui tranche, et ce qu'on perd ; le cours magistral ne compte pas comme option.

2. **Récitation de méthode dans le bureau du PO.** « Le tampon de fin de chaîne est déjà consommé, c'est pour ça qu'on est dans votre bureau ». Correction : devant un PO qui a un sponsor au téléphone, parler personnes, dates et ce qu'on ne garantit plus ; Goldratt et le tampon se réservent à la question « comment tu planifies ».

3. **Théorie dite comme du vécu.** « presque toujours l'extrait était trop loin de leur douleur » et « C'est ce que j'ai fait sur le copilote iTrust ». Correction : « avec des agents sur iTrust, oui ; avec une équipe, pas encore, et la première chose que je vérifierais si la règle ne sort pas en revue, c'est si l'extrait était assez proche de leur douleur ».

4. **Bluff léger sur le score de mutation**, cité trois fois comme la mesure, sans l'avoir fait tourner : « la seule mesure qui le démasque, c'est le score de mutation », « demandez le score de mutation ». Correction : soit arriver lundi avec un chiffre mesuré sur iTrust, soit dire « c'est la prochaine mesure que j'ajoute, je ne l'ai pas encore ».

5. **Nomenclature glissante sur le TDD.** « je le remets en route » suppose une pratique antérieure, et les vecteurs G4+ n'en étaient pas. Correction : « je le mets en place, depuis dix jours, sur des katas puis sur mon code », sans « re ».

6. **Aveu mal placé, et aveux trop nombreux.** « Une précision pour être net : je ne tape pas le code moi-même » en chute de la première réponse a ouvert le bal, puis « je ne vous vendrai pas dix ans de rituel », « il est de un », « je n'ai pas encore la preuve » sont venus sans qu'on les demande : sept concessions en une heure. Correction : répondre aux aveux qu'on vous demande (Go, TDD, craft), ne pas offrir les autres, et loger « je ne tape pas le code » dans la question sur la part de code, pas en chute du récit iTrust.

7. **Réponses trop longues.** La première réponse d'axe 1 empile kata, ticket, règle de revue, test d'architecture, option écartée, prix et signal en un bloc ; Albiez a dû relancer quatre sous-questions d'un coup pour la déplier. La seconde réponse de pression ajoute la digression GADIRS. Correction : une phrase, un exemple, silence ; c'est lui qui creuse, et un socratique privé de relance entend du prépare.

8. **Acceptation sans contrepartie dite.** « Compris, trois complètes lundi. » Correction : « Compris, trois complètes lundi, et je vous dis maintenant ce que complète ne couvrira pas : les cas d'erreur et la charge sur les deux dernières », en une phrase, dans le bureau, pas mardi.

9. **Pratique discutable livrée sans la nommer** (non relevée par les examinateurs, mais un lead craft peut la relever) : « Je l'ai déployé temporairement sur la prod et fait tourner de bout en bout ». Correction : « le projet n'a pas d'environnement de recette, c'est un écart que j'ai fait inscrire ; en attendant, un déploiement temporaire sur la prod, à heure creuse, était le seul chemin de bout en bout ».

10. **Contradiction interne sur la preuve.** « tenir sans autorité, je n'ai pas encore la preuve » suivi de la refonte hexagonale que personne ne demandait. Correction : « la preuve à petite échelle existe : un service en production que j'ai refondu sans que personne ne le demande ; la preuve à l'échelle d'une squad, c'est mars ».

Nomenclature fausse : aucune relevée. Fake, stub, mock, spy, dummy sont justes et distingués sur la bonne ligne ; MC/DC (Modified Condition/Decision Coverage), DAL A (Design Assurance Level A), DO-178, EASA, DHH, Goldratt, GADIRS/A400M, MMR sont employés correctement ; « treize ans », pas quinze.

## 4. Les pièges tendus et évités (à garder)

- **La phrase de mise en défaut.** À partir de la deuxième réponse à Albiez, chaque décision est venue avec ses options écartées et leur raison, sans qu'il les demande ; il l'a crédité en clôture.
- **L'ouverture sur la couverture.** Le régime DAL A d'abord, jamais « je ne pilote pas par un pourcentage » ; le chiffre comme révélateur ; puis Reqtify comme autre schéma pratiqué. Les trois détentes du critère bloquant dans l'ordre.
- **« Ils se valent » sur les doubles.** Évité : l'un d'eux est nommé comme évité, avec la raison (couplage à la mécanique interne, ne survit pas au refactoring).
- **Le zélote TDD.** Le mal a été dit (exploratoire, perf, legacy sans caractérisation, dommage de conception de DHH) ; pas de fanatique.
- **Le non au PO.** Jamais prononcé ; périmètre d'abord, dette datée, responsabilité prise devant l'équipe.
- **Les vecteurs G4+ présentés comme du TDD.** Évité.
- **Le nom de l'outil agentique.** Jamais prononcé ; « dix récits isolés », « tests d'architecture », « notes de fin de récit » décrivent le mécanisme.
- **Réciter le blog de Hartland.** Évité ; sa thèse n'a été reprise que parce qu'il l'a servie lui-même, et la réponse a enchaîné sur du vécu.
- **Le moment où on ne sait plus.** Nommé (« je ne l'ai pas tranchée »), méthode montrée, question retournée ; Hartland a reconnu ne pas avoir mieux. C'est le comportement que Michel annonçait comme le vrai objet de l'évaluation.
- **Le recoupement craft signé il y a cinq jours.** Pris de face, daté, sans maquillage, avec du vérifiable.
- **« Quinze ans ».** Treize, comme convenu.
- **Promettre SoCraTes, citer « le manifeste d'Uncle Bob », enchaîner les chiffres Google.** Aucun des trois n'est sorti.
- **Esquiver le multiplicateur au niveau individuel.** Pris au niveau de l'équipe puis rapporté à soi sans se dérober.
- **Go.** « je ne le pratique pas » avant qu'on l'arrache, puis le vrai sujet (désapprendre Java).

## 5. Les cinq corrections prioritaires pour lundi, dans l'ordre

1. **Doser et placer les aveux** : répondre à ceux qu'on demande (Go, TDD, craft découvert), ne plus en offrir d'autres, et sortir « je ne tape pas le code moi-même » de la chute du récit iTrust pour le loger dans la question sur la part de code, posée une fois, à la fin.
2. **Raccourcir de moitié** : une phrase, un exemple, se taire ; c'est Albiez qui creuse, et chaque relance qu'on lui laisse est une preuve de plus qu'on n'est pas en train de réciter.
3. **Requalifier l'axe 1** : dire « avec des agents sur iTrust, pas encore avec une équipe », supprimer « presque toujours », et savoir pourquoi une heure par semaine et non une demi-journée (commencer petit pour que le PO ne le coupe pas, puis grandir).
4. **Dans le bureau du PO, zéro mot de méthode** : des personnes, des dates, ce qu'on ne garantit plus, dit sur place au moment d'accepter (« trois complètes lundi, et voici ce que complète ne couvre pas ») ; Goldratt attend la question sur la planification.
5. **Le score de mutation** : le faire tourner ce week-end sur iTrust et arriver avec un chiffre, ou le rétrograder en « prochaine mesure que j'ajoute » ; ne plus le présenter comme « la seule mesure » ni inviter à le demander en mars tant qu'il n'existe pas.

En réserve si le temps le permet : dire « je le mets en place » et non « je le remets en route » ; préparer la phrase sur le déploiement temporaire en prod ; et garder le radioaltimètre et vérification contre validation prêts pour la première relance d'Albiez sur les tests.

## 6. Ce que la simulation n'a pas pu tester

- **La part de code attendue du lead et l'indépendance de vérification** : Hartland a promis les deux réponses et la simulation s'est arrêtée avant. C'est l'inconnue qui peut renverser le verdict, et elle reste entière.
- **La profondeur réelle d'Albiez** : Michel dit que personne n'a touché ses limites ; ici il a relancé au plus deux fois par sujet et a rangé le score de mutation « sous le coude » sans jamais y revenir. Le vrai Albiez y reviendra.
- **L'oral** : pas de durée mesurée, pas d'interruption, pas de silence à tenir. Des réponses de deux cents mots se lisent bien et durent quatre-vingt-dix secondes à voix haute, ce qui est déjà trop pour un socratique.
- **Des pans entiers du dossier** : le radar de cinq millions de lignes, le radioaltimètre, vérification contre validation, DDD, les design patterns, le polymorphisme, les forums et SoCraTes, la maintenabilité du SaaS généré, « qu'est-ce que tu as adopté et écarté ». Ils n'ont été ni posés ni placés ; leur effet reste à mesurer.
- **La véracité fine des détails iTrust** (le récit Postgres, le FakeAgents, la fonction de normalisation) : le jury les a pris pour vrais ; un examinateur qui connaît le code les ferait préciser.
- **La grille réelle** : elle n'est pas connue, la simulation a inféré les critères depuis le rapport de Michel et les profils publics. Les trois crédits d'Olivier en clôture sont ceux d'un Albiez simulé, pas du vrai.
- **La suite** : le retour Devoteam dans la semaine, et ce que Hartland et Albiez se disent en sortant, dépendent d'une réponse que la simulation n'a pas produite.
