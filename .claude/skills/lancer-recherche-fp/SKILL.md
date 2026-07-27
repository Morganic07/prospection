---
name: lancer-recherche-fp
description: Lancer ou poursuivre le workflow complet de recherche et candidature. Utiliser ce skill quand l'utilisateur dit "lance la recherche", "poursuis le wf", "continue le workflow candidatures", "fais les prochaines offres", "passe a la page suivante", "scanne de nouvelles opportunités", ou demande de reprendre ou de scaler le pipeline candidatures. Pour une candidature individuelle ciblée, preferer le skill `generate-candidature`.
---

# Lancer / Poursuivre le workflow candidatures

Orchestrateur du pipeline complet : recherche d'offres → scoring 2 passes → generation lettre+CV → drafts Gmail. S'appuie sur les 3 skills atomiques existants :

- `choisirleservicepublic-search` : navigation + scraping des pages
- `generate-candidature` : generation individuelle lettre+CV+draft pour une offre donnee
- `tracker-candidatures` : lecture/ecriture de `candidatures.json`

## Plateformes à scanner — TOUTES obligatoires

Quand l'utilisateur demande de "scanner des opportunités" ou "lancer la recherche", **scanner toutes les plateformes disponibles** :

| Plateforme | Type | Skill / méthode |
|---|---|---|
| **LinkedIn Jobs** | Privé | `mcp__mcp-linkedin__execute-request` — POST `/api/v1/linkedin/search` (cf. [[linkedin-search]]) |
| **Welcome to the Jungle** | Privé | Playwright → `welcometothejungle.com/fr/jobs` (cf. [[welcometothejungle-search]]) |
| **choisirleservicepublic.gouv.fr** | Public (FP) | Playwright (cf. [[choisirleservicepublic-search]]) |
| **LinkedIn Posts** | Privé (best-effort) | `mcp__mcp-linkedin__execute-request` — POST `/api/v1/linkedin/search` category:posts (cf. [[linkedin-search]]) |

Ne se limiter à une seule plateforme que si l'utilisateur le précise explicitement. Consolider toutes les offres brutes avant de scorer (dédoublonnage par URL vs `candidatures.json`).

## Etat avant de lancer

Toujours commencer par lire l'etat du tracking :

```bash
cd /home/francoispina/git_projects/postuler-gouv
python3 scripts/manage_candidatures.py stats
```

Et lister les URLs deja vues pour exclusion :

```bash
python3 -c "import json; d=json.load(open('candidatures.json')); print(len(d), 'urls connues'); [print(' -', o['url']) for o in d]"
```

### Dedoublonnage par ENTREPRISE (obligatoire, pas seulement par URL)

Le filtrage par URL ne suffit PAS : une meme entreprise peut publier plusieurs offres
(URLs differentes) et un process peut deja etre en cours. **Toujours faire un second
passage par nom d'employeur normalise**, et ALERTER l'utilisateur (sans postuler) si
l'entreprise a deja une candidature, surtout avec statut `entretien` /
`candidature prête` / process en cours.

```bash
# Lister les entreprises deja candidatees + leur statut (referentiel anti-doublon)
python3 -c "import json; d=json.load(open('candidatures.json')); [print(o.get('statut','?'),'|',o.get('employeur','')) for o in sorted(d,key=lambda o:o.get('employeur','').lower())]"
```

Avant de proposer/generer/deposer une offre, comparer son employeur (normalise :
minuscules, sans suffixe juridique) a cette liste. Si match → **ne pas postuler sans
prevenir** ; montrer le poste et le statut existant. Why : le 2026-06-15, j'allais
faire repostuler chez UpSlide (offre Recruitee) alors qu'une candidature UpSlide etait
deja **en entretien** (URL LinkedIn differente) — risque de retomber sur la meme RH avec
un process en cours. Cf. [[feedback-dedoublonnage-par-entreprise]].

## Mode "lancer" (debut de session)

Quand l'utilisateur demande de lancer la recherche sans plus de precision :

