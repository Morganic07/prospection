# Thales LAS Élancourt : le besoin, et Mickaël Parlow

> Écrit le 2026-09-16 par Raichu. Deux sources dans la journée.
> 1. Le matin, une reconstitution par indices publics, l'invitation étant arrivée sans description.
> 2. À 10h30, **l'appel d'Aurore Bourçois à François, qui donne le besoin réel.** Il fait foi.
>
> Écart à retenir : la reconstitution du matin plaçait le sujet sur les données d'atelier du MES.
> C'est faux. Le sujet est la **mise en place d'une squad IA**, et le premier chantier technique
> est la **capitalisation de la connaissance documentaire**.

## Le dispositif, dit par Aurore le 2026-09-16 à 10h30

**Devoteam vend un dispositif squad.** Mickaël Parlow a besoin d'être accompagné dans la mise
en place d'une **squad IA** chez Thales LAS. La squad évolue dans le temps : **doublement, voire
triplement des effectifs en un an.** L'enjeu d'accélération sur l'IA est fort au niveau de LAS.

**La composition retenue par Mickaël après la présentation de mi-août : trois personnes.**

| Rôle | Titulaire projeté |
|---|---|
| Architecte | **François** |
| AI engineer | à staffer |
| PO IA (Product Owner IA) | à staffer |

**Le travail attendu de l'architecte, mot pour mot d'Aurore : les prendre par la main et
réfléchir avec eux.** Cinq objets nommés :

1. quelle architecture mettre en place ;
2. quel cadre de gouvernance ;
3. comment opérer le choix des modèles ;
4. les enjeux FinOps (Financial Operations, le pilotage du coût de consommation) ;
5. la gouvernance et la responsabilité des IA, en particulier agentiques.

Sur ce dernier point, la question d'Aurore telle qu'elle la pose : un agent qui prend une
action et qui se plante, qui porte la responsabilité, celui qui opère l'agent ou le
fournisseur ? Elle constate qu'il existe peu de jurisprudence.

**Le format est un cadrage de démarrage.** Poser les bases. La présentation faite à Mickaël
mettait en avant le rôle clé de l'architecte au démarrage, pour aider Thales à s'interroger
sur **les ressources internes nécessaires, humaines et outils**. Aurore précise que la
question des outils se tranche mal avant le cadrage. Ce qui est livrable avant : une liste de
questions à se poser, et une liste des livrables que la squad produira ensuite.

## Le premier chantier technique

**Challenger et prioriser les premiers cas d'usage.** Thales a commencé à y réfléchir seul.

**Le gros du sujet est la capitalisation de la connaissance** : partir de documents clés de
l'entreprise et en tirer de la valeur par l'IA.

C'est le terrain exact de deux réalisations du dossier de François : le moteur de recherche
documentaire souverain de la DGFiP et le serving LLM sur site chez iTrust. Contexte défense,
donc souveraineté et classification des documents : le choix des modèles et le FinOps se
posent sur site, pas en nuage public.

## Le vrai obstacle : la maturité interne de Thales, pas le budget

Chronologie donnée par Aurore :

- **mi-août** : Devoteam présente le dispositif squad à Mickaël. Slides à venir, Aurore les envoie.
- **ensuite** : Mickaël porte le sujet à sa direction. **La direction veut y aller et veut
  accélérer sur l'IA.**
- **dernier retour de la direction** : « nous, on est prêts, mais en interne nous ne sommes pas
  assez prêts, nous ne nous sommes pas organisés, nous ne savons pas qui va prendre le sujet ».
  **Ils craignent que trois arrivées d'un coup aillent trop vite pour eux.**

**La conviction de Devoteam, portée par Aurore et Pierre** : personne ne peut s'organiser sans
savoir par quel bout prendre le sujet. Donc la réponse à la crainte de la direction est
l'inverse d'un report. C'est l'intervention d'un architecte seul, d'abord, pour co-construire
le cadre et faire poser les bonnes questions. Seuls, ils n'y arriveront pas.

## L'objectif de la réunion du lundi 2026-09-28, 17h à 18h

**Convaincre Mickaël de la valeur ajoutée d'une arrivée de François dès octobre.** Trois mois,
octobre, novembre, décembre, pour les aider à commencer à construire leur organisation et pour
les challenger.

La réunion est une vente, et François en est l'argument.

