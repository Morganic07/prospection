# Prépa — Round 2 DINUM · 15 juillet 2026 (Elsa + profil technique)

**Format** : discussion expérience + fiche de poste, puis **mise en situation**.
**Ce qu'ils testent** (poste « architecte technique ») : ta **méthode de cadrage**, ta capacité à **poser les bonnes questions avant de répondre**, tes **choix de briques**, ta gestion des **contraintes (sécurité, données sensibles, souveraineté)**, ton réflexe **éval + adoption**, et ta **clarté de communication**. Ils te comparent à des candidats recyclés d'un autre poste → démarque-toi par la **profondeur technique ET la posture consultant**.

---

## 🧭 LA MÉTHODE DE CADRAGE (à dérouler sur N'IMPORTE quel cas)

> Réflexe n°1 : **ne jamais sauter direct à la techno.** Face à un cas, tu commences par poser des questions de cadrage. C'est exactement ce qu'ils veulent voir chez un architecte d'accompagnement.

**Les 8 temps (dis-les à voix haute, structure ta réponse comme ça) :**

1. **Le besoin métier** (pas la solution) — Quel problème ? Pour qui ? Quelle valeur si résolu ? Combien d'utilisateurs, quelle fréquence, quel volume ? Y a-t-il déjà un process manuel / un existant ?
2. **Les données** — Nature (texte, PDF scannés, audio, structuré) ? **Sensibilité** (données perso, secret fiscal/défense, RGPD) ? Volume, qualité, format, fraîcheur ? Qui en est propriétaire, quels droits d'usage ?
3. **Les contraintes** — **Sécurité & homologation** (RGS, hébergement, SecNumCloud) ? **Souveraineté** ? RGPD / analyse d'impact (AIPD) ? Budget, délais ? SI existant à intégrer ? **Compétences internes** de l'équipe qui reprendra ?
4. **Le succès** — On définit les **critères d'évaluation AVANT de construire**. Quoi mesurer (précision, rappel, taux d'hallucination, satisfaction agent, temps gagné) ? Quel seuil = « bon pour la prod » ?
5. **L'approche** — **Du plus simple au plus complexe.** Est-ce qu'un RAG suffit ? Faut-il vraiment un LLM (sobriété) ? Fine-tuning seulement si nécessaire. Réutiliser **Albert API** comme socle par défaut.
6. **L'archi cible** — Les briques + comment elles s'assemblent + **interopérabilité** avec le SI ministériel + où tournent les modèles (souverain).
7. **La mise en prod** — Trajectoire **POC → pilote (quelques agents) → prod**. LLMOps : monitoring, versioning, évaluation continue, garde-fous, rollback.
8. **L'adoption & le transfert** — Comment les équipes ministérielles s'approprient et maintiennent ? Doc, formation, accompagnement. **C'est là que ta double casquette archi + formateur fait la différence.**

**Phrase d'ouverture type** (à dire avant de plonger) :
> « Avant de proposer une archi, j'ai besoin de cadrer 2-3 choses — le besoin métier réel, la nature et la sensibilité des données, et les contraintes de sécu/souveraineté. Je peux vous poser quelques questions ? »
→ Rien que ça, tu montres la posture d'un architecte d'accompagnement senior.

---

## 🎬 SCÉNARIOS PROBABLES + trame de réponse

Les 4 cas cités dans l'offre. Prépare surtout le **A** (c'est ton POC fiscal → terrain gagné).

