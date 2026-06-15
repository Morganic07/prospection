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
