Madame, Monsieur,

Votre annonce parle de mettre des agents en production sur des cas qui pèsent sur le P&L, pas des POC. C'est exactement le terrain sur lequel je travaille, et la franchise du texte (dire non au tout-LLM, tolérer l'ambiguïté, voir passer les coûts d'API) correspond à ma façon de faire.

Le système agentique le plus abouti que j'ai livré est un copilote de parsing de logs de sécurité pour un acteur télécom. L'agent génère une règle de parsing à partir d'un échantillon, la valide dans une sandbox isolée sur un jeu de logs de référence, puis boucle en correction automatique sur les cas en échec jusqu'à convergence ou abandon. Orchestration en graphe d'états explicites (pas de free-for-all), evals offline sur corpus figé plus contrôles en ligne, budget par run plafonné. Ce qui a cassé en prod : la boucle de correction partait en boucle infinie sur certains formats mal fichus, brûlant du token sans progresser. Correctif : compteur de tentatives, détection de non-progression sur les deltas, coupure nette. Leçon : un agent sans budget dur et sans détecteur de stagnation finit par se voir sur la facture.

En parallèle, j'ai mis en production un serving LLM on-premise (Qwen3 ~35B) pour un éditeur cybersécurité, avec routing par criticité : le modèle open-weight prend l'essentiel du trafic, escalade vers un modèle frontière sur les cas complexes détectés en amont. TCO divisé par cinq à qualité mesurée équivalente.

Ce que je peux apporter à Pickmeup : la discipline d'un ex-ingénieur systèmes critiques appliquée aux LLM (evals, garde-fous, observabilité, coût vu au jour le jour), la capacité de parler directement à la régie ou au CRM sans PM (je forme régulièrement des équipes COMEX et métier, ORPI et Cronite Group entre autres), et le réflexe de dire non quand une règle déterministe suffit.

Disponible pour en discuter quand vous voulez.

Cordialement,

François Pina