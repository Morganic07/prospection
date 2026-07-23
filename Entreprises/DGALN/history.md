# DGALN — historique du process

**2026-06-25** — Candidature envoyée (lettre + CV) pour le poste « Data product owner et référent(e) IA de la
DGALN » (réf. 2026-2297433). CV titré « Data Product Owner | Référent IA souveraine | MLOps & conduite du
changement ».

**2026-07-08** — Invitation à un entretien par **Cyril Miras** (responsable de la mission numérique, RSSI).
Créneaux ouverts ; François répond en proposant vendredi 10/07 à partir de 15h ou lundi 13/07 avant 15h.

**2026-07-08 (10h30)** — Entretien confirmé au **vendredi 10/07 16h30-17h30 en visio**. ⚠️ Conflit d'agenda
détecté avec la réunion IP SECURE SESHAT V2 étendue à 16h00-17h30.

**2026-07-10** — **Demande de report envoyée** à Cyril Miras (impératif professionnel de dernière minute).
Créneaux reproposés : lundi 13/07 avant 15h en priorité, lundi 20/07 en secours.

**2026-07-10 (16h39)** — **Report accepté** : invitation agenda mise à jour au **lundi 13/07 13h30-14h30, visio**
(https://visio.numerique.gouv.fr/utf-hljv-eba). Pas de mail de réponse, confirmation par l'agenda uniquement.

**2026-07-13 (matin)** — **Enquête LinkedIn sur le pôle Données** (MCP Unipile) avant l'entretien. Découverte
majeure : **le poste est la succession d'Ambroise Coulomb**, parti en juin 2025 — sa fiche LinkedIn décrit le
poste réel et corrige le brief (stack **Superset + Grist** et non Metabase ; **anonymisation avant publication**
comme mission explicite ; **startups d'État**). Profils des collègues identifiés (Marie Péju, Cheikh Niang) ;
data engineer introuvable. Démo bot-dtnum vérifiée en ligne (healthz OK, « mon papa est mort » → fiche décès
en top-1). Détail : `knowledge.md` et `brief-entretien-2026-07-13.md` §8.

**2026-07-13 (13h30-14h30)** — **ENTRETIEN AVEC CYRIL MIRAS (visio) — TRÈS POSITIF.**

### 🟢 Issue : Cyril est intéressé par le profil

Il annonce qu'il **va vérifier auprès des RH s'ils peuvent monter à 90 k€**, alors que François avait demandé
**110-120 k€**. Il ne dit pas ça par politesse : il se positionne en acquéreur et va porter le dossier.

**Ce qui l'intéresse chez François** (ses mots) :
- la **veille IA**, la **rigueur**, et le fait de **savoir choisir la techno selon le contexte** ;
- **gérer l'organisation au quotidien** — collecte et tableaux de bord — avec l'équipe data : priorisation,
  structuration, utilité pour la politique publique et pour ceux qui la mettent en œuvre ;
- **savoir dire non** quand il n'y a pas d'impact sur la conduite de la mission ;
- objectif final : **libérer Cyril pour qu'il se concentre sur le stratégique**.
→ C'est exactement le message « je prends le backlog et le pôle, vous gardez la vision » préparé dans le brief.

### 📅 Calendrier annoncé

| Étape | Échéance |
|---|---|
| Réponse « retenu ou non » | **d'ici fin juillet 2026** |
| Proposition salariale formelle | ~**1,5 mois après**, soit ~**mi-septembre** |
| Prise de poste | **1er octobre 2026** |

**Congés : 45 jours par an** (soit ~20 de plus que le privé, ~8 % du temps de travail annuel — à intégrer dans
la comparaison avec Devoteam).

⚠️ **Piège de calendrier** : la proposition salariale formelle n'arrive que mi-septembre, alors que le
démarrage Devoteam est visé en août. Demande formulée à Cyril : **confirmer la réponse RH sur les 90 k€ dès
qu'il l'a**, sans attendre la proposition formelle — c'est cette réponse-là qui décide, pas l'administratif.
_(à vérifier : la question a-t-elle bien été posée en fin d'entretien ?)_

### Ce que Cyril a décrit du poste et du contexte

- **DGALN** : aménagement du territoire et transition écologique. **Son périmètre à lui : urbanisme, ressource
  en eau, écosystèmes.** (La ressource en eau fait écho à son stage DEAL Guadeloupe et aux modèles dbt Propluvia.)
- La mission est amenée à **répondre aux questions soulevées par telle ou telle proposition de loi**, sur
  l'ensemble des textes → besoin de données prêtes avant qu'on les demande, dans des délais courts.
- **Rôle principal de la DGALN : piloter la mise en œuvre des politiques au niveau régional et local**, et
  veiller au respect des règles — avec les **établissements publics** : **OFB** (biodiversité) et **IGN**
  (cartes, opérateur de la gestion numérique de la donnée territoriale). → dimension pilotage de partenaires
  et de prestataires bien réelle.
- **Mobiliser les LLM au mieux sur le RAG pour améliorer l'efficacité.**
- **Projet : un portail numérique avec différents LLM, permettant aux équipes métier de créer leurs RAG
  elles-mêmes** (RAG self-service). → enjeu majeur : évaluation et héritage des droits d'accès.
- **Fonds Vert** + mission large sur la data : **dispositifs de collecte** (auprès du grand public ou en
  interne) puis **tableaux de bord**.
- **Grand enjeu : fiabilisation de la collecte et détection.** Rôle de l'équipe data **au sein de la partie
  technique qui implémente** : comprendre comment la donnée est collectée et **comment les alertes sont lancées**.
- **Le PO ne code pas** mais doit comprendre les briques et les enjeux, et **organiser le travail technique en
  sprints** avec l'équipe.

### Questions posées à François (pour mémoire, réutilisables)

1. En tant que PO, comment évaluer si un tableau de bord de pilotage est utile ou ne fonctionne pas bien ?
2. Sur des projets à délais stricts, comment gérer le risque entre la technique et les référents métier ?
3. La stack technique, l'organisation du travail en sprints.
4. **Décrire l'IA au sein de l'État en 1 minute.**
5. **Décrire un RAG.**
6. **Question sur MCP.**
7. **Enjeu d'accès aux données** : pour faire des tableaux de bord il faut accéder aux données des SI, mais les
   données personnelles et le secret limitent l'accès et engagent la responsabilité — comment concilier ?
   (⚠️ C'était SA question — son terrain de recherche : CNIL + Imperial Computational Privacy Group.)
8. Avec le recul, les deux cas : **grande entreprise vs freelance**.

### Suites à donner

- [ ] Mail de remerciement à Cyril (dans les 24 h) — y glisser la **demande de confirmation RH anticipée sur
      les 90 k€**, sans attendre la proposition formelle de mi-septembre.
      _(Pas de proposition de démo à Marie Péju / Cheikh Niang — écarté par François le 13/07.)_
- [ ] Arbitrage **DGALN (90 k€ + 45 j de congés, démarrage 1er oct.) vs Devoteam (90 k€ fixe, offre acceptée,
      démarrage août)** — voir `Strategie/history.md`. **Les deux offres sont au même salaire** : l'arbitrage se
      joue sur la nature du poste et les congés, pas sur la rémunération.

**2026-07-21 (15h34)** — **FIN DU PROCESS — la DGALN se retire sur la rémunération.** Réponse de Cyril Miras à
la relance du 15/07 : « Après échanges en interne, les propositions de rémunération qui sont susceptibles de
vous être proposées ne seront vraisemblablement pas à la hauteur de vos prétentions salariales. » Les RH n'ont
donc pas validé les 90 k€ évoqués en entretien. Mail courtois (« échange passionnant et précis »), mais c'est
un retrait : pas de proposition formelle à attendre en septembre. **Conséquence : l'arbitrage DGALN vs Devoteam
n'a plus lieu d'être — Devoteam (signé, démarrage 3 août) reste seul en course.** Statut tracker → `refusé`.
