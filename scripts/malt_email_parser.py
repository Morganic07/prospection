#!/usr/bin/env python3
"""Parse les emails de notification Malt depuis Gmail via Apps Script.

Lit les emails de malt.com / malt.fr des N derniers jours, extrait les
informations de mission (titre, lien, employeur, TJM, lieu), dédoublonne
contre candidatures.json, et émet des lignes JSON sur stdout.

Prérequis :
  - Apps Script FetchMaltEmails.gs déployé (cf. apps_script/FetchMaltEmails.gs)
  - .env contient APPS_SCRIPT_MALT_URL et APPS_SCRIPT_MALT_SECRET

Usage :
  python3 scripts/malt_email_parser.py
  python3 scripts/malt_email_parser.py --days 7
  python3 scripts/malt_email_parser.py --dry-run
  python3 scripts/malt_email_parser.py --days 60 --max-results 100
"""
import argparse
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib import error as urlerror
from urllib import request as urlrequest

ROOT = Path(__file__).parent.parent
CANDIDATURES_PATH = ROOT / "candidatures.json"

# ---------------------------------------------------------------------------
# Patterns de parsing des emails Malt
# ---------------------------------------------------------------------------

# Lien vers une mission Malt (page offre ou profil entreprise avec mission)
# Exemples observés :
#   https://www.malt.fr/profile/...
#   https://app.malt.com/mission/...
#   https://www.malt.fr/mission/...
#   https://www.malt.com/c/... (côté client)
MALT_MISSION_URL_PATTERNS = [
    re.compile(r'https?://(?:www\.)?malt\.(?:fr|com)/(?:mission|project|c)/[^\s"\'<>]+'),
    re.compile(r'https?://app\.malt\.(?:fr|com)/[^\s"\'<>]+mission[^\s"\'<>]*'),
]

# TJM : "350 €/j", "400€/jour", "500 €", "TJM : 450 €"
TJM_PATTERN = re.compile(
    r'(?:TJM|tarif[^\d]{0,10})?'
    r'(\d[\d\s]*(?:[.,]\d+)?)\s*€(?:/(?:j(?:our)?|day))?',
    re.IGNORECASE,
)

# Lieu : "Paris (75)", "Lyon", "Télétravail", "Remote", "Île-de-France"
LIEU_PATTERNS = [
    # Ligne commençant par "Lieu :" ou "Localisation :"
    re.compile(r'(?:lieu|localisation|location)\s*:\s*([^\n\r,]{3,60})', re.IGNORECASE),
    # Mention de télétravail
    re.compile(r'(t[eé]l[eé]travail(?:\s+(?:total|partiel|possible))?)', re.IGNORECASE),
    re.compile(r'(remote(?:\s+(?:full|partiel))?)', re.IGNORECASE),
    # Ville française commune (Paris, Lyon, Bordeaux, etc.)
    re.compile(
        r'\b(Paris|Lyon|Marseille|Toulouse|Bordeaux|Nantes|Strasbourg|Lille|'
        r'Nice|Montpellier|Rennes|Grenoble|Rouen|Toulon|Nancy|Metz|Reims|'
        r'Aix-en-Provence|Dijon|Angers|Saint-[A-Z][a-z]+|Île-de-France|IDF|'
        r'[A-Z][a-z]+\s*\(\d{2}\))\b',
        re.IGNORECASE,
    ),
]

# Employeur/client : "Client :", "Entreprise :", "Société :"
EMPLOYEUR_PATTERNS = [
    re.compile(r'(?:client|entreprise|soci[eé]t[eé]|company)\s*:\s*([^\n\r,]{2,80})', re.IGNORECASE),
]

# Durée de mission (utile mais pas dans le contrat de sortie — extrait pour debug)
DUREE_PATTERN = re.compile(
    r'(\d+)\s*(?:mois|semaines?|jours?|months?|weeks?)',
    re.IGNORECASE,
)

