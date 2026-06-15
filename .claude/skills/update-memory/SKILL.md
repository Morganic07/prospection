# /update-memory — Scan & persistance fin de session

Scanne la conversation pour en extraire ce qui sera vrai demain, et le route vers le bon fichier.

## Règle de routage

| Information | Destination |
|-------------|-------------|
| Candidature postulée / statut changé | `candidatures.json` via `manage_candidatures.py` |
| Événement daté (entretien, visio, relance, refus) | `history.md` (racine) + `Entreprises/[X]/history.md` si pertinent |
| Nouveau contact (recruteur, DRH, chasseur) | `contacts.jsonl` (une ligne JSON) |
| Info stable sur une entreprise cible | `Entreprises/[X]/knowledge.md` |
| Préférence ou anti-pattern découvert | `ME.md` section correspondante |
| Nouvelle convention d'outil ou de workflow | `TOOLS.md` |
| Décision stratégique | `Strategie/history.md` |

## Ce qu'on ne sauvegarde PAS

- Détails éphémères de la conversation
- Patterns de code dérivables du dépôt
- Données sensibles (mots de passe, tokens, identifiants)
- Ce qui est déjà dans `candidatures.json` ou `profil_linkedin.md`

## Workflow

1. Lire la conversation depuis le début de la session
2. Identifier les éléments à persister (répondre à "est-ce vrai demain ?")
3. Afficher le résumé de ce qui va être écrit :
   ```
   À sauvegarder :
   - history.md : visio DGFiP confirmée 2026-05-26 15h Hermann Woehrel
   - contacts.jsonl : ajouter Jérôme Berr (MacAnders)
   - Entreprises/DGFiP/history.md : premier contact documenté
   ```
4. Demander confirmation avant d'écrire
5. Écrire les fichiers
6. Comprimer si history.md > 500 lignes → archiver dans `history-archive-YYYY.md`
