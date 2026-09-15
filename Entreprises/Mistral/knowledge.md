# Mistral AI, fiche connaissance

_Créée le 2026-09-15, sur décision de François, après la suggestion d'un contact et la lecture du site et du portail de recrutement._

## Présentation

- **Secteur :** éditeur de modèles de langue et de plateforme IA, créé en 2023.
- **Taille :** plus de 900 personnes, plus de 30 nationalités. 192 postes ouverts au 2026-09-15, la grande majorité à Paris.
- **Site :** mistral.ai
- **Localisation :** siège à Paris. Bureaux à Palo Alto, New York, Londres, Munich, Singapour, Abu Dhabi, Séoul, Montréal, Varsovie, Zurich, Stockholm, Madrid, Amsterdam, Luxembourg, Dubaï, Berlin.
- **Valorisation :** 21,3 milliards d'euros, après une levée de 3 milliards menée par Samsung Electronics, annoncée en septembre 2026, avec le fonds Scale-up Europe de la Commission européenne et PSG Equity. La levée précédente était de 1,7 milliard avec ASML, à 11,7 milliards. Objectif affiché : dépasser le milliard d'euros de revenus récurrents annuels en 2026.

## Ce qu'ils vendent

Cinq briques au catalogue :

| Brique | Objet |
|---|---|
| Vibe | agent de travail à horizon long, avec une déclinaison code dans le terminal, l'IDE et en arrière-plan |
| Studio | conception, test et déploiement d'agents et d'applications |
| Forge | entraînement, alignement et évaluation de modèles sur mesure |
| AI Cloud | infrastructure d'entraînement et d'inférence |
| Applied AI | méthodologie et services de déploiement chez le client |

Trois modes de déploiement affichés : Mistral Cloud hébergé en Union européenne, partenaires cloud (Google Cloud, AWS, Azure, SAP, IBM, Snowflake, NVIDIA, Outscale), et auto-hébergé, « sur un cloud virtuel, en périphérie ou sur site ». **Le troisième mode est le terrain de François.**

Verticales affichées avec références clientes : finance (HSBC), technologie (ASML), transport et logistique (CMA CGM), industrie manufacturière (Stellantis), énergie, secteur public et défense. **L'agriculture n'est pas une verticale du catalogue.** Si le projet agricole évoqué par le contact existe, c'est un client ou un programme, pas une offre Mistral.

## Postes visés

Département **Solutions**, environ 70 postes ouverts. C'est l'équipe qui déploie chez le client, entre l'avant-vente et la production. Postes parisiens pertinents au 2026-09-15 :

