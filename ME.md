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

## 🧵 L'histoire à raconter (OBLIGATOIRE dans tout CV/candidature technique)

**Le récit vrai : François code depuis ses 14 ans et n'a JAMAIS arrêté.** Toute présentation qui laisse déduire « dev jusqu'en 2005, puis manager, puis IA en 2024 » est FAUSSE par omission et fait perdre des missions (cas WERIN, 27/07/2026 : refus « profil pas assez développeur » alors que le fil existait dans le git).

Les preuves du fil continu, à mobiliser selon le contexte :
- 1999-2005 : dev embarqué C professionnel chez Thales, brevet US 20020041203 A1.
- 2005-2023 (années management) : formation diplômante ISAE-SUPAERO développement logiciel embarqué EN COURS DE CARRIÈRE (2012-2013), certificat ENSTA, projets perso versionnés : scraper Binance (2020, public), robots de trading algorithmique (2023-2024), fork Quivr (2023).
- 2024-2026 : 40+ dépôts en 2 ans, app.deers.fr et chat.deers.fr en prod, serveurs MCP, plugins Claude Code publics, installeur Apple Silicon. Claude Code/Cursor quotidiens.

Règles : (1) mission technique → titre « Développeur & Architecte », jamais « Architecte » seul ni « Direction » ; (2) réalisations à la première personne « conçu ET codé par moi » + stack ; (3) vérifier quel CV le recruteur VOIT réellement (sur Free-work le CV partagé CVthèque part automatiquement en plus du CV adapté) ; (4) les 18 ans ArianeGroup/Safran se compressent en un bloc, jamais en tête. Modèle de référence : `lettres/2026-07-27-cv-cvtheque-freework-dev-architecte.md`.
