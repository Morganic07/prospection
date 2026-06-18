Madame, Monsieur,

Le poste d'AI Engineer / AI Architect chez Yeets retient mon attention, en particulier le cadrage d'architectures multi-agents (mutualisation vs démultiplication, serveurs MCP) qui correspond précisément aux choix structurants que j'orchestre depuis dix-huit mois chez mes clients.

Côté réalisations concrètes : j'ai mis en production, pour un éditeur cybersécurité, un serving de LLM open-weight (Qwen3, ~35B) avec une couche d'abstraction model-agnostic, un routing par criticité (escalade vers un modèle frontière sur les cas complexes) et des pipelines d'évaluation continue, le tout pour une trentaine d'utilisateurs. Pour une administration centrale, j'ai livré un moteur de recherche documentaire reposant sur un RAG en deux étages (retrieval hybride BM25 + embeddings, puis re-ranking par cross-encoder), avec une évaluation rigoureuse sur plus de 1 400 questions (Top-1, Recall@3, MRR) ayant démontré un gain de précision face aux approches classiques. Ce sont exactement les protocoles d'évaluation fiables que cherche à structurer Yeets.

Sur Azure AI / Foundry, je raisonne en architecte cloud-agnostic : mêmes patterns de RAG, d'orchestration d'agents et de garde-fous d'évaluation, instanciés sur la stack du client. Mon réflexe est de prototyper vite (POC en quelques jours, pas en semaines) pour démontrer la valeur avant d'industrialiser.

Ce que j'apporte à l'équipe : une posture d'architecte qui tranche les arbitrages structurants (un agent généraliste vs plusieurs agents spécialisés orchestrés, MCP centralisé vs fédéré, on-premise vs Azure), doublée d'une posture de formateur. J'anime régulièrement des sessions auprès d'équipes métier (ORPI, Cronite Group) pour les aider à s'approprier l'IA générative et à automatiser leurs propres process. Le format mi-temps me convient et je peux démarrer rapidement, avec des déplacements à Lyon sans contrainte.

Je reste disponible pour échanger sur vos cas d'usage prioritaires.

Cordialement,

François Pina