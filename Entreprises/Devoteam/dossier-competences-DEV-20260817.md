# Dossier de compétences de François PINA
## Version « développement applicatif », pour Pierre Beauval (Devoteam Creative Tech)

> Recentrage demandé par Michel Kettenhoven le 11/08, dû le 17/08. Remplace, pour la mission
> THALES CortAIx, la version « Architecte IA & CTO » du 30/07, qui raconte un profil dirigeant
> orienté IA là où le client cherche un tech lead software qui accompagne une squad.
> Registre client-facing. Clients anonymisés selon la convention du dossier d'origine.

---

## Titre

**Développeur et architecte logiciel, tech lead**
25 ans d'ingénierie logicielle, du temps réel embarqué certifié aux applications web en production.
Aujourd'hui : conception, architecture et accompagnement d'équipes de développement.

## Accroche

J'ai commencé par huit ans de développement embarqué critique, j'ai piloté des programmes pendant
une dizaine d'années sans lâcher le code, et je développe à plein temps depuis deux ans. En 2012,
en pleine période de management, j'ai repris une formation diplômante à l'ISAE-SUPAERO en
développement logiciel embarqué, parce que je refusais de devenir un manager qui ne comprend plus
ce que fait son équipe.

Ce que j'apporte à une squad : la conception, l'architecture, la stratégie de test, et la capacité
à faire progresser une équipe par les décisions prises devant elle plutôt que par des sessions à
part.

---

## Ce que je fais dans une équipe

- **Conception et architecture** : découpage, isolation du métier, frontières explicites entre le
  cœur et l'infrastructure, revue des choix avant l'écriture du code.
- **Stratégie de test** : décider quel niveau de preuve va où, en fonction de ce que coûte une
  erreur, et savoir défendre ce choix.
- **Arbitrage** : tenir la qualité et le délai ensemble, nommer la dette qu'on accepte et l'endroit
  où on la place.
- **Transmission** : formateur en exercice auprès d'équipes de développement, encadrement direct
  d'une équipe d'ingénieurs de dix personnes.

---

## Réalisations

### 1. SaaS de prospection B2B : conception et développement complets, en production

**Contexte.** Produit en propre : plateforme de prospection et de recrutement assistée par IA,
utilisateurs payants, exploitée en continu.

**Ce que j'ai construit.**
- **Front** : Next.js 15 (App Router), React 18, TypeScript, Tailwind, authentification déléguée,
  ORM avec migrations versionnées, internationalisation français et anglais, supervision des
  erreurs en production. Tests unitaires sur les composants du produit.
- **Back** : API Node.js/Express, traitement asynchrone par files de messages (BullMQ/Redis),
  workers et tâches planifiées, MongoDB, stockage objet, facturation et calcul de commissions,
  observabilité des appels aux modèles de langage.
- **Exploitation** : déploiement et exploitation par mes soins (nginx, gestionnaire de processus,
  reverse proxy, certificats).

**Ce qui vaut d'être raconté.** Une migration du CRM d'une base tierce vers MongoDB a provoqué des
régressions critiques en production, corrigées dans la foulée. Le récit intéressant n'est pas
l'architecture cible, c'est ce qui a cassé et comment on l'a repris.

### 2. Serving de modèles de langage sur site : éditeur cybersécurité

**Contexte.** Remplacer une API propriétaire par une solution hébergée chez le client, pour une
trentaine d'utilisateurs quotidiens.

**Conception.** Une couche d'abstraction rend le moteur interchangeable : le code applicatif ne
connaît pas le modèle qu'il appelle. C'est une séparation entre un cœur stable et un adaptateur
instable, faite avant d'en connaître le nom canonique. Routage par criticité, avec escalade vers
un modèle plus puissant sur les cas complexes.

**Test.** Deux régimes distincts, parce qu'on ne vérifie pas de la même façon un composant
déterministe et un composant probabiliste : tests classiques d'un côté, pipeline d'évaluation
continue de l'autre.

**Résultat.** Performance équivalente à l'API propriétaire, coût total divisé par cinq.

### 3. Moteur de recherche documentaire souverain : administration centrale

**Contexte.** Retrouver la bonne fiche parmi une base documentaire, à partir d'une question en
langage naturel, sans aucun appel externe.

**Ce que le projet démontre, côté ingénierie.** Un protocole d'évaluation sur plus de 1 400
questions, avec tests de significativité et protection contre les fuites de données entre jeu de
mise au point et jeu d'évaluation. C'est une stratégie de test appliquée à un composant dont on ne
peut pas prédire la sortie.

