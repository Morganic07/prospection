François Pina  
Saint-Germain-en-Laye  
0679370505  
francois@deers.fr  

Secrétariat général - Service du numérique  
Ministère de la Justice  
35 rue de la gare  
75019 Paris  

<div style="text-align: right;">Saint-Germain-en-Laye, le 25 juin 2026</div>

**Objet :** Candidature au poste d'Architecte Infra Cloud et GPU & Inférence IA

Madame, Monsieur,

Je me permets de vous adresser ma candidature au poste d'Architecte Infra Cloud et GPU & Inférence IA, rattaché au bureau IRIS du département des Infrastructures et des Services du Socle, dont j'ai pris connaissance sur le portail Choisir le Service Public.

Le périmètre du poste recoupe précisément l'activité que je conduis depuis deux ans : concevoir une infrastructure GPU scalable pour servir des LLM à plusieurs dizaines de milliers d'utilisateurs, exposer ces modèles via des passerelles d'inférence et de RAG, et tenir conjointement les exigences de sécurité, de coût et de disponibilité. La mention explicite de vLLM, des guardrails, du rate limiting et d'une base vectorielle Elastic correspond à la pile que j'opère aujourd'hui en production. Le contexte ministériel, avec ses contraintes de souveraineté et de conformité, rejoint par ailleurs les enjeux que j'ai portés tout au long de mon parcours industriel.

Mon expérience me semble pouvoir y répondre directement. Chez DEERS, j'ai mis en production un service d'inférence on-premise sur un modèle open-weight (Qwen3, environ 35 milliards de paramètres) pour un éditeur cybersécurité : couche d'abstraction model-agnostic permettant de changer de modèle sans toucher aux usages, routing des requêtes par criticité avec escalade vers un modèle frontière, pipelines d'évaluation continue, et un coût total cinq fois inférieur à un cluster équivalent de grand groupe. J'ai également conçu pour une administration centrale un moteur de recherche documentaire 100 % souverain, à l'état de l'art (retrieval hybride BM25 plus embeddings, puis re-ranking par cross-encoder), évalué rigoureusement sur plus de 1 400 questions, avec un temps de réponse utilisateur inférieur à 200 millisecondes. Côté infrastructure, je m'appuie au quotidien sur Kubernetes, des chaînes CI/CD GitLab et de l'IaC Terraform, ainsi que sur une observabilité Prometheus et Grafana.

Au-delà de la conception, j'apporterais une double posture d'architecte et de formateur. Architecte pour définir et tenir les choix structurants (vLLM, Triton, Ray Serve, scalabilité multi-GPU multi-modèles, gateways, IAM, FinOps), et pédagogue pour transmettre ces choix aux équipes data science, ML engineering et DevOps avec lesquelles ce poste prévoit la collaboration. Mes années à ArianeGroup et Safran m'ont par ailleurs habitué aux environnements à forte exigence de sûreté, de traçabilité et de cycle long, qui me paraissent proches du cadre du ministère.

Je suis résident d'Île-de-France et disponible pour un mode hybride sur le site du 75019. Je me tiens à votre disposition pour échanger plus précisément sur la feuille de route du bureau IRIS.

Je vous prie d'agréer, Madame, Monsieur, l'expression de ma considération distinguée.

François Pina