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

## POST /api/v1/linkedin/search — category:"posts"

> Section AJOUTÉE le 2026-05-18. Même endpoint que `category:"jobs"` ci-dessus.

### Requête vérifiée
- URL : `https://api2.unipile.com:13465/api/v1/linkedin/search`
- Méthode : `POST`
- Query string : `account_id=J8Wa6cosRSWJwwTpn-RH6Q`
- Header : `Content-Type: application/json`
- Body (JSON) : `{"api":"classic","category":"posts","keywords":"recrute Machine Learning","date_posted":"past_week","sort_by":"date"}`

### Structure racine de la réponse
Identique à `category:"jobs"` : `{ "object":"LinkedinSearch", "items":[...], "config":{"params":{...}}, "paging":{...}, "cursor":"..." }`. Chaque entrée de `.items[]` a `.type` = `"POST"` (et non `"JOB"`).

### Chemins des champs (vérifiés sur réponse réelle)
- Chemin liste des posts : `.items[]` (tableau ; chaque entrée a `type` = `"POST"`, `provider` = `"LINKEDIN"`)
- Champ URL du post : `.items[].share_url` (permalien complet avec paramètres `utm_*`/`rcm`). Il y a aussi `.items[].social_id` (URN, ex. `urn:li:activity:7462072056122126336`) et `.items[].id` (= la partie numérique de l'URN, ex. `"7462072056122126336"`).
- Champ auteur (nom) : `.items[].author.name`
- Champ headline/titre auteur : `.items[].author.headline` — **présent uniquement quand `.items[].author.is_company` est `false`** (personnes). Pour les auteurs entreprise (`is_company: true`), `headline` est **absent** ; utiliser `.items[].author.public_identifier` à la place. Autres champs auteur toujours présents : `author.public_identifier`, `author.id`, `author.is_company` (bool), `author.profile_picture_url`.
- Champ texte du post : `.items[].text` (texte libre complet, retours à la ligne `\n` inclus, hashtags inclus)
- Champ date : deux champs distincts —
  - `.items[].parsed_datetime` : timestamp ISO 8601 absolu, ex. `"2026-05-18T09:30:16.774Z"` (à utiliser pour trier/filtrer)
  - `.items[].date` : âge relatif sous forme de **string numérique sans unité**, ex. `"7"`, `"10"`, `"2"` (ambigu — jours probables ; préférer `parsed_datetime`)
- Valeurs valides observées pour date_posted : `past_day`, `past_week`, `past_month` (avec underscore — confirmé par le schéma de l'API. La forme à tiret `past-week` est **rejetée en HTTP 400** ; c'est `past_week` qui a fonctionné en HTTP 200).
- Autres champs par entrée (toujours présents) : `social_id`, `comment_counter`, `impressions_counter`, `reaction_counter`, `repost_counter`, `is_repost` (bool), `permissions` (objet : `can_post_comments`, `can_react`, `can_share`), `mentions` (array, souvent `[]` ; entrées = `{url,length,start}`), `attachments` (array, souvent `[]` ; entrées image = `{id,sticker,size,unavailable,type:"img",url}`).

### Pagination
Même mécanisme que `category:"jobs"` (`.cursor` base64 auto-suffisant + `.paging` `{start,page_count,total_count}` ; renvoyer `{"cursor":"..."}` dans le body pour la page suivante). Vérifié identique : `page_count` = 10, `paging.start` = 0 en page 1, `cursor` décodable contient `params` avec `category:"posts"`.

### Pas de champ structuré employeur/intitulé/lieu (point important pour le skill)
Contrairement à `category:"jobs"`, une entrée POST **n'a AUCUN champ structuré** pour : intitulé de poste, entreprise qui recrute, lieu, type de contrat, URL de candidature, salaire. Ce sont des publications en texte libre : tout (poste, lieu, email de contact, lien de candidature) est **noyé dans `.items[].text`** et doit être extrait par parsing/NLP côté consommateur. L'objet `author` décrit l'**auteur du post** (souvent un cabinet de recrutement, une page entreprise, un particulier en recherche, un agrégateur d'offres), **pas nécessairement l'employeur** du poste mentionné. Beaucoup d'entrées remontées ne sont pas des offres exploitables (ex. partage de cours Stanford, post #OpenToWork d'un candidat, agrégateur "offres du jour au Maroc"). `total_count` observé = 23 pour cette requête (bien plus faible que pour `jobs`).

### Exemple brut d'une entrée réelle (texte tronqué)
```json
{
  "type": "POST",
  "provider": "LINKEDIN",
  "social_id": "urn:li:activity:7460991974649790465",
  "share_url": "https://www.linkedin.com/posts/ipratech-sa_hiring-machinelearning-computervision-activity-7460991974649790465-9k0d?utm_source=social_share_send&utm_medium=member_desktop_web&rcm=ACoAABb6KwUB28l9WXYLQaY8LsN4wFzy6yj4elg",
  "date": "3",
  "comment_counter": 1,
  "impressions_counter": 0,
  "reaction_counter": 9,
  "repost_counter": 5,
  "permissions": { "can_post_comments": true, "can_react": true, "can_share": true },
  "text": "🔬 [FR] IPRATECH recrute — Ingénieur·e Informatique (H/F) Analyse & traitement d'images · Machine Learning · Biotech [...] 📧 job@ipratech.be · Ref. R&D / IMG-ML / 26-05 #Hiring #MachineLearning #ComputerVision #Biotech",
  "mentions": [],
  "attachments": [
    { "id": "D4E22AQGl8Tr7pVtwrA", "sticker": false, "size": { "height": 418, "width": 800 }, "unavailable": false, "type": "img", "url": "https://media.licdn.com/dms/image/v2/.../feedshare-shrink_800/..." }
  ],
  "author": {
    "public_identifier": "ipratech-sa",
    "id": "2404405",
    "name": "IPRATECH",
    "is_company": true,
    "profile_picture_url": "https://media.licdn.com/dms/image/v2/.../company-logo_200_200/..."
  },
  "id": "7460991974649790465",
  "is_repost": false,
  "parsed_datetime": "2026-05-15T09:58:25.284Z"
}
```

### Exemple d'auteur de type personne (avec `headline`)
```json
"author": {
  "public_identifier": "marya-bachil-181881171",
  "id": "ACoAACjiv7EBqqgWWxNMDTnaGSiveSDo9fuxyKE",
  "name": "Marya Bachil",
  "is_company": false,
  "headline": "Group Talent Acquisition Specialist at ArrabetHolding",
  "profile_picture_url": "https://media.licdn.com/dms/image/v2/.../profile-displayphoto-scale_400_400/..."
}
```

## GET /api/v1/linkedin/jobs/{id} — détail offre (pass 2)

> Section AJOUTÉE le 2026-05-18. Vérifiée sur une offre réelle.

### Requête vérifiée
- `GET https://api2.unipile.com:13465/api/v1/linkedin/jobs/<id>?account_id=J8Wa6cosRSWJwwTpn-RH6Q`
- Header `Accept: application/json`. `<id>` = `.items[].id` d'une recherche jobs.

### Réponse (objet `LinkedinJobPosting`)
- `.object` = `"LinkedinJobPosting"`
- `.id`, `.title`, `.company` (string nom, pas objet), `.company_id`
- `.state` : `"active"` si l'offre est ouverte ; toute autre valeur ⇒ offre
  retirée → classer `refusé`
- `.location` (string, sans les parenthèses de mode de travail ici)
- `.description` : **texte complet de l'offre** (multi-ligne `\n`) — c'est
  l'entrée du scoring agent (pass 2)
- `.apply_url` : **lien de candidature externe** (ex. ATS employeur /
  France Travail) — sert au dépôt handoff ; absent si Easy Apply pur
- `.applicants_counter` (int), `.cost` (int), `.hiring_team` (array,
  souvent `[]`)
- `.created_at`, `.published_at` : epoch **millisecondes** (int)

### Exemple brut (description tronquée)
```json
{
  "object": "LinkedinJobPosting",
  "id": "4416274532",
  "title": "Ref SI CAML CHARGE d'AFFAIRES METHODES TUYAUTERIE-CHAUDRONNERIE N (H/F)",
  "company": "France Travail",
  "company_id": "412401",
  "state": "active",
  "location": "Loyettes, Auvergne-Rhône-Alpes, France",
  "cost": 0,
  "applicants_counter": 0,
  "description": "Ref SI CAML CHARGE d'AFFAIRES ... Lieu de Travail : Loyettes (01)",
  "created_at": 1779123877000,
  "apply_url": "https://candidat.francetravail.fr/offres/recherche/detail/208JXYM?src=LinkedIn",
  "published_at": 1779123876000,
  "hiring_team": []
}
```

## GET /api/v1/users/{id}/posts — flux de posts d'un compte

> Section AJOUTÉE le 2026-05-18. Vérifiée. **PAS** sous `/linkedin/`.

### Requête vérifiée
- `GET https://api2.unipile.com:13465/api/v1/users/<id>/posts?account_id=J8Wa6cosRSWJwwTpn-RH6Q&limit=<n>`
- **`<id>` = ID interne provider** (forme `ACoAA…`, = `.items[].id` d'une
  recherche `people` ou `.author.id` d'un post). Le vanity /
  `public_identifier` renvoie **HTTP 422** `errors/invalid_recipient`.

### Réponse (objet `PostList`)
- `.object` = `"PostList"` ; `.items[]` d'objets `.object` = `"Post"`
- Champs Post identiques à la recherche posts : `social_id`, `share_url`,
  `text`, `author{public_identifier,id,name,is_company,headline}`,
  `parsed_datetime`, `date` (relatif, ex. `"4yr"`), compteurs,
  `is_repost` (bool). Si repost : `repost_id` + `repost_content` (objet
  Post imbriqué avec son propre `text`/`author`).
- Pagination : `.cursor` (objet `pagination_token`+`start`) + `.paging`
  (`page_count`). Param `limit` accepté en query string.
- Le flux remonte loin (posts « 4yr » mêlés aux récents) → filtrer sur
  `parsed_datetime` récent côté consommateur.

## POST /api/v1/linkedin/search — category:"people" (bonus)

> Section AJOUTÉE le 2026-05-18. Vérifiée. Sert à découvrir les IDs
> provider des chasseurs de tête à mettre dans `CHASSEURS`.

- Body : `{"api":"classic","category":"people","keywords":"<...>"}`
- `.items[]` `.type` = `"PEOPLE"` : `.id` (ID interne provider `ACoAA…`,
  réutilisable pour `/users/<id>/posts`), `.name`, `.member_urn`
  (`urn:li:member:<num>`), `.public_identifier`, `.headline`,
  `.location`, `.network_distance` (ex. `DISTANCE_2`), `.premium` (bool)
- `.paging.total_count` plafonné à `1000`. Pagination cursor identique.

## POST /api/v1/linkedin/search — category:"people" + GET /api/v1/users/{id}

> Section AJOUTÉE le 2026-07-13 (vérifiée en conditions réelles, préparation entretien DGALN).

### 1. Trouver une personne
Même endpoint `/search` que `jobs`/`posts`, avec `category:"people"` :

```json
{"api":"classic","category":"people","keywords":"Marie Péju data analyst"}
```

Chaque `.items[]` a `.type = "PEOPLE"` et porte : `id` (provider_id `ACoAA…`), `name`, `member_urn`,
`public_identifier`, `profile_url`, `headline`, `location`, `network_distance` (`DISTANCE_2`/`DISTANCE_3`).
Pagination et `cursor` identiques à `jobs`.

⚠️ Le `headline` peut être **périmé** (profil non mis à jour) — ne jamais s'y fier seul pour le poste actuel.

### 2. Profil complet — la bonne méthode
`GET https://api2.unipile.com:13465/api/v1/users/{public_identifier}?account_id=…&linkedin_sections=*`

Renvoie un objet `UserProfile` **propre et compact** : `work_experience[]` (avec `position`, `company`,
`description` complète, `start`/`end` au format `M/D/YYYY`, `status` = Freelance/Internship/Contract…),
`education[]`, `skills[]`, `languages[]`, `summary`, `recommendations`.

**Préférer cet endpoint au passe-plat Voyager** (`POST /api/v1/linkedin` avec
`decorationId=…FullProfileWithEntities-93`) : ce dernier dépasse 100 000 chars et impose de passer par un
fichier temporaire + découpage Python, alors que `/users/{id}` tient directement en contexte.

### Usage typique
Avant un entretien : chercher le recruteur, **le prédécesseur au poste** et les futurs collègues.
Les dates de fin (`end`) d'une expérience révèlent un siège vacant — et la `description` du prédécesseur
décrit souvent la fiche de poste réelle mieux que l'annonce publiée.
