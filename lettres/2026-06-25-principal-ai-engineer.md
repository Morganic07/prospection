Madame, Monsieur,

L'idée de construire la « Evaluation Factory » qui gouverne en continu les agents conversationnels de Gorgias correspond exactement au type de problème que je traite aujourd'hui : faire passer des systèmes à base de LLM du POC séduisant à une production mesurable, fiable et économiquement soutenable.

Trois réalisations récentes répondent directement à ce besoin. Pour un éditeur cybersécurité, j'ai mis en production un LLM open-weight (Qwen3 ~35B) on-premise via une couche d'abstraction model-agnostic, avec routing par criticité, escalade vers un modèle frontière sur les cas complexes et pipelines d'évaluation continue : qualité équivalente à l'API propriétaire pour un TCO divisé par cinq. Pour un acteur télécom, j'ai conçu un copilote de parsing de logs construit autour d'une boucle « génération LLM → exécution en sandbox → correction automatique sur échecs », c'est-à-dire un vrai harness d'évaluation qui pilote l'amélioration des prompts en production. Pour une administration centrale, j'ai livré un moteur RAG hybride (BM25 + embeddings + cross-encoder) évalué rigoureusement sur 1 400+ questions (Top-1, Recall@3, MRR), avec un gain de précision mesuré versus baseline.

Ce que j'apporterais à l'équipe : une posture de Staff/architecte habituée aux systèmes non déterministes, où la qualité se gouverne par l'instrumentation (LLM-as-a-judge, golden sets, monitoring de drift) plutôt que par l'intuition. Je conçois des plateformes internes que les autres squads s'approprient, et je sais embarquer les ingénieurs sur les sujets durs : design d'agents, analyse de failure modes, prompting, orchestrations multi-étapes. Mon réflexe formateur me sert à diffuser ces patterns au-delà de l'équipe IA, sans créer de dépendance à une personne. Côté stack, je travaille au quotidien en Python sur des architectures distribuées et événementielles, avec un biais fort pour la simplicité opérationnelle.

Je serai ravi d'échanger sur la trajectoire de votre plateforme d'évaluation.

Cordialement,

François Pina