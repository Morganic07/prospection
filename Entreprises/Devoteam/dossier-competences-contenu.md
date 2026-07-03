# Dossier de compétences — François PINA (contenu à fusionner dans la trame Devoteam)

> Rédigé à partir de `profil_linkedin.md` + réalisations détaillées (challenges techniques).
> Registre **client-facing** : c'est le document que Devoteam AI Apps présentera à ses clients pour staffer François. Angle : **architecte IA senior qui industrialise la GenAI souveraine, de bout en bout, en secteurs régulés.**
> ⚠️ Champs à renseigner par Devoteam : TJM/staffing, disponibilité (démarrage août évoqué avec Aurore), mobilité.

---

## Titre / accroche
**Architecte IA & CTO — GenAI souveraine, MLOps, industrialisation bout-en-bout**
*20+ ans d'ingénierie de systèmes critiques (aérospatial, défense) reconvertis dans l'architecture et l'industrialisation de solutions d'IA générative sous contraintes fortes : souveraineté, conformité (RGPD, NIS2, AI Act), maîtrise du TCO.*

## Synthèse (elevator pitch)
Architecte IA et CTO, je conçois et **mets en production des systèmes d'IA de bout en bout** — RAG avancé, agents orchestrés, serving de LLM on-premise sur clusters GPU optimisés. Ma valeur : **faire passer l'expérimentation à la prod gouvernée**, avec une discipline de systèmes critiques héritée de 20 ans dans l'aérospatial et la défense (Safran, Thales, ArianeGroup — programme Ariane 6). Je porte la **souveraineté et la conformité comme contraintes d'architecture**, pas comme options, ce qui ouvre les comptes régulés (banque, défense, public, cyber).

## Points forts (différenciants)
- **Serving LLM on-premise à TCO 5× inférieur** aux clusters des grands groupes, à performance égale.
- **Architectures souveraines by design** : donnée sensible qui ne sort jamais, air-gap, conformité RGPD/NIS2/AI Act intégrée dès la conception.
- **Rigueur grands comptes critiques** (Ariane 6, systèmes de vol, navigation embarquée) : culture de la validation, de la traçabilité et du non-fonctionnel.
- **Double posture architecte + tech lead** : hands-on sur le cœur critique, cadrage et montée en compétence d'équipe.
- **Capacité à transmettre** : formateur IA (équipes métier et techniques), conduite du changement.

---

## Domaines d'expertise
- **Architecture IA de solution** : RAG avancé (retrieval hybride + re-ranking cross-encoder), agents orchestrés, systèmes end-to-end.
- **LLM on-premise & serving** : déploiement de modèles open-weight sur clusters GPU, optimisation coût/latence, architecture model-agnostic.
- **MLOps** : pipelines d'évaluation continue, monitoring, industrialisation, CI/CD.
- **Souveraineté & conformité** : IA souveraine, RGPD, NIS2, ISO 27001, AI Act ; découplage souverain, air-gap.
- **Direction technique** : CTO, cadrage d'architecture, arbitrages coût/qualité/délai, montée en compétence des équipes.

## Compétences techniques
| Catégorie | Technologies / méthodes |
|---|---|
| **GenAI / LLM** | RAG hybride (BM25/TF-IDF + embeddings), re-ranking cross-encoder (CamemBERT), chunking, prompt engineering, agents, routing multi-modèles, architecture model-agnostic |
| **Serving & inférence** | LLM open-weight (Qwen3 ~35B), serving GPU, quantization, ONNX, optimisation latence (<200 ms), batching |
| **MLOps** | Pipelines d'évaluation (Top-1, Recall@k, MRR), monitoring de dérive, CI/CD, registres de modèles, shadow/canary |
| **Data / recherche** | Feature engineering, moteurs de recherche, évaluation rigoureuse (significativité statistique, anti-leakage) |
| **Langages / dev** | Python (FastAPI), JavaScript, Next.js, Flutter, GitLab |
| **Infra / souveraineté** | On-premise, clusters GPU, air-gap, conteneurisation, cloud souverain/SecNumCloud (culture), VMware vSphere |
| **Sécurité / conformité** | RGPD, NIS2, ISO 27001, AI Act, gestion des risques |
| **Méthodes** | Gestion de projet (PMP), Scrum/agile, conduite du changement |

