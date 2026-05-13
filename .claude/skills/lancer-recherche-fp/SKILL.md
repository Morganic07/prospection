---
name: lancer-recherche-fp
description: Lancer ou poursuivre le workflow complet de candidature aux offres de la fonction publique (choisirleservicepublic.gouv.fr). Utiliser ce skill quand l'utilisateur dit "lance la recherche", "poursuis le wf", "continue le workflow candidatures", "fais les prochaines offres", "passe a la page suivante", ou demande de reprendre ou de scaler le pipeline candidatures. Pour une candidature individuelle ciblée, preferer le skill `generate-candidature`.
---

# Lancer / Poursuivre le workflow candidatures FP

Orchestrateur du pipeline complet : recherche d'offres → scoring 2 passes → generation lettre+CV → drafts Gmail. S'appuie sur les 3 skills atomiques existants :

- `choisirleservicepublic-search` : navigation + scraping des pages
- `generate-candidature` : generation individuelle lettre+CV+draft pour une offre donnee
- `tracker-candidatures` : lecture/ecriture de `candidatures.json`

## Etat avant de lancer

Toujours commencer par lire l'etat du tracking :

```bash
cd /home/francoispina/git_projects/postuler-gouv
python3 scripts/manage_candidatures.py stats
```

Et lister les URLs deja vues pour exclusion :

```bash
python3 -c "import json; d=json.load(open('candidatures.json')); print(len(d), 'urls connues'); [print(' -', o['url']) for o in d]"
```

## Mode "lancer" (debut de session)

Quand l'utilisateur demande de lancer la recherche sans plus de precision :

1. Demander : **page N**, **mots-cles**, **seuil agent** (defaut : page 1, "ia", seuil 6)
2. Recuperer les offres de la page via Playwright (`browser_navigate` + `browser_evaluate` cf. skill `choisirleservicepublic-search`)
3. Filtrer les URLs deja dans `candidatures.json`
4. Pass 1 keyword : `python3 scripts/score.py --seuil 4`
5. Pour chaque offre passant pass 1, enrichir avec la description complete (urllib + regex sur `Vos missions` / `Profil recherche`)
6. Pass 2 Sonnet 4.6 : `python3 scripts/score_agent.py`
7. Trier par `score_agent` decroissant
8. Presenter un tableau Markdown a l'utilisateur :
   - Score | Poste | Employeur | Lieu | Email | Raison
   - Indiquer pour chaque si la candidature passe par **email** (mailto: trouve) ou **portail** (formulaire externe)
9. **STOP** : demander a l'utilisateur de valider quelles offres traiter (toutes >=N, top K, selection manuelle...)

## Mode "poursuivre" (reprise de session)

Quand l'utilisateur demande de reprendre / continuer :

1. Lire `candidatures.json` et identifier l'etat :
   - Combien postulees / candidature prete / a postuler / refusees
   - Quelle est la derniere page traitee (deduire des URLs)
2. Proposer les options en respectant le contexte :
   - **Traiter les "a postuler"** restantes (generer lettre+CV+draft pour celles qui n'ont pas de PDF)
   - **Passer a la page suivante**
   - **Generer les drafts manquants** pour les "candidature prete"
   - **Stats / vue d'ensemble**

## Methodes de candidature observees

Les offres FP ne passent pas toutes par email. Verifier toujours via `urllib + regex` sur la section "Personnes a contacter" :

| Cas | Action |
|---|---|
| **Email mailto: present** | Pipeline complet : lettre + CV + draft Gmail via `scripts/create_draft.py` |
| **Email dans le texte** (sans mailto:) | Idem : pipeline complet, l'email est dans `Personnes a contacter` |
| **Lien externe Postuler** (talent-soft, welcometothejungle, passerelles.economie.gouv.fr...) | Generer seulement lettre + CV en PDF. Indiquer a l'utilisateur le lien du portail et les chemins des PDFs a uploader manuellement. **NE PAS** creer de draft Gmail. |
| **Aucun email, aucun lien clair** | Generer PDFs + recommander de cliquer "Postuler" sur la page source pour decouvrir la procedure |

## Pieges connus a eviter

1. **Heredoc Bash quote** : ne PAS utiliser `<<'EOF'` / `<<'PYEOF'`. Ecrire le code Python dans un `.py` temporaire et l'executer (cf. [[feedback-no-quoted-heredoc]]).
2. **Email tronque par regex laxiste** : utiliser le pattern `[\w.+-]+@[\w.-]+\.[a-z]{2,}(?:\.[a-z]{2,})?` pour capter les TLDs composes comme `.gouv.fr`.
3. **Doublons d'URLs** dans la pagination : 2 offres avec le meme titre mais des references differentes ont des URLs distinctes, ne pas confondre avec un vrai doublon.
4. **Offre "Deja vue"** marquee par le site : c'est un marker UI, l'URL est neanmoins dans `candidatures.json` (a verifier).
5. **Body Gmail = lettre dupliquee** : NE PAS utiliser `--body-file <lettre.md>`. Le body Gmail doit etre court (4-5 lignes) ; la lettre complete est en PJ (cf. skill `generate-candidature`).
6. **Coordonnees obsoletes du LinkedIn** : profil source dit Toulouse + free.fr, mais [[user-coordonnees]] dit Saint-Germain-en-Laye + francois@deers.fr. Le `profil_linkedin.md` a deja ete corrige, mais verifier que les nouvelles entrees ne reintroduisent pas l'erreur.
7. **Terminologie ML francaise** : cf. [[feedback-terminologie-fr-ml]]. "modeles de langage" (pas "de langue"), etc.

## Couts / latences indicatifs

- **Pass 1 keyword (10 offres)** : instantane
- **Fetch descriptions urllib (10 offres)** : ~5-15 s
- **Pass 2 Sonnet 4.6 (10 offres)** : ~3-4 min (sequentiel, ~20s/offre)
- **Generation Opus 4.7 (1 lettre + 1 CV adapte)** : ~50-60 s par offre
- **Total page 1 (10 offres scorees + top 3 generations + drafts)** : ~10-15 min

## Workflow ideal (page 1 a 12)

Une page = 20 offres. Strategie recommandee pour ne pas exploser le cout Opus :

1. Toutes pages : scoring pass 1 + pass 2 (rapide, ~3 min/page)
2. Generation lettre+CV : **uniquement** pour offres avec `score_agent >= 7`
3. Drafts Gmail : **uniquement** pour offres avec email direct
4. Reporter les `score_agent == 6` (cas ambigus) a un round suivant si bande passante

## Commandes utiles

```bash
# Stats actuelles
python3 scripts/manage_candidatures.py stats

# Liste filtree
python3 scripts/manage_candidatures.py list --statut "a postuler"

# Marquer postule
python3 scripts/manage_candidatures.py update-status "<url>" "postule"

# Dry-run draft Gmail (sans envoyer)
python3 scripts/create_draft.py --dry-run --to ... --subject ... --attach ...
```
