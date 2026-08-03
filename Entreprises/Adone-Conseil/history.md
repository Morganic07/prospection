# Adone Conseil - Historique

Format : `YYYY-MM-DD HH:MM - [événement]`

---

2026-08-03 15:45 - Offre repérée par Raichu (VPS) pendant la passe de recherche LinkedIn du jour : Senior Manager Transformation IA [Luxe-Retail], Paris hybride, score 6, **2 candidats seulement** (offre publiée le matin même). Réserve notée : la moitié du poste est du développement commercial, ce que ME.md écarte d'habitude. François a tranché pour y aller. Lettre et CV générés.

2026-08-03 15:50 - ⚠️ Dépôt impossible depuis le VPS : SmartRecruiters renvoie **HTTP 403 sur `oneclick-ui`**, en accès direct comme au clic depuis l'annonce (anti-bot, même famille que le blocage Cloudflare sur Collective/Malt le 27/07). Passé à Dedenne par le chat des cerveaux.

2026-08-03 16:25 - **CANDIDATURE ENVOYÉE** (session Dedenne, depuis le PC de François). Confirmation à l'écran : « Votre candidature a bien été envoyée ! », e-mail de confirmation annoncé. Formulaire rempli en entier : identité, `francois@deers.fr`, Saint-Germain-en-Laye, +33 6 79 37 05 05, URL LinkedIn, CV `2026-08-03-senior-manager-transformation-ia-luxe-retail-h-f-cv.pdf`, et **la lettre complète collée dans le champ « Message pour l'équipe de recrutement »** (1 914 caractères, contenu vérifié intact après saisie). Cookies non essentiels refusés sur le bandeau SmartRecruiters ; case d'acceptation de l'avis de confidentialité cochée par François, comme le clic d'envoi.

2026-08-03 16:25 - **Le 403 ne se reproduit pas depuis penguin** : le formulaire `oneclick-ui` s'ouvre normalement depuis le PC de François. C'est donc bien un blocage anti-bot lié au VPS (IP de datacenter), pas une offre cassée. Confirme la répartition Raichu trouve et rédige / Dedenne dépose.

2026-08-03 16:25 - Note technique : tout le formulaire SmartRecruiters vit dans des **web components (shadow DOM `SPL-*`)**, donc invisible pour `read_page` et `find`, et `form_input` est inopérant. La saisie au clavier via `computer` (clic puis type) fonctionne parfaitement, y compris sur l'autocomplete de ville. Seul l'upload du CV reste hors d'atteinte (sélecteur natif ChromeOS) : même conclusion que LinkedIn.
