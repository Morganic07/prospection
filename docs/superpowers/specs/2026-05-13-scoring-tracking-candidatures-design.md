# Design : Scoring d'offres FP + Tracking des candidatures

**Date :** 2026-05-13  
**Statut :** Approuvé  

---

## Objectif

Éviter de postuler deux fois à la même offre et prioriser les offres les plus pertinentes par rapport au profil de François (IA, MLOps, formation, architecture souveraine), en intégrant le scoring directement dans le workflow de scraping existant.

---

## Architecture

```
postuler-gouv/
├── candidatures.json                          # tracking des candidatures
├── profil_linkedin.md                         # source de vérité profil
└── .claude/skills/
    ├── choisirleservicepublic-search/
    │   ├── SKILL.md                           # mis à jour : intègre scoring + dedup
    │   └── scripts/
    │       └── score.py                       # scoring batch par mots-clés
    └── tracker-candidatures/
        └── SKILL.md                           # gestion de candidatures.json
```

---

## Flux principal

```
[1. recherche offres] → scraping page par page (Playwright)
    → score.py : score chaque offre (0-10) vs mots-clés profil
    → filtre : écarte les URLs déjà dans candidatures.json
    → affiche uniquement score ≥ 6, triées par score décroissant
    → propose : "Ajouter ces X offres à candidatures.json ?"

[2. génération candidature] → skill generate-candidature
    → Playwright : lire l'offre complète (URL)
    → extraire email de contact dans la page
    → générer lettre de motivation MD (profil_linkedin.md + détails offre)
    → sauvegarder : lettres/YYYY-MM-DD-<slug-poste>.md
    → convertir profil_linkedin.md → CV PDF  (pandoc)
    → convertir lettre → PDF                 (pandoc)
    → créer draft Gmail avec CV PDF + lettre PDF en pièces jointes
    → mettre à jour candidatures.json : statut "candidature prête"

[3. gestion candidatures] → skill tracker-candidatures
    → lister / filtrer par statut
    → marquer "postulé" / "refusé" / "candidature prête"
    → stats de candidature
```

---

## `candidatures.json` — Structure

```json
[
  {
    "url": "https://choisirleservicepublic.gouv.fr/offre-emploi/...",
    "titre": "Expert IA ...",
    "score": 8,
    "statut": "à postuler",
    "date_trouvee": "2026-05-13"
  }
]
```

**Statuts possibles :** `à postuler` · `postulé` · `refusé`

Champ `date_postulation` ajouté automatiquement lors du passage au statut `postulé`.

---

## Scoring en deux passes

### Passe 1 — Script `score.py` (keyword match, rapide)

Filtre grossier pour écarter les offres manifestement hors sujet avant d'appeler l'agent.

```python
KEYWORDS = {
    "ia_core":     ["ia", "intelligence artificielle", "llm", "mlops",
                    "machine learning", "deep learning", "nlp", "gen ai", "rag"],
    "architecture": ["architecte", "architecture", "souverain", "on-premise",
                     "cloud", "devops", "infra"],
    "formation":   ["formateur", "formation", "pédagogie", "acculturation", "academy"],
    "management":  ["cto", "chef de projet", "responsable", "lead", "directeur", "manager"],
    "data":        ["data scientist", "data engineer", "données", "analytics"]
}

WEIGHTS = {"ia_core": 4, "formation": 3, "architecture": 2, "management": 2, "data": 1}
```

```
score brut = Σ (poids × nb_occurrences dans titre + domaine)
score keyword = min(10, score brut)
```

