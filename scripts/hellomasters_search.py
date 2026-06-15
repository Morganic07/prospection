#!/usr/bin/env python3
"""
Scrape les missions sur hello-masters.com via l'API WordPress REST et émet des
JSON lines compatibles avec le pipeline (scripts/score.py --secteur prive).

Stratégie : login Playwright pour obtenir un cookie de session, extraction du
nonce WP depuis la page d'accueil, puis appels API directs via fetch() JS dans
le contexte authentifié du navigateur.

Endpoint principal :
  GET /wp-json/wp/v2/job-listings?per_page=20&_fields=id,title,link,date,meta

Usage :
  python3 scripts/hellomasters_search.py [--pages N] [--keywords KW] [--days N] \\
      [--email EMAIL] [--password PWD] \\
    | python3 scripts/score.py --seuil 4 --secteur prive

Variables d'environnement :
  HM_EMAIL    — email du compte hello-masters.com
  HM_PASSWORD — mot de passe du compte hello-masters.com
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone, timedelta
from urllib.parse import urlencode

from playwright.sync_api import sync_playwright


BASE_URL = "https://hello-masters.com"
LOGIN_URL = f"{BASE_URL}/se-connecter?"
API_BASE = f"{BASE_URL}/wp-json/wp/v2/job-listings"
CANDIDATURES_FILE = "candidatures.json"
RESULTS_PER_PAGE = 20


# ---------------------------------------------------------------------------
# Utilitaires
# ---------------------------------------------------------------------------

def load_known_urls(filepath: str) -> set:
    """Charge les URLs déjà connues depuis candidatures.json pour dédoublonner."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        return {entry["url"] for entry in data if "url" in entry}
    except (FileNotFoundError, json.JSONDecodeError):
        return set()


def parse_wp_date(date_str: str) -> datetime:
    """Parse une date WP ISO8601 (sans fuseau) en datetime UTC naïf."""
    # WP émet en heure locale du serveur sans suffixe 'Z' — on considère UTC par défaut
    try:
        return datetime.fromisoformat(date_str).replace(tzinfo=timezone.utc)
    except ValueError:
        return datetime.min.replace(tzinfo=timezone.utc)


def listing_to_offre(item: dict) -> dict:
    """Convertit un job-listing WP en ligne JSON du pipeline."""
    url = item.get("link", "")
    titre = (item.get("title") or {}).get("rendered", "").strip()

    meta = item.get("meta") or {}
    lieu = (meta.get("_job_location") or "").strip()
    employeur = (meta.get("_company_name") or "").strip()

    return {
        "url": url,
        "titre": titre,
        "employeur": employeur,
        "domaine": "",          # WP ne fournit pas de domaine structuré dans ce endpoint
        "lieu": lieu,
        "source": "hellomasters",
        "secteur": "prive",
    }


# ---------------------------------------------------------------------------
# Auth + nonce
# ---------------------------------------------------------------------------

