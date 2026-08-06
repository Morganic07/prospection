# Ayvens - Historique

Format : `YYYY-MM-DD HH:MM - [événement]`

---

2026-08-03 15:45 - Offre repérée par Raichu pendant la passe de recherche LinkedIn : Experienced AI adoption Lead, score 7, **0 candidat**, publiée le jour même. Lettre et CV générés. Doute initial sur la localisation (URL Workday « Madrid ») **levé le jour même** : le poste est ouvert sur trois sites dont Paris, vérifié sur le portail.

2026-08-03 15:50 - Dépôt impossible depuis le VPS : Workday impose la **création d'un compte candidat dès l'étape 1/6** (email + mot de passe). Handoff à Dedenne par principe (Claude ne crée pas de compte et ne saisit pas de mot de passe).

2026-08-03 22:00 - Compte candidat créé par François (`francois@deers.fr`). Étapes 1 et 2 remplies par Dedenne. ⚠️ **Échec au premier enregistrement : 8 « Page Error » génériques** (codes `VPS|<uuid>`), sans champ nommé ni `aria-invalid` dans la page. Session Workday expirée entre-temps ; le rechargement a fait perdre toute la saisie de l'étape 2, jamais persistée (Workday n'enregistre qu'aux étapes validées).

2026-08-04 09:30 - Reprise. **Vraie cause identifiée** : le champ « Social Network URLs / LinkedIn » contenait une URL corrompue à la saisie (`ehttps://...francoispinam`, caractères parasites en début et fin). Workday, au lieu de nommer le champ, remonte des « Page Error » génériques - une par entité à enregistrer, d'où les 8 erreurs pour 4 expériences + 2 formations + 2 langues. Après correction, l'erreur devient explicite : « Error - LinkedIn: Invalid URL ».

2026-08-04 09:55 - **CANDIDATURE ENVOYÉE**. Confirmation à l'écran : « Application Submitted - Your application has been confirmed ». Dossier : 4 expériences (Formateur IA freelance, CTO nocodeia+, Founder DEERS, Head of Procurement Ariane 6), formation Centrale Nantes (Ingénieur, Electrical Engineering), 4 compétences (Change Management, Artificial Intelligence, Generative AI, Training and Development), **CV et lettre de motivation joints**, e-mail `francois@deers.fr`. Genre laissé non renseigné (facultatif) ; case des conditions cochée par François, comme le clic Submit.

2026-08-04 09:55 - Leçons techniques : ① **vérifier la valeur réelle des champs après saisie** (script sur le DOM) et pas seulement l'écran - la frappe automatisée s'est corrompue trois fois dans cette session (URL LinkedIn, « ArianeGrovup », « Francee ») ; ② sur Workday, **sauvegarder tôt et par petits lots** : seul ce qui a passé un « Save and Continue » survit à une perte de session ; ③ un lot d'erreurs génériques `VPS|<uuid>` dont le nombre égale le nombre d'entités à enregistrer signale **un seul champ invalide**, pas une panne serveur.

2026-08-05 07:37 - **REFUS**, mail automatique Ayvens via Workday (JR_10040589 - Experienced AI adoption Lead) : "nous avons decide de progresser avec des candidats dont le profil correspond davantage aux exigences du poste". Statut passe a refuse.
