"""Tests pour scripts/create_draft.py — approche TDD.

Les 5 tests couvrent :
1. encode_attachment sur un PDF
2. encode_attachment sur un fichier a extension inconnue (fallback MIME)
3. validate_inputs avec fichier manquant -> SystemExit
4. validate_inputs avec fichier trop lourd -> SystemExit
5. main() en mode --dry-run : JSON valide, urlopen non appele
"""
import base64, importlib.util, json, sys
from pathlib import Path
from unittest import mock

import pytest

# ---------------------------------------------------------------------------
# Chargement du module create_draft sans l'executer (__name__ != "__main__")
# ---------------------------------------------------------------------------
def load_create_draft():
    spec = importlib.util.spec_from_file_location(
        "create_draft",
        "/home/francoispina/git_projects/postuler-gouv/scripts/create_draft.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------------------
# 1. encode_attachment : fichier PDF
# ---------------------------------------------------------------------------
def test_encode_attachment_pdf(tmp_path):
    pdf = tmp_path / "lettre.pdf"
    pdf.write_bytes(b"%PDF-1.4 dummy content")

    mod = load_create_draft()
    result = mod.encode_attachment(pdf)

    assert result["filename"] == "lettre.pdf"
    assert result["mime_type"] == "application/pdf"
    assert isinstance(result["content_b64"], str)
    assert len(result["content_b64"]) > 0
    # Verifier que le base64 est valide
    decoded = base64.b64decode(result["content_b64"])
    assert decoded == b"%PDF-1.4 dummy content"


# ---------------------------------------------------------------------------
# 2. encode_attachment : extension inconnue -> fallback application/octet-stream
# ---------------------------------------------------------------------------
def test_encode_attachment_unknown_extension(tmp_path):
    f = tmp_path / "data.unknownextfoo"
    f.write_bytes(b"binary stuff")

    mod = load_create_draft()
    result = mod.encode_attachment(f)

    assert result["filename"] == "data.unknownextfoo"
    assert result["mime_type"] == "application/octet-stream"
    assert len(result["content_b64"]) > 0


# ---------------------------------------------------------------------------
# 3. validate_inputs : fichier inexistant -> SystemExit
# ---------------------------------------------------------------------------
def test_validation_missing_file_raises(tmp_path):
    missing = tmp_path / "nonexistent.pdf"

    mod = load_create_draft()
    with pytest.raises(SystemExit) as exc_info:
        mod.validate_inputs(
            to=["dest@example.com"],
            subject="Test",
            attach_paths=[missing],
        )
    assert exc_info.value.code  # message non vide


# ---------------------------------------------------------------------------
# 4. validate_inputs : fichier trop lourd -> SystemExit avec info taille
# ---------------------------------------------------------------------------
def test_validation_oversized_raises(tmp_path):
    big = tmp_path / "huge.pdf"
    # Ecrire 2 MiB + 1 octet -> depasse MAX_TOTAL_RAW_BYTES
    big.write_bytes(b"x" * (2 * 1024 * 1024 + 1))

    mod = load_create_draft()
    with pytest.raises(SystemExit) as exc_info:
        mod.validate_inputs(
            to=["dest@example.com"],
            subject="Test",
            attach_paths=[big],
        )
    msg = str(exc_info.value.code)
    assert "MiB" in msg  # le message doit mentionner la taille


# ---------------------------------------------------------------------------
# 5. main() --dry-run : JSON valide sur stdout, urlopen non appele
# ---------------------------------------------------------------------------
def test_dry_run_no_network(tmp_path, monkeypatch, capsys):
    # Creer un petit PDF temporaire
    pdf = tmp_path / "test.pdf"
    pdf.write_bytes(b"%PDF-1.4 test")

    # Patcher sys.argv
    monkeypatch.setattr(
        "sys.argv",
        [
            "create_draft.py",
            "--dry-run",
            "--to", "dest@example.com",
            "--subject", "Test dry run",
            "--body", "Hello world",
            "--attach", str(pdf),
        ],
    )

    # Patcher APPS_SCRIPT_DRAFT_URL pour que l'URL soit "definie"
    monkeypatch.setenv("APPS_SCRIPT_DRAFT_URL", "https://fake.example.com/exec")

    # Patcher urlopen pour verifier qu'il n'est pas appele
    with mock.patch("urllib.request.urlopen") as mock_urlopen:
        mod = load_create_draft()
        mod.main()

        mock_urlopen.assert_not_called()

    captured = capsys.readouterr()
    output = json.loads(captured.out)

    # Verifier les cles attendues
    assert "to" in output
    assert "subject" in output
    assert "subject_len" in output
    assert "body_len" in output
    assert "attachments" in output
    assert "total_raw_bytes" in output
    assert "url" in output

    # L'URL ne doit pas etre leakee
    assert output["url"] in ("<set>", "<not set>")

    # Verifier la structure des pieces jointes
    assert len(output["attachments"]) == 1
    att = output["attachments"][0]
    assert "filename" in att
    assert "raw_bytes" in att
    assert "b64_bytes_est" in att
    assert "mime_type" in att
