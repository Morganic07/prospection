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

Options avancees :
  --dry-run              Valide tout, n'envoie PAS le POST, affiche un resume JSON.
  --save-to-candidature  URL de l'offre dans candidatures.json pour stocker le draft_id.
"""
import argparse, base64, json, mimetypes, os, sys
from pathlib import Path
from urllib import request as urlrequest, error as urlerror

ROOT = Path(__file__).parent.parent

# Pas la limite Gmail (25 MiB), mais un garde-fou pour detecter qu'on a passe
# un mauvais fichier (dataset, screenshot massif) au lieu d'un PDF.
MAX_TOTAL_RAW_BYTES = 2 * 1024 * 1024  # 2 MiB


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
        # Le .env du projet est la source de verite : il PRIME sur l'environnement
        # shell (sinon une variable obsolete exportee dans ~/.profile masque le .env).
        os.environ[k.strip()] = v.strip().strip('"').strip("'")


def encode_attachment(path: Path) -> dict:
    """Encode un fichier en base64 avec detection MIME automatique."""
    mime_type, _ = mimetypes.guess_type(str(path))
    if not mime_type:
        mime_type = "application/octet-stream"
    return {
        "filename": path.name,
        "content_b64": base64.b64encode(path.read_bytes()).decode("ascii"),
        "mime_type": mime_type,
    }


def validate_inputs(to: list, subject: str, attach_paths: list):
    """Valide les entrees avant l'appel HTTP. Leve SystemExit si invalide."""
    if not to or not any(t.strip() for t in to):
        sys.exit("ERREUR : --to ne peut pas etre vide")
    if not subject or not subject.strip():
        sys.exit("ERREUR : --subject ne peut pas etre vide")

    total_bytes = 0
    for p in attach_paths:
        p = Path(p)
        if not p.exists():
            sys.exit(f"ERREUR : piece jointe introuvable : {p}")
        if not p.is_file():
            sys.exit(f"ERREUR : le chemin n'est pas un fichier : {p}")
        try:
            size = p.stat().st_size
        except OSError as e:
            sys.exit(f"ERREUR : impossible de lire {p} : {e}")
        if size == 0:
            sys.exit(f"ERREUR : piece jointe vide (0 octet) : {p}")
        total_bytes += size

    if total_bytes > MAX_TOTAL_RAW_BYTES:
        total_mib = total_bytes / (1024 * 1024)
        sys.exit(
            f"ERREUR : taille totale des pieces jointes {total_mib:.2f} MiB > 2 MiB. "
            f"Verifier que vous n'avez pas passe un mauvais fichier (dataset, screenshot)."
        )


def build_payload(to, subject, body, attachments, cc=None, bcc=None, html_body=None, secret=None):
    """Construit le dict JSON a envoyer a l'Apps Script."""
    payload = {
        "to": to,
        "subject": subject,
        "body": body,
        "attachments": attachments,
    }
    if secret:
        payload["secret"] = secret
    if cc:
        payload["cc"] = cc
    if bcc:
        payload["bcc"] = bcc
    if html_body:
        payload["html_body"] = html_body
    return payload


def _convert_to_html(body_text: str) -> str | None:
    """Convertit du Markdown en HTML. Retourne None si echec."""
    try:
        import markdown
        return markdown.markdown(body_text)
    except ImportError:
        print("WARNING : module 'markdown' non disponible, body envoye en texte brut.", file=sys.stderr)
        return None
    except Exception as e:
        print(f"WARNING : conversion Markdown -> HTML echouee ({e}), body envoye en texte brut.", file=sys.stderr)
        return None


