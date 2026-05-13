# Apps Script — Création de drafts Gmail avec pièces jointes

Webapp Google Apps Script qui crée un brouillon Gmail avec PDFs en pièces jointes. Contourne la limite de taille des appels MCP directs.

## ⚠️ Sécurité — IMPORTANT

**Who has access DOIT être "Only myself".**

Si ce paramètre est changé en "Anyone" ou "Anyone with Google account", **n'importe qui connaissant l'URL peut créer des drafts dans votre boîte Gmail** — sans authentification supplémentaire. L'URL du webhook ne doit jamais être partagée ni commitée dans le dépôt (elle est dans `.env`, ignoré par `.gitignore`).

En cas de doute : **révoquer le déploiement et en créer un nouveau** via Deploy → Manage deployments.

## Déploiement (une seule fois)

1. Ouvrir https://script.google.com/
2. **New project**
3. Coller tout le contenu de `CreateDraft.gs` dans `Code.gs`, sauvegarder (Ctrl+S)
4. **Deploy** → **New deployment**
   - Cliquer la roue à côté de "Select type" → **Web app**
   - **Description :** `postuler-gouv draft creator`
   - **Execute as :** `Me (francois.pina@deers.fr)`
   - **Who has access :** `Only myself` ← **critique**
5. Cliquer **Deploy** → autoriser les scopes Gmail quand demandé
6. Copier l'**URL du Web app** (forme : `https://script.google.com/macros/s/AKfycby.../exec`)
7. Ajouter dans `.env` à la racine du projet :
   ```
   APPS_SCRIPT_DRAFT_URL=https://script.google.com/macros/s/AKfycby.../exec
   ```

## Test côté Apps Script

Dans l'éditeur, `Run > testCreateDraft`. Crée un draft de test dans ta boîte Gmail.

## Test côté Python

```bash
# Dry-run (valide sans envoyer) :
python3 scripts/create_draft.py \
  --dry-run \
  --to test@exemple.fr \
  --subject "Test" \
  --body "Hello" \
  --attach lettres/un-pdf.pdf

# Envoi réel :
python3 scripts/create_draft.py \
  --to test@exemple.fr \
  --subject "Test" \
  --body "Hello" \
  --attach lettres/un-pdf.pdf
```

## Redéploiement

Si tu modifies `CreateDraft.gs`, fais **Deploy → Manage deployments → Edit (crayon) → New version → Deploy**. L'URL reste la même.
