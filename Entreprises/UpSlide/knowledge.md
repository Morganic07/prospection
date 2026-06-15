# UpSlide — Knowledge Base

_Dernière mise à jour : 2026-06-01_

## Identité

| | |
|---|---|
| **Type** | SaaS B2B, franco-britannique |
| **Fondé** | Paris + Londres |
| **Investisseur** | Partech (minoritaire ~30%, 2023) |
| **Certifications** | B Corp (score 96.2, nov. 2022) · Microsoft Solutions Partner (7+ ans) |
| **Effectif** | ~181 employés (PitchBook, avr. 2026), dont 30 développeurs — croissance +23% / an |
| **Bureaux** | Paris, Londres, New York, Berlin, Singapour |
| **CPO** | Matteo Bordin (recruté récemment) |

## Produit

Add-in Microsoft 365 natif (PowerPoint, Excel, Word, Outlook, Power BI) ciblant les équipes finance et conseil.

**Positionnement** : « la couche de précision qui rend les outputs IA réellement utilisables ». Complémentaire à Copilot (pas concurrent), dédié aux ~10M de professionnels finance vs les 350M d'utilisateurs Office génériques.

### Fonctionnalités clés

| Feature | Description |
|---|---|
| Excel↔PPT/Word Link | Liaison dynamique : les tableaux/graphiques se mettent à jour automatiquement |
| AI Consistency Check | Vérifie cohérence chiffres, narration, mise en forme dans les docs financiers (due diligence, investment memo, fund reports) — directement dans le volet commentaires PPT |
| Content Library | Assets approuvés centralisés (slides, logos, disclaimers, tombstones, bios) |
| PowerPoint Track Changes | Suivi de modifications construit maison (PPT n'a pas de natif) |
| Template Management | Distribution centralisée avec brand compliance |
| Financial Modeling Tool | Construction et audit de modèles LBO/M&A dans Excel |
| PDF to Excel | OCR + extraction tableaux |
| Logo Finder | Logos HD directement dans PPT |

### Clients nommés
BNP Paribas CIB, Citi, UniCredit, Rothschild, KPMG — secteurs : Wealth Management, Financial Advisory, Asset Management, Big 4

## Stack technique

| Couche | Technologie |
|---|---|
| Frontend (80% du codebase) | TypeScript + React |
| Backend (20%) | C# · .NET Core · ASP.NET · Entity Framework · SQL Server |
| Infrastructure | Azure (Microsoft Cloud Partner) |
| Monitoring | Sentry · Datadog · App Insights |
| Tests | NUnit · Fluent Assertions · Moq · AutoFixture · React Testing Library |
| Qualité | ESLint · TDD (affiché comme valeur) |

> Note : .NET 4.8 apparaît dans certaines offres pour des parties spécifiques de l'add-in (contrainte Office), mais n'est PAS la stack principale.

## Organisation tech (juin 2026)

30 développeurs · 6 squads :

| Squad | Mission |
|---|---|
| **/refine** | IA générale — UX document creation/formatting. 3→7 membres (Larry, Abdou, Camille + 4 recrutements) |
| **/verify** | ? |
| **/generate** | ? |
| **/asset** | ? |
| **/trace** | ? |
| **/platform** | Infrastructure transverse |

L'IA est transverse à au moins 3 squads : `/refine`, `FA & AI`, `IB & AM`.

## Stratégie IA 2026

**Chantiers /refine squad (confirmés) :**
1. **MCP** (Model Context Protocol) — faire exécuter des actions LLM directement dans UpSlide
2. **Track Changes PowerPoint** — construit maison
3. **Modeling** — création et audit de modèles financiers fiables

**LLMs utilisés** : GPT-4 et successeurs (fine-tuning + prompt engineering). Les modèles exacts en production ne sont pas publics — ne pas spéculer en entretien, poser la question.

**Positionnement vs Copilot** : complémentaire. UpSlide s'est inscrit dans le Copilot Partner Community pour connecter Copilot à sa Content Library propriétaire.

## Modèle de monétisation IA

- Pricing principal : per user / per year, minimum 5 licences, devis personnalisé
- **AI Credits** : upgrade séparé, pool partagé au niveau compte, consommé par feature selon taille/complexité du document. Expiration annuelle, pas de rollover.
- Quand le pool est épuisé : les features IA se désactivent jusqu'au renouvellement ou achat de crédits supplémentaires.

## Questions ouvertes pour l'entretien

1. **Gouvernance IA** : comment le Team Leader /refine articule son rôle avec les squads FA & AI et IB & AM ? Architecture transverse ou squads autonomes ?
2. **Stack LLM précise** : GPT-4o ? Claude ? Mistral ? Framework d'orchestration (LangChain, LangGraph, custom) ?
3. **Roadmap /refine** : quels chantiers après MCP + Track Changes + Modeling ?
4. **Ratio hands-on / management** : la fiche dit ~50/50, mais dans la pratique ?

## Éléments à NE PAS citer (non vérifiés)

- « 4x plus d'erreurs détectées que ChatGPT » — claim marketing non sourcé
- Les 165+ employés — remplacé par ~181 (PitchBook avr. 2026)
- Les LLMs précis en production (OpenAI, Claude, etc.) — non confirmé publiquement

## Positionnement de François pour ce poste

**Fit fort :**
- CTO nocodeia+ : produit IA en production, management d'équipe, vision
- Formateur IA : transmission, pair programming, coaching
- Connaît les deux LLMs mentionnés (Claude, GPT-4) côté usage + architecture
- Architecte IA : comprend le layer MCP, les pipelines d'évaluation, l'orchestration

**Point à préparer :**
- TypeScript/React : pas son terrain principal (architecte > hands-on frontend)
- C#/.NET Core : à évaluer selon profil backend
- Positionner en "j'encadre des experts, je ne code pas tout seul"
