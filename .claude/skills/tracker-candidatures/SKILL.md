---
name: tracker-candidatures
description: Gerer le suivi des candidatures (candidatures.json). Utiliser ce skill des que l'utilisateur veut voir, modifier ou avoir des stats sur ses candidatures : "montre mes candidatures", "marque comme postule", "combien j'ai postule", "supprime cette offre", "quelles offres je dois encore envoyer".
---

# Tracker Candidatures

Toutes les operations lisent/ecrivent `candidatures.json` via `scripts/manage_candidatures.py`.

## Commandes disponibles

| Phrase utilisateur | Commande |
|---|---|
| "montre mes candidatures" | `python3 scripts/manage_candidatures.py list` |
| "montre mes candidatures a postuler" | `python3 scripts/manage_candidatures.py list --statut "à postuler"` |
| "marque [titre/URL] comme postule" | `python3 scripts/manage_candidatures.py update-status "<url>" "postulé"` |
| "marque [titre/URL] comme refuse" | `python3 scripts/manage_candidatures.py update-status "<url>" "refusé"` |
| "marque [titre/URL] comme candidature prete" | `python3 scripts/manage_candidatures.py update-status "<url>" "candidature prête"` |
| "supprime [titre/URL]" | Identifier l'URL puis appeler `remove_offre` via python3 -c |
| "combien j'ai postule ?" | `python3 scripts/manage_candidatures.py stats` |

## Identifier une offre par titre

Si l'utilisateur donne un titre (pas une URL), chercher l'URL correspondante :

```bash
python3 scripts/manage_candidatures.py list | python3 -c "
import json, sys
titre = 'ANSSI'  # remplacer par le mot-cle de l'utilisateur
for line in sys.stdin:
    o = json.loads(line)
    if titre.lower() in o['titre'].lower():
        print(o['url'], '-', o['titre'])
"
```

## Format d'affichage

Presenter sous forme de tableau markdown :

```markdown
| Score | Titre | Statut | Date |
|-------|-------|--------|------|
| 8/10  | Expert IA ANSSI | à postuler | 2026-05-13 |
```

Grouper par statut si toutes les candidatures sont affichees.

## Statuts possibles

`à postuler` -> `candidature prête` -> `postulé` -> `entretien` -> `refusé`

Formes accentuées obligatoires (le script déclenche `date_postulation` sur `"postulé"` exactement). Ne jamais écrire `postule`/`refuse`/`candidature prete` sans accent : cela crée des doublons de statut.

- `date_postulation` est ajoute automatiquement au passage au statut `postulé`

## Anti-doublon

Lors d'un ajout manuel, si l'URL existe deja dans candidatures.json (peu importe le statut), afficher un avertissement explicite et ne pas ajouter.
