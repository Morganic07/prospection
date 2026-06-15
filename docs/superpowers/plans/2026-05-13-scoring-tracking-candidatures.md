# Scoring + Tracking Candidatures — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Scorer automatiquement les offres de la FP contre le profil de François (2 passes : keyword + Sonnet 4.6), dédupliquer via candidatures.json, générer lettre + CV en PDF (Opus 4.7 + weasyprint), créer un draft Gmail.

**Architecture:** Scripts Python autonomes (`score.py`, `score_agent.py`, `manage_candidatures.py`, `generate_letter.py`) + 3 SKILL.md mis à jour/créés pour orchestrer depuis Claude Code. Un hook PostToolUse sur Write auto-commit `candidatures.json`.

**Tech Stack:** Python 3, `markdown`, `weasyprint`, Claude CLI (`claude -p`), Playwright MCP, Gmail MCP (`mcp__claude_ai_Gmail__create_draft`).

---

## File Map

| Fichier | Rôle |
|---------|------|
| `scripts/score.py` | Pass 1 : scoring keyword batch (stdin JSON lines → stdout JSON lines) |
| `scripts/score_agent.py` | Pass 2 : scoring Sonnet 4.6 (une offre stdin → JSON avec score_agent + raison) |
| `scripts/manage_candidatures.py` | CRUD candidatures.json (add, list, update-status, stats) |
| `scripts/generate_letter.py` | Génère lettre MD via Opus 4.7, convertit lettre + profil en PDF via weasyprint |
| `candidatures.json` | Source de vérité tracking candidatures |
| `lettres/` | Lettres générées (MD + PDF) |
| `cv_francois_pina.pdf` | CV généré depuis profil_linkedin.md |
| `tests/test_score.py` | Tests unitaires score.py |
| `tests/test_score_agent.py` | Tests unitaires score_agent.py (mock Claude CLI) |
| `tests/test_manage_candidatures.py` | Tests unitaires manage_candidatures.py |
| `.claude/skills/choisirleservicepublic-search/SKILL.md` | Mis à jour : intègre scoring 2 passes + dedup |
| `.claude/skills/tracker-candidatures/SKILL.md` | Créé : gestion candidatures.json via langage naturel |
| `.claude/skills/generate-candidature/SKILL.md` | Créé : flux complet Playwright → lettre → PDF → Gmail |

---

## Task 1 : Setup environnement

**Files:**
- Create: `candidatures.json`
- Create: `lettres/.gitkeep`
- Create: `tests/__init__.py`

- [ ] **Step 1.1 : Installer les dépendances PDF**

```bash
pip install markdown weasyprint
```

Vérifier :
```bash
python3 -c "import markdown; import weasyprint; print('OK')"
```
Expected: `OK`

- [ ] **Step 1.2 : Créer candidatures.json vide**

```bash
echo '[]' > /home/francoispina/git_projects/postuler-gouv/candidatures.json
```

- [ ] **Step 1.3 : Créer les répertoires**

```bash
mkdir -p /home/francoispina/git_projects/postuler-gouv/lettres
mkdir -p /home/francoispina/git_projects/postuler-gouv/scripts
mkdir -p /home/francoispina/git_projects/postuler-gouv/tests
touch /home/francoispina/git_projects/postuler-gouv/lettres/.gitkeep
touch /home/francoispina/git_projects/postuler-gouv/tests/__init__.py
```

- [ ] **Step 1.4 : Commit initial**

```bash
cd /home/francoispina/git_projects/postuler-gouv
git add candidatures.json lettres/.gitkeep tests/__init__.py
git commit -m "feat: scaffold scoring + tracking system"
```

---

## Task 2 : score.py — Scoring keyword (Pass 1)

**Files:**
- Create: `scripts/score.py`
- Create: `tests/test_score.py`

### Algorithme

```
score_brut = Σ (poids_categorie × nb_occurrences_dans_titre_et_domaine)
score_keyword = min(10, score_brut)
Seuil pass 1 : ≥ 4 (permissif, laisse passer pour l'agent)
```

Champs scorés : `titre` + `domaine` (concaténés, lowercase).

- [ ] **Step 2.1 : Écrire le test d'abord**

Créer `tests/test_score.py` :

