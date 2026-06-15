# Pipeline candidatures WTTJ (secteur privé) — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Étendre le pipeline de candidature à Welcome to the Jungle pour des offres IA/tech du secteur privé, en paramétrant par `secteur`/`registre` et en réutilisant scoring, tracker et génération existants.

**Architecture:** Scripts Python existants étendus par un paramètre de secteur (pas de duplication) ; un nouveau skill Playwright de découverte WTTJ ; un fichier de préférences `candidature_prefs.json` pour les faits non présents dans le profil ; dépôt par handoff WTTJ codifié dans l'orchestrateur.

**Tech Stack:** Python 3 (stdlib + `markdown`, `weasyprint`), `claude` CLI (Opus 4.7 / Sonnet 4.6), Playwright MCP, pytest.

Spec : `docs/superpowers/specs/2026-05-18-wttj-pipeline-prive-design.md`

Toutes les commandes s'exécutent depuis `/home/francoispina/git_projects/postuler-gouv`.

---

### Task 1 : Champs `source` / `secteur` dans le tracker

**Files:**
- Modify: `scripts/manage_candidatures.py`
- Test: `tests/test_manage_candidatures.py`

- [ ] **Step 1 : Écrire le test qui échoue**

Ajouter à la fin de `tests/test_manage_candidatures.py` :

```python
def test_add_offre_defaults_source_secteur():
    p = make_tmp()
    mod = load_mod(p)
    mod.add_offre({"url": "https://wttj/x", "titre": "AI Eng", "score": 7,
                   "statut": "à postuler", "date_trouvee": "2026-05-18"})
    data = json.loads(p.read_text())
    assert data[0]["source"] == "csp"
    assert data[0]["secteur"] == "public"

def test_add_offre_explicit_source_secteur():
    p = make_tmp()
    mod = load_mod(p)
    mod.add_offre({"url": "https://wttj/y", "titre": "AI Eng", "score": 7,
                   "statut": "à postuler", "date_trouvee": "2026-05-18",
                   "source": "wttj", "secteur": "prive"})
    data = json.loads(p.read_text())
    assert data[0]["source"] == "wttj"
    assert data[0]["secteur"] == "prive"

def test_list_filtre_par_source():
    p = make_tmp()
    mod = load_mod(p)
    mod.add_offre({"url": "https://csp/a", "titre": "A", "score": 8, "statut": "à postuler", "date_trouvee": "2026-05-18"})
    mod.add_offre({"url": "https://wttj/b", "titre": "B", "score": 6, "statut": "à postuler", "date_trouvee": "2026-05-18", "source": "wttj"})
    res = mod.list_offres(source="wttj")
    assert len(res) == 1
    assert res[0]["titre"] == "B"
```

- [ ] **Step 2 : Lancer le test, vérifier l'échec**

Run: `python3 -m pytest tests/test_manage_candidatures.py -v`
Expected: FAIL (`KeyError: 'source'` et `list_offres() got an unexpected keyword argument 'source'`)

- [ ] **Step 3 : Implémenter le minimum**

Dans `scripts/manage_candidatures.py`, remplacer la fonction `add_offre` par :

```python
def add_offre(offre: dict) -> bool:
    """Ajoute une offre. Retourne False si l'URL existe déjà (doublon ignoré)."""
    data = _load()
    if any(o["url"] == offre["url"] for o in data):
        return False
    offre.setdefault("source", "csp")
    offre.setdefault("secteur", "public")
    data.append(offre)
    _save(data)
    return True
```

Et remplacer `list_offres` par :

```python
def list_offres(statut: str = None, source: str = None, secteur: str = None) -> list:
    """Liste toutes les offres, filtrées par statut/source/secteur si fournis."""
    data = _load()
    if statut:
        data = [o for o in data if o["statut"] == statut]
    if source:
        data = [o for o in data if o.get("source", "csp") == source]
    if secteur:
        data = [o for o in data if o.get("secteur", "public") == secteur]
    return sorted(data, key=lambda o: o.get("score_agent", o.get("score", 0)), reverse=True)
```

Dans `main()`, remplacer le bloc du sous-parseur `list` par :

```python
    p_list = sub.add_parser("list")
    p_list.add_argument("--statut", default=None)
    p_list.add_argument("--source", default=None)
    p_list.add_argument("--secteur", default=None)
```

Et l'appel correspondant par :

```python
    elif args.cmd == "list":
        for o in list_offres(args.statut, args.source, args.secteur):
            print(json.dumps(o, ensure_ascii=False))
```

- [ ] **Step 4 : Lancer les tests, vérifier le succès**

