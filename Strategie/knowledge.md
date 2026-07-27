# Stratégie de candidature

## Positionnement

**Double posture :** Architecte IA (infra souveraine, LLM on-premise, MLOps) + Formateur (ROI mesurable, conduite du changement, Codir). 25 ans d'ingénierie (aérospatial → numérique → IA).

**Phrase clé :** "Je ne vends pas de la technologie, je fais en sorte que les équipes s'en emparent."

## Cibles prioritaires

| Type | Exemples | Score min | Notes |
|------|----------|-----------|-------|
| Tech / Scale-up IA | Startups IA, éditeurs | 8+ | Move fast, impact direct |
| Grands comptes DSI | Banque, assurance, industrie | 7+ | Budgets, projets de fond |
| Fonction publique | DGFiP, ANSSI, Ministères | 7+ | Souveraineté, long terme |
| Conseil / ESN | Accenture, Capgemini, Wavestone | 7+ | Portefeuille clients varié |
| Chasseurs de tête | NeoSapiens (Raynaud), MacAnders (Berr) | — | Référencement, mise en relation |

## Canaux actifs

| Canal | Fréquence | Outil |
|-------|-----------|-------|
| LinkedIn veille offres | Quotidien | `/linkedin-search` |
| choisirleservicepublic.gouv.fr | Hebdo | `/choisirleservicepublic-search` |
| Welcome to the Jungle | Ponctuel | `/welcometothejungle-search` |
| Chasseurs de tête | Au fil des mises en relation | contacts.jsonl |
| Collective.work (missions freelance) | Inbound — profil MAJ 27/07 (coach adoption IA, Claude Code) | Plateforme |
| Malt (missions freelance) | Inbound — profil MAJ 27/07, catégorie Coach Agile, dispo temps plein | Plateforme |

## Grille de scoring des offres

- **9-10 :** Head of AI, CTO, Directeur Data/IA avec périmètre technique + organisationnel
- **7-8 :** Lead tech IA, Architecte IA senior, AI Strategy
- **5-6 :** Consultant IA, Tech Lead (sans dimension stratégique), Head of Data sans IA
- **≤ 4 :** Data Scientist, ML Engineer sans leadership, co-fondateur, postes hors France

## Critères d'exclusion automatique

- Co-fondateur / co-founder (risque financier)
- Salaire variable dominant sans fixe garanti
- Poste hors France sans télétravail
- Hors champ IA/data/tech (commercial pur, finance, etc.)

## Format de candidature

1. Lettre de motivation + CV adapté (via `generate_letter.py`)
2. Dépôt : ATS direct (Claude remplit) ou email (draft Gmail)
3. Relance possible à J+10 si aucune réponse

## Suivi

- `candidatures.json` : source de vérité des statuts
- `history.md` (racine) : événements globaux
- `Entreprises/[X]/history.md` : événements par entreprise
