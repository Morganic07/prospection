# LinkedIn Search Discovery — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a `linkedin-search` discovery skill that finds private-sector AI/tech opportunities via the Unipile LinkedIn MCP — Jobs channel fully wired into the existing private pipeline, headhunter-posts channel as a best-effort manual triage list.

**Architecture:** Procedural skill (Markdown `SKILL.md`, no new Python) calqué sur `welcometothejungle-search`. The Jobs channel emits the same JSON contract as WTTJ and reuses `score.py`/`score_agent.py`/`generate_letter.py` unchanged. The Posts channel produces a dated Markdown triage table only. All API access goes through `mcp__mcp-linkedin__execute-request` against Unipile (`POST /api/v1/linkedin/search`).

**Tech Stack:** Claude Code skill (Markdown), Unipile LinkedIn API via MCP `mcp-linkedin`, existing Python scoring scripts (`scripts/score.py`, `scripts/score_agent.py`), git.

**Spec:** `docs/superpowers/specs/2026-05-18-linkedin-search-design.md`

---

## File Structure

- Create: `.claude/skills/linkedin-search/SKILL.md` — the discovery skill (Jobs + Posts procedures, verified constraints, dated).
- Create: `docs/superpowers/notes/2026-05-18-linkedin-api-schema.md` — recorded real response schema from the verification probes (input to the SKILL.md field mapping).
- Modify: `.claude/skills/lancer-recherche-fp/SKILL.md` — add a "Source LinkedIn (secteur privé)" section mirroring the WTTJ section + a Posts triage note.
- Modify: `CLAUDE.md` — add `linkedin-search` to the Fichiers clés table and a Points d'attention bullet for the `mcp-linkedin` MCP.

The skill is the unit of work; the notes file is a verification artifact that de-risks the schema unknown before any SKILL.md content is written.

---

## Task 1: Verify the Jobs search API and record the real schema

**Files:**
- Create: `docs/superpowers/notes/2026-05-18-linkedin-api-schema.md`

- [ ] **Step 1: Confirm the authenticated account**

Call MCP tool `mcp__mcp-linkedin__get_current_account` (no args).
Expected: `{"account_id":"J8Wa6cosRSWJwwTpn-RH6Q"}`. If different, use the returned value everywhere below.

- [ ] **Step 2: Probe a single-keyword Jobs search**

Call `mcp__mcp-linkedin__execute-request` with this HAR object (substitute `<ACCOUNT_ID>` from Step 1):

```json
{
  "harRequest": {
    "method": "post",
    "url": "https://api2.unipile.com:13465/api/v1/linkedin/search",
    "queryString": [{ "name": "account_id", "value": "<ACCOUNT_ID>" }],
    "headers": [{ "name": "Content-Type", "value": "application/json" }],
    "postData": {
      "mimeType": "application/json",
      "text": "{\"api\":\"classic\",\"category\":\"jobs\",\"keywords\":\"Machine Learning\",\"sort_by\":\"date\"}"
    }
  }
}
```

Expected: HTTP 200 with a JSON body containing a list of job entries. If the result is large it is saved to a tool-results file — read it via Python by character slicing (lines are long), not Read offset/limit.

- [ ] **Step 3: If account_id placement is rejected, try the body variant**

If Step 2 returns 4xx complaining about `account_id`, retry the same call with `account_id` added inside `postData.text` JSON instead of `queryString`. Record which placement worked.

- [ ] **Step 4: Record the verified schema**

Create `docs/superpowers/notes/2026-05-18-linkedin-api-schema.md` with the actual observed structure. Fill every `<...>` from the real response:

```markdown
# LinkedIn API — schéma vérifié (2026-05-18)

## Auth
- account_id : J8Wa6cosRSWJwwTpn-RH6Q
- Passage account_id : <queryString | body>

## POST /api/v1/linkedin/search — category:"jobs"
- Chemin liste des offres dans la réponse : <ex. .items / .data / .elements>
- Champ ID offre : <chemin>
- Champ intitulé : <chemin>
- Champ entreprise : <chemin>
- Champ lieu : <chemin>
- URL publique offre : https://www.linkedin.com/jobs/view/<id>
- Pagination : champ curseur = <ex. .cursor / .paging.next> ; param de requête pour page suivante = <ex. "cursor">
- Exemple brut d'une entrée (tronqué) :
  <coller 1 entrée réelle>
```