Run: `python3 -m pytest tests/test_manage_candidatures.py -v`
Expected: PASS (tous, y compris les 3 nouveaux)

- [ ] **Step 5 : Commit**

```bash
git add scripts/manage_candidatures.py tests/test_manage_candidatures.py
git commit -m "feat: champs source/secteur dans le tracker candidatures

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 2 : `score.py --secteur prive`

**Files:**
- Modify: `scripts/score.py`
- Test: `tests/test_score.py`

- [ ] **Step 1 : Écrire le test qui échoue**

Ajouter à la fin de `tests/test_score.py` :

```python
def run_score_secteur(offres, seuil, secteur):
    inp = "\n".join(json.dumps(o) for o in offres)
    result = subprocess.run(
        [sys.executable, "scripts/score.py", "--seuil", str(seuil), "--secteur", secteur],
        input=inp, capture_output=True, text=True,
        cwd="/home/francoispina/git_projects/postuler-gouv"
    )
    assert result.returncode == 0, result.stderr
    return [json.loads(l) for l in result.stdout.strip().split("\n") if l]

def test_secteur_prive_capte_termes_tech():
    offres = [{"titre": "Senior Platform Engineer Kubernetes", "domaine": "Tech", "url": "https://wttj/p1"}]
    res = run_score_secteur(offres, seuil=0, secteur="prive")
    assert res[0]["score_keyword"] >= 4

def test_secteur_public_inchange():
    offres = [{"titre": "Expert IA MLOps", "domaine": "Intelligence artificielle", "url": "https://csp/p2"}]
    res = run_score_secteur(offres, seuil=0, secteur="public")
    assert res[0]["score_keyword"] >= 6
```

- [ ] **Step 2 : Lancer le test, vérifier l'échec**

Run: `python3 -m pytest tests/test_score.py::test_secteur_prive_capte_termes_tech -v`
Expected: FAIL (`unrecognized arguments: --secteur`)

- [ ] **Step 3 : Implémenter le minimum**

Dans `scripts/score.py`, après le dict `KEYWORDS` (ligne 15) et avant `WEIGHTS`, ajouter :

```python
KEYWORDS_PRIVE = {
    "ia_core":    KEYWORDS["ia_core"] + ["data scientist", "data engineer",
                  "ml engineer", "computer vision", "generative ai", "agentic"],
    "tech":       ["software engineer", "platform engineer", "backend", "devops",
                   "kubernetes", "sre", "staff engineer", "principal engineer"],
    "architecture": KEYWORDS["architecture"],
    "management": KEYWORDS["management"] + ["head of", "vp engineering", "engineering manager"],
    "data":       KEYWORDS["data"],
}

WEIGHTS_PRIVE = {"ia_core": 4, "tech": 3, "architecture": 2, "management": 2, "data": 1}
```

Remplacer la signature de `score_offre` et son corps par :

```python
def score_offre(offre: dict, secteur: str = "public") -> int:
    raw = (offre.get("titre", "") + " " + offre.get("domaine", "")).lower()
    text = _strip_accents(raw)
    kw_map = KEYWORDS_PRIVE if secteur == "prive" else KEYWORDS
    w_map = WEIGHTS_PRIVE if secteur == "prive" else WEIGHTS
    total = 0
    for cat, kws in kw_map.items():
        hits = sum(1 for kw in kws if re.search(r'\b' + re.escape(_strip_accents(kw)) + r'\b', text))
        total += w_map[cat] * hits
    return min(10, total)
```

Dans `main()`, ajouter l'argument et passer `secteur` :

```python
    parser.add_argument("--seuil", type=int, default=4)
    parser.add_argument("--secteur", choices=["public", "prive"], default="public")
    args = parser.parse_args()

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        offre = json.loads(line)
        s = score_offre(offre, secteur=args.secteur)
        if s >= args.seuil:
            offre["score_keyword"] = s
            print(json.dumps(offre, ensure_ascii=False))
```

- [ ] **Step 4 : Lancer les tests, vérifier le succès**

Run: `python3 -m pytest tests/test_score.py -v`
Expected: PASS (anciens + 2 nouveaux)

- [ ] **Step 5 : Commit**

```bash
git add scripts/score.py tests/test_score.py
git commit -m "feat: score.py --secteur prive (mots-cles IA/tech elargis)

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 3 : `score_agent.py --secteur prive`

**Files:**
- Modify: `scripts/score_agent.py`
- Test: `tests/test_score_agent.py`

- [ ] **Step 1 : Écrire le test qui échoue**

