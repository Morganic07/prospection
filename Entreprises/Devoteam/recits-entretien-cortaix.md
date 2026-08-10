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

## Le récit maître : la GADIRU chez Safran, DAL A certifiée en itératif

**Il couvre les trois axes à lui seul.** Faits donnés par François :

- Équipement **GADIRU**, chez **Safran**, niveau **DAL A** (le plus critique : défaillance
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
GADIRU contredit la phrase suivante.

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

Contexte : **atelier de développement G4+** chez Safran (définition exacte à préciser par François :
atelier logiciel interne, référentiel, ou génération de calculateur ?).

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
