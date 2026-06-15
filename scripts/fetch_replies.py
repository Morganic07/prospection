#!/usr/bin/env python3
"""Lit les réponses aux candidatures depuis Gmail via l'Apps Script webapp.

Usage :
  python3 scripts/fetch_replies.py
  python3 scripts/fetch_replies.py --days 60 --max-results 50
  python3 scripts/fetch_replies.py --json           # sortie JSON brute

L'URL du webapp doit être dans la variable d'env APPS_SCRIPT_REPLIES_URL
ou dans le fichier .env à la racine du projet.
"""
import argparse, json, os, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib import request as urlrequest, error as urlerror

ROOT = Path(__file__).parent.parent


def load_env():
    env_path = ROOT / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, _, v = line.partition("=")
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def load_candidatures() -> list[dict]:
    path = ROOT / "candidatures.json"
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def extract_employer_domains(candidatures: list[dict]) -> list[str]:
    """Extrait les domaines depuis les emails des candidatures postulées."""
    domains: set[str] = set()
    for c in candidatures:
        if c.get("statut") not in ("postulé", "entretien"):
            continue
        email = c.get("email") or ""
        if "@" in email:
            domain = email.split("@", 1)[1].strip()
            if domain:
                domains.add(domain)
    return sorted(domains)


def correlate(email: dict, candidatures: list[dict]) -> dict | None:
    """Tente de trouver la candidature correspondant à cet email."""
    sender = email.get("sender", "").lower()
    subject = email.get("subject", "").lower()

    for c in candidatures:
        # Rapprochement par domaine email
        c_email = (c.get("email") or "").lower()
        if "@" in c_email:
            domain = c_email.split("@", 1)[1]
            if domain in sender:
                return c

        # Rapprochement par employeur dans le sujet
        employeur = (c.get("employeur") or "").lower()
        titre = (c.get("titre") or "").lower()
        if employeur and len(employeur) > 4 and employeur in subject:
            return c
        if titre and len(titre) > 6 and titre[:20] in subject:
            return c

    return None


def format_date(iso: str) -> str:
    try:
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        return dt.astimezone().strftime("%Y-%m-%d %H:%M")
    except Exception:
        return iso[:16]


def print_human(emails: list[dict], candidatures: list[dict]):
    if not emails:
        print("Aucune réponse trouvée.")
        return

    print(f"\n{'─'*70}")
    print(f"  {len(emails)} réponse(s) reçue(s)")
    print(f"{'─'*70}\n")

    for em in emails:
        cand = correlate(em, candidatures)
        unread = " [NON LU]" if em.get("is_unread") else ""
        matched = em.get("matched_domain") or ""
        matched_str = f"  (domaine : {matched})" if matched else ""

        print(f"De      : {em['sender']}{matched_str}")
        print(f"Sujet   : {em['subject']}{unread}")
        print(f"Date    : {format_date(em['date'])}")
        if cand:
            print(f"Candid. : {cand.get('titre', '?')} — {cand.get('employeur', '?')} [{cand.get('statut', '?')}]")
        print(f"Extrait : {em['snippet'][:200].strip()}")
        print()


def main():
    load_env()

    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=int, default=90, help="Fenêtre de recherche en jours (défaut : 90)")
    parser.add_argument("--max-results", type=int, default=100)
    parser.add_argument("--json", action="store_true", dest="json_output", help="Sortie JSON brute")
    parser.add_argument("--no-correlate", action="store_true", help="Ne pas charger candidatures.json")
    args = parser.parse_args()

    url = os.environ.get("APPS_SCRIPT_REPLIES_URL")
    if not url:
        sys.exit(
            "ERREUR : APPS_SCRIPT_REPLIES_URL non défini.\n"
            "Déployer apps_script/FetchCandidatureReplies.gs et mettre l'URL dans .env."
        )
    secret = os.environ.get("APPS_SCRIPT_SECRET")
    if not secret:
        sys.exit("ERREUR : APPS_SCRIPT_SECRET non défini dans .env.")

    candidatures = [] if args.no_correlate else load_candidatures()
    employer_domains = extract_employer_domains(candidatures)

    payload = {
        "secret": secret,
        "days": args.days,
        "max_results": args.max_results,
        "employer_domains": employer_domains,
    }

    data = json.dumps(payload).encode("utf-8")
    req = urlrequest.Request(url, data=data, method="POST",
                             headers={"Content-Type": "application/json"})

    try:
        with urlrequest.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
    except urlerror.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        sys.exit(f"ERREUR HTTP {e.code} : {err_body}")
    except urlerror.URLError as e:
        sys.exit(f"ERREUR réseau : {e}")
    except TimeoutError:
        sys.exit("ERREUR : timeout (60s).")

    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        sys.exit(f"ERREUR : réponse non-JSON :\n{raw}")

    if not result.get("ok"):
        sys.exit(f"ERREUR Apps Script : {result}")

    if args.json_output:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    print_human(result.get("emails", []), candidatures)


if __name__ == "__main__":
    main()
