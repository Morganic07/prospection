# Geopost — knowledge

## Identité
- Holding colis/express du **groupe La Poste** ; chapeaute **DPDgroup** (DPD, Chronopost…).
- Leader européen de la livraison de colis.
- **Siège** : Issy-les-Moulineaux (secteur Aquaboulevard).

## Organisation IT
- **DSI groupe** : fournit un socle d'outils commun aux BU (Chronopost, DPD…) et évite la fragmentation.
- Développe des applications déployées dans **~70 pays** : tracking, RH, billing, shipping calculation.
- **Équipes Data Analytics** internes ; **centres d'expertise en Hongrie et Pologne** (BI, Data).
- Profils techniques répartis **France + nearshore** → **langue de travail = anglais**.

## Stack & culture tech
- **Full Java**.
- Modèle **hybride** : datacenter groupe La Poste + **Outscale** (cloud souverain Dassault Systèmes, API-compatible AWS).
- **Choix assumé : PAS de services managés** → achat de VM, exploitation en interne (logique de souveraineté / service public).

## Maturité IA
- **AI Program Manager recruté (Charles)** pour identifier les cas d'usage IA dans les métiers.
- Déjà en place : **chatbots**, **mailbots**, une **AI gateway** (interface équipes ↔ LLM), un **SDK d'agents**.
- Constat : l'IA est partout, chaque dev utilise son propre outil (Claude, etc.) → volonté de **standardiser** (choix Cursor) et surtout d'**accompagner la bonne utilisation** des outils de dev assistés par IA.

## Le besoin de la mission
- Non pas « Cursor » en soi, mais **accompagner l'adoption et la bonne utilisation d'un outil d'aide au développement par IA**.
- Ambition plus large : **introduire un "AI-driven agile development"** (IA sur tout le cycle : refinement, coding, tests, review, doc, cérémonies).
- Enjeu = **enablement / conduite du changement** à l'échelle des équipes distribuées (France + Hongrie + Pologne), avec cadrage **sécurité/souveraineté** (quels modèles Cursor appelle, quelles données sortent → lien possible avec leur AI gateway).

## Approche / proposition de valeur convergée (2026-07-23)
- Même si **Cursor est le choix d'outil**, le vrai livrable est une **méthodologie**, pas l'outil.
- **Découpler / abstraire le LLM** (« désensibiliser du LLM ») : ne pas rendre la pratique dépendante d'un modèle précis → rester **LLM-agnostic** (cohérent avec l'AI gateway existante et la logique de souveraineté).
- **Dashboard** pour **piloter et afficher les développements agiles** (visibilité sur le travail agile assisté/piloté par IA).
- **Conduite du changement** à l'échelle des équipes distribuées.
- Méthodologie **BMAD** (équipe d'agents **multi-rôles**) comme cadre structurant du dev agile piloté par IA.

## Interlocuteurs
- **Ezzat Alzahabi** — Soluxan (ESN/intermédiaire via Collective) — ezzat.alzahabi@soluxan.com / +33 7 79 97 31 51.
- **Charles** — AI Program Manager côté Geopost (interlocuteur métier ; doit revenir vers François).
