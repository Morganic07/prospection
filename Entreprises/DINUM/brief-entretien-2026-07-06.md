# Brief entretien — DINUM · Architecte de Solutions IA (Accompagnement ministériel)

**Quand** : lundi 6 juillet 2026, **14h30** · **visio 15 min** → https://visio.numerique.gouv.fr/tgm-mdgw-nuj
**Nature** : screening de qualification (fit + motivation), PAS l'entretien technique.
**Interlocutrice** : Elsa Le Duigou. **En cc du dossier** : Nathanaël Romano (Deputy Head of AI), Ishan Bhojwani (co-responsable dépt IA dans l'État).
**Poste** : accompagner les ministères à intégrer techniquement des solutions IA (cadrage archi → mise en prod). Sujets : corpus juridiques massifs, extraction docs administratifs, transcription de réunions. Enjeu clé : **adoption des briques mutualisées du socle IA de l'État + interopérabilité**. Paris (Ségur), Cat A, télétravail possible. Date limite 12/07.

---

## 🎤 PITCH — ~60-90 s (langage parlé, à dire à Elsa)

> « Bonjour Elsa, merci de me recevoir. Alors moi c'est François. Pour faire simple : j'ai passé 17 ans dans l'industrie, chez Safran, Thales, ArianeGroup, sur des systèmes très critiques. Et depuis deux ans je suis à fond sur l'IA générative, comme CTO et architecte.
>
> Deux exemples qui je pense vont vous parler. J'ai construit pour une administration centrale un moteur de recherche sur des documents fiscaux, entièrement souverain — je peux revenir sur la technique avec vos équipes, mais l'idée c'est qu'il a été vraiment évalué, sur plus de 1 400 questions réelles. Et j'ai aussi mis en production un LLM open-weight en interne, on-premise, pour un éditeur de cybersécurité.
>
> Ce qui me tente vraiment dans le poste, c'est le côté "archi + accompagnement". Parce que pour moi une solution IA, si les équipes se l'approprient pas et savent pas la faire tourner ensuite, elle sert à rien. Et ça, ce double rôle architecte et formateur, c'est exactement ce que j'aime faire.
>
> Et honnêtement, au-delà de la mission, ce que je cherche c'est aussi de rejoindre un collectif. J'ai beaucoup construit tout seul comme CTO, là j'ai envie de bosser dans une équipe, avec une vraie ambition commune et un impact public. Et c'est vraiment l'impression que me donne votre département. »

**Règle d'or** : 15 min → concis. Pose UNE munition, laisse-la creuser. Garde le détail technique pour l'étape Nathanaël. Ne récite pas — ce sont des repères, pas un texte à lire.

---

## 🔫 3 munitions (dans l'ordre de priorité)

1. **POC administration centrale FR** — moteur de recherche doc fiscale 100 % souverain, retrieve-then-rerank (BM25 + embeddings, re-ranking cross-encoder CamemBERT), évalué sur 1 400+ questions réelles. → colle à « corpus juridiques / extraction docs administratifs ».
2. **Serving LLM open-weight on-premise** (Qwen3 ~35B) pour éditeur cyber : abstraction model-agnostic, routing par criticité, éval continue. → le socle technique souverain dont les ministères ont besoin.
3. **17 ans Safran / Thales / ArianeGroup** — environnements complexes, contraintes sécurité + souveraineté. Crédibilité de bâtisseur.

---

## ❓ 3 questions à poser (montrent que je pense « archi de l'État »)

1. Quelle est la maturité actuelle du **socle IA mutualisé** (Albert, briques LLM souveraines) et où ce poste s'y branche-t-il ?
2. Le rôle est-il plutôt **cadrage/conseil** auprès des ministères, ou aussi **hands-on** sur les intégrations ?
3. Statut **contractuel Cat A** : fourchette et durée de contrat ?

---

## 🤖 Albert — le produit du département (à maîtriser, à manier avec finesse)

**Ce que c'est** : la suite d'IA générative de l'État, développée par **Etalab / DINUM** — le département de l'entretien. Trois briques :
- **Albert API** — plateforme d'inférence interministérielle : accès **sécurisé + souverain** aux modèles génératifs, hébergée en **SecNumCloud**, avec brique **RAG** intégrée. → C'est LE « socle mutualisé » cité dans l'offre.
- **Albert Conversation** — le chatbot démonstrateur (renommé « Assistant IA »).
- **Albert Data** — agrégateur de bases de données publiques de référence.
- Idée directrice (mots de Nathanaël Romano) : prouver que l'État peut déployer des modèles commerciaux ET open-source sur une **infra maîtrisée**, aussi accessibles aux ministères que les outils du privé.

**⚡ Albert = plateforme d'INFÉRENCE, PAS un LLM** (ne pas confondre à l'oral) :
- Albert API = la **couche d'accès souveraine** (SecNumCloud) qui sert des LLM via une API unifiée + brique RAG. Un « **LLM-as-a-service de l'État** ».
- Les **LLM**, ce sont les **modèles servis derrière** : open-weight (Llama, Mistral open, Qwen…) puis **Mistral** pour l'Assistant IA 2026.
- **Analogie** : Albert API = le « **Bedrock / OpenRouter de l'État** » — pas un concurrent de GPT/Mistral, mais la **couche souveraine par-dessus** qui route vers le bon modèle.
- **👉 Argument le plus fort (surtout face à Nathanaël)** : ma **munition n°2** (serving LLM open-weight on-premise, couche d'abstraction model-agnostic, routing par criticité) est **conceptuellement Albert API à échelle éditeur**. À dire : *« ce que vous faites avec Albert API, j'en ai construit une version pour un éditeur cyber : une couche d'inférence model-agnostic devant des modèles open-weight »* → je montre que j'ai **déjà bâti leur brique centrale**.

**Le point sensible (connaître, NE PAS attaquer)** :
- Le **chatbot** (maisons France Services) a connu un **échec médiatique** : info fausse donnée au PM en démo télévisée (carte d'identité « gratuite » au lieu de 25 €), puis ratés documentés par Cash Investigation.
- 2026 : la DINUM annonce qu'Albert **ne sera pas généralisé « dans sa forme actuelle »**. Convergence décidée par le PM Lecornu (mai 2026) vers 2 solutions plus robustes → nouvel **« Assistant IA »**, porté par **ALLiaNCE**, intégrant des modèles **Mistral** (testé sur ~10 000 agents jusqu'à juin 2026).
- **Nuance clé** : PAS un abandon. C'est le **chatbot** qui a échoué ; **Albert API / le socle interministériel** reste vivant et central — et c'est là que s'inscrit le poste.

**Comment le jouer à 14h30** :
- Citer **Albert API comme le socle** que je veux servir (adoption des briques mutualisées + interopérabilité = mot pour mot l'offre) → montre que j'ai fait mes devoirs.
- **Ne jamais pointer l'échec du chatbot** comme une critique (leur bébé, sujet douloureux). Si ça vient, angle constructeur : *« le vrai enjeu, c'est l'évaluation rigoureuse avant mise en prod — un système qui hallucine sur un cas public, c'est rédhibitoire »* → **enchaîner sur la munition n°1** (POC fiscal évalué sur 1 400 questions). C'est exactement la leçon qu'ils ont tirée d'Albert : mon profil répond à leur point faible.
- Le distinguo **« API/socle solide » vs « chatbot à fiabiliser »** me positionne comme quelqu'un qui comprend leur trajectoire, pas juste les buzzwords.

---

## 💬 Réponses aux questions probables d'Elsa (en oral)

**« Pourquoi le public / pourquoi la DINUM ? »**
> « Parce que j'ai envie que ce que je construis serve à quelque chose de plus grand qu'une boîte. J'ai passé 17 ans dans l'industrie et deux ans à faire de l'IA en privé — mais les sujets qui me font vraiment lever le matin, c'est ceux à impact public : rendre un service administratif plus simple, aider un agent à retrouver la bonne info. Et sur l'IA, l'État a un rôle unique à jouer sur la souveraineté et l'éthique, que le privé n'aura jamais. C'est là que je veux mettre mon expertise. »

**« Vous avez conscience de l'écart de rémunération avec le privé ? »** *(question quasi certaine — reste serein, ne pas mentir sur l'offre Devoteam)*
> « Oui, complètement, je ne le découvre pas. J'ai des opportunités dans le privé, et financièrement je sais que le public c'est un autre monde. Mais à ce stade de ma carrière, ce que je cherche c'est le sens et le collectif, pas de maximiser ma fiche de paie. Je viens avec les yeux ouverts. »
> ⚠️ Ne PAS donner de chiffre du privé spontanément. Si elle demande tes prétentions : rester ouvert (« je m'adapte à la grille contractuelle Cat A, l'important pour moi c'est le poste »).

**« Quelle est votre disponibilité ? »**
> « Je suis disponible rapidement / à discuter selon vos délais. » *(adapter à ta vraie dispo)*

**« C'est quoi votre plus gros échec / une difficulté rencontrée ? »**
> Prendre un vrai exemple technique honnête (ex. un premier POC qui hallucinait → d'où l'obsession de l'évaluation rigoureuse). Montre l'humilité + la leçon apprise = pile leur culture post-Albert.

**« Vous vous voyez plutôt hands-on ou cadrage ? »**
> « Les deux, et c'est ça qui me plaît dans ce poste. Je suis un architecte qui sait mettre les mains dans le code, mais mon rôle c'est aussi de cadrer et de faire monter les équipes en compétence. »

---

## 👥 Fiches interlocuteurs

### Elsa Le Duigou — interlocutrice 14h30 (future N+1/N+2)
Adjointe au chef du **pôle Accompagnement IA** (le pôle du poste), depuis 08/2025.
- Parcours politiques publiques numériques → gouvernance IA. Ex-beta.gouv.fr (portefeuilles Santé/Cyber/IA), min. Culture, Institut français.
- Profil non-tech, montée en compétence IA récente (certifs ML, **AI Governance BlueDot**). Grosse activité **d'enseignement** (Sciences Po, INSP, Mines, IRA). Sensibilité « IA pour l'impact social ».
- **Angle** : jouer la **posture formateur / adoption / pédagogie**. Elle juge le fit et la motivation, pas la profondeur technique.
- 🔗 linkedin.com/in/elsa-le-duigou-869bb311b

### Nathanaël Romano — cc — patron technique
Deputy Head of AI, DINUM (co-dirige le dépt), depuis 09/2025.
- Profil tech lourd : ex-**CTO Dift**, Tech Lead **Nabla** (santé/LLM), **ML Engineer @ Google**, Deep Learning @ Caption Health. **X + M.S. Stanford**.
- **Angle** : c'est lui qui challengera la technique à l'étape suivante. Être **précis et honnête** sur chiffres/archis — il verra le bluff.
- 🔗 linkedin.com/in/nathanaelromano

### Ishan Bhojwani — destinataire candidature, cc — patron produit/stratégie
Co-responsable du dépt « IA dans l'État », ~8 ans DINUM.
- Ex-responsable **beta.gouv.fr**, product/portfolio manager public. HEC + Sciences Po + Le Wagon. Opère le **socle interministériel d'IAG**.
- **Angle** : le « socle mutualisé » de l'offre, c'est SON produit. Logique start-up d'État / briques mutualisées / interopérabilité.
- 🔗 linkedin.com/in/ishan-b

---

## 🧭 Lecture stratégique
- Les 3 viennent de la **culture beta.gouv.fr** (start-up d'État) → ton, tutoiement, pragmatisme produit. Elsa te tutoie déjà par mail.
- Trio de patrons **tous en poste depuis sept. 2025** → département en **structuration** : ils cherchent des **bâtisseurs**, pas des exécutants. Mon profil CTO/archi + industrie = crédibilité de constructeur.
- Passerelle culturelle possible : le service IA/emploi « Demain j'ai un Poste » (Rudolf) présenté à l'incubateur beta.gouv.fr.
- Fil rouge : **souveraineté + évaluation rigoureuse** = ADN de l'équipe.

## ⚠️ Vigilance
- Format 15 min : rester concis, ne pas dérouler les 3 munitions.
- Cohérence adresse mail : compte = `francois.pina@deers.fr` (la lettre affichait `francois@deers.fr`).
- Enchaînement : 16h00 Devoteam / Frédéric Simons (visio meet.google.com/kjm-zubt-cdr).