- [ ] **Step 5: Commit**

```bash
git add docs/superpowers/notes/2026-05-18-linkedin-api-schema.md
git commit -m "docs: schéma vérifié API LinkedIn Jobs (probe Unipile)

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

## Task 2: Verify the Posts search API and append to the schema notes

**Files:**
- Modify: `docs/superpowers/notes/2026-05-18-linkedin-api-schema.md`

- [ ] **Step 1: Probe a single-keyword Posts search**

Call `mcp__mcp-linkedin__execute-request` (substitute `<ACCOUNT_ID>` and use the account_id placement verified in Task 1 Step 3):

```json
{
  "harRequest": {
    "method": "post",
    "url": "https://api2.unipile.com:13465/api/v1/linkedin/search",
    "queryString": [{ "name": "account_id", "value": "<ACCOUNT_ID>" }],
    "headers": [{ "name": "Content-Type", "value": "application/json" }],
    "postData": {
      "mimeType": "application/json",
      "text": "{\"api\":\"classic\",\"category\":\"posts\",\"keywords\":\"recrute Machine Learning\",\"date_posted\":\"past-week\",\"sort_by\":\"date\"}"
    }
  }
}
```

Expected: HTTP 200 with a list of post entries.

- [ ] **Step 2: Append the verified Posts schema**

Append to `docs/superpowers/notes/2026-05-18-linkedin-api-schema.md`. Fill every `<...>` from the real response:

```markdown

## POST /api/v1/linkedin/search — category:"posts"
- Chemin liste des posts : <chemin>
- Champ URL du post : <chemin>
- Champ auteur (nom) : <chemin>
- Champ headline/titre auteur : <chemin>
- Champ texte du post : <chemin>
- Champ date : <chemin>
- Valeurs valides observées pour date_posted : <ex. past-24h / past-week / past-month>
- Exemple brut d'une entrée (tronqué) :
  <coller 1 entrée réelle>
```

- [ ] **Step 3: Commit**

```bash
git add docs/superpowers/notes/2026-05-18-linkedin-api-schema.md
git commit -m "docs: schéma vérifié API LinkedIn Posts (probe Unipile)

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

## Task 3: Write the `linkedin-search` skill

**Files:**
- Create: `.claude/skills/linkedin-search/SKILL.md`
- Reference: `docs/superpowers/notes/2026-05-18-linkedin-api-schema.md` (Tasks 1–2), `.claude/skills/welcometothejungle-search/SKILL.md` (style template)

- [ ] **Step 1: Write the skill file**

Create `.claude/skills/linkedin-search/SKILL.md` with exactly this content. Wherever it says `«schéma: …»`, substitute the concrete JSON path recorded in `docs/superpowers/notes/2026-05-18-linkedin-api-schema.md` (these are verified constants, not placeholders):

````markdown
---
name: linkedin-search
description: Rechercher et extraire des opportunités IA/tech du secteur privé sur LinkedIn via l'API Unipile (MCP mcp-linkedin). Utiliser ce skill quand l'utilisateur veut découvrir, lister ou scraper des offres LinkedIn (annonces Jobs) ou des posts de chasseurs de tête, en amont du scoring secteur privé.
---

# Recherche d'opportunités LinkedIn (privé)

Découverte privée via l'API Unipile, en amont du pipeline (scoring
`--secteur prive`). La candidature elle-même n'est PAS gérée ici.

Transport : `mcp__mcp-linkedin__execute-request` (serveur MCP HTTP
`https://mcp-linkedin.deers.fr`, OAuth déjà fait). Compte Unipile :
`J8Wa6cosRSWJwwTpn-RH6Q` (vérifier via `mcp__mcp-linkedin__get_current_account`).
Endpoint pivot : `POST /api/v1/linkedin/search`.

## Contraintes vérifiées (2026-05-18)

- Passage `account_id` : «schéma: Passage account_id».
- Jobs — liste : «schéma: Chemin liste des offres» ; URL publique :
  `https://www.linkedin.com/jobs/view/<id>`.
- Pagination : curseur = «schéma: champ curseur», param requête =
  «schéma: param page suivante».
- Posts — liste : «schéma: Chemin liste des posts».

