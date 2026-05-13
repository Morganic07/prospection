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

def test_slugify():
    mod = load_mod()
    assert mod.slugify("Expert IA - ANSSI") == "expert-ia-anssi"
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
