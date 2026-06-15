#!/usr/bin/env python3
"""
Scrape les offres de missions/CDI sur collective.work/jobs/fr et émet des
JSON lines compatibles avec le pipeline (scripts/score.py --secteur prive).

Stratégie : collective.work est une app Next.js qui intègre les données dans
<script id="__NEXT_DATA__"> lors du rendu SSR. Pas besoin d'interagir avec
le DOM — on charge la page via Playwright, on lit le JSON injecté.

Structure des données (vérifiée 2026-05-21) :
  __NEXT_DATA__.props.pageProps.dehydratedState.queries[0].state.data.results
    .projects[]
      - slug          → URL: https://www.collective.work/jobs/fr/{slug}
      - name          → titre du poste
      - company.name  → employeur/client
      - location.fullNameFrench → lieu
      - projectTypes[]          → catégories techniques (domaine partiel)
      - projectTypeSuggestions[] → mots-clés domaine IA générés
    .pagination.from  → offset courant (page N → from = (N-1)*30)
    .pagination.total → nombre total d'offres

URL de listing : https://www.collective.work/jobs/fr?page=N
  - page 1  → from=0
  - page N  → from=(N-1)*30
  - 30 résultats par page, ~164 pages (total ~4900 offres)

Usage :
  python3 scripts/collective_work_search.py [--pages N] [--seuil N] | python3 scripts/score.py --seuil 4 --secteur prive
"""

import json
import re
import sys
import time
import argparse


BASE_URL = "https://www.collective.work/jobs/fr"
JOB_BASE_URL = "https://www.collective.work/jobs/fr/"
CANDIDATURES_FILE = "candidatures.json"
RESULTS_PER_PAGE = 30


def load_known_urls(filepath: str) -> set:
    """Charge les URLs déjà connues depuis candidatures.json pour dédoublonner."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        return {entry["url"] for entry in data if "url" in entry}
    except (FileNotFoundError, json.JSONDecodeError):
        return set()


def extract_next_data(html: str) -> dict | None:
    """Extrait le JSON __NEXT_DATA__ injecté par Next.js dans le HTML."""
    match = re.search(
        r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>',
        html,
        re.DOTALL,
    )
    if not match:
        return None
    return json.loads(match.group(1))


def extract_projects_from_next_data(next_data: dict) -> list[dict]:
    """Navigue dans la structure Next.js pour extraire la liste des projets."""
    try:
        queries = next_data["props"]["pageProps"]["dehydratedState"]["queries"]
        # La première (et seule) query contient les résultats de recherche
        results = queries[0]["state"]["data"]["results"]
        return results.get("projects", [])
    except (KeyError, IndexError, TypeError):
        return []


def project_to_offre(project: dict) -> dict:
    """Convertit un projet collective.work en ligne JSON du pipeline."""
    slug = project.get("slug", "")
    url = JOB_BASE_URL + slug

    titre = (project.get("name") or "").strip()

    company = project.get("company") or {}
    employeur = (company.get("name") or "").strip()

    location = project.get("location") or {}
    lieu = (location.get("fullNameFrench") or "").strip()

    # domaine : concaténation projectTypes + projectTypeSuggestions
    # projectTypes sont des codes techniques (ex: "SAP_ERP", "MACHINE_LEARNING")
    # projectTypeSuggestions sont des tags libres générés par l'IA du site
    project_types = project.get("projectTypes") or []
    suggestions = project.get("projectTypeSuggestions") or []
    domaine_parts = [t.replace("_", " ").lower() for t in project_types] + [
        s.lower() for s in suggestions
    ]
    domaine = ", ".join(domaine_parts)

    return {
        "url": url,
        "titre": titre,
        "employeur": employeur,
        "domaine": domaine,
        "lieu": lieu,
        "source": "collective_work",
        "secteur": "prive",
    }


def scrape_page(page_number: int) -> list[dict]:
    """
    Charge une page de listing collective.work via urllib et retourne la liste de projets bruts.
    Le contenu SSR (__NEXT_DATA__) est dans le HTML initial — pas besoin de JS.
    """
    import urllib.request
    url = BASE_URL if page_number == 1 else f"{BASE_URL}?page={page_number}"
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "fr-FR,fr;q=0.9,en;q=0.8",
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            html = resp.read().decode("utf-8", errors="replace")
        next_data = extract_next_data(html)
        if not next_data:
            print(f"[WARN] page {page_number}: __NEXT_DATA__ introuvable", file=sys.stderr)
            return []
        return extract_projects_from_next_data(next_data)
    except Exception as exc:
        print(f"[WARN] page {page_number}: erreur HTTP: {exc}", file=sys.stderr)
        return []


def main():
    parser = argparse.ArgumentParser(
        description="Scrape collective.work et émet des JSON lines pour le pipeline scoring."
    )
    parser.add_argument(
        "--pages",
        type=int,
        default=3,
        help="Nombre de pages à scraper (défaut: 3, soit 90 offres max).",
    )
    parser.add_argument(
        "--seuil",
        type=int,
        default=4,
        help="Score keyword minimum (transmis pour info, filtrage fait par score.py).",
    )
    args = parser.parse_args()

    known_urls = load_known_urls(CANDIDATURES_FILE)
    print(
        f"[INFO] {len(known_urls)} URLs connues chargées depuis {CANDIDATURES_FILE}",
        file=sys.stderr,
    )

    seen_urls: set = set()  # dédoublonnage intra-session (entre pages)
    emitted = 0
    skipped_known = 0
    skipped_dup = 0

    for page_num in range(1, args.pages + 1):
        print(f"[INFO] scraping page {page_num}/{args.pages}...", file=sys.stderr)

        projects = scrape_page(page_num)
        print(f"[INFO] page {page_num}: {len(projects)} projets trouvés", file=sys.stderr)

        for project in projects:
            offre = project_to_offre(project)
            url = offre["url"]

            if url in known_urls:
                skipped_known += 1
                continue

            if url in seen_urls:
                skipped_dup += 1
                continue

            seen_urls.add(url)
            print(json.dumps(offre, ensure_ascii=False))
            emitted += 1

        # Délai poli entre les pages
        if page_num < args.pages:
            time.sleep(2.0)

    print(
        f"[INFO] terminé : {emitted} offres émises, "
        f"{skipped_known} déjà connues, {skipped_dup} doublons intra-session",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
