# BRIEF 1-PAGE — Entretien Seifeddine Berrayana — 02/07 18h (visio Meet, invite Yuna)

**En face :** architecte cloud/data/gouvernance senior, ex-Team Lead ODDO BHF (banque). Certifié **Azure Architect Expert + GCP Cloud Architect + CKA/CKAD + SAFe RTE**. → **échange entre pairs**, pas un examen. Vouvoiement probable.
**Stratégie du soir :** on **revient sur MES expériences** (terrain que je maîtrise), pas sur un scénario théorique. Je laisse Seifeddine creuser, je transpose mes réalisations.

---

## MON PITCH D'OUVERTURE (~45 s — « présentez-vous »)
> *« CTO et architecte IA. Mon métier, c'est de **concevoir et industrialiser des solutions GenAI de bout en bout sous contrainte forte** — souveraineté, RGPD, secteurs régulés. Concrètement, trois choses récentes : j'ai mis en prod une **plateforme LLM on-premise** pour un éditeur cyber — perf identique au cloud, **TCO 5× inférieur**, la donnée sensible ne sort jamais ; j'ai construit un **moteur de recherche documentaire souverain** pour une administration centrale, validé sur **1 400+ questions**, avec un vrai arbitrage latence/qualité et un fonctionnement 100 % air-gap ; et un **copilote de parsing de logs de sécurité** avec sandbox et boucle de correction automatique. Le fil rouge : je ne fais pas que des POC, je les **amène jusqu'à la prod gouvernée** — archi model-agnostic, budget de latence tenu, garde-fous auditables. Et c'est exactement le pitch de Devoteam AI Apps : passer de l'expérimentation à l'industrialisation sous contraintes. C'est mon terrain. »*

**Version courte (15 s) si on te coupe / relance :** *« Architecte IA / CTO. Je conçois et j'industrialise de la GenAI souveraine de bout en bout — LLM on-prem, retrieval souverain, MLOps gouverné — pour des secteurs régulés. Je fais passer le POC à la prod. »*

---

