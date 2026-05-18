#!/usr/bin/env python3
"""Pass 2 scoring: Claude Sonnet 4.6 critique. Lit une offre JSON depuis stdin, écrit JSON avec score_agent + raison."""
import json, sys, subprocess, argparse, re

PROMPT_TEMPLATE = """\
Tu es un recruteur expert. Voici le profil LinkedIn de François Pina \
et une offre d'emploi dans la fonction publique française.

Évalue la pertinence de cette offre pour ce profil de 0 à 10.

Critères de notation :
- Plus : domaine IA / MLOps / formation / architecture souveraine / management technique
- Plus : poste cadre A ou A+ (le candidat est CTO senior, 20+ ans d'expérience)
- Moins : poste junior (chargé de mission débutant, alternance, stage)
- Moins : hors domaine principal (santé, justice, social, éducation primaire/secondaire)

Mobilité du candidat :
- Basé à Toulouse, accepte le télétravail
- Accepte aussi Paris / Île-de-France en présentiel partiel (hybride)
- NE PAS pénaliser une offre parisienne si l'hybride est possible ou non mentionné
- Pénaliser seulement si présentiel à temps plein imposé hors IDF/Toulouse

Réponds UNIQUEMENT avec ce JSON (pas de texte autour) :
{{"score": N, "raison": "1-2 phrases expliquant le score"}}

PROFIL:
{profil}

OFFRE:
Titre: {titre}
Employeur: {employeur}
Domaine: {domaine}
Lieu: {lieu}
Description: {description}
"""

PROMPT_TEMPLATE_PRIVE = """\
Tu es un recruteur expert. Voici le profil LinkedIn de François Pina \
et une offre d'emploi dans le secteur privé (entreprise, scale-up, ESN, éditeur).

Évalue la pertinence de cette offre pour ce profil de 0 à 10.

Critères de notation :
- Plus : domaine IA / LLM / MLOps / data / architecture / plateforme tech
- Plus : séniorité cohérente avec un profil CTO 20+ ans (Head of, Principal, Staff, Lead, Director)
- Moins : poste junior, alternance, stage
- Moins : hors domaine tech/IA

Mobilité du candidat :
- Basé à Saint-Germain-en-Laye (Île-de-France), accepte le télétravail
- Accepte Paris / IDF en hybride ou présentiel partiel
- NE PAS pénaliser une offre full remote ou IDF
- Pénaliser seulement si présentiel temps plein imposé hors IDF

Réponds UNIQUEMENT avec ce JSON (pas de texte autour) :
{{"score": N, "raison": "1-2 phrases expliquant le score"}}

PROFIL:
{profil}

OFFRE:
Titre: {titre}
Employeur: {employeur}
Domaine: {domaine}
Lieu: {lieu}
Description: {description}
"""

def score_offre_with_agent(offre: dict, profil_path: str, secteur: str = "public") -> dict:
    with open(profil_path, "r", encoding="utf-8") as f:
        profil = f.read()

    template = PROMPT_TEMPLATE_PRIVE if secteur == "prive" else PROMPT_TEMPLATE
    prompt = template.format(
        profil=profil,
        titre=offre.get("titre", ""),
        employeur=offre.get("employeur", ""),
        domaine=offre.get("domaine", ""),
        lieu=offre.get("lieu", ""),
        description=offre.get("description", ""),
    )

    result = subprocess.run(
        ["claude", "-p", prompt, "--model", "claude-sonnet-4-6"],
        capture_output=True, text=True, timeout=60
    )

    if result.returncode != 0:
        raise RuntimeError(f"claude CLI error: {result.stderr}")

    raw = result.stdout.strip()
    match = re.search(r'\{.*\}', raw, re.DOTALL)
    if not match:
        raise RuntimeError(f"Réponse non-JSON de l'agent: {raw[:200]}")

    data = json.loads(match.group())
    return {"score_agent": data["score"], "raison": data["raison"]}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profil", default="profil_linkedin.md")
    parser.add_argument("--secteur", choices=["public", "prive"], default="public")
    args = parser.parse_args()

    raw = sys.stdin.read().strip()
    offre = json.loads(raw)
    result = score_offre_with_agent(offre, profil_path=args.profil, secteur=args.secteur)
    offre.update(result)
    print(json.dumps(offre, ensure_ascii=False))

if __name__ == "__main__":
    main()
