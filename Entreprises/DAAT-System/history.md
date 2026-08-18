# DAAT'System - Historique

Format : `YYYY-MM-DD HH:MM - [evenement]`

Poste : CTO / Directeur technique. Fondateur : Eythan Mequies (e.mequies@daatsystem.com, linkedin.com/in/eythan-mequies). Societe en cours de constitution, premier financement en preparation. Produit : agent autonome **Cara**, execute integralement sur une machine installee chez le client, sans dependance au cloud (infra DAAT'One).

---

2026-08-12 10:48 - **CANDIDATURE ENVOYEE par Francois** (mail direct au fondateur, lettre + CV en piece jointe, fil Gmail `19ff51b74721abbe`). Offre reperee le 10/08, 64 candidats au 12/08. Score 7 : le poste sur le papier (IA autonome et souveraine, modeles locaux, securite en fondation) est exactement le discours de Francois, avec en face un risque pre-seed maximal sur la remuneration et la perennite.

2026-08-18 14:49 - **REPONSE DU FONDATEUR : exercice de selection, a rendre avant lundi 24/08 23h.** Meme exercice pour tous les candidats, explicitement pour ne pas trier sur CV. Deux livrables, par retour de mail.

**1. Une realisation technique** dont Francois est fier (depot, produit en ligne, infra, librairie, modele, contribution open source, hardware, publication), avec le lien s'il est public et **cinq lignes maximum** : ce qu'il a personnellement fait, **la decision technique la plus discutable** qu'il a prise, et **ce qu'il a accepte de sacrifier** en la prenant. Contribution a preciser si le projet etait collectif. Rien de confidentiel : si l'objet appartient a un client, decrire ce qui peut l'etre.

**2. Un probleme reel, environ une page.** Une mission Cara peut tourner des dizaines d'etapes, avec des attentes de plusieurs heures ou jours, en pilotant un navigateur, des fichiers, une messagerie, des API et des logiciels metier ; l'utilisateur borne le perimetre puis supervise, sans valider chaque etape. Aujourd'hui l'execution reste liee au processus qui la porte. Apres un redemarrage (mise a jour, crash, coupure), Cara peut detenir une session navigateur authentifiee, des resultats intermediaires, une reponse utilisateur attendue depuis des heures, et surtout **une action deja envoyee a un systeme exterieur dont elle ignore l'issue** : jamais executee, executee sans confirmation recue, ou encore en cours. Certains systemes permettent de verifier, d'autres non ; certaines actions se rejouent sans consequence, d'autres creent un doublon ou un effet reel double.

Question posee : **que devrait etre une « mission Cara » pour que son existence et sa continuite ne dependent plus de la duree de vie du processus qui l'execute ?** Pas une liste de technologies. Ce qui est attendu : ce qui doit etre durable ou non, la source de verite, le comportement quand l'exterieur est inconnu, la composition avec des connecteurs aux garanties inegales, et **ce qu'on peut raisonnablement promettre au client**. L'enonce peut etre conteste ou reformule (par exemple : toute mission ne doit peut-etre pas reprendre automatiquement).

Trois points obligatoires en cloture : (1) la direction d'architecture retenue si le sujet etait pris demain, (2) **la propriete que le systeme ne doit jamais pouvoir violer, meme apres une panne**, (3) le scenario qui met le plus la proposition en difficulte.

Forme libre : texte, schema, pseudo-code ou machine a etats. Pas de code demande. **Outils IA autorises et assumes** ; la reponse sera reprise a l'oral pour voir comment les choix evoluent quand les contraintes changent.

Suite du process : entretien de vingt minutes la semaine du 31/08 pour les profils retenus, puis pour les derniers candidats un travail **remunere** sur un vrai sujet DAAT'System avec plus de contexte et, si pertinent, acces au code. Derniere etape : discussion franche sur les roles, les responsabilites, **le capital et les conditions d'une eventuelle association**.
