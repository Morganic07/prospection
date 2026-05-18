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

### Structure racine de la réponse
La réponse est un objet JSON avec exactement ces clés de premier niveau (vérifiées sur réponse réelle) :

```json
{
  "object": "LinkedinSearch",
  "items": [ /* tableau d'offres, voir ci-dessous */ ],
  "config": { "params": { "api": "classic", "category": "jobs", "keywords": "Machine Learning", "sort_by": "date" } },
  "paging": { "start": 0, "page_count": 10, "total_count": 7282 },
  "cursor": "eyJhY2NvdW50X2lkIjoiSjhXYTZjb3NSU1dKd3dUcG4tUkg2USIsImxpbWl0IjoxMCwic3RhcnQiOjEwLCJwYXJhbXMiOnsiYXBpIjoiY2xhc3NpYyIsImNhdGVnb3J5Ijoiam9icyIsImtleXdvcmRzIjoiTWFjaGluZSBMZWFybmluZyIsInNvcnRfYnkiOiJkYXRlIn19"
}
```

- `.object` = `"LinkedinSearch"` : discriminant de type de réponse, présent à la racine sur **chaque** réponse de `/search` observée (page 1, page 2, page 3).
- `.items` : tableau des offres (chaque entrée a `.type` = `"JOB"`).
- `.config.params` : écho des paramètres de recherche envoyés.
- `.paging` : métadonnées de pagination (`start`, `page_count`, `total_count`).
- `.cursor` : curseur opaque base64 pour la page suivante (voir Pagination).

### Champs par entrée (`.items[]`)

| Champ | Toujours présent ? | Notes |
|-------|--------------------|-------|
| `type` | toujours | constante `"JOB"` |
| `id` | toujours | string numérique, ex. `"4407429730"` |
| `reference_id` | toujours | string opaque ; **identique pour toutes les entrées d'une même page**, change entre pages (ex. page 1 `"E0Xk24GA0ZjKZvajEQj1AQ=="`, page 2 `"JP9TpDfonf1wW7qH3hHMAA=="`) — ce n'est pas un identifiant d'offre |
| `title` | toujours | intitulé du poste |
| `location` | toujours | string incluant le mode de travail entre parenthèses, ex. `"Paris, Île-de-France, France (Hybride)"` ; valeurs observées : `(Sur site)`, `(Hybride)`, `(À distance)` |
| `posted_at` | toujours | ISO 8601, ex. `"2026-05-18T16:27:21.000Z"` |
| `benefits` | toujours présent mais **souvent `[]`** | array de strings salaire/avantages ; valeur non vide observée : `["35 €K/an - 50 €K/an"]` |
| `reposted` | toujours | bool |
| `url` | toujours | format `https://www.linkedin.com/jobs/view/<id>` |
| `promoted` | toujours | bool ; `false` sur toutes les entrées observées |
| `easy_apply` | toujours | bool |
| `company` | toujours | objet : `id`, `name`, `public_identifier`, `profile_url`, `profile_picture_url` (tous présents sur toutes les entrées observées) |

### Pagination (mécanisme vérifié empiriquement)

Vérifié par double appel réel le 2026-05-18 :

1. Le `.cursor` retourné est une string base64 **auto-suffisante** : décodée elle contient `{"account_id","limit","start","params"}`, avec `start` déjà incrémenté de `limit` (10).
2. Pour obtenir la page suivante : refaire le même `POST /api/v1/linkedin/search` (même query string `account_id`, même header) en **ajoutant la valeur de `cursor` comme champ dans le body JSON**. C'est ce mécanisme exact qui fonctionne.

**Forme exacte vérifiée — body de la page suivante :**

```json
{"cursor":"eyJhY2NvdW50X2lkIjoiSjhXYTZjb3NSU1dKd3dUcG4tUkg2USIsImxpbWl0IjoxMCwic3RhcnQiOjEwLCJwYXJhbXMiOnsiYXBpIjoiY2xhc3NpYyIsImNhdGVnb3J5Ijoiam9icyIsImtleXdvcmRzIjoiTWFjaGluZSBMZWFybmluZyIsInNvcnRfYnkiOiJkYXRlIn19"}
```

