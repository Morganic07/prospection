# Entretien UpSlide — Step 2 : CTO François Bard
**Date :** jeudi 2026-06-04, 10h00 · **Format :** visio · **Interlocuteur :** François Bard (CTO UpSlide)

> Brief technique/vision. Complète le brief step 1 (`2026-05-26-upslide-team-leader-ia.md`) — voir là-bas : valeurs UpSlide, équipe /refine, profils.
> Ici = les **munitions stratégiques et techniques** travaillées en prépa, à déployer face à un CTO.

---

## 🔄 SCÉNARIO ACTUALISÉ : mission freelance d'architecture (pas le CDI)

UpSlide envisage désormais une **mission freelance longue** plutôt que le CDI Team Leader.

- **Nature :** longue mission — **définir, installer, mesurer** l'architecture IA
- **TJM proposé :** 750-950€/jour
- **Dispo annoncée :** sous 2-3 mois (~sept. 2026), le temps d'écluser les missions en cours et de ne plus en accepter → signal d'engagement, bien joué
- **Avantage :** compatible avec ton statut freelance actuel (pas besoin de fermer nocodeia+)

### Pourquoi c'est un bon fit
"Définir → installer → mesurer" recoupe **exactement** ton positionnement :
- **Définir** = archi IA pérenne (model-agnostic, MCP comme couche d'intégration, découplage modèle/produit)
- **Installer** = MLOps, mise en place concrète (tu es hands-on, pas advisory)
- **Mesurer** = **pipelines d'évaluation** = ta priorité n°1 + leur valeur "ROI mindset" + ce qui rend l'IA **certifiable** auprès des clients finance

→ Cadre la mission ainsi : *"Définir l'archi IA, installer les pipelines d'éval + la couche MCP, et mesurer avec des métriques qui rendent l'IA certifiable pour vos clients."*

### Négo TJM — plancher 950 (IdF)
- La plage 750-950 = **province (750) → Île-de-France (950)**. Tu es en IdF → **ton plancher c'est 950, pas le milieu de plage.** Ne pas se laisser ancrer sur 850.
- ⚠️ La plage a déjà été annoncée — donc **se positionner clairement sur le 950 (haut = IdF)**, c'est leur propre logique géographique, imparable.
- Même 950 reste **bas pour un archi IA senior IdF profil CTO** (marché IdF ce niveau : 1000-1200€). Marge pour pousser si le scope s'élargit.
- **Position d'ouverture : 950€.** Argument : *"950 c'est le tarif IdF de votre plage, déjà sous mon TJM habituel. Vu le scope — définir/installer/mesurer — on est sur du structurant, pas de l'exécution."*
- Le levier : tu ne vends pas des jours, tu vends une archi qui tient + une IA certifiable. Ça justifie le haut de plage sans discuter.
- Annualisé ~210 j. : 950€ = ~200k€ CA

### Questions à clarifier jeudi
1. **Durée et livrables** de la mission (combien de mois, jalons "définir/installer/mesurer") ?
2. **Freelance-to-hire ?** Est-ce une porte vers le rôle de lead, ou mission d'archi tout court ?
3. **Périmètre management** : tu encadres /refine pendant la mission, ou tu interviens en archi transverse ?
4. **Mesure du succès** : quels KPI attendus en fin de mission ?

> ⚠️ Garde en tête ME.md : ta préférence de fond était le CDI + équipe + ancrage durée. La mission freelance est un excellent **pied dans la porte** si elle mène quelque part. Fais préciser la trajectoire.

---

## ⏳ À FAIRE AVANT JEUDI 10h — session archi dédiée

Travailler ensemble **2-3 architectures candidates** pour la couche IA d'UpSlide, à présenter au CTO :
- Calées sur leur stack : TS/React + C#/.NET Core, Azure, GPT-4, MCP, Track Changes, Modeling
- Structurées en **définir / installer / mesurer**
- Avec arbitrages explicites (model-agnostic vs mono-fournisseur, MCP interne vs exposé, où placent l'éval, build vs buy)
- Objectif : arriver avec des propositions concrètes + questions de cadrage, pas des généralités

→ Lancer cette session dès que dispo (idéalement mer. 2026-06-03).

---

## Profil François Bard (LinkedIn, vérifié)

| | |
|---|---|
| **Poste** | CTO depuis **juillet 2025** (récent) — avant : Head of Engineering (2020-25), Lead Dev (2018-20), Software Engineer (2014-17) |
| **Ancienneté** | Chez UpSlide depuis **2014** — a vu la boîte passer de 10 à 150. Mémoire technique du produit |
| **Formation** | **École Centrale Paris** + **Keio University Tokyo** (Master Computer Network) |
| **International** | 2 ans Japon, 3 ans Taïwan ; .NET chez **eFront** (logiciel GRC = Governance/Risk/Compliance, finance) |
| **Stack** | .NET, C#, Azure, MSSQL, WPF, Office automation — profil Microsoft pur, monté du code |
| **Langues** | FR natif, EN full pro, JP/ZH/DE notions |

### 🔑 Sa philosophie (bio LinkedIn, verbatim)
> *« I love tech but **hate hype and solutionism**. **Maintainable code >> any code**. »*

C'est exactement ton positionnement archi pérenne. **C'est le filtre n°1 de cet entretien.**

| Avec lui, FAIS | ÉVITE absolument |
|---|---|
| Maintenabilité, pérennité, dette technique | Survente "IA révolutionnaire", buzzwords |
| "Ce qui reste dans 2 ans, pas la feature du trimestre" | Solutionnisme IA magique |
| Honnêteté sur les limites des LLMs | Promettre que l'IA résout tout |
| Concret, hands-on, ROI mesuré | Théorie, name-dropping |

### Leviers de connexion
1. **Centraliens** tous les deux (lui Paris, toi Nantes) — même réseau, glisser naturellement.
2. **Background compliance/finance** (eFront GRC) → ton angle **IA certifiable / audit** résonne direct.
3. **CTO depuis 8 mois** → il structure encore sa vision tech globale. La mission archi IA = poser SES fondations. Tu arrives pile au bon moment, sur un domaine (LLM/MLOps) qu'il maîtrise moins que toi.
4. **Complémentarité** : ne lui fais pas la leçon sur SA stack (.NET, il l'a construite). Tu apportes la couche IA/archi moderne. Posture humble + complémentaire.

---

## Posture face à un CTO

François Bard juge la **profondeur technique** et la **vision**, pas le fit RH (déjà validé par Hawa). Avec lui :
- On va sur le fond : architecture, eval, MCP, dette, scalabilité
- Tu peux dérouler les analyses stratégiques (moat, menace plateforme) — c'est SON niveau
- Montre que tu as une opinion, pas juste des connaissances
- ⚠️ Il a tout construit et déteste le hype : **propose, ne plaque pas**. Pose des questions sur ses choix avant d'affirmer. Concret > impressionnant.

---

## 1. Architecture IA pérenne (ton positionnement central)

Tu n'arrives pas gérer un backlog — tu poses des fondations qui survivent aux migrations. **Ancrage hands-on :** ton freelance (nocodeia+, DEERS) est de l'ingénierie IA dans l'architecture, récente et concrète → tu es architecte ET tu codes encore.

**4 piliers d'une couche IA qui tient en prod :**

1. **Pipelines d'évaluation** — sans éval auto, pas d'itération sans régression. En finance = ce qui rend l'IA *certifiable* (compliance).
2. **Architecture model-agnostic** — les LLMs changent tous les 6 mois. Isoler le modèle derrière une couche d'abstraction (gateway type LiteLLM ou orchestration custom) → changer de modèle sans réécrire le produit.
3. **MCP = couche d'intégration** — se brancher aux plateformes (Anthropic/OpenAI) via outils UpSlide bien définis ; modèle interchangeable derrière. Pas de lock-in.
4. **Observabilité + garde-fous** — tracing des décisions IA, monitoring coût/latence/qualité, guardrails. Non négociable en finance.

**Phrase d'ancrage :**
> *"Mon rôle ce n'est pas la feature IA du trimestre. C'est construire la couche IA d'UpSlide pour qu'elle tienne quand les modèles, les plateformes et les usages auront changé trois fois."*

---

## 2. Le moat (stratégie de défense produit)

Question stratégique : qu'est-ce qui empêche un concurrent — ou une plateforme générique — de copier UpSlide ? 3 axes, du plus solide au plus offensif :

| Axe | Idée | Pourquoi c'est défendable |
|---|---|---|
| **Données** | RAG + fine-tuning sur les docs clients (opt-in, anonymisé) → modèle qui comprend *leur* façon de faire | Personne d'autre n'a les millions de slides financières de Rothschild/BNP. Un Consistency Check qui connaît les conventions maison > générique |
| **Workflow** | Devenir l'agent qui orchestre toute la chaîne : Excel model → narratif → deck → vérif → export signé | Un analyste qui a automatisé son closing avec UpSlide ne part plus. Agents verticaux finance, pas features IA génériques |
| **Confiance / réglementaire** | Couche d'audit certifiable : chaque décision IA tracée, expliquée, rejouable | "ChatGPT a vérifié" ne vaut rien pour un compliance officer. Aucun généraliste ne fera ça |

**Ce que tu proposes en priorité :**
> *"Je ferais de l'eval pipeline la priorité n°1 — pas pour la qualité interne, mais pour pouvoir dire aux clients que l'IA est certifiable. C'est le fondement sur lequel tout le reste se construit."*
(Cohérent avec leur fiche : "implémenter des pipelines d'évaluation".)

---

## 3. Menace macro : Anthropic → plateforme enterprise agent

Si Microsoft + Claude via MCP devient natif dans Office, UpSlide perd son layer IA générique.

```
Anthropic/Microsoft    →  infrastructure LLM + agent runtime
UpSlide (aujourd'hui)  →  features IA dans Office (couche fine)
UpSlide (demain)       →  workflows financiers propriétaires, certifiables,
                          avec données clients
```

UpSlide a déjà pris le bon pari (MCP dans /refine) — ils se branchent au lieu de résister. Le risque : rester trop longtemps sur la couche fine et se faire absorber.

**Angle à tenir :**
> *"Anthropic qui construit une plateforme agent, c'est une validation de votre pari MCP — mais ça crée une horloge. Il faut monter vers les workflows financiers propriétaires et accumuler les données clients avant que ces plateformes deviennent génériques en finance. Sinon on devient un plugin parmi d'autres."*

**Argument perso :** c'est exactement ce que tu fais chez nocodeia+ — des agents verticaux au-dessus des plateformes génériques. Tu l'as vécu, tu ne théorises pas.

---

## 4. Analyse concurrentielle (si "comment un concurrent vous attaquerait ?")

Pas feature-par-feature (perdu d'avance). L'angle d'attaque réaliste :

1. **AI-first, pas add-in-first** : agent Claude + MCP qui accède aux fichiers via Graph API. Pas d'install VSTO, pas de déploiement IT → contourne le frein installation enterprise d'UpSlide.
2. **Freemium bottom-up** : UpSlide vend top-down (cycle 6-12 mois). Un concurrent entre par l'analyste individuel ; quand 50 l'utilisent, l'achat enterprise suit.
3. **Prix** : UpSlide est cher (enterprise only). Un SaaS self-serve à 30-50€/user/mois attaque le mid-market non adressé.

**Leur défense (ce que tu protégerais) :**
> *"Vos deux remparts c'est l'Excel↔PPT linking et la confiance enterprise. La priorité défensive : rendre ces deux éléments encore plus irremplaçables."*

---

## 5. "L'IA d'UpSlide, c'est pas déjà ce que fait Claude ?" (objection produit)

Non. ~90% des features UpSlide ne sont PAS de l'IA (Excel↔PPT link, Content Library, tombstones, Financial Modeling = tooling Office construit sur 10+ ans). Différences clés vs un chat générique :

| | Claude/ChatGPT | UpSlide |
|---|---|---|
| Intégration | Copier-coller depuis un chat | Natif dans PPT/Excel/Word |
| Données Excel | À copier | Lit les cellules liées directement |
| Brand compliance | Aucune connaissance charte | Templates entreprise embarqués |
| Workflow finance | Générique | LBO, tombstones, disclaimers IB |
| Audit trail | Rien | Track Changes, historique |

**Le vrai moat :** être natif dans le workflow d'un analyste IB qui ne quitte jamais PowerPoint. Claude est dans un autre onglet = friction énorme dans leur monde.

---

## 6. "C'est dur à reconstruire avec l'IA ?" (ex : Track Changes PPT)

Pattern général à tenir : **l'IA effondre le temps de dev, pas le temps de fiabilisation.**

- Prototype Track Changes PPT (PPTX = ZIP de XML → diff) : 80% du code en 2 jours avec Claude Code.
- Les 20% qui résistent : définir "qu'est-ce qu'un changement", distinguer édition humaine vs refresh de donnée liée, XML des graphiques, UI dans le volet Office JS, fiabilité sur 300 slides / 15 versions / co-authoring.
- **Le moat n'est plus dans le code — il est dans les 10 ans de bugs remontés par des analystes IB à 2h du matin avant un closing.**

> *"Claude peut écrire le code 5× plus vite, mais il ne connaît pas les edge cases COM d'Excel 2016 ni ce qu'un analyste fait avant un closing. C'est ça votre vraie barrière."*

---

## Stack UpSlide (rappel, vérifié)

- Frontend 80% : **TypeScript + React** · Backend 20% : **C#/.NET Core, ASP.NET, EF, SQL Server** · Infra **Azure**
- .NET 4.8 = contrainte sur une partie de l'add-in (VSTO), pas la stack principale
- Monitoring : Sentry, Datadog, App Insights · Tests : NUnit, Fluent Assertions, Moq, React Testing Library
- LLMs : GPT-4 + successeurs (fine-tuning + prompt engineering). Modèles exacts non publics → poser la question
- Chantiers /refine confirmés : **MCP** (actions LLM dans UpSlide), **Track Changes PPT**, **Modeling** (audit modèles financiers)
- Exigences fiche : clean code + **TDD** (prépare comment tu l'imposes : pair programming, code reviews)

---

## Questions à poser au CTO (montre la hauteur de vue)

1. "Comment tu vois l'articulation entre /refine (capacité IA transverse) et les squads verticales FA & AI / IB & AM ? Gouvernance IA centralisée ou autonome par squad ?"
2. "Quel est l'état actuel des pipelines d'évaluation — c'est en place ou à construire ? C'est là que je mettrais la priorité."
3. "Sur le model-agnostic : vous êtes mono-fournisseur (GPT-4) ou vous avez une couche d'abstraction pour switcher ?"
4. "MCP : vous l'utilisez comme couche d'intégration interne ou vous visez l'exposition à des clients/agents externes ?"
5. "Ta vision du risque plateforme (Anthropic/Microsoft natif dans Office) — comment tu le regardes côté roadmap ?"
6. "Le 50/50 hands-on/management du Team Leader — dans la pratique, ça ressemble à quoi sur une semaine type ?"

---

## Cohérence à tenir (lettre ↔ pitch ↔ step 2)

- Équipe : dire **"3 aujourd'hui → 7 à terme"** (la lettre disait "4 à 6" — donner le bon chiffre montre que tu as creusé)
- Posture : architecte qui code encore — ni "trop senior pour coder", ni "simple TL"
- Choix du build vs conseil : c'est un **choix** (ancrage produit dans la durée), pas un repli