def main():
    load_env()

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
    parser.add_argument("--dry-run", action="store_true",
                        help="Valide tout sans envoyer le POST, affiche un resume JSON")
    parser.add_argument("--save-to-candidature", metavar="URL",
                        help="URL de l'offre dans candidatures.json pour stocker le draft_id apres creation")
    args = parser.parse_args()

    # --- Lecture du body ---
    body = args.body
    if args.body_file:
        body = Path(args.body_file).read_text(encoding="utf-8")

    # --- Validation locale (avant tout appel reseau) ---
    attach_paths = [Path(p) for p in args.attach]
    validate_inputs(to=args.to, subject=args.subject, attach_paths=attach_paths)

    # --- Encodage des pieces jointes ---
    attachments = [encode_attachment(p) for p in attach_paths]

    # --- Conversion HTML du body ---
    html_body = None
    if body:
        html_body = _convert_to_html(body)

    # --- Mode dry-run ---
    if args.dry_run:
        url = os.environ.get("APPS_SCRIPT_DRAFT_URL")
        total_raw = sum(p.stat().st_size for p in attach_paths) if attach_paths else 0
        summary = {
            "to": args.to,
            "subject": args.subject,
            "subject_len": len(args.subject),
            "body_len": len(body),
            "attachments": [
                {
                    "filename": p.name,
                    "raw_bytes": p.stat().st_size,
                    "b64_bytes_est": ((p.stat().st_size + 2) // 3) * 4,
                    "mime_type": (mimetypes.guess_type(str(p))[0] or "application/octet-stream"),
                }
                for p in attach_paths
            ],
            "total_raw_bytes": total_raw,
            "url": "<set>" if url else "<not set>",
        }
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return

    # --- Verification URL + secret ---
    url = os.environ.get("APPS_SCRIPT_DRAFT_URL")
    if not url:
        sys.exit(
            "ERREUR : APPS_SCRIPT_DRAFT_URL non defini. "
            "Deployer apps_script/CreateDraft.gs et mettre l'URL dans .env."
        )
    secret = os.environ.get("APPS_SCRIPT_SECRET")
    if not secret:
        sys.exit(
            "ERREUR : APPS_SCRIPT_SECRET non defini. "
            "Le secret doit etre identique dans Script Properties (Apps Script) et dans .env."
        )

    # --- Construction du payload ---
    payload = build_payload(
        to=args.to,
        subject=args.subject,
        body=body,
        attachments=attachments,
        cc=",".join(args.cc) or None,
        bcc=",".join(args.bcc) or None,
        html_body=html_body,
        secret=secret,
    )

    data = json.dumps(payload).encode("utf-8")
    req = urlrequest.Request(url, data=data, method="POST",
                             headers={"Content-Type": "application/json"})

    # Apps Script renvoie une 302 vers script.googleusercontent.com/.../echo.
    # urlopen suit mal cette redirection (il re-POSTe sur l'URL echo -> 401
    # "Page introuvable"). On la gere a la main, comme un navigateur :
    # POST sans suivi -> recuperation du Location -> GET sur cette URL.
    class _NoRedirect(urlrequest.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None

    _opener = urlrequest.build_opener(_NoRedirect)

    # --- Appel HTTP avec gestion d'erreurs precise ---
    try:
        try:
            with _opener.open(req, timeout=60) as resp:
                raw = resp.read().decode("utf-8")
        except urlerror.HTTPError as e:
            loc = e.headers.get("Location") if e.headers else None
            if e.code in (301, 302, 303, 307, 308) and loc:
                follow = urlrequest.Request(loc, method="GET")
                with urlrequest.urlopen(follow, timeout=60) as resp2:
                    raw = resp2.read().decode("utf-8")
            else:
                raise
    except urlerror.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        sys.exit(
            f"ERREUR HTTP {e.code} de l'Apps Script. "
            f"Si 401/403 : Apps Script non deploye ou acces revoqué. "
            f"Reponse : {err_body}"
        )
    except urlerror.URLError as e:
        sys.exit(
            f"ERREUR reseau lors de l'appel a l'Apps Script. "
            f"Verifier la connexion et APPS_SCRIPT_DRAFT_URL. "
            f"Detail : {e}"
        )
    except TimeoutError:
        sys.exit("ERREUR : timeout (60s) lors de l'appel a l'Apps Script.")

    # --- Parsing de la reponse ---
    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        sys.exit(f"ERREUR : reponse non-JSON de l'Apps Script :\n{raw}")

    if not result.get("ok"):
        sys.exit(f"ERREUR : Apps Script a renvoye une erreur : {result}")

    # --- Stockage du draft_id dans candidatures.json ---
    if args.save_to_candidature and result.get("draft_id"):
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location(
                "manage_candidatures",
                Path(__file__).parent / "manage_candidatures.py",
            )
            mc = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mc)
            mc.set_draft_id(args.save_to_candidature, result["draft_id"])
        except ValueError as e:
            print(f"WARNING : impossible de sauvegarder le draft_id ({e})", file=sys.stderr)
        except Exception as e:
            print(f"WARNING : erreur lors de la sauvegarde du draft_id ({e})", file=sys.stderr)

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
