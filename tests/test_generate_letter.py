import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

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

def _mock_claude(stdout: str):
    m = MagicMock()
    m.returncode = 0
    m.stdout = stdout
    m.stderr = ""
    return m

def test_slugify():
    mod = load_mod()
    assert mod.slugify("Expert IA - ANSSI") == "expert-ia-anssi"
    assert mod.slugify("Chef de projet MLOps") == "chef-de-projet-mlops"
    assert mod.slugify("Architecte Donnees & IA") == "architecte-donnees-ia"

def test_date_fr_format():
    mod = load_mod()
    from datetime import date
    assert mod.date_fr(date(2026, 5, 13)) == "13 mai 2026"
    assert mod.date_fr(date(2026, 1, 1)) == "1 janvier 2026"

def test_clean_em_dash():
    mod = load_mod()
    assert mod._clean_em_dash("a — b – c") == "a - b - c"
    assert mod._clean_em_dash("aucun") == "aucun"

def test_generate_letter_strips_em_dash(tmp_path):
    mod = load_mod()
    with patch("subprocess.run", return_value=_mock_claude("# Lettre\n\nTexte avec — em-dash et – en-dash.")):
        offre = {"titre": "Expert IA", "employeur": "ANSSI", "description": "MLOps"}
        md_path = mod.generate_letter_md(offre, PROFIL_PATH, str(tmp_path), "2026-05-13")
        content = Path(md_path).read_text(encoding="utf-8")
        assert "—" not in content
        assert "–" not in content
        assert "em-dash" in content

def test_generate_cv_md_creates_file(tmp_path):
    mod = load_mod()
    with patch("subprocess.run", return_value=_mock_claude("# Francois Pina\n\n## Experiences\n- A\n- B")):
        offre = {"titre": "Expert IA", "employeur": "ANSSI", "description": "MLOps"}
        cv_path = mod.generate_cv_md(offre, PROFIL_PATH, str(tmp_path), "2026-05-13")
        assert Path(cv_path).exists()
        assert "cv" in Path(cv_path).name

def test_md_to_pdf_creates_file(tmp_path):
    mod = load_mod()
    md_path = tmp_path / "lettre.md"
    md_path.write_text("# Test\n\n## Section\n\nContenu de test.\n\n- puce 1\n- puce 2")
    pdf_path = mod.md_to_pdf(str(md_path), str(tmp_path / "lettre.pdf"))
    assert Path(pdf_path).exists()
    assert Path(pdf_path).stat().st_size > 1000

def test_pdf_to_base64(tmp_path):
    mod = load_mod()
    md_path = tmp_path / "x.md"
    md_path.write_text("# Hi")
    pdf_path = mod.md_to_pdf(str(md_path), str(tmp_path / "x.pdf"))
    b64 = mod.pdf_to_base64(pdf_path)
    assert isinstance(b64, str)
    assert len(b64) > 100

def test_claude_failure_raises():
    mod = load_mod()
    m = MagicMock(); m.returncode = 1; m.stdout = ""; m.stderr = "boom"
    with patch("subprocess.run", return_value=m):
        try:
            mod._call_claude("test")
            assert False, "should have raised"
        except RuntimeError as e:
            assert "boom" in str(e)

def _capture_prompt():
    captured = {}
    def side(cmd, **kw):
        captured["prompt"] = cmd[2]
        return _mock_claude("# Lettre")
    return captured, side

def test_registre_prive_selectionne_prompt_prive(tmp_path):
    mod = load_mod()
    captured, side = _capture_prompt()
    with patch("subprocess.run", side_effect=side):
        offre = {"titre": "Head of AI", "employeur": "ScaleUp", "lieu": "Paris", "description": "x"}
        mod.generate_letter_md(offre, PROFIL_PATH, str(tmp_path), "2026-05-18", registre="prive")
    assert "secteur privé" in captured["prompt"]
    assert "fonction publique française" not in captured["prompt"]

def test_registre_public_defaut_prompt_fp(tmp_path):
    mod = load_mod()
    captured, side = _capture_prompt()
    with patch("subprocess.run", side_effect=side):
        offre = {"titre": "Expert IA", "employeur": "ANSSI", "lieu": "Paris", "description": "x"}
        mod.generate_letter_md(offre, PROFIL_PATH, str(tmp_path), "2026-05-18")
    assert "fonction publique française" in captured["prompt"]

def test_strip_code_fence_markdown_wrapper():
    mod = load_mod()
    raw = "```markdown\n# Madame, Monsieur\n\nCorps de lettre.\n```"
    assert mod._strip_code_fence(raw) == "# Madame, Monsieur\n\nCorps de lettre."

def test_strip_code_fence_variants():
    mod = load_mod()
    assert mod._strip_code_fence("```\nTexte\n```") == "Texte"
    assert mod._strip_code_fence("```md\nA\n\nB\n```") == "A\n\nB"
    # clôture seule en fin (cas signalé : ``` à la fin du courrier)
    assert mod._strip_code_fence("Bonjour\n\nCordialement\n```") == "Bonjour\n\nCordialement"
    # ouverture seule
    assert mod._strip_code_fence("```markdown\nBonjour") == "Bonjour"

def test_strip_code_fence_noop_sur_lettre_normale():
    mod = load_mod()
    txt = "# Objet\n\nMadame, Monsieur,\n\nTexte ``inline`` non concerné.\n\nCordialement"
    assert mod._strip_code_fence(txt) == txt

def test_call_claude_retire_la_cloture_markdown():
    mod = load_mod()
    with patch("subprocess.run", return_value=_mock_claude("```markdown\n# Lettre\n\nCorps.\n```")):
        out = mod._call_claude("prompt")
    assert "```" not in out
    assert out.startswith("# Lettre")

def test_generate_letter_md_sans_cloture(tmp_path):
    mod = load_mod()
    with patch("subprocess.run", return_value=_mock_claude("```markdown\n# Lettre\n\nCorps de lettre.\n```")):
        offre = {"titre": "Lead AI Engineer", "employeur": "Flowwa", "lieu": "Paris", "description": "LLM"}
        md_path = mod.generate_letter_md(offre, PROFIL_PATH, str(tmp_path), "2026-05-18", registre="prive")
    content = Path(md_path).read_text(encoding="utf-8")
    assert "```" not in content
    assert content.startswith("# Lettre")
