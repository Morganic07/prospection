# Fiche prep — Entretien architecte Devoteam AI Apps — jeudi 02/07/2026, 18h

**Interlocuteur :** **Seifeddine Berrayana** (`saifeddine.berrayana@devoteam.com`, LinkedIn `sberrayana`) · **Format :** visio (Google Meet, invite Yuna Bellec).

### Profil Seifeddine (LinkedIn, vérifié 29/06)
- **Senior Consultant – Applied AI & Data Solutions @ Devoteam depuis oct. 2025** (~9 mois) → arrivé récemment, **senior comme toi → échange d'archi entre pairs**, pas un examen junior.
- Parcours : **Head of Data & AI @ Sofrecom (groupe Orange) Tunisie** (2022-24, *building high-performing teams*), Responsable de Pôle, Eng. Manager @ Amaris, **Team Lead @ ODDO BHF — une banque, 5 ans** (→ **connaît le domaine bancaire**), Senior System Architect, QA @ STMicroelectronics. 10+ ans. Ingénieur ENI Sfax + Master microélectronique.
- **Certifs** : **GCP Professional Cloud Architect + Data Engineer + Cloud Security Engineer**, **Azure Solutions Architect Expert**, **CKA + CKAD (Kubernetes)**, SAFe RTE. Skills : GenAI, **Data Governance / Security / Privacy**, Enterprise Architecture, **Rust**, Design Thinking.
- **Lecture pour l'entretien** :
  - C'est un **architecte cloud / data / gouvernance**, pas un chercheur ML → la discussion penchera **infra, plateformes data, K8s, sécurité, gouvernance** (= ton terrain MLOps/souverain), plus que les détails de modélisation. Garde l'arbre de décision modèle en réserve, mets le paquet sur l'archi système, le serving, la gouvernance.
  - **Ponts forts** : il est **GCP-certifié** → **S3NS (SecNumCloud) tourne sur techno Google**, donc la souveraineté lui parle en GCP qu'il maîtrise ; il est **CKA/CKAD** → ton angle **K8s on-prem + réversibilité DORA** résonne direct ; **Data Governance/Security/Privacy** dans ses skills → le volet conformité (§4) est un terrain d'entente, pas un point de friction.
  - Il valorise le **team building / management** → il t'évalue comme **architecte ET lead** ; glisse ta posture de cadrage d'équipe (séniorité top, montée en compétence des 4-8 ans XP).
  - Possible biais **cloud-native (GCP/Azure)** : s'il pousse le tout-hyperscaler, c'est l'occasion d'amener finement l'arbitrage souverain (Cloud Act vs ACPR) sans le braquer — il a la culture sécurité pour l'entendre.
**Sujet pressenti :** mission d'architecte **end-to-end d'un système de pricing dynamique en banque** (B2B2C, nouvelle squad), serving temps réel **< 200 ms**, souveraineté + conformité **DORA/RGPD/AI Act**. Source : avant-vente Aurore Bourçois (23/06).

> ⚠️ Le sujet pricing est **pressenti, pas confirmé**. Ouvrir en faisant préciser le périmètre réel ; tout ce qui suit est un cadre pour parler d'archi de façon crédible et sonder leur stack — pas un script à réciter.

---

## 0. Fil rouge François (ce qui te différencie d'un dev/MLE classique)
Tu n'es pas là pour prouver que tu codes un modèle. Tu es là pour montrer que tu **architectures un système critique gouverné, souverain, industrialisé**. Tes 3 réalisations se transposent ligne à ligne :
- **Retrieval souverain < 200 ms, validé sur 1400+ questions** → même discipline de budget de latence + banc d'éval offline.
- **Serving LLM on-premise, Qwen3.6-35B, TCO 5× inférieur, archi model-agnostic** → champion/challenger interchangeables, découplage souverain, routing par criticité.
- **Copilote parsing de logs (sandbox + boucle de correction)** → culture des garde-fous et de la validation automatisée.

**Posture d'ouverture (le meilleur premier coup) :** faire trancher la **qualification réglementaire**, parce qu'elle pilote 80 % de l'archi :
> « Avant la stack : est-ce que le pricing intègre une évaluation de solvabilité d'une **personne physique** — donc haut risque AI Act + décision automatisée art. 22 RGPD — ou est-ce un tarif **B2B pur** sans scoring d'individu ? Ça change tout le design en aval. »