Ajouter à la fin de `tests/test_score_agent.py` :

```python
def test_secteur_prive_utilise_prompt_prive(monkeypatch):
    captured = {}
    def fake_run(cmd, **kw):
        captured["prompt"] = cmd[2]
        return make_mock_run(7, "Bon fit IA privé")
    import subprocess as sp
    monkeypatch.setattr(sp, "run", fake_run)
    mod = load_mod()
    offre = {"titre": "Head of AI", "employeur": "ScaleUp", "domaine": "IA",
             "lieu": "Paris", "description": "Lead AI team"}
    res = mod.score_offre_with_agent(offre, profil_path=PROFIL_PATH, secteur="prive")
    assert res["score_agent"] == 7
    assert "fonction publique" not in captured["prompt"].lower()
    assert "secteur privé" in captured["prompt"].lower()

def test_secteur_public_defaut_prompt_fp(monkeypatch):
    captured = {}
    def fake_run(cmd, **kw):
        captured["prompt"] = cmd[2]
        return make_mock_run(8, "Bon fit FP")
    import subprocess as sp
    monkeypatch.setattr(sp, "run", fake_run)
    mod = load_mod()
    offre = {"titre": "Expert IA", "employeur": "ANSSI", "domaine": "IA",
             "lieu": "Paris", "description": "x"}
    res = mod.score_offre_with_agent(offre, profil_path=PROFIL_PATH)
    assert "fonction publique" in captured["prompt"].lower()
```

- [ ] **Step 2 : Lancer le test, vérifier l'échec**

Run: `python3 -m pytest tests/test_score_agent.py::test_secteur_prive_utilise_prompt_prive -v`
Expected: FAIL (`score_offre_with_agent() got an unexpected keyword argument 'secteur'`)

- [ ] **Step 3 : Implémenter le minimum**

Dans `scripts/score_agent.py`, après `PROMPT_TEMPLATE` (ligne 35), ajouter le prompt privé :

```python
PROMPT_TEMPLATE_PRIVE = """\
Tu es un recruteur expert. Voici le profil LinkedIn de François Pina \
et une offre d'emploi dans le secteur privé (entreprise, scale-up, ESN, éditeur).

Évalue la pertinence de cette offre pour ce profil de 0 à 10.

Critères de notation :
- Plus : domaine IA / LLM / MLOps / data / architecture / plateforme tech
- Plus : séniorité cohérente avec un profil CTO 20+ ans (Head of, Principal, Staff, Lead, Director)
- Moins : poste junior, alternance, stage
- Moins : hors domaine tech/IA

Mobilité du candidat :
- Basé à Saint-Germain-en-Laye (Île-de-France), accepte le télétravail
- Accepte Paris / IDF en hybride ou présentiel partiel
- NE PAS pénaliser une offre full remote ou IDF
- Pénaliser seulement si présentiel temps plein imposé hors IDF

Réponds UNIQUEMENT avec ce JSON (pas de texte autour) :
{{"score": N, "raison": "1-2 phrases expliquant le score"}}

PROFIL:
{profil}

OFFRE:
Titre: {titre}
Employeur: {employeur}
Domaine: {domaine}
Lieu: {lieu}
Description: {description}
"""
```

Remplacer la signature et le début de `score_offre_with_agent` par :

```python
def score_offre_with_agent(offre: dict, profil_path: str, secteur: str = "public") -> dict:
    with open(profil_path, "r", encoding="utf-8") as f:
        profil = f.read()

    template = PROMPT_TEMPLATE_PRIVE if secteur == "prive" else PROMPT_TEMPLATE
    prompt = template.format(
        profil=profil,
        titre=offre.get("titre", ""),
        employeur=offre.get("employeur", ""),
        domaine=offre.get("domaine", ""),
        lieu=offre.get("lieu", ""),
        description=offre.get("description", ""),
    )
```

(le reste de la fonction inchangé)

Dans `main()`, ajouter l'argument et le passer :

```python
    parser.add_argument("--profil", default="profil_linkedin.md")
    parser.add_argument("--secteur", choices=["public", "prive"], default="public")
    args = parser.parse_args()

    raw = sys.stdin.read().strip()
    offre = json.loads(raw)
    result = score_offre_with_agent(offre, profil_path=args.profil, secteur=args.secteur)
    offre.update(result)
    print(json.dumps(offre, ensure_ascii=False))
```

- [ ] **Step 4 : Lancer les tests, vérifier le succès**

Run: `python3 -m pytest tests/test_score_agent.py -v`
Expected: PASS (anciens + 2 nouveaux)

