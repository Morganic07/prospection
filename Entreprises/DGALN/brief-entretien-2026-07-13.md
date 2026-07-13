# Brief entretien DGALN — lundi 13/07/2026, 13h30-14h30 (visio : https://visio.numerique.gouv.fr/utf-hljv-eba) — reprogrammé depuis le 10/07 16h30

**Poste** : Data product owner et référent(e) IA de la DGALN (réf. 2026-2297433) — Tour Séquoia, La Défense. Pôle Données de la mission numérique : 1 data engineer, 1 data analyst, 1 géomaticien. Sous la responsabilité directe de l'interlocuteur du jour.
**Lien visio** : https://visio.numerique.gouv.fr/utf-hljv-eba (invitation agenda acceptée).

## ⚠️ Logistique — à régler AVANT 16h

- **Conflit d'agenda** : la réunion IP SECURE SESHAT V2 (Gilles Catel, Teams) a été étendue à **16h00-17h30** → chevauchement total. Quitter IP SECURE à 16h25 au plus tard, ou se faire excuser.
- **Vérifier https://bot-dtnum.deers.fr vers 16h15** (healthz OK ce matin, mais le VPS peut mettre ~50 s à redémarrer si le conteneur est tombé). Tester « mon papa est mort » → doit renvoyer « UN DE VOS PARENTS EST DÉCÉDÉ » en top-1.
- Entretien depuis le lieu de vacances : cadre calme, connexion testée.

---

## 1. L'interlocuteur : Cyril Miras

**Responsable de la mission numérique DGALN depuis mai 2026** (promu il y a 2 mois — était adjoint depuis sept. 2023, son premier poste). Corps des **IPEF**, haut fonctionnaire. ~27 ans. Délégation de signature au JO du 04/06/2026. LinkedIn : https://www.linkedin.com/in/cyril-miras-26498b193

**Parcours** : Louis-le-Grand (MP) → **Polytechnique X2018** (maths appliquées) → **master MVA** ENPC (Mathématiques Vision Apprentissage — LE master ML français) → mastère politiques publiques dév. durable. Stages de recherche : **Imperial College, Computational Privacy Group** (attaques sur données de localisation agrégées, 2021) et **CNIL** (anonymisation de données GPS, 2022). Terrain : DEAL Guadeloupe 2023 (déperditions d'eau, SMGEAG). Colleur de maths à LLG + médiation scientifique (Science Ouverte, Drancy). TOEIC 990/990.

**Conséquences pour l'entretien :**
- **Parler technique sans vulgariser** : il a fait le MVA. Recall@3, MRR, cross-encoder, biais du jeu d'éval — il suivra, et il valorisera la profondeur plutôt que le buzzword.
- **La privacy/anonymisation est SON terrain de recherche** (CNIL + Imperial). L'offre mentionne « confidentialité, anonymisation » : sujet à traiter sérieusement, pas en passant. La casquette RSSI (citée dans sa signature mail, absente de LinkedIn) confirme l'angle sécurité.
- **Il est fraîchement promu et structure son équipe** : il recrute quelqu'un pour le soulager. Message porteur : « je prends en main le backlog et le pôle Données, vous gardez la vision ».
- **Séniorité inversée** (manager plus jeune que le candidat) : valoriser le « je fais » plutôt que le « je dirige ». Autonomie, exécution, pas de posture de mentor.
- **Pédagogie** : son goût pour la transmission résonne avec l'activité de formateur IA (ORPI, Cronite) — l'axe « autonomisation des équipes métier » de l'offre.

**Le pôle Données (probables futurs collègues)** : Marie Péju, data analyst freelance depuis sept. 2025, ex-DossierFacile — startup d'État : Airflow, Metabase, tests de modèles IA. Cheikh Niang, géomaticien alternant depuis janv. 2026 — base spatiale usage des sols / ZAN, PostGIS, **extraction automatisée via LLM** (ils utilisent déjà des LLM !). Data engineer non identifié.

---

## 2. L'accroche

En ouverture (après les présentations), jouer la carte « j'ai déjà les mains dans votre contexte » :

> « J'ai préparé cet entretien comme je préparerais le poste : je suis allé voir ce que fait concrètement la mission numérique. J'ai vu passer cette semaine sur la forge ministérielle les premiers scripts du **datahub Airflow** et les modèles **dbt du Fonds Vert et de Propluvia** — c'est exactement le moment où un product owner data a le plus de valeur : quand le socle se construit et qu'il faut prioriser ce qu'on branche dessus.
> Et ça résonne avec ce que je viens de livrer pour une autre administration centrale : un moteur de recherche documentaire 100 % souverain sur les fiches impots.gouv, évalué sur 1 400 questions réelles. Il tourne en ligne — je peux vous le montrer en deux minutes si vous voulez. »

Pourquoi ça marche : (1) preuve d'initiative — leur GitLab est public, c'est de la veille, pas de l'intrusion ; (2) vocabulaire à eux (« concentrateur de données », dbt, Airflow) ; (3) pivot immédiat vers la démo, terrain où François est imbattable ; (4) positionnement PO (« prioriser ce qu'on branche dessus »), pas seulement techos.