```python
import json, subprocess, sys

def run_score(offres, seuil=4):
    inp = "\n".join(json.dumps(o) for o in offres)
    result = subprocess.run(
        [sys.executable, "scripts/score.py", "--seuil", str(seuil)],
        input=inp, capture_output=True, text=True,
        cwd="/home/francoispina/git_projects/postuler-gouv"
    )
    assert result.returncode == 0, result.stderr
    return [json.loads(l) for l in result.stdout.strip().split("\n") if l]

def test_offre_ia_score_elevé():
    offres = [{"titre": "Expert IA MLOps", "domaine": "Intelligence artificielle", "url": "https://example.com/1"}]
    res = run_score(offres, seuil=0)
    assert res[0]["score_keyword"] >= 6

def test_offre_hors_sujet_filtree():
    offres = [{"titre": "Infirmier urgences", "domaine": "Santé", "url": "https://example.com/2"}]
    res = run_score(offres, seuil=4)
    assert len(res) == 0

def test_offre_formation_ia_score_correct():
    offres = [{"titre": "Formateur IA générative", "domaine": "Formation", "url": "https://example.com/3"}]
    res = run_score(offres, seuil=0)
    assert res[0]["score_keyword"] >= 5

def test_multiple_offres_filtrées():
    offres = [
        {"titre": "Expert LLM architecture", "domaine": "IA", "url": "https://example.com/4"},
        {"titre": "Agent comptable", "domaine": "Finance", "url": "https://example.com/5"},
    ]
    res = run_score(offres, seuil=4)
    assert len(res) == 1
    assert "llm" in res[0]["titre"].lower() or "llm" in res[0].get("domaine","").lower() or res[0]["score_keyword"] >= 4

def test_score_max_10():
    offres = [{"titre": "IA LLM MLOps architecte intelligence artificielle formateur NLP", "domaine": "IA deep learning gen ai", "url": "https://example.com/6"}]
    res = run_score(offres, seuil=0)
    assert res[0]["score_keyword"] <= 10
```

- [ ] **Step 2.2 : Vérifier que le test échoue**

```bash
cd /home/francoispina/git_projects/postuler-gouv
python3 -m pytest tests/test_score.py -v 2>&1 | head -20
```

Expected: erreur `No such file or directory: 'scripts/score.py'`

- [ ] **Step 2.3 : Écrire scripts/score.py**

```python
#!/usr/bin/env python3
"""Pass 1 scoring: keyword match. Lit JSON lines depuis stdin, écrit JSON lines sur stdout."""
import json, sys, argparse, re

KEYWORDS = {
    "ia_core":    ["ia", "intelligence artificielle", "llm", "mlops",
                   "machine learning", "deep learning", "nlp", "gen ai", "rag"],
    "formation":  ["formateur", "formation", "pédagogie", "acculturation", "academy"],
    "architecture": ["architecte", "architecture", "souverain", "on-premise",
                     "cloud", "devops", "infra"],
    "management": ["cto", "chef de projet", "responsable", "lead", "directeur", "manager"],
    "data":       ["data scientist", "data engineer", "données", "analytics"],
}

WEIGHTS = {"ia_core": 4, "formation": 3, "architecture": 2, "management": 2, "data": 1}

def score_offre(offre: dict) -> int:
    text = (offre.get("titre", "") + " " + offre.get("domaine", "")).lower()
    total = 0
    for cat, kws in KEYWORDS.items():
        hits = sum(1 for kw in kws if re.search(r'\b' + re.escape(kw) + r'\b', text))
        total += WEIGHTS[cat] * hits
    return min(10, total)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seuil", type=int, default=4)
    args = parser.parse_args()

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        offre = json.loads(line)
        s = score_offre(offre)
        if s >= args.seuil:
            offre["score_keyword"] = s
            print(json.dumps(offre, ensure_ascii=False))

if __name__ == "__main__":
    main()
```

- [ ] **Step 2.4 : Vérifier que les tests passent**

```bash
cd /home/francoispina/git_projects/postuler-gouv
python3 -m pytest tests/test_score.py -v
```

Expected: 5 tests PASSED

- [ ] **Step 2.5 : Test manuel CLI**

```bash
echo '{"titre": "Expert IA MLOps", "domaine": "Intelligence artificielle", "url": "https://example.com"}' | python3 scripts/score.py --seuil 4
```

Expected: ligne JSON avec `"score_keyword": N` (N >= 6)

- [ ] **Step 2.6 : Commit**

```bash
cd /home/francoispina/git_projects/postuler-gouv
git add scripts/score.py tests/test_score.py
git commit -m "feat: add keyword scoring script (pass 1)"
```

---

## Task 3 : score_agent.py — Scoring Sonnet 4.6 (Pass 2, décisif)

**Files:**
- Create: `scripts/score_agent.py`
- Create: `tests/test_score_agent.py`

Le script appelle `claude -p "<prompt>" --model claude-sonnet-4-6` via subprocess. Il lit `profil_linkedin.md` + une offre JSON sur stdin, et renvoie `{"score_agent": N, "raison": "..."}`.

- [ ] **Step 3.1 : Écrire le test (avec mock subprocess)**

Créer `tests/test_score_agent.py` :