1. Demander : **page N**, **mots-cles**, **seuil agent** (defaut : page 1, "ia", seuil 6)
2. Recuperer les offres de la page via Playwright (`browser_navigate` + `browser_evaluate` cf. skill `choisirleservicepublic-search`)
3. Filtrer les URLs deja dans `candidatures.json`
4. Pass 1 keyword : `python3 scripts/score.py --seuil 4`
5. Pour chaque offre passant pass 1, enrichir avec la description complete (urllib + regex sur `Vos missions` / `Profil recherche`)
6. Pass 2 Sonnet 4.6 : `python3 scripts/score_agent.py`
7. Trier par `score_agent` decroissant
8. Presenter un tableau Markdown a l'utilisateur :
   - Score | Poste | Employeur | Lieu | Email | Raison
   - Indiquer pour chaque si la candidature passe par **email** (mailto: trouve) ou **portail** (formulaire externe)
9. **STOP** : demander a l'utilisateur de valider quelles offres traiter (toutes >=N, top K, selection manuelle...)

## Mode "poursuivre" (reprise de session)

Quand l'utilisateur demande de reprendre / continuer :

1. Lire `candidatures.json` et identifier l'etat :
   - Combien postulees / candidature prête / à postuler / refusees
   - Quelle est la derniere page traitee (deduire des URLs)
2. Proposer les options en respectant le contexte :
   - **Traiter les "à postuler"** restantes (generer lettre+CV+draft pour celles qui n'ont pas de PDF)
   - **Passer a la page suivante**
   - **Generer les drafts manquants** pour les "candidature prête"
   - **Stats / vue d'ensemble**

## Methodes de candidature observees

Les offres FP ne passent pas toutes par email. Verifier toujours via `urllib + regex` sur la section "Personnes a contacter" :

| Cas | Action |
|---|---|
| **Email mailto: present** | Pipeline complet : lettre + CV + draft Gmail via `scripts/create_draft.py` |
| **Email dans le texte** (sans mailto:) | Idem : pipeline complet, l'email est dans `Personnes a contacter` |
| **Bouton « Postuler » natif CSP** (aucun lien externe sur la page) | Depot sur le formulaire `/candidature/...` de choisirleservicepublic. Upload automatisable APRES auth (cf. section *Depot natif CSP*). **NE PAS** creer de draft Gmail. |
| **Lien « Postuler sur le site employeur »** (Workday, Greenhouse, Lever, Softgarden, Salesforce, Taleo, WTTJ, etc.) | ATS externe, **un compte par plateforme**. Claude navigue, attend le login de l'utilisateur, puis **remplit tous les champs** (informations personnelles, upload CV + lettre, questions de présélection). Seul le **clic final « Envoyer »** est laissé à l'utilisateur. Voir section *Dépôt ATS externe*. **NE PAS** créer de draft Gmail. |
| **Redirection vers `/offre-depubliee/`** | Offre retiree, plus candidatable : classer `refusé` dans le tracker, ne rien envoyer. |

Detecter le canal via le bouton/lien d'action sur la page : texte exact `Postuler` (BUTTON, natif) vs `Postuler sur le site employeur` (A, externe avec `href`) vs URL finale `/offre-depubliee/`.

## Dépôt ATS externe (Workday, Greenhouse, Lever, Softgarden, etc.)

Pour **tout ATS externe** (hors FranceConnect) : Claude gère la navigation et le remplissage complet.

1. `browser_navigate` vers l'URL de candidature (depuis `apply_url` LinkedIn, ou lien de l'offre).
2. **Auth = handoff manuel.** Si la page demande un login : rendre la main à l'utilisateur, attendre sa confirmation « connecté ». Cookies persistants : 1 seul login par session par plateforme.
3. Session active → Claude remplit **tous les champs** du formulaire :
   - Informations personnelles (nom, prénom, email, téléphone, ville) depuis `profil_linkedin.md`
   - Upload CV via `browser_file_upload` sur le champ dédié
   - Upload lettre de motivation de même
   - **Questions de présélection factuelles** (salaire, préavis, mobilité, télétravail, autorisation de travail, langues) : lire depuis `candidature_prefs.py`. Si `MissingFactError` → signaler à l'utilisateur, NE PAS inventer.
   - **Questions libres/motivationnelles** : rédiger depuis `profil_linkedin.md` + contenu de la lettre générée, cohérent avec la lettre ; l'utilisateur relit.
