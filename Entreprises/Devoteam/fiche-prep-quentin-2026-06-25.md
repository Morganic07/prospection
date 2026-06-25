# Fiche prep - Entretien technique Devoteam - jeudi 25/06, 17h

**Interlocuteur : Quentin Riols** - interlocuteur technique, Devoteam AI Apps
Contact : quentin.riols@devoteam.com · `linkedin.com/in/quentin-riols-5b8b7b13a` (Paris, relation 2e degré, profil verified)
**Étape** : 3e du process (après RH Yuna 09/06 + avant-vente Aurore 23/06). Volet annoncé par Yuna : **« test orienté développeur logiciel »** puis élargissement archi IA.

## Qui il est (en 10 s)
- **Profil jeune.** Diplômé **Epitech (2022)**, ~3-4 ans d'XP. Nettement moins senior que moi en archi/leadership → c'est un **pair/évaluateur**, pas un manager. Collaboratif, ne pas surplomber.
- **Dev Full Stack qui a pivoté IA récemment.** Headline interne LinkedIn = « AI Engineer » ; résumé public = « Développeur Full Stack, React.js / .NET ». Pas un profil ML/MLOps/data science de fond.
- **Chez Devoteam depuis 03/2025** (~15 mois). Avant : Extia (ESN, Barcelone, APIs REST), Infopro Digital, Eventmaker (React/TS), Société Générale (J2EE/MySQL, gestion d'incidents).
- Portfolio dev : `quentinrls.github.io/myPortfolio`.

## Sa stack (ce sur quoi il est à l'aise / risque de m'interroger)
**React.js, TypeScript, JavaScript, .NET / ASP.NET, Java / J2EE, SQL/MySQL, Azure, CircleCI, Git, Linux, Ruby on Rails.**
Orientation : **full-stack web + intégration API + CI/CD + cloud Azure.**

## Lecture stratégique
1. **Test concret/hands-on, pas grand oral d'archi.** Avec son profil : exercice de code, intégration d'API (typiquement appel LLM), question React/.NET/Python, Git/CI Azure. → **Montrer que je code encore vraiment.** C'est mon risque n°1 sur ce poste : être perçu « trop archi/management, plus les mains dans le code ».
2. **Parler son langage sur l'intégration** : appels API LLM, serving, CI/CD Azure, proto → prod. Ça matche son terrain ET la mission cible (archi pricing dynamique banque, serving <200 ms déjà fait).
3. **Distiller la valeur archi sans écraser.** Séniorité (MLOps, archi end-to-end, conformité bancaire) = mon différenciateur, mais c'est l'étape manager qui la valorisera. Avec Quentin : **senior accessible et collaboratif** qui maîtrise aussi le concret.

## Son repo GitHub (`QuentinRls/fleury-flowery`)
Side-project perso : site vitrine d'une boutique de fleurs à Bali (textes en indonésien), déployé en GitHub Pages. **Pas du Devoteam.**
- **Front moderne, vraiment à jour** : React **19**, **rolldown-vite** (Vite nouvelle génération, encore expérimental), TS strict, SCSS modulaire, Framer Motion, react-three-fiber. Suit l'écosystème JS de près, aime tester le tout dernier outillage.
- **Code propre, bien découpé** (1 composant/section, styles isolés, CI/CD GH Pages fonctionnelle).
- **Mais c'est du vitrine** : zéro back, zéro IA, zéro test ; l'« intégration API » = liens `wa.me` WhatsApp. Le repo **ne dit rien de son niveau IA/back** → cohérent avec « AI Engineer récent, fond full-stack ».
- **Signaux vibe-coding** : package nommé `testgemini3` (assisté Gemini), composant « FallingPetals » qui importe tout Three.js/R3F mais n'est qu'un canvas 2D. **Prototype vite avec l'IA.**

**À en faire en entretien :**
1. **Connexion = l'IA pour coder.** Il vibe-code avec Gemini ; moi copilote parsing / Claude Code → sujet commun, me pose « senior hands-on ET outillé IA » sans empiéter sur sa séniorité front.
2. **Confirme mon risque n°1** : son terrain naturel = JS/React/front. S'il teste là-dessus en live, c'est SON domaine → assumer mon hands-on **Python / back / intégration LLM** et y ramener le concret.
3. **Ice-breaker à doser** : citer le repo montre l'intérêt, mais c'est **perso** → rester léger/admiratif sur la stack (« sympa, rolldown-vite / R3F »), **jamais** pointer le `testgemini3` ni les deps orphelines (condescendant, cf. règle « jamais condescendant »).

## Mon pitch (30 s)
CTO & Architecte IA. Je conçois et **industrialise des solutions GenAI de bout en bout sous contraintes** (souveraineté, RGPD, NIS2), **et je reste hands-on**. Trois réalisations :
1. **Serving LLM on-premise** (éditeur cyber) - perf identique, **TCO 5× inférieur**, donnée sensible jamais sortie.
2. **Moteur de recherche documentaire fiscale souverain** (POC admin centrale) - retrieve-then-rerank, validé sur **1 400+ questions**, **<200 ms**.
3. **Copilote IA de parsing de logs de sécurité** (télécom) - génération de parsers + sandbox + boucle de correction auto.

## Si test de code / live coding
- **Assumer le hands-on** : montrer du concret (Python, intégration API LLM, structuration de code, tests, Git). Penser à voix haute, pédagogie.
- **Ne pas bluffer** sur sa stack front si question pointue React/.NET : reconnaître honnêtement, ramener sur ma valeur (archi, back, IA, intégration). Mieux vaut « je délègue le front mais voici comment je cadre l'API/contrat » que du flou.
- Si exercice IA (RAG, agent, appel LLM) : terrain fort → dérouler proprement et expliquer les choix (chunking, reranking, latence, coût, garde-fous).

## Mes questions (à poser)
1. Concrètement, à quoi ressemble le **delivery au quotidien** dans l'équipe (squad, rituels, ratio cadrage / archi / code) ?
2. Sur quelles **stacks IA** travaillez-vous (LLM providers, on-prem vs cloud, RAG/agents, MLOps, Azure) ?
3. Quel **niveau d'autonomie archi** sur les missions, et comment se répartissent les rôles archi vs dev dans une squad ?
4. Comment vous gérez le **passage proto → prod** et les contraintes secteurs régulés (banque/assurance) ?

## Ton & rapport
- **Vouvoiement** (cf. contacts.jsonl). Collaboratif, curieux, jamais condescendant malgré l'écart de séniorité.
- **Ne PAS rouvrir le salaire** ici (entretien technique). Négo déjà ouverte avec Yuna : 90 k€ « tout compris » proposé, j'ai posé **110-120 k€**, en attente de son retour avec **Maxence**. Si Quentin l'aborde, renvoyer poliment à Yuna sans rejouer les chiffres.
- Track **CDI** (pas freelance) : ne jamais citer un TJM Malt.

## Logistique
- Jeudi **25/06 17h**, visio probable. Rappels Google Calendar J-1 / H-1 déjà posés.
