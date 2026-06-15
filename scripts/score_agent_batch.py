"""Pass 2 scoring en parallèle : lit un tableau JSON d'offres depuis stdin,
écrit le tableau enrichi (score_agent + raison), trié par score_agent décroissant.

Réutilise score_agent.score_offre_with_agent (un appel `claude -p` par offre,
I/O-bound) via un pool de threads → ~Nx plus rapide que l'enchaînement séquentiel.
"""
import argparse, json, sys, importlib.util
from concurrent.futures import ThreadPoolExecutor, as_completed

_spec = importlib.util.spec_from_file_location(
    "score_agent", __file__.rsplit("/", 1)[0] + "/score_agent.py"
)
score_agent = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(score_agent)


def score_batch(offres, profil_path, secteur="public", workers=8):
    """Score les offres en parallèle. Conserve toutes les offres ; une offre en
    erreur reçoit score_agent=-1 et la raison de l'échec (jamais d'exception
    propagée pour ne pas perdre le lot)."""
    results = [None] * len(offres)

    def _one(i, offre):
        try:
            r = score_agent.score_offre_with_agent(offre, profil_path, secteur)
            return i, {**offre, **r}
        except Exception as e:  # offre isolée : ne pas faire tomber le lot
            return i, {**offre, "score_agent": -1, "raison": f"ERREUR: {e}"}

    with ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
        futs = [ex.submit(_one, i, o) for i, o in enumerate(offres)]
        for f in as_completed(futs):
            i, res = f.result()
            results[i] = res

    results.sort(key=lambda o: o.get("score_agent", -1), reverse=True)
    return results


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--profil", default="profil_linkedin.md")
    p.add_argument("--secteur", choices=["public", "prive"], default="public")
    p.add_argument("--workers", type=int, default=8)
    args = p.parse_args()

    offres = json.loads(sys.stdin.read())
    if isinstance(offres, dict):
        offres = [offres]
    out = score_batch(offres, args.profil, args.secteur, args.workers)
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