Participants : François, **Pierre Beauval** (organisateur), **Aurore Bourçois**, **Mickaël
Parlow**. Google Meet `https://meet.google.com/bga-nydz-hmq`.

## Préparation décidée pendant l'appel

- **Aurore envoie les slides** présentés à Mickaël mi-août.
- **Atelier de travail Aurore et François, semaine du 2026-09-21.** François n'a annoncé aucune
  contrainte d'agenda sur cette semaine. Aurore propose le créneau.

## Qui est Mickaël Parlow

Il gère tout le pôle, selon Aurore. LinkedIn :
`https://www.linkedin.com/in/micka%C3%ABl-parlow-a3957944/`. Élancourt, 344 relations, une
relation commune avec François, pas en relation directe.

| Période | Poste |
|---|---|
| depuis 12/2024 | **Responsable Industrie Digitale**, THALES LAS FRANCE SAS |
| 05/2022 - 01/2025 | Responsable projet MES, THALES LAS FRANCE SAS |
| 07/2020 - 05/2022 | Project Manager MES, SOFYNE (intégrateur Delmia Apriso) |
| 07/2019 - 06/2020 | Consultant Apriso / PMO, SOFYNE (équipe MES de 5, aviation civile, Scrum) |
| 12/2018 - 07/2019 | Work Package Manager logiciel, SOFYNE (nucléaire, lot de 300 k EUR sur 1 an) |
| 08/2014 - 12/2017 | Chef de projet technique, Hitachi Computer Products Europe (Orléans) |
| 2012 - 2015 | Gérant de Parlow & Co., agence de traduction (FR, EN, JA, ZH) |

Formation informatique par **OpenClassrooms** : chef de projet multimédia (2017-2018),
Expert Java EE (2018-2019). **21 certifications**, majoritairement Dassault Systèmes
(DELMIA 3DLean, DELMIA Manufacturing & Operations). Anglais professionnel, japonais.

**Lecture du parcours** : chef de projet de l'exécution industrielle, venu du MES
(Manufacturing Execution System, le logiciel qui pilote l'atelier en temps réel). Il porte le
besoin métier et l'enjeu d'organisation. Il n'évaluera pas François sur la technique.

**Son rapport à l'IA** : ses repartages LinkedIn récents sur l'IA sont des contenus
d'acculturation grand public, dont un post sur les frameworks de prompts à donner à Claude.
Cohérent avec un pôle qui démarre sur le sujet.

**Contexte de son périmètre** : Thales LAS France publie à Élancourt un poste « Chef de projet
Industrie 4.0 - Data » qui décrit la mission de son service, feuille de route industrie 4.0 du
centre industriel et déploiement du MES en première étape. Le site fait environ 1 700 personnes,
sur l'optronique, l'électronique de missiles et les lasers de puissance. La squad IA arrive
donc dans un pôle déjà chargé d'un programme de digitalisation industrielle.

## Points à sécuriser

1. **Qui prend le sujet chez Thales ?** La direction dit ne pas le savoir. Un architecte qui
   cadre sans sponsor interne nommé cadre dans le vide. Obtenir le nom, ou faire de sa
   désignation le premier livrable du cadrage.
2. **Le périmètre des documents clés** : classification, volumétrie, où ils vivent. La réponse
   change l'architecture de bout en bout.
3. **Le raccord avec la leçon du 2026-08-24.** Sur CortAIx, une squad de deux ou trois faisait
   du lead le troisième clavier. Ici les trois rôles sont distincts, architecte, AI engineer,
   PO IA, et la trajectoire est un doublement en un an. Olivier Albiez situait François sur un
   rôle de cadrage et de coaching : ce poste est celui-là. **Vérifier quand même auprès
   d'Aurore que l'architecte n'est pas attendu comme producteur de code.**
4. **La date d'arrivée.** Octobre est demandé. Le CDI Devoteam démarre début octobre sans
   condition de mission.

## Sources

- Appel d'Aurore Bourçois à François, 2026-09-16 vers 10h30, dicté par François.
- Invitation calendrier et fil Gmail du 2026-09-16 (aucune description).
- Profil LinkedIn de Mickaël Parlow, lu par l'API le 2026-09-16.
- Fiche de poste Thales LAS France, « Chef de projet Industrie 4.0 - Data », Élancourt.
- Repartages LinkedIn de Mickaël Parlow, juin à septembre 2026.
