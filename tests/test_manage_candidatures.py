import json, sys, tempfile, pathlib
import importlib.util

def load_mod(json_path):
    spec = importlib.util.spec_from_file_location(
        "manage_candidatures",
        "/home/francoispina/git_projects/postuler-gouv/scripts/manage_candidatures.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.CANDIDATURES_PATH = str(json_path)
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
    mod.add_offre(offre)
    data = json.loads(p.read_text())
    assert len(data) == 1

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
