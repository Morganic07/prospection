# Fiche prep — Scénario "if I had the keys" : système e2e de pricing dynamique @ BNP (stack Azure + équipe)

**Contexte :** support de réflexion pour l'entretien architecte Devoteam (Seifeddine Berrayana, 02/07/2026 18h). Exercice : *« imaginons que tu aies la main sur l'urbanisation et la stack cloud/Azure de la banque — que mettrais-tu en place ? »*
**Interlocuteur :** Seifeddine = **Azure Solutions Architect Expert + GCP Cloud Architect + CKA/CKAD + SAFe RTE**, ex-Team Lead ODDO BHF (banque). → parler **Azure concret + gouvernance + org**, avec le **jugement souverain** comme différenciant.

> Complément de la fiche principale `fiche-prep-architecte-2026-07-02.md` (architecture de référence générique). Ici : la déclinaison **Azure banque grand compte**.

---

## 0. Le geste d'urbanisation qui commande tout : le zonage réglementaire

Avant la stack — **la décision d'archi n°1**, celle qui distingue d'un simple "je pose du Databricks + AKS" :

> Est-ce que le pricing **score une personne physique** (solvabilité, comportement d'un particulier) ? Si oui → **haut risque AI Act (Annexe III §5b) + décision automatisée art. 22 RGPD**. Ça impose d'**isoler physiquement et juridiquement** cette brique. Un tenant Azure en région "France Central" **ne suffit pas** : le Cloud Act expose la donnée face à l'ACPR.

→ Urbanisation en **deux zones de criticité distinctes**, pas un monolithe cloud :

| Zone | Périmètre | Hébergement |
|---|---|---|
| **Zone A — non sensible** | pricing B2B, features marché, agrégats, backtest, MLOps offline | **Azure natif** (France Central + EU Data Boundary) — toute la richesse Azure |
| **Zone B — sensible / régulée** | inférence sur donnée d'un individu, scoring, logs de décision nominatifs | **découplée** : **Azure Confidential Computing + Managed HSM (HYOK)**, ou — mieux pour BNP — **Bleu** (cloud de confiance Capgemini/Orange sur techno Azure, cible SecNumCloud, pensé banques/public), ou **on-prem AKS** pour le cœur le plus sensible |

**Le point qui fait mouche :** Bleu est bâti sur la techno Azure → on garde le savoir-faire, les IaC, les compétences de l'équipe, tout en devenant juridiquement souverain. Réponse technique à l'exit strategy DORA **sans jeter la stack Microsoft**. Arbitrage qu'un pur cloud-native Azure ne voit pas.

---

## 1. Topologie Azure (urbanisation "if I had the keys")

**Azure Landing Zones (CAF) en hub & spoke**, management groups par criticité :

```
Management Group "Pricing Platform"
├── Hub (connectivité, ExpressRoute vers DC BNP, firewall, DNS privé)
├── Spoke "Data & Offline"   → Zone A : lakehouse, training, MLOps
├── Spoke "Online Serving"   → chemin <200ms, isolé, autoscale
├── Spoke "Sovereign/Reg"    → Zone B : confidential/Bleu/on-prem, peering contrôlé
└── Spoke "Governance/Sec"   → Purview, Defender, Sentinel, Key Vault mHSM
```

- **Private Link partout** (zéro endpoint public), **mTLS interne**, ExpressRoute vers les DC BNP.
- **Azure Policy = les garde-fous d'urbanisation codés** : interdiction de région hors UE, chiffrement HYOK obligatoire en Zone B, tags de criticité, deny des SKU non conformes. Les guardrails ne sont pas de la doc, c'est du policy-as-code.
- **DEV / REC / PROD** séparés par landing zone, promotion par GitOps, jamais de flux prod→hors-prod.

---

## 2. La stack end-to-end (couche → Azure natif → fallback souverain → pourquoi)

| Couche | Azure natif (Zone A) | Souverain (Zone B) | Pourquoi ce choix |
|---|---|---|---|
| **Streaming / bus d'événements** | **Event Hubs** (Kafka-compatible) | Redpanda/Kafka sur AKS | Compat Kafka = réversibilité DORA, pas de lock-in protocole |
| **Traitement temps réel** | **Flink sur AKS** (ou Stream Analytics) | idem AKS | event-time, exactly-once, fenêtres — pré-matérialise les features volatiles |
| **Lakehouse** | **ADLS Gen2 + Delta** via **Databricks** (ou Fabric/Synapse) | MinIO/Ceph + Iceberg on-prem | 1 seule définition de feature offline↔online, point-in-time correctness |
| **Feature store** | **Feast sur AKS + Azure Cache for Redis Enterprise** (ou Databricks Feature Store) | Feast + KeyDB on-prem | Redis p99 5-15 ms sur le lookup ; Feast OSS = portable, pas de control-plane SaaS |
| **Entraînement** | **Azure ML** / Databricks ML | Databricks self-managed / Kubeflow | GBM monotone, uplift, backtest ; GPU pool à la demande |
| **Registry / tracking** | **Azure ML Registry + MLflow** | MLflow self-host | source de vérité modèle, lineage version→dataset rejouable (ACPR) |
| **Serving temps réel** | **Triton + FIL backend via KServe sur AKS** (ou AzureML managed endpoints) | KServe sur AKS souverain | FIL sert les arbres p99 <2 ms ; KServe = canary/shadow/traffic-split natifs |
| **API / gateway** | **API Management + AKS ingress (mTLS)** | idem | throttling, auth, un seul A/R sur le chemin |
| **Orchestration** | **Dagster/Airflow sur AKS** (ou ADF) | idem | pipelines offline, réentraînement cadencé *et* événementiel |
| **Observabilité** | **Azure Monitor + App Insights + Managed Grafana/Prometheus + OpenTelemetry** | Prometheus/Grafana self-host | OTel par étape, feature/prediction logging, budget latence traçable |
| **Gouvernance données** | **Microsoft Purview** (catalog, lineage, classification) | Purview + DataHub OSS | lineage décision→features→modèle→version→dataset |
| **Secrets / clés** | **Key Vault Managed HSM — BYOK/HYOK** | mHSM / HSM on-prem | la clé ne quitte jamais le contrôle BNP — mitige le Cloud Act |
| **Sécurité** | **Defender for Cloud + Sentinel (SIEM)** | idem | détection, TLPT DORA, notification incidents |
| **CI/CD** | **Azure DevOps ou GitLab self-host + ArgoCD/Flux (GitOps)** | GitLab self-host | reproductibilité bit-à-bit, promotion auditée |
| **MLOps spécifique** | **Evidently + NannyML** (perf sans label), **Open Bandit Pipeline + VW**, **CausalML/EconML** | idem (OSS, self-host) | le label "défaut" arrive avec des mois de retard → NannyML CBPE estime la perf entre-temps |

---

## 3. Le chemin online concret (<200 ms) sur cette stack

```
Canal B2B2C ▶ API Management (mTLS) ▶ Orchestrateur pricing (AKS)
  ├─ 1 batch-get features → Redis Enterprise           ~12 ms
  ├─ (A) modèle acceptation/risque → Triton+FIL         ~10 ms
  ├─ (B) optimisation sous contraintes (floors/caps/usure/monotonie/fairness) ~5 ms
  ├─ (C) reason codes → TreeSHAP natif                  ~10 ms
  └─ logging décision + PROPENSIONS (indispensable OPE)
```

**Message d'archi :** le budget 200 ms ne se joue **jamais** sur l'inférence (10 ms), mais sur la **somme des queues** — un seul A/R réseau, un seul batch-get, modèle chaud, batching borné, **zéro appel synchrone externe** sur le chemin. Le calcul lourd (Flink) est **hors chemin de requête**. Total réaliste ~80 ms p99, le reste = marge pour les queues + **mode dégradé déterministe** (exigence DORA : si le modèle tombe, on sert un prix règle-based sous 200 ms).

---

## 4. Gouvernance transverse (terrain d'entente — Data Governance/Privacy est dans ses skills)

- **Model Risk Management** : validation indépendante (2ᵉ ligne) **avant** promotion, gate humain 4-eyes, **pas d'auto-promotion en prod**.
- **Garde-fous dans la couche décision, pas dans le modèle** : floors/caps, usure, monotonie, fairness → codés, testés, auditables, indépendants du réentraînement.
- **Fairness continue** : tests disparate impact + fairness causale, pré-lancement **et** en prod (le vrai risque = le proxy surprédictif, pas que la feature interdite).
- **Explicabilité by design** : EBM/glassbox candidat de référence, sinon GBM + monotonie + TreeSHAP servi dans le budget.

---

## 5. L'équipe (Team Topologies — il valorise le team building)

**Une squad stream-aligned "Pricing" (le produit) + une plateforme qui l'outille + du support transverse.** Tu arrives en **top séniorité → tu es l'archi/tech lead de la squad**.

**Squad Pricing (cœur, ~7-8 pers.) :**

| Rôle | Nb | Mission |
|---|---|---|
| **Architecte / Tech Lead** (toi) | 1 | urbanisation, budget latence, arbitrages souverains, cadrage MRM |
| ML Engineers | 2-3 | GBM monotone, serving, feature pipelines |
| Data Engineer (streaming/feature) | 1-2 | Flink, feature store, cohérence offline↔online |
| MLOps / Platform Engineer | 1 | CI/CD, KServe, observabilité, GitOps |
| Data Scientist causal | 1 | uplift, contextual bandits, **OPE** (Doubly Robust/SWITCH) |
| Product Owner (métier pricing banque) | 1 | backlog, contraintes métier, priorisation |

**Équipes transverses (Team Topologies) :**
- **Platform team (MLOps/ML platform)** : *enabling* — fournit feature store, registry, serving en self-service aux squads (aligné modèle Devoteam AI Apps : socle réutilisable / revendable).
- **Complicated-subsystem team** : le **moteur d'optimisation** (contraintes, bandits/OPE) — expertise pointue, encapsulée.
- **Support fractionné, non négociable en banque** : **validateur MRM (2ᵉ ligne, indépendant)**, quant, **DPO/juridique** (art. 22, DPIA), **SRE**, référent fairness/éthique.

**Operating model (parle son langage SAFe RTE) :**
- **Dual-track** : recherche offline (backtest, causal, OPE) **découplée** du delivery online — deux cadences, un seul registry comme point de synchro.
- Squad intégrée dans un **ART** ; toi en interface archi avec le RTE ; PI planning pour aligner squad ↔ plateforme ↔ conformité.
- **Sizing progressif** : démarrer à ~6, scaler vers 10-12 quand le socle plateforme tient (cohérent avec la croissance 24→45 d'AI Apps).

---

## 6. Roadmap de mise en place (si je prends les clés)

1. **Phase 0 (semaines 1-4) — cadrage & zonage** : qualification réglementaire, landing zones + Azure Policy, data contracts **avec propensity logging dès le départ** (l'erreur fatale = l'oublier).
2. **Phase 1 (1-3 mois) — socle** : lakehouse + feature store + registry + CI/CD GitOps + observabilité. Rien en prod, tout reproductible.
3. **Phase 2 (3-5 mois) — 1er modèle en shadow** : GBM monotone + optimisation, serving Triton, **shadow puis canary**, MRM valide avant tout trafic réel.
4. **Phase 3 (5-8 mois) — exploration contrôlée** : contextual bandits + OPE, switchback plutôt qu'A/B (peu de partenaires B2B2C), fairness monitoring continu.
5. **RL offline (CQL/IQL)** = horizon de maturité, **jamais** point de départ (online RL en prod bancaire = anti-pattern réglementaire).

---

## 7. La phrase de synthèse à servir

> *« Sur Azure BNP, je garde toute la richesse Microsoft en Zone A, mais je découple juridiquement le scoring d'individu — Confidential Computing + HYOK, ou mieux Bleu qui reste de la techno Azure — pour tenir l'ACPR et l'exit DORA sans jeter la stack ni les compétences de l'équipe. Et je code les garde-fous en Azure Policy + couche décision, pas dans le modèle. »*

→ Montre **maîtrise Azure (son terrain) + jugement souverain (ton différenciant) + posture de lead d'équipe** — les trois à la fois.
