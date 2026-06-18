Madame, Monsieur,

Le poste de bras droit CTO chez Histia m'intéresse pour une raison précise : votre cœur de produit, récolter, croiser et évaluer la fiabilité d'informations non structurées pour en restituer une analyse exploitable, recoupe directement ce que je conçois et déploie depuis deux ans chez DEERS et nocodeia+.

J'ai mis en production, pour un éditeur cybersécurité, un service LLM on-premise (Qwen3 ~35B) servant une trentaine d'utilisateurs, avec routing des requêtes par criticité, escalade vers un modèle frontière sur les cas complexes et couche d'abstraction model-agnostic permettant de changer de modèle sans toucher aux usages. Des pipelines d'évaluation y valident la qualité en continu. Pour une administration centrale, j'ai livré un moteur de recherche documentaire souverain à l'état de l'art : retrieval hybride (BM25 + embeddings multilingues avec chunking) puis re-ranking par cross-encoder CamemBERT, évalué sur plus de 1 400 questions réelles (Top-1, Recall@3, MRR) avec un gain de précision mesuré face aux baselines classiques. Côté infrastructure, j'ai conçu des clusters GPU au coût environ cinq fois inférieur à ce que pratiquent les grands groupes.

Ce que je peux apporter à votre équipe : une posture d'architecte qui sait traduire un besoin produit ambigu en pipeline LLM mesurable, qui structure les bonnes pratiques (tests d'évaluation, monitoring qualité, CI/CD) sans les empiler pour rien, et qui assume l'arbitrage permanent entre coût, latence et fiabilité des sources. Les sujets que vous adressez (multi-agents, scoring de sources, hallucinations, passage à l'échelle) sont exactement ceux sur lesquels je travaille au quotidien, et l'échelle startup deeptech avec un CTO à épauler sur les choix d'architecture correspond au mode opératoire dans lequel je suis le plus utile.

Je serais ravi d'échanger sur vos chantiers en cours et la roadmap technique d'Histia.

Cordialement,

François Pina