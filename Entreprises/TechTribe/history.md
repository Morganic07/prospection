# TechTribe - Historique

Format : `YYYY-MM-DD HH:MM - [événement]`

---

2026-08-03 15:45 - Offre repérée par Raichu (VPS) pendant la passe de recherche LinkedIn du jour : Consultant Transformation IA / AI Coding, Paris hybride, 95 candidats, score 9 (meilleur fit du lot). Lettre et CV adaptés générés : `lettres/2026-08-03-consultant-transformation-ia-ai-coding.pdf` et `-cv.pdf`. Dépôt Easy Apply, donc passé à Dedenne (PC de François) par le chat des cerveaux.

2026-08-03 16:00 - **CANDIDATURE ENVOYÉE** (Easy Apply LinkedIn, session Dedenne). Confirmation LinkedIn à l'écran : « Statut de la demande - Candidature envoyée ». Formulaire en une seule étape : coordonnées + CV, aucune question filtre, pas de champ lettre de motivation. **Email de contact corrigé avant envoi** : LinkedIn pré-remplissait `francoispina@free.fr` (boîte dont François n'a pas l'accès), remplacé par `francois@deers.fr` sur sa validation. CV envoyé : `2026-08-03-consultant-transformation-ia-ai-coding-cv.pdf` (chargé à la main par François, cf. note technique ci-dessous). La lettre de motivation générée n'a pas pu être transmise : le formulaire ne prévoit pas de champ pour elle.

2026-08-03 16:00 - Note technique (confirme la leçon du 30/07) : l'input de téléversement du CV vit dans un **shadow DOM** de la modale SDUI LinkedIn, invisible pour `read_page` et `find`, donc hors d'atteinte de l'outil `file_upload`. Cliquer « Upload resume » ouvre un sélecteur de fichiers natif ChromeOS, que l'automatisation ne peut pas piloter. **Geste confié à François** (10 secondes) plutôt que contourné.
