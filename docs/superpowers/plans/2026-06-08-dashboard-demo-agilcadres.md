# Dashboard de démo Agil'Cadres — Plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Générer un fichier `dashboard.html` autoportant, aux couleurs Agil'Cadres, branché sur les vraies données de `candidatures.json`, pour servir de vitrine au workflow de recherche d'emploi lors du rendez-vous Agil'Cadres.

**Architecture:** Un script Python (`scripts/build_dashboard.py`) lit les données du repo, calcule des métriques pures (KPI, entonnoir, secteurs, ventilation des refus), puis injecte ces valeurs dans un template HTML par substitution de marqueurs. Sortie : un unique fichier HTML double-cliquable, logo embarqué en base64, sans serveur ni dépendance externe.

**Tech Stack:** Python 3 (stdlib uniquement : `json`, `base64`, `pathlib`, `argparse`), pytest pour les tests. Aucune dépendance tierce.

**Spec de référence :** `docs/superpowers/specs/2026-06-08-dashboard-demo-agilcadres-design.md`

---

## Structure des fichiers

- **Créer** `scripts/build_dashboard.py` — module unique contenant toutes les fonctions :
  `infer_secteur`, `compute_metrics`, `categorize_refusals`, `build_activity`, `load_data`,
  `embed_logo`, `render_html`, `main`.
- **Créer** `tests/test_build_dashboard.py` — tests unitaires des fonctions pures + test
  d'intégration de `main`.
- **Produit (généré, non versionné par le script)** `dashboard.html` à la racine.

Convention de chargement de module dans les tests (à mettre en tête de
`tests/test_build_dashboard.py`) :

```python
import importlib.util, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]

def load_mod():
    spec = importlib.util.spec_from_file_location(
        "build_dashboard", ROOT / "scripts" / "build_dashboard.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
```

---

## Task 1: Métriques pures (`compute_metrics` + `infer_secteur`)

**Files:**
- Create: `scripts/build_dashboard.py`
- Test: `tests/test_build_dashboard.py`

- [ ] **Step 1: Écrire le test qui échoue**

Ajouter en tête de `tests/test_build_dashboard.py` le bloc `load_mod()` ci-dessus, puis :

```python
def test_compute_metrics_compte_de_base():
    mod = load_mod()
    cands = [
        {"statut": "postulé", "date_postulation": "2026-05-13", "score_agent": 8.0,
         "url": "https://choisirleservicepublic.gouv.fr/offre-emploi/x"},
        {"statut": "entretien", "date_postulation": "2026-05-20", "score_agent": 6.0,
         "url": "https://www.linkedin.com/jobs/y"},
        {"statut": "refusé", "score_agent": 7.0, "url": "https://welcometothejungle.com/z"},
    ]
    m = mod.compute_metrics(cands)
    assert m["total"] == 3
    assert m["deposees"] == 2          # 2 entrées avec date_postulation
    assert m["entretiens"] == 1
    assert m["score_moyen"] == 7.0     # (8+6+7)/3
    assert m["secteur"] == {"public": 1, "prive": 2}
    assert m["heures_gagnees"] == 3.0  # 2 déposées × 1h30

def test_compute_metrics_liste_vide_ne_plante_pas():
    mod = load_mod()
    m = mod.compute_metrics([])
    assert m["total"] == 0
    assert m["score_moyen"] is None
    assert m["taux_depot"] == 0.0
    assert m["taux_entretien"] == 0.0
```

- [ ] **Step 2: Lancer le test, vérifier l'échec**