## Canal Jobs (intégré au pipeline)

1. Pour chaque libellé large (réutiliser ceux de
   [[welcometothejungle-search]] : « Machine Learning », « Head of AI »,
   « CTO », « Data Scientist », « AI Engineer »…), appeler
   `mcp__mcp-linkedin__execute-request` :

   ```
   POST https://api2.unipile.com:13465/api/v1/linkedin/search?account_id=<ID>
   body: {"api":"classic","category":"jobs","keywords":"<libellé>",
          "sort_by":"date","date_posted":"past-month","presence":"remote"}
   ```

2. Paginer via le curseur «schéma: champ curseur» jusqu'à profondeur N
   (défaut 2 pages/libellé ; ajuster selon volume) ou absence de curseur.
3. Pour chaque entrée, extraire via les chemins vérifiés :
   id → URL `https://www.linkedin.com/jobs/view/<id>`, intitulé, entreprise,
   lieu.
4. Dédoublonner par URL contre `candidatures.json` (charger la liste,
   exclure les URLs déjà vues).
5. Émettre **une ligne JSON par offre**, contrat identique à WTTJ :
   `{"url","titre","employeur","domaine","lieu","source":"linkedin","secteur":"prive"}`
   (`domaine` = libellé de recherche).
6. Pass 2 : description complète via
   `GET /api/v1/linkedin/jobs/{id}?account_id=<ID>`. Si 404 / offre
   retirée → classer `refusé` (ne pas émettre).
7. Agréger toutes les lignes, dédoublonner par URL. La suite (scoring,
   génération) est pilotée par [[lancer-recherche-fp]].

## Canal Posts (best-effort, tri manuel)

1. Appeler :

   ```
   POST https://api2.unipile.com:13465/api/v1/linkedin/search?account_id=<ID>
   body: {"api":"classic","category":"posts",
          "keywords":"<terme recrutement>","date_posted":"past-week",
          "sort_by":"date"}
   ```

   Termes recrutement : combiner signal d'embauche + rôle, ex. « recrute
   Head of AI », « we're hiring machine learning », « poste CTO IA »,
   « #hiring data scientist ».
2. Option : suivre des chasseurs de tête ciblés via
   `GET /api/v1/users/{identifier}/posts?account_id=<ID>`. Liste des
   identifiants à maintenir ici (vide au départ) :
   ```
   CHASSEURS = []   # identifiants LinkedIn, ex. "jdupont-recruteur"
   ```
3. Pour chaque post : extraire URL, auteur, headline, texte (chemins
   vérifiés). Parser le texte pour déduire `employeur`, `titre`,
   `lien_externe` si présents ; sinon statut `à vérifier`.
4. Écrire une table Markdown datée `linkedin-posts-AAAA-MM-JJ.md` à la
   racine du workspace :

   | Score | Auteur | Titre supposé | Employeur supposé | Lien | Extrait | Statut |
   |-------|--------|---------------|-------------------|------|---------|--------|

   `Score` = score mot-clé via `scripts/score.py` sur un pseudo-objet
   `{"titre":<titre supposé>,"domaine":<texte>}`. Trier par score décroissant.
5. **Aucune génération auto.** Dépôt = message LinkedIn au posteur ou lien
   externe → **handoff utilisateur, jamais email** (cf.
   [[feedback-franceconnect-handoff]]). Un post portant une vraie URL
   d'offre externe peut être promu manuellement dans le flux Jobs.

## Pièges connus

1. `account_id` obligatoire sur chaque appel (placement vérifié ci-dessus).
2. Auth expirée → réponse « Needs authentication » : handoff, l'utilisateur
   relance `/mcp` ; jamais d'identifiants manipulés.
3. Réponses volumineuses : lire le fichier tool-results en Python par
   tranches de caractères (lignes trop longues pour Read).
4. Erreur Unipile / rate-limit : backoff, arrêter la page courante,
   reporter à l'utilisateur ; pas de retry agressif.
5. Posts à faible confiance : rester en `à vérifier`, jamais promus auto.

## Canal de candidature

Jamais d'email. Jobs → pipeline privé (cf. [[lancer-recherche-fp]]).
Posts → tri manuel + handoff.
````

- [ ] **Step 2: Verify the skill file is well-formed**

