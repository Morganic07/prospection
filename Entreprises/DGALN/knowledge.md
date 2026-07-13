# DGALN — connaissance stable

Direction générale de l'aménagement, du logement et de la nature (ministère de la Transition écologique).
Urbanisme, logement, eau, biodiversité. ~600 agents en centrale + 12 000 en services déconcentrés.
DG : Philippe Mazenc. Implantation : Tour Séquoia, La Défense.

## Poste visé

**Data product owner et référent(e) IA de la DGALN** — réf. 2026-2297433, catégorie A.
Rattachement : mission numérique, pôle Données. Lettre + CV envoyés le 25/06/2026
(titre du CV : « Data Product Owner | Référent IA souveraine | MLOps & conduite du changement »).

### 🔑 C'est la succession d'Ambroise Coulomb

`linkedin.com/in/ambroise-coulomb-88b234a2` — **Data Project Manager à la DGALN de juin 2022 à juin 2025**.
Siège vacant depuis ~1 an, ce qui explique le besoin de Cyril Miras (fraîchement promu) d'être soulagé.
Sa fiche LinkedIn décrit le **contenu réel du poste**, mieux que l'annonce :

- définir la vision de l'offre Données de la direction ;
- **accompagnement à la création de startups d'État** ;
- analyse de données : **dbt, Python, Apache Superset** ;
- outils de visualisation pour le pilotage des politiques publiques ;
- **formation des agents aux outils numériques (Grist, Superset)** ;
- publication de jeux de données sur data.gouv ;
- **anonymisation de jeux de données en vue de leur publication** ;
- recrutement.

Parcours : ENSAE + M2 Data Sciences Paris-Saclay + HEC ; avant : Atos (IA explicable), papernest, Chappuis Halder.

**Trois conséquences :**
1. **Stack BI = Apache Superset + Grist, PAS Metabase.** (Le Metabase venait du passé DossierFacile de Marie Péju.)
2. **L'anonymisation avant publication est une mission explicite du poste** — et c'est le terrain de recherche
   de Cyril Miras (CNIL, Imperial Computational Privacy Group). Sujet à traiter en profondeur, pas en passant.
3. **La formation des agents est une exigence, pas un bonus** → l'axe formateur IA (ORPI, Cronite) est central.

## L'équipe

### Cyril Miras — responsable de la mission numérique (+ RSSI)

`linkedin.com/in/cyril-miras-26498b193` — **responsable depuis mai 2026** (adjoint depuis sept. 2023, son premier
poste). Corps des IPEF, ~27 ans. Délégation de signature au JO du 04/06/2026.
Louis-le-Grand (MP) → **Polytechnique X2018** → **master MVA** (ENPC) → mastère politiques publiques dév. durable.
Stages de recherche : **Imperial College, Computational Privacy Group** (attaques sur données de localisation
agrégées, 2021) et **CNIL** (anonymisation de données GPS, 2022). Terrain : DEAL Guadeloupe 2023 (déperditions
d'eau). Colleur de maths, médiation scientifique. TOEIC 990/990.

⚠️ **Son headline LinkedIn est périmé** : il affiche encore « Adjoint au responsable de la mission numérique ».
**Ne jamais le désigner comme adjoint.**

### Pôle Données (profils vérifiés le 13/07/2026 via MCP Unipile)

- **Marie Péju** — data analyst freelance depuis sept. 2025, mission libellée « DGALN | Vert Impact »
  → probablement la mesure d'impact du **Fonds Vert**. `linkedin.com/in/marie-péju-b3033457`
  **Pair senior, pas junior** : ~10 ans d'XP (MFG Labs, OVO Energy Londres, Auchan / Marketing Mix Modeling,
  actuariat santé chez ActuRx, DossierFacile), M2 Modélisation aléatoire (Paris Cité). Chez DossierFacile elle
  faisait déjà des **tests de pertinence de modèles IA dans l'administration** (Airflow, Metabase). Aussi
  formatrice data literacy. → Alliée naturelle sur « on mesure avant de croire ». Ne jamais en parler comme
  d'une ressource à piloter.