Run: `python -m pytest tests/test_build_dashboard.py -v`
Expected: FAIL — `ModuleNotFoundError`/`AttributeError` (le fichier ou la fonction n'existe pas).

- [ ] **Step 3: Implémentation minimale**

Créer `scripts/build_dashboard.py` :

```python
"""Génère dashboard.html (autoportant) à partir des données de candidature.

Usage : python scripts/build_dashboard.py
Sortie : dashboard.html à la racine du repo, double-cliquable.
"""
import json
import base64
import argparse
from pathlib import Path

HOURS_PER_APP = 1.5  # estimation : rédaction lettre + adaptation CV + dépôt, par candidature


def infer_secteur(cand):
    """Déduit 'public' ou 'prive' à partir de l'URL de l'offre."""
    url = (cand.get("url") or "").lower()
    if "choisirleservicepublic" in url or "gouv.fr" in url:
        return "public"
    return "prive"


def compute_metrics(candidatures):
    """Calcule les agrégats affichés en KPI. Fonction pure, sans accès disque."""
    total = len(candidatures)
    deposees = sum(1 for c in candidatures if c.get("date_postulation"))
    entretiens = sum(1 for c in candidatures if c.get("statut") == "entretien")
    scores = [c["score_agent"] for c in candidatures
              if isinstance(c.get("score_agent"), (int, float))]
    score_moyen = round(sum(scores) / len(scores), 1) if scores else None
    secteur = {"public": 0, "prive": 0}
    for c in candidatures:
        secteur[infer_secteur(c)] += 1
    return {
        "total": total,
        "deposees": deposees,
        "entretiens": entretiens,
        "score_moyen": score_moyen,
        "heures_gagnees": round(deposees * HOURS_PER_APP, 1),
        "secteur": secteur,
        "taux_depot": round(deposees / total, 3) if total else 0.0,
        "taux_entretien": round(entretiens / deposees, 3) if deposees else 0.0,
    }
```

- [ ] **Step 4: Lancer le test, vérifier le succès**

Run: `python -m pytest tests/test_build_dashboard.py -v`
Expected: PASS (2 tests).

- [ ] **Step 5: Commit**

```bash
git add scripts/build_dashboard.py tests/test_build_dashboard.py
git commit -m "feat(dashboard): compute_metrics et infer_secteur (TDD)"
```

---

## Task 2: Ventilation des refus (`categorize_refusals`)

**Files:**
- Modify: `scripts/build_dashboard.py`
- Test: `tests/test_build_dashboard.py`

- [ ] **Step 1: Écrire le test qui échoue**

```python
def test_categorize_refusals_trois_paniers():
    mod = load_mod()
    cands = [
        {"statut": "refusé", "raison_refus": "Refus employeur via GestMax (email)"},
        {"statut": "refusé", "date_refus": "2026-05-29", "raison": "bon alignement"},
        {"statut": "refusé", "raison": "Refusé par le candidat : phase d'amorçage non rémunéré"},
        {"statut": "refusé", "raison": "Toulouse rédhibitoire pour le candidat"},
        {"statut": "refusé", "raison": "Correspondance quasi-parfaite IA souveraine"},
        {"statut": "postulé"},  # ignoré : pas un refus
    ]
    r = mod.categorize_refusals(cands)
    assert r["employeur"] == 2   # GestMax + date_refus renseignée
    assert r["candidat"] == 2    # 'Refusé par le candidat' + 'rédhibitoire'
    assert r["sans_suite"] == 1  # raison = justification de scoring, aucune cause de refus
```

- [ ] **Step 2: Lancer le test, vérifier l'échec**

Run: `python -m pytest tests/test_build_dashboard.py::test_categorize_refusals_trois_paniers -v`
Expected: FAIL — `AttributeError: module ... has no attribute 'categorize_refusals'`.

- [ ] **Step 3: Implémentation minimale**

Ajouter dans `scripts/build_dashboard.py` :

```python
_EMP_KEYS = ("refus employeur", "gestmax", "employeur via", "no-reply", "no_reply")
_CAND_KEYS = ("refusé par le candidat", "refuse par le candidat", "rédhibitoire",
              "redhibitoire", "equity", "non rémunéré", "non remunere", "amorçage",
              "amorcage", "incompatible avec")


def categorize_refusals(candidatures):
    """Classe les entrées 'refusé' en 3 paniers : employeur / candidat / sans_suite.

    Le champ `raison` contient souvent la justification de scoring (pas la cause de refus),
    d'où la détection par mots-clés sur raison_refus / date_refus / raison / notes.
    """
    res = {"employeur": 0, "candidat": 0, "sans_suite": 0}
    for c in candidatures:
        if c.get("statut") != "refusé":
            continue
        blob = " ".join(str(c.get(k, "")) for k in ("raison_refus", "raison", "notes")).lower()
        if c.get("date_refus") or any(k in blob for k in _EMP_KEYS):
            res["employeur"] += 1
        elif any(k in blob for k in _CAND_KEYS):
            res["candidat"] += 1
        else:
            res["sans_suite"] += 1
    return res
```

- [ ] **Step 4: Lancer le test, vérifier le succès**

Run: `python -m pytest tests/test_build_dashboard.py::test_categorize_refusals_trois_paniers -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add scripts/build_dashboard.py tests/test_build_dashboard.py
git commit -m "feat(dashboard): categorize_refusals en 3 paniers (TDD)"
```

---

## Task 3: Flux d'activité (`build_activity`)

**Files:**
- Modify: `scripts/build_dashboard.py`
- Test: `tests/test_build_dashboard.py`

- [ ] **Step 1: Écrire le test qui échoue**

```python
def test_build_activity_priorise_entretiens_puis_depots_recents():
    mod = load_mod()
    cands = [
        {"statut": "entretien", "titre": "Lead AI", "employeur": "Beink",
         "date_entretien": "2026-05-22"},
        {"statut": "postulé", "titre": "Chef de produits IA", "employeur": "DSI",
         "date_postulation": "2026-05-20", "score_agent": 8.2},
        {"statut": "postulé", "titre": "Expert IA", "employeur": "Armées",
         "date_postulation": "2026-05-13", "score_agent": 7.9},
    ]
    ev = mod.build_activity(cands, n=3)
    assert ev[0]["type"] == "ENTRETIEN"
    assert ev[0]["label"].startswith("Beink")
    # dépôts triés par date décroissante
    assert ev[1]["type"] == "DÉPOSÉE"
    assert "Chef de produits IA" in ev[1]["label"]
    assert ev[2]["type"] == "DÉPOSÉE"
    assert "Expert IA" in ev[2]["label"]
```

- [ ] **Step 2: Lancer le test, vérifier l'échec**

Run: `python -m pytest tests/test_build_dashboard.py::test_build_activity_priorise_entretiens_puis_depots_recents -v`
Expected: FAIL — `AttributeError: ... 'build_activity'`.

- [ ] **Step 3: Implémentation minimale**

Ajouter dans `scripts/build_dashboard.py` :

```python
def build_activity(candidatures, n=6):
    """Construit la liste du flux d'activité : entretiens d'abord, puis dépôts récents.

    Retour : liste de dicts {type, label} de longueur <= n.
    """
    events = []
    for c in candidatures:
        if c.get("statut") == "entretien":
            label = f"{c.get('employeur', '?')} · {c.get('titre', '?')}"
            date = c.get("date_entretien") or c.get("date_postulation") or ""
            if date:
                label += f" · {date}"
            events.append({"type": "ENTRETIEN", "label": label, "_d": date})

    depots = [c for c in candidatures
              if c.get("date_postulation") and c.get("statut") != "entretien"]
    depots.sort(key=lambda c: c["date_postulation"], reverse=True)
    for c in depots:
        score = c.get("score_agent")
        suffix = f" · score {score}" if isinstance(score, (int, float)) else ""
        events.append({
            "type": "DÉPOSÉE",
            "label": f"{c.get('titre', '?')}{suffix}",
            "_d": c["date_postulation"],
        })

    return [{"type": e["type"], "label": e["label"]} for e in events[:n]]
```

- [ ] **Step 4: Lancer le test, vérifier le succès**

Run: `python -m pytest tests/test_build_dashboard.py::test_build_activity_priorise_entretiens_puis_depots_recents -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add scripts/build_dashboard.py tests/test_build_dashboard.py
git commit -m "feat(dashboard): build_activity flux d'activité (TDD)"
```

---

## Task 4: Entrées/sorties fichiers (`load_data` + `embed_logo`)

**Files:**
- Modify: `scripts/build_dashboard.py`
- Test: `tests/test_build_dashboard.py`

- [ ] **Step 1: Écrire le test qui échoue**

Ajouter `import json, base64, pytest` aux imports du test si absent, puis :

```python
def test_load_data_lit_un_json_valide(tmp_path):
    mod = load_mod()
    p = tmp_path / "c.json"
    p.write_text(json.dumps([{"statut": "postulé"}]), encoding="utf-8")
    data = mod.load_data(str(p))
    assert data == [{"statut": "postulé"}]

def test_load_data_fichier_absent_message_clair(tmp_path):
    mod = load_mod()
    with pytest.raises(SystemExit) as e:
        mod.load_data(str(tmp_path / "absent.json"))
    assert "introuvable" in str(e.value).lower()

def test_embed_logo_retourne_data_uri(tmp_path):
    mod = load_mod()
    png = tmp_path / "logo.png"
    png.write_bytes(b"\x89PNG\r\n\x1a\n fake")
    uri = mod.embed_logo(str(png))
    assert uri.startswith("data:image/png;base64,")
    assert base64.b64decode(uri.split(",", 1)[1]) == b"\x89PNG\r\n\x1a\n fake"
```

- [ ] **Step 2: Lancer le test, vérifier l'échec**

Run: `python -m pytest tests/test_build_dashboard.py -k "load_data or embed_logo" -v`
Expected: FAIL — fonctions inexistantes.

- [ ] **Step 3: Implémentation minimale**

Ajouter dans `scripts/build_dashboard.py` :

```python
def load_data(candidatures_path):
    """Lit candidatures.json. Échec explicite si absent ou JSON invalide."""
    p = Path(candidatures_path)
    if not p.exists():
        raise SystemExit(f"Fichier introuvable : {candidatures_path}")
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise SystemExit(f"JSON invalide dans {candidatures_path} : {e}")


def embed_logo(logo_path):
    """Encode le logo PNG en data URI base64 pour un HTML autoportant."""
    p = Path(logo_path)
    if not p.exists():
        raise SystemExit(f"Logo introuvable : {logo_path}")
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"
```

- [ ] **Step 4: Lancer le test, vérifier le succès**

Run: `python -m pytest tests/test_build_dashboard.py -k "load_data or embed_logo" -v`
Expected: PASS (3 tests).

- [ ] **Step 5: Commit**

```bash
git add scripts/build_dashboard.py tests/test_build_dashboard.py
git commit -m "feat(dashboard): load_data et embed_logo avec erreurs explicites (TDD)"
```

---

## Task 5: Rendu HTML (`render_html`)

**Files:**
- Modify: `scripts/build_dashboard.py`
- Test: `tests/test_build_dashboard.py`

- [ ] **Step 1: Écrire le test qui échoue**

```python
def test_render_html_contient_marque_chiffres_et_logo():
    mod = load_mod()
    metrics = {
        "total": 130, "deposees": 80, "entretiens": 5, "score_moyen": 7.1,
        "heures_gagnees": 120.0, "secteur": {"public": 36, "prive": 94},
        "taux_depot": 0.615, "taux_entretien": 0.063,
    }
    refus = {"employeur": 3, "candidat": 8, "sans_suite": 51}
    activity = [{"type": "ENTRETIEN", "label": "Beink · Lead AI · 2026-05-22"}]
    html = mod.render_html(metrics, refus, activity, "data:image/png;base64,AAA")
    assert html.lstrip().startswith("<!DOCTYPE html>")
    assert "Agil'Cadres" in html
    assert "130" in html and "80" in html and "7,1" in html
    assert "data:image/png;base64,AAA" in html
    assert "#213455" in html          # bleu nuit de la charte
    assert "Beink" in html            # flux d'activité injecté
    assert "Sans suite" in html       # ventilation des refus présente
```

- [ ] **Step 2: Lancer le test, vérifier l'échec**

Run: `python -m pytest tests/test_build_dashboard.py::test_render_html_contient_marque_chiffres_et_logo -v`
Expected: FAIL — `AttributeError: ... 'render_html'`.

- [ ] **Step 3: Implémentation minimale**

Ajouter dans `scripts/build_dashboard.py`. Le template reprend la maquette validée
(layout A, palette Agil'Cadres). On substitue des marqueurs `__NOM__` plutôt que `.format`
pour éviter tout conflit avec les accolades du CSS.

```python
_TEMPLATE = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dashboard Agil'Cadres</title>
<style>
:root{--navy:#213455;--teal:#76C3B1;--coral:#DD6972;--ink:#213455;
--bg:#f4f6f9;--card:#fff;--muted:#6b7689;--line:#e6eaf0;}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);font-family:-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:var(--ink)}
.wrap{max-width:1080px;margin:0 auto;padding:18px}
header{display:flex;align-items:center;gap:14px;background:var(--navy);color:#fff;padding:14px 18px;border-radius:12px}
header img{width:46px;height:46px;border-radius:50%}
header .t1{font-size:18px;font-weight:700;line-height:1.1}
header .t2{font-size:12px;opacity:.8}
header .live{margin-left:auto;font-size:11px;background:var(--teal);color:#0c2b24;padding:4px 10px;border-radius:20px;font-weight:700}
.kpis{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin:16px 0}
.kpi{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px}
.kpi .n{font-size:26px;font-weight:800;color:var(--navy)}
.kpi .n.accent{color:var(--coral)}.kpi .n.teal{color:var(--teal)}
.kpi .l{font-size:11px;color:var(--muted);margin-top:4px;text-transform:uppercase;letter-spacing:.3px}
.kpi .n .est{font-size:13px;color:var(--muted);cursor:help}
.grid2{display:grid;grid-template-columns:1.4fr 1fr;gap:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px}
.card h3{margin:0 0 12px;font-size:14px}
.funnel .step{display:flex;align-items:center;gap:10px;margin:7px 0}
.funnel .barwrap{flex:1;background:#eef1f6;border-radius:6px;overflow:hidden;height:30px}
.funnel .bar{height:100%;border-radius:6px;display:flex;align-items:center;padding-left:10px;color:#fff;font-weight:700;font-size:13px}
.funnel .cap{width:120px;font-size:12px;color:var(--muted)}
.donut{display:flex;align-items:center;gap:18px}
.ring{width:120px;height:120px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.ring .hole{width:78px;height:78px;background:var(--card);border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center}
.ring .hole b{font-size:20px}.ring .hole span{font-size:10px;color:var(--muted)}
.leg{font-size:12px}.leg div{display:flex;align-items:center;gap:6px;margin:6px 0}
.dot{width:11px;height:11px;border-radius:3px;display:inline-block}
.refus{display:flex;gap:10px;margin-top:10px;font-size:12px}
.refus .b{flex:1;background:#f7f8fb;border:1px solid var(--line);border-radius:8px;padding:8px;text-align:center}
.refus .b b{display:block;font-size:18px;color:var(--navy)}
.feed .ev{display:flex;gap:10px;padding:8px 0;border-bottom:1px solid var(--line);font-size:13px}
.feed .ev:last-child{border:0}
.feed .tag{font-size:10px;font-weight:700;padding:2px 7px;border-radius:5px;white-space:nowrap}
.tag.dep{background:#e7f4f0;color:#1f7a64}.tag.ent{background:#fdeaec;color:#b23a47}
.foot{text-align:center;color:var(--muted);font-size:11px;margin-top:16px}
.note{font-size:11px;color:var(--muted)}
</style></head><body><div class="wrap">
<header><img src="__LOGO__" alt="Agil'Cadres">
<div><div class="t1">Agil'Cadres &middot; Recherche d'emploi augmentée par l'IA</div>
<div class="t2">Tableau de pilotage</div></div>
<div class="live">DONNÉES RÉELLES</div></header>
<div class="kpis">
<div class="kpi"><div class="n">__TOTAL__</div><div class="l">Offres analysées</div></div>
<div class="kpi"><div class="n teal">__DEPOSEES__</div><div class="l">Candidatures déposées</div></div>
<div class="kpi"><div class="n accent">__ENTRETIENS__</div><div class="l">Entretiens décrochés</div></div>
<div class="kpi"><div class="n">__SCORE__<span style="font-size:14px">/10</span></div><div class="l">Score pertinence moyen</div></div>
<div class="kpi"><div class="n">~__HEURES__h<span class="est" title="Estimation : ~1h30 de rédaction de lettre + adaptation du CV + dépôt par candidature, sinon réalisé à la main">&#9432;</span></div><div class="l">Temps estimé gagné</div></div>
</div>
<div class="grid2">
<div class="card funnel"><h3>Entonnoir de conversion</h3>
<div class="step"><div class="cap">Analysées</div><div class="barwrap"><div class="bar" style="width:100%;background:var(--navy)">__TOTAL__</div></div></div>
<div class="step"><div class="cap">Déposées</div><div class="barwrap"><div class="bar" style="width:__DEPOT_W__%;background:#3d5a86">__DEPOSEES__</div></div></div>
<div class="step"><div class="cap">Entretiens</div><div class="barwrap"><div class="bar" style="width:6%;background:var(--teal);padding-left:6px">__ENTRETIENS__</div></div></div>
<p class="note">Taux dépôt __DEPOT_PCT__ % &middot; taux entretien __ENT_PCT__ % des dépôts</p></div>
<div class="card"><h3>Public / Privé</h3><div class="donut">
<div class="ring" style="background:conic-gradient(var(--navy) 0 __PRIVE_PCT__%, var(--teal) __PRIVE_PCT__% 100%)"><div class="hole"><b>__TOTAL__</b><span>offres</span></div></div>
<div class="leg"><div><span class="dot" style="background:var(--navy)"></span> Privé &mdash; __PRIVE__ (__PRIVE_PCT__ %)</div>
<div><span class="dot" style="background:var(--teal)"></span> Public &mdash; __PUBLIC__ (__PUBLIC_PCT__ %)</div></div></div></div>
</div>
<div class="card" style="margin-top:12px"><h3>Réponses négatives (ventilées)</h3><div class="refus">
<div class="b"><b>__REF_EMP__</b>Refus employeur</div>
<div class="b"><b>__REF_CAND__</b>Déclinées par moi</div>
<div class="b"><b>__REF_SS__</b>Sans suite / retirées</div></div></div>
<div class="card feed" style="margin-top:12px"><h3>Activité récente</h3>__ACTIVITY__</div>
<div class="foot">Propulsé par Claude &middot; Démo François Pina</div>
</div></body></html>"""


def _fr(x):
    """Formate un nombre à la française (virgule décimale)."""
    return str(x).replace(".", ",")


def render_html(metrics, refusals, activity, logo_uri):
    """Produit la chaîne HTML autoportante. Fonction pure (aucun accès disque)."""
    total = metrics["total"] or 1  # garde anti division par zéro pour les pourcentages
    prive = metrics["secteur"]["prive"]
    public = metrics["secteur"]["public"]
    prive_pct = round(prive / total * 100)
    public_pct = 100 - prive_pct
    score = _fr(metrics["score_moyen"]) if metrics["score_moyen"] is not None else "—"

    rows = []
    for e in activity:
        cls = "ent" if e["type"] == "ENTRETIEN" else "dep"
        rows.append(f'<div class="ev"><span class="tag {cls}">{e["type"]}</span> '
                    f'<span>{e["label"]}</span></div>')
    activity_html = "".join(rows) or '<p class="note">Aucune activité.</p>'

    subs = {
        "__LOGO__": logo_uri,
        "__TOTAL__": str(metrics["total"]),
        "__DEPOSEES__": str(metrics["deposees"]),
        "__ENTRETIENS__": str(metrics["entretiens"]),
        "__SCORE__": score,
        "__HEURES__": _fr(int(metrics["heures_gagnees"])),
        "__DEPOT_W__": str(round(metrics["taux_depot"] * 100)),
        "__DEPOT_PCT__": str(round(metrics["taux_depot"] * 100)),
        "__ENT_PCT__": _fr(round(metrics["taux_entretien"] * 100, 1)),
        "__PRIVE__": str(prive),
        "__PUBLIC__": str(public),
        "__PRIVE_PCT__": str(prive_pct),
        "__PUBLIC_PCT__": str(public_pct),
        "__REF_EMP__": str(refusals["employeur"]),
        "__REF_CAND__": str(refusals["candidat"]),
        "__REF_SS__": str(refusals["sans_suite"]),
        "__ACTIVITY__": activity_html,
    }
    html = _TEMPLATE
    for k, v in subs.items():
        html = html.replace(k, v)
    return html
```

- [ ] **Step 4: Lancer le test, vérifier le succès**

Run: `python -m pytest tests/test_build_dashboard.py::test_render_html_contient_marque_chiffres_et_logo -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add scripts/build_dashboard.py tests/test_build_dashboard.py
git commit -m "feat(dashboard): render_html template Agil'Cadres (TDD)"
```

---

## Task 6: Orchestration (`main`) + test d'intégration

**Files:**
- Modify: `scripts/build_dashboard.py`
- Test: `tests/test_build_dashboard.py`

- [ ] **Step 1: Écrire le test qui échoue**

```python
def test_main_genere_un_html_autoportant(tmp_path):
    mod = load_mod()
    cands = tmp_path / "candidatures.json"
    cands.write_text(json.dumps([
        {"statut": "postulé", "date_postulation": "2026-05-13", "score_agent": 8.0,
         "titre": "Expert IA", "employeur": "Armées",
         "url": "https://choisirleservicepublic.gouv.fr/x"},
        {"statut": "entretien", "titre": "Lead AI", "employeur": "Beink",
         "date_entretien": "2026-05-22", "url": "https://linkedin.com/y"},
        {"statut": "refusé", "raison_refus": "Refus employeur via GestMax",
         "url": "https://wttj.com/z"},
    ]), encoding="utf-8")
    logo = tmp_path / "logo.png"
    logo.write_bytes(b"\x89PNG\r\n\x1a\n fake")
    out = tmp_path / "dashboard.html"

    mod.main(["--candidatures", str(cands), "--logo", str(logo), "--out", str(out)])

    html = out.read_text(encoding="utf-8")
    assert html.lstrip().startswith("<!DOCTYPE html>")
    assert "Agil'Cadres" in html
    assert "Beink" in html                       # entretien dans le flux
    assert "data:image/png;base64," in html      # logo embarqué
    assert "__" not in html                      # tous les marqueurs ont été substitués
```

- [ ] **Step 2: Lancer le test, vérifier l'échec**

Run: `python -m pytest tests/test_build_dashboard.py::test_main_genere_un_html_autoportant -v`
Expected: FAIL — `AttributeError: ... 'main'`.

- [ ] **Step 3: Implémentation minimale**

Ajouter à la fin de `scripts/build_dashboard.py` :

```python
def main(argv=None):
    """Orchestration : load -> compute -> render -> write dashboard.html."""
    parser = argparse.ArgumentParser(description="Génère dashboard.html (démo Agil'Cadres).")
    parser.add_argument("--candidatures", default="candidatures.json")
    parser.add_argument("--logo", default=".scratch/agilcadres/logo.png")
    parser.add_argument("--out", default="dashboard.html")
    args = parser.parse_args(argv)

    candidatures = load_data(args.candidatures)
    metrics = compute_metrics(candidatures)
    refusals = categorize_refusals(candidatures)
    activity = build_activity(candidatures)
    logo_uri = embed_logo(args.logo)
    html = render_html(metrics, refusals, activity, logo_uri)
    Path(args.out).write_text(html, encoding="utf-8")
    print(f"Dashboard généré : {args.out} "
          f"({metrics['total']} offres, {metrics['deposees']} déposées, "
          f"{metrics['entretiens']} entretiens)")


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Lancer le test, vérifier le succès**

Run: `python -m pytest tests/test_build_dashboard.py::test_main_genere_un_html_autoportant -v`
Expected: PASS.

- [ ] **Step 5: Lancer toute la suite de tests**

Run: `python -m pytest tests/test_build_dashboard.py -v`
Expected: PASS (tous les tests, ~9).

- [ ] **Step 6: Génération réelle et vérification manuelle**

Run :
```bash
python scripts/build_dashboard.py
```
Expected : message `Dashboard généré : dashboard.html (130 offres, 80 déposées, 5 entretiens)`.

Puis ouvrir `dashboard.html` dans un navigateur et contrôler visuellement :
le logo s'affiche, les 5 KPI sont cohérents, l'entonnoir et le donut sont corrects,
la ventilation des refus et le flux d'activité s'affichent, la charte Agil'Cadres est respectée.

- [ ] **Step 7: Commit**

```bash
git add scripts/build_dashboard.py tests/test_build_dashboard.py
git commit -m "feat(dashboard): main + génération dashboard.html (TDD)"
```

---

## Notes d'exécution

- **Logo :** le plan suppose la copie locale `.scratch/agilcadres/logo.png` (déjà téléchargée).
  Si elle a disparu, la re-télécharger :
  `curl -sL "https://cdn-assets.inwink.com/c84429ff-1c15-f011-aaa7-6045bd9d3cdc-public/assets/pictures/appicon.png" -o .scratch/agilcadres/logo.png`
- **`dashboard.html` généré :** décider à l'exécution s'il est versionné ou ajouté à
  `.gitignore` (artefact régénérable). Par défaut, ne pas le committer.
- **Confidentialité :** conformément au spec, aucune donnée n'est masquée (choix assumé de
  l'utilisateur). Les noms d'entreprises et d'interlocuteurs apparaissent tels quels.
```