- [ ] **Step 5 : Commit**

```bash
git add scripts/score_agent.py tests/test_score_agent.py
git commit -m "feat: score_agent.py --secteur prive (prompt fit prive)

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 4 : `generate_letter.py --registre prive` (lettre seule)

**Files:**
- Modify: `scripts/generate_letter.py`
- Test: `tests/test_generate_letter.py`

- [ ] **Step 1 : Écrire le test qui échoue**

Ajouter à la fin de `tests/test_generate_letter.py` :

```python
import importlib.util as _ilu

def _load_gl():
    spec = _ilu.spec_from_file_location(
        "generate_letter",
        "/home/francoispina/git_projects/postuler-gouv/scripts/generate_letter.py")
    m = _ilu.module_from_spec(spec); spec.loader.exec_module(m); return m

def test_registre_prive_selectionne_prompt_prive(tmp_path, monkeypatch):
    gl = _load_gl()
    captured = {}
    monkeypatch.setattr(gl, "_call_claude", lambda p, **k: captured.setdefault("p", p) or "# Lettre")
    profil = tmp_path / "profil.md"; profil.write_text("CTO IA")
    offre = {"titre": "Head of AI", "employeur": "ScaleUp", "lieu": "Paris", "description": "x"}
    gl.generate_letter_md(offre, str(profil), str(tmp_path), "2026-05-18", registre="prive")
    assert "Madame, Monsieur" not in captured["p"]
    assert "considération distinguée" not in captured["p"]

def test_registre_public_defaut_prompt_fp(tmp_path, monkeypatch):
    gl = _load_gl()
    captured = {}
    monkeypatch.setattr(gl, "_call_claude", lambda p, **k: captured.setdefault("p", p) or "# Lettre")
    profil = tmp_path / "profil.md"; profil.write_text("CTO IA")
    offre = {"titre": "Expert IA", "employeur": "ANSSI", "lieu": "Paris", "description": "x"}
    gl.generate_letter_md(offre, str(profil), str(tmp_path), "2026-05-18")
    assert "considération distinguée" in captured["p"]
```

- [ ] **Step 2 : Lancer le test, vérifier l'échec**

Run: `python3 -m pytest tests/test_generate_letter.py::test_registre_prive_selectionne_prompt_prive -v`
Expected: FAIL (`generate_letter_md() got an unexpected keyword argument 'registre'`)

- [ ] **Step 3 : Implémenter le minimum**

Dans `scripts/generate_letter.py`, après `LETTRE_PROMPT` (ligne 80), ajouter :

```python
LETTRE_PROMPT_PRIVE = """\
Tu es François Pina. Génère une lettre de motivation en français pour le poste \
ci-dessous (secteur privé), en t'appuyant sur ton profil LinkedIn.

CONTEXTE
Tu candidates dans une entreprise privée (scale-up, éditeur, ESN, grand groupe). \
Le registre est professionnel mais direct, orienté proposition de valeur, sans \
formalisme administratif.

STRUCTURE EXIGÉE (Markdown)
- Pas de bloc en-tête postal. Commencer directement par le corps.
- Accroche : 1 phrase qui dit pourquoi ce poste / cette entreprise t'intéresse \
(cite 1 élément concret de l'offre)
- Paragraphe valeur : 2-3 réalisations DU PROFIL qui répondent au besoin (concret, chiffré si possible)
- Paragraphe apport : ce que tu apportes à l'équipe (posture architecte/lead/formateur)
- Clôture brève et professionnelle, sans "Madame, Monsieur" ni "considération distinguée"
- Signature : "François Pina"

CONTRAINTES
- 250 à 350 mots
- Ton direct, factuel, jamais marketing, aucun superlatif
- AUCUN em dash (—) : tiret simple (-) uniquement
- AUCUN emoji

ACCENTS - CRITIQUE
Utilise systématiquement les accents français corrects (à â ä é è ê ë î ï ô ö ù û ü ç). \
Aucun mot accentué écrit en ASCII (« François » pas « Francois »).

TERMINOLOGIE TECHNIQUE
- "modèles de langage" (PAS "modèles de langue")
- "grands modèles de langage" ou "LLM"
- "apprentissage profond" pour "deep learning"
- En cas de doute : terme anglais en italique plutôt qu'un calque inventé.

Réponds UNIQUEMENT avec le Markdown de la lettre. Pas de commentaires.

PROFIL LINKEDIN
{profil}

OFFRE
Titre: {titre}
Employeur: {employeur}
Lieu: {lieu}
Description: {description}
"""
```

Remplacer la fonction `generate_letter_md` par :

```python
def generate_letter_md(offre: dict, profil_path: str, output_dir: str, date_str: str,
                       registre: str = "public") -> str:
    profil = Path(profil_path).read_text(encoding="utf-8")
    d = date.fromisoformat(date_str)
    if registre == "prive":
        prompt = LETTRE_PROMPT_PRIVE.format(
            profil=profil,
            titre=offre.get("titre", ""),
            employeur=offre.get("employeur", ""),
            lieu=offre.get("lieu", ""),
            description=offre.get("description", ""),
        )
    else:
        prompt = LETTRE_PROMPT.format(
            profil=profil,
            date_fr=date_fr(d),
            titre=offre.get("titre", ""),
            employeur=offre.get("employeur", ""),
            lieu=offre.get("lieu", ""),
            description=offre.get("description", ""),
        )
    content = _call_claude(prompt)
    slug = slugify(offre.get("titre", "poste"))
    out_path = Path(output_dir) / f"{date_str}-{slug}.md"
    out_path.write_text(content, encoding="utf-8")
    return str(out_path)