```python
import json, sys, os
from unittest.mock import patch, MagicMock
sys.path.insert(0, "/home/francoispina/git_projects/postuler-gouv/scripts")

# Import du module en patchant subprocess avant l'import
import importlib

def make_mock_run(score, raison):
    mock = MagicMock()
    mock.returncode = 0
    mock.stdout = json.dumps({"score": score, "raison": raison})
    mock.stderr = ""
    return mock

def load_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "score_agent",
        "/home/francoispina/git_projects/postuler-gouv/scripts/score_agent.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_score_agent_retourne_json():
    with patch("subprocess.run", return_value=make_mock_run(8, "Profil IA fort, télétravail compatible")):
        mod = load_module()
        offre = {"titre": "Expert IA", "domaine": "IA", "url": "https://example.com",
                 "description": "Poste MLOps architecte"}
        result = mod.score_offre_with_agent(offre, profil_path="/home/francoispina/git_projects/postuler-gouv/profil_linkedin.md")
        assert result["score_agent"] == 8
        assert "raison" in result

def test_score_agent_erreur_claude_leve_exception():
    mock = MagicMock()
    mock.returncode = 1
    mock.stderr = "claude not found"
    mock.stdout = ""
    with patch("subprocess.run", return_value=mock):
        mod = load_module()
        offre = {"titre": "Expert IA", "domaine": "IA", "url": "https://example.com"}
        try:
            mod.score_offre_with_agent(offre, profil_path="/home/francoispina/git_projects/postuler-gouv/profil_linkedin.md")
            assert False, "Should have raised"
        except RuntimeError:
            pass

def test_score_agent_json_invalide_leve_exception():
    mock = MagicMock()
    mock.returncode = 0
    mock.stdout = "Ce n'est pas du JSON valide"
    mock.stderr = ""
    with patch("subprocess.run", return_value=mock):
        mod = load_module()
        offre = {"titre": "Expert IA", "domaine": "IA", "url": "https://example.com"}
        try:
            mod.score_offre_with_agent(offre, profil_path="/home/francoispina/git_projects/postuler-gouv/profil_linkedin.md")
            assert False, "Should have raised"
        except (RuntimeError, json.JSONDecodeError):
            pass
```

- [ ] **Step 3.2 : Vérifier que les tests échouent**

```bash
cd /home/francoispina/git_projects/postuler-gouv
python3 -m pytest tests/test_score_agent.py -v 2>&1 | head -15
```

Expected: `ModuleNotFoundError` ou `FileNotFoundError`

- [ ] **Step 3.3 : Écrire scripts/score_agent.py**

```python
#!/usr/bin/env python3
"""Pass 2 scoring: Claude Sonnet 4.6 critique. Lit une offre JSON depuis stdin, écrit JSON avec score_agent + raison."""
import json, sys, subprocess, argparse, re

PROMPT_TEMPLATE = """\
Tu es un recruteur expert. Voici le profil LinkedIn de François Pina \
et une offre d'emploi dans la fonction publique française.

Évalue la pertinence de cette offre pour ce profil de 0 à 10.
Sois critique : pénalise si le poste est trop junior/senior, \
hors domaine principal (IA/MLOps/formation), ou géographiquement \
incompatible avec le remote.

Réponds UNIQUEMENT avec ce JSON (pas de texte autour) :
{{"score": N, "raison": "1-2 phrases expliquant le score"}}

PROFIL:
{profil}

OFFRE:
Titre: {titre}
Employeur: {employeur}
Domaine: {domaine}
Description: {description}
"""

def score_offre_with_agent(offre: dict, profil_path: str) -> dict:
    with open(profil_path, "r", encoding="utf-8") as f:
        profil = f.read()

    prompt = PROMPT_TEMPLATE.format(
        profil=profil,
        titre=offre.get("titre", ""),
        employeur=offre.get("employeur", ""),
        domaine=offre.get("domaine", ""),
        description=offre.get("description", ""),
    )

    result = subprocess.run(
        ["claude", "-p", prompt, "--model", "claude-sonnet-4-6"],
        capture_output=True, text=True, timeout=60
    )

    if result.returncode != 0:
        raise RuntimeError(f"claude CLI error: {result.stderr}")

    raw = result.stdout.strip()
    # Extraire le JSON même si Claude ajoute du texte autour
    match = re.search(r'\{.*\}', raw, re.DOTALL)
    if not match:
        raise RuntimeError(f"Réponse non-JSON de l'agent: {raw[:200]}")

    data = json.loads(match.group())
    return {"score_agent": data["score"], "raison": data["raison"]}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profil", default="profil_linkedin.md")
    args = parser.parse_args()

    raw = sys.stdin.read().strip()
    offre = json.loads(raw)
    result = score_offre_with_agent(offre, profil_path=args.profil)
    offre.update(result)
    print(json.dumps(offre, ensure_ascii=False))

if __name__ == "__main__":
    main()
```

- [ ] **Step 3.4 : Vérifier que les tests passent**

```bash
cd /home/francoispina/git_projects/postuler-gouv
python3 -m pytest tests/test_score_agent.py -v
```

Expected: 3 tests PASSED

- [ ] **Step 3.5 : Commit**

```bash
cd /home/francoispina/git_projects/postuler-gouv
git add scripts/score_agent.py tests/test_score_agent.py
git commit -m "feat: add Sonnet 4.6 agent scoring script (pass 2, final word)"
```

---

## Task 4 : manage_candidatures.py — CRUD candidatures.json

**Files:**
- Create: `scripts/manage_candidatures.py`
- Create: `tests/test_manage_candidatures.py`

- [ ] **Step 4.1 : Écrire les tests**

Créer `tests/test_manage_candidatures.py` :

