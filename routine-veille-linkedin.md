# Routine — Veille LinkedIn IA quotidienne (spec prête pour /schedule cloud)

**Statut : à créer en cloud dès que `/schedule` (compte claude.ai distant) refonctionne.**
Le plan de contrôle des agents distants Anthropic est indisponible depuis le
2026-05-18 (échecs répétés et espacés ; pas la config utilisateur ni le repo).

## Pourquoi cloud et pas local
- Cloud `/schedule` = exécution serveur autonome, tourne même Claude fermé → seule
  option valable pour une cadence quotidienne 8h.
- Local (`CronCreate`/loop) = ne se déclenche que si Claude tourne à l'heure dite,
  meurt à la fermeture de session, `durable:true` non persistant ici, expire à 7 j.
  → palliatif faible uniquement.

## Cadence
Tous les jours **07h57** (Europe/Paris). Cron : `57 7 * * *` (off-minute pour
éviter le pic d'API à 8h00 pile).

## Périmètre validé par l'utilisateur (2026-05-19)
**Shortlist seule — AUCUNE génération / candidature / envoi automatique.**
Génération lettre+CV et brouillons uniquement sur validation explicite, hors routine.

## Prompt de la routine (à passer tel quel à /schedule)
> Veille LinkedIn IA quotidienne (shortlist seule, AUCUNE génération/candidature/
> envoi auto). 1) Skill linkedin-search canal Jobs sur libellés ML/IA senior
> (Head of AI, Staff Machine Learning Engineer, Director Machine Learning,
> Principal AI Engineer, Lead AI Engineer), sort_by relevance, 1 page chacun.
> 2) Dédoublonner vs candidatures.json ET vs offres déjà présentées les jours
> précédents (ne resignaler que l'inédit). 3) Pass-1 `score.py --seuil 4
> --secteur prive` ; pour les survivants, description via
> `GET /api/v1/linkedin/jobs/{id}` ; pass-2 `score_agent_batch.py --secteur
> prive --workers 8`. 4) Présenter UNIQUEMENT la shortlist des nouvelles offres
> `score_agent>=7` (tableau : score, poste, employeur, lieu, lien, canal de
> dépôt) puis STOP — ne pas générer lettre+CV ni brouillon, attendre validation
> explicite. Si MCP mcp-linkedin déconnecté / « Needs authentication » : le
> signaler et s'arrêter. Aucune offre >=7 inédite → « RAS » en une ligne.

## Quand /schedule remarche
Dire « réessaie schedule » → créer la routine cloud avec la cadence et le prompt
ci-dessus, **puis supprimer le cron local** `e66f99d2` (CronDelete) s'il existe
encore, pour ne pas avoir les deux.