# Sujets d'emails qui indiquent une notification de mission (pas une newsletter)
MISSION_SUBJECT_PATTERNS = [
    re.compile(r'nouvelle?\s+mission', re.IGNORECASE),
    re.compile(r'projet\s+(?:correspondant|pour\s+vous)', re.IGNORECASE),
    re.compile(r'opportunit[eé]', re.IGNORECASE),
    re.compile(r'a\s+fait\s+appel\s+[àa]\s+vous', re.IGNORECASE),
    re.compile(r'vous\s+a\s+contact[eé]', re.IGNORECASE),
    re.compile(r'nouvelle?\s+proposition', re.IGNORECASE),
    re.compile(r'mission\s+(?:disponible|en\s+cours)', re.IGNORECASE),
    re.compile(r'mission\s+:', re.IGNORECASE),
    re.compile(r'\[malt\]', re.IGNORECASE),
]

# Domaines IA/tech pour enrichir le champ "domaine"
DOMAINE_KEYWORDS = [
    ("IA / LLM", re.compile(r'\b(?:LLM|GPT|RAG|chatbot|agent\s+IA|language\s+model|grand\s+mod[eè]le)\b', re.IGNORECASE)),
    ("IA / ML", re.compile(r'\b(?:machine\s+learning|deep\s+learning|neural|NLP|TAL|NLU|computer\s+vision|ML\b)', re.IGNORECASE)),
    ("Data Engineering", re.compile(r'\b(?:data\s+engineer|pipeline\s+de\s+donn[eé]es|ETL|Spark|dbt|Airflow|Kafka)\b', re.IGNORECASE)),
    ("Data Science", re.compile(r'\b(?:data\s+scien|datascien|analyse\s+de\s+donn[eé]es|analytique)\b', re.IGNORECASE)),
    ("Cloud / DevOps", re.compile(r'\b(?:AWS|Azure|GCP|Kubernetes|Docker|CI/CD|DevOps|MLOps|plateforme\s+cloud)\b', re.IGNORECASE)),
    ("Transformation digitale", re.compile(r'\b(?:transformation\s+(?:digitale|num[eé]rique)|innovation|strat[eé]gie\s+IA)\b', re.IGNORECASE)),
]


# ---------------------------------------------------------------------------
# Utilitaires HTML
# ---------------------------------------------------------------------------

class _TextExtractor(HTMLParser):
    """Extrait le texte brut d'un fragment HTML."""

    def __init__(self):
        super().__init__()
        self._parts = []
        self._skip_tags = {"script", "style", "head"}
        self._current_skip = 0

    def handle_starttag(self, tag, attrs):
        if tag.lower() in self._skip_tags:
            self._current_skip += 1

    def handle_endtag(self, tag):
        if tag.lower() in self._skip_tags and self._current_skip > 0:
            self._current_skip -= 1
        if tag.lower() in {"p", "br", "div", "tr", "li", "h1", "h2", "h3", "h4"}:
            self._parts.append("\n")

    def handle_data(self, data):
        if self._current_skip == 0:
            self._parts.append(data)

    def get_text(self) -> str:
        return re.sub(r'\n{3,}', '\n\n', "".join(self._parts)).strip()


def html_to_text(html: str) -> str:
    """Convertit du HTML en texte brut."""
    extractor = _TextExtractor()
    try:
        extractor.feed(html)
        return extractor.get_text()
    except Exception:
        # Fallback : strip des balises par regex
        return re.sub(r'<[^>]+>', ' ', html)


# ---------------------------------------------------------------------------
# Fonctions de parsing
# ---------------------------------------------------------------------------

def _find_malt_url(text: str) -> str | None:
    """Extrait le premier lien vers une mission Malt dans le texte."""
    for pattern in MALT_MISSION_URL_PATTERNS:
        m = pattern.search(text)
        if m:
            return m.group(0).rstrip('.,;)')
    return None


def _find_title(subject: str, body_text: str) -> str:
    """Extrait le titre de la mission depuis le sujet ou le corps de l'email."""
    # Priorité 1 : lignes marquées "Mission :", "Projet :", "Titre :"
    for label in ("mission", "projet", "titre", "title"):
        m = re.search(
            rf'(?:{label})\s*:?\s*([^\n\r]{{5,120}})',
            body_text,
            re.IGNORECASE,
        )
        if m:
            return m.group(1).strip().strip('"').strip("'")

    # Priorité 2 : nettoyage du sujet de l'email
    cleaned = re.sub(r'^\s*(?:re|fwd?)\s*:\s*', '', subject, flags=re.IGNORECASE)
    # Retirer les préfixes Malt courants
    cleaned = re.sub(r'^\s*\[Malt\]\s*', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'^(?:nouvelle?\s+)?mission\s*:\s*', '', cleaned, flags=re.IGNORECASE)
    return cleaned.strip() or subject.strip()


