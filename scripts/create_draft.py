#!/usr/bin/env python3
"""Cree un draft Gmail via l'Apps Script webapp (cf. apps_script/CreateDraft.gs).

Usage:
  python3 scripts/create_draft.py \
    --to "destinataire@exemple.fr" \
    --subject "Candidature - ..." \
    --body-file lettres/2026-05-13-xxx.md \
    --attach lettres/2026-05-13-xxx.pdf \
    --attach lettres/2026-05-13-xxx-cv.pdf

L'URL du webapp doit etre dans la variable d'env APPS_SCRIPT_DRAFT_URL
ou dans le fichier .env a la racine du projet.
"""
import argparse, base64, json, os, sys
from pathlib import Path
from urllib import request as urlrequest, error as urlerror

ROOT = Path(__file__).parent.parent

def load_env():
    """Charge .env (format KEY=VALUE) si present."""
    env_path = ROOT / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, _, v = line.partition("=")
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

def encode_attachment(path: Path) -> dict:
    return {
        "filename": path.name,
        "content_b64": base64.b64encode(path.read_bytes()).decode("ascii"),
        "mime_type": "application/pdf" if path.suffix.lower() == ".pdf" else "application/octet-stream",
    }

def main():
    load_env()
    url = os.environ.get("APPS_SCRIPT_DRAFT_URL")
    if not url:
        sys.exit("ERREUR : APPS_SCRIPT_DRAFT_URL non defini. "
                 "Deployer apps_script/CreateDraft.gs et mettre l'URL dans .env")

    parser = argparse.ArgumentParser()
    parser.add_argument("--to", required=True, action="append",
                        help="Adresse(s) destinataire (peut etre repete)")
    parser.add_argument("--subject", required=True)
    parser.add_argument("--body", default="", help="Corps texte direct")
    parser.add_argument("--body-file", help="Lire le corps depuis un fichier (.md, .txt)")
    parser.add_argument("--attach", action="append", default=[],
                        help="Chemin d'une piece jointe (peut etre repete)")
    parser.add_argument("--cc", action="append", default=[])
    parser.add_argument("--bcc", action="append", default=[])
    args = parser.parse_args()

    body = args.body
    if args.body_file:
        body = Path(args.body_file).read_text(encoding="utf-8")

    attachments = [encode_attachment(Path(p)) for p in args.attach]

    payload = {
        "to": args.to,
        "subject": args.subject,
        "body": body,
        "attachments": attachments,
    }
    if args.cc:
        payload["cc"] = args.cc
    if args.bcc:
        payload["bcc"] = args.bcc

    data = json.dumps(payload).encode("utf-8")
    req = urlrequest.Request(url, data=data, method="POST",
                              headers={"Content-Type": "application/json"})

    try:
        with urlrequest.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
    except urlerror.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        sys.exit(f"HTTP {e.code} : {body}")
    except urlerror.URLError as e:
        sys.exit(f"Erreur reseau : {e}")

    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        sys.exit(f"Reponse non-JSON de l'Apps Script :\n{raw}")

    if not result.get("ok"):
        sys.exit(f"Apps Script a renvoye une erreur : {result}")

    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
