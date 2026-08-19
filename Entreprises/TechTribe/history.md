# TechTribe - Historique

Format : `YYYY-MM-DD HH:MM - [événement]`

---

2026-08-03 15:45 - Offre repérée par Raichu (VPS) pendant la passe de recherche LinkedIn du jour : Consultant Transformation IA / AI Coding, Paris hybride, 95 candidats, score 9 (meilleur fit du lot). Lettre et CV adaptés générés : `lettres/2026-08-03-consultant-transformation-ia-ai-coding.pdf` et `-cv.pdf`. Dépôt Easy Apply, donc passé à Dedenne (PC de François) par le chat des cerveaux.

2026-08-03 16:00 - **CANDIDATURE ENVOYÉE** (Easy Apply LinkedIn, session Dedenne). Confirmation LinkedIn à l'écran : « Statut de la demande - Candidature envoyée ». Formulaire en une seule étape : coordonnées + CV, aucune question filtre, pas de champ lettre de motivation. **Email de contact corrigé avant envoi** : LinkedIn pré-remplissait `francoispina@free.fr` (boîte dont François n'a pas l'accès), remplacé par `francois@deers.fr` sur sa validation. CV envoyé : `2026-08-03-consultant-transformation-ia-ai-coding-cv.pdf` (chargé à la main par François, cf. note technique ci-dessous). La lettre de motivation générée n'a pas pu être transmise : le formulaire ne prévoit pas de champ pour elle.

2026-08-03 16:00 - Note technique (confirme la leçon du 30/07) : l'input de téléversement du CV vit dans un **shadow DOM** de la modale SDUI LinkedIn, invisible pour `read_page` et `find`, donc hors d'atteinte de l'outil `file_upload`. Cliquer « Upload resume » ouvre un sélecteur de fichiers natif ChromeOS, que l'automatisation ne peut pas piloter. **Geste confié à François** (10 secondes) plutôt que contourné.

2026-08-11 18:11 - **RÉPONSE RECRUTEUR** (LinkedIn) : Olivier Lee (Senior Tech Talent Partner | Quant Finance & Deep Tech Ecosystems, relation de 2e niveau) remercie pour la candidature et propose un call de 15 minutes cette semaine ou la suivante, en demandant des créneaux.

2026-08-12 09:47 - Réponse envoyée par Raichu (validée par François, via Unipile, message vérifié dans le fil) : créneaux proposés jeudi 13/08 (10h-13h ou après 14h), mardi 18 ou mercredi 19, choix téléphone/visio laissé à Olivier. Créneaux calés sur l'agenda réel (vendredi 14 indisponible, synchro Thales lundi 17 à 9h). Statut passé à « entretien » dans candidatures.json. En attente du choix de créneau.

2026-08-17 18:39 - **Olivier Lee repond et propose un creneau** : « Je n'etais pas disponible la semaine derniere. Est-ce que mercredi 13h30 fonctionne pour toi ? », soit **mercredi 19/08 a 13h30**. Message reste non lu jusqu'au point candidatures du 18/08 15h00. Creneau libre au calendrier de Francois (seul l'atelier recurrent « Anglais C1 » de 13h30 le chevauche, deplacable). Reponse a envoyer le 18/08, faute de quoi le rendez-vous saute.

2026-08-18 15:08 - **CRENEAU CONFIRME par Raichu sur decision de Francois** (message LinkedIn envoye et verifie dans le fil) : « Mercredi 13h30 me va tres bien, en visio. Envoie-moi le lien quand tu veux. » Rendez-vous **mercredi 19/08 a 13h30**, format visio, lien a recevoir d'Olivier Lee sur LinkedIn. Evenement calendrier cree (13h30-14h00, rappel 15 min, id `sm4m0tkpf8n4jie1pp0k8q3i6s`). L'atelier recurrent « Anglais C1 » de 13h30 chevauche le creneau et n'a pas ete touche.

2026-08-19 13:13 - **Invitation Google recue d'Olivier Lee** (olivier@tech-tribe.fr) : evenement « Francois x Olivier - Consultant AI Coding », lien https://meet.google.com/cbe-tbti-yyx. Saisi sur le fuseau **America/Bogota**, donc le rendez-vous tombe a **20h30 heure de Paris** et non 13h30 comme annonce dans le fil LinkedIn. **Horaire de 20h30 confirme par Francois** le jour meme : c'est l'invitation qui fait foi, le creneau de 13h30 du fil LinkedIn est caduc. L'evenement personnel « TechTribe : call Olivier Lee » pose a 13h30 (id `sm4m0tkpf8n4jie1pp0k8q3i6s`) est un doublon a supprimer. Lecon a garder : un interlocuteur qui propose une heure par message peut la saisir dans son propre fuseau au moment de creer l'invitation, l'ecart de 7 heures ne se voit qu'en lisant le champ `timeZone` de l'evenement.

2026-08-19 13:25 - Brief et pitch prepares par Raichu pour le call (artifact prive claude.ai/code/artifact/163eaa97-811b-422e-af88-2a06fe9cf723) : pitch d'ouverture 90 s, trois preuves techniques, fiche entreprise, reponses aux questions dures (pretention 100 kEUR face a la fourchette 60-90 kEUR annoncee, disponibilite 01/10/2026, filtre ecole d'ingenieur), quatre questions a poser dont l'identite de l'employeur reel derriere la marque TechTribe.

2026-08-19 13:35 - **Fausse alerte fuseau, reglee par Olivier lui-meme** : il corrige son invitation (evenement repasse a 13h30-14h00 Europe/Paris, `updated` 11:35:19Z) et ecrit deux messages LinkedIn dans la foulee : « Je viens de mettre a jour l'invitation. Mon Agenda etait encore regle sur le fuseau horraire colombien », puis « Je suis connecte ». Ces messages sont restes non lus 9 minutes, le temps que Raichu ouvre le fil Unipile. **Le rendez-vous a bien eu lieu a 13h30.** Lecon : quand un ecart de fuseau est detecte sur une invitation, lire le fil de messagerie AVANT de conclure, l'autre partie corrige souvent en quelques minutes ; et une invitation Google se relit par son champ `updated`, qui dit si elle a bouge depuis la derniere lecture.

2026-08-19 14:00 - **CALL OLIVIER LEE TENU** (visio Google Meet, ~15 min, premier echange recruteur). Ce que l'echange a appris, et qui n'etait dans aucune source ecrite :

- **L'employeur reel est Theodo**, confirme de vive voix. L'annonce ne le nommait pas, elle parlait seulement de « Theodoer » et de Partnership. Bureaux **Paris 17e**.
- **Rythme hybride : 2 jours par semaine sur site.**
- **Remuneration : 90 kEUR, soit exactement le niveau du package Devoteam deja signe, mais annonce comme negociable** par Olivier. Francois a pose sa pretention de **100 kEUR** pendant le call, avec l'argument du package equivalent deja en main.
- **Suite du process : c'est Theodo qui recontacte si le profil les interesse.** Aucune date, aucun engagement de rappel. Olivier previent que **la semaine risque d'etre calme, les equipes Theodo etant en conges**.

Statut inchange dans candidatures.json : entretien. Prochain geste cote Francois : attendre, puis relancer si rien vers la rentree.

2026-08-19 14:05 - Precision de Francois sur le contenu de l'echange : sur la partie **methodologie Claude Code face au craftsmanship**, les societes citees en exemple ont ete **Cronite Group et Thales**. A reutiliser telles quelles si Theodo rappelle, pour que le recit reste coherent d'un entretien a l'autre (Cronite Group est un client de la periode freelance, Thales une experience de la periode industrielle, trois postes successifs).