def _find_employeur(body_text: str) -> str | None:
    """Extrait le nom du client/employeur depuis le corps de l'email."""
    for pattern in EMPLOYEUR_PATTERNS:
        m = pattern.search(body_text)
        if m:
            return m.group(1).strip().strip('"')
    return None


def _find_lieu(body_text: str) -> str:
    """Extrait le lieu depuis le corps de l'email."""
    for pattern in LIEU_PATTERNS:
        m = pattern.search(body_text)
        if m:
            lieu = m.group(1).strip()
            if len(lieu) >= 3:
                return lieu
    return "France"


def _find_tjm(body_text: str) -> str | None:
    """Extrait le TJM si mentionné."""
    m = TJM_PATTERN.search(body_text)
    if m:
        return m.group(0).strip()
    return None


def _find_domaine(body_text: str) -> str:
    """Détermine le domaine métier à partir des mots-clés du corps."""
    for domaine, pattern in DOMAINE_KEYWORDS:
        if pattern.search(body_text):
            return domaine
    return "Tech / IA"


def _is_mission_email(subject: str, body_text: str) -> bool:
    """Filtre les newsletters Malt — retourne True si l'email concerne une mission."""
    full = subject + "\n" + body_text
    return any(p.search(full) for p in MISSION_SUBJECT_PATTERNS)


def parse_email(email: dict) -> dict | None:
    """Parse un email Malt brut en dict candidature.

    Retourne None si l'email n'est pas une notification de mission.
    """
    subject = email.get("subject", "")
    body_html = email.get("body_html", "")
    body_text = email.get("body_text", "") or html_to_text(body_html)

    # Nettoyage du texte
    body_text = re.sub(r'[ \t]+', ' ', body_text)

    # Filtre newsletters
    if not _is_mission_email(subject, body_text):
        return None

    # Extraction de l'URL de mission
    full_text = body_html + "\n" + body_text
    url = _find_malt_url(full_text)
    if not url:
        # Pas de lien mission trouvé → email incomplet, mais on garde avec URL générique
        url = f"https://www.malt.fr/activity?email_id={email.get('id', 'unknown')}"

    result = {
        "url": url,
        "titre": _find_title(subject, body_text),
        "employeur": _find_employeur(body_text) or "",
        "domaine": _find_domaine(body_text),
        "lieu": _find_lieu(body_text),
        "source": "malt",
        "secteur": "prive",
    }

    # Champs optionnels enrichis (hors contrat minimal mais utiles pour le scoring)
    tjm = _find_tjm(body_text)
    if tjm:
        result["tjm"] = tjm

    date_email = email.get("date", "")
    if date_email:
        result["date_trouvee"] = date_email[:10]  # ISO date only

    return result


# ---------------------------------------------------------------------------
# Dédoublonnage
# ---------------------------------------------------------------------------

def load_existing_urls() -> set:
    """Charge les URLs déjà présentes dans candidatures.json."""
    if not CANDIDATURES_PATH.exists():
        return set()
    try:
        data = json.loads(CANDIDATURES_PATH.read_text(encoding="utf-8"))
        return {o["url"] for o in data if "url" in o}
    except (json.JSONDecodeError, OSError) as exc:
        print(f"WARNING : impossible de lire candidatures.json ({exc})", file=sys.stderr)
        return set()


# ---------------------------------------------------------------------------
# Appel Apps Script
# ---------------------------------------------------------------------------