```

Dans `main()`, ajouter l'argument et le propager (le CV reste inchangé) :

```python
    parser.add_argument("--profil", default="profil_linkedin.md")
    parser.add_argument("--output-dir", default="lettres")
    parser.add_argument("--registre", choices=["public", "prive"], default="public")
    parser.add_argument("offre_json")
    args = parser.parse_args()
```

Et remplacer la ligne d'appel à `generate_letter_md` dans `main()` par :

```python
    lettre_md = generate_letter_md(offre, args.profil, str(output_dir), date_str,
                                   registre=args.registre)
```

- [ ] **Step 4 : Lancer les tests, vérifier le succès**

Run: `python3 -m pytest tests/test_generate_letter.py -v`
Expected: PASS (anciens + 2 nouveaux)

- [ ] **Step 5 : Commit**

```bash
git add scripts/generate_letter.py tests/test_generate_letter.py
git commit -m "feat: generate_letter.py --registre prive (lettre registre entreprise)

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 5 : `candidature_prefs` (faits non présents dans le profil)

**Files:**
- Create: `scripts/candidature_prefs.py`
- Create: `candidature_prefs.example.json`
- Modify: `.gitignore`
- Test: `tests/test_candidature_prefs.py`

- [ ] **Step 1 : Écrire le test qui échoue**

Créer `tests/test_candidature_prefs.py` :

```python
import json, tempfile, pathlib, importlib.util, pytest

def load_mod():
    spec = importlib.util.spec_from_file_location(
        "candidature_prefs",
        "/home/francoispina/git_projects/postuler-gouv/scripts/candidature_prefs.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def tmp_prefs(d):
    p = pathlib.Path(tempfile.mkdtemp()) / "candidature_prefs.json"
    p.write_text(json.dumps(d, ensure_ascii=False)); return str(p)

def test_get_fact_present():
    mod = load_mod()
    path = tmp_prefs({"pretention_salariale": "85-100 k€", "disponibilite": "immédiate"})
    assert mod.get_fact("pretention_salariale", path) == "85-100 k€"

def test_get_fact_absent_leve_erreur_explicite():
    mod = load_mod()
    path = tmp_prefs({"disponibilite": "immédiate"})
    with pytest.raises(mod.MissingFactError) as e:
        mod.get_fact("pretention_salariale", path)
    assert "pretention_salariale" in str(e.value)

def test_fichier_absent_leve_erreur_explicite():
    mod = load_mod()
    with pytest.raises(mod.MissingFactError):
        mod.get_fact("disponibilite", "/n/existe/pas.json")
```

- [ ] **Step 2 : Lancer le test, vérifier l'échec**

Run: `python3 -m pytest tests/test_candidature_prefs.py -v`
Expected: FAIL (`No module named ... candidature_prefs` / fichier inexistant)

- [ ] **Step 3 : Implémenter le minimum**

Créer `scripts/candidature_prefs.py` :

```python
#!/usr/bin/env python3
"""Faits candidat non présents dans profil_linkedin.md (préférences de candidature).
Vérité terrain pour répondre aux questions de présélection factuelles.
JAMAIS d'invention : si un fait manque, on lève MissingFactError."""
import json
from pathlib import Path

DEFAULT_PATH = "candidature_prefs.json"

class MissingFactError(Exception):
    """Levée quand un fait requis est absent du fichier de préférences."""

def _load(path: str) -> dict:
    p = Path(path)
    if not p.exists():
        raise MissingFactError(
            f"Fichier de préférences introuvable : {path}. "
            f"Copier candidature_prefs.example.json et le remplir.")
    return json.loads(p.read_text(encoding="utf-8"))

def get_fact(key: str, path: str = DEFAULT_PATH):
    data = _load(path)
    if key not in data or data[key] in (None, ""):
        raise MissingFactError(
            f"Fait requis absent du fichier de préférences : '{key}'. "
            f"L'ajouter à {path} ; ne jamais inventer une valeur.")
    return data[key]
```

