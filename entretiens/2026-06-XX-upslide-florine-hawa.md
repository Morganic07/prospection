# Entretien UpSlide — Step 3 : Florine Peyrard (Head of Dev) + Hawa Timera

**Date :** à définir · **Format :** visio probable · **Interlocuteurs :** Florine Peyrard (Head of Dev, manager probable) + Hawa Timera (Talent Acquisition, coordination)

> Fait suite au step 2 CTO (François Bard, 2026-06-04 — positif). Voir `2026-06-04-upslide-cto-francois-bard.md` (munitions archi/vision) et `2026-06-04-upslide-freelance-to-hire.md` (trajectoire).

---

## 👤 Profil Florine Peyrard (récupéré LinkedIn — 2026-06-04)

[linkedin.com/in/florine-peyrard-929a16a7](https://www.linkedin.com/in/florine-peyrard-929a16a7) · Houilles (IdF) · 2ᵉ degré, **2 relations en commun** · 311 relations

**Chez UpSlide depuis sept. 2017 — 8 ans, toute la progression en interne :**

| Période | Poste |
|---------|-------|
| 2024 → | **Head of Dev** |
| 2023 | Engineering Manager |
| 2020–2022 | Team Manager |
| 2017–2019 | Senior Developer (.NET — l'add-in Office) |

**Avant UpSlide :** ingénieure C# en ESN/conseil (SGCIB via Margo, Engie via Margo), ingénieure études & dév C embarqué (Zodiac Aerospace via Styrel — moyens de tests, CAN, multithreading), stages Valeo / EADS Innovation Works. **Formation :** INSA Toulouse — ingénieur Génie Physique, spé. Instrumentation (pas pur CS) ; Erasmus DTU Danemark.

**Stack & culture :** C# / .NET (l'add-in Office est SON terrain), C/C++, SQL · **TDD, BDD, Clean Code, Code Review, Sonar, CI, pair programming** · Scrum / agile. Anglais pro.

### Ce que ça change pour l'entretien

1. **Elle a construit SON org eng de zéro, en interne, sur 8 ans** (dev → manager → Head of Dev). Elle a écrit elle-même les parcours de carrière, fiches de poste, packages, onboarding, pipe de recrutement. → Le risque territoire est réel mais **désamorçable par le respect explicite de ce qu'elle a bâti** : tu n'arrives pas pour refaire son org, tu t'y insères.
2. **Ce n'est PAS une profil IA/ML** — elle vient du .NET et de l'embarqué/instrumentation. → La **complémentarité IA/MLOps est sincère** : tu apportes une couche qu'elle n'a pas, sans empiéter sur l'engineering global qu'elle maîtrise. Insiste là-dessus, c'est vrai et rassurant pour elle.
3. **Elle est une vraie craft person** (TDD/BDD/Clean Code/Sonar/pair). → Tes angles « TDD par la culture, pas par décret », pair programming, exemplarité = **exactement son langage**. Parle craft, pas process imposé d'en haut.
4. **Dev self-made venue de la physique/instrumentation** → elle respectera le pragmatique hands-on, pas le théoricien. Ta preuve iTrust (Qwen on-prem) et « je code encore » portent fort avec elle.

---

## 🎯 Cadre actuel du poste (acté au step 2 CTO)

Bard a fait évoluer le cadrage. Deux options ouvertes, **en séquence pas en opposition** :

1. **Tech Lead salarié** — leadership technique hands-on (pose l'archi IA, code avec l'équipe, garantit la pérennité). People management plus tard.
2. **Mission freelance** (définir / installer / mesurer l'archi IA, TJM 750-950, dispo ~sept. 2026) **+ phase 2** = bascule vers lead/Team Leader une fois l'archi posée et /refine montée.

→ La porte est ouverte sur les deux. **Avec Florine, le sujet va être le delivery et l'équipe**, pas la vision archi (déjà validée par Bard).

---

## Ce que Florine évalue (vs Bard)

| | Bard (CTO) — fait | Florine (Head of Dev) — à venir |
|---|---|---|
| Filtre | Profondeur technique, vision, archi | **Delivery, management d'équipe, fit dans SON org eng** |
| Risque qu'elle teste | — | Vas-tu **marcher sur ses plates-bandes** ? (tu es ex-CTO, elle est Head of Dev) |
| Ce qu'elle veut entendre | model-agnostic, MCP, éval | Comment tu fais **monter Larry/Abdou**, ton style de management, pair programming, code reviews, TDD installé par la culture |

⚠️ **Le risque n°1 avec elle : la concurrence de territoire.** Tu as été CTO/fondateur ; elle dirige l'engineering. Désamorce tôt :
> *« Je n'arrive pas faire le job de Head of Dev — c'est le tien. J'arrive porter la couche IA et faire grandir l'équipe /refine techniquement, sous ton org. Complémentaire, pas concurrent. »*

---

## Angles à tenir avec Florine

1. **Management concret, pas théorique** : 1:1s, rétros, culture feedback (« feedback is a gift », leur valeur Trust). Anecdote courte d'un dev que tu as fait monter chez nocodeia+.
2. **Faire monter les juniors** : Larry (business school reconverti dev) et Abdou (passionné archi MS) = équipe à faire grandir. Ton argument « je fais monter les juniors plus vite » tombe pile. Pair programming + exemplarité.
3. **TDD par la culture** : pair programming au début → barre dans la CI → tu écris le 1er test toi-même. Pas par décret. (Sur l'IA non déterministe → pipelines d'éval = le TDD du non-déterministe.)
4. **Ancrage hands-on** : tu codes encore (iTrust, Qwen3.6-35B on-prem). Le 50/50 technique/management n'est pas un vœu pieux.
5. **Posture complémentaire** : tu apportes l'IA/MLOps qu'elle a peut-être moins ; elle garde l'engineering global. Humilité.

---

## Preuve hands-on à dégainer (rappel)

> *« Chez iTrust, éditeur cyber : Qwen3.6-35B on-premise, modèle de 1ère intention pour 30 users, en remplacement de Claude. Enjeu = découplage souverain, la donnée sensible ne sort pas, Claude en escalade. Model-agnostic en prod. »*

---

## Questions à poser à Florine

1. « Comment tu vois l'articulation entre /refine et le reste de l'engineering que tu diriges ? Le Tech Lead IA a quelle autonomie sur l'archi vs la roadmap globale ? »
2. « L'équipe /refine — Larry, Abdou — où ils en sont, qu'est-ce qu'ils ont besoin de développer ? »
3. « Tech Lead vs mission freelance + phase 2 : de ton côté, qu'est-ce qui colle le mieux à comment tu veux structurer l'équipe ? »
4. « Ton style de management à toi, et ce que tu attends d'un Tech Lead dans ton org ? »

---

## Trajectoire à nommer (cohérent step 2)

- **Tech Lead** (ou mission phase 1) = poser l'archi + monter l'équipe techniquement.
- **Team Leader / lead durable** = phase 2, people management quand /refine passe à 7.
- Le freelance/Tech Lead = pied dans la porte ; le lead d'équipe = suite naturelle. Tu ne perds rien, tu enchaînes.

---

## Salaire (si abordé)

- CDI Tech Lead : viser **95-105k€ fixe** (cohérent step 1), + demander BSPCE (30% employee-owned).
- Mission freelance : **plancher 950€/j** (haut de plage = IdF). Ne pas brader pour « gagner » la bascule CDI — deux négos séparées.
