# ⚡ Brief — Round 2 DINUM · mercredi 15 juillet 2026, 14h30–15h45

> À relire 15 min avant. Le fond complet est dans `prep-mise-en-situation-2026-07-15.md`, les profils dans `interlocuteurs-linkedin.md`.

## 📍 Logistique
- **14h30–15h45 (1h15), EN VISIO** : **https://visio.numerique.gouv.fr/ovd-xugi-bls** (lien reçu le 15/07 à 11h12 après relance ; à tester vers 14h15).
- **En cas de pépin technique** : appeler Elsa au **06 24 60 64 77**.
- Poste : **Architecte de solution**, département « IA dans l'État » (IAE), réf. 2026-2312761.
- ⚠️ Un mail de refus **erroné** a circulé le 10/07 — erreur confirmée par Elsa, tu es toujours en course. Ne pas s'en inquiéter, ne pas l'évoquer sauf si eux le font.

## 👥 En face
- **Elsa Le Duigou** — adjointe chef du pôle Accompagnement IA. Déjà vue au round 1 (06/07) : organisationnel, elle t'a validé.
- **+ un « profil technique »** — probablement **Nathanaël Romano** (Deputy Head of AI) : Polytechnique + Stanford, ex-**Google ML** (Maps), ex-Technical Lead **Nabla**, ex-CTO Dift. Pilote **AI Products & Infrastructure** = Albert API. A enseigné l'info bénévolement → sensible au transfert de compétences. Ex-officier de gendarmerie → fibre service public.
  → **Avec lui : zéro buzzword, du concret, des métriques.**