**Résultat.** Gain de précision mesuré face aux approches classiques, temps de réponse sous
200 ms, arbitrage qualité contre latence tranché avec des chiffres.

### 4. Copilote de parsing de logs de sécurité : acteur de cybersécurité

**Contexte.** Industrialiser la prise en charge de nouveaux formats de logs sans réécrire une
grammaire à chaque fois.

**Conception.** Génération assistée, validation dans un bac à sable isolé, puis boucle de
correction automatique sur les cas en échec. Le cœur du dispositif est le harnais de vérification,
pas le générateur.

### 5. MMR, Multi-Mode Receiver (Thales, 1999-2007) : certification DO-178B DAL A

**Contexte.** Récepteur multimode d'aide à l'atterrissage, aéronefs civils et militaires. Charge du
logiciel embarqué de 1999 à 2005, puis du produit de 2005 à 2007.

**La preuve.** Certification DO-178B au niveau DAL A, le plus critique. Dossier de certification et
déviations défendus devant l'EASA à Cologne. Une déviation est un écart au référentiel que l'on
assume et que l'on justifie devant une autorité qui peut refuser.

**Le passage difficile.** La renormalisation de l'interopérabilité air-sol et son impact sur le
développement logiciel : une norme externe qui change en cours de développement, sur un produit au
niveau de criticité maximal, et l'analyse d'impact à conduire sur du logiciel déjà écrit et déjà
prouvé.

**Livrables.** Certification obtenue, déviations argumentées et acceptées, spécifications MOPS
d'interopérabilité air-sol co-rédigées, brevet US 20020041203 A1.

### 6. Programme GADIRS, A400M (2009-2012) : le cadre méthodologique arbitré

**Contexte.** Développement du GADIRS (GNSS Air Data Inertial Reference System) pour l'A400M, au poste de responsable métier logiciel critique, sous contrainte simultanée de qualité et de délai.

**Ce que j'ai mis en place.** Une modification du cadre méthodologique pour introduire de
l'agilité dans un développement certifié. Des standards créés puis enrichis par les débriefs
d'équipe, vérifiés au plus tard lors des revues de conception. Certaines fonctions applicatives
étaient générées depuis des modèles SCADE et Simulink (model based design).

**Ce que je portais.** La tenue des jalons programme. Le plan de sous-traitance produit en propre,
et une contribution aux plans de développement, de validation et de gestion de configuration.

**La décision.** Le code maquette issu de la spécification de haut niveau s'est révélé
inutilisable. Il a fallu trancher pour une phase de redesign après la revue intermédiaire, en
acceptant la dette documentaire qu'elle générait sur la conception.

**Ce qui a rendu la décision tenable.** Un effort concentré sur les interfaces entre fonctions,
avec un outil centralisé de génération des interfaces avec les fournisseurs, qui anticipe les
problèmes de version entre composants logiciels. La dette a été placée là où elle se rattrape,
l'effort là où une erreur coûte le plus cher, à l'intégration.

---

## Parcours

- **Indépendant** (2024-2026) : conception et développement d'applications et de systèmes à base de
  modèles de langage, en production. Formateur auprès d'équipes de développement.
- **ArianeGroup** (2016-2023) : programme Ariane 6, sous-systèmes critiques, encadrement d'une
  équipe de dix ingénieurs, contexte build-to-spec.
- **Safran Electronics & Defense** (2007-2016) : programmes de navigation inertielle et
  calculateurs embarqués, dont GADIRS pour l'A400M. Insourcing d'une activité de développement
  logiciel, portefeuille de cinq projets, pratiques agiles.
- **Thales** (1999-2007) : développement logiciel embarqué en C (système d'atterrissage
  micro-ondes), puis management de ligne de produits. Co-rédaction de spécifications
  d'interopérabilité air-sol. Brevet US 20020041203 A1.

## Compétences

