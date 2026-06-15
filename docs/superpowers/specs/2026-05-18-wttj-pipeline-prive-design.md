# Spec — Pipeline candidatures Welcome to the Jungle (secteur privé)

Date : 2026-05-18
Statut : validé (brainstorming), à transformer en plan d'implémentation

## Objectif

Étendre le workspace de candidature (aujourd'hui centré sur la fonction publique
via choisirleservicepublic.gouv.fr) à une nouvelle source : **Welcome to the
Jungle (WTTJ)**, pour des offres **IA/tech du secteur privé**, en réutilisant au
maximum le pipeline existant.

Intention utilisateur : découvrir large des offres IA/tech privées sur WTTJ →
scorer (registre privé) → générer lettre + CV adaptés → **dépôt assisté**
(handoff login WTTJ + remplissage de la modale par l'agent, clic d'envoi final
par l'utilisateur).

## Décision d'architecture

**Approche retenue : étendre le pipeline existant, paramétré par secteur**
(vs pipeline privé parallèle, vs API Algolia). Réutilise ~80 % de l'existant
(scoring 2 passes, tracker unique, génération Opus, handoff WTTJ déjà validé sur
l'offre ANSSI le 2026-05-18). N'ajoute qu'un axe « secteur » + une source.

## Composants

### Nouveau skill `welcometothejungle-search`
`.claude/skills/welcometothejungle-search/SKILL.md`, calqué sur
`choisirleservicepublic-search` :
- Construction de l'URL de recherche WTTJ
  (`welcometothejungle.com/fr/jobs?query=…&aroundQuery=…` + filtres).
- Pagination.
- Extraction des cartes (titre, entreprise, lieu, contrat, URL) via Playwright
  `browser_evaluate` (page SPA Algolia côté client).

### Scripts existants étendus (pas dupliqués)
- `scripts/score.py`, `scripts/score_agent.py` : nouveau paramètre
  `--secteur public|prive` (défaut `public`).
  - `prive` : liste de mots-clés élargie IA/tech (LLM, MLOps, AI, data,
    plateforme…) + prompt agent variant (fit privé : séniorité vs marché,
    domaine IA, télétravail, scale-up/grand groupe — pas de grille statutaire
    FP A/A+/localisation FP). `profil_linkedin.md` reste la vérité terrain.
- `generate-candidature` : mode `--registre prive`.
  - Variante de prompt lettre : registre entreprise (accroche, proposition de
    valeur, ton direct, signature simple ; pas de « Madame, Monsieur …
    considération distinguée »).
  - Logique d'adaptation CV **réutilisée à l'identique**.

### Nouveau composant `candidature_prefs`
Fichier de préférences **`candidature_prefs.json`** (format JSON, cohérent avec
`candidatures.json` et l'outillage `manage_candidatures.py`) — vérité terrain
pour les **faits non présents dans `profil_linkedin.md`**, consommé à l'étape
dépôt pour répondre aux questions de présélection factuelles :
- prétention salariale (fourchette)
- disponibilité / préavis
- mobilité & télétravail accepté
- autorisation de travail (nationalité/UE)
- langues + niveaux
- (optionnel) permis / mobilité géographique

Rempli une fois par l'utilisateur. Resservira aussi en FP. Le pipeline **échoue
explicitement** si un fait requis manque (jamais d'invention).

### Tracker
`candidatures.json` gagne 2 champs : `source` (`csp|wttj`) et `secteur`
(`public|prive`). `manage_candidatures.py` : remplit ces champs à l'ajout ;
`list`/`stats` filtrables par source/secteur. Anti-doublon toujours par URL
(URLs WTTJ distinctes des CSP).

### Orchestrateur
`lancer-recherche-fp` : branche WTTJ ajoutée (découverte → score
`--secteur prive` → génération `--registre prive` → dépôt handoff). Un seul
tracker, un seul orchestrateur.

## Flux de données

```
URL recherche WTTJ → Playwright extrait les cartes
  → dédoublonnage vs candidatures.json (par URL)
  → Pass 1 keyword (liste « prive »)
  → fetch description complète de l'offre (Playwright, page SPA WTTJ)
  → Pass 2 agent (prompt « prive »)
  → tri par score → tableau présenté → STOP (sélection utilisateur)
  → generate-candidature --registre prive (lettre + CV PDF)
  → dépôt handoff WTTJ (1 login/session, modale par offre)
  → update tracker (source=wttj, secteur=prive, statut)
```

### Différences public vs privé

| Étage | Public (actuel) | Privé (nouveau) |
|---|---|---|
| Mots-clés pass 1 | liste FP IA | liste élargie IA/tech |
| Prompt agent pass 2 | grille FP (A/A+, localisation FP, souveraineté) | fit privé (séniorité marché, domaine IA, télétravail, type société) |
| Lettre | formelle FP | registre entreprise |
| CV | adaptation par offre | identique |
| Canal dépôt | email / natif CSP / ATS | toujours handoff WTTJ (jamais email) |

## Dépôt handoff WTTJ

Sous-procédure codifiée dans `lancer-recherche-fp` (validée sur ANSSI le
2026-05-18) :
1. `browser_navigate` vers l'offre → bouton « Postuler ».
2. **Login = handoff** : si non connecté, WTTJ redirige vers
   `/authenticate/signin`. L'utilisateur se connecte lui-même → confirme
   « connecté ». Cookies persistants (1 login/session).
3. Re-navigation → bouton « Postuler » actif → clic → modale.
4. Remplissage via `[data-testid="apply-form-field-*"]` :
   `firstname/lastname/email` pré-remplis profil WTTJ (laissés tels quels),
   `phone`, `subtitle` (poste actuel), `cover_letter` (texte lettre), upload CV
   via « Importer un fichier ».
5. Case « Utiliser uniquement pour cette candidature » cochée si présente ;
   consentement RGPD laissé à l'utilisateur.
6. **Clic « J'envoie ma candidature ! » par l'utilisateur** (irréversible) →
   à confirmation, tracker `postulé`.

### Questions de présélection

| Type | Réponse |
|---|---|
| Factuelles/chiffrées (salaire, disponibilité/préavis, mobilité/télétravail, autorisation de travail, langues) | Depuis `candidature_prefs`. Si non couvert par prefs ni `profil_linkedin.md` → signalé précisément, pas d'invention |
| Libres/motivationnelles | Rédigées depuis `profil_linkedin.md` + offre (moteur Opus, cohérent avec la lettre), relues par l'utilisateur avant clic final |

## Gestion d'erreurs

| Cas | Action |
|---|---|
| Offre 404 / retirée employeur | classer `refusé` (note : offre retirée) |
| Login WTTJ expiré en cours de session | re-handoff |
| Structure modale changée (testid absents) | échec explicite, alerte utilisateur, pas de soumission à l'aveugle |
| Anti-bot / rate-limit WTTJ sur la découverte | pagination modérée + délais ; option future : API Algolia |
| Doublon inter-sources | dédoublonnage par URL (WTTJ ≠ CSP) |

## Tests

| Composant | Test |
|---|---|
| Skill `welcometothejungle-search` | Test de récupération par sous-agent (RED→GREEN) : construire l'URL de recherche + extraire une carte |
| `score_agent --secteur prive` | Sanity sur 2 offres échantillon (1 fort fit, 1 faible) → scores cohérents |
| `generate-candidature --registre prive` | Génère 1 lettre privée → revue de ton par l'utilisateur |
| `candidature_prefs` | Schéma minimal documenté ; échec explicite si fait requis manquant |
| Dépôt handoff + présélection | Validé manuellement sur ANSSI ; rejoué sur 1 offre privée réelle en dry-run complet avant passage à l'échelle |

## Déploiement progressif

1. Skill découverte + `candidature_prefs` + extension tracker → tester
   découverte seule (aucune candidature).
2. Scoring `prive` → valider sur une page de résultats réelle.
3. `--registre prive` → générer 1 lettre, revue de ton.
4. **1 offre privée de bout en bout** (découverte → score → docs → handoff →
   dépôt) avant de scaler.
5. Passage à l'échelle seulement après ce dry-run validé.

## Hors scope (YAGNI)

- API Algolia WTTJ (optimisation future de la seule découverte si Playwright
  lent).
- Auto-submit (le clic d'envoi final reste toujours utilisateur).
- Refonte du CV pour le privé (seul le registre de la lettre change).
- Réponses factuelles inventées (jamais — toujours `candidature_prefs` ou
  signalement).

## Références

- Skill existant : `.claude/skills/lancer-recherche-fp/SKILL.md`
- Skill existant : `.claude/skills/choisirleservicepublic-search/SKILL.md`
- Mémoires liées : `feedback-franceconnect-handoff`,
  `feedback-ats-use-once-checkbox`
