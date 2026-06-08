"""Génère dashboard.html (autoportant) à partir des données de candidature.

Usage : python3 scripts/build_dashboard.py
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