def login_and_get_nonce(
    context,
    email: str,
    password: str,
) -> str | None:
    """
    Se connecte à hello-masters.com, navigue vers l'accueil, et extrait le nonce
    WP nécessaire pour les appels API authentifiés.

    Retourne le nonce (str) ou None en cas d'échec.
    """
    page = context.new_page()
    try:
        # 1. Charger la page de login
        print("[INFO] chargement de la page de login...", file=sys.stderr)
        page.goto(LOGIN_URL, wait_until="domcontentloaded", timeout=30_000)

        # 2. Remplir le formulaire
        #    Les champs s'appellent "identifier" (email) et "password"
        page.fill('input[name="identifier"]', email)
        page.fill('input[name="password"]', password)

        # 3. Soumettre et attendre la navigation
        with page.expect_navigation(wait_until="domcontentloaded", timeout=30_000):
            page.click('button[type="submit"]')

        # 4. Vérifier qu'on n'est plus sur la page de login
        current = page.url
        if "se-connecter" in current:
            # Peut-être un message d'erreur
            print(
                f"[WARN] toujours sur la page de login après soumission ({current})",
                file=sys.stderr,
            )
            # On tente quand même de récupérer un nonce

        # 5. Naviguer vers l'accueil pour s'assurer que wpApiSettings est injecté
        print("[INFO] navigation vers l'accueil pour récupérer le nonce...", file=sys.stderr)
        page.goto(BASE_URL, wait_until="domcontentloaded", timeout=30_000)

        # 6. Extraire le nonce depuis le contexte JS
        nonce = page.evaluate(
            """() => {
                if (window.wpApiSettings && window.wpApiSettings.nonce) {
                    return window.wpApiSettings.nonce;
                }
                // Fallback : chercher dans les balises script inline
                const scripts = document.querySelectorAll('script:not([src])');
                for (const s of scripts) {
                    const m = s.textContent.match(/"nonce"\s*:\s*"([^"]+)"/);
                    if (m) return m[1];
                    const m2 = s.textContent.match(/wpApiSettings\s*=\s*\{[^}]*nonce["\s:]+([^"}\s,]+)/);
                    if (m2) return m2[1].replace(/['"]/g, '');
                }
                return null;
            }"""
        )

        if not nonce:
            print("[WARN] nonce introuvable dans wpApiSettings — tentative via _wpnonce", file=sys.stderr)
            nonce = page.evaluate(
                """() => {
                    const scripts = document.querySelectorAll('script:not([src])');
                    for (const s of scripts) {
                        const m = s.textContent.match(/_wpnonce["\s:='"]+([a-f0-9]{10})/i);
                        if (m) return m[1];
                    }
                    return null;
                }"""
            )

        if nonce:
            print(f"[INFO] nonce récupéré : {nonce[:6]}...", file=sys.stderr)
        else:
            print("[WARN] nonce non trouvé — les appels API pourraient échouer", file=sys.stderr)

        return nonce

    except Exception as exc:
        print(f"[ERROR] login/nonce : {exc}", file=sys.stderr)
        return None
    finally:
        page.close()


# ---------------------------------------------------------------------------
# Appel API via fetch() dans le contexte Playwright
# ---------------------------------------------------------------------------