---

## 1. Architecture de référence end-to-end (à savoir dessiner au tableau)

```
        ┌──────── PLAN OFFLINE (train / backtest / audit) ────────┐
        │ Lakehouse souverain (Iceberg/Delta sur MinIO/Ceph)      │
        │  historise features · labels/outcomes · training sets   │
        └───┬──────────────────────────────┬──────────────────────┘
            │ matérialisation (cohérence    │ entraînement
            │  offline↔online, 1 déf.)      │ GBM monotone / uplift / policy
 SIGNAUX ─┐ │                                ▼
 MARCHÉ   ├▶[Kafka/Redpanda]▶[Flink]▶features fraîches▶┌──────────────┐
 COMPORT. ┘   (bus d'évén.)   (event-time,             │ FEATURE STORE│
                               fenêtres)               │ ONLINE       │
                                                        │ (Feast+Redis)│ p99 5-15ms
   ┌─── CHEMIN ONLINE (requête pricing, budget <200ms) ─┴──────┬───────┘
   │ Canal B2B2C ▶ Gateway(mTLS) ▶ [ORCHESTRATEUR PRICING]      │ MGET
   │   • feature lookup (1 batch-get) ◀────────────────────────┘
   │   • (A) MODÈLE acceptation/risque  [Triton+FIL] p99<2-10ms
   │   • (B) OPTIMISATION sous contraintes (floors/caps/usure/monotonie/fairness)
   │   • (C) garde-fous + explication (TreeSHAP natif) ▶ décision + reason codes
   │   • logging décision + PROPENSIONS (indispensable OPE)
   │   Observabilité: OTel par étape · Prometheus · feature/prediction logging
   └────────────────────────────────────────────────────────────────────┘
        Gouvernance transverse : model registry source de vérité · lineage
        décision→features→modèle→version→dataset · DEV/REC/PROD séparés ·
        validation MRM indépendante avant promotion (gate humain, 4-eyes)
```

**3 messages d'archi à marteler :**
1. **Séparer 3 couches** : *prédiction* (GBM monotone), *optimisation sous contraintes* (la décision de prix), *exploration* (bandits/RL). Ne pas confondre = clé de validabilité et de monitoring.
2. **Le calcul lourd n'est jamais sur le chemin de requête** : Flink pré-matérialise les features volatiles dans Redis ; la requête ne fait qu'un batch-get + inférence.
3. **Les garde-fous (floors/caps, usure, monotonie, fairness) vivent dans la couche décision, pas dans le modèle** — codés, testés, auditables, indépendants du réentraînement.

---

## 2. Couche données + serving temps réel (< 200 ms)

### Choix de stack
| Brique | Reco souverain | Pourquoi |
|---|---|---|
| Feature store | **Feast (OSS) + Redis/KeyDB on-prem** (ou Hopsworks si plateforme intégrée air-gapped voulue) | **Tecton éliminé** : control plane SaaS hors périmètre DORA. |
| Streaming | **Kafka/Redpanda + Flink** (event-time, exactly-once) | Spark Structured Streaming **Real-Time Mode (GA Spark 4.1)** si stack déjà Spark = 1 seul moteur. |
| Model serving | **Triton + FIL backend, exposé via KServe** | FIL sert les arbres en **p99 < 2 ms** ; KServe = canary/shadow/traffic-split natifs. |

### Budget de latence p99 = 200 ms (décomposition à dégainer)
Réseau A/R intra-DC 15 · gateway 8 · **feature lookup (1 MGET) 12** · enrichment léger 8 · **inférence 10** · règles/garde-fous 5 · explication 10 · sérialisation retour 12 → **~80 ms p99**, le reste = marge pour les queues.
> Message clé : *« le budget n'est jamais le problème de l'inférence (10 ms), c'est la somme des queues — réseau, feature lookup N+1, cold start, GC. On tient < 200 ms si un seul A/R réseau, un seul batch-get, modèle chaud, batching borné, zéro appel synchrone externe sur le chemin. »*

---

## 3. Couche modélisation + MLOps

### Arbre de décision modèle (le geste d'archi = découper)
- **(A) Prédiction** — supervisé : proba d'acceptation/take-up → **GBM (LightGBM/XGBoost/CatBoost)** ; élasticité-prix → **GLM/GAM ou GBM monotone** (monotonie non négociable) ; effet incrémental d'une remise → **uplift (T-/X-learner, Causal Forest)** = répondre *« qui accepte grâce à la remise »*, pas *« qui accepte »*.
- **(B) Optimisation** — `argmax_p [ p(accept|p) × marge(p) ]` sous contraintes (floors/caps, usure, monotonie, fairness, cohérence catalogue B2B). Prix souvent **discret par paliers** → recherche sur grille.
- **(C) Exploration** — catalogue discret + décisions ~indépendantes → **contextual bandits (LinUCB/Thompson) + OPE** ; décisions séquentielles / récompense différée (LTV, attrition) → **offline RL (CQL/IQL)**, jamais online RL en prod bancaire v1.
> **Règle :** ~80 % = (A) GBM monotone + (B) optimisation ; bandits quand l'A/B segmenté ne scale plus ; RL full = horizon de maturité, pas point de départ.

### Expérimentation (on ne valide pas un pricing comme un classifieur)
- **Switchback** plutôt qu'A/B client quand les unités interfèrent (B2B2C = peu de partenaires → split client manque de puissance).
- **Off-policy evaluation** avant toute exposition : **Doubly Robust / SWITCH** (pas IPS seul, variance). **Pré-requis fatal : logger les propensions** dès le data contract — sinon aveugle.
- **Métriques** : revenu **et marge** (pas l'acceptation seule = brader), regret pour bandits, **fairness monitorée en continu**.

### MLOps souverain (full self-host, zéro SaaS qui voit la donnée)
Orchestration **Dagster** (ou Airflow si existant) · tracking/registry **MLflow** · bandits/OPE **Open Bandit Pipeline + VW** · uplift **CausalML/EconML** · drift **Evidently** + **NannyML** (estimation de perf **sans labels** — vital, le label « défaut » arrive avec des mois de retard) · CI/CD **GitLab self-host** · runtime **OpenShift**.
> Spécificité banque : **pas d'auto-promotion en prod** (gate humain MRM), reproductibilité bit-à-bit (rejouer une décision contestée), réentraînement cadencé **et** événementiel mais jamais silencieux, et **distinguer drift exogène vs drift induit par sa propre politique** (feedback loop du bandit).

---

## 4. Conformité, gouvernance, souveraineté (ton terrain différenciant)

### Réglementation → contrainte d'archi
| Texte | Impose concrètement |
|---|---|
| **AI Act** (haut risque si scoring solvabilité personne physique, Annexe III §5b) | Doc technique (Annexe IV), logging/traçabilité (art. 12), supervision humaine (art. 14), data governance (art. 10). Échéance **02/08/2026** (existant : grand-père **02/08/2027**). |
| **RGPD art. 22** | Tarif perso 100 % automatisé = décision à effet significatif → **human-in-command activable**, **droit à explication** servie par l'API, base légale par finalité, minimisation, **pas de proxies discriminants**, DPIA. |
| **DORA** | **Registre des prestataires TIC**, **stratégie de sortie/réversibilité**, risque de concentration, **mode dégradé déterministe < 200 ms**, kill-switch, TLPT, notification incidents. Réversibilité = exigence, pas option. |
| **ACPR/EBA — gouvernance modèle (MRM)** | Model inventory, **validation indépendante (2e ligne)**, **lineage décision→features→modèle→version→dataset rejouable**, monitoring de dérive, rollback. |
| **Non-discrimination** | Risque = **proxy surprédictif**, pas que la feature interdite → tests d'équité (disparate impact, fairness causale) pré-lancement **et** continus. |

### Explicabilité by design
**EBM/InterpretML (glassbox)** en candidat de référence, sinon GBM + **SHAP** ; **contraintes de monotonie** par défaut sur features à sens économique imposé ; explication individuelle (**reason codes**) restituable dans le budget < 200 ms via **TreeSHAP natif** (pas de SHAP en ligne qui explose la latence).

### Hébergement souverain (enjeu Cloud Act — un hyperscaler US même en région UE reste exposé)
| Option | Statut mi-2026 | Verdict |
|---|---|---|
| **S3NS Premi3ns** (Thales/Google) | SecNumCloud qualifié fin 2025, références finance (Qonto) | Meilleur compromis richesse/souveraineté |
| **Outscale** (Dassault) | **SecNumCloud 3.2 qualifié** (1er) | Le plus mûr sur la qualif, PaaS plus mince |
| **Numspot** (Docaposte/BPCE) | IaaS J2, 5 PaaS J1 dont AI Platform | Actionnariat bancaire = signal, qualif pas finalisée |
| **OVHcloud** | En cours | Coût compétitif, vérifier service par service |
| **On-prem K8s** | Souveraineté max | Aligné LLM on-prem / TCO maîtrisé, pour le cœur le plus sensible |
| Hyperscaler US (région UE) | **Non souverain juridiquement** | À écarter pour scope scoring personne physique |
> Reco à porter : **découplage souverain** (donnée sensible + inférence sur SecNumCloud qualifié ou on-prem K8s) + **réversibilité by design** (K8s + formats ouverts + IaC) qui répond techniquement à l'exit strategy DORA + **BYOK/HYOK**.

---

## 5. Top talking points (sélection — à placer selon le fil de l'échange)
1. « La qualification réglementaire se décide à l'archi, pas après : scoring personne physique vs B2B pur fait basculer tout le système. »
2. « Je découpe en trois couches — prédiction, optimisation sous contraintes, exploration — c'est ce qui rend le système validable et monitorable. »
3. « Le workhorse réel c'est GBM monotone + uplift, pas le RL ; je démarrerais en contextual bandits avec une OPE solide. Le RL online en prod bancaire serait un anti-pattern réglementaire. »
4. « Sans propensity logging dès le data contract, pas d'off-policy evaluation — donc pas d'amélioration sûre. C'est l'exigence d'archi la plus souvent oubliée. »
5. « Les garde-fous — floors/caps, usure, monotonie, fairness — vivent dans la couche décision, pas dans le modèle : auditables et indépendants du réentraînement. »
6. « Le budget 200 ms se joue sur les queues, pas sur l'inférence (10 ms) : un A/R réseau, un batch-get, modèle chaud, zéro appel synchrone externe. »
7. « Explicabilité by design : EBM/glassbox + contraintes de monotonie par défaut, TreeSHAP natif servi dans le budget — on ne passe pas l'ACPR en force avec du SHAP instable. »
8. « DORA réécrit l'hébergement : réversibilité, exit strategy, concentration deviennent des contraintes de design ; une archi K8s + IaC + formats ouverts y répond techniquement. »
9. « J'ai déjà tenu du retrieval souverain < 200 ms sur 1400+ questions et du serving LLM on-prem à TCO 5× inférieur — la discipline (budget latence, banc d'éval, model-agnostic, découplage souverain) se transpose directement. »

