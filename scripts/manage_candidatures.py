#!/usr/bin/env python3
"""CRUD pour candidatures.json. Utilisé par les skills tracker-candidatures et generate-candidature."""
import json, sys, argparse
from datetime import date
from pathlib import Path

CANDIDATURES_PATH = None  # Can be overridden for testing

def _get_path():
    """Get the candidatures.json path, calculating if not set."""
    global CANDIDATURES_PATH
    if CANDIDATURES_PATH is None:
        CANDIDATURES_PATH = str(Path(__file__).parent.parent / "candidatures.json")
    return CANDIDATURES_PATH

def _load() -> list:
    p = Path(_get_path())
    if not p.exists():
        return []
    return json.loads(p.read_text(encoding="utf-8"))

def _save(data: list):
    Path(_get_path()).write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )

def add_offre(offre: dict) -> bool:
    """Ajoute une offre. Retourne False si l'URL existe déjà (doublon ignoré)."""
    data = _load()
    if any(o["url"] == offre["url"] for o in data):
        return False
    offre.setdefault("source", "csp")
    offre.setdefault("secteur", "public")
    data.append(offre)
    _save(data)
    return True

def update_statut(url: str, statut: str):
    """Met à jour le statut. Ajoute date_postulation si statut='postulé'."""
    data = _load()
    for o in data:
        if o["url"] == url:
            o["statut"] = statut
            if statut == "postulé":
                o["date_postulation"] = str(date.today())
            _save(data)
            return
    raise ValueError(f"URL non trouvée : {url}")

def list_offres(statut: str = None, source: str = None, secteur: str = None) -> list:
    """Liste toutes les offres, filtrées par statut/source/secteur si fournis."""
    data = _load()
    if statut:
        data = [o for o in data if o["statut"] == statut]
    if source:
        data = [o for o in data if o.get("source", "csp") == source]
    if secteur:
        data = [o for o in data if o.get("secteur", "public") == secteur]
    return sorted(data, key=lambda o: o.get("score_agent", o.get("score", 0)), reverse=True)

def remove_offre(url: str):
    data = _load()
    data = [o for o in data if o["url"] != url]
    _save(data)

def get_stats() -> dict:
    data = _load()
    stats = {}
    for o in data:
        stats[o["statut"]] = stats.get(o["statut"], 0) + 1
    return stats

def set_draft_id(url: str, draft_id: str):
    """Stocke gmail_draft_id pour l'offre identifiee par url. Leve ValueError si non trouvee."""
    data = _load()
    for o in data:
        if o["url"] == url:
            o["gmail_draft_id"] = draft_id
            _save(data)
            return
    raise ValueError(f"URL non trouvée : {url}")

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("add").add_argument("offre_json")

    p_status = sub.add_parser("update-status")
    p_status.add_argument("url")
    p_status.add_argument("statut")

    p_list = sub.add_parser("list")
    p_list.add_argument("--statut", default=None)
    p_list.add_argument("--source", default=None)
    p_list.add_argument("--secteur", default=None)

    sub.add_parser("stats")

    args = parser.parse_args()

    if args.cmd == "add":
        offre = json.loads(args.offre_json)
        ok = add_offre(offre)
        print("added" if ok else "duplicate_ignored")
    elif args.cmd == "update-status":
        update_statut(args.url, args.statut)
        print("updated")
    elif args.cmd == "list":
        for o in list_offres(args.statut, args.source, args.secteur):
            print(json.dumps(o, ensure_ascii=False))
    elif args.cmd == "stats":
        print(json.dumps(get_stats(), ensure_ascii=False))

if __name__ == "__main__":
    main()
