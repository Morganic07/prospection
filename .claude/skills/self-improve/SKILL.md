# /self-improve — Capture d'erreurs récurrentes

Quand Claude fait la même erreur 2 fois ou plus, l'utilisateur invoque `/self-improve` pour la cristalliser en règle permanente.

## Workflow

1. Identifier l'erreur : quelle instruction ? qu'est-ce qui a mal tourné ? combien de fois ?
2. Formuler la règle (positive, applicable, < 2 lignes) avec un "Why:" explicite
3. Choisir la destination :
   - `ME.md` section "Anti-patterns" → style, communication, comportement général
   - `TOOLS.md` → outil, workflow, convention de nommage
   - `Entreprises/[X]/knowledge.md` → règle spécifique à un recruteur/entreprise
4. Afficher la règle proposée avant d'écrire
5. Écrire après confirmation

## Exemple

```
Règle proposée → ME.md / Anti-patterns :
"Avant tout entretien, consulter le profil LinkedIn de l'interlocuteur 
et envoyer son propre lien profil la veille."
Why : l'entretien Beink 2026-05-22 a créé une gêne car le profil 
de Jeanne Le Peillet n'avait pas été consulté.
```

## Anti-patterns de cette skill

- Règles trop vagues ("être plus attentif") → reformuler en action concrète
- Règles au passé ("j'aurais dû") → reformuler au présent impératif
- Écrire sans confirmation de l'utilisateur
- Oublier le "Why:"
