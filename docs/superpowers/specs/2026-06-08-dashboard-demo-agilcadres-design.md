# Dashboard de démo Agil'Cadres — Design

**Date :** 2026-06-08
**Auteur :** François Pina (via Claude)
**Statut :** Validé en brainstorming, en attente de relecture spec

## Contexte et objectif

François a un rendez-vous avec **Agil'Cadres** (dispositif France Travail d'accompagnement
de cadres en recherche d'emploi, opéré par des consultants spécialisés). Objectif de la démo :
**pitcher un outil** — proposer à la structure d'adopter / co-construire cet assistant IA de
recherche d'emploi pour ses membres.

Le livrable est un **dashboard web cliquable en local**, aux couleurs Agil'Cadres, qui sert de
**vitrine du workflow agentique** (veille → scoring → lettre + CV adaptés → dépôt ATS → suivi).
Le dashboard n'est pas le produit : il est la preuve visuelle qu'un moteur tourne derrière.

## Décisions validées (brainstorming)

| Sujet | Décision |
|-------|----------|
| Format | App web cliquable en local (pas de slides, pas de maquette figée) |
| Layout | **A — Tableau de pilotage** (KPI en bandeau + entonnoir + flux d'activité) |
| Données | **Vraies données du repo** (`candidatures.json`, `history.md`), choix assumé par l'utilisateur malgré l'exposition de tiers nommés |
| Branding | Identité Agil'Cadres réelle (logo + palette officielle) |
| Tech | **Générateur Python → HTML autoportant** (option A) |
| Interactivité | Statique mais soigné (pas de filtres complexes en v1) |

### Note confidentialité (tracée)

L'utilisateur a explicitement choisi d'afficher les données brutes, **noms de recruteurs et
refus nominatifs compris**, après que le risque RGPD/image (donnée personnelle de tiers non
consentants) a été soulevé deux fois. Décision assumée. Le générateur ne masque donc rien par
défaut. Si l'utilisateur change d'avis, un mode anonymisé pourra être ajouté ultérieurement
(non prévu en v1).

## Identité visuelle Agil'Cadres

- **Logo :** `https://cdn-assets.inwink.com/c84429ff-1c15-f011-aaa7-6045bd9d3cdc-public/assets/pictures/appicon.png`
  (cercle bleu nuit, « A'C », apostrophe-flèche corail, « C » turquoise). Copie locale :
  `.scratch/agilcadres/logo.png` — à intégrer dans `assets/` pour autonomie hors-ligne.
- **Palette officielle** (extraite du logo) :
  - Bleu nuit (primaire) : `#213455`
  - Turquoise (secondaire) : `#76C3B1`
  - Corail (accent) : `#DD6972`
  - Blanc / fond clair : `#FFFFFF` / `#F4F6F9`
- **Source du site :** https://www.agilcadres.fr/

## Architecture technique

### Vue d'ensemble

Un script Python autonome lit les fichiers de données du repo, calcule les métriques, et
**génère un unique fichier `dashboard.html` autoportant** (CSS inline, données inline en JSON,
logo encodé en base64 ou copié en local). Ce fichier est **double-cliquable** : il s'ouvre dans
n'importe quel navigateur sans serveur ni dépendance, ce qui le rend robuste le jour J et
portable sur n'importe quel poste.

```
candidatures.json ─┐
history.md ────────┼─→  build_dashboard.py  ─→  dashboard.html (autoportant)
logo Agil'Cadres ──┘         │
                             ├─ charge & parse les données
                             ├─ calcule les métriques (KPI, entonnoir, secteurs, refus)
                             ├─ rend un template HTML (string Python ou Jinja-like simple)
                             └─ écrit dashboard.html
```

### Composants (unités à responsabilité unique)

1. **`load_data()`** — lit `candidatures.json` (+ `history.md` pour le flux d'activité).
   Dépend de : fichiers du repo. Retour : liste de candidatures normalisées + événements.

2. **`compute_metrics(candidatures)`** — calcule les agrégats. Pur, testable en isolation.
   Retour : un dict de métriques (voir « Métriques » ci-dessous).

3. **`categorize_refusals(candidatures)`** — classe les 62 « refusé » en 3 paniers
   (voir « Traitement des refus »). Pur, testable.

4. **`render_html(metrics, brand)`** — produit la chaîne HTML autoportante à partir des
   métriques et de la charte. Dépend de : template + palette. Aucun accès disque hors écriture.

5. **`main()`** — orchestration : load → compute → render → write `dashboard.html`.

Emplacement : `scripts/build_dashboard.py` (cohérent avec l'outillage Python existant du repo).
Sortie : **un seul fichier `dashboard.html` à la racine**, logo embarqué en base64 (pas de
fichier annexe), pour garantir un livrable double-cliquable et portable.

### Métriques affichées

Calculées depuis `candidatures.json` (130 entrées au 2026-06-08) :

- **Offres analysées** : nombre total d'entrées (130).
- **Candidatures déposées** : entrées avec `date_postulation` renseignée (80).
- **Entretiens décrochés** : entrées `statut == "entretien"` (5).
- **Score pertinence moyen** : moyenne de `score_agent` quand présent (~7,1/10).
- **Temps estimé gagné** : `nb_déposées × 1h30`, affiché **explicitement comme estimation**
  avec l'hypothèse en infobulle (« ~1h30 de rédaction lettre + adaptation CV + dépôt par
  candidature, sinon manuel »). Défendable si challengé.
- **Répartition secteur** : public vs privé (36 / 94), via heuristique URL/champ `secteur`.

### Traitement des refus (honnêteté)

Le champ `raison` contient majoritairement la **justification de scoring**, pas la cause de
refus. Les 62 « refusé » sont donc un panier hétérogène. Le générateur les classe en 3
catégories par détection de mots-clés sur `raison_refus`, `date_refus`, `raison`, `notes` :

- **Refus employeur** : présence d'un vrai signal (« Refus employeur », « via GestMax »,
  email employeur, `date_refus` renseignée).
- **Décliné par le candidat** : signaux côté candidat (« Refusé par le candidat »,
  « rédhibitoire », localisation incompatible, « equity », « non rémunéré »).
- **Sans suite / retirée** : le reste (auto-classé, offre probablement dépubliée, cause non
  renseignée).

Le dashboard n'affiche **jamais** un « 62 refus » brut en KPI : il montre la ventilation, ce qui
est à la fois plus exact et plus avantageux pour l'image.

## Mise en page (layout A validé en maquette)

Ordre vertical :

1. **Bandeau de marque** : logo + « Agil'Cadres · Recherche d'emploi augmentée par l'IA » +
   sous-titre période de campagne + badge « données réelles ».
2. **Bandeau de 5 KPI** : offres analysées · déposées · entretiens · score moyen · temps gagné.
3. **Ligne à 2 colonnes** : entonnoir de conversion (gauche) | donut public/privé (droite).
4. **Carte flux d'activité** : derniers événements réels (entretiens, dépôts, scans).
5. **Pied** : « Propulsé par Claude · Démo François Pina ».

Palette et composants conformes à la maquette validée
(`.superpowers/brainstorm/.../design-v1.html`).

## Gestion des erreurs

- **Fichier de données manquant ou JSON invalide** : le script échoue avec un message clair
  (`candidatures.json introuvable / illisible`) plutôt que de produire un HTML cassé.
- **Champs absents** : `compute_metrics` utilise des accès défensifs (`x.get(...) or défaut`),
  cohérent avec les conventions du repo (cf. `dateRange` LinkedIn).
- **Logo hors-ligne** : le logo est embarqué (base64 ou copie locale) pour que le dashboard
  s'affiche sans réseau le jour de la démo.
- **Division par zéro** (score moyen, taux) : gardes explicites si 0 candidature.

## Stratégie de test

- **Tests unitaires `compute_metrics`** : sur un petit jeu de candidatures fictif, vérifier
  comptes, moyenne de score, taux de conversion, gardes (liste vide).
- **Tests unitaires `categorize_refusals`** : vérifier que les 3 paniers sont correctement
  attribués sur des cas représentatifs (refus employeur / candidat / sans suite).
- **Test de génération** : `main()` produit un `dashboard.html` non vide, contenant les KPI
  attendus (assertions sur des chaînes clés).
- **Vérification manuelle** : ouvrir le fichier généré dans un navigateur et contrôler le rendu.

## Hors périmètre (v1)

- Filtres interactifs, drill-down au clic, tri.
- Mode anonymisé / toggle démo (l'utilisateur a tranché « données brutes »).
- Démo live du workflow de génération (option C écartée).
- Déploiement web / hébergement (le fichier reste local).
