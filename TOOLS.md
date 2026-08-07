# TOOLS.md — Workflow et conventions du projet postuler-gouv

## Scripts principaux

| Script | Usage |
|--------|-------|
| `scripts/generate_letter.py` | Génère lettre + CV adapté + PDFs via Opus 4.7 |
| `scripts/manage_candidatures.py` | CRUD sur `candidatures.json` (add, list, update-status, stats) |
| `scripts/create_draft.py` | Crée un brouillon Gmail avec PJ via Apps Script webapp |

## Nommage des fichiers

- **Lettres/CV :** `lettres/YYYY-MM-DD-<slug-poste>.md` / `.pdf`
- **CV adapté :** `lettres/YYYY-MM-DD-<slug-poste>-cv.md` / `.pdf`
- **Entretiens :** `entretiens/YYYY-MM-DD-<entreprise>.md`

## Canaux de dépôt de candidatures

| Canal | Workflow |
|-------|----------|
| choisirleservicepublic.gouv.fr (natif) | Playwright → formulaire `/candidature/` → FranceConnect manuel par l'utilisateur |
| ATS externe (SmartRecruiters, SAP SF, Workday) | Playwright → formulaire ATS → Claude remplit tout sauf login initial + clic final |
| Email direct | `scripts/create_draft.py` → brouillon Gmail → l'utilisateur envoie |
| FranceConnect / impots.gouv.fr | **Auth manuelle uniquement** — jamais stocker identifiants |

## Sortie IP résidentielle (tunnel Pi) — contre les 403 des ATS

Depuis le 2026-08-07, le VPS peut sortir avec l'IP résidentielle de la maison
(82.229.43.207, Free) au lieu de son IP OVH (37.59.110.43) que certains ATS
bloquent (SmartRecruiters renvoyait 403 sur les pages de dépôt). Chaîne : tunnel
SSH SOCKS vers le Pi de la maison (compte `vps@pi-maison`, via Tailscale, Pi
relié en CPL filaire : 15-20 Mo/s, latence 9 ms).

Usage, à la demande seulement (jamais de tunnel permanent) :

```bash
ssh -o BatchMode=yes -o ExitOnForwardFailure=yes -f -N -D 1081 vps@pi-maison
curl --socks5-hostname localhost:1081 https://api.ipify.org   # doit rendre 82.229.x.x
# navigateur Playwright : lancer Chromium avec --proxy-server=socks5://localhost:1081
pkill -f "ssh.*-D 1081"    # TOUJOURS couper après usage
```

État des tests : IP résidentielle et SmartRecruiters homepage 200 validés
(07/08, wifi puis filaire). **Pas encore testé sur un vrai dépôt de candidature**
(page `/candidature/` d'un ATS jusqu'au clic final) : c'est le prochain test à
faire, il peut invalider la règle « dépôts ATS impossibles depuis le VPS ».
Infra documentée dans le cerveau : `projets/impression-vps-pi/` (accès SSH) et
`projets/sauvegarde-vps-pi/` (le même lien sert à la sauvegarde nocturne).

## ATS connus par entreprise

| Entreprise | ATS |
|------------|-----|
| Eviden/Atos | SAP SuccessFactors (`career5.successfactors.eu`) — compte `francois@deers.fr` / mdp dans gestionnaire |
| Accenture | Workday |
| Devoteam | SmartRecruiters |
| Capgemini | SmartRecruiters probable |
| Sopra Steria | Taleo probable |
| Wavestone | Greenhouse probable |

## MCP disponibles

- **Playwright** : `mcp__plugin_playwright_playwright__*` — scraping, remplissage ATS
- **LinkedIn (Unipile)** : `mcp__mcp-linkedin__*` — profil, messages, posts, offres
- **Gmail** : `mcp__claude_ai_Gmail__*` — lecture drafts (NE PAS utiliser pour créer des drafts avec PJ)
- **Google Calendar** : `mcp__claude_ai_Google_Calendar__*` — entretiens, RDV recruteurs

## Conventions drafts Gmail

- **Toujours** utiliser `scripts/create_draft.py` (pas le MCP Gmail) pour les candidatures avec PJ
- Corps du mail : **court** (6 lignes max) — la lettre est en PJ, ne pas la dupliquer
- Sujet : `Candidature - [Titre] (Réf. XXX) - François Pina` (tirets simples, pas d'em-dash)

## Skills disponibles

| Skill | Commande | Usage |
|-------|----------|-------|
| Recherche FP | `/choisirleservicepublic-search` | Scraping offres fonction publique |
| Recherche LinkedIn | `/linkedin-search` | Veille offres/posts LinkedIn via Unipile |
| Sync profil | `/linkedin-profile-sync` | Mise à jour profil_linkedin.md |
| Générer candidature | `/generate-candidature` | Lettre + CV adapté + draft Gmail |
| Tracker | `/tracker-candidatures` | Statuts candidatures.json |
| Mise en mémoire | `/update-memory` | Fin de session — persistance contexte |
| Auto-amélioration | `/self-improve` | Capture d'erreurs récurrentes |

## Règle de création de skill

Si un workflow est expliqué 2× dans la même semaine → créer un skill dans `.claude/skills/<nom>/SKILL.md`.

## Boîtes mail de François (routage des réponses recruteurs)

| Adresse | Statut | Accès Claude |
|---|---|---|
| francois.pina@deers.fr (+ alias francois@deers.fr) | boîte principale, coordonnées actuelles des CV adaptés | ✅ MCP Gmail |
| **francoispina@free.fr** | boîte ACTIVE : adresse du compte Free-work, du profil LinkedIn et de l'ancien CV CVthèque → **les recruteurs y répondent** | ❌ AUCUN accès Claude : si un mail est introuvable dans Gmail, il est probablement là → demander à François de le transférer ou de le coller |
| francois@nocodeiaplus.fr, contact@1farm2go.com | boîtes secondaires (nocodeia, OFTG) | ✅ via la même boîte Gmail |
