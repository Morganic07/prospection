# Spec — Découverte d'offres LinkedIn (secteur privé)

Date : 2026-05-18
Statut : validé (brainstorming), à transformer en plan d'implémentation

## Objectif

Ajouter une source de découverte d'opportunités **LinkedIn** au pipeline privé
existant, en réutilisant au maximum l'aval (scoring 2 passes, génération Opus,
tracker). Deux canaux :

1. **Annonces LinkedIn Jobs** — offres formelles, pleinement intégrées au
   pipeline (jusqu'à la génération lettre+CV).
2. **Posts de chasseurs de tête** — opportunités off-market, traitées en
   best-effort : extraction + scoring, sortie = liste à trier manuellement
   (pas de génération auto, dépôt en handoff).

Intention utilisateur : découvrir large via LinkedIn → scorer (registre privé)
→ pour les annonces, générer lettre + CV ; pour les posts, produire une liste
priorisée à traiter à la main.

## Décision d'architecture

**Approche retenue : périmètre A — Jobs d'abord, posts en best-effort.**
Le canal Jobs réutilise le contrat JSON et tout l'aval du pipeline privé
(comme WTTJ). Le canal Posts est isolé en sortie manuelle pour livrer vite de
la valeur sans porter le risque du parsing de texte libre ni d'un nouveau
canal de dépôt.

Transport : tous les appels via `mcp__mcp-linkedin__execute-request`
(serveur MCP HTTP `https://mcp-linkedin.deers.fr`, passe-plat API Unipile,
OAuth déjà fait). Compte Unipile : `J8Wa6cosRSWJwwTpn-RH6Q`
(`mcp__mcp-linkedin__get_current_account`). Endpoint pivot :
`POST /api/v1/linkedin/search` (paginé par `cursor`).

## Composants

### Nouveau skill `linkedin-search`

`.claude/skills/linkedin-search/SKILL.md`, calqué sur
`welcometothejungle-search` (brique de découverte, jamais de candidature).

#### Canal Jobs (pleinement intégré)

- `POST /api/v1/linkedin/search` body
  `{api:"classic", category:"jobs", keywords:<terme>, location|region,
  seniority, presence, date_posted, sort_by:"date"}`.
- Itération sur libellés larges réutilisés de WTTJ (« Machine Learning »,
  « Head of AI », « CTO », « Data Scientist », « AI Engineer »…).
- Pagination via `cursor` jusqu'à profondeur N (paramètre, défaut à fixer au
  premier run selon le volume réel).
- URL publique : `https://www.linkedin.com/jobs/view/<id>`.
- Détail pass 2 (description) : `GET /api/v1/linkedin/jobs/{job_id}`.
- Émet **le contrat JSON identique à WTTJ**, une ligne par offre :
  `{"url","titre","employeur","domaine","lieu","source":"linkedin","secteur":"prive"}`.
- Dédoublonnage par URL contre `candidatures.json` (même exclusion que les
  autres skills de découverte).

#### Canal Posts (best-effort, tri manuel)

- `POST /api/v1/linkedin/search` body
  `{api:"classic", category:"posts", keywords:<termes recrutement>,
  date_posted:"past-week", sort_by:"date"}`.
- Termes recrutement combinant signal d'embauche + rôle (ex. « recrute Head
  of AI », « we're hiring machine learning », « poste CTO IA », « #hiring »).
- Option : `GET /api/v1/users/{identifier}/posts` sur une **liste de chasseurs
  de tête** configurée en tête du SKILL.md (identifiants LinkedIn).
- Parsing du texte par agent → `{employeur?, titre?, lien_externe?}` ; faible
  confiance → flag `à vérifier`, jamais promu automatiquement.
- Sortie : table Markdown datée `linkedin-posts-AAAA-MM-JJ.md` à la racine du
  workspace, colonnes : Score | Auteur | Titre supposé | Employeur supposé |
  Lien | Extrait | Statut(`à vérifier`/`exploitable`).
- Dépôt : message LinkedIn au posteur ou lien externe → **handoff, jamais
  email** (cohérent feedback-franceconnect-handoff). Un post portant une vraie
  URL d'offre externe peut être promu manuellement dans le flux Jobs.

### Aval réutilisé (inchangé)

`scripts/score.py --secteur prive` → `scripts/score_agent.py --secteur prive`
→ `scripts/generate_letter.py --registre prive` → tracker
(`source=linkedin`, `secteur=prive`). Aucune modification de ces scripts :
le canal Jobs respecte le contrat JSON existant.

### Intégration `lancer-recherche-fp`

Ajout d'une branche LinkedIn analogue à la branche WTTJ (découverte
`source=linkedin, secteur=prive` → scoring 2 passes → génération offres
`score_agent >= 7`). Le canal Posts n'entre pas dans cette branche
automatisée (sortie manuelle uniquement).

## Flux de données

```
Jobs   : linkedin-search → JSON lines → score.py → score_agent.py
         → generate_letter.py → tracker (source=linkedin)
Posts  : linkedin-search → parse agent → linkedin-posts-AAAA-MM-JJ.md
         → tri manuel → (promotion manuelle éventuelle vers flux Jobs)
```

## Gestion d'erreurs

- Offre retirée / 404 sur `GET /jobs/{id}` → classer `refusé` (comme les
  autres skills).
- Erreur Unipile / rate-limit → backoff, arrêt de la page en cours, report
  à l'utilisateur (pas de retry agressif).
- Auth expirée (`Needs authentication`) → handoff : l'utilisateur relance
  l'auth via `/mcp`, jamais d'identifiants manipulés.
- Post à faible confiance de parsing → reste en triage `à vérifier`, jamais
  promu auto.
- Réponse de schéma inattendu au premier run → arrêt, documentation du
  schéma réel observé avant d'élargir (cf. Vérification).

## Vérification (procédure datée dans le SKILL.md)

Premier run = dry-run sur **un seul mot-clé Jobs** :

1. Confirmer le schéma de réponse réel de `POST /linkedin/search`
   (`category:"jobs"`) : champs id / intitulé / entreprise / lieu / URL, et
   modalité de passage du `account_id` (query vs body).
2. Vérifier que les lignes émises respectent le contrat JSON (champs, types).
3. Vérifier le dédoublonnage contre `candidatures.json`.
4. Mini-run `score.py --secteur prive` sur l'échantillon.

Contraintes vérifiées (schéma réel, paramètres de pagination, pièges)
documentées **et datées** dans le SKILL.md, à la manière de
`welcometothejungle-search`.

## Hors périmètre (YAGNI, reporté)

- Registre de lettre « approche recruteur ».
- Dépôt automatisé de message LinkedIn / InMail.
- Monitoring planifié (cron) des posts de recruteurs.
- API `sales_navigator` / `recruiter` (la recherche `classic` suffit).

Ces éléments seront reconsidérés une fois le canal Jobs éprouvé en
production.
