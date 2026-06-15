import json, subprocess, sys

def run_score(offres, seuil=4):
    inp = "\n".join(json.dumps(o) for o in offres)
    result = subprocess.run(
        [sys.executable, "scripts/score.py", "--seuil", str(seuil)],
        input=inp, capture_output=True, text=True,
        cwd="/home/francoispina/git_projects/postuler-gouv"
    )
    assert result.returncode == 0, result.stderr
    return [json.loads(l) for l in result.stdout.strip().split("\n") if l]

def test_offre_ia_score_elevé():
    offres = [{"titre": "Expert IA MLOps", "domaine": "Intelligence artificielle", "url": "https://example.com/1"}]
    res = run_score(offres, seuil=0)
    assert res[0]["score_keyword"] >= 6

def test_offre_hors_sujet_filtree():
    offres = [{"titre": "Infirmier urgences", "domaine": "Santé", "url": "https://example.com/2"}]
    res = run_score(offres, seuil=4)
    assert len(res) == 0

def test_offre_formation_ia_score_correct():
    offres = [{"titre": "Formateur IA générative", "domaine": "Formation", "url": "https://example.com/3"}]
    res = run_score(offres, seuil=0)
    assert res[0]["score_keyword"] >= 5

def test_multiple_offres_filtrées():
    offres = [
        {"titre": "Expert LLM architecture", "domaine": "IA", "url": "https://example.com/4"},
        {"titre": "Agent comptable", "domaine": "Finance", "url": "https://example.com/5"},
    ]
    res = run_score(offres, seuil=4)
    assert len(res) == 1

def test_score_max_10():
    offres = [{"titre": "IA LLM MLOps architecte intelligence artificielle formateur NLP", "domaine": "IA deep learning gen ai", "url": "https://example.com/6"}]
    res = run_score(offres, seuil=0)
    assert res[0]["score_keyword"] <= 10

def run_score_secteur(offres, seuil, secteur):
    inp = "\n".join(json.dumps(o) for o in offres)
    result = subprocess.run(
        [sys.executable, "scripts/score.py", "--seuil", str(seuil), "--secteur", secteur],
        input=inp, capture_output=True, text=True,
        cwd="/home/francoispina/git_projects/postuler-gouv"
    )
    assert result.returncode == 0, result.stderr
    return [json.loads(l) for l in result.stdout.strip().split("\n") if l]

def test_secteur_prive_capte_termes_tech():
    offres = [{"titre": "Senior Platform Engineer Kubernetes", "domaine": "Tech", "url": "https://wttj/p1"}]
    res = run_score_secteur(offres, seuil=0, secteur="prive")
    assert res[0]["score_keyword"] >= 4

def test_secteur_public_inchange():
    offres = [{"titre": "Expert IA MLOps", "domaine": "Intelligence artificielle", "url": "https://csp/p2"}]
    res = run_score_secteur(offres, seuil=0, secteur="public")
    assert res[0]["score_keyword"] >= 6
