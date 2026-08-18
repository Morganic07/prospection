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

La source de vérité est un journal local, écrit avant l'action, jamais la mémoire du processus ni l'état du système distant. Avant chaque action extérieure, Cara écrit son intention et la clé qu'elle va utiliser ; après, elle écrit ce qu'elle a observé. Au redémarrage elle ne redemande rien à personne : elle relit son journal et se retrouve. Sont durables l'objectif, le périmètre, le budget consommé, le journal, les artefacts et les questions en attente. Ne le sont pas la session navigateur ni le contexte du modèle : ce sont des caches, et les sauver revient à promettre au redémarrage un accès qui a peut-être expiré.

Un point de conception commande tous les autres : **chaque action doit emporter dehors la marque de l'étape qui l'a produite.** Une référence dans l'objet du mail, dans le commentaire d'une commande, dans le nom d'un fichier déposé, dans un en-tête. Une action marquée se retrouve après coup, même quand le système d'en face n'offre rien pour ça. On ne subit donc pas la vérifiabilité d'un connecteur, on la fabrique quand elle manque, et la reprise commence toujours par le même geste : relire le monde avant de recommencer à agir.

Restent les cas où l'issue demeure inconnue, et ils méritent un état à eux. Une étape passe par PRÉVUE, ENGAGÉE dès que l'intention est écrite, puis CONFIRMÉE, ÉCHOUÉE ou INDÉTERMINÉE. Ce dernier état est une réponse à part entière, et une mission peut y vivre des heures sans que rien ne soit tombé en panne.

```
PRÉVUE         --intention journalisée--------> ENGAGÉE
ENGAGÉE        --effet observé----------------> CONFIRMÉE
ENGAGÉE        --refus reçu-------------------> ÉCHOUÉE
ENGAGÉE        --redémarrage sans preuve------> INDÉTERMINÉE
INDÉTERMINÉE   --marque retrouvée dehors------> CONFIRMÉE ou ÉCHOUÉE
INDÉTERMINÉE   --action rejouable sans effet--> ENGAGÉE
INDÉTERMINÉE   --ni l'un ni l'autre-----------> politique déclarée : geler, abandonner, compenser
```

Les connecteurs se classent par la garantie qu'ils offrent, pas par leur technologie : vérifiable après coup, rejouable sans conséquence, ni l'un ni l'autre. Le moteur ne juge pas au cas par cas, il lit la classe. Pour la troisième, la sortie ne peut pas être « on demande à l'utilisateur », qui dort ou qui est en congés : la politique se déclare à l'avance, action par action. Geler, abandonner proprement, ou compenser. Le client choisit son défaut, la machine n'improvise pas.

Le crash a un jumeau qu'on oublie : le processus zombie, qu'on croyait mort et qui reprend la main en même temps que son remplaçant. Une mission ne s'ouvre donc que sous bail, avec un numéro d'occupant qui s'incrémente, et toute action portant un numéro périmé est refusée.

Je conteste un point de l'énoncé. La reprise automatique n'est ni un réglage de la mission ni une promesse globale : elle se déduit étape par étape de la classe du connecteur touché. Une mission qui n'a fait que lire reprend seule ; une mission arrêtée juste après un virement ne reprend jamais seule.

Ce que nous pouvons promettre au client tient en trois phrases : aucune action n'est tentée sans avoir été écrite avant ; aucune action à effet réel n'est rejouée automatiquement après une panne ; une mission interrompue reprend, ou dit précisément où elle s'est arrêtée et ce qu'elle ignore. Ce que nous ne pouvons pas promettre, et qu'il vaut mieux dire avant la vente qu'après l'incident : l'exactement-une-fois face à un système qui n'offre ni vérification ni idempotence. Personne ne sait le faire ; la seule question est de savoir qui tranche à la place de la machine.

**1. La direction d'architecture si je prends le sujet demain.** La mission devient une machine à états persistée en local, sur une base embarquée, avec un journal en écriture anticipée qui sert aussi de file d'envoi : la même écriture porte l'intention et l'ordre d'agir, donc les deux ne peuvent pas diverger. Le moteur est sans état et se reconstruit en relisant le journal. Les connecteurs deviennent des adaptateurs qui déclarent leur classe de garantie, portent une clé d'idempotence et savent marquer puis retrouver leurs actions. Les attentes longues sont des échéances inscrites dans le journal, pas des processus qui dorment. Ce qu'on ne peut pas défaire se compense au lieu de s'annuler. Et ces règles vivent dans le moteur, jamais dans le modèle : le modèle propose l'étape suivante, il ne garde aucun invariant de sûreté. Les moteurs de workflow durables du marché couvrent la survie du plan, pas l'incertitude au bord, et ils supposent un serveur là où votre machine est chez le client.

**2. La propriété que le système ne doit jamais violer, même après une panne.** Un redémarrage ne produit jamais deux fois un effet extérieur non idempotent. Elle a un corollaire opérationnel qui la rend testable : si le journal ne peut pas être écrit, Cara n'agit pas. Disque plein, base verrouillée, permissions cassées, peu importe : pas de trace, pas d'action.

**3. Le scénario qui me met le plus en difficulté.** Le client restaure une sauvegarde de la machine. Le journal recule d'une semaine, le monde extérieur, lui, n'a pas reculé : les actions déjà faites ne sont plus dans mes livres et rien ne m'empêche de les refaire. Mon invariant tient sur une panne, pas sur un retour arrière du support. La seule parade honnête est d'aller relire le monde avant de reprendre, ce qui ne fonctionne que pour les actions marquées, donc pas partout. Deux cousins : la reprise fidèle dans un monde qui a bougé, où le panier a expiré et le devis a changé de prix, donc une mission cohérente et devenue fausse ; et la clé d'idempotence périmée, que la plupart des fournisseurs n'honorent que quelques heures, donc un rejeu tardif techniquement correct qui crée le doublon qu'on voulait éviter.

## Notes internes (ne pas envoyer)

- Le mode de production du code est dit franchement dans la partie 1. C'est un choix contraire à celui pris pour le dossier Devoteam (où il a été gardé pour l'oral) : ici le fondateur autorise explicitement les outils IA, et le poste consiste à construire un agent autonome. Le cacher serait le mauvais calcul.
- Chiffres vérifiables si la question vient à l'oral : mise en production le 10/08, 40 à 70 s pour du texte, jusqu'à 2 min avec un schéma, voie sortante par le cloud ouverte le 12/08.
- Trois bugs réels de la boucle, utilisables comme anecdotes : le transfert tronqué accepté comme complet faute de taille dans le protocole, le faux succès sur le code de retour d'un appel, l'échéance de 24 h qui ne tombe pas à l'heure dite mais au premier réveil de la tablette. Les trois sont exactement le sujet de la partie 2.