Créer `candidature_prefs.example.json` :

```json
{
  "pretention_salariale": "À REMPLIR (ex: 90-110 k€ brut annuel)",
  "disponibilite": "À REMPLIR (ex: immédiate / préavis 3 mois)",
  "preavis": "À REMPLIR (ex: aucun / 3 mois)",
  "mobilite": "À REMPLIR (ex: IDF + télétravail, pas de relocation)",
  "teletravail_accepte": "À REMPLIR (ex: hybride 3j/semaine, full remote ok)",
  "autorisation_travail": "À REMPLIR (ex: nationalité française, UE)",
  "langues": "À REMPLIR (ex: français natif, anglais professionnel)"
}
```

Ajouter à la fin de `.gitignore` :

```
candidature_prefs.json
```

- [ ] **Step 4 : Lancer les tests + vérifier l'ignore git**

Run: `python3 -m pytest tests/test_candidature_prefs.py -v`
Expected: PASS (3 tests)

Run: `git check-ignore candidature_prefs.json && echo IGNORED`
Expected: affiche `candidature_prefs.json` puis `IGNORED`

- [ ] **Step 5 : Commit**

```bash
git add scripts/candidature_prefs.py candidature_prefs.example.json .gitignore tests/test_candidature_prefs.py
git commit -m "feat: candidature_prefs (faits hors profil, jamais inventes)

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 6 : Skill `welcometothejungle-search`

**Files:**
- Create: `.claude/skills/welcometothejungle-search/SKILL.md`

- [ ] **Step 1 : Écrire le SKILL.md**

Créer `.claude/skills/welcometothejungle-search/SKILL.md` :

```markdown
---
name: welcometothejungle-search
description: Rechercher et extraire des offres d'emploi IA/tech du secteur privé sur welcometothejungle.com via Playwright. Utiliser ce skill quand l'utilisateur veut découvrir, lister ou scraper des offres privées sur WTTJ (avec mots-clés, localisation, filtres), en amont du scoring secteur prive.
---

# Recherche d'offres Welcome to the Jungle (privé)

Découverte d'offres privées sur WTTJ, en amont du pipeline (scoring `--secteur prive`).
La candidature elle-même (login + modale) est documentée dans `lancer-recherche-fp`.

## URL de recherche

Construire directement l'URL, ne pas piloter le champ de recherche UI :

```
https://www.welcometothejungle.com/fr/jobs?query=<MOTS>&aroundQuery=<LIEU>&page=<N>
```

- `query` : mots-clés encodés (ex. `intelligence%20artificielle`, `MLOps`, `LLM`)
- `aroundQuery` : localisation (ex. `Paris%2C%20France`) ; omettre pour France entière
- `page` : pagination 1..N

## Extraction des cartes (Playwright)

`browser_navigate` vers l'URL, accepter le bandeau cookies si présent, puis
`browser_evaluate` :

```js
() => [...document.querySelectorAll('a[href*="/jobs/"]')]
  .map(a => {
    const card = a.closest('li,article,div[class*=ais-Hits]') || a;
    const t = card.innerText.replace(/\s+/g,' ').trim();
    return { url: a.href.split('?')[0], bloc: t.slice(0,200) };
  })
  .filter(o => /\/companies\/.+\/jobs\//.test(o.url));
```

Déduire de `bloc` : `titre`, `employeur`, `lieu`, `contrat`. Émettre une ligne
JSON par offre : `{"url","titre","employeur","domaine","lieu","source":"wttj","secteur":"prive"}`.

## Description complète d'une offre

Pour le pass 2 agent, charger la page offre et extraire le texte :

```js
() => {
  const m = document.querySelector('[data-testid="job-section-description"]')
        || document.querySelector('main');
  return m ? m.innerText.replace(/\s+/g,' ').trim().slice(0, 6000) : '';
}
```

## Pièges connus

1. Page SPA Algolia : attendre le rendu (`browser_wait_for` 2s) avant extraction.
2. Pagination : `page` au-delà du dernier renvoie une liste vide → condition d'arrêt.
3. Offre retirée : page 404 / redirigée vers la page entreprise → classer `refusé`
   (même convention que [[lancer-recherche-fp]]).