## LES 3 RÉFLEXES D'OUVERTURE
1. **Mon fil rouge** : je n'architecture pas un modèle, j'architecture un **système IA critique gouverné, souverain, industrialisé de bout en bout**.
2. **Parler de mes 3 réalisations concrètes** (ci-dessous) plutôt que de généralités — les faits, les chiffres, les arbitrages tranchés.
3. Si le sujet pricing/banque arrive : **faire préciser le périmètre** avant de dérouler (scoring personne physique = haut risque AI Act + art. 22 RGPD → pilote 80 % de l'archi).

---

## MES 3 RÉALISATIONS (le cœur de l'échange)

### 1. Retrieval souverain DGFiP (bot-dtnum) — le plus riche à raconter
- **Quoi** : moteur de recherche de fiches fiscales impots.gouv, **validé sur 1 427 questions** (Top-1 0,82, Recall@5 0,98). Problème de **retrieval**, pas de génération.
- **Les arbitrages d'archi qui impressionnent** :
  - **Socle lexical BM25 d'abord** (frugal, explicable, souverain) ; le vectoriel/hybride **seulement si un benchmark sur vraies requêtes le justifie** → discipline anti-sur-ingénierie.
  - **Arbitrage latence chiffré** : hybride = +3 pts qualité mais **~300× la latence** (~1 s CPU vs ~3 ms lexical). Cible 300 ms → **GPU ou ONNX/quantization/TEI**. Raisonnement production, pas labo.
  - **Souveraineté air-gap by design** : modèles préchargés dans l'image, `HF_HUB_OFFLINE=1`, télémétrie coupée, **zéro appel runtime externe**.
  - **Ingestion (rare) vs serving (massif)** : dimensionner l'échelle au bon endroit.
- **Ma stack de mise à l'échelle (conçue, documentée)** : FastAPI + **OpenSearch BM25** (socle) + **Qdrant/pgvector** (option vectoriel) + PostgreSQL/MinIO + **ONNX/TEI** (accélération) + **K8s OSS — RKE2/OKD + Helm + ArgoCD** (orchestration portable) + Prometheus/Grafana + Keycloak/Vault, sur **Nubo / Cloud π / SecNumCloud**, 100 % OSS.

### 2. Serving LLM on-premise (éditeur cybersécurité)
- Serving **Qwen3.6-35B on-prem**, perf identique au cloud, **TCO 5× inférieur**, **la donnée sensible ne sort jamais**.
- Archi **model-agnostic** → champion/challenger interchangeables, découplage souverain, routing par criticité.

### 3. Copilote IA de parsing de logs de sécurité (télécom)
- Génération de parsers + **sandbox + boucle de correction automatique** → culture des **garde-fous et de la validation automatisée**.

---

## ⚠️ PARADE K8s (je ne fais PAS d'opérationnel Kubernetes)
Un architecte/lead **n'est pas un opérateur K8s** — c'est la spécialité de Seifeddine (CKA/CKAD), pas un prérequis de mon poste. Je **ne l'ouvre pas moi-même**. S'il pousse :
> *« À l'échelle, j'orchestre en K8s open-source — RKE2/OKD, Helm, GitOps ArgoCD — pour la portabilité et la réversibilité. Ça, c'est le niveau archi que je pose. L'exploitation fine du cluster, c'est le rôle d'un platform engineer dans la squad ; sur mon POC j'étais sur un conteneur unique CPU. »*

Vrai + crédible comme lead (je sais qui fait quoi) + ça referme le sujet. **Réversibilité (exit DORA)** défendable sans dire "K8s" : *« portabilité par conteneurs + formats ouverts + IaC »*.

---

## MES PONTS AVEC LUI (à activer — SANS K8s)
- **GCP-certifié** → la souveraineté **S3NS (techno Google) / SecNumCloud** lui parle en terrain connu.
- **Data Governance / Privacy** dans ses skills → conformité (AI Act, RGPD, DORA, ACPR) = **terrain d'entente**, pas friction.
- **SAFe RTE + team building** → glisser ma posture **archi ET lead** (top séniorité, montée en compétence des 4-8 ans XP, cadrage d'équipe).
- Ex-banque (ODDO BHF) → je peux parler ACPR/MRM au bon niveau, sans survendre.

---

## SI ÇA VA SUR L'ARCHI PRICING BANQUE (secondaire — cf. fiches détaillées)
- **3 couches à séparer** : prédiction (GBM monotone) / optimisation sous contraintes / exploration (bandits + OPE).
- **Budget 200 ms = queues, pas inférence** ; **garde-fous en couche décision, pas dans le modèle** ; **propensity logging dès le data contract** ; **RL online en prod bancaire = anti-pattern**.
- Souveraineté : découpler le scoring d'individu (Confidential Computing/HYOK, ou cloud de confiance, ou on-prem).

---

## QUESTIONS QU'IL VA PROBABLEMENT TE POSER (+ angle de réponse)
1. **« Le LLM on-prem — quelle infra de serving, quel hardware, comment tu scales ? »**
   → vLLM/TGI, GPU dédié, batching continu, quantization ; archi **model-agnostic** (couche d'abstraction → champion/challenger). Assumer : *« serving et TCO, c'est mon terrain ; l'ops cluster fin, je le cadre avec un platform engineer »*.
2. **« Comment tu as tenu le <200 ms sur le retrieval ? »**
   → décomposer le budget : socle **BM25 ~3 ms**, l'encodage sémantique domine (~1 s CPU) → arbitrage **GPU ou ONNX/quantization/TEI** ; le lourd hors chemin de requête. Chiffres réels du POC.
3. **« Model-agnostic, concrètement ? »**
   → abstraction du provider, routing par criticité/coût, formats de poids ouverts, bascule sans réécrire l'appli → réversibilité.
4. **« Souveraineté — comment tu qualifies un cloud souverain vs hyperscaler ? »**
   → SecNumCloud vs région UE (Cloud Act) ; air-gap by design (modèles miroir interne, télémétrie coupée) ; découplage donnée sensible / inférence. Son terrain GCP/S3NS → pont.
5. **« Ton MLOps — déploiement, monitoring, réentraînement ? »**
   → registry source de vérité, CI/CD GitOps, shadow/canary, drift (Evidently/NannyML), gate humain avant promo en contexte régulé.
6. **« Comment tu orchestres à l'échelle ? »** *(la question K8s — cf. PARADE ci-dessus)*
   → design K8s OSS (RKE2/OKD/ArgoCD) au niveau archi ; opérationnel délégué au platform engineer ; POC = conteneur unique. Honnête + posture lead.
7. **« Gouvernance / conformité — AI Act, RGPD, comment ça entre dans l'archi ? »**
   → la qualif réglementaire se décide à l'archi ; garde-fous en couche décision ; logging/traçabilité, explicabilité by design. Terrain d'entente (Data Governance dans ses skills).
8. **« Ton rôle en équipe — tu codes encore, tu leades ? »**
   → archi ET lead ; hands-on sur les points critiques + cadrage/montée en compétence de l'équipe (top séniorité). Langage SAFe si utile.
9. **« Pourquoi Devoteam, pourquoi bouger ? »**
   → pitch AI Apps : industrialiser la GenAI sous contrainte = mon terrain ; socle réutilisable = actif ; comptes régulés que j'ouvre (souveraineté). CDI assumé.
10. **« Une archi que tu regrettes / un arbitrage difficile ? »** *(comportementale)*
   → un vrai exemple honnête (ex. sur-ingénierie évitée : BM25 avant le vectoriel) → montre le jugement, pas la perfection.

---

## LES 5 QUESTIONS À LUI POSER
1. **Missions concrètes** : sur quels projets/clients me projetez-vous ? Le pricing dynamique banque évoqué avec Aurore est-il d'actualité ?
2. **Stack en place** dans l'équipe : feature store, serving, orchestration — maison ou outillé ? Cloud, on-prem, souverain ?
3. **Souveraineté/conformité** : comment traitez-vous l'exposition Cloud Act / la réversibilité DORA sur les comptes régulés ?
4. **Exploration & éval** : A/B, bandits, offline RL ? Loggez-vous les propensions ? Quelle stack d'OPE ?
5. **Équipe** : comment est structurée la squad, quelle place pour un profil archi+lead senior, quel rôle plateforme/MLOps ?

---
*Détail : `fiche-prep-architecte-2026-07-02.md` (archi de réf + conformité) · `fiche-prep-architecte-scenario-bnp.md` (scénario Azure, si besoin) · récit bot-dtnum : `bot-dtnum/docs/PRODUCTION.md`.*