def load_env():
    """Charge .env (format KEY=VALUE) si présent."""
    env_path = ROOT / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, _, v = line.partition("=")
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def fetch_malt_emails(days: int, max_results: int) -> list[dict]:
    """Appelle le Apps Script FetchMaltEmails et retourne la liste d'emails bruts."""
    url = os.environ.get("APPS_SCRIPT_MALT_URL")
    secret = os.environ.get("APPS_SCRIPT_MALT_SECRET")

    if not url or not secret:
        sys.exit(
            "ERREUR : APPS_SCRIPT_MALT_URL ou APPS_SCRIPT_MALT_SECRET non défini(s).\n"
            "  1. Déployer apps_script/FetchMaltEmails.gs comme Web app Apps Script\n"
            "  2. Ajouter dans .env :\n"
            "       APPS_SCRIPT_MALT_URL=https://script.google.com/macros/s/.../exec\n"
            "       APPS_SCRIPT_MALT_SECRET=<même valeur que SECRET dans Script Properties>"
        )

    payload = json.dumps({"secret": secret, "days": days, "max_results": max_results}).encode("utf-8")
    req = urlrequest.Request(
        url,
        data=payload,
        method="POST",
        headers={"Content-Type": "application/json"},
    )

    try:
        with urlrequest.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
    except urlerror.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")
        sys.exit(
            f"ERREUR HTTP {exc.code} de l'Apps Script Malt.\n"
            f"Réponse : {err_body}"
        )
    except urlerror.URLError as exc:
        sys.exit(
            f"ERREUR réseau lors de l'appel à l'Apps Script Malt.\n"
            f"Détail : {exc}"
        )
    except TimeoutError:
        sys.exit("ERREUR : timeout (60s) lors de l'appel à l'Apps Script Malt.")

    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        sys.exit(f"ERREUR : réponse non-JSON de l'Apps Script Malt :\n{raw}")

    if not result.get("ok"):
        sys.exit(f"ERREUR : Apps Script Malt a renvoyé une erreur : {result}")

    return result.get("emails", [])


# ---------------------------------------------------------------------------
# Programme principal
# ---------------------------------------------------------------------------

def main():
    load_env()

    parser = argparse.ArgumentParser(
        description="Parse les emails de notification Malt et émet des lignes JSON."
    )
    parser.add_argument(
        "--days",
        type=int,
        default=30,
        metavar="N",
        help="Fenêtre temporelle en jours (défaut : 30)",
    )
    parser.add_argument(
        "--max-results",
        type=int,
        default=50,
        metavar="N",
        help="Nombre maximum d'emails à récupérer (défaut : 50)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Affiche les résultats sans modifier candidatures.json",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Inclut les emails déjà présents dans candidatures.json (désactive le dédoublonnage)",
    )
    args = parser.parse_args()

    # Récupération des emails via Apps Script
    print(
        f"INFO : récupération des emails Malt des {args.days} derniers jours...",
        file=sys.stderr,
    )
    emails = fetch_malt_emails(days=args.days, max_results=args.max_results)

    if not emails:
        print(
            "INFO : aucun email Malt trouvé pour la période demandée.",
            file=sys.stderr,
        )
        sys.exit(0)

    print(f"INFO : {len(emails)} email(s) Malt récupéré(s).", file=sys.stderr)

    # Dédoublonnage
    existing_urls = set() if args.all else load_existing_urls()

    # Parsing
    parsed_count = 0
    new_count = 0
    skipped_newsletter = 0
    skipped_duplicate = 0

    for email in emails:
        offre = parse_email(email)

        if offre is None:
            skipped_newsletter += 1
            continue

        parsed_count += 1

        if offre["url"] in existing_urls:
            skipped_duplicate += 1
            print(
                f"INFO : doublon ignoré — {offre['url']}",
                file=sys.stderr,
            )
            continue

        new_count += 1
        existing_urls.add(offre["url"])  # évite les doublons intra-session
        print(json.dumps(offre, ensure_ascii=False))

    # Rapport
    print(
        f"INFO : {parsed_count} mission(s) détectée(s), "
        f"{new_count} nouvelle(s), "
        f"{skipped_duplicate} doublon(s), "
        f"{skipped_newsletter} newsletter(s) ignorée(s).",
        file=sys.stderr,
    )

    if new_count == 0 and not args.dry_run:
        print(
            "INFO : aucune nouvelle mission Malt à ajouter.",
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()