| Domaine | Détail |
|---|---|
| Langages | C embarqué temps réel (origine), Python, TypeScript et JavaScript |
| Back | FastAPI, Node.js et Express, files de messages et workers, REST, MongoDB, SQL |
| Front | Next.js et React, TypeScript, Tailwind, internationalisation, tests de composants |
| Conception | Architecture hexagonale (ports et adaptateurs), isolation du métier, conception orientée objet, patterns comme vocabulaire d'intention |
| Test et qualité | Stratégie de test par criticité, non-régression, protocoles d'évaluation mesurés, revue de conception |
| Plateforme | Docker, Kubernetes (cluster durci : RBAC, politiques réseau, admission restreinte), nginx en frontal, Traefik en Ingress, GitOps avec ArgoCD, Linux |
| Systèmes critiques | Cycle en V et jalons de revue, traçabilité, qualification, gestion d'interfaces et de configuration |
| IA appliquée | Serving de modèles sur site, RAG, agents, évaluation continue, observabilité des appels |

## Formation

- **emlyon business school** (2023-2024) : Titre Dirigeant RNCP
- **ISAE-SUPAERO** (2012-2013) : Développement logiciel embarqué
- **École Centrale de Nantes** (1995-1996) : Ingénieur, Automatique
- **ESIGÉLEC** (1992-1995) : Ingénieur, Systèmes électriques
- Certifications : PMP (PMI), Supervised Machine Learning (Stanford Online), Embedded software
  development (ENSTA Paris)

## Langues

Français (natif), anglais (professionnel), italien et portugais (notions), espagnol (élémentaire)

---

## Notes internes, à ne pas transmettre

- **Relecture de François, 17/08, appliquée** : slide de formation supprimée (ses publics ne sont
  pas des développeurs : dentistes, directions informatiques), mention descendue en une ligne de
  compétences ; slide MMR ajoutée ; model based design SCADE et Simulink ajouté au GADIRS, avec les
  jalons programme et les plans ; nginx et Traefik nommés dans leur chaîne ; em-dash purgés du pptx
  hérité du 30/07. Hors dossier par décision explicite : l'application Bubble de 2023, le mode de
  production du code du SaaS (généré), et tout propos d'autofinancement.
- **Rubrique « CI/CD » de la trame (17/08)** : renommée « Vérification » sur six réalisations où
  elle ne portait rien de tel ; conservée sur le SaaS seulement, avec la chaîne réelle (GitHub Actions
  sur PR : build, lint, typage, tests avec couverture, commitlint ; pre-commit ; déploiement scripté,
  manuel). Références à « data lake » supprimées, « acteur télécom » corrigé en « acteur de
  cybersécurité », puce « bancs d'évaluation » retirée, bloc conception réécrit en « Conception et
  tests ».
- **Notes d'oral correspondantes** : `recits-entretien-cortaix.md`, section « Notes techniques pour
  Olivier, dictées par François le 2026-08-17 ».

- **Ce qui n'est volontairement pas écrit** : « full stack » comme label, le TDD, le mot
  craftsmanship, Terraform, Ansible, OIDC. Aucune de ces lignes n'est soutenue par une pratique
  démontrable, et c'est Michel qui paierait l'écart puisqu'il prescrit.
- **Ce qui est revendiqué côté tests du SaaS** : les tests unitaires écrits sur les composants du
  produit. Pas l'outillage hérité du squelette de départ (Playwright, Storybook, contrôles de
  qualité de commit), et pas de tests end-to-end front, qui sont configurés mais non écrits.
- **ORPI et Cronite, tranché le 17/08** : François n'y a **installé aucune pratique**. Ce sont des
  formations. La slide 4 du pptx a été corrigée en conséquence (parcours et sessions comme livrables,
  plus de standards ni de revues). À l'oral, si Olivier creuse le « j'accompagne des équipes sur leurs
  pratiques de dev » du mail du 07/08 à Aurore, la réponse exacte est : je forme, je n'ai pas installé
  de pratiques dans une équipe.
- **Manque encore** : la méthode de calcul du -30 % annoncé à Aurore.
- **Tranché le 17/08** : GADIRS = GNSS Air Data Inertial Reference System, sur l'A400M, 2009-2012,
  poste de responsable métier logiciel critique. La slide « IT Project Manager 2009-2012 » a été
  supprimée du pptx et son contenu fusionné dans la slide 2012-2015, pour lever le recouvrement.
- **Go, position arrêtée le 17/08** : aucune pratique de développement, hormis la configuration de
  charts Helm (donc du templating Go, pas du code Go). Ne jamais l'inscrire en langage maîtrisé.
  Formulation validée pour l'oral : origine langage système (C embarqué temps réel), code
  aujourd'hui en Python et TypeScript, conception héritée du système, Go non pratiqué mais monde
  connu. Répond à l'attendu transmis par Pierre : être opérationnel vite sur une techno nouvelle.
