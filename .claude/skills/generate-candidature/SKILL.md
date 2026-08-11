---
name: generate-candidature
description: Generer une candidature complete pour une offre de la fonction publique : lire l'offre via Playwright, extraire l'email de contact, generer lettre formelle FP (Opus 4.7) + CV adapte (Opus 4.7) en PDF, puis creer un draft Gmail avec les PDFs en pieces jointes. Utiliser ce skill des que l'utilisateur veut postuler a une offre specifique, generer une lettre de motivation, ou preparer une candidature.
---

# Generer une Candidature

Workflow complet : offre -> lettre + CV adaptes -> PDFs -> draft Gmail avec pieces jointes.

## Prerequis

- `profil_linkedin.md` a la racine du projet
- `scripts/generate_letter.py` disponible
- `scripts/manage_candidatures.py` disponible
- `scripts/create_draft.py` + Apps Script webapp (URL + secret dans `.env`)

## Etapes

### 0. Check anti-doublon par ENTREPRISE (OBLIGATOIRE, avant tout)

Une candidature ciblee peut viser une entreprise deja contactee (autre URL) ou deja
**refusee** / **en entretien**. Le filtrage par URL ne suffit pas : croiser par employeur.

```bash
# Statut des candidatures existantes, triees par employeur (referentiel anti-doublon)
python3 -c "import json; d=json.load(open('candidatures.json')); [print(o.get('statut','?'),'|',o.get('employeur','')) for o in sorted(d,key=lambda o:o.get('employeur','').lower())]"
```

