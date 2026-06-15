---
name: choisirleservicepublic-search
description: Rechercher des offres d'emploi sur choisirleservicepublic.gouv.fr avec Playwright. Utiliser ce skill dès que l'utilisateur veut trouver, lister ou scraper des offres d'emploi publiques françaises, avec ou sans filtres (catégorie, télétravail, mot-clé, localisation). Inclut les IDs de filtres, la structure d'URL, et la méthode de scraping page par page.
---

# Recherche d'offres sur choisirleservicepublic.gouv.fr

## Points clés à retenir

- Le champ de recherche par mot-clé **ne fonctionne pas via l'interface** (le champ de texte ne transmet pas la valeur en AJAX correctement avec Playwright). **Toujours construire l'URL directement.**
- Les filtres sont des segments de chemin dans l'URL, pas des paramètres query.
- Le site est WordPress et charge les offres via `admin-ajax.php` — mais l'URL filtrée suffit.

---

## Structure d'URL

```
https://choisirleservicepublic.gouv.fr/nos-offres/filtres/
  [mot-cles/<mots-clés>/]
  [categorie/<id1>-<id2>/]
  [teletravail/<id>/]
  [page/<N>/]
```

Les segments sont optionnels et combinables dans n'importe quel ordre.

### Exemples

```
# IA + catégorie A/A+ + télétravail, page 1
https://choisirleservicepublic.gouv.fr/nos-offres/filtres/mot-cles/ia/categorie/1805-4327-4328/teletravail/1814/

# Page 3
https://choisirleservicepublic.gouv.fr/nos-offres/filtres/mot-cles/ia/categorie/1805-4327-4328/teletravail/1814/page/3/

# Sans mot-clé, juste catégorie A + télétravail
https://choisirleservicepublic.gouv.fr/nos-offres/filtres/categorie/1805/teletravail/1814/
```

---

## IDs de filtres connus

### Catégorie
| ID | Libellé |
|----|---------|
| `1805` | Catégorie A (cadre) |
| `4327` | Catégorie A+ |
| `4328` | Catégorie A+ (variante) |

Combiner plusieurs catégories avec `-` : `1805-4327-4328`

### Télétravail
| ID | Libellé |
|----|---------|
| `1814` | Télétravail possible |

### Mots-clés
Encoder les espaces avec `%20` ou `+` dans l'URL :
- `intelligence%20artificielle`
- `ia` (plus court, couvre aussi "IA générative", etc.)

---

## Workflow de scraping avec Playwright

### 1. Naviguer vers l'URL filtrée

```
browser_navigate(url="https://choisirleservicepublic.gouv.fr/nos-offres/filtres/mot-cles/ia/categorie/1805-4327-4328/teletravail/1814/")
```

### 2. Lire le nombre total d'offres

Prendre un snapshot du conteneur de résultats (depth=3) et lire le heading `"X offres d'emploi trouvées"`. Calculer le nombre de pages (20 offres par page).

### 3. Extraire les offres de chaque page

Prendre un snapshot de la liste avec `depth=7` pour avoir toutes les infos en une seule passe :

```
browser_snapshot(target=<ref de la liste>, depth=7)
```

Chaque offre contient :
- **Titre** — dans le `heading` level 3
- **URL de l'offre** — dans le `link` du heading (`/offre-emploi/...`)
- **Domaine** — dans le `paragraph` sous le heading
- **Localisation** — premier `listitem` de la liste interne
- **Fonction publique** — deuxième `listitem`
- **Employeur** — troisième `listitem`
- **Date de mise en ligne** — quatrième `listitem`

### 4. Paginer

Naviguer via l'URL en incrémentant `/page/N/` :

```
browser_navigate(url="...teletravail/1814/page/2/")
```

### 5. Pièges à éviter

- **Ne pas utiliser `browser_fill_form` + bouton Rechercher** pour le mot-clé — la valeur n'est pas transmise au state JS du site.
- **Ne pas essayer d'appliquer les filtres via l'UI** (ouvrir les modaux de filtre) — construire directement l'URL.
- Le segment `/recherche/` dans l'URL est ambigu : `/nos-offres/recherche/` redirige vers le domaine "Recherche" (sciences), pas vers la page de recherche. Utiliser `/nos-offres/filtres/` à la place.

---

## Scoring et déduplication

### Avant de scraper : charger candidatures.json

Au début de chaque recherche, charger les URLs déjà suivies pour exclure les doublons :

```python
import json
with open("candidatures.json") as f:
    urls_connues = {o["url"] for o in json.load(f)}
```

### Après extraction de chaque page : 2 passes de scoring

**Pass 1 — keyword (seuil >= 4, permissif) :**
```bash
echo '<offre_json>' | python3 scripts/score.py --seuil 4
# Sortie : JSON avec "score_keyword" ajouté, ou rien si < seuil
```

**Pass 2 — Sonnet 4.6 (seuil >= 6, DECISIF) :**
```bash
echo '<offre_json>' | python3 scripts/score_agent.py --profil profil_linkedin.md
# Sortie : JSON avec "score_agent" et "raison"
```

**Exclure les doublons :** avant d'afficher, vérifier que l'URL n'est pas dans `urls_connues`.

**Seuil final d'affichage : score_agent >= 6, triées par score_agent décroissant.**

### Proposition d'ajout

Apres affichage, proposer :
> "Ajouter ces X offres a candidatures.json ?"

Si oui :
```bash
python3 scripts/manage_candidatures.py add '<offre_json>'
```

---

## Format de présentation des résultats

Presenter sous forme de tableau Markdown, **colonne Score en premier** :

```markdown
| Score | Poste | Employeur | Lieu | Raison agent |
|-------|-------|-----------|------|--------------|
| 8/10  | ...   | ...       | ...  | ...          |
```

Indiquer en en-tete : nombre d'offres scrapees, nombre ayant passe pass 1, nombre affiches (>= 6 agent), doublons exclus.

---

## Trouver les IDs de nouveaux filtres

Pour découvrir l'ID d'un filtre non listé (ex. : domaine, structure, type de contrat) :
1. Naviguer sur `/nos-offres/` via Playwright
2. Cliquer sur le bouton de filtre correspondant (ex. "Domaine")
3. Sélectionner une valeur et cliquer "Voir les offres"
4. Lire l'URL résultante — l'ID apparaît dans le chemin

Exemple : `/nos-offres/filtres/domaine/3525/` → domaine "Recherche" = ID `3525`