### A. Interroger un corpus juridique/réglementaire massif (RAG) — LE cas
*Ex : « Un ministère veut permettre à ses agents d'interroger en langage naturel des milliers de textes réglementaires. »*
- **Cadrage** : volume du corpus ? maj fréquente ? réponses avec **sources obligatoires** (juridique = zéro tolérance à l'hallucination) ? public interne ou citoyen ?
- **Archi** : **RAG** — ingestion + chunking intelligent (structure des textes juridiques : articles, alinéas) → **retrieval hybride BM25 + embeddings** → **re-ranking** (cross-encoder) → génération **avec citations systématiques** de la source. LLM via **Albert API**.
- **Éval** : jeu de questions/réponses de référence, mesure précision du retrieval (recall@k) + qualité des réponses + **taux de citations correctes**. → **ton POC fiscal : 1 400 questions réelles, retrieve-then-rerank, CamemBERT reranker**. Dis-le, c'est EXACTEMENT ce cas.
- **Garde-fous** : jamais de réponse sans source ; « je ne sais pas » assumé ; validation humaine sur cas sensibles.

### B. Extraction d'infos dans documents administratifs
*Ex : « Extraire automatiquement des champs de formulaires/courriers scannés. »*
- **Cadrage** : docs numériques ou **scannés** (→ OCR) ? Structurés/semi ? Volume ? **Données perso** (RGPD ++) ? Tolérance à l'erreur ?
- **Archi** : **OCR** (souverain) → LLM en **extraction structurée** (JSON schema / sorties contraintes) → **validation humaine** sur les cas à faible confiance (human-in-the-loop). Scores de confiance.
- **Points durs** : qualité OCR sur mauvais scans, RGPD (minimisation, AIPD), **jamais 100 % auto** sur de l'administratif à impact citoyen.

### C. Transcription / synthèse de réunions
*Ex : « Transcrire et résumer automatiquement des réunions. »*
- **Cadrage** : audio d'où ? Multi-locuteurs (→ **diarisation**) ? **Confidentialité** (réunions sensibles → tout doit rester souverain/on-premise) ? Besoin = verbatim ou synthèse/actions ?
- **Archi** : **ASR souverain** (type Whisper open-weight hébergé) + diarisation → LLM pour **résumé + extraction des décisions/actions**. Tout en interne, rien qui sort.
- **Points durs** : qualité audio, jargon métier, **RGPD sur enregistrement de personnes** (consentement).

### D. Traitement de dossiers complexes / agent
*Ex : « Aider un agent à instruire un dossier en croisant plusieurs sources. »*
- **Archi** : **agent orchestré** (plusieurs outils/étapes) avec **human-in-the-loop** obligatoire sur décision. Traçabilité de chaque étape.
- **Prudence** : sur du régalien, l'IA **assiste**, ne décide pas. L'insister rassure sur ta maturité.

---

## 🔑 LES RÉFLEXES « MAISON DINUM » à afficher (leur langage)
- **Albert API = socle par défaut.** Ne jamais partir d'une page blanche : « je regarde d'abord ce que le socle mutualisé offre avant de construire ». Interopérabilité.
- **Souveraineté** : hébergement SecNumCloud, modèles open-weight, données qui ne sortent pas.
- **Éval rigoureuse AVANT prod** = la leçon Albert. C'est ton fil rouge, ils l'entendront comme de la maturité.
- **Sobriété** : ne pas dégainer un LLM pour tout ; parfois une recherche classique / une regex suffit. Coût, énergie, GPU souverains limités.
- **Adoption & transfert de compétences** : une archi non appropriée par l'équipe = échec. Ta casquette formateur.
- **Sécurité / RGPD / homologation** (RGS, AIPD) et **accessibilité (RGAA)** si citoyen.
- **Open source / réutilisation** : culture beta.gouv.fr.

## ⛔ PIÈGES À ÉVITER
- Sauter à la techno sans cadrer le besoin. (Erreur n°1 des candidats.)
- Sur-ingénierie / effet « je connais plein de buzzwords ».
- Oublier la **sensibilité des données** et la **sécurité**.
- Promettre du **100 % automatique** sur de l'administratif → toujours prévoir l'humain.
- Oublier **l'évaluation** et **l'adoption**.
- Ignorer **Albert / l'existant** et vouloir tout reconstruire.

## ❓ QUESTIONS À POSER (montre la posture consultant)
Pendant la mise en situation → questions de cadrage (cf. méthode). En fin d'entretien :
- Comment est structuré aujourd'hui le socle (Albert API) et quelle latitude de choix techno côté architecte ?
- Quels sont les 2-3 cas d'usage ministériels les plus chauds en ce moment ?
- Comment travaille le pôle avec les équipes techniques des ministères — vous cadrez, ou vous mettez aussi les mains dedans ?

---

## 🎯 TES ANCRAGES (relie chaque cas à ton vécu)
- **POC fiscal souverain** (RAG retrieve-then-rerank, éval 1 400 questions, CamemBERT) → scénario A **et** preuve de ta culture éval. Ton atout n°1.
- **Serving LLM open-weight on-premise, model-agnostic, routing par criticité** → **c'est Albert API à échelle éditeur.** Montre que tu as déjà bâti leur brique centrale.
- **17 ans Safran/Thales/ArianeGroup** → contraintes de sécurité, souveraineté, systèmes critiques, environnements multi-acteurs = accompagnement ministériel.
- **Casquette formateur** (ClaudeCoder, NocodeIA+) → adoption / transfert de compétences.

## 💰 Rémunération (si le sujet revient)
Fourchette annoncée **71–112 k€** pour ton niveau. 90k = milieu de fourchette, négociable. Le public n'est plus un sacrifice → tu peux être serein et positif, viser le haut de fourchette au moment RH sans te brader.

---

## ✅ À FAIRE avant le 15
- [ ] Guetter l'invitation calendrier d'Elsa (heure à confirmer) + tester le lien visio.
- [ ] Relire son POC fiscal : chiffres exacts, archi, ce qui a marché / les difficultés (pour l'exemple « échec/leçon »).
- [ ] Faire **1 ou 2 répétitions à blanc** de mise en situation (Claude joue l'évaluateur technique).
- [ ] Réviser rapidement : Albert API, ALLiaNCE/Assistant IA, RGS/AIPD, RGAA.