```python
import json, sys, os, tempfile, shutil
sys.path.insert(0, "/home/francoispina/git_projects/postuler-gouv/scripts")

import importlib.util, pathlib

def load_mod(json_path):
    spec = importlib.util.spec_from_file_location(
        "manage_candidatures",
        "/home/francoispina/git_projects/postuler-gouv/scripts/manage_candidatures.py"
    )
    mod = importlib.util.module_from_spec(spec)
    mod.CANDIDATURES_PATH = str(json_path)
    spec.loader.exec_module(mod)
    return mod

def make_tmp():
    d = tempfile.mkdtemp()
    p = pathlib.Path(d) / "candidatures.json"
    p.write_text("[]")
    return p

def test_add_offre():
    p = make_tmp()
    mod = load_mod(p)
    offre = {"url": "https://example.com/1", "titre": "Expert IA", "score": 8,
             "statut": "à postuler", "date_trouvee": "2026-05-13"}
    mod.add_offre(offre)
    data = json.loads(p.read_text())
    assert len(data) == 1
    assert data[0]["url"] == "https://example.com/1"

def test_add_doublon_ignore():
    p = make_tmp()
    mod = load_mod(p)
    offre = {"url": "https://example.com/1", "titre": "Expert IA", "score": 8,
             "statut": "à postuler", "date_trouvee": "2026-05-13"}
    mod.add_offre(offre)
    mod.add_offre(offre)  # doublon
    data = json.loads(p.read_text())
    assert len(data) == 1  # pas de doublon

def test_update_statut_postule():
    p = make_tmp()
    mod = load_mod(p)
    offre = {"url": "https://example.com/2", "titre": "Formateur IA", "score": 7,
             "statut": "à postuler", "date_trouvee": "2026-05-13"}
    mod.add_offre(offre)
    mod.update_statut("https://example.com/2", "postulé")
    data = json.loads(p.read_text())
    assert data[0]["statut"] == "postulé"
    assert "date_postulation" in data[0]

def test_list_par_statut():
    p = make_tmp()
    mod = load_mod(p)
    mod.add_offre({"url": "https://example.com/3", "titre": "A", "score": 8, "statut": "à postuler", "date_trouvee": "2026-05-13"})
    mod.add_offre({"url": "https://example.com/4", "titre": "B", "score": 6, "statut": "postulé", "date_trouvee": "2026-05-13"})
    result = mod.list_offres(statut="à postuler")
    assert len(result) == 1
    assert result[0]["titre"] == "A"

def test_stats():
    p = make_tmp()
    mod = load_mod(p)
    mod.add_offre({"url": "https://example.com/5", "titre": "A", "score": 8, "statut": "à postuler", "date_trouvee": "2026-05-13"})
    mod.add_offre({"url": "https://example.com/6", "titre": "B", "score": 6, "statut": "postulé", "date_trouvee": "2026-05-13"})
    stats = mod.get_stats()
    assert stats["à postuler"] == 1
    assert stats["postulé"] == 1
```

- [ ] **Step 4.2 : Vérifier que les tests échouent**

```bash
cd /home/francoispina/git_projects/postuler-gouv
python3 -m pytest tests/test_manage_candidatures.py -v 2>&1 | head -10
```

Expected: erreur import/FileNotFoundError

- [ ] **Step 4.3 : Écrire scripts/manage_candidatures.py**

```python
#!/usr/bin/env python3
"""CRUD pour candidatures.json. Utilisé par les skills tracker-candidatures et generate-candidature."""
import json, sys, argparse
from datetime import date
from pathlib import Path

CANDIDATURES_PATH = str(Path(__file__).parent.parent / "candidatures.json")

def _load() -> list:
    p = Path(CANDIDATURES_PATH)
    if not p.exists():
        return []
    return json.loads(p.read_text(encoding="utf-8"))

def _save(data: list):
    Path(CANDIDATURES_PATH).write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )

def add_offre(offre: dict) -> bool:
    """Ajoute une offre. Retourne False si l'URL existe déjà (doublon ignoré)."""
    data = _load()
    if any(o["url"] == offre["url"] for o in data):
        return False
    data.append(offre)
    _save(data)
    return True

def update_statut(url: str, statut: str):
    """Met à jour le statut. Ajoute date_postulation si statut='postulé'."""
    data = _load()
    for o in data:
        if o["url"] == url:
            o["statut"] = statut
            if statut == "postulé":
                o["date_postulation"] = str(date.today())
            _save(data)
            return
    raise ValueError(f"URL non trouvée : {url}")

def list_offres(statut: str = None) -> list:
    """Liste toutes les offres, filtrées par statut si fourni."""
    data = _load()
    if statut:
        data = [o for o in data if o["statut"] == statut]
    return sorted(data, key=lambda o: o.get("score_agent", o.get("score", 0)), reverse=True)

def remove_offre(url: str):
    data = _load()
    data = [o for o in data if o["url"] != url]
    _save(data)

def get_stats() -> dict:
    data = _load()
    stats = {}
    for o in data:
        stats[o["statut"]] = stats.get(o["statut"], 0) + 1
    return stats

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd")

    p_add = sub.add_parser("add")
    p_add.add_argument("offre_json")

    p_status = sub.add_parser("update-status")
    p_status.add_argument("url")
    p_status.add_argument("statut")

    p_list = sub.add_parser("list")
    p_list.add_argument("--statut", default=None)

    sub.add_parser("stats")

    args = parser.parse_args()

    if args.cmd == "add":
        offre = json.loads(args.offre_json)
        ok = add_offre(offre)
        print("added" if ok else "duplicate_ignored")
    elif args.cmd == "update-status":
        update_statut(args.url, args.statut)
        print("updated")
    elif args.cmd == "list":
        for o in list_offres(args.statut):
            print(json.dumps(o, ensure_ascii=False))
    elif args.cmd == "stats":
        print(json.dumps(get_stats(), ensure_ascii=False))

if __name__ == "__main__":
    main()
```

