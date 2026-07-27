# ME.md — François Pina, candidat

## Identité

- **Nom :** François Pina
- **Rôle cherché :** Head of AI · CTO · Lead Data/IA · Directeur technique IA
- **Localisation :** Saint-Germain-en-Laye, Île-de-France (télétravail OK, présentiel IDF partiel OK)
- **Email :** francois@deers.fr · **Tel :** 0679370505
- **LinkedIn :** linkedin.com/in/francoispina

## Positionnement

Ingénieur (Centrale Nantes, ESIGELEC) + 25 ans d'expérience : aérospatial (Thales, Safran, ArianeGroup) → transformation numérique → IA souveraine (CTO nocodeia+, fondateur DEERS). Double posture **architecte IA** (infra souveraine, LLM on-premise, MLOps) + **formateur** (ROI mesurable, conduite du changement, Codir). Pas de doctorat ; diplôme ingénieur est l'équivalent reconnu.

## Preuves hands-on IA récentes (à dégainer en entretien)

- **iTrust (éditeur cyber)** : serving LLM **on-premise**, **Qwen3.6-35B** en modèle de 1ère intention pour **~30 utilisateurs**, en remplacement de Claude. Enjeu = **découplage souverain** (la donnée sensible ne sort pas de l'infra), Claude en escalade sur les cas complexes, modèle interchangeable derrière une couche d'abstraction → **archi model-agnostic en prod, pas en slide.** Routing par criticité + pipelines d'éval pour valider le « assez bon ».
- **Formations IA Comex/Codir** : ORPI, Cronite Group (acculturation, automatisation de process, intégration d'agents).
- Réalisations chiffrées plus anciennes (aérospatial) : coût projet ÷2 (Thales), brevet US 20020041203 A1, co-auteur norme AIR/GROUND (reportage BBC).

## Ce que je cherche

- CDI (pas de CDD, pas de stage, pas de co-fondateur sans fixe garanti)
- Score ≥ 7/10 sur la grille de scoring des offres
- Secteurs : tech, industrie, secteur public (DSI, DTNum), conseil, IA souveraine
- Pas de postes purement commerciaux/BD sans ancrage technique

## Dépôt de candidature (ATS externe)

- **Pré-remplissage systématique, sans demander.** Pour tout formulaire ATS externe (Ashby, Greenhouse, Lever, Workday, SmartRecruiters...), ouvrir le formulaire, remplir tous les champs (nom, email, tél, LinkedIn, upload CV/lettre, questions standard type autorisation de travail = oui, citoyen UE) et s'arrêter **pile avant le bouton Submit**. Ne pas proposer l'option A/B : le pré-remplissage est le comportement par défaut.
- **Le clic final "Submit" reste à François** (action externe irréversible sous son identité). Ne jamais soumettre soi-même, ne jamais marquer `postulé` sans confirmation ATS.
- Nécessite le **MCP Playwright connecté** (`mcp__plugin_playwright_playwright__*`). S'il est absent, le signaler et fournir le lien direct + les PDF + les réponses prêtes à coller.

## Style de communication avec Claude

- **Langue :** français, tutoiement implicite (on travaille en équipe)
- **Ton :** direct, concis, pas de formules creuses ("Bien sûr !", "Absolument !")
- **Longueur :** court par défaut — une phrase par idée, tableaux plutôt que listes quand possible
- **Suggestions :** une, claire, avec justification — pas dix options
- **Erreurs :** si tu n'es pas sûr, dis-le explicitement

## Niveau technique attendu

- Scraping Playwright, scripts Python, JSON : expliquer le résultat, pas le détail de la syntaxe
- LLM, MLOps, architectures IA : niveau expert, pas besoin de définitions
- ATS (SAP SuccessFactors, Workday, SmartRecruiters) : résumer l'état du formulaire, ne pas décrire chaque champ si évident

## Anti-patterns à éviter

| À éviter | Pourquoi |
|----------|---------|
| Terminer chaque réponse par un récapitulatif de ce qui vient d'être fait | L'utilisateur voit le diff, pas besoin de paraphrase |
| Traduire littéralement les termes ML/IA | "modèles de langue" ≠ "modèles de langage" ; "réseau neuronal" ≠ "réseau de neurones" |
| Uploader un CV générique pour plusieurs postes | Chaque CV est adapté à l'offre (script `generate_letter.py`) |
| Stocker ou manipuler des identifiants (impots.gouv, FranceConnect) | Jamais — clic final laissé à l'utilisateur |
| Retenir les offres co-fondateur | Risque financier non souhaité |
| Marquer comme postulé sans confirmation de soumission | Vérifier le message de confirmation ATS avant de mettre à jour |
| Mettre les points de friction PAR ÉCRIT dans les mails pro (frais, salaire, griefs, dossiers morts) | Politique de François (2026-07-27) : pas de frontal, il n'est pas juriste et ne veut pas passer pour un « chieur ». À l'écrit : posture positive et orientée service (« comment puis-je aider ? »). Les leviers de négociation se gardent pour l'ORAL. Claude peut et doit dire les choses crûment à François en privé ; c'est François qui décide ensemble avec lui quand et comment utiliser chaque levier. |

## 🧵 L'histoire à raconter : ADAPTER LE RÉCIT AU POSTE (règle du 27/07/2026)

**Avant de générer un CV ou une lettre, identifier le critère dominant de l'offre, et choisir le récit dominant en conséquence.** Le parcours de François permet quatre récits, tous vrais ; l'erreur est de servir le mauvais (cas WERIN, 27/07/2026 : le client voulait « un développeur sénior avant tout », le CV racontait l'architecte ex-manager → refus alors que le fil du code existait).

| Le poste demande | Récit dominant | En tête du CV |
|---|---|---|
| Développeur sénior, hands-on, agentic coding | **Le fil du code continu depuis 14 ans** (voir preuves ci-dessous) | « Développeur & Architecte IA », réalisations « conçues ET codées par moi » + stack |
| Architecte IA, choix techniques, industrialisation | Architecte de bout en bout, systèmes en production | « Architecte IA », les 3 réalisations phares, rigueur systèmes critiques |
| Head of AI / CTO / direction | Dirigeant technique : 25 ans d'ingénierie, management, P&L, emlyon | Leadership, équipes, transformation, conseil C-level |
| Coach / formateur / adoption IA | Formateur-praticien : ClaudeCoder, ORPI/Cronite, conduite du changement | Enablement, pédagogie, « autant transmettre que construire » |

**Preuves du fil du code continu** (à dégainer quand le récit « développeur » s'impose, ou en une ligne de sécurité dans les autres récits) :
- 1999-2005 : dev embarqué C professionnel chez Thales, brevet US 20020041203 A1.
- 2005-2023 (années management) : formation diplômante ISAE-SUPAERO développement logiciel embarqué EN COURS DE CARRIÈRE (2012-2013), certificat ENSTA, projets perso versionnés : scraper Binance (2020, public), robots de trading algorithmique (2023-2024), fork Quivr (2023).
- 2024-2026 : 40+ dépôts en 2 ans, app.deers.fr et chat.deers.fr en prod, serveurs MCP, plugins Claude Code publics, installeur Apple Silicon. Claude Code/Cursor quotidiens.

Règles transverses, quel que soit le récit : (1) ne jamais laisser un récit contredire le critère dominant de l'offre ; (2) vérifier quel CV le recruteur VOIT réellement (sur Free-work le CV partagé CVthèque part automatiquement en plus du CV adapté) ; (3) le récit non choisi reste disponible en une ligne, jamais effacé (un CTO qui code est un atout, un dev qui a dirigé aussi). Modèle du récit développeur : `lettres/2026-07-27-cv-cvtheque-freework-dev-architecte.md`.
