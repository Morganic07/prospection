# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Objectif du projet

Workspace de recherche d'emploi pour François Pina (Head of AI / CTO / Lead Data-IA). Automatisation du workflow complet : veille offres → scoring → lettre + CV adaptés → dépôt ATS → suivi.

## Second cerveau — Routing des informations

| Information | Fichier destination |
|-------------|---------------------|
| Profil candidat, préférences, anti-patterns | `ME.md` |
| Outils, scripts, ATS, conventions nommage | `TOOLS.md` |
| Contacts recruteurs, DRH, chasseurs de tête | `contacts.jsonl` |
| Événements globaux (entretiens, relances, décisions) | `history.md` |
| Info stable sur une entreprise cible | `Entreprises/[X]/knowledge.md` |
| Historique événements d'une entreprise | `Entreprises/[X]/history.md` |
| Stratégie candidature, positionnement, cibles | `Strategie/knowledge.md` |
| Décisions stratégiques datées | `Strategie/history.md` |
| Statuts candidatures | `candidatures.json` (via `manage_candidatures.py`) |
| CV source de vérité | `profil_linkedin.md` |
| Lettres et CV adaptés | `lettres/YYYY-MM-DD-<slug>.md` / `.pdf` |

**Règle :** à la fin de chaque session significative, appeler `/update-memory` pour persister le contexte.

## Fichiers clés

| Fichier | Rôle |
|---------|------|
| `profil_linkedin.md` | CV de François Pina extrait depuis LinkedIn (source de vérité) |
| `.claude/skills/choisirleservicepublic-search/` | Skill : scraping d'offres sur choisirleservicepublic.gouv.fr |
| `.claude/skills/linkedin-profile-sync/` | Skill : mise à jour de profil_linkedin.md depuis LinkedIn |
| `.claude/skills/linkedin-search/` | Skill : découverte d'offres/posts LinkedIn privé via Unipile (MCP `mcp-linkedin`) |

## MCP disponibles

### LinkedIn (Unipile)
- **MCP :** `mcp__mcp-linkedin__*` (serveur `mcp-linkedin`, scope user, HTTP `https://mcp-linkedin.deers.fr`, OAuth). Outil principal : `mcp__mcp-linkedin__execute-request` (passe-plat API Unipile via objet HAR) ; voir aussi `get_current_account`, `search-endpoints`, `get-endpoint`.
- **Serveur MCP actuel :** `LINKEDIN_FRANCOIS` (via claude.ai), outils `mcp__claude_ai_LINKEDIN_FRANCOIS__*`. L'ancien serveur `mcp-linkedin`/`mcp__mcp-linkedin__*` est obsolète.
- **account_id :** `B_clOZSYRhKz2l7omYZ0BA` (re-provisioning ; remplace l'ancien `J8Wa6cosRSWJwwTpn-RH6Q` périmé). Peut tourner : vérifier au besoin via `mcp__claude_ai_LINKEDIN_FRANCOIS__get_current_account`.
- **Toujours passer `account_id` dans les appels MCP** (le MCP l'injecte en query, mais les endpoints natifs Unipile l'exigent aussi dans le corps — cf. mémoire `reference-linkedin-edition-profil`).
- **Identifiant :** `francoispina`
- Endpoint profil complet — appeler `mcp__claude_ai_LINKEDIN_FRANCOIS__execute-request` avec un HAR :
  ```
  POST https://api2.unipile.com:13465/api/v1/linkedin
  body: { "account_id": "B_clOZSYRhKz2l7omYZ0BA", "request_url": "https://www.linkedin.com/voyager/api/identity/dash/profiles?q=memberIdentity&memberIdentity=francoispina&decorationId=com.linkedin.voyager.dash.deco.identity.profile.FullProfileWithEntities-93" }
  ```
- La réponse est volumineuse (>100 000 chars) — toujours la lire via Python depuis le fichier temporaire (lignes très longues : découper par tranches de caractères).
- **Éditer le profil (expériences, headline, À propos)** : `PATCH https://api2.unipile.com:13465/api/v1/users/me/edit` en `multipart/form-data`. Champs : `type=LINKEDIN`, `account_id` (obligatoire dans le corps), `experience[id]=<id numérique>`, `experience[description]=<texte complet>`. **`experience[description]` REMPLACE tout** → renvoyer la description complète (existant + ajouts). LinkedIn n'affiche pas le markdown : texte brut, puces `•`. **Ne PAS envoyer `notify_network`** (la chaîne casse la validation booléenne ET aucune notif réseau souhaitée). IDs expériences DEERS : Founder `2480912520`, Formateur ClaudeCoder `2911733219`, Formateur IA `2898847934`, CTO NocodeIA+ `2898847937`. Cf. mémoire `reference-linkedin-edition-profil`.
- Schéma API vérifié (recherche Jobs/Posts) : `docs/superpowers/notes/2026-05-18-linkedin-api-schema.md`.

### Playwright
- **MCP :** `mcp__plugin_playwright_playwright__*`
- Utilisé pour scraper choisirleservicepublic.gouv.fr (voir skill dédié).

## Skills locaux

Activer avec `/choisirleservicepublic-search` ou `/linkedin-profile-sync` selon le besoin.

## Points d'attention

- **choisirleservicepublic.gouv.fr** : le champ de recherche par mot-clé ne fonctionne pas via l'UI Playwright. Toujours construire l'URL directement avec les segments `/filtres/mot-cles/.../categorie/.../teletravail/.../`.
- **Profil LinkedIn** : la clé des positions est `profilePositionInPositionGroup` (pas `profilePositionInGroup`). Les `dateRange` peuvent être `None` — toujours faire `pos.get('dateRange', {}) or {}`.
- **Canaux de dépôt** : 3 cas — bouton « Postuler » natif CSP (formulaire `/candidature/`, upload automatisable, auth FranceConnect manuelle), lien « Postuler sur le site employeur » (ATS externe, 1 compte/plateforme), redirection `/offre-depubliee/` (offre retirée → classer `refusé`). Procédure détaillée dans le skill `lancer-recherche-fp`.
- **Identifiants FranceConnect/impots.gouv.fr** : jamais stockés ni manipulés, clic d'envoi final laissé à l'utilisateur (cf. mémoire `feedback-franceconnect-handoff`).
- **MCP LinkedIn `LINKEDIN_FRANCOIS`** (via claude.ai) : passe-plat API Unipile. `account_id` = `B_clOZSYRhKz2l7omYZ0BA`. Tous les appels via `mcp__claude_ai_LINKEDIN_FRANCOIS__execute-request` ; toujours inclure `account_id`. Schéma vérifié dans `docs/superpowers/notes/2026-05-18-linkedin-api-schema.md`.
- **LinkedIn = TOUJOURS via le MCP Unipile, JAMAIS le navigateur web Playwright.** Pour rechercher des offres ou récupérer la description / `apply_url` d'une offre, passer par l'API Unipile (récupérer l'id du job puis `GET /api/v1/linkedin/jobs/{id}`, ou `/search` pour la découverte). Le scraping web de `linkedin.com` (vues `/jobs/view/{id}`) est instable/lent et ne charge pas le détail — ne pas l'utiliser. Si le MCP renvoie `session expired`, c'est une expiration OAuth à **reconnecter par François** (ne pas se rabattre sur le web). Cf. mémoire `feedback-linkedin-via-mcp-unipile`. (Le dépôt Easy Apply via navigateur reste un dernier recours, lent.) Why : 2026-06-15, tentative de scraping web LinkedIn infructueuse, François a recadré « pour linkedin il faut récupérer l'id unipile et l'utiliser avec le mcp ».
- **Statut d'une candidature — croiser avec la source de vérité, pas seulement Gmail** : avant de déclarer un statut (en cours / entretien / refusé), vérifier `history.md`, `Entreprises/[X]/history.md`, `contacts.jsonl` et `candidatures.json`. Gmail ne capture pas les refus donnés à l'oral en fin d'entretien. Why : synthèse du 2026-06-07, Beink classé « entretien en cours » sur la foi du dernier email positif (18 mai) alors que l'entretien du 22 mai s'était soldé par un refus tracé dans `history.md`.