Run:
```bash
head -5 .claude/skills/linkedin-search/SKILL.md && grep -c "schéma:" .claude/skills/linkedin-search/SKILL.md
```
Expected: YAML frontmatter `name: linkedin-search` visible, and the `grep -c` count is `0` (every `«schéma: …»` token has been replaced with a concrete path). If the count is not 0, replace the remaining tokens from the notes file.

- [ ] **Step 3: Commit**

```bash
git add .claude/skills/linkedin-search/SKILL.md
git commit -m "feat: skill linkedin-search (découverte Jobs + posts privé)

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

## Task 4: Validate the Jobs JSON contract against the scoring pipeline

**Files:**
- Reference: `scripts/score.py` (consumes JSON lines from stdin, `--secteur prive`)

- [ ] **Step 1: Write the failing contract check**

Create a throwaway sample line representative of what the skill emits and pipe it through the real scorer. Run:

```bash
printf '%s\n' '{"url":"https://www.linkedin.com/jobs/view/123","titre":"Machine Learning Engineer","employeur":"Acme","domaine":"Machine Learning","lieu":"Paris","source":"linkedin","secteur":"prive"}' | python3 scripts/score.py --seuil 0 --secteur prive
```

Expected: exactly one JSON line printed, identical fields plus an added `score_keyword` integer. This proves the emitted contract is consumable by the existing pipeline with zero script changes.

- [ ] **Step 2: Verify a malformed line is rejected loudly**

Run:
```bash
printf '%s\n' '{"titre":"x"' | python3 scripts/score.py --seuil 0 --secteur prive; echo "exit:$?"
```
Expected: a non-zero exit (JSON decode error) — confirms the skill must emit valid JSON per line, no silent pass-through.

- [ ] **Step 3: Record the contract check in the skill**

Append this section to the end of `.claude/skills/linkedin-search/SKILL.md`:

````markdown

## Auto-test du contrat (à lancer après un dry-run)

```bash
head -1 <(<lignes émises>) | python3 scripts/score.py --seuil 0 --secteur prive
```
Doit ressortir la ligne avec `score_keyword` ajouté. Sinon, le contrat JSON
est cassé : corriger l'extraction avant d'élargir.
````

- [ ] **Step 4: Commit**

```bash
git add .claude/skills/linkedin-search/SKILL.md
git commit -m "test: auto-test contrat JSON linkedin-search vs score.py

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

## Task 5: Integrate the LinkedIn source into the orchestrator

**Files:**
- Modify: `.claude/skills/lancer-recherche-fp/SKILL.md` (insert after the WTTJ section, before `## Pieges connus a eviter`)

- [ ] **Step 1: Add the LinkedIn source section**

Insert this block immediately before the line `## Pieges connus a eviter` in `.claude/skills/lancer-recherche-fp/SKILL.md`:

```markdown
## Source LinkedIn (secteur privé)

Découverte via le skill [[linkedin-search]]. Pipeline (canal Jobs) :

1. Découverte LinkedIn Jobs → lignes JSON `source=linkedin, secteur=prive`.
2. Dédoublonnage vs `candidatures.json` (par URL).
3. Pass 1 : `python3 scripts/score.py --seuil 4 --secteur prive`
4. Description complète via `GET /api/v1/linkedin/jobs/{id}` (cf. linkedin-search).
5. Pass 2 : `python3 scripts/score_agent.py --secteur prive`
6. Tri, présentation, STOP (sélection utilisateur).
7. Génération : `python3 scripts/generate_letter.py --registre prive '<offre_json>'`
8. Dépôt : handoff (lien LinkedIn / site employeur ; jamais email/draft).
9. Tracker : statut + `source=linkedin`, `secteur=prive`.

Canal **Posts** : hors pipeline automatisé. `linkedin-search` produit
`linkedin-posts-AAAA-MM-JJ.md` à trier manuellement (dépôt handoff,
jamais email). Promotion manuelle possible vers le canal Jobs.
```

- [ ] **Step 2: Verify the insertion**

Run:
```bash
grep -n "Source LinkedIn\|source=linkedin\|Pieges connus a eviter" .claude/skills/lancer-recherche-fp/SKILL.md
```
Expected: the LinkedIn section lines appear immediately before `## Pieges connus a eviter`.

- [ ] **Step 3: Commit**

