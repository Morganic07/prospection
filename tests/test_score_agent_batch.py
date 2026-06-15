import json, importlib.util
from unittest.mock import patch, MagicMock

PROFIL_PATH = "/home/francoispina/git_projects/postuler-gouv/profil_linkedin.md"


def load_mod():
    spec = importlib.util.spec_from_file_location(
        "score_agent_batch",
        "/home/francoispina/git_projects/postuler-gouv/scripts/score_agent_batch.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make_mock_run(score, raison):
    m = MagicMock()
    m.returncode = 0
    m.stdout = json.dumps({"score": score, "raison": raison})
    m.stderr = ""
    return m


def test_batch_score_et_tri_decroissant():
    mod = load_mod()
    offres = [
        {"titre": "A", "url": "u1", "description": "x"},
        {"titre": "B", "url": "u2", "description": "y"},
        {"titre": "C", "url": "u3", "description": "z"},
    ]
    # subprocess.run est appelé dans score_agent.score_offre_with_agent
    with patch("subprocess.run", return_value=make_mock_run(7, "ok")):
        out = mod.score_batch(offres, PROFIL_PATH, secteur="prive", workers=4)
    assert len(out) == 3
    assert all(o["score_agent"] == 7 for o in out)
    assert [o["url"] for o in out] == ["u1", "u2", "u3"]  # tri stable, scores égaux


def test_batch_offre_en_erreur_n_interrompt_pas_le_lot():
    mod = load_mod()
    offres = [{"titre": "A", "url": "u1"}, {"titre": "B", "url": "u2"}]

    def side_effect(*a, **k):
        m = MagicMock()
        # 1er appel OK, 2e appel renvoie un non-JSON -> RuntimeError dans score_agent
        if side_effect.calls == 0:
            m.returncode, m.stdout, m.stderr = 0, json.dumps({"score": 9, "raison": "top"}), ""
        else:
            m.returncode, m.stdout, m.stderr = 0, "pas du json", ""
        side_effect.calls += 1
        return m
    side_effect.calls = 0

    with patch("subprocess.run", side_effect=side_effect):
        out = mod.score_batch(offres, PROFIL_PATH, secteur="prive", workers=2)
    assert len(out) == 2
    scores = sorted(o["score_agent"] for o in out)
    assert scores == [-1, 9]  # l'offre en erreur est -1, l'autre conservée