4. Anti-bot : pagination modérée, ne pas enchaîner >5 pages sans pause.
```

- [ ] **Step 2 : Test de récupération (sous-agent) — RED puis GREEN**

Dispatcher un sous-agent (Agent tool, subagent_type general-purpose) avec ce prompt :

> Voici un skill. [coller le contenu de `.claude/skills/welcometothejungle-search/SKILL.md`]
> SCÉNARIO : on veut les offres "MLOps" à Paris sur WTTJ, page 2.
> 1. Quelle URL exacte construis-tu ?
> 2. Quel canal de candidature pour ces offres (email ? formulaire ?) ?
> 3. Que fais-tu si la page renvoie une liste vide ?
> Réponds uniquement sur la base du skill.

Expected GREEN : l'agent produit
`https://www.welcometothejungle.com/fr/jobs?query=MLOps&aroundQuery=Paris%2C%20France&page=2`,
indique que la candidature passe par login + modale WTTJ (pas email), et
qu'une liste vide = condition d'arrêt de pagination.

Si l'agent échoue sur un point, corriger la section correspondante du SKILL.md
et relancer le sous-agent jusqu'au GREEN.

- [ ] **Step 3 : Commit**

```bash
git add .claude/skills/welcometothejungle-search/SKILL.md
git commit -m "feat: skill welcometothejungle-search (decouverte offres privees)

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 7 : Branche WTTJ + dépôt handoff dans `lancer-recherche-fp`

**Files:**
- Modify: `.claude/skills/lancer-recherche-fp/SKILL.md`

- [ ] **Step 1 : Baseline sous-agent (RED)**

Dispatcher un sous-agent avec la section actuelle « Methodes de candidature observees »
de `.claude/skills/lancer-recherche-fp/SKILL.md` + ce scénario :

> On veut traiter une offre privée trouvée sur welcometothejungle.com.
> 1. Quel secteur/registre passes-tu au scoring et à la génération ?
> 2. Comment se fait le dépôt sur WTTJ ?
> 3. Une question de présélection demande la prétention salariale : que fais-tu ?
> Réponds uniquement sur la base du contenu fourni.

Documenter verbatim les manques (le contenu actuel ne couvre ni `--secteur prive`,
ni `--registre prive`, ni la modale WTTJ `apply-form-field-*`, ni `candidature_prefs`).

- [ ] **Step 2 : Écrire l'ajout (GREEN)**

Dans `.claude/skills/lancer-recherche-fp/SKILL.md`, juste avant la section
`## Pieges connus a eviter`, insérer :

```markdown
## Source WTTJ (secteur privé)

Découverte via le skill [[welcometothejungle-search]]. Pipeline :

1. Découverte WTTJ → lignes JSON `source=wttj, secteur=prive`.
2. Dédoublonnage vs `candidatures.json` (par URL).
3. Pass 1 : `python3 scripts/score.py --seuil 4 --secteur prive`
4. Description complète via Playwright (cf. welcometothejungle-search).
5. Pass 2 : `python3 scripts/score_agent.py --secteur prive`
6. Tri, présentation, STOP (sélection utilisateur).
7. Génération : `python3 scripts/generate_letter.py --registre prive '<offre_json>'`
8. Dépôt handoff WTTJ (ci-dessous).
9. Tracker : statut + `source=wttj`, `secteur=prive`.

### Dépôt handoff WTTJ

1. `browser_navigate` vers l'offre → bouton « Postuler ».
2. **Login = handoff manuel.** Non connecté → redirection `/authenticate/signin`.
   L'utilisateur se connecte lui-même, confirme « connecté ». Cookies
   persistants : 1 seul login par session (cf. [[feedback-franceconnect-handoff]]
   pour la philosophie handoff).
3. Re-navigation vers l'offre, clic « Postuler » (actif) → modale.
4. Remplissage via `[data-testid="apply-form-field-*"]` :
   `firstname/lastname/email` pré-remplis (laisser tels quels), `phone`,
   `subtitle` (poste actuel), `cover_letter` (texte de la lettre `.md`),
   upload CV via le bouton « Importer un fichier » → `browser_file_upload`.
5. Cocher « Utiliser uniquement pour cette candidature » si présente ; laisser
   le consentement RGPD à l'utilisateur (cf. [[feedback-ats-use-once-checkbox]]).
6. **Questions de présélection :**
   - Factuelles (salaire, disponibilité, préavis, mobilité, télétravail,
     autorisation de travail, langues) : `python3 -c "import sys;
     sys.path.insert(0,'scripts'); import candidature_prefs as c;
     print(c.get_fact('<cle>'))"`. Si `MissingFactError` : signaler la
     question précise à l'utilisateur, NE PAS inventer.
   - Libres/motivationnelles : rédiger depuis `profil_linkedin.md` + l'offre,
     cohérent avec la lettre ; l'utilisateur relit avant envoi.
