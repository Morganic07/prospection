# LinkedIn API — schéma vérifié (2026-05-18)

## Auth
- account_id : J8Wa6cosRSWJwwTpn-RH6Q
- Passage account_id : queryString (paramètre `account_id` dans la query string ; non testé en body car la query string a fonctionné directement en HTTP 200)
- Host vérifié : `https://api2.unipile.com:13465` (avec le port 13465 — fonctionne tel quel)

## POST /api/v1/linkedin/search — category:"jobs"

### Requête vérifiée
- URL : `https://api2.unipile.com:13465/api/v1/linkedin/search`
- Méthode : `POST`
- Query string : `account_id=J8Wa6cosRSWJwwTpn-RH6Q`
- Header : `Content-Type: application/json`
- Body (JSON) : `{"api":"classic","category":"jobs","keywords":"Machine Learning","sort_by":"date"}`

### Réponse
- Objet racine : `.object` = `"LinkedinSearch"`
- Chemin liste des offres dans la réponse : `.items` (tableau ; chaque entrée a `.type` = `"JOB"`)
- Champ ID offre : `.items[].id` (ex. `"4385241238"` — string numérique)
- Champ intitulé : `.items[].title`
- Champ entreprise : `.items[].company.name` (objet `company` complet : `id`, `name`, `public_identifier`, `profile_url`, `profile_picture_url`)
- Champ lieu : `.items[].location` (string incluant le mode de travail entre parenthèses, ex. `"Paris, Île-de-France, France (Hybride)"`)
- Date de publication : `.items[].posted_at` (ISO 8601, ex. `"2026-05-18T16:24:03.000Z"`)
- URL publique offre : `.items[].url` (déjà fournie, format `https://www.linkedin.com/jobs/view/<id>`)
- Autres champs utiles par entrée : `reference_id`, `benefits` (array de strings salaire/avantages, souvent vide), `reposted` (bool), `promoted` (bool), `easy_apply` (bool)
- Pagination :
  - Champ curseur dans la réponse = `.cursor` (string base64 ; décodé contient `{account_id, limit, start, params}`)
  - Métadonnées = `.paging` = `{ "start": 0, "page_count": 10, "total_count": 7111 }`
  - Param de requête pour page suivante = `cursor` (à ajouter dans le body JSON ou la query ; le curseur encode déjà `start` incrémenté de `limit`)
- Écho des paramètres : `.config.params` reflète les paramètres envoyés (`api`, `category`, `keywords`, `sort_by`)

### Exemple brut d'une entrée réelle (tronqué)
```json
{
  "type": "JOB",
  "id": "4416271146",
  "reference_id": "W11EyJsSCT61F2hMv1GC8A==",
  "title": "Chef de Produit IA H/F",
  "location": "Paris, Île-de-France, France (Hybride)",
  "posted_at": "2026-05-18T16:19:07.000Z",
  "benefits": [],
  "reposted": false,
  "url": "https://www.linkedin.com/jobs/view/4416271146",
  "promoted": false,
  "easy_apply": true,
  "company": {
    "id": "2388604",
    "name": "NEXTON",
    "public_identifier": "nexton-group",
    "profile_url": "https://www.linkedin.com/company/nexton-group",
    "profile_picture_url": "https://media.licdn.com/dms/image/.../nexton_consulting_logo?e=1780531200&v=beta&t=..."
  }
}
```

### Exemple brut du bloc de pagination
```json
{
  "config": { "params": { "api": "classic", "category": "jobs", "keywords": "Machine Learning", "sort_by": "date" } },
  "paging": { "start": 0, "page_count": 10, "total_count": 7111 },
  "cursor": "eyJhY2NvdW50X2lkIjoiSjhXYTZjb3NSU1dKd3dUcG4tUkg2USIsImxpbWl0IjoxMCwic3RhcnQiOjEwLCJwYXJhbXMiOnsiYXBpIjoiY2xhc3NpYyIsImNhdGVnb3J5Ijoiam9icyIsImtleXdvcmRzIjoiTWFjaGluZSBMZWFybmluZyIsInNvcnRfYnkiOiJkYXRlIn19"
}
```

## Notes
- Une page retourne 10 offres (`paging.page_count` = 10). `total_count` = 7111 pour `keywords=Machine Learning` (avant filtrage côté requête — la recherche `classic` ne filtre pas finement sur la pertinence, beaucoup d'offres hors sujet remontent : management, BTP, ventes).
- Le curseur base64 décodé est : `{"account_id":"J8Wa6cosRSWJwwTpn-RH6Q","limit":10,"start":10,"params":{"api":"classic","category":"jobs","keywords":"Machine Learning","sort_by":"date"}}` → pour paginer, renvoyer ce `cursor` dans la requête suivante.
- `sort_by:"date"` fonctionne (offres triées par `posted_at` décroissant).