- [ ] **Step 4.4 : Vérifier que les tests passent**

```bash
cd /home/francoispina/git_projects/postuler-gouv
python3 -m pytest tests/test_manage_candidatures.py -v
```

Expected: 5 tests PASSED

- [ ] **Step 4.5 : Commit**

```bash
cd /home/francoispina/git_projects/postuler-gouv
git add scripts/manage_candidatures.py tests/test_manage_candidatures.py
git commit -m "feat: add candidatures CRUD script"
```

---

## Task 5 : Mettre à jour le SKILL.md choisirleservicepublic-search

**Files:**
- Modify: `.claude/skills/choisirleservicepublic-search/SKILL.md`

Ajouter les sections : scoring 2 passes + déduplication + format de sortie avec colonne Score.

- [ ] **Step 5.1 : Ajouter la section Scoring dans le SKILL.md**

Ajouter après la section "## Workflow de scraping avec Playwright" :

```markdown
---

## Scoring et déduplication

### Avant de scraper : charger candidatures.json

Au début de chaque recherche, charger les URLs déjà suivies :

```python
import json
with open("candidatures.json") as f:
    urls_connues = {o["url"] for o in json.load(f)}
```

### Après extraction de chaque page : passer les 2 passes de scoring

**Pass 1 — keyword (script score.py, seuil ≥ 4) :**
```bash
# Filtre grossier, rapide. Élimine les offres manifestement hors sujet.
echo '<offre_json>' | python3 scripts/score.py --seuil 4
# Sortie : JSON avec "score_keyword" ajouté, ou rien si < seuil
```

**Pass 2 — Sonnet 4.6 (script score_agent.py, seuil ≥ 6, DÉCISIF) :**
```bash
# Pour chaque offre ayant passé la pass 1, appel à l'agent.
# Ce score a le DERNIER MOT.
echo '<offre_json>' | python3 scripts/score_agent.py --profil profil_linkedin.md
# Sortie : JSON avec "score_agent" et "raison"
```

**Exclure les doublons :** avant d'afficher une offre, vérifier que son URL n'est pas dans `urls_connues`.

**Seuil final d'affichage : score_agent ≥ 6, triées par score_agent décroissant.**

### Proposition d'ajout

Après affichage, proposer :
> "Ajouter ces X offres à candidatures.json ?"

Si oui, pour chaque offre :
```bash
python3 scripts/manage_candidatures.py add '<offre_json>'
```
```

- [ ] **Step 5.2 : Mettre à jour le format de présentation des résultats**

Remplacer le tableau existant par :

```markdown
## Format de présentation des résultats

```markdown
| Score | Poste | Employeur | Lieu | Raison agent |
|-------|-------|-----------|------|--------------|
| 8/10  | ...   | ...       | ...  | ...          |
```

Indiquer en en-tête : nombre d'offres scrappées, nombre ayant passé pass 1, nombre affichées (≥ 6 agent), doublons exclus.
```

- [ ] **Step 5.3 : Vérification manuelle**

Lire le SKILL.md mis à jour et vérifier la cohérence.

```bash
cat /home/francoispina/git_projects/postuler-gouv/.claude/skills/choisirleservicepublic-search/SKILL.md | wc -l
```

- [ ] **Step 5.4 : Commit**

```bash
cd /home/francoispina/git_projects/postuler-gouv
git add .claude/skills/choisirleservicepublic-search/SKILL.md
git commit -m "feat: update search skill with 2-pass scoring + dedup"
```

---

## Task 6 : Créer le SKILL.md tracker-candidatures

**Files:**
- Create: `.claude/skills/tracker-candidatures/SKILL.md`

- [ ] **Step 6.1 : Créer le répertoire et le SKILL.md**

```bash
mkdir -p /home/francoispina/git_projects/postuler-gouv/.claude/skills/tracker-candidatures
```

Contenu de `.claude/skills/tracker-candidatures/SKILL.md` :

```markdown
---
name: tracker-candidatures
description: Gérer le suivi des candidatures (candidatures.json). Utiliser ce skill dès que l'utilisateur veut voir, modifier ou avoir des stats sur ses candidatures : "montre mes candidatures", "marque comme postulé", "combien j'ai postulé", "supprime cette offre".
---

# Tracker Candidatures

Toutes les opérations lisent/écrivent `candidatures.json` via `scripts/manage_candidatures.py`.

## Commandes disponibles

| Phrase utilisateur | Commande |
|---|---|
| "montre mes candidatures" | `python3 scripts/manage_candidatures.py list` |
| "montre mes candidatures à postuler" | `python3 scripts/manage_candidatures.py list --statut "à postuler"` |
| "marque [titre/URL] comme postulé" | `python3 scripts/manage_candidatures.py update-status "<url>" "postulé"` |
| "marque [titre/URL] comme refusé" | `python3 scripts/manage_candidatures.py update-status "<url>" "refusé"` |
| "marque [titre/URL] comme candidature prête" | `python3 scripts/manage_candidatures.py update-status "<url>" "candidature prête"` |
| "supprime [titre/URL]" | Lire candidatures.json, identifier l'URL, puis `python3 scripts/manage_candidatures.py` (utiliser remove_offre via python3 -c) |
| "combien j'ai postulé ?" | `python3 scripts/manage_candidatures.py stats` |

## Identifier une offre par titre

Si l'utilisateur donne un titre (pas une URL), chercher l'URL correspondante :

```bash
python3 scripts/manage_candidatures.py list | python3 -c "
import json, sys
titre = 'ANSSI'  # remplacer par le mot-clé de l'utilisateur
for line in sys.stdin:
    o = json.loads(line)
    if titre.lower() in o['titre'].lower():
        print(o['url'], '-', o['titre'])
"
```

## Format d'affichage

Présenter les candidatures sous forme de tableau markdown :

```markdown
| Score | Titre | Statut | Date |
|-------|-------|--------|------|
| 8/10  | Expert IA ANSSI | à postuler | 2026-05-13 |
```

Grouper par statut si toutes les candidatures sont affichées.

## Statuts possibles

`à postuler` → `candidature prête` → `postulé` → `refusé`

- `date_postulation` est ajouté automatiquement au passage à `postulé`

## Anti-doublon

Lors d'un ajout manuel, si l'URL existe déjà dans candidatures.json (peu importe le statut), afficher un avertissement explicite et ne pas ajouter.
```

- [ ] **Step 6.2 : Commit**

```bash
cd /home/francoispina/git_projects/postuler-gouv
git add .claude/skills/tracker-candidatures/SKILL.md
git commit -m "feat: create tracker-candidatures skill"
```

---

## Task 7 : generate_letter.py — Lettre Opus 4.7 + PDFs weasyprint

**Files:**
- Create: `scripts/generate_letter.py`
- Create: `tests/test_generate_letter.py`

- [ ] **Step 7.1 : Écrire les tests**

Créer `tests/test_generate_letter.py` :

```python
import sys, os, tempfile, json
from pathlib import Path
from unittest.mock import patch, MagicMock

sys.path.insert(0, "/home/francoispina/git_projects/postuler-gouv/scripts")

PROFIL_PATH = "/home/francoispina/git_projects/postuler-gouv/profil_linkedin.md"

def load_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "generate_letter",
        "/home/francoispina/git_projects/postuler-gouv/scripts/generate_letter.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_slugify():
    mod = load_mod()
    assert mod.slugify("Expert IA — ANSSI") == "expert-ia-anssi"
    assert mod.slugify("Chef de projet MLOps") == "chef-de-projet-mlops"

def test_generate_letter_creates_md(tmp_path):
    mock_result = MagicMock()
    mock_result.returncode = 0
    mock_result.stdout = "# Lettre de motivation\n\nCorps de la lettre."
    mock_result.stderr = ""

    with patch("subprocess.run", return_value=mock_result):
        mod = load_mod()
        offre = {"titre": "Expert IA", "employeur": "ANSSI",
                 "description": "Poste MLOps", "email": "recrutement@anssi.fr"}
        md_path = mod.generate_letter_md(
            offre=offre,
            profil_path=PROFIL_PATH,
            output_dir=str(tmp_path),
            date_str="2026-05-13"
        )
        assert Path(md_path).exists()
        content = Path(md_path).read_text()
        assert "Lettre" in content

def test_md_to_pdf_creates_file(tmp_path):
    mod = load_mod()
    md_path = tmp_path / "lettre.md"
    md_path.write_text("# Test\n\nContenu de test.")
    pdf_path = mod.md_to_pdf(str(md_path), str(tmp_path / "lettre.pdf"))
    assert Path(pdf_path).exists()
    assert Path(pdf_path).stat().st_size > 100
```

- [ ] **Step 7.2 : Vérifier que les tests échouent**

```bash
cd /home/francoispina/git_projects/postuler-gouv
python3 -m pytest tests/test_generate_letter.py -v 2>&1 | head -10
```

- [ ] **Step 7.3 : Installer markdown + weasyprint si pas encore fait**

```bash
pip install markdown weasyprint
python3 -c "import markdown; import weasyprint; print('OK')"
```

- [ ] **Step 7.4 : Écrire scripts/generate_letter.py**

```python
#!/usr/bin/env python3
"""Génère lettre de motivation (Opus 4.7) + PDFs (lettre + CV) via weasyprint."""
import json, sys, subprocess, argparse, re
from datetime import date
from pathlib import Path

import markdown as md_lib
import weasyprint

PROMPT_TEMPLATE = """\
Tu es François Pina. Génère une lettre de motivation professionnelle en français \
pour le poste ci-dessous, en t'appuyant sur ton profil LinkedIn.

La lettre doit :
- Être adressée à l'employeur mentionné
- Mettre en avant les expériences IA/MLOps/formation les plus pertinentes du profil
- Être sobre, directe, sans formule creuse
- Tenir en une page (400-500 mots)
- Commencer par "Madame, Monsieur," et finir par une formule de politesse standard

Réponds UNIQUEMENT avec le contenu Markdown de la lettre (pas de commentaires, pas de \```).

PROFIL LINKEDIN:
{profil}

POSTE:
Titre: {titre}
Employeur: {employeur}
Description: {description}
"""

def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r'[àâä]', 'a', text)
    text = re.sub(r'[éèêë]', 'e', text)
    text = re.sub(r'[îï]', 'i', text)
    text = re.sub(r'[ôö]', 'o', text)
    text = re.sub(r'[ùûü]', 'u', text)
    text = re.sub(r'[ç]', 'c', text)
    text = re.sub(r'[^a-z0-9]+', '-', text)
    return text.strip('-')

def generate_letter_md(offre: dict, profil_path: str, output_dir: str, date_str: str) -> str:
    with open(profil_path, "r", encoding="utf-8") as f:
        profil = f.read()

    prompt = PROMPT_TEMPLATE.format(
        profil=profil,
        titre=offre.get("titre", ""),
        employeur=offre.get("employeur", ""),
        description=offre.get("description", ""),
    )

    result = subprocess.run(
        ["claude", "-p", prompt, "--model", "claude-opus-4-7"],
        capture_output=True, text=True, timeout=120
    )

    if result.returncode != 0:
        raise RuntimeError(f"claude CLI error: {result.stderr}")

    slug = slugify(offre.get("titre", "poste"))
    filename = f"{date_str}-{slug}.md"
    out_path = Path(output_dir) / filename
    out_path.write_text(result.stdout.strip(), encoding="utf-8")
    return str(out_path)

def md_to_pdf(md_path: str, pdf_path: str) -> str:
    content = Path(md_path).read_text(encoding="utf-8")
    html = md_lib.markdown(content)
    styled_html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  body {{ font-family: Arial, sans-serif; font-size: 11pt; margin: 2cm; line-height: 1.5; }}
  h1 {{ font-size: 14pt; }} h2 {{ font-size: 12pt; }}
</style></head><body>{html}</body></html>"""
    weasyprint.HTML(string=styled_html).write_pdf(pdf_path)
    return pdf_path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profil", default="profil_linkedin.md")
    parser.add_argument("--output-dir", default="lettres")
    parser.add_argument("offre_json")
    args = parser.parse_args()

    offre = json.loads(args.offre_json)
    date_str = str(date.today())
    output_dir = Path(args.output_dir)
    output_dir.mkdir(exist_ok=True)

    print("Génération de la lettre via Opus 4.7...")
    md_path = generate_letter_md(offre, args.profil, str(output_dir), date_str)
    print(f"Lettre MD : {md_path}")

    pdf_path = md_path.replace(".md", ".pdf")
    md_to_pdf(md_path, pdf_path)
    print(f"Lettre PDF : {pdf_path}")

    # CV depuis profil_linkedin.md
    cv_pdf = "cv_francois_pina.pdf"
    md_to_pdf(args.profil, cv_pdf)
    print(f"CV PDF : {cv_pdf}")

    print(json.dumps({"lettre_md": md_path, "lettre_pdf": pdf_path, "cv_pdf": cv_pdf}))

if __name__ == "__main__":
    main()
```

- [ ] **Step 7.5 : Vérifier que les tests passent**

```bash
cd /home/francoispina/git_projects/postuler-gouv
python3 -m pytest tests/test_generate_letter.py -v
```

Expected: 3 tests PASSED

- [ ] **Step 7.6 : Commit**

```bash
cd /home/francoispina/git_projects/postuler-gouv
git add scripts/generate_letter.py tests/test_generate_letter.py
git commit -m "feat: add letter generation script (Opus 4.7 + weasyprint PDFs)"
```

---

## Task 8 : Créer le SKILL.md generate-candidature

**Files:**
- Create: `.claude/skills/generate-candidature/SKILL.md`

- [ ] **Step 8.1 : Créer le répertoire**

```bash
mkdir -p /home/francoispina/git_projects/postuler-gouv/.claude/skills/generate-candidature
```

- [ ] **Step 8.2 : Créer le SKILL.md**

Contenu :

```markdown
---
name: generate-candidature
description: Générer une candidature complète pour une offre de la fonction publique : lire l'offre via Playwright, extraire l'email de contact, générer lettre (Opus 4.7) + CV en PDF, créer un draft Gmail. Utiliser ce skill dès que l'utilisateur veut postuler à une offre spécifique, générer une lettre de motivation, ou préparer une candidature.
---

# Générer une Candidature

## Prérequis

- `profil_linkedin.md` à la racine du projet
- `scripts/generate_letter.py` disponible
- `scripts/manage_candidatures.py` disponible
- Gmail MCP configuré (`mcp__claude_ai_Gmail__create_draft`)

## Étapes

### 1. Lire l'offre avec Playwright

```
browser_navigate(url="<url_offre>")
browser_snapshot(depth=10)
```

Extraire :
- **Description complète** du poste (tous les paragraphes)
- **Email de contact** : chercher `mailto:` dans les liens ou un email dans le texte (pattern `[\w.+-]+@[\w-]+\.[a-z]{2,}`)
- **Employeur**
- **Lieu**

Si aucun email trouvé : noter `"email": null` et informer l'utilisateur.

### 2. Générer la lettre et les PDFs

```bash
python3 scripts/generate_letter.py \
  --profil profil_linkedin.md \
  --output-dir lettres \
  '{"titre": "...", "employeur": "...", "description": "...", "email": "..."}'
```

Le script retourne un JSON : `{"lettre_md": "...", "lettre_pdf": "...", "cv_pdf": "cv_francois_pina.pdf"}`

### 3. Créer le draft Gmail

Utiliser `mcp__claude_ai_Gmail__create_draft` :
- `to` : email extrait de l'offre (si disponible)
- `subject` : `"Candidature — [Titre du poste] — François Pina"`
- `body` : contenu de la lettre MD convertie en texte (lire le fichier .md)

Note : les pièces jointes PDF ne sont pas supportées directement via le MCP Gmail actuel — mentionner les chemins des PDFs à l'utilisateur pour qu'il les attache manuellement.

### 4. Mettre à jour candidatures.json

```bash
python3 scripts/manage_candidatures.py update-status "<url>" "candidature prête"
```

Si l'offre n'est pas encore dans candidatures.json, l'ajouter d'abord :
```bash
python3 scripts/manage_candidatures.py add '{"url": "...", "titre": "...", "score": N, "statut": "candidature prête", "date_trouvee": "YYYY-MM-DD"}'
```

### 5. Résumé à l'utilisateur

Afficher :
```
Candidature préparée pour : [titre]
- Lettre : lettres/YYYY-MM-DD-<slug>.md (.pdf)
- CV     : cv_francois_pina.pdf
- Draft Gmail créé (à compléter avec les pièces jointes PDF)
- candidatures.json mis à jour → statut : "candidature prête"
```
```

- [ ] **Step 8.3 : Commit**

```bash
cd /home/francoispina/git_projects/postuler-gouv
git add .claude/skills/generate-candidature/SKILL.md
git commit -m "feat: create generate-candidature skill"
```

---

## Task 9 : Hook auto-commit sur candidatures.json

**Files:**
- Modify: `.claude/settings.local.json`

Le hook PostToolUse sur `Write` détecte si `candidatures.json` a été modifié et lance un `git commit` automatique.

- [ ] **Step 9.1 : Ajouter le hook dans settings.local.json**

Ajouter dans `.claude/settings.local.json` la clé `"hooks"` :

```json
"hooks": {
  "PostToolUse": [
    {
      "matcher": "Write",
      "hooks": [
        {
          "type": "command",
          "command": "bash -c 'if echo \"$CLAUDE_TOOL_INPUT\" | grep -q \"candidatures.json\"; then cd /home/francoispina/git_projects/postuler-gouv && git add candidatures.json && git commit -m \"chore: auto-update candidatures.json\" --allow-empty 2>/dev/null; fi'"
        }
      ]
    }
  ]
}
```

- [ ] **Step 9.2 : Vérifier la syntaxe JSON**

```bash
python3 -c "import json; json.load(open('/home/francoispina/git_projects/postuler-gouv/.claude/settings.local.json')); print('JSON OK')"
```

Expected: `JSON OK`

- [ ] **Step 9.3 : Commit**

```bash
cd /home/francoispina/git_projects/postuler-gouv
git add .claude/settings.local.json
git commit -m "feat: add auto-commit hook for candidatures.json"
```

---

## Vérification finale

- [ ] **Tous les tests passent**

```bash
cd /home/francoispina/git_projects/postuler-gouv
python3 -m pytest tests/ -v
```

Expected: tous PASSED (score, score_agent, manage_candidatures, generate_letter)

- [ ] **Test d'intégration manuel : scoring**

```bash
cd /home/francoispina/git_projects/postuler-gouv
echo '{"titre": "Expert IA MLOps architecte", "domaine": "IA", "url": "https://example.com/test"}' \
  | python3 scripts/score.py --seuil 4 \
  | python3 scripts/score_agent.py --profil profil_linkedin.md
```

Expected: JSON avec `score_keyword` et `score_agent` (nécessite `claude` CLI installé)

- [ ] **Push final**

```bash
cd /home/francoispina/git_projects/postuler-gouv
git push
```

---

## Résumé des livrables

| Livrable | Statut attendu |
|----------|---------------|
| `scripts/score.py` | ✅ Keyword scoring, testée |
| `scripts/score_agent.py` | ✅ Sonnet 4.6, testée (mock) |
| `scripts/manage_candidatures.py` | ✅ CRUD, testée |
| `scripts/generate_letter.py` | ✅ Opus 4.7 + weasyprint, testée |
| `candidatures.json` | ✅ Initialisé vide |
| `lettres/` | ✅ Répertoire créé |
| `.claude/skills/choisirleservicepublic-search/SKILL.md` | ✅ Mis à jour : 2 passes + dedup |
| `.claude/skills/tracker-candidatures/SKILL.md` | ✅ Créé |
| `.claude/skills/generate-candidature/SKILL.md` | ✅ Créé |
| Hook auto-commit `candidatures.json` | ✅ Configuré |