- **Cheikh Niang** — géomaticien depuis janv. 2026 (stage/alternance, M2 Géomatique Paris 8 **qui se termine
  en juillet 2026** → sa continuité est une question ouverte). `linkedin.com/in/cheikh-niang-193b52329`
  Sous-direction Territoires et Usagers. Fait tourner de l'**extraction LLM sur les décisions du Conseil d'État
  et des cours administratives d'appel** (R/Python, PostGIS) pour bâtir une base spatiale de l'usage des sols
  depuis 1990, au service du **ZAN / sobriété foncière**. Docker, Git, QGIS/ArcGIS.
  → **Meilleur angle IA du dossier** : cette extraction tourne déjà mais rien n'indique qu'elle soit **évaluée**.
  C'est exactement la valeur d'un référent IA — « quel taux d'erreur, sur quel jeu de référence annoté ? ».
  Transposer le raisonnement bot-dtnum (jeu d'éval, métriques, résultats négatifs assumés) valorise son travail
  au lieu de le concurrencer.

- **Data engineer : introuvable sur LinkedIn** (prestataire ? pas de profil public). Ne pas faire semblant de
  le connaître — c'est même une bonne question à poser.

- **Yasna Bedja** — chargée de mission mobilité et **recrutement** DGALN : probable interlocutrice RH du process.

### Écosystème

**Christel Fiorina** (`linkedin.com/in/christel-fiorina`) — IGEDD, MBA Data & IA, **co-fondatrice de la startup
d'État « Inspection augmentée »**, « intrapreneuse IA ». Confirme que le réflexe startup d'État est vivant au
ministère — cohérent avec le volet « accompagnement à la création de startups d'État » du poste.

## Leur terrain technique

- **Datahub en construction** (forge ministérielle, dépôts publics) : `datahub-airflow` (commit du 08/07/2026 !),
  `datahub-api-aln`, `datahub-fonds-vert-api`. Modèles **dbt** : Fonds Vert, **Propluvia** (restrictions
  sécheresse), SNE (logement social), SIDAUH (urbanisme/habitat). Outil `dgaln-data-tools` (Python : Grist,
  Démarches Simplifiées, data.gouv.fr).
- **Chantier phare : plateforme data du Fonds Vert** — budget raboté à ~840 M€ en 2026 (vs 1,15 Md€ en 2025)
  → pilotage par la donnée sous contrainte budgétaire ; la mesure d'impact devient critique.
- **Produits DGALN** : GPU (Géoportail de l'urbanisme, avec l'IGN), **RNB** (référentiel de 48 M+ bâtiments,
  ID unique), Démat.ADS / PLAT'AU (bascule Sitadel3 en mars 2026).

## Cadre IA de l'État (contexte 2026)

- Plan « Notre IA » (16/06/2026) : assistant IA vers ~1 M d'agents, 655 M€ d'infra souveraine.
- La DINUM devient **Ariane** (dir. Walter Arnaud). **Albert API = instance d'OpenGateLLM**, socle d'inférence
  souverain mutualisé (+ SIAAG). Réflexe à afficher : « je branche la DGALN sur les briques mutualisées avant
  de construire ».
- **IA frugale** : feuille de route Numérique et IA du pôle ministériel (sept. 2025), objectif « champion de
  l'IA frugale » (NumEcoEval, Ecolab/CGDD). Le mot « sobriété » de la fiche de poste vient de là.

## Historique du process

Voir `history.md` (racine) — invitation du 08/07, report du 10/07, entretien tenu le 13/07/2026 13h30 en visio
avec Cyril Miras. Brief de préparation : `Entreprises/DGALN/brief-entretien-2026-07-13.md`.