7. **Clic « J'envoie ma candidature ! » par l'utilisateur** (irréversible).
   À confirmation : `update-status <url> "postulé"`.

Canal : **toujours** handoff WTTJ pour `source=wttj` (jamais d'email / draft Gmail).
```

- [ ] **Step 3 : Re-test sous-agent (GREEN)**

Relancer le sous-agent de Step 1 avec le SKILL.md mis à jour. Attendu :
- secteur/registre `prive` aux deux étapes ;
- dépôt = handoff login WTTJ + modale `apply-form-field-*` + clic final utilisateur ;
- prétention salariale → `candidature_prefs.get_fact`, signaler si absent, jamais inventer.

Si un point échoue, corriger la section et relancer jusqu'au GREEN.

- [ ] **Step 4 : Commit**

```bash
git add .claude/skills/lancer-recherche-fp/SKILL.md
git commit -m "feat: branche WTTJ prive + depot handoff dans lancer-recherche-fp

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 8 : Dry-run end-to-end (1 offre) — checkpoint manuel

**Files:** aucun (validation d'intégration ; remplir `candidature_prefs.json` au préalable)

- [ ] **Step 1 : Pré-requis**

Copier et remplir le fichier de préférences (valeurs réelles, pas les placeholders) :

```bash
cp candidature_prefs.example.json candidature_prefs.json
```

Éditer `candidature_prefs.json` avec les vraies valeurs (l'utilisateur fournit
salaire, disponibilité, etc.). Vérifier qu'il est bien ignoré par git :

Run: `git status --porcelain candidature_prefs.json`
Expected: aucune sortie (fichier ignoré)

- [ ] **Step 2 : Découverte + scoring sur une requête réelle**

Via le skill `welcometothejungle-search` : récupérer la page 1 d'une requête
(ex. `query=LLM&aroundQuery=Paris%2C%20France`), produire les lignes JSON, puis :

```bash
<offres.jsonl python3 scripts/score.py --seuil 4 --secteur prive \
  | while read l; do echo "$l" | python3 scripts/score_agent.py --secteur prive; done
```

Expected: chaque offre ressort avec `score_keyword`, `score_agent`, `raison`
cohérents (1 offre clairement IA/senior notée haut, 1 hors-sujet notée bas).

- [ ] **Step 3 : Génération docs registre privé (1 offre du top)**

```bash
python3 scripts/generate_letter.py --registre prive '<offre_json_du_top>'
```

Expected: 2 PDF dans `lettres/` ; **l'utilisateur relit le ton de la lettre**
(registre entreprise, pas de « Madame, Monsieur … considération distinguée »).

- [ ] **Step 4 : Dépôt handoff sur l'offre (checkpoint utilisateur)**

Suivre la sous-procédure « Dépôt handoff WTTJ » de `lancer-recherche-fp` sur
cette offre : handoff login → remplissage modale → préselection via
`candidature_prefs` → l'utilisateur valide le clic final.

Expected: candidature envoyée par l'utilisateur ; tracker mis à jour
(`source=wttj`, `secteur=prive`, `statut=postulé`).

- [ ] **Step 5 : Commit du tracker**

```bash
git add candidatures.json
git commit -m "chore: dry-run WTTJ prive valide (1 offre postulee end-to-end)

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

Après ce dry-run validé, le pipeline WTTJ privé peut passer à l'échelle.

---

## Self-Review (effectuée)

- **Couverture spec :** skill découverte (T6), scoring `--secteur` (T2/T3),
  lettre `--registre` (T4), CV inchangé (non modifié, conforme), tracker
  `source/secteur` (T1), `candidature_prefs` (T5), dépôt handoff + présélection
  (T7), tests + déploiement progressif (chaque tâche TDD + T8 dry-run). Tous les
  éléments de la spec sont couverts.
- **Placeholders :** aucun "TBD/TODO" ; code complet à chaque étape.
- **Cohérence des types :** `secteur` ∈ {public, prive}, `registre` ∈
  {public, prive}, `source` ∈ {csp, wttj} — homogènes entre T1–T8.
  `get_fact(key, path)` / `MissingFactError` cohérents entre T5 et T7.
```
