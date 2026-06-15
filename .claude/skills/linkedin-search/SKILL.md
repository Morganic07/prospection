---
name: linkedin-search
description: Rechercher et extraire des opportunités IA/tech du secteur privé sur LinkedIn via l'API Unipile (MCP mcp-linkedin). Utiliser ce skill quand l'utilisateur veut découvrir, lister ou scraper des offres LinkedIn (annonces Jobs) ou des posts de chasseurs de tête, en amont du scoring secteur privé.
---

# Recherche d'opportunités LinkedIn (privé)

Découverte privée via l'API Unipile, en amont du pipeline (scoring
`--secteur prive`). La candidature elle-même n'est PAS gérée ici.

Transport : `mcp__mcp-linkedin__execute-request` est le **broker MCP**
(`https://mcp-linkedin.deers.fr`, OAuth déjà fait) ; le backend réellement
appelé est l'**API Unipile** (`https://api2.unipile.com:13465`). Toujours
appeler `mcp__mcp-linkedin__get_current_account` en premier pour obtenir
l'`account_id` dynamique. Endpoint pivot : `POST /api/v1/linkedin/search`.

**⚠ CRITIQUE — account_id** : le proxy `mcp-linkedin.deers.fr` injecte
automatiquement l'`account_id` dans chaque requête. Ne **JAMAIS** inclure
`?account_id=...` dans l'URL — cela cause HTTP 400 "account_id passed twice".
L'URL doit être `https://api2.unipile.com:13465/api/v1/linkedin/search` sans
paramètre supplémentaire.

## Contraintes vérifiées (2026-05-22)

- **Passage `account_id`** : NE PAS mettre dans l'URL. Le proxy l'injecte
  automatiquement. L'inclure manuellement → HTTP 400 "account_id passed twice".
- Détail offre (pass 2) : `GET /api/v1/linkedin/jobs/<id>` vérifié — renvoie
  `.description` (texte complet), `.apply_url` (lien de candidature externe),
  `.state` (`active` / sinon offre retirée → `refusé`), `.company`.
- Posts ciblés : `GET /api/v1/users/<id>/posts` vérifié — `<id>` doit être
  l'**ID interne provider** (`ACoAA…`), PAS le vanity/public_identifier
  (sinon HTTP 422). Ces IDs s'obtiennent via `category:"people"`
  (champ `.items[].id`, avec `.headline`/`.name`/`.location`).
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
   POST https://api2.unipile.com:13465/api/v1/linkedin/search
   header: Content-Type: application/json
   body: {"api":"classic","category":"jobs","keywords":"<libellé>",
          "sort_by":"date"}
   ```
   Pas d'`account_id` dans l'URL — le proxy l'injecte.

2. Paginer : pour la page suivante, **réémettre exactement le même POST**
   (même URL sans `account_id`, même header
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
8. Détail (pass 2, pour `score_agent` et le dépôt) : pour une offre retenue,
   `GET https://api2.unipile.com:13465/api/v1/linkedin/jobs/<id>?account_id=J8Wa6cosRSWJwwTpn-RH6Q`
   → `.description` (texte complet pour le scoring agent), `.apply_url`
   (lien de candidature externe → handoff), `.state` (≠ `active` → offre
   retirée, classer `refusé`).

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
2. Option (VÉRIFIÉE) : suivre des chasseurs de tête ciblés via
   `GET https://api2.unipile.com:13465/api/v1/users/<id>/posts?account_id=J8Wa6cosRSWJwwTpn-RH6Q&limit=<n>`.
   `<id>` = **ID interne provider** (`ACoAA…`), PAS le vanity (sinon HTTP
   422). Réponse : `object:"PostList"`, `.items[]` d'objets `Post`
   (mêmes champs que les posts de recherche : `share_url`, `text`,
   `author`, `parsed_datetime`, `is_repost` + `repost_content` si repost).
   Pour peupler `CHASSEURS`, lancer une recherche `category:"people"`
   (`{"api":"classic","category":"people","keywords":"<recruteur ...>"}`)
   et récupérer les `.items[].id` pertinents (filtrer sur `.headline`) :
   ```
   CHASSEURS = []   # IDs provider LinkedIn (ACoAA…), pas le vanity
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
5. **Aucune génération auto** depuis la table. Promotion **manuelle** d'un
   post exploitable vers le flux Jobs ([[lancer-recherche-fp]]) → génération
   lettre+CV puis dépôt **selon le canal réel** :
   - email de candidature dans le post (ex. `team@x.fr`) → brouillon Gmail
     `scripts/create_draft.py` (PJ lettre+CV) ; **envoi final par
     l'utilisateur** (le draft n'est pas envoyé) ;
   - sinon → handoff message LinkedIn au posteur / lien externe.
   Handoff = l'utilisateur valide/envoie ; jamais d'identifiants manipulés
   (cf. [[feedback-franceconnect-handoff]]). « Pas d'email » ne vaut que
   faute de canal email : un email de candidature explicite **doit** passer
   par un brouillon Gmail.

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
7. `GET /users/<id>/posts` exige l'ID interne provider (`ACoAA…`) : le
   vanity/public_identifier renvoie HTTP 422 (`invalid_recipient`).
8. `category:"people"` plafonne `total_count` à 1000 ; les flux de posts
   d'un compte remontent loin dans le temps (posts anciens « 4yr » mêlés) —
   filtrer sur `parsed_datetime` récent côté consommateur.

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
