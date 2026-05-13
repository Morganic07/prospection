import json, sys
from unittest.mock import patch, MagicMock
import importlib.util

PROFIL_PATH = "/home/francoispina/git_projects/postuler-gouv/profil_linkedin.md"

def make_mock_run(score, raison):
    mock = MagicMock()
    mock.returncode = 0
    mock.stdout = json.dumps({"score": score, "raison": raison})
    mock.stderr = ""
    return mock

def load_mod():
    spec = importlib.util.spec_from_file_location(
        "score_agent",
        "/home/francoispina/git_projects/postuler-gouv/scripts/score_agent.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_score_agent_retourne_json():
    with patch("subprocess.run", return_value=make_mock_run(8, "Profil IA fort, télétravail compatible")):
        mod = load_mod()
        offre = {"titre": "Expert IA", "domaine": "IA", "url": "https://example.com",
                 "description": "Poste MLOps architecte"}
        result = mod.score_offre_with_agent(offre, profil_path=PROFIL_PATH)
        assert result["score_agent"] == 8
        assert "raison" in result

def test_score_agent_erreur_claude_leve_exception():
    mock = MagicMock()
    mock.returncode = 1
    mock.stderr = "claude not found"
    mock.stdout = ""
    with patch("subprocess.run", return_value=mock):
        mod = load_mod()
        offre = {"titre": "Expert IA", "domaine": "IA", "url": "https://example.com"}
        try:
            mod.score_offre_with_agent(offre, profil_path=PROFIL_PATH)
            assert False, "Should have raised"
        except RuntimeError:
            pass

def test_score_agent_json_invalide_leve_exception():
    mock = MagicMock()
    mock.returncode = 0
    mock.stdout = "Ce n'est pas du JSON valide"
    mock.stderr = ""
    with patch("subprocess.run", return_value=mock):
        mod = load_mod()
        offre = {"titre": "Expert IA", "domaine": "IA", "url": "https://example.com"}
        try:
            mod.score_offre_with_agent(offre, profil_path=PROFIL_PATH)
            assert False, "Should have raised"
        except (RuntimeError, json.JSONDecodeError):
            pass