- Le `cursor` encode déjà `params` : il **n'est pas nécessaire** de renvoyer `api`/`category`/`keywords`/`sort_by` à côté. Le body `{"cursor":"..."}` seul suffit (testé : `.config.params` reste correctement renvoyé, `.paging.start` passe de 10 à 20).
- Renvoyer aussi les paramètres d'origine à côté du `cursor` fonctionne également (testé) — mais c'est redondant.
- Le `cursor` n'est **pas** passé en query string : le mécanisme query string n'a pas eu besoin d'être testé car le body JSON a fonctionné directement.

**Preuve empirique :**
- Page 1 (`{"...","sort_by":"date"}`) : `paging.start` = 0, 1ère offre `id="4407429730"` (Alan).
- Page 2 (body = page 1 + `cursor` de page 1) : `paging.start` = 10, 1ère offre `id="4412805798"` (Onepoint) — items entièrement différents de page 1.
- Page 3 (body = `{"cursor":"..."}` seul, cursor de page 2) : `paging.start` = 20, 1ère offre `id="4412807820"` — items encore différents.

### Exemple brut d'une entrée réelle (avec `benefits` non vide)
```json
{
  "type": "JOB",
  "id": "4334464550",
  "reference_id": "E0Xk24GA0ZjKZvajEQj1AQ==",
  "title": "Manager de projets nucléaires",
  "location": "Saint-Paul-lès-Durance, Provence-Alpes-Côte d’Azur, France (À distance)",
  "posted_at": "2026-05-18T16:21:55.000Z",
  "benefits": ["35 €K/an - 50 €K/an"],
  "reposted": true,
  "url": "https://www.linkedin.com/jobs/view/4334464550",
  "promoted": false,
  "easy_apply": true,
  "company": {
    "id": "26855",
    "name": "Scalian",
    "public_identifier": "scaliangroup",
    "profile_url": "https://www.linkedin.com/company/scaliangroup",
    "profile_picture_url": "https://media.licdn.com/dms/image/v2/D4E0BAQG6Rc4qlM9ajw/company-logo_200_200/company-logo_200_200/0/1704468962959/scaliangroup_logo?e=1780531200&v=beta&t=95EypagW-zWIJIMUWAj6KB2les52L_FbgIJajgP3E5k"
  }
}
```

### Exemple brut du bloc de pagination
```json
{
  "config": { "params": { "api": "classic", "category": "jobs", "keywords": "Machine Learning", "sort_by": "date" } },
  "paging": { "start": 0, "page_count": 10, "total_count": 7282 },
  "cursor": "eyJhY2NvdW50X2lkIjoiSjhXYTZjb3NSU1dKd3dUcG4tUkg2USIsImxpbWl0IjoxMCwic3RhcnQiOjEwLCJwYXJhbXMiOnsiYXBpIjoiY2xhc3NpYyIsImNhdGVnb3J5Ijoiam9icyIsImtleXdvcmRzIjoiTWFjaGluZSBMZWFybmluZyIsInNvcnRfYnkiOiJkYXRlIn19"
}
```

## Notes
- Une page retourne 10 offres (`paging.page_count` = 10).
- Le curseur base64 décodé est de la forme : `{"account_id":"J8Wa6cosRSWJwwTpn-RH6Q","limit":10,"start":10,"params":{"api":"classic","category":"jobs","keywords":"Machine Learning","sort_by":"date"}}` → pour paginer, renvoyer ce `cursor` dans le body de la requête suivante.
- `sort_by:"date"` fonctionne (offres triées par `posted_at` décroissant).

## Limitations connues
- La recherche `classic` ne filtre pas finement sur la pertinence : `total_count` ≈ 7000+ pour `keywords=Machine Learning`, mais beaucoup d'offres hors sujet remontent (management, BTP, ventes, RH, commerce). Un filtrage côté consommateur sur `title`/`location` est nécessaire.
- `total_count` est une **estimation instable** : trois appels quasi identiques à quelques secondes d'intervalle ont renvoyé 7282, 7199 puis 7249. Ne pas s'en servir comme un compteur fiable ni comme borne de pagination exacte.
- `reference_id` n'est pas un identifiant d'offre : il est constant sur une page entière et change à chaque page. N'utiliser que `.items[].id` pour identifier une offre de façon unique.