```bash
git add .claude/skills/lancer-recherche-fp/SKILL.md
git commit -m "feat: branche LinkedIn dans lancer-recherche-fp (Jobs pipeline + posts triage)

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

## Task 6: Update project documentation

**Files:**
- Modify: `CLAUDE.md`

- [ ] **Step 1: Add the skill to the Fichiers clés table**

In `CLAUDE.md`, in the "Fichiers clés" table, add this row after the `linkedin-profile-sync` row:

```markdown
| `.claude/skills/linkedin-search/` | Skill : découverte d'offres/posts LinkedIn privé via Unipile (MCP `mcp-linkedin`) |
```

- [ ] **Step 2: Add a Points d'attention bullet**

In `CLAUDE.md`, under "Points d'attention", append:

```markdown
- **MCP `mcp-linkedin`** (scope user, HTTP `https://mcp-linkedin.deers.fr`, OAuth) : passe-plat API Unipile. `account_id` = `J8Wa6cosRSWJwwTpn-RH6Q`. Tous les appels via `mcp__mcp-linkedin__execute-request` ; schéma vérifié dans `docs/superpowers/notes/2026-05-18-linkedin-api-schema.md`.
```

- [ ] **Step 3: Verify**

Run:
```bash
grep -n "linkedin-search\|mcp-linkedin" CLAUDE.md
```
Expected: both the table row and the Points d'attention bullet are present.

- [ ] **Step 4: Commit**

```bash
git add CLAUDE.md
git commit -m "docs: référence linkedin-search + MCP mcp-linkedin dans CLAUDE.md

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

## Task 7: End-to-end dry-run validation

**Files:** none (validation only)

- [ ] **Step 1: Run one real Jobs keyword end-to-end (no candidature)**

Following `.claude/skills/linkedin-search/SKILL.md` Canal Jobs, run a single keyword (« Machine Learning »), 1 page only. Capture the emitted JSON lines to a temp file `/tmp/linkedin-dryrun.jsonl`.

- [ ] **Step 2: Run the contract + scoring**

Run:
```bash
cat /tmp/linkedin-dryrun.jsonl | python3 scripts/score.py --seuil 0 --secteur prive | head -5
```
Expected: each input line re-emitted with `score_keyword`. No JSON errors. If the file is empty, the extraction paths in the skill are wrong vs the recorded schema — fix Task 3 before declaring done.

- [ ] **Step 3: Confirm dedup against candidatures.json**

Run:
```bash
python3 -c "import json; seen={o['url'] for o in json.load(open('candidatures.json'))}; lines=[json.loads(l) for l in open('/tmp/linkedin-dryrun.jsonl')]; dup=[o['url'] for o in lines if o['url'] in seen]; print('doublons non filtrés:', dup or 'aucun')"
```
Expected: `aucun` (the skill must exclude already-tracked URLs).

- [ ] **Step 4: Final commit (cleanup)**

```bash
rm -f /tmp/linkedin-dryrun.jsonl
git status --porcelain
```
Expected: no uncommitted changes from this plan remain (validation produced no tracked files).

---

## Self-Review

- **Spec coverage:** §1 Architecture → Tasks 3,5; §2 Canal Jobs → Tasks 1,3,4,7; §3 Canal Posts → Tasks 2,3; §4 Erreurs → Task 3 (Pièges connus); §5 Vérification → Tasks 1,2,4,7; §6 Intégration lancer-recherche-fp → Task 5; Hors périmètre (YAGNI) → respected (no letter registry, no auto-DM, no cron, no sales_navigator/recruiter). Doc reference → Task 6. No gaps.
- **Placeholder scan:** The only deferred values are the verified API field paths, which Task 1/2 record into the notes file and Task 3 Step 2 enforces (`grep -c "schéma:"` must be 0). Pagination depth N has a concrete default (2 pages/libellé). No "TBD"/"handle errors" placeholders.
- **Type consistency:** JSON contract `{"url","titre","employeur","domaine","lieu","source":"linkedin","secteur":"prive"}` identical across spec, Task 3, Task 4, Task 5, Task 7 and matches `score.py` (`titre`/`domaine` read by `score_offre`). `source` value `linkedin` consistent in Task 3/5/6. Account id `J8Wa6cosRSWJwwTpn-RH6Q` consistent.
