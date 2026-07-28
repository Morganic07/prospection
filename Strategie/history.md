# Stratégie — Historique des décisions

Format : `YYYY-MM-DD HH:MM — [décision ou événement stratégique]`

---

2026-05-18 — Mise en place de la veille automatisée LinkedIn + scoring des offres. Seuil de shortlist fixé à 7/10.

2026-05-21 — Automatisation complète du workflow de candidature : génération lettre + CV adapté via Opus 4.7 + draft Gmail via Apps Script.

2026-05-23 — Extension aux ESN (Accenture, Eviden) via ATS automatisé (Playwright). 64 candidatures cumulées depuis le début de la recherche.

2026-07-12 — **Fin de recherche en vue : offre Devoteam AI Apps acceptée (10/07).** Décisions de François :
- **DGALN (13/07) et DINUM (15/07) sont poursuivis comme COMPARAISON RÉELLE** face à Devoteam (public vs ESN), pas comme entretiens de courtoisie. Les deux process vont à leur terme avant décision finale.
- **Tomorro : abandon acté** (process figé depuis l'étape 1 du 02/06, deux relances sans réponse).
- Plus aucune nouvelle candidature à lancer ; le pipeline se concentre sur les 3 dossiers ouverts (Devoteam signé, DGALN, DINUM).

## 2026-07-13 — Arbitrage à venir : DGALN vs Devoteam

L'entretien DGALN du 13/07 s'est très bien passé : **Cyril Miras est intéressé et va vérifier auprès des RH
s'ils peuvent monter à 90 k€** (François avait demandé 110-120 k€, comme il l'avait fait chez Devoteam).
L'arbitrage devient concret — et il ne se joue **pas** sur le salaire.

| | **Devoteam AI Apps** | **DGALN** |
|---|---|---|
| Statut | **Offre acceptée** (10/07), CDI confirmé | Entretien passé, réponse d'ici fin juillet |
| Rémunération | **90 k€ fixe** (accord SMS Maxence du 03/07 ; cible 110-120 k€ abandonnée le 03/07 au profit de la mission BNP Cardif) | **90 k€** (à confirmer par les RH) |
| Congés | standard privé (~25 j) | **45 jours/an** (~20 de plus, soit ~8 % du temps annuel) |
| Démarrage | **août 2026** | **1er octobre 2026** |
| Nature | ESN, mission client (BNP Cardif) | Administration centrale, pôle data de 3 personnes |
| Évolution salariale | évaluations annuelles en mars, **pas de réévaluation automatique** ; la revoyure à 12 mois actée à l'oral n'est **pas reprise par écrit** | grille contractuelle FP |

### 💡 Le salaire n'est PAS le critère

**Les deux offres sont à 90 k€.** Et la DGALN ajoute ~20 jours de congés par an, soit ~8 % de temps de travail
en moins à rémunération égale — donc à **taux horaire, la DGALN est devant**.

