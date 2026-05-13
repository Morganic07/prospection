# Apps Script — Création de drafts Gmail avec pièces jointes

Webapp Google Apps Script qui crée un brouillon Gmail avec PDFs en pièces jointes. Contourne la limite de taille des appels MCP directs.

## ⚠️ Sécurité — IMPORTANT

L'endpoint est **public** (`Who has access : Anyone`) pour que Python puisse y POSTer sans OAuth. La protection vient d'un **secret partagé** :

- Stocké côté Apps Script dans **Script Properties** (jamais dans le code, jamais dans le `.gs` commité)
- Stocké côté Python dans `.env` (gitignored)
- Vérifié dans `doPost` avant tout traitement ; rejet immédiat si invalide ou manquant

Si l'URL **et** le secret fuitent simultanément, l'attaquant peut créer des drafts dans ton Gmail. Pour révoquer : `Deploy → Manage deployments → Archive`, puis redéployer avec un nouveau secret.

## Déploiement (une seule fois)

### 1. Générer un secret

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```
Copie le résultat — tu vas le coller à 2 endroits.

### 2. Apps Script

1. Ouvrir https://script.google.com/
2. **New project**
3. Coller `CreateDraft.gs` dans `Code.gs`, sauvegarder (Ctrl+S)
4. **Project Settings** (engrenage à gauche) → scroll → **Script properties** → **Add script property**
   - **Property :** `SECRET`
   - **Value :** *(le secret généré à l'étape 1)*
   - **Save script properties**
5. **Deploy → New deployment** → roue à droite de "Select type" → **Web app**
   - **Description :** `postuler-gouv draft creator`
   - **Execute as :** `Me (francois.pina@deers.fr)`
   - **Who has access :** `Anyone` ← **nécessaire** pour POST anonyme depuis Python ; le secret protège l'endpoint
6. **Deploy** → autoriser les scopes Gmail
7. Copier l'**URL du Web app** (forme : `https://script.google.com/macros/s/AKfycby.../exec`)

### 3. Côté projet local

Créer/éditer `.env` à la racine du projet :
```
APPS_SCRIPT_DRAFT_URL=https://script.google.com/macros/s/AKfycby.../exec
APPS_SCRIPT_SECRET=<le même secret qu'à l'étape 1>
```

## Test côté Apps Script

Dans l'éditeur, `Run > testCreateDraft`. Crée un draft test dans ta boîte Gmail (lit automatiquement le secret depuis Script Properties).

## Test côté Python

```bash
# Dry-run (valide sans envoyer, ne nécessite pas le secret) :
python3 scripts/create_draft.py --dry-run \
  --to test@exemple.fr --subject "Test" --body "Hello" \
  --attach lettres/un-pdf.pdf

# Envoi réel (nécessite APPS_SCRIPT_DRAFT_URL + APPS_SCRIPT_SECRET dans .env) :
python3 scripts/create_draft.py \
  --to test@exemple.fr --subject "Test" --body "Hello" \
  --attach lettres/un-pdf.pdf
```

## Rotation du secret

1. Générer un nouveau secret (étape 1 ci-dessus)
2. Apps Script : Project Settings → Script properties → Edit `SECRET` → coller la nouvelle valeur → Save
3. Local : éditer `APPS_SCRIPT_SECRET` dans `.env`

Aucun redéploiement nécessaire — Script Properties sont lues dynamiquement à chaque requête.

## Redéploiement du code

Si tu modifies `CreateDraft.gs` : **Deploy → Manage deployments → Edit (crayon) → New version → Deploy**. L'URL reste la même.
