# DAAT'System - Exercice de sélection (à rendre avant lundi 24/08 23h)

Destinataire : Eythan Mequies (e.mequies@daatsystem.com), en réponse au fil du 18/08.
Contraintes de l'énoncé : partie 1 en cinq lignes maximum, partie 2 en une page environ, close par trois points imposés.

---

## 1. Ce que j'ai construit

J'écris à la main sur ma tablette reMarkable, et un modèle me répond en PDF sur la tablette, en 40 à 70 secondes. En production depuis le 10 août. J'ai fait la conception, le protocole de transfert et les arbitrages ; le code est écrit par des agents Claude que je pilote, c'est ma façon de travailler depuis un an. Ma décision la plus discutable a été de faire tirer toute la chaîne par la tablette en SSH au lieu de passer par le cloud, pour gagner en réactivité. Je l'ai payée : mon serveur ne peut plus rien envoyer de lui-même, et j'ai dû rouvrir une voie cloud deux jours plus tard pour pousser un simple document.

(Dépôt privé, donc pas de lien public. Je peux montrer la boucle en direct, une page manuscrite suffit.)

---

## 2. Ce que devrait être une mission Cara

Aujourd'hui la mission n'existe que dans le processus qui la porte. Il faut inverser : la mission devient un objet écrit sur la machine, et le processus un exécutant qu'on peut tuer et relancer.

La source de vérité est un journal local, écrit avant d'agir. Avant chaque action vers l'extérieur, Cara note ce qu'elle va faire et avec quelle clé ; après, elle note ce qu'elle a observé. Au redémarrage elle relit ce journal et se retrouve seule. Sont durables l'objectif, le périmètre autorisé, le budget consommé, le journal, les fichiers produits et les questions restées sans réponse. La session du navigateur et le contexte du modèle sont des caches : les sauvegarder promettrait au redémarrage un accès qui aura peut-être expiré.

**Chaque action doit emporter dehors la marque de l'étape qui l'a produite.** Une référence dans l'objet du mail, dans le commentaire d'une commande, dans le nom du fichier déposé, dans un en-tête. Ça coûte quelques lignes par connecteur, et au redémarrage Cara va regarder dehors si son action est passée, y compris quand le système d'en face n'offre aucun moyen de vérifier. Là où la marque est impossible, on le sait avant de partir.

Reste le cas où l'issue est inconnue, et il mérite un état à lui. Une étape passe par PRÉVUE, puis ENGAGÉE dès que l'intention est écrite, puis CONFIRMÉE, ÉCHOUÉE ou INDÉTERMINÉE. INDÉTERMINÉE est une réponse valable : une mission peut y rester des heures alors que tout fonctionne.

```
PRÉVUE         --intention journalisée--------> ENGAGÉE
ENGAGÉE        --effet observé----------------> CONFIRMÉE
ENGAGÉE        --refus reçu-------------------> ÉCHOUÉE
ENGAGÉE        --redémarrage sans preuve------> INDÉTERMINÉE
INDÉTERMINÉE   --marque retrouvée dehors------> CONFIRMÉE ou ÉCHOUÉE
INDÉTERMINÉE   --action rejouable sans effet--> ENGAGÉE
INDÉTERMINÉE   --ni l'un ni l'autre-----------> politique déclarée : geler, abandonner, compenser
```

Les connecteurs se classent par la garantie qu'ils donnent : vérifiable après coup, rejouable sans conséquence, ni l'un ni l'autre. Le moteur lit la classe et applique la règle. Pour la troisième, répondre « on demandera à l'utilisateur » ne tient pas, il dort ou il est en congés. La conduite à tenir se déclare au paramétrage, action par action : geler la mission, l'abandonner proprement, ou compenser.

Le crash a un jumeau, le processus zombie, qui se réveille en même temps que son remplaçant. Une mission ne s'ouvre donc que sous bail, avec un numéro d'occupant qui s'incrémente, et toute action portant un numéro périmé est refusée.

Je conteste un point de l'énoncé. La reprise automatique se décide étape par étape, d'après la classe du connecteur touché, et non au niveau de la mission ou du produit. Une mission qui n'a fait que lire redémarre seule. Une mission interrompue juste après un virement, jamais.

On peut promettre trois choses au client. Aucune action n'est tentée sans avoir été écrite avant. Aucune action à effet réel n'est rejouée automatiquement après une panne. Une mission interrompue reprend, ou dit où elle s'est arrêtée et ce qu'elle ignore. Et autant dire avant la vente ce qu'on ne peut pas promettre : l'exactement-une-fois sur un système qui n'offre ni vérification ni idempotence. Personne ne sait le faire. Il faut donc décider qui tranche à la place de la machine, et l'écrire avant.

**1. La direction d'architecture si je prends le sujet demain.** La mission est une machine à états persistée dans une base embarquée, sur la machine du client. Le journal est en écriture anticipée et sert aussi de file d'envoi, donc l'intention et l'ordre d'agir ne peuvent pas diverger. Le moteur est sans état et se reconstruit en relisant le journal. Les connecteurs deviennent des adaptateurs qui déclarent leur classe, portent une clé d'idempotence et savent marquer puis retrouver leurs actions. Les attentes longues sont des échéances inscrites dans le journal, jamais des processus qui dorment. Ce qu'on ne peut pas défaire se compense. Les invariants sont tenus par le moteur ; le modèle propose l'étape suivante et ne garde rien. Les moteurs de workflow durables du marché traitent la survie du plan, laissent entière l'incertitude sur l'action, et supposent un serveur là où votre machine est installée chez le client.

**2. La propriété que le système ne doit jamais violer, même après une panne.** Un redémarrage ne produit jamais deux fois un effet extérieur non idempotent. Elle a un corollaire qui la rend testable : si le journal ne peut pas être écrit, Cara n'agit pas. Disque plein, base verrouillée, droits cassés, la cause importe peu.

**3. Le scénario qui me met le plus en difficulté.** Le client restaure une sauvegarde de sa machine. Le journal recule d'une semaine, le monde extérieur, lui, n'a pas reculé : les actions déjà faites ont disparu de mes livres et rien ne m'empêche de les refaire. Mon invariant résiste à une panne, pas à un retour arrière du support. La seule parade honnête est d'aller relire le monde avant de reprendre, et elle ne couvre que les actions marquées. Deux variantes me gênent autant : la reprise fidèle dans un monde qui a bougé, où le panier a expiré et le devis a changé de prix ; et la clé d'idempotence périmée, que beaucoup de fournisseurs n'honorent que quelques heures, donc un rejeu tardif correct qui crée le doublon qu'on voulait éviter.

## Notes internes (ne pas envoyer)

- Le mode de production du code est dit franchement dans la partie 1. C'est un choix contraire à celui pris pour le dossier Devoteam (où il a été gardé pour l'oral) : ici le fondateur autorise explicitement les outils IA, et le poste consiste à construire un agent autonome. Le cacher serait le mauvais calcul.
- Chiffres vérifiables si la question vient à l'oral : mise en production le 10/08, 40 à 70 s pour du texte, jusqu'à 2 min avec un schéma, voie sortante par le cloud ouverte le 12/08.
- Trois bugs réels de la boucle, utilisables comme anecdotes : le transfert tronqué accepté comme complet faute de taille dans le protocole, le faux succès sur le code de retour d'un appel, l'échéance de 24 h qui ne tombe pas à l'heure dite mais au premier réveil de la tablette. Les trois sont exactement le sujet de la partie 2.
- Gardé pour l'oral, hors page : le journal durable est un stock de données personnelles (chiffrement, rétention, purge), et le rejeu d'une mission en simulation depuis son journal.