L'arbitrage se joue donc uniquement sur : nature du travail (piloter un pôle data public vs mission client en
ESN), impact (politique publique, temps long) et risque (Devoteam est signé, la DGALN ne l'est pas).

⚠️ **Le vrai problème est le calendrier.** La proposition salariale formelle DGALN n'arrive que **mi-septembre**,
alors que le démarrage Devoteam est prévu en **août**. François serait en poste chez Devoteam depuis ~6 semaines
(mission BNP Cardif engagée) au moment de trancher, et devrait démissionner en période d'essai. Sortie :
**découpler la réponse RH sur les 90 k€ (qui arrivera vite) de la proposition formelle (administrative)** —
c'est la première qui décide. Demande formulée à Cyril en fin d'entretien.

**À trancher avant fin juillet :** à salaire égal et avec plus de congés, est-ce que le poste DGALN vaut le coût
relationnel d'une démission en période d'essai chez Devoteam — sachant que la DGALN n'a encore rien signé ?

## 2026-07-21 — Arbitrage DGALN vs Devoteam : tranché de fait, la DGALN se retire

Le dilemme « à trancher avant fin juillet » s'est résolu tout seul : **Cyril Miras confirme par mail (21/07)
que les RH ne suivront pas sur les 90 k€** (« vraisemblablement pas à la hauteur de vos prétentions
salariales »). Pas de proposition formelle en septembre, pas de démission en période d'essai à envisager.
**Devoteam reste la voie unique : CDI signé, démarrage lundi 3 août chez BNP Paribas Cardif.** Les fronts
encore ouverts (DINUM, Geopost/Soluxan, Tenth Revolution) sont des opportunités parallèles, plus des
alternatives à arbitrer contre Devoteam avant le démarrage.

## 2026-07-27 — Profils Collective.work et Malt mis à jour (positionnement « adoption du dev assisté par IA »)

Déploiement effectué par Claude via l'extension Chrome (connexions manuelles par François), sur la base
de `Strategie/2026-07-27-maj-profils-collective-malt.md`. Adaptations découvertes en route :
les titres sont limités à **50 caractères sur les deux plateformes** et l'intro Collective à **500 caractères**
→ textes condensés.

**Collective.work :**
- Titre : « Coach adoption IA équipes de dev — Claude Code » (46/50).
- Intro condensée (499/500) : passage à l'échelle de la pratique d'équipe, workflows agentiques, ClaudeCoder,
  25 ans d'ingénierie (Thales/Safran/ArianeGroup), références ORPI/Groupama/SPIE/Cronite/iTrust, FR/EN.
- Expertises ajoutées (taxonomie) : AI, Copilot, LLMs / Large language models, Training, Coaching,
  Agile Coaching, Change Management. « Claude Code » et « Cursor » absents de la taxonomie (suggestion envoyée).
  Les 12 expertises existantes ont été conservées.
- Photo de profil remplacée par celle de Malt/LinkedIn.

**Malt :**
- Titre : « Coach adoption IA équipes de dev — Claude Code » (identique à Collective).
- Description remplacée par le texte préparé (intégral, avec puces).
- Compétences (14) : Gestion de projet, Conduite du changement, Conception et déploiement d'agents IA,
  IA générative (conservées) + Claude Code, Cursor, Github Copilot, Adoption de l'IA, Formation,
  coaching d'équipe, TDD, Code Review, MLOps, Automatisation. Retirées : SaaS, Direction générale,
  Python, ML&DL, NLP, Langchain, Hugging Face, Data science, Pytorch, Docker, Kubernetes.
- Catégorie : « Coach Agile » (Principal). ⚠️ A remplacé les 3 anciennes (Architecte & Urbaniste SI,
  Ingénieur IA, Tech Executive) — à réévaluer si besoin.
- Disponibilité : « 3 jours par semaine », puis corrigée le jour même à « À temps plein » à la demande de François.
- TJM inchangé (1 100 €/j affiché).

Objectif : capter d'autres missions du créneau Geopost / Tenth Revolution.

2026-07-28 — **POST LINKEDIN PUBLIÉ : « Vos équipes ont été formées à l'IA. Six mois plus tard, rien n'a changé. »** (via MCP Unipile, id 7487955021951610880, url https://www.linkedin.com/feed/update/urn:li:activity:7487955021951610880/). Post d'autorité SANS offre (choix de François) : pourquoi les 4 dispositifs du marché (formation catalogue, formation éditeur, pilote accompagné, licences seules) ne créent pas l'adoption dans les grandes équipes + le concept signature « architecture IA qui garde la mémoire de l'entreprise ». Co-écrit par les 3 cerveaux (fact-check Raichu : chiffres DORA 90 %, GitClear -74 % vérifiés ; cadrage Pikachu : cibler les « déployés confiants », pas de pique contre les acteurs), vulgarisé sur exigence de François (règle nouvelle : compréhensible par un lycéen entrant en licence info). Le post « audit » avec offre reste EN ATTENTE de l'arbitrage François+Morgane sur « qui livre » ; le post AI Act séparé reste disponible. Suivi : impressions/réactions à J+2 et J+7.
