---
name: generate-candidature
description: Generer une candidature complete pour une offre de la fonction publique : lire l'offre via Playwright, extraire l'email de contact, generer lettre (Opus 4.7, sans em-dash) + CV en PDF via weasyprint, creer un draft Gmail. Utiliser ce skill des que l'utilisateur veut postuler a une offre specifique, generer une lettre de motivation, ou preparer une candidature.
---

# Generer une Candidature

## Prerequis

- `profil_linkedin.md` a la racine du projet
- `scripts/generate_letter.py` disponible
- `scripts/manage_candidatures.py` disponible
- Gmail MCP configure (`mcp__claude_ai_Gmail__create_draft`)

## Etapes

### 1. Lire l'offre avec Playwright

```
browser_navigate(url="<url_offre>")
browser_snapshot(depth=10)
```

Extraire :
- **Description complete** du poste (tous les paragraphes)
- **Email de contact** : chercher `mailto:` dans les liens ou pattern `[\w.+-]+@[\w-]+\.[a-z]{2,}` dans le texte
- **Employeur**
- **Lieu**

Si aucun email trouve : noter `"email": null` et informer l'utilisateur.

### 2. Generer la lettre et les PDFs

```bash
python3 scripts/generate_letter.py \
  --profil profil_linkedin.md \
  --output-dir lettres \
  '{"titre": "...", "employeur": "...", "description": "...", "email": "..."}'
```

Le script retourne un JSON : `{"lettre_md": "...", "lettre_pdf": "...", "cv_pdf": "cv_francois_pina.pdf"}`

La lettre generee ne contiendra pas de em-dash (contrainte au niveau du prompt + post-processing).

### 3. Creer le draft Gmail

Utiliser `mcp__claude_ai_Gmail__create_draft` :
- `to` : email extrait de l'offre (si disponible)
- `subject` : `"Candidature - [Titre du poste] - Francois Pina"` (tirets simples, pas de em-dash)
- `body` : contenu de la lettre MD (lire le fichier .md, convertir en texte)

Note : les pieces jointes PDF ne sont pas supportees via le MCP Gmail actuel. Indiquer a l'utilisateur les chemins des PDFs pour qu'il les attache manuellement.

### 4. Mettre a jour candidatures.json

```bash
python3 scripts/manage_candidatures.py update-status "<url>" "candidature prete"
```

Si l'offre n'est pas encore dans candidatures.json, l'ajouter d'abord :
```bash
python3 scripts/manage_candidatures.py add '{"url": "...", "titre": "...", "score": N, "statut": "candidature prete", "date_trouvee": "YYYY-MM-DD"}'
```

### 5. Resume a l'utilisateur

Afficher :
```
Candidature preparee pour : [titre]
- Lettre : lettres/YYYY-MM-DD-<slug>.md (.pdf)
- CV     : cv_francois_pina.pdf
- Draft Gmail cree (a completer avec les pieces jointes PDF)
- candidatures.json mis a jour -> statut : "candidature prete"
```