| Titre | Publié | Statut | Lien |
|---|---|---|---|
| AI Deployment Strategist, Critical and Sovereign Institutions | 2026-08-21 | **cible principale**, non déposé | [Ashby](https://jobs.ashbyhq.com/mistral.ai/1e616545-2209-4e12-930e-54c5e47c50b5) |
| Applied AI, Technical Lead, Forward Deployed AI Engineer, EMEA | 2026-07-03 | à étudier | [Ashby](https://jobs.ashbyhq.com/mistral.ai/6f5451cb-ecb6-45af-8a03-6bb658c6c5a1) |
| Applied AI, Forward Deployed ML Engineer, Critical and Sovereign Institutions, EMEA | 2026-07-03 | à étudier | [Ashby](https://jobs.ashbyhq.com/mistral.ai/8ba58450-68eb-4009-a34b-b9d402414f39) |
| AI Deployment Strategist (générique) | 2026-07-10 | repli | [Ashby](https://jobs.ashbyhq.com/mistral.ai/fd33527d-d23f-4389-ac27-cf702615eecd) |
| Partner Solution Architect, EMEA | 2026-07-08 | repli | [Ashby](https://jobs.ashbyhq.com/mistral.ai/6d7c09b9-a65a-4f03-8bea-53fe2f1be01f) |
| Infrastructure Solution Architect | 2026-07-09 | repli | [Ashby](https://jobs.ashbyhq.com/mistral.ai/ea4ff9e5-3ccd-4eab-982c-46c1de9ade67) |
| RFP & Bid Manager, AI Solutions (département Business) | 2026-07-10 | écarté a priori, poste de rédaction d'appels d'offres | [Ashby](https://jobs.ashbyhq.com/mistral.ai/de55e9e0-d97d-4b14-aa6c-911efe187403) |

Postes hors Paris à surveiller si la mobilité change : Field CTO DACH (Munich), Staff AI Deployment Strategist UK & Nordics (Londres), Applied AI Technical Lead (New York, Montréal, Munich, Abu Dhabi).

## Le poste de référence

**AI Deployment Strategist, Critical and Sovereign Institutions, Paris.** Équipe dédiée aux institutions régulées et stratégiques, avec des déploiements sur site, déconnectés et air-gapped, c'est-à-dire coupés de tout réseau extérieur.

Ce que le poste fait : ateliers de direction et de porteurs de mission, co-construction de la feuille de route d'adoption, architecture de bout en bout dans le périmètre de sécurité du client, pilotage des pilotes et des preuves de valeur, puis suivi des indicateurs auprès des sponsors.

Ce qu'ils demandent :

- 2 ans et plus dans un rôle client stratégique et technique. La barre est basse, François est très au-dessus.
- Diplôme scientifique, connaissances IA solides, crédibilité devant un public technique et non technique.
- Pratique réelle de construction et de déploiement d'applications IA, en Python ou équivalent.
- Présence exécutive, capacité à influencer des VP et des dirigeants.
- Confort sous contraintes de sécurité, de conformité et de confidentialité.
- Atouts cités : MEDDPICC ou vente par la valeur, et **expérience de déploiement d'IA en environnement régulé ou souverain, défense, secteur public, infrastructures critiques**.

**Critère bloquant de sécurité :** nationalité du territoire visé, la France pour ce poste, et éligibilité à une habilitation de haut niveau, donc casier vierge et obligations de service national remplies. François a travaillé chez Thales et ArianeGroup, ce filtre le sert au lieu de l'écarter.

## Ce que François apporte, avec les pièces

L'angle n'est pas « je connais Mistral », c'est « j'ai déjà fait ce métier, avec leur modèle, sans eux ».

| Ce qu'ils cherchent | La pièce, dans le cerveau |
|---|---|
| Déploiement sur site et souverain | **La Toulousaine** : architecture 100 % on-premise autour de Mistral Small 24B sur vLLM, GPU 96 Go, gateway sans route externe comme coupe-circuit par construction, segmentation en 4 zones, télémétrie coupée et vérifiée par capture. `projets/nocodeia-latoulousaine/` du cerveau |
| Structurer un problème flou en solution actionnable | Le même dossier : 3 architectures mises en compétition, 27 critiques instruites, un ADR accepté sous 8 conditions bloquantes, un chiffrage à 130 jours et 84 500 euros, un TCO 3 ans honnête |
| Parler à un dirigeant et à un ingénieur | Audit terrain sur site industriel, ADV, SAV, DSI, accueil, puis restitution chiffrée |
| Pratique réelle, pas du slide | **Élekid**, plateforme LLM locale en service sur chat.deers.fr. Serveurs MCP maison. Cadrages Sudokeys |
| Environnement critique et régulé | 13 ans de logiciel embarqué certifié, DO-178, face à une autorité. 7 ans aux achats d'Ariane 6 |
| Habilitabilité | Antécédents Thales et ArianeGroup |

Ce que le jeune ingénieur IA n'a pas, et que le contact a formulé lui-même : la capacité à défendre un projet devant un client et à le mettre en oeuvre.

## Point dur : le CDI Devoteam

Le contrat Devoteam démarre le **5 octobre 2026**, sans condition de mission. Une piste Mistral n'est donc pas un complément, c'est une alternative. Deux conséquences :

1. Le dire tôt au contact, pour ne pas faire courir quelqu'un sur une disponibilité qui n'existe pas.
2. Tout calendrier Mistral se compare à une date de démarrage déjà signée, pas à une disponibilité libre. Repères existants à réévaluer : prétention 100 000 euros, disponibilité affichée au 01/10/2026.

## Conventions spécifiques

- **ATS : Ashby.** La page `mistral.ai/fr/careers` n'affiche aucune offre, elle renvoie vers `jobs.ashbyhq.com/mistral.ai`.
- **Catalogue complet en une commande, sans authentification :**
  ```bash
  curl -s "https://api.ashbyhq.com/posting-api/job-board/mistral.ai"
  ```
  Renvoie les 192 offres en JSON, descriptions intégrales comprises, avec `department`, `location`, `publishedAt` et `jobUrl`. Le rendu HTML du portail est vide pour un lecteur automatique, l'API ne l'est pas.
- Langue de travail : anglais exigé.
- Culture affichée par les fiches Applied AI : peu de structure, pas de politique interne, retour direct, ce qui compte est ce qui est livré.

## Objectifs / prochaines étapes

- **Décision de fond en attente de François** : ouvrir cette piste veut dire remettre le CDI Devoteam en balance.
- Identifier le contact qui a suggéré la piste. Il n'est pas dans `contacts.jsonl` au 2026-09-15. Il annonce regarder de son côté pour une entrée.
- Identifier la conférence du 2026-09-15 au soir qu'il évoque, et ses participants.
- Vérifier l'initiative internationale de règles éthiques de l'IA qu'il attribue à Mistral. Non vérifiée à ce jour, ne pas la reprendre.
- Si dépôt : le dossier ne se construit pas sur le CV mais sur le livrable La Toulousaine, qui est la preuve directe du métier visé. Attention au périmètre de confidentialité du client, le document est marqué confidentiel nocodeia+.