Comparer l'employeur cible (normalise : minuscules, sans suffixe juridique) a cette liste.
Si match → **STOP, ne pas generer ni deposer sans prevenir l'utilisateur** : montrer le
poste existant + son statut. Cas critiques : statut `refusé` (re-postuler nuit a l'image),
`entretien` / `candidature prête` (risque de retomber sur la meme RH, process en cours).
Croiser aussi avec `history.md` et `Entreprises/[X]/history.md` (un refus oral en entretien
n'apparait pas dans Gmail). Cf. [[feedback-dedoublonnage-par-entreprise]] et la regle
"croiser avec la source de verite" de CLAUDE.md.

### 1. Lire l'offre avec Playwright

```
browser_navigate(url="<url_offre>")
browser_snapshot(depth=10)
```

Extraire et structurer :
- **Titre** du poste
- **Employeur**
- **Lieu**
- **Description complete** (concatener tous les paragraphes pertinents)
- **Email de contact** : chercher `mailto:` dans les liens, ou pattern `[\w.+-]+@[\w-]+\.[a-z]{2,}` dans le texte

Si aucun email trouve dans l'offre :
1. Chercher dans **Google Calendar** : `list_events(fullText="<nom contact ou entreprise>")` — l'email figure dans `attendees[].email`
2. Chercher dans les **messages LinkedIn** (fil du chat Unipile) si la candidature vient d'une mise en relation
3. En dernier recours seulement : demander a l'utilisateur

### 2. Generer la lettre + le CV (adapte) + les PDFs

```bash
python3 scripts/generate_letter.py \
  --profil profil_linkedin.md \
  --output-dir lettres \
  '{"titre": "...", "employeur": "...", "lieu": "...", "description": "...", "email": "..."}'
```

Le script :
1. Genere une lettre formelle FP via Opus 4.7 (en-tete date, destinataire, references precises a l'offre, signature)
2. Genere un CV **adapte a l'offre** via Opus 4.7 (experiences reordonnees, competences filtrees)
3. Convertit les deux en PDF via weasyprint (CSS propre, sans em-dash, sans emoji)
4. Retourne un JSON sur stdout :
```json
{"lettre_md": "...", "lettre_pdf": "...", "cv_md": "...", "cv_pdf": "..."}
```

Le CV est genere **specifiquement pour cette offre** (pas un dump generique).

### 2bis. Passe de relecture orthographique (OBLIGATOIRE, avant le draft)

Les modeles generent le texte d'un seul jet, sans se relire : des fautes d'orthographe, d'accord et d'accents passent. Avant de creer le draft, faire une **passe de relecture dediee** sur les deux fichiers MD generes (lettre ET CV).

Procedure :
1. `Read` le `lettre_md` et le `cv_md` retournes par le script.
2. Relire et corriger **uniquement** : orthographe, grammaire, accords, accents, ponctuation.
3. Appliquer les corrections avec `Edit` (modifications ciblees, pas de reecriture).

**Regle critique — ne PAS toucher :**
- les **acronymes et sigles** metier : MLOps, LLM, RAG, NLP, TAL, CTO, DGFiP, ISAE-SUPAERO, etc. Ce sont des termes voulus, pas des fautes.
- les **noms propres** (personnes, entreprises, ecoles, produits, references d'offre).
- les **termes techniques anglais** assumes (on-premise, fine-tuning, prompt, embedding...).
- la **structure, le ton et le fond** : cette passe corrige la forme, pas le contenu.

En cas de doute sur un terme (acronyme rare, nom de produit) : **le laisser tel quel**. Mieux vaut ne pas corriger qu'introduire une erreur dans un sigle metier.

Cette passe est distincte de la relecture **factuelle** (calques de traduction, dates, diplomes) decrite a l'etape 3 : faire les deux.

### 2ter. Passe anti-slop (OBLIGATOIRE, avant le draft)

Les prompts du script interdisent deja les tics d'ecriture IA, mais un modele en laisse toujours passer. Verifier les deux MD generes (lettre ET CV), comme pour l'orthographe.

1. **Controle mecanique** :
```bash
grep -nE "—|–" lettres/<file>.md   # 0 ligne attendue
grep -inE "n.est pas (un|une|juste|seulement)|il ne s.agit pas|que vous soyez|véritable|incontournable|au c.ur de|dans un monde où|à l.ère de|enjeu majeur|joue un rôle|s.impose comme|force est de constater|il est important de noter" lettres/<file>.md
```
Chaque ligne renvoyee se justifie ou se reecrit. Les conventions FP normales ("Je vous prie d'agreer...", "Je reste a votre disposition" en cloture) sont legitimes : c'est le registre du genre, pas du slop.
2. **Controle au jugement**, les trois tics que le grep ne voit pas :
   - contraste binaire ("pas X, mais Y", "il ne s'agit pas de...") → affirmer directement ;
   - regle de trois reflexe (trois adjectifs ou trois exemples paralleles) → garder les elements qui portent un fait ;
   - qualite auto-declaree la ou le profil a un chiffre → mettre le resultat mesurable.
3. Corrections avec `Edit` (ciblees, pas de reecriture, meme regle que la passe orthographique).

Un hook PostToolUse (`.claude/hooks/check-slop-livrable.sh`) refait le controle mecanique sur chaque fichier texte ecrit : s'il alerte, traiter avant de creer le draft. Catalogue complet des patterns : skill `stop-ai-slop` du second cerveau (Raichu / Dedenne).

### 3. Creer le draft Gmail avec pieces jointes (via Apps Script)

**Ne PAS utiliser `mcp__claude_ai_Gmail__create_draft` en inline** : la limite de taille des tool calls corrompt les base64 > ~20KB.

Utiliser `scripts/create_draft.py` qui POSTe vers l'Apps Script webapp (deploye une fois, cf. `apps_script/README.md`) :

**Le body Gmail doit etre COURT** — la lettre est en PJ, ne PAS la dupliquer dans le mail. Template recommande pour FP :

```
Madame, Monsieur,

Veuillez trouver ci-joint ma candidature au poste de [titre], reference [REF].

Vous trouverez en pieces jointes ma lettre de motivation et mon curriculum vitae.

Je reste a votre disposition pour tout entretien ou complement d'information.

Je vous prie d'agreer, Madame, Monsieur, l'expression de ma consideration distinguee.

Francois Pina
0679370505
francois@deers.fr
```

**Important** : taper le body avec les accents francais corrects (a, e, e, c, etc.) — pas d'ASCII.

```bash
# Dry-run d'abord pour valider sans envoyer (recommande) :
python3 scripts/create_draft.py --dry-run \
  --to "<email_extrait>" \
  --subject "Candidature - [Titre du poste] (Réf. XXX) - François Pina" \
  --body "<body court avec accents corrects>" \
  --attach "<chemin lettre.pdf>" \
  --attach "<chemin cv.pdf>"

# Envoi reel + stockage du draft_id dans candidatures.json :
python3 scripts/create_draft.py \
  --to "<email_extrait>" \
  --subject "Candidature - [Titre du poste] (Réf. XXX) - François Pina" \
  --body "<body court avec accents corrects>" \
  --attach "<chemin lettre.pdf>" \
  --attach "<chemin cv.pdf>" \
  --save-to-candidature "<url_offre>"
```

**Ne JAMAIS utiliser `--body-file` avec la lettre.md** : le corps du mail serait un doublon de la PJ, perçu comme du spam et noyant le message.

### Relire avant d'envoyer : pièges fréquents

Apres generation, **relire le contenu MD** avant de creer le draft. Pieges courants d'Opus :

1. **Coordonnees** : verifier que la ville et l'email correspondent a la realite actuelle (le profil LinkedIn peut etre obsolete). Voir [[user-coordonnees]].
2. **Traduction litterale ML/IA** : les modeles produisent des calques anglais bizarres. Corriger systematiquement :
   - "modeles de langue" -> **"modeles de langage"** (langage = systeme, langue = idiome)
   - "modele linguistique" -> "modele de langage"
   - "agent conversationnel" est OK, mais "chatbot" reste tres employe aussi
   - "reseau neuronal" -> **"reseau de neurones"** (plus idiomatique)
   - "apprentissage en profondeur" -> **"apprentissage profond"**
   - "traitement du langage naturel" est calque litteral de NLP : preferer **"traitement automatique du langage" (TAL)** ou **"traitement automatique des langues"** selon contexte
   - "fine-tuner" -> garder en anglais ou "ajuster finement"
   - Si en doute : garder le terme anglais entre guillemets/italique plutot qu'inventer
3. **Diplomes** : Francois a un titre d'ingenieur (Ecole Centrale Nantes, ESIGELEC) + ISAE-SUPAERO en specialisation. Pas de Master 2 NLP ni de doctorat. Si le poste demande Master 2/doctorat, la lettre doit honnetement positionner le grade ingenieur comme equivalent.
4. **Annees d'experience** : reverifier les dates (de 1999 a 2026 = 27 ans, pas 25 ni 30).
5. **Em-dashes residuels** : grep -c "—" lettres/<file>.md doit donner 0.

Le script retourne `{"ok": true, "draft_id": "...", "draft_url": "..."}`.

**Important** :
- Garder les accents francais dans le body (e, e, a, c, ...) : copier-coller depuis la lettre MD
- Subject avec tirets simples (-), JAMAIS d'em-dash
- L'URL `APPS_SCRIPT_DRAFT_URL` doit etre dans `.env` a la racine du projet
- `--dry-run` : valide tout (fichiers, taille, MIME) sans envoyer le POST ; affiche un resume JSON
- `--save-to-candidature <url>` : apres creation, stocke automatiquement le `gmail_draft_id` dans `candidatures.json` pour l'offre correspondante
- Le body Markdown est converti en HTML via `markdown.markdown()` : le draft Gmail s'affiche avec mise en forme (gras, liens, paragraphes). Pas besoin de pre-convertir manuellement.

### 4. Mettre a jour candidatures.json

Si l'offre est deja dans candidatures.json :
```bash
python3 scripts/manage_candidatures.py update-status "<url>" "candidature prête"
```

Sinon ajouter d'abord :
```bash
python3 scripts/manage_candidatures.py add '{"url": "...", "titre": "...", "score_agent": N, "statut": "candidature prête", "date_trouvee": "YYYY-MM-DD"}'
```

### 5. Resume a l'utilisateur

```
Candidature preparee pour : [titre] - [employeur]
- Lettre  : lettres/YYYY-MM-DD-<slug>.md (.pdf)
- CV      : lettres/YYYY-MM-DD-<slug>-cv.md (.pdf)
- Draft Gmail cree avec les 2 PDFs en pieces jointes -> [email_destinataire]
- candidatures.json : statut "candidature prête"
```

## Pieges a eviter

- Ne PAS reutiliser un CV deja genere pour une autre offre (chaque CV est adapte)
- Si Playwright ne trouve pas d'email, demander a l'utilisateur (ne pas inventer)
- Le subject Gmail utilise des tirets simples `-`, pas d'em-dash
- Si la generation Opus 4.7 echoue (timeout, etc.), le script remonte l'erreur : ne pas masquer
