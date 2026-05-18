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
Endpoint pivot : `POST /api/v1/linkedin/search` (host
`https://api2.unipile.com:13465`, `account_id` en query string).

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

2. Paginer : reprendre la valeur `.cursor` de la réponse et la renvoyer dans
   le body JSON `{"cursor":"..."}` de l'appel suivant jusqu'à profondeur N
   (défaut 2 pages/libellé ; une page = 10 offres, `paging.page_count` = 10)
   ou absence de curseur.
3. Pour chaque entrée `.items[]`, extraire via les chemins vérifiés :
   intitulé = `.items[].title`, entreprise = `.items[].company.name`, lieu =
   `.items[].location`, URL = `.items[].url`.
4. Dédoublonner par URL contre `candidatures.json` (charger la liste,
   exclure les URLs déjà vues).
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
2. Option : suivre des chasseurs de tête ciblés via
   `GET /api/v1/users/{identifier}/posts?account_id=J8Wa6cosRSWJwwTpn-RH6Q`.
   Liste des identifiants à maintenir ici (vide au départ) :
   ```
   CHASSEURS = []   # identifiants LinkedIn, ex. "jdupont-recruteur"
   ```
3. Pour chaque post `.items[]` : extraire URL = `.items[].share_url`,
   auteur = `.items[].author.name`, texte = `.items[].text`, date =
   `.items[].parsed_datetime`.
   **Aucun champ structuré employeur/intitulé/lieu** : parser le texte pour
   déduire `employeur`, `titre`, `lien_externe`/email si présents ; sinon
   statut `à vérifier`. L'auteur du post n'est PAS forcément l'employeur.
4. Écrire une table Markdown datée `linkedin-posts-AAAA-MM-JJ.md` à la
   racine du workspace :

   | Score | Auteur | Titre supposé | Employeur supposé | Lien | Extrait | Statut |
   |-------|--------|---------------|-------------------|------|---------|--------|

   `Score` = score mot-clé via `scripts/score.py` sur un pseudo-objet
   `{"titre":<titre supposé>,"domaine":<texte du post>}`. Trier par score
   décroissant. `Statut` ∈ {`à vérifier`, `exploitable`}.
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

## Canal de candidature

Jamais d'email. Jobs → pipeline privé (cf. [[lancer-recherche-fp]]).
Posts → tri manuel + handoff.