- (Pour mémoire : **Ishan Bhojwani**, co-responsable du dépt, profil produit/beta.gouv — ce sera l'entretien 3, 45 min, après tes congés.)

## 🎬 Déroulé annoncé
1. Retour sur ton **parcours** (≈ pitch 90 s, puis questions)
2. **Cas pratique travaillé ensemble** (la mise en situation)
3. À l'issue : ils te transmettent un **cas écrit à faire chez toi**
4. Réponse définitive visée **fin juillet**

## 🧭 LE réflexe (mise en situation)
**Ne jamais sauter à la techno.** Phrase d'ouverture :
> « Avant de proposer une archi, j'ai besoin de cadrer 2-3 choses — le besoin métier réel, la nature et la sensibilité des données, et les contraintes de sécu/souveraineté. Je peux vous poser quelques questions ? »

Puis les **8 temps** : ① besoin métier → ② données (sensibilité !) → ③ contraintes (RGS, SecNumCloud, AIPD, compétences internes) → ④ critères de succès AVANT de construire → ⑤ approche du simple au complexe (Albert API par défaut, sobriété) → ⑥ archi cible + interop → ⑦ POC → pilote → prod (LLMOps) → ⑧ adoption & transfert.

## 🔫 Tes 3 ancrages
1. **POC fiscal souverain** — RAG retrieve-then-rerank (BM25 + embeddings, reranker CamemBERT), **évalué sur 1 400+ questions réelles**. = leur cas « corpus juridique ». Ton atout n°1.
2. **Serving LLM open-weight on-premise** (Qwen3 ~35B, model-agnostic, routing par criticité) — **c'est Albert API à échelle éditeur**, la brique que Romano pilote.
3. **17 ans Safran/Thales/ArianeGroup** — sécurité, souveraineté, systèmes critiques, multi-acteurs.

## ⛔ Les 5 pièges
Sauter à la techno sans cadrer · oublier la sensibilité des données · promettre du 100 % auto (toujours human-in-the-loop sur le régalien) · zapper l'éval et l'adoption · ignorer Albert/l'existant. Et : **Albert API = plateforme d'inférence, PAS un LLM** (ne pas confondre à l'oral).

## 🎤 Pitch parcours — 90 s
17 ans industrie (Safran/Thales/ArianeGroup, systèmes critiques) → 2 ans IA générative comme CTO/architecte. Deux réalisations : moteur de recherche fiscale 100 % souverain (retrieve-then-rerank, éval 1 400 questions réelles) + serving LLM open-weight on-premise (gateway model-agnostic, routing par criticité = « Albert API à l'échelle d'un éditeur »). Motivation : double rôle archi + accompagnement, et rejoindre un collectif à impact public.

## 🗣️ Deux séquences à savoir dire (répétées le matin même)
**① Cloud US « conforme RGPD »** (mouvement : fait précis → doctrine → alternative) : éditeur de droit américain ⇒ **Cloud Act** s'applique quelle que soit la localisation du datacenter (nationalité de l'entreprise, pas adresse de Francfort) ; doctrine « cloud au centre » ⇒ **SecNumCloud** (RGPD = plancher légal, pas une qualification) ; alternative : open-weight hébergé chez nous + **Albert API**.
**② Évaluation** : jeu de référence construit AVANT avec les métiers, puis par étage — ASR : **WER stratifié** + erreurs sur **entités critiques** ; diarisation : **DER** ; synthèse : complétude des rubriques + fidélité, zéro tolérance sur ce qui engage ; métier : temps agent + **seuil feu vert chiffré**. Ensuite seulement : déploiement progressif (canary). *L'éval décide, le canary exécute.*

## 🎙️ Pipeline audio type (si cas voix/transcription)
Audio → **VAD** (Silero) → **ASR** (Whisper souverain, score de confiance/segment, fine-tuning vocabulaire) → **diarisation** (pyannote — brique fragile : le dire soi-même) → **LLM** (synthèse à structure imposée via Albert API, traçabilité vers le segment source) → **validation humaine** (l'humain signe). *(Chaîne committée dans `nocodeia-process-stack/references/stack.md` le 15/07.)*

## 🔗 Ta stack ↔ leur monde
LiteLLM ↔ **Albert API** · Ollama+Qwen ↔ modèles open-weight souverains · Qdrant+BGE+reranker ↔ brique RAG Albert · Scaleway SecNumCloud ↔ « cloud au centre » · Whisper/VAD/pyannote ↔ cas transcription · Docling+olmOCR ↔ extraction docs · Langfuse+MLflow ↔ éval continue · Keycloak ↔ ProConnect · **Grist = produit DINUM déjà dans ta stack** · le comparatif DGFiP cite ALBERT, Nubo, Cloud Pi Native, SILL, ProConnect.
Phrase de synthèse : « Ma stack de référence, c'est structurellement Albert API à l'échelle d'un éditeur — et mes scénarios vont du SaaS au on-premise NIS2 : je sais placer le curseur de souveraineté. » (Ne pas mettre en avant l'Apple Silicon ; si ça vient : choix TCO pour PME/ETI.)

## 🤝 Adoption & passation — la carte formateur (à ne pas garder en poche)
Dès le début : **binôme** (faire → faire avec → faire faire) · **3 publics** formés (exploitants, utilisateurs → formateurs internes, MOA qui pilote l'éval — le jeu d'éval leur appartient) · artefacts ensuite (doc vivante, manuel d'ops, auto-diag) · **critère de sortie mesurable** (N semaines d'autonomie). « Une archi non appropriée est un échec, même techniquement parfaite. »

## 🪤 Pièges CV & lettre — objections à anticiper
1. **« Transcription de réunions : vous avez livré quoi ? »** (la lettre dit avoir livré sur les 3 sujets de l'offre) → parade honnête : **rien de livré — l'assumer**, puis dérouler le cadrage à la volée (ASR souverain, diarisation, consentement, hébergement) : c'est exactement ce qu'ils testent. ⚠️ **Ne cite pas le RDV vocal comme référence client** : d'après la note corrigée du cerveau (15/07, autre session), c'est une **idée en standby, ni projet ni client** — au mieux « une réflexion en cours », et seulement si François confirme.
2. **« Du hybride + cross-encoder pour ~100 fiches ? »** → justifier (questions réelles ambiguës, fiches proches, exigence Top-1) et **connaître les valeurs exactes Top-1 / Recall@3 / MRR**.
3. **« <200 ms avec un re-ranker ? »** → détailler matériel, taille du cross-encoder, top-k réordonné.
4. **« TCO 5x » cité 2 fois** (DEERS + nocodeia+, même cluster ?) → base de comparaison prête.
5. **« 17 ans » vs dates CV (~22 ans) + trou 2007–2009** → un chiffre, une phrase.
6. **« Vous étiez acheteur, pas architecte »** → logiciel embarqué Thales + specs interop AIR/SOL + ISAE-SUPAERO + brevet. « Je suis *revenu* à la technique. »
7. **Cumul d'activités** (DEERS, nocodeia+, formation — encadré dans le public) → réponse nette : ce que tu arrêtes / cèdes / soumets à autorisation.
8. **Confidentialité** : « administration centrale » et « éditeur cyber » restent anonymes à l'oral (seul le parsing logs = filiale Iliad, nommable sous NDA).

Mineur : lettre en francois@deers.fr (échanges actuels en francois.pina@) · « Stanford Online » = Coursera Andrew Ng.

## ❓ Questions de fin
1. Latitude de choix techno de l'architecte par rapport au socle Albert API ?
2. Les 2-3 cas d'usage ministériels les plus chauds en ce moment ?
3. Vous cadrez, ou vous mettez aussi les mains dedans avec les équipes ministérielles ?

## 💰 Si la rému revient
Fourchette annoncée au round 1 : **71–112 k€**. Tu peux viser le haut sereinement, sans te brader. (Sujet plutôt pour l'étape RH.)

## 🕐 Check avant 14h30
- [ ] Lien visio reçu ? (sinon appel Elsa 13h45–14h00)
- [ ] Chiffres POC fiscal relus + un exemple « difficulté/leçon » prêt
- [ ] Casque + connexion testés, environnement calme
