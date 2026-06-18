Madame, Monsieur,

Votre projet d'optimisation du MTTR par automatisation de la RCA, avec des agents LangGraph branchés sur Elasticsearch et Dynatrace, recoupe précisément ce que je construis aujourd'hui : des systèmes agentiques qui transforment des données brutes en diagnostics actionnables, en environnement contraint.

Côté réalisations, j'ai récemment mis en production, pour un éditeur cybersécurité, un serving LLM on-premise sur Qwen3 (~35B) en remplacement d'une API propriétaire. L'architecture inclut un routing des requêtes par criticité avec escalade vers un modèle frontière sur les cas complexes, une couche d'abstraction model-agnostic et des pipelines d'évaluation continue. C'est exactement le type de découpage utile pour de la RCA : un premier niveau d'agents spécialisés pour la corrélation logs/métriques, et un modèle plus puissant pour les incidents ambigus. En parallèle, j'ai livré pour une administration centrale un moteur de recherche documentaire souverain (retrieval hybride BM25 + embeddings, re-ranking cross-encoder) évalué sur plus de 1 400 questions avec un gain de précision mesuré face aux approches classiques. La discipline d'évaluation (Top-1, Recall@3, MRR) se transpose directement à la validation d'agents de diagnostic.

Côté apport à votre équipe, je travaille en double posture. Architecte d'abord : Python, LangChain/LangGraph, orchestration d'agents, industrialisation LLM, conformité (RGPD, NIS2, ISO 27001) que je transpose sans difficulté à un cadre bancaire. Formateur ensuite : je documente, j'outille et je transfère, pour que le stream Observabilité et l'équipe Core IA gardent la main sur la plateforme une fois la mission terminée. J'aime particulièrement les contextes où la chaîne d'observabilité, la détection d'anomalies et le raisonnement LLM doivent cohabiter sans dégrader la production.

Je serais ravi d'échanger sur la trajectoire technique du stream et sur la façon dont je peux contribuer rapidement à vos premiers agents de diagnostic.

Cordialement,

François Pina