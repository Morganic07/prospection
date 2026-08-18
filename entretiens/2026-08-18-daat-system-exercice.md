# DAAT'System - Exercice de sélection (à rendre avant lundi 24/08 23h)

Destinataire : Eythan Mequies (e.mequies@daatsystem.com), en réponse au fil du 18/08.
Contraintes de l'énoncé : partie 1 en cinq lignes maximum, partie 2 en une page environ, close par trois points imposés.

---

## 1. Ce que j'ai construit

Une boucle entre ma tablette reMarkable et un modèle de langage, en production depuis le 10 août : j'écris ou je dessine à la main, un guetteur pousse le carnet vers mon serveur, la page est rendue en image, analysée, et la réponse revient en PDF sur la tablette en 40 à 70 secondes. J'ai fait la conception, le protocole de transfert, la revue de chaque tâche et les arbitrages ; le code a été écrit par des agents Claude que je pilote, c'est mon mode de travail depuis un an. La décision la plus discutable : avoir fait tirer toute la chaîne par la tablette en SSH, contre l'option cloud recommandée, pour gagner la réactivité. Ce que j'ai sacrifié en la prenant : le serveur ne peut plus rien envoyer de lui-même, la tablette est seule maîtresse du temps, et j'ai dû rouvrir une seconde voie par le cloud deux jours plus tard pour pousser un simple document.

(Dépôt privé, donc pas de lien public. Je peux montrer la boucle en direct, une page manuscrite suffit.)

---

## 2. Ce que devrait être une mission Cara

Je reformule le problème : aujourd'hui la mission est un effet de bord du processus. Elle doit devenir un objet, et le processus un simple exécutant remplaçable. Tout le reste en découle.

La source de vérité est un journal local, écrit avant l'action, jamais la mémoire du processus ni l'état du système distant. Avant chaque action extérieure, Cara écrit son intention et la clé d'idempotence qu'elle va utiliser ; après, elle écrit ce qu'elle a observé. Au démarrage, elle ne redemande rien à personne : elle relit son journal et se retrouve. Ce qui doit être durable : l'objectif, le périmètre autorisé, le budget consommé, le journal des étapes, les artefacts produits, les questions posées à l'utilisateur. Ce qui ne doit surtout pas l'être : la session navigateur authentifiée et le contexte du modèle. Ce sont des caches reconstructibles ; les traiter comme un état à sauver, c'est promettre au redémarrage une session qui a peut-être expiré entre-temps.

Le cas qui compte est celui où l'issue est inconnue, et il mérite un état à lui. Une étape passe par : PRÉVUE, puis ENGAGÉE dès que l'intention est journalisée, puis CONFIRMÉE, ÉCHOUÉE ou INDÉTERMINÉE. INDÉTERMINÉE est une réponse à part entière, au même titre que les deux autres, et une mission peut y vivre des heures sans que rien ne soit tombé en panne.

```
PRÉVUE         --intention journalisée--------> ENGAGÉE
ENGAGÉE        --effet observé----------------> CONFIRMÉE
ENGAGÉE        --refus reçu-------------------> ÉCHOUÉE
ENGAGÉE        --redémarrage sans preuve------> INDÉTERMINÉE
INDÉTERMINÉE   --vérification possible--------> CONFIRMÉE ou ÉCHOUÉE
INDÉTERMINÉE   --action rejouable sans effet--> ENGAGÉE
INDÉTERMINÉE   --ni l'un ni l'autre-----------> ARRÊT, question à l'humain
```

Les connecteurs se classent par la garantie qu'ils offrent, pas par leur technologie. Trois classes, déclarées dans le contrat du connecteur : vérifiable (on peut relire l'effet après coup, par identifiant ou par recherche), rejouable sans conséquence (l'action est naturellement idempotente), ni l'un ni l'autre (un clic dans un formulaire web, un paiement, un envoi sans identifiant retourné). Le moteur ne décide pas au cas par cas : il lit la classe. La sortie de l'état INDÉTERMINÉE est donc mécanique, et c'est ce qui rend le comportement prévisible pour le client.

Je conteste un point de l'énoncé. La reprise automatique ne doit pas être un réglage de la mission, ni une promesse globale. Elle se déduit étape par étape de la classe du connecteur touché. Une mission qui n'a fait que lire des données reprend seule ; une mission arrêtée juste après un virement ne reprend jamais seule, quelle que soit la configuration.

Ce que nous pouvons promettre au client, et c'est peu de choses dites honnêtement : aucune action engagée n'est tentée sans avoir été écrite avant ; aucune action à effet réel n'est rejouée automatiquement après une panne ; une mission interrompue reprend, ou dit précisément où elle s'est arrêtée et ce qu'elle ignore. Ce que nous ne pouvons pas promettre, et qu'il vaut mieux dire avant la vente qu'après l'incident : l'exactement-une-fois de bout en bout face à un système qui n'offre ni vérification ni idempotence. Personne ne sait le faire ; la seule question est de savoir qui tranche à la place de la machine.

**1. Direction d'architecture si je prends le sujet demain.** La mission devient une machine à états persistée en local, sur une base embarquée, avec un journal en écriture anticipée : une ligne pour l'intention, une ligne pour l'effet observé. Le moteur est sans état et se reconstruit en relisant le journal. Les connecteurs deviennent des adaptateurs qui déclarent leur classe de garantie et portent une clé d'idempotence. Les attentes longues ne sont pas des processus qui dorment mais des échéances inscrites dans le journal, réévaluées au démarrage. Pas de framework d'agents : la valeur est dans le journal et dans les contrats de connecteurs.

**2. La propriété que le système ne doit jamais violer, même après une panne.** Un redémarrage ne produit jamais deux fois un effet extérieur non idempotent. Dit autrement : devant une action dont elle ne peut pas prouver l'issue, Cara s'arrête et demande, plutôt que de rejouer.

**3. Le scénario qui me met le plus en difficulté.** Pas la panne, mais la reprise fidèle dans un monde qui a bougé : le journal est intact, l'étape reprend exactement où elle en était, sauf que le panier a expiré, le jeton n'est plus valide et le devis a changé de prix. Ma proposition garantit la cohérence interne de la mission, pas sa pertinence. La suite sérieuse est de dater les hypothèses sur lesquelles chaque étape repose et de les revalider à la reprise, ce qui coûte cher et ne se décide pas sans le client. Le second scénario, plus brutal : le disque de la machine cliente ment, l'écrit anticipé n'a pas été réellement poussé au moment de la coupure. Sans écriture synchrone vérifiée, tout l'édifice repose sur une promesse que le matériel ne tient pas toujours.

---

## Notes internes (ne pas envoyer)

- Le mode de production du code est dit franchement dans la partie 1. C'est un choix contraire à celui pris pour le dossier Devoteam (où il a été gardé pour l'oral) : ici le fondateur autorise explicitement les outils IA, et le poste consiste à construire un agent autonome. Le cacher serait le mauvais calcul.
- Chiffres vérifiables si la question vient à l'oral : mise en production le 10/08, 40 à 70 s pour du texte, jusqu'à 2 min avec un schéma, voie sortante par le cloud ouverte le 12/08.
- Trois bugs réels de la boucle, utilisables comme anecdotes : le transfert tronqué accepté comme complet faute de taille dans le protocole, le faux succès sur le code de retour d'un appel, l'échéance de 24 h qui ne tombe pas à l'heure dite mais au premier réveil de la tablette. Les trois sont exactement le sujet de la partie 2.