**Seuil passe 1 : ≥ 4** (intentionnellement bas pour ne pas éliminer des offres pertinentes avant l'agent)

Interface CLI :
```bash
# Entrée : JSON lines stdin | Sortie : JSON lines avec "score_keyword"
python3 score.py --seuil 4 < offres.json
```

### Passe 2 — Agent Claude Sonnet 4.6 (scoring critique, décisif)

Pour chaque offre ayant passé le seuil keyword, un agent **Sonnet 4.6** lit `profil_linkedin.md` + les détails de l'offre et donne un score critique. **Ce score a le dernier mot.**

Script `score_agent.py` :
```bash
# Entrée : une offre JSON sur stdin
# Sortie : JSON avec "score_agent" (0-10) et "raison" (1-2 phrases)
python3 score_agent.py --profil profil_linkedin.md < offre.json
```

Prompt envoyé à `claude -p ... --model claude-sonnet-4-6` :
```
Tu es un recruteur expert. Voici le profil LinkedIn de François Pina
et une offre d'emploi dans la fonction publique française.

Évalue la pertinence de cette offre pour ce profil de 0 à 10.
Sois critique : pénalise si le poste est trop junior/senior,
hors domaine principal (IA/MLOps/formation), ou géographiquement
incompatible avec le remote.

Réponds UNIQUEMENT avec ce JSON (pas de texte autour) :
{"score": N, "raison": "1-2 phrases expliquant le score"}

PROFIL:
{contenu de profil_linkedin.md}

OFFRE:
Titre: ...
Employeur: ...
Domaine: ...
Description: ...
```

**Seuil final : score_agent ≥ 6** pour apparaître dans les résultats.  
Résultats triés par `score_agent` décroissant.

---

## Skill `tracker-candidatures`

### Commandes supportées

| Phrase utilisateur | Action |
|---|---|
| "montre mes candidatures" | Liste toutes les offres par statut |
| "marque X comme postulé" | Statut → `postulé` + `date_postulation` = today |
| "marque X comme refusé" | Statut → `refusé` |
| "supprime X de la liste" | Retire l'entrée |
| "combien j'ai postulé ?" | Stats par statut |

### Logique anti-doublon

Vérification par URL avant tout ajout. Si l'URL existe déjà dans `candidatures.json` (peu importe le statut) :
- Pendant le scraping → ignorée silencieusement
- Si tentative manuelle → avertissement explicite

---

## Workflow utilisateur typique

```
1. "Trouve des offres IA catégorie A télétravail"
   → scraping + scoring automatique
   → affiche les N offres ≥ 6/10 (doublons exclus)

2. "Ajoute les X meilleures à mes candidatures"
   → candidatures.json mis à jour
   → git commit automatique (hook PostToolUse sur Write)

3. "Montre mes candidatures à postuler"
   → liste triée par score

4. [après avoir postulé]
   "Marque Expert IA ANSSI comme postulé"
   → statut + date mis à jour
```

---

## Mise à jour du skill `choisirleservicepublic-search`

Ajouter dans le SKILL.md :
1. Appel à `score.py` après chaque page scrapée
2. Chargement de `candidatures.json` au début pour constituer la liste des URLs à exclure
3. Format de sortie : tableau avec colonne Score en premier

---

## Skill `generate-candidature`

Invoqué par l'utilisateur sur une offre spécifique (URL ou titre).

### Étapes

1. **Lire l'offre** — Playwright sur l'URL, snapshot pour extraire : description complète, email de contact, employeur, lieu
2. **Générer la lettre** — Appel à **Claude Opus 4.7** (`claude-opus-4-7`) via CLI subprocess (`claude -p "..." --model claude-opus-4-7`) avec en contexte : `profil_linkedin.md` + détails offre. Opus 4.7 est utilisé ici (et non le modèle courant) pour la qualité rédactionnelle supérieure sur la lettre et le CV.
3. **Sauvegarder la lettre** — `lettres/YYYY-MM-DD-<slug>.md`
4. **Convertir en PDF** via pandoc :
   ```bash
   pandoc profil_linkedin.md -o cv_francois_pina.pdf
   pandoc lettres/YYYY-MM-DD-<slug>.md -o lettres/YYYY-MM-DD-<slug>.pdf
   ```
5. **Créer le draft Gmail** via `mcp__claude_ai_Gmail__create_draft` avec :
   - `to` : email extrait de l'offre
   - `subject` : "Candidature — [Titre du poste] — François Pina"
   - `body` : corps de la lettre (texte)
   - pièces jointes : CV PDF + lettre PDF
6. **Mettre à jour `candidatures.json`** : statut → `"candidature prête"`

### Structure des fichiers générés

```
postuler-gouv/
├── lettres/
│   ├── 2026-05-13-expert-ia-anssi.md
│   └── 2026-05-13-expert-ia-anssi.pdf
└── cv_francois_pina.pdf          # regénéré à chaque fois
```

### Nouveaux statuts dans `candidatures.json`

`à postuler` → `candidature prête` → `postulé` → `refusé`

---

## Ce qui n'est pas dans ce scope

- Scoring LLM fin (réservé aux top 10-15 offres si besoin ultérieur)
- Interface web de suivi
- Relances automatiques