4. Cocher « Utiliser uniquement pour cette candidature » si présente ; laisser le consentement RGPD obligatoire à l'utilisateur.
5. **Snapshot avant envoi** : `browser_snapshot()` pour que l'utilisateur voie le formulaire complété.
6. **Clic final « Envoyer » / « Submit » laissé à l'utilisateur** (action irréversible). À sa confirmation : `update-status <url> "postulé"`.

**Exception :** FranceConnect (impots.gouv.fr) reste un handoff complet — ne jamais saisir ces identifiants (cf. [[feedback-franceconnect-handoff]]).

## Depot natif CSP (post-FranceConnect)

Quand le canal est **Bouton « Postuler » natif CSP** : le depot du formulaire est automatisable, mais **pas l'authentification**.

1. `browser_navigate` vers l'offre, fermer le bandeau cookies, cliquer le bouton dont le texte est exactement « Postuler ».
2. **Auth = handoff manuel OBLIGATOIRE.** L'auth passe par FranceConnect → souvent impots.gouv.fr (numero fiscal + mot de passe). **Ne jamais saisir, stocker (`.env` inclus) ni manipuler ces identifiants** ; FranceConnect bloque l'automatisation. Rendre la main a l'utilisateur, attendre sa confirmation « connecté » (cf. [[feedback-franceconnect-handoff]]).
3. Session active → URL `/candidature/...`, profil pre-rempli (nom, prenom, CP, tel). Joindre les 2 PDF (clic input → `browser_file_upload`, ordre **CV puis lettre**) :
   - CV → input `#form-apply-cv_files`
   - Lettre → input `#form-apply-motivation_letter_files`
4. Verifier : 2 fichiers attaches + bouton « Envoyer ma candidature » actif (les champs requis vides detectes appartiennent aux formulaires dormants connexion/inscription, pas a la candidature).
5. **Clic final « Envoyer ma candidature » laisse a l'utilisateur** (action irreversible). A sa confirmation : `update-status <url> "postulé"`.
6. Session CSP persistante : les offres natives suivantes ne redemandent pas FranceConnect (sauf expiration).

## Source WTTJ (secteur privé)

Découverte via le skill [[welcometothejungle-search]]. Pipeline :

1. Découverte WTTJ → lignes JSON `source=wttj, secteur=prive`.
2. Dédoublonnage vs `candidatures.json` (par URL).
3. Pass 1 : `python3 scripts/score.py --seuil 4 --secteur prive`
4. Description complète via Playwright (cf. welcometothejungle-search).
5. Pass 2 (parallèle) : tableau JSON sur stdin →
   `python3 scripts/score_agent_batch.py --secteur prive --workers 8`
   (offre en échec → `score_agent=-1`, lot continu, sortie triée).
   1 offre isolée : `score_agent.py`.
6. Tri, présentation, STOP (sélection utilisateur).
7. Génération : `python3 scripts/generate_letter.py --registre prive '<offre_json>'`
   puis **passe de relecture orthographique** sur lettre.md + cv.md avant tout
   dépôt (cf. `generate-candidature` étape 2bis : corriger orthographe/grammaire/
   accents, **ne pas toucher** acronymes/noms propres/termes techniques).
8. Dépôt handoff WTTJ (ci-dessous).
9. Tracker : statut + `source=wttj`, `secteur=prive`.

### Dépôt handoff WTTJ

1. `browser_navigate` vers l'offre → bouton « Postuler ».
2. **Login = handoff manuel.** Non connecté → redirection `/authenticate/signin`.
   L'utilisateur se connecte lui-même, confirme « connecté ». Cookies
   persistants : 1 seul login par session (cf. [[feedback-franceconnect-handoff]]
   pour la philosophie handoff).
3. Re-navigation vers l'offre, clic « Postuler » (actif) → modale.
4. Remplissage via `[data-testid="apply-form-field-*"]` :
   `firstname/lastname/email` pré-remplis (laisser tels quels), `phone`,
   `subtitle` (poste actuel), `cover_letter` (texte de la lettre `.md`),
   upload CV via le bouton « Importer un fichier » → `browser_file_upload`.
