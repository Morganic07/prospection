Madame, Monsieur,

Le périmètre du poste, concevoir et industrialiser l'infrastructure IA d'un groupe (AI Gateway, orchestration d'agents, observabilité, gouvernance LLM) recouvre exactement ce que je conçois et déploie au quotidien depuis dix-huit mois chez DEERS et nocodeia+. C'est cette intersection entre architecture cloud-native et exigences de souveraineté/conformité qui m'intéresse dans votre mission à Plaisir.

Sur les sujets directement attendus, j'ai mis en production récemment un serving LLM on-premise (Qwen3, ~35B) pour un éditeur cybersécurité au profit d'une trentaine d'utilisateurs : couche d'abstraction model-agnostic, routing multi-fournisseurs par criticité avec escalade vers un modèle frontière, et pipelines d'évaluation continue de la qualité. J'ai également livré un POC de moteur documentaire pour une administration centrale, retrieval hybride BM25 + embeddings puis re-ranking cross-encoder, évalué sur 1 400 questions (Top-1, Recall@3, MRR), 100% on-premise. Côté gouvernance et coûts, j'ai conçu des architectures NIS2/ISO 27001 et un déploiement de clusters GPU dont le coût de serving est environ cinq fois inférieur à ce que l'on observe dans les grands groupes, sujet finops LLM que vous citez en option.

Sur la posture, je m'inscris naturellement comme architecte-lead : je formalise les patterns (AI Gateway, intégration multi-fournisseurs, policies, quotas, logging), je structure les pipelines CI/CD avec gestion des versions de modèles et de prompts, et je transmets les standards aux équipes plateformes et applicatives. Ma double pratique de formateur IA me permet aussi d'embarquer les équipes Sécurité, Legal et métier dans l'adoption, au-delà de la livraison technique.

Je serais heureux d'échanger sur vos cas d'usage prioritaires, les contraintes du SI groupe et la trajectoire d'industrialisation visée.

Cordialement,

François Pina