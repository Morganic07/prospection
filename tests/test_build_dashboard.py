"""Tests pour scripts/build_dashboard.py — approche TDD.

Couvre les fonctions pures (compute_metrics, categorize_refusals, build_activity),
les I/O (load_data, embed_logo), le rendu (render_html) et l'orchestration (main).
"""
import base64
import importlib.util
import json
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_mod():
    spec = importlib.util.spec_from_file_location(
        "build_dashboard", ROOT / "scripts" / "build_dashboard.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# --- Task 1 : compute_metrics / infer_secteur ---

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


# --- Task 2 : categorize_refusals ---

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


# --- Task 3 : build_activity ---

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


# --- Task 4 : load_data / embed_logo ---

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


# --- Task 5 : render_html ---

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


# --- Task 6 : main (intégration) ---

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
