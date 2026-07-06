Madame, Monsieur,

L'idée d'industrialiser des systèmes NLP/LLM pour des chercheurs et des équipes soignantes rejoint exactement ce que je fais aujourd'hui : passer du POC à une plateforme qui tient en production, sur des données sensibles, avec une exigence de conformité.

Trois réalisations récentes éclairent ce que je peux apporter. Pour un éditeur cybersécurité, j'ai mis en production un LLM open-weight (Qwen3 ~35B) servant une trentaine d'utilisateurs, avec une couche d'abstraction model-agnostic, un routing par criticité et des pipelines d'évaluation en continu : performance équivalente à une API propriétaire pour un TCO 5 fois inférieur. Pour une administration centrale, j'ai conçu un moteur de recherche documentaire souverain à l'état de l'art (retrieval hybride BM25 + embeddings, re-ranking par cross-encoder), validé sur 1 400 questions réelles via Top-1, Recall@3 et MRR, avec une latence utilisateur sous 200 ms. Pour un opérateur télécom, j'ai construit un copilote de parsing de logs combinant génération assistée par LLM, validation en sandbox et boucle de correction automatique sur les cas en échec.

Côté engineering, je couvre le full-stack que vous décrivez : backend Python, APIs, pipelines de données, infrastructure GPU, CI/CD, monitoring, et les pratiques de qualité associées (testing, évaluations automatisées, observabilité). J'ai aussi piloté des équipes techniques sur des programmes longs chez ArianeGroup et Safran, dans des environnements régulés où conformité et traçabilité ne sont pas négociables.

Ce que j'apporterais à l'équipe, c'est une posture d'architecte hands-on doublée d'un réflexe de transmission : poser des standards d'ingénierie tenables, garder la main sur le code critique, et faire monter en compétence les ingénieurs autour des sujets LLM, RAG et agents. Le contexte healthtech, avec ses contraintes de conformité et son exigence de fiabilité, est précisément le terrain où j'aime travailler.

Je serais ravi d'échanger sur le contexte de la plateforme et les premiers chantiers prioritaires.

Cordialement,

François Pina