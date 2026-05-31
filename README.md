# postuler-gouv

Workspace de recherche d'emploi piloté par Claude Code. Automatise la veille, le scoring, la génération de candidatures et le suivi — pour la fonction publique et le secteur privé.

## Ce que ça fait

| Skill | Commande | Résultat |
|-------|----------|----------|
| Recherche fonction publique | `/choisirleservicepublic-search` | Scrape choisirleservicepublic.gouv.fr, score les offres |
| Recherche LinkedIn | `/linkedin-search` | Veille offres et posts via API LinkedIn |
| Recherche WTTJ | `/welcometothejungle-search` | Scrape Welcome to the Jungle |
| Générer une candidature | `/generate-candidature` | Lettre + CV PDF adaptés + brouillon Gmail prêt à envoyer |
| Tracker | `/tracker-candidatures` | Statuts, stats, historique des candidatures |
| Lancer une recherche complète | `/lancer-recherche-fp` | Pipeline complet : veille → score → sélection |

## Prérequis

- **Claude Code** avec le plugin [Superpowers](https://superpowers.deers.fr) installé
- **Python 3.10+** avec `pandoc`, `weasyprint`, `python-dotenv`, `anthropic`
- **Git**
- Un compte **Google** (Gmail + Google Apps Script)
- Un compte **Unipile** avec LinkedIn connecté (pour la veille LinkedIn)

```bash
# Dépendances Python
pip install weasyprint python-dotenv anthropic markdown requests

# Vérifier pandoc
pandoc --version  # sinon : sudo apt install pandoc
```

## Installation

### 1. Cloner le repo

```bash
git clone <url-du-repo> postuler-gouv
cd postuler-gouv
```

### 2. Remplir ton profil

**`ME.md`** — remplace le contenu par ton profil :

```markdown
# ME.md — Prénom Nom, candidat

## Identité
- **Nom :** Prénom Nom
- **Rôle cherché :** ...
- **Localisation :** ...
- **Email :** ton@email.fr · **Tel :** 06...
- **LinkedIn :** linkedin.com/in/ton-profil

## Positionnement
...
```

**`profil_linkedin.md`** — colle ton CV complet (expériences, formations, compétences). Format libre, plus c'est détaillé, mieux les lettres sont générées.

**`candidature_prefs.json`** — copie depuis l'exemple et remplis :

```bash
cp candidature_prefs.example.json candidature_prefs.json
# édite candidature_prefs.json avec tes vraies infos (salaire, dispo, mobilité...)
```

### 3. Configurer CLAUDE.md

En haut de `CLAUDE.md`, cherche la section **MCP disponibles → LinkedIn (Unipile)** et remplace :

```yaml
# Remplacer :
account_id: J8Wa6cosRSWJwwTpn-RH6Q
memberIdentity=francoispina

# Par tes valeurs Unipile (voir étape 4) :
account_id: TON_ACCOUNT_ID_UNIPILE
memberIdentity=ton-identifiant-linkedin
```

Mets aussi à jour l'adresse email dans le fichier si elle apparaît.

### 4. Connecter LinkedIn via Unipile

Unipile est le pont qui permet à Claude d'accéder à LinkedIn sans scraping fragile.

1. Créer un compte sur [app.unipile.com](https://app.unipile.com)
2. **Connections → Add account → LinkedIn** → connecter ton compte LinkedIn
3. Récupérer ton `account_id` : Settings → API → ton account LinkedIn → copier l'ID
4. Récupérer ton `api_key` (clé API Unipile)

Ensuite, déployer le serveur MCP LinkedIn. Il existe deux options :

**Option A — Utiliser le serveur partagé** (contacter François Pina sur LinkedIn)

**Option B — Déployer le tien** (Node.js, le code source du serveur est séparé de ce repo) :

```bash
# Variables d'environnement du serveur MCP
UNIPILE_API_KEY=ta_cle_api
UNIPILE_BASE_URL=https://api2.unipile.com:13465
```

Une fois ton serveur déployé, ajouter le MCP dans Claude Code :

```bash
claude mcp add mcp-linkedin --transport http https://ton-serveur-mcp-linkedin/
```

### 5. Connecter les MCPs Gmail, Google Calendar, Google Drive

Dans Claude Code, connecter les MCPs Google via claude.ai/settings ou la commande :

```bash
# Dans Claude Code Settings → MCP → Add server
# Ou via l'interface claude.ai → Connections
```

Ces connecteurs sont fournis par Anthropic via claude.ai — aucun déploiement nécessaire. Il suffit d'autoriser l'accès depuis les paramètres Claude.

### 6. Configurer Apps Script (brouillons Gmail avec pièces jointes)

Nécessaire pour que `/generate-candidature` crée le brouillon Gmail avec les PDFs en PJ.

> Toute la procédure est dans [`apps_script/README.md`](apps_script/README.md)

En résumé :
1. Générer un secret : `python3 -c "import secrets; print(secrets.token_urlsafe(32))"`
2. Créer un projet sur [script.google.com](https://script.google.com), coller `apps_script/CreateDraft.gs`
3. Ajouter le secret dans Script Properties (`SECRET = ...`)
4. Déployer en Web App (Execute as: Me, Access: Anyone)
5. Créer `.env` à la racine :

```env
APPS_SCRIPT_DRAFT_URL=https://script.google.com/macros/s/.../exec
APPS_SCRIPT_SECRET=ton_secret_genere
ANTHROPIC_API_KEY=sk-ant-...
```

### 7. Vérifier l'installation

```bash
# Test brouillon Gmail
python3 scripts/create_draft.py --dry-run \
  --to toi@gmail.com --subject "Test" --body "Bonjour" \
  --attach lettres/.gitkeep

# Test scoring offre
echo '{"url":"https://example.com","titre":"Chef de projet IA","employeur":"Mairie","description":"..."}' \
  | python3 scripts/score.py

# Tests unitaires
python3 -m pytest
```

## Personnaliser le scoring

Le fichier `scripts/score.py` contient des mots-clés pondérés pour évaluer les offres. Adapte les listes `POSITIF`, `NEGATIF`, et `BLOQUANT` à ton profil.

## Structure des fichiers

```
postuler-gouv/
├── ME.md                    # Ton profil (à remplir)
├── profil_linkedin.md       # Ton CV source de vérité (à remplir)
├── candidature_prefs.json   # Tes préférences (gitignored)
├── candidatures.json        # Tracker des candidatures
├── lettres/                 # Lettres + CV générés (PDF + Markdown)
├── scripts/                 # Scripts Python
├── apps_script/             # Webapp Google Apps Script
├── .claude/skills/          # Skills Claude Code
├── CLAUDE.md                # Config Claude (à mettre à jour)
├── TOOLS.md                 # Référence des outils et conventions
└── .env                     # Secrets locaux (gitignored)
```

## Fichiers gitignorés (contiennent des données perso)

| Fichier | Contenu |
|---------|---------|
| `.env` | Clés API, URL Apps Script |
| `candidature_prefs.json` | Salaire, disponibilité, mobilité |
| `venv/` | Environnement Python local |
| `.data/` | Base SQLite locale |

## Utilisation quotidienne

```
# Veille du matin
/lancer-recherche-fp

# Postuler à une offre
/generate-candidature https://choisirleservicepublic.gouv.fr/offre-emploi/...

# Voir le tableau de bord
/tracker-candidatures

# Veille LinkedIn
/linkedin-search
```