def fetch_page(context, nonce: str | None, page_number: int, keywords: str | None) -> list[dict]:
    """
    Appelle /wp-json/wp/v2/job-listings via fetch() dans le contexte authentifié
    du navigateur Playwright (cookies de session inclus automatiquement).

    Retourne la liste brute d'items WP.
    """
    params = {
        "per_page": RESULTS_PER_PAGE,
        "page": page_number,
        "_fields": "id,title,link,date,meta",
    }
    if keywords:
        params["search"] = keywords

    api_url = f"{API_BASE}?{urlencode(params)}"
    headers = {"Content-Type": "application/json"}
    if nonce:
        headers["X-WP-Nonce"] = nonce

    page = context.new_page()
    try:
        # On navigue d'abord sur le site pour que les cookies soient disponibles
        # dans le domaine, puis on exécute fetch() depuis ce contexte.
        page.goto(BASE_URL, wait_until="domcontentloaded", timeout=30_000)

        result = page.evaluate(
            """async ([url, headers]) => {
                try {
                    const resp = await fetch(url, {
                        method: "GET",
                        credentials: "include",
                        headers: headers,
                    });
                    if (!resp.ok) {
                        return { error: resp.status, body: await resp.text() };
                    }
                    return { data: await resp.json() };
                } catch(e) {
                    return { error: e.toString() };
                }
            }""",
            [api_url, headers],
        )

        if "error" in result:
            print(
                f"[WARN] page {page_number}: erreur API {result['error']} — {result.get('body', '')[:200]}",
                file=sys.stderr,
            )
            return []

        items = result.get("data", [])
        if not isinstance(items, list):
            print(f"[WARN] page {page_number}: réponse inattendue: {str(items)[:200]}", file=sys.stderr)
            return []

        return items

    except Exception as exc:
        print(f"[WARN] page {page_number}: erreur Playwright: {exc}", file=sys.stderr)
        return []
    finally:
        page.close()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Scrape hello-masters.com et émet des JSON lines pour le pipeline scoring."
    )
    parser.add_argument(
        "--pages",
        type=int,
        default=3,
        help="Nombre de pages à scraper (défaut: 3, soit 60 missions max).",
    )
    parser.add_argument(
        "--keywords",
        type=str,
        default=None,
        help="Filtre recherche WP (ex: 'IA', 'data engineer'). Optionnel.",
    )
    parser.add_argument(
        "--days",
        type=int,
        default=7,
        help="Ignorer les missions postées il y a plus de N jours (défaut: 7).",
    )
    parser.add_argument(
        "--email",
        type=str,
        default=os.environ.get("HM_EMAIL"),
        help="Email du compte hello-masters.com (ou variable HM_EMAIL).",
    )
    parser.add_argument(
        "--password",
        type=str,
        default=os.environ.get("HM_PASSWORD"),
        help="Mot de passe (ou variable HM_PASSWORD).",
    )
    args = parser.parse_args()

    if not args.email or not args.password:
        print(
            "[ERROR] identifiants manquants — utiliser --email/--password ou HM_EMAIL/HM_PASSWORD",
            file=sys.stderr,
        )
        sys.exit(1)

    cutoff = datetime.now(timezone.utc) - timedelta(days=args.days)

    known_urls = load_known_urls(CANDIDATURES_FILE)
    print(
        f"[INFO] {len(known_urls)} URLs connues chargées depuis {CANDIDATURES_FILE}",
        file=sys.stderr,
    )

    seen_urls: set = set()
    emitted = 0
    skipped_known = 0
    skipped_dup = 0
    skipped_old = 0

    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            headless=True,
            args=[
                "--no-sandbox",
                "--disable-setuid-sandbox",
                "--disable-blink-features=AutomationControlled",
            ],
        )

        context = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
            ),
            viewport={"width": 1280, "height": 800},
        )

        # Authentification + récupération du nonce
        nonce = login_and_get_nonce(context, args.email, args.password)

        # Pagination sur l'API WP
        for page_num in range(1, args.pages + 1):
            print(
                f"[INFO] scraping page {page_num}/{args.pages}"
                + (f" (keywords={args.keywords!r})" if args.keywords else "")
                + "...",
                file=sys.stderr,
            )

            items = fetch_page(context, nonce, page_num, args.keywords)
            print(f"[INFO] page {page_num}: {len(items)} missions trouvées", file=sys.stderr)

            if not items:
                # Fin de pagination ou erreur — on arrête
                print(f"[INFO] page {page_num}: aucun résultat, arrêt de la pagination.", file=sys.stderr)
                break

            for item in items:
                # Filtre par date
                date_str = item.get("date", "")
                if date_str:
                    mission_date = parse_wp_date(date_str)
                    if mission_date < cutoff:
                        skipped_old += 1
                        continue

                offre = listing_to_offre(item)
                url = offre["url"]

                if not url:
                    continue

                if url in known_urls:
                    skipped_known += 1
                    continue

                if url in seen_urls:
                    skipped_dup += 1
                    continue

                seen_urls.add(url)
                print(json.dumps(offre, ensure_ascii=False))
                emitted += 1

            # Délai poli entre les pages pour éviter le rate-limiting
            if page_num < args.pages:
                time.sleep(2.0)

        context.close()
        browser.close()

    print(
        f"[INFO] terminé : {emitted} missions émises, "
        f"{skipped_known} déjà connues, {skipped_dup} doublons intra-session, "
        f"{skipped_old} trop anciennes (>{args.days}j)",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
