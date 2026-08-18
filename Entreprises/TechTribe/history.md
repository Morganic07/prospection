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
