#!/usr/bin/env python3
"""Faits candidat non présents dans profil_linkedin.md (préférences de candidature).
Vérité terrain pour répondre aux questions de présélection factuelles.
JAMAIS d'invention : si un fait manque, on lève MissingFactError."""
import json
from pathlib import Path

DEFAULT_PATH = "candidature_prefs.json"

class MissingFactError(Exception):
    """Levée quand un fait requis est absent du fichier de préférences."""

def _load(path: str) -> dict:
    p = Path(path)
    if not p.exists():
        raise MissingFactError(
            f"Fichier de préférences introuvable : {path}. "
            f"Copier candidature_prefs.example.json et le remplir.")
    return json.loads(p.read_text(encoding="utf-8"))

def get_fact(key: str, path: str = DEFAULT_PATH):
    data = _load(path)
    if key not in data or data[key] in (None, ""):
        raise MissingFactError(
            f"Fait requis absent du fichier de préférences : '{key}'. "
            f"L'ajouter à {path} ; ne jamais inventer une valeur.")
    return data[key]