Variante d'accroche « privacy » (si l'échange s'ouvre sur la sécurité) : « Votre parcours CNIL / Computational Privacy Group m'a marqué — la question de l'anonymisation est précisément ce qui rend l'IA dans l'État difficile et intéressante. Mon réflexe : la donnée sensible ne sort jamais, et j'ai déjà mis ça en production. »

---

## 3. La preuve maîtresse : bot-dtnum (test technique DGFiP)

**Pitch 2 minutes** (calibré pour lui — il peut encaisser la technique) :

> « La DGFiP m'a donné un test : un usager pose une question fiscale avec ses mots — "je viens de perdre mon père, que dois-je déclarer ?" — et le système doit retrouver la bonne fiche pratique parmi 113. Premier réflexe de product owner : requalifier le besoin. Ce n'est pas un chatbot qui rédige, c'est un problème de retrieval — on classe des contenus officiels validés, donc **zéro hallucination par construction**.
> J'ai comparé des moteurs lexicaux (TF-IDF, BM25 from scratch) et sémantiques (multilingual-e5 avec chunking, exécuté 100 % en local, `HF_HUB_OFFLINE=1` au runtime — aucune donnée ne sort). Évaluation sur 1 427 questions avec ranx : Top-1, Recall@3/@5, MRR, tests de significativité. Résultat : **l'hybride lexical+sémantique gagne à 0,821 de Top-1 et 0,984 de Recall@5**, +3 points significatifs sur la baseline.
> Deux résultats dont je suis le plus fier sont **négatifs** : j'ai mesuré que le jeu de questions synthétique était biaisé — 71 % de recouvrement lexical avec la fiche cible — donc ma reco n°1 n'était pas un modèle plus gros mais un vrai jeu de questions d'usagers. Et le reranking cross-encoder, à la mode, s'est effondré à la mesure : documenté comme résultat négatif dans le journal de démarche. Être référent IA, c'est faire dire la vérité aux chiffres, y compris contre la mode.
> Dernier arbitrage, chiffré pour le décideur : les +3 points de qualité coûtent ~300× la latence (2 ms vs 1 s). Recommandation : démarrer frugal, ajouter l'IA seulement si la mesure le justifie. »

**Démo live** : https://bot-dtnum.deers.fr — sélecteur de moteur, comparer en direct : « mon papa est mort » → le lexical part sur les fiches amende/stationnement (il n'accroche que sur « mon »), le sémantique comprend papa→parent, mort→décédé. Illustration parfaite du fossé vocabulaire usager / vocabulaire administratif.
⚠️ Le moteur par défaut de la démo est `hybride-rerank` (choix de démo) — les métriques citées (0,821) sont celles de `hybride-wsum` : ne pas mélanger.

**Mots-clés bonus pour le RSSI** : front durci (CSP stricte, HSTS — note A sur securityheaders.com), doc de production avec stack souveraine nommée (Nubo, Cloud π Native, SecNumCloud, OpenSearch, Qdrant/pgvector, Keycloak, Vault, GitLab CE), conformité ANSSI-PA-102.

---

## 4. Cohérence avec la lettre envoyée (25/06)

La lettre promet — être aligné, il l'a probablement relue :
1. Traduction besoins métier ↔ exigences produit + sécurisation/sobriété IA générative = « le travail que je conduis **depuis trois ans** ».
2. Trois preuves : moteur fiscal souverain (1 400+ questions, Top-1/Recall@3/MRR) ; **LLM on-premise en prod chez un éditeur cyber** (Qwen ~35B, ~30 users, routing par criticité, éval continue, la donnée sensible ne sort jamais, TCO 5× inférieur) ; **formateur équipes métier** (ORPI, Cronite — de l'analyse du besoin au suivi post-formation).
3. Double posture : PO qui priorise le backlog avec un pôle restreint et pilote prestataires (nocodeia+, ArianeGroup 10 acheteurs, Safran portfolio 5 projets) + référent IA qui anime la veille en lien avec la DINUM.
4. Présentiel partiel à La Défense accepté.
5. Titre du CV envoyé : « Data Product Owner | Référent IA souveraine | MLOps & conduite du changement ».

---

## 5. Leur terrain (à mobiliser dans la conversation)

- **Datahub en construction** : dépôts `datahub-airflow` (commit 08/07 !), `datahub-api-aln`, `datahub-fonds-vert-api`. Modèles dbt : Fonds Vert, **Propluvia** (restrictions sécheresse — écho à son stage eau en Guadeloupe), SNE (logement social), SIDAUH (urbanisme/habitat). Outil `dgaln-data-tools` (Python : Grist, Démarches Simplifiées, data.gouv.fr).
- **Chantier phare : plateforme data du Fonds Vert** — budget raboté à ~840 M€ en 2026 (vs 1,15 Md€ 2025) → pilotage par la donnée sous contrainte budgétaire, la mesure d'impact devient critique.
- **Produits DGALN** : GPU (Géoportail de l'urbanisme, avec IGN), **RNB** (référentiel de 48 M+ bâtiments, ID unique), Démat.ADS / PLAT'AU (bascule Sitadel3 en mars 2026).
- **DGALN** : urbanisme, logement, eau, biodiversité ; ~600 agents en centrale + 12 000 en services déconcentrés ; DG = Philippe Mazenc.
- **Cadre IA de l'État 2026** : plan « Notre IA » (16/06/2026, assistant IA vers ~1 M d'agents, 655 M€ d'infra souveraine) ; la DINUM devient **Ariane** (dir. Walter Arnaud) ; **Albert API = instance d'OpenGateLLM**, socle d'inférence souverain mutualisé (+ SIAAG). Réflexe à afficher : « je branche la DGALN sur les briques mutualisées avant de construire ».
- **IA frugale** : feuille de route Numérique et IA du pôle ministériel (sept. 2025) — objectif « faire de la France le champion de l'IA frugale » (NumEcoEval, Ecolab/CGDD). Le mot « sobriété » de la fiche de poste vient de là — le discours bot-dtnum « démarrer lexical à 2 ms sur CPU » est une illustration exacte.

**Cas d'usage IA à proposer si on demande une vision** :
1. RAG souverain sur corpus réglementaire urbanisme/logement/environnement, branché sur Albert API — transposition directe du moteur fiscal.
2. Aide à l'instruction Fonds Vert (dossiers Démarches Simplifiées) — avec humain dans la boucle, jamais de décision automatique.
3. Qualité/fiabilité des données : tests dbt + monitoring du datahub, croisements RNB × SNE × Sitadel.
4. Autonomisation : dataviz self-service + formation des agents (l'assistant IA d'État arrive vers 1 M d'agents → besoin d'un référent local).

---

## 6. Questions à poser

1. « J'ai vu le datahub démarrer sur la forge — quel est le premier cas d'usage que vous voulez lui faire porter, et qu'est-ce qui bloque aujourd'hui ? »
2. « Comment se répartit le rôle entre vous et ce poste : où voulez-vous être soulagé en priorité — backlog, prestataires, veille IA ? »
3. « Le pôle utilise déjà des LLM pour l'extraction (usage des sols) : y a-t-il une doctrine IA DGALN, ou est-ce au référent IA de l'écrire ? »
4. « Quelle relation concrète avec la DINUM/Ariane et l'Ecolab — la DGALN consomme les socles ou co-construit ? »
5. Process : prochaines étapes, calendrier, autres candidats.

## 7. Pièges et points de vigilance

- **Dataviz + géospatial = point le plus mince du dossier.** Si question directe : honnêteté (Metabase/outils BI côté pratique, pas expert SIG) + rebond : « c'est pour ça qu'un géomaticien dans l'équipe est précieux ; mon rôle est de prioriser et fiabiliser ce qu'on visualise, pas de remplacer l'expertise carto ». Ne pas bluffer un jury qui a un géomaticien.
- **Ne PAS mentionner spontanément le process DINUM en cours** (round 2 le 15/07). La connaissance de l'écosystème « IA dans l'État » se montre sans citer sa candidature.
- **Albert/assistant IA** : rester constructeur (l'enjeu = l'évaluation rigoureuse avant la prod), aucune moquerie sur les ratés médiatiques.
- **DGFiP** : si on demande l'issue du test — vérité assumée : les 2 postes pourvus par des candidats déjà en négociation, compliments appuyés du jury sur la partie RAG, porte ouverte explicite pour un recontact. C'est un signal de crédibilité, pas un échec.
- **Chiffres** : rester exact (0,821 Top-1 hybride, 1 427 questions, +3 pts significatifs). Il est du genre à vérifier.
- **Salaire** : cat A fonction publique — si le sujet vient, rappeler la fourchette de marché évoquée côté DINUM (71-112 k€ selon niveau) sans ancrer trop tôt.
- Congés 09-24/07 : dispo pour une suite de process en visio pendant cette période, présentiel possible dès fin juillet.