## 6. Top questions à poser à l'architecte
1. **Périmètre/qualif** : le pricing intègre-t-il une évaluation de solvabilité d'une personne physique (haut risque AI Act + art. 22), ou tarif B2B sans scoring d'individu ? Comment l'avez-vous qualifié ?
2. **Exploration & OPE** : A/B segmenté, contextual bandits ou offline RL ? Loggez-vous les propensions ? Quelle stack d'off-policy evaluation (IPS, DR, SWITCH) ?
3. **Features/serving** : feature store ou pipelines maison des deux côtés ? Comment garantissez-vous la cohérence offline/online et le point-in-time correctness ? SLO réel p99 ou p999, end-to-end ou intra-service ?
4. **Garde-fous & validation** : floors/caps/monotonie/fairness — dans le modèle, en couche d'optimisation séparée, ou post-traitement ? Comment le MRM les valide-t-il ?
5. **Déploiement** : shadow/canary systématique avant de confier du trafic à un nouveau modèle de prix ? Quel rollback / kill-switch ?
6. **Souveraineté/DORA** : où vit la donnée et l'inférence — SecNumCloud qualifié, on-prem, ou hyperscaler région UE ? Comment traitez-vous l'exposition Cloud Act face à l'ACPR, et quelle stratégie de sortie ?
7. **Monitoring** : comment distinguez-vous le drift marché du drift induit par votre propre politique, et estimez-vous la perf avec les labels de défaut différés (type NannyML CBPE) ?

---
*Synthèse de 3 recherches (serving temps réel · modélisation/MLOps · conformité/souveraineté), état de l'art 2025-2026. Sources détaillées dans les notes de recherche associées si besoin de creuser un point.*
