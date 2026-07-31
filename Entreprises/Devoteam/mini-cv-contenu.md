# Mini-CV — François PINA (contenu à coller dans mini_cv_François_Pina.pptx)

> Demandé par Aurore le 2026-07-31 (tâche Google Docs, « ce jour »).
> Slides : https://docs.google.com/presentation/d/1q81hoFVQH3cFs3Ftj4fMeE7ako8sXvgD/edit
> Format calqué sur le modèle « Marwa » (slide 2 du template) : titre, compétences
> fonctionnelles, bio courte, réalisations (durée + puces étiquetées + ligne Tech),
> formation, expérience, certifications.
> Angle : client Thales Vélizy (8 ans de maison 1999-2007 mis en avant).
> ⚠️ Durées des missions : à confirmer par François avant collage (non inventées).

---

## En-tête

**François PINA**
**Architecte IA générative**

## Compétences Fonctionnelles

- Conception de solutions IA & architectures RAG avancées (retrieval hybride, re-ranking)
- Orchestration d'agents IA & automatisation de processus métier
- Serving de LLM on-premise sur clusters GPU (souveraineté, air-gap)
- MLOps : pipelines d'évaluation continue, monitoring, CI/CD
- Conformité & souveraineté : RGPD, NIS2, ISO 27001, AI Act

## Bio (2-3 lignes, registre du modèle)

Architecte IA générative, François conçoit et met en production des solutions d'IA de bout en bout : RAG avancé, agents orchestrés et serving de LLM on-premise. Il y applique la rigueur de 20 ans de systèmes critiques dans l'aérospatial et la défense (Thales, Safran, ArianeGroup), avec la souveraineté et la conformité comme contraintes d'architecture, pas comme options.

## Principales Réalisations

### Serving LLM souverain on-premise - Éditeur cybersécurité - [durée à confirmer]

Remplacer une API LLM propriétaire par une solution souveraine on-premise pour une trentaine d'utilisateurs, sans perte de performance.

- Mise en production : modèle open-weight (Qwen3 ~35B) en première intention, couche d'abstraction model-agnostic (modèle interchangeable sans toucher aux usages).
- Routing par criticité : escalade vers un modèle frontière sur les cas complexes, pipelines d'évaluation continue de la qualité.
- Souveraineté : la donnée sensible ne sort jamais de l'infrastructure, TCO 5x inférieur aux clusters des grands groupes.

Tech : Python, FastAPI, Qwen3 (open-weight), clusters GPU, pipelines d'évaluation.

### Moteur de recherche documentaire souverain - Administration centrale - [durée à confirmer]

Retrouver, parmi plus d'une centaine de fiches pratiques, la réponse à une question d'usager en langage naturel, 100 % on-premise (aucun appel externe).

- Architecture retrieve-then-rerank : retrieval hybride (BM25/TF-IDF + embeddings avec chunking des fiches longues), puis re-ranking par cross-encoder (CamemBERT).
- Évaluation rigoureuse : 1 400+ questions réelles (Top-1, Recall@3, MRR), protocole anti-leakage.
- Résultat : gain de précision significatif face aux approches classiques, temps de réponse < 200 ms.

Tech : Python, BM25/TF-IDF, embeddings multilingual-e5, cross-encoder CamemBERT, air-gap.

### Copilote IA de parsing de logs de sécurité - Acteur télécom - [durée à confirmer]

Industrialiser la prise en charge de nouvelles sources de logs de sécurité (pare-feu, messagerie, audit système) sans réécriture manuelle d'une grammaire de parsing à chaque format.

- Génération assistée par LLM : création automatique des règles de parsing pour chaque nouveau format de log.
- Fiabilisation : validation en sandbox isolée, puis boucle de correction automatique (self-healing) sur les cas en échec.

Tech : Python, LLM, sandbox de validation.

## Education

- emlyon business school : Titre Dirigeant RNCP, Finance & gouvernance (2023-2024)
- ISAE-SUPAERO : développement logiciel embarqué (2012-2013)
- École Centrale de Nantes (Automatique) & ESIGÉLEC (Systèmes électriques) : Ingénieur

## Professional Experience

- CTO : nocodeia+ (depuis 2026)
- Founder & Architecte IA : DEERS (depuis 2024)
- Avant : 20 ans de systèmes critiques aéro/défense : ArianeGroup (programme Ariane 6, 2016-2023), Safran Electronics & Defense (2007-2016), **Thales (1999-2007 : logiciel embarqué d'atterrissage micro-ondes, brevet US 20020041203 A1)**

## Certifications

- Project Management Professional (PMP)® : Project Management Institute
- Supervised Machine Learning : Stanford Online
- Career Essentials in Generative AI : Microsoft & LinkedIn

## Langues

Français (natif) · Anglais (professionnel)