---

## Missions / réalisations phares

### 1. Serving LLM on-premise — éditeur cybersécurité
**Contexte :** remplacer une API LLM propriétaire par une solution souveraine on-premise pour une trentaine d'utilisateurs.
**Solution :** mise en production d'un modèle open-weight (Qwen3, ~35B) comme moteur de première intention ; **couche d'abstraction model-agnostic** (modèle interchangeable sans toucher aux usages) ; **routing par criticité** avec escalade vers un modèle frontière sur les cas complexes ; **pipelines d'évaluation** pour valider la qualité en continu.
**Enjeu clé :** découplage souverain — la donnée sensible ne sort jamais de l'infrastructure.
**Résultat :** performance identique à l'API propriétaire pour un **TCO 5× inférieur** aux clusters des grands groupes.

### 2. Moteur de recherche documentaire souverain — administration centrale (POC)
**Contexte :** retrouver, parmi une base de fiches pratiques, la plus pertinente pour une question d'usager en langage naturel, **100 % on-premise** (aucun appel externe).
**Solution :** architecture **retrieve-then-rerank** à l'état de l'art — retrieval hybride (lexical TF-IDF/BM25 + sémantique par embeddings avec **chunking** des fiches longues, fusion par pondération de scores) puis **re-ranking par cross-encoder** ; fonctionnement **air-gap** (modèles locaux, zéro télémétrie).
**Rigueur :** évaluation sur **1 400+ questions** (Top-1, Recall@3, MRR), tests de significativité, protocole anti-leakage.
**Résultat :** gain significatif de précision vs approches classiques ; **temps de réponse < 200 ms** ; arbitrage qualité/coût/latence tranché pour la production.

### 3. Copilote IA de parsing de logs de sécurité — acteur télécom
**Contexte :** industrialiser la prise en charge de nouvelles sources de logs de sécurité (pare-feu, messagerie, audit système) sans réécrire une grammaire de parsing à chaque format.
**Solution :** **génération de parsers assistée par LLM**, **validation en sandbox isolée**, puis **boucle de correction automatique** sur les cas en échec (self-healing).
**Résultat :** automatisation de la génération et de la fiabilisation des règles de parsing ; passage à l'échelle sur de nouveaux formats sans intervention manuelle.

---

## Expérience antérieure — 20 ans de systèmes critiques (la rigueur grands comptes)
- **ArianeGroup** (2016–2023) — Head of Procurement Flight Control & Development Supplier Manager, **programme Ariane 6** : sous-systèmes critiques de propulsion, management d'une équipe de 10, contexte build-to-spec.
- **Safran Electronics & Defense** (2007–2016) — Program/Project Manager : calculateur de navigation de navire de guerre, transformation digitale, navigation inertielle aérospatiale, insourcing d'activité de dev logiciel (Lisbonne → Paris), portefeuille de 5 projets, pratiques Scrum.
- **Thales** (1999–2007) — de l'ingénierie logicielle embarquée au management de ligne de produits aérospatiale : logiciel embarqué d'atterrissage micro-ondes, co-rédaction de spécifications d'interopérabilité AIR/SOL, **brevet US 20020041203 A1**.

> Ce socle explique la posture : culture du **système critique, de la validation et de la traçabilité**, appliquée aujourd'hui à l'IA en secteurs régulés.

---

## Formation
- **emlyon business school** (2023–2024) — Titre Dirigeant RNCP (Finance & gouvernance), Stratégie & Entrepreneuriat
- **ISAE-SUPAERO** (2012–2013) — Développement logiciel embarqué (études spécialisées)
- **École Centrale de Nantes** (1995–1996) — Ingénieur, Automatique
- **ESIGÉLEC** (1992–1995) — Ingénieur, Systèmes électriques

## Certifications
- Supervised Machine Learning — Stanford Online
- Career Essentials in Generative AI — Microsoft & LinkedIn
- Project Management Professional (PMP)® — PMI
- Innovation and emerging technology: Be disruptive — Macquarie University
- Embedded software development — ENSTA Paris

## Langues
Français (natif) · Anglais (professionnel) · Italien & Portugais (notions professionnelles) · Espagnol (élémentaire)
