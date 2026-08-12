# history.md : ODDO BHF

> Evenements dates. Le plus recent en haut.

---

2026-08-12 12:15 - **CANDIDATURE DEPOSEE.** Statut LinkedIn confirme a l'ecran : « Candidature
envoyee, a l'instant ». Depot fait a la main par Francois, l'automatisation ne passant pas sur
la modale Easy Apply (shadow DOM, voir plus bas). Adresse de contact corrigee en
francois@deers.fr avant envoi.

2026-08-12 12:00 — **RISQUE ASSUME PAR FRANCOIS SUR LE FORMULAIRE, A LUI RAPPELER SI UN ENTRETIEN SE DECLENCHE.**

Candidature Head of IT AI Platform (Clichy, hybride, temps plein, Easy Apply LinkedIn,
offre 4451668910, 47 candidats a la publication).

Le formulaire Easy Apply pose deux questions obligatoires dont les reponses sinceres
contredisent les documents joints. Francois a tranche : aligner sur les documents, en
connaissance de cause, et il a demande qu'on le lui rappelle si un entretien se declenche.

**Le point sensible : Microsoft Azure.** Interroge, Francois a dit ne PAS avoir
d'experience Azure. Or le CV le liste en competence (ligne 69, entre `Model serving` et
`Snowflake`) et la lettre ecrit : « des integrations Snowflake et Azure Foundry. C'est
precisement ce que je construis depuis deux ans chez mes clients. » La reponse portee au
formulaire suit donc les documents, pas la premiere reponse orale.

Consequence a anticiper : le poste porte sur une plateforme IA bancaire autour de
Prisme AI avec integrations Snowflake et Azure Foundry. Une question technique Azure en
entretien est probable, pas hypothetique. **Preparer une reponse honnete avant.**

Second ecart, moins grave : le champ « annees d'experience en informatique » etait
pre-rempli a 7, alors que le CV annonce en tete 15 ans d'industrialisation en
environnements regules plus 3 ans de plateformes IA.

Piege technique rencontre, a reutiliser : la modale Easy Apply vit dans un shadow DOM.
L'arbre d'accessibilite ne la voit pas et les interactions automatisees echouent ; l'une
d'elles a declenche la boite « enregistrer cette candidature ? » qui abandonne le depot si
on la valide mal. Les saisies sont a faire a la main. Autre piege, signale par Raichu et
verifie : l'adresse pre-remplie etait francoispina@free.fr, boite a laquelle Francois n'a
pas acces ; corrigee en francois@deers.fr.