5. Cocher « Utiliser uniquement pour cette candidature » si présente ; laisser
   le consentement RGPD à l'utilisateur (cf. [[feedback-ats-use-once-checkbox]]).
6. **Questions de présélection :**
   - Factuelles (salaire, disponibilité, préavis, mobilité, télétravail,
     autorisation de travail, langues) : `python3 -c "import sys;
     sys.path.insert(0,'scripts'); import candidature_prefs as c;
     print(c.get_fact('<cle>'))"`. Si `MissingFactError` : signaler la
     question précise à l'utilisateur, NE PAS inventer.
   - Libres/motivationnelles : rédiger depuis `profil_linkedin.md` + l'offre,
     cohérent avec la lettre ; l'utilisateur relit avant envoi.
7. **Clic « J'envoie ma candidature ! » par l'utilisateur** (irréversible).
   À confirmation : `update-status <url> "postulé"`.

Canal : **toujours** handoff WTTJ pour `source=wttj` (jamais d'email / draft Gmail).

## Source LinkedIn (secteur privé)

Découverte via le skill [[linkedin-search]]. Pipeline (canal Jobs) :

1. Découverte LinkedIn Jobs → lignes JSON `source=linkedin, secteur=prive`.
2. Dédoublonnage vs `candidatures.json` (par URL).
3. Pass 1 : `python3 scripts/score.py --seuil 4 --secteur prive`
4. Description complète via `GET /api/v1/linkedin/jobs/{id}` (cf. linkedin-search).
5. Pass 2 (parallèle) : agréger les offres en **tableau JSON** sur stdin →
   `python3 scripts/score_agent_batch.py --secteur prive --workers 8`
   (≈ latence d'1 appel au lieu de N×20 s ; offre en échec → `score_agent=-1`,
   le lot continue ; sortie déjà triée). 1 offre isolée : `score_agent.py`.
6. Tri, présentation, STOP (sélection utilisateur).
7. Génération : `python3 scripts/generate_letter.py --registre prive '<offre_json>'`
   puis **passe de relecture orthographique** sur lettre.md + cv.md avant tout
   dépôt (cf. `generate-candidature` étape 2bis : corriger orthographe/grammaire/
   accents, **ne pas toucher** acronymes/noms propres/termes techniques).
8. Dépôt selon le **canal réel de l'offre** :
   - **Email de candidature fourni** (ex. post « candidatures à `x@y.fr` »,
     ATS qui n'est qu'un mailto) → poursuivre le workflow comme en FP :
     `scripts/create_draft.py --to <email> --subject … --body <court> --attach
     lettre.pdf --attach cv.pdf --save-to-candidature <url>` (dry-run d'abord).
     Le **brouillon Gmail n'est pas envoyé** : l'utilisateur relit et clique
     « Envoyer » (handoff). Statut reste `candidature prête` + `gmail_draft_id`
     stocké ; → `postulé` à la confirmation d'envoi.
   - **Sinon** (Easy Apply LinkedIn, ATS web, formulaire) → dépôt ATS complet :
     naviguer vers l'URL, handoff login, **remplir tous les champs**, clic final
     par l'utilisateur (cf. section *Dépôt ATS externe*). Pas de draft Gmail.
   « Jamais d'email » ne vaut que faute de canal email — un email de
   candidature explicite **doit** être exploité via brouillon Gmail.
9. Tracker : statut + `source=linkedin`, `secteur=prive`.

Canal **Posts** : hors pipeline automatisé. `linkedin-search` produit
`linkedin-posts-AAAA-MM-JJ.md` à trier manuellement. Promotion manuelle vers
le canal Jobs ; si le post fournit un email de candidature, dépôt = brouillon
Gmail (envoi final utilisateur), sinon handoff message LinkedIn/lien.

## Scan careers employeur (optimisation "login amorti")

Principe (validé en prod le 2026-06-20) : le coût d'une candidature, c'est surtout
**franchir le login/compte de l'ATS**. Une fois dedans, le marginal est faible.
Donc quand on traite une offre via le site careers d'un employeur, **scanner ce
site pour ses autres postes pertinents** : on amortit le login ET on capte les
**offres exclusives au site careers** que le pipeline LinkedIn ne voit pas (beaucoup
d'employeurs ne publient pas tout sur LinkedIn). Exemple réel : le scan Deloitte a
révélé un "Manager AI Expert" à **Paris La Défense** alors que LinkedIn ne remontait
que la version **Grenoble** (qu'on allait écarter pour cause de mobilité) + un
"Manager Data Scientist IDF" inédit. Criteo (pure-player) : scan = 0 → confirme le tri.

Garde-fous (sinon ça se retourne contre le candidat) :
1. **Filtrer, pas déposer en masse.** Garder le scoring (pertinence + mobilité IDF/remote).
   Cibler **1-2 postes max par employeur** : postuler à 4 postes chez le même recruteur
   décrédibilise.
2. **Réserver aux employeurs à fort volume** : cabinets/ESN (Deloitte, Wavestone, Sia)
   et grands groupes (Accor, Criteo). Un pure-player avec 1 seul poste data → scan inutile.
3. **Dédoublonner** par employeur+titre vs `candidatures.json` avant de proposer.

### Tri des ATS — automatisable vs handoff (RETOUR D'EXP. 2026-06-20)

| ATS / plateforme | Dépôt | Automatisable ? |
|---|---|---|
| **SmartRecruiters** (`jobs.smartrecruiters.com/oneclick-ui`) | candidature directe, pas de compte | ✅ OUI (identité + ville autocomplete + CV + message + questions screening). Dropdowns custom = sélection **au clavier** (clic → `type` → `Enter`), pas au clic JS. |
| **Teamtailor** (`careers.<employeur>` ex. iAdvize) | candidature directe « Je postule ! » | ✅ OUI (champs `candidate[...]`, file inputs CV/lettre, questions custom) |
| **collective.work** | parcours connecté (Apply → questions ProseMirror → Submit + confirm) | ✅ OUI une fois le profil finalisé ; éditeurs riches = `el.focus()` + `keyboard.insertText` |
| **Workday** (`*.myworkdayjobs.com`) | compte candidat obligatoire + 6 étapes + menus hiérarchiques custom | ⚠️ **Faisable mais laborieux** (handoff login pour créer le compte). Astuces validées 2026-06-20 : (1) **menus/dates : VRAIES interactions** — `getByRole(option).click()` et `page.keyboard.type` ; `setNativeValue`/clic JS n'enregistrent PAS le state → l'étape ne valide pas. (2) **Champ « Établissement » (référentiel async)** : `fill` renvoie toujours "Aucun article" ; il faut `el.focus()` puis **frappe clavier LENTE** (`keyboard.type`, delay ~130) **+ attendre 3 s** que le référentiel charge ; si l'école absente, taper « Autre ». (3) Dates hors viewport : `el.scrollIntoView()+focus()` puis `keyboard.type` (clic Playwright échoue "outside viewport"). (4) **2e poste du même employeur : « Utiliser ma dernière candidature »** reporte tout (gros gain) — ne rester qu'à recompléter source + établissement + questions. |
| **Welcome to the Jungle** | login requis | handoff login (cf. section WTTJ) |
| **Free-work** (`free-work.com`, missions freelance) | login requis (OAuth LinkedIn ok), formulaire simple : MESSAGE (2000 car.) + 1 SEUL « document additionnel » | ✅ OUI après handoff login. Mettre le **CV adapté en PJ** et la **lettre condensée dans MESSAGE** (le « CV partagé » CVthèque part automatiquement en plus). Piège upload : « Parcourir… » crée l'input file à la volée et appelle `.click()` (sélecteur natif bloquant) → **patcher `HTMLInputElement.prototype.click`** en JS pour capturer l'input, l'ancrer au DOM, puis `file_upload` dessus ; « Envoyer le document » l'ajoute à la bibliothèque, puis sélectionner la vignette + « Joindre le document ». Validé 2026-07-27 (3 dépôts). |
| **LinkedIn Easy Apply** | sur linkedin.com | ❌ web LinkedIn proscrit → **clic « Easy Apply » par François** |

Règle : tenter l'auto sur SmartRecruiters/Teamtailor/collective ; **handoff direct** sur
Workday et Easy Apply (ne pas s'acharner). Pour SmartRecruiters, le bloc cookies se
refuse en JS, et la ville (`combobox City`) exige de **sélectionner l'option**, pas juste
taper (sinon `aria-invalid` reste true → "Veuillez indiquer votre lieu de résidence").

## Pieges connus a eviter

1. **Heredoc Bash quote** : ne PAS utiliser `<<'EOF'` / `<<'PYEOF'`. Ecrire le code Python dans un `.py` temporaire et l'executer (cf. [[feedback-no-quoted-heredoc]]).
2. **Email tronque par regex laxiste** : utiliser le pattern `[\w.+-]+@[\w.-]+\.[a-z]{2,}(?:\.[a-z]{2,})?` pour capter les TLDs composes comme `.gouv.fr`.
3. **Doublons d'URLs** dans la pagination : 2 offres avec le meme titre mais des references differentes ont des URLs distinctes, ne pas confondre avec un vrai doublon.
4. **Offre "Deja vue"** marquee par le site : c'est un marker UI, l'URL est neanmoins dans `candidatures.json` (a verifier).
5. **Body Gmail = lettre dupliquee** : NE PAS utiliser `--body-file <lettre.md>`. Le body Gmail doit etre court (4-5 lignes) ; la lettre complete est en PJ (cf. skill `generate-candidature`).
6. **Coordonnees obsoletes du LinkedIn** : profil source dit Toulouse + free.fr, mais [[user-coordonnees]] dit Saint-Germain-en-Laye + francois@deers.fr. Le `profil_linkedin.md` a deja ete corrige, mais verifier que les nouvelles entrees ne reintroduisent pas l'erreur.
7. **Terminologie ML francaise** : cf. [[feedback-terminologie-fr-ml]]. "modeles de langage" (pas "de langue"), etc.
8. **Identifiants FranceConnect / impots.gouv.fr** : jamais dans `.env`, jamais manipules. Auth = handoff manuel, clic d'envoi final par l'utilisateur (cf. [[feedback-franceconnect-handoff]]).
9. **Statut tracker accentue** : la valeur fonctionnelle est `"postulé"` / `"refusé"` (accents) — `update-status` ajoute `date_postulation` sur `"postulé"` exactement.
10. **Case de portee ATS externe** : cocher « Utiliser uniquement pour cette candidature » (ou equivalent) si presente ; ne PAS cocher a sa place le consentement RGPD obligatoire (cf. [[feedback-ats-use-once-checkbox]]).

## Couts / latences indicatifs

- **Pass 1 keyword (10 offres)** : instantane
- **Fetch descriptions urllib (10 offres)** : ~5-15 s
- **Pass 2 Sonnet 4.6 (10 offres)** : ~3-4 min (sequentiel, ~20s/offre)
- **Generation Opus 4.7 (1 lettre + 1 CV adapte)** : ~50-60 s par offre
- **Total page 1 (10 offres scorees + top 3 generations + drafts)** : ~10-15 min

## Workflow ideal (page 1 a 12)

Une page = 20 offres. Strategie recommandee pour ne pas exploser le cout Opus :

1. Toutes pages : scoring pass 1 + pass 2 (rapide, ~3 min/page)
2. Generation lettre+CV : **uniquement** pour offres avec `score_agent >= 7`
3. Drafts Gmail : **uniquement** pour offres avec email direct
4. Reporter les `score_agent == 6` (cas ambigus) a un round suivant si bande passante

## Commandes utiles

```bash
# Stats actuelles
python3 scripts/manage_candidatures.py stats

# Liste filtree
python3 scripts/manage_candidatures.py list --statut "à postuler"

# Marquer postule
python3 scripts/manage_candidatures.py update-status "<url>" "postulé"

# Dry-run draft Gmail (sans envoyer)
python3 scripts/create_draft.py --dry-run --to ... --subject ... --attach ...
```
