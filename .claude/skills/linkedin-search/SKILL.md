---
name: linkedin-search
description: Rechercher et extraire des opportunités IA/tech du secteur privé sur LinkedIn via l'API Unipile (MCP mcp-linkedin). Utiliser ce skill quand l'utilisateur veut découvrir, lister ou scraper des offres LinkedIn (annonces Jobs) ou des posts de chasseurs de tête, en amont du scoring secteur privé.
---

# Recherche d'opportunités LinkedIn (privé)

Découverte privée via l'API Unipile, en amont du pipeline (scoring
`--secteur prive`). La candidature elle-même n'est PAS gérée ici.

Transport : `mcp__mcp-linkedin__execute-request` est le **broker MCP**
(`https://mcp-linkedin.deers.fr`, OAuth déjà fait) ; le backend réellement
appelé est l'**API Unipile** (`https://api2.unipile.com:13465`, `account_id`
en query string). Compte Unipile : `J8Wa6cosRSWJwwTpn-RH6Q` (vérifier via
`mcp__mcp-linkedin__get_current_account`). Endpoint pivot :
`POST /api/v1/linkedin/search`.

## Contraintes vérifiées (2026-05-18)

- Passage `account_id` : paramètre `account_id` dans la query string (pas
  dans le body).
- Jobs — liste des offres : `.items[]` (chaque entrée a `.type` = `"JOB"`) ;
  URL publique : `.items[].url`, déjà au format complet
  `https://www.linkedin.com/jobs/view/<id>`.
- Pagination : curseur = `.cursor` (string base64 auto-suffisante) ; pour la
  page suivante, refaire le même `POST /api/v1/linkedin/search` (même query
  string `account_id`, même header) en ajoutant la valeur de `.cursor` comme
  champ `cursor` dans le body JSON : `{"cursor":"..."}` seul suffit (le
  curseur réencode déjà `params`).
- Posts — liste : `.items[]` (chaque entrée a `.type` = `"POST"`) ; valeurs
  `date_posted` valides : `past_day`, `past_week`, `past_month`.
- Posts : aucun champ structuré employeur/intitulé/lieu — tout est dans
  `.items[].text` (parsing requis).

## Canal Jobs (intégré au pipeline)

1. Pour chaque libellé large (réutiliser ceux de
   [[welcometothejungle-search]] : « Machine Learning », « Head of AI »,
   « CTO », « Data Scientist », « AI Engineer »…), appeler
   `mcp__mcp-linkedin__execute-request` :

   ```
   POST https://api2.unipile.com:13465/api/v1/linkedin/search?account_id=J8Wa6cosRSWJwwTpn-RH6Q
   header: Content-Type: application/json
   body: {"api":"classic","category":"jobs","keywords":"<libellé>",
          "sort_by":"date"}
   ```

2. Paginer : pour la page suivante, **réémettre exactement le même POST**
   (même query string `account_id=J8Wa6cosRSWJwwTpn-RH6Q`, même header
   `Content-Type: application/json`) avec pour body **`{"cursor":"<valeur>"}`
   SEUL** — `<valeur>` = la string `.cursor` de la réponse précédente. Le
   curseur réencode déjà les `params` (api/category/keywords/sort_by) : ne PAS
   les renvoyer à côté. Itérer jusqu'à profondeur N (défaut 2 pages/libellé ;
   une page = 10 offres, `paging.page_count` = 10) ou absence de `.cursor`
   dans la réponse.
3. Pour chaque entrée `.items[]`, extraire via les chemins vérifiés :
   intitulé = `.items[].title`, entreprise = `.items[].company.name`, lieu =
   `.items[].location`, URL = `.items[].url`.
4. Dédoublonner par URL contre `candidatures.json` à la racine du workspace
   (liste d'objets JSON avec une clé `url`). Si le fichier n'existe pas →
   premier run, émettre **toutes** les offres. Sinon, n'émettre que les
   offres dont l'`url` (match exact, sensible à la casse) n'est **pas** déjà
   présente dans la liste.
5. Émettre **une ligne JSON par offre**, contrat identique à WTTJ :
   `{"url","titre","employeur","domaine","lieu","source":"linkedin","secteur":"prive"}`
   (`domaine` = libellé de recherche utilisé).
6. La recherche `classic` ne filtre pas la pertinence (beaucoup de bruit) :
   le tri pertinent est délégué au scoring aval, ne PAS filtrer ici au-delà
   du dédoublonnage.
7. Agréger toutes les lignes, dédoublonner par URL. La suite (scoring,
   génération) est pilotée par [[lancer-recherche-fp]].

## Canal Posts (best-effort, tri manuel)

1. Appeler :

   ```
   POST https://api2.unipile.com:13465/api/v1/linkedin/search?account_id=J8Wa6cosRSWJwwTpn-RH6Q
   header: Content-Type: application/json
   body: {"api":"classic","category":"posts",
          "keywords":"<terme recrutement>","date_posted":"past_week",
          "sort_by":"date"}
   ```

   Termes recrutement : combiner signal d'embauche + rôle, ex. « recrute
   Head of AI », « we're hiring machine learning », « poste CTO IA »,
   « #hiring data scientist ».
2. Option (NON VÉRIFIÉE) : suivre des chasseurs de tête ciblés via
   `GET /api/v1/users/{identifier}/posts?account_id=J8Wa6cosRSWJwwTpn-RH6Q`.
   **Cet endpoint n'a PAS été sondé/vérifié** (seul `POST /search` l'a été) :
   ne l'utiliser qu'**après vérification manuelle** de l'endpoint. Garder
   `CHASSEURS = []` au départ et tant que l'endpoint n'est pas prouvé :
   ```
   CHASSEURS = []   # identifiants LinkedIn, ex. "jdupont-recruteur"
   ```
3. Pour chaque post `.items[]` : extraire URL = `.items[].share_url`,
   auteur = `.items[].author.name`, texte = `.items[].text`, date =
   `.items[].parsed_datetime`.
   **Aucun champ structuré employeur/intitulé/lieu** : parser
   `.items[].text` en best-effort —
   - `titre` : repérer un intitulé de poste (motifs type
     « Ingénieur/Lead/Head of/Staff/Director … (IA|ML|Machine Learning|Data|NLP) ») ;
     sinon `"[à déterminer]"`.
   - `employeur` : repérer un nom d'entreprise explicite, ou le domaine
     d'une adresse email présente dans le texte (ex. `job@ipratech.be`
     → `ipratech`) ; sinon `"[à déterminer]"`.
   - `lien_externe` : repérer une URL **non-`linkedin.com`** dans le texte ;
     sinon `null`. Repérer aussi une adresse email de contact si présente.
   - **L'auteur du post n'est PAS forcément l'employeur** (cabinet de
     recrutement, page entreprise tierce, agrégateur, particulier).
   - `Statut` = `exploitable` si (titre repéré ET (employeur OU
     lien_externe OU email)) ; sinon `à vérifier`.
4. Écrire une table Markdown datée `linkedin-posts-AAAA-MM-JJ.md` à la
   racine du workspace :

   | Score | Auteur | Titre supposé | Employeur supposé | Lien | Extrait | Statut |
   |-------|--------|---------------|-------------------|------|---------|--------|

   Source de chaque colonne :
   - `Score` = score mot-clé via `scripts/score.py` sur un pseudo-objet
     `{"titre":<titre supposé>,"domaine":<texte du post>}`.
   - `Auteur` = `.items[].author.name`.
   - `Titre supposé` / `Employeur supposé` = parsing best-effort de
     l'étape 3.
   - `Lien` = lien externe trouvé à l'étape 3 si présent, sinon
     `.items[].share_url`.
   - `Extrait` = ≈150 premiers caractères de `.items[].text`.
   - `Statut` = selon la règle de l'étape 3.

   Trier par score décroissant. `Statut` ∈ {`à vérifier`, `exploitable`}.
5. **Aucune génération auto.** Dépôt = message LinkedIn au posteur ou lien
   externe → **handoff utilisateur, jamais email** (cf.
   [[feedback-franceconnect-handoff]]). Un post portant une vraie URL
   d'offre externe peut être promu manuellement dans le flux Jobs.

## Pièges connus

1. `account_id` obligatoire en query string sur chaque appel.
2. Jobs et Posts utilisent des valeurs `date_posted` de types différents :
   pour Posts, seules `past_day`, `past_week`, `past_month` (underscore,
   pas tiret — sinon HTTP 400).
3. Auth expirée → réponse « Needs authentication » : handoff, l'utilisateur
   relance `/mcp` ; jamais d'identifiants manipulés.
4. Réponses volumineuses : lire le fichier tool-results en Python par
   tranches de caractères (lignes trop longues pour Read).
5. Erreur Unipile / rate-limit : backoff, arrêter la page courante,
   reporter à l'utilisateur ; pas de retry agressif.
6. Posts : faible signal/bruit (beaucoup d'entrées non exploitables :
   #OpenToWork, agrégateurs, partages divers) → rester en `à vérifier`,
   jamais promus auto.
7. Endpoint `GET /users/{id}/posts` non prouvé fonctionnel (seul
   `POST /search` est vérifié) — conserver `CHASSEURS = []` tant que non
   testé.

## Canal de candidature

Jamais d'email ni candidature auto. Jobs → pipeline privé (cf.
[[lancer-recherche-fp]]). Posts → tri manuel + contact handoff (message
LinkedIn au posteur ou lien externe ; cf. [[feedback-franceconnect-handoff]],
jamais d'identifiants ni de draft Gmail).

## Auto-test du contrat (à lancer après un dry-run)

```bash
head -1 <(<lignes émises>) | python3 scripts/score.py --seuil 0 --secteur prive
```
Doit ressortir la ligne avec `score_keyword` ajouté. Sinon, le contrat JSON
est cassé : corriger l'extraction avant d'élargir.
