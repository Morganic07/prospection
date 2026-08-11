#!/usr/bin/env python3
"""Genere lettre de motivation et CV (Opus 4.7), tous deux adaptes a l'offre, puis PDFs via weasyprint."""
import json, sys, subprocess, argparse, re, base64
from datetime import date
from pathlib import Path

import markdown as md_lib
import weasyprint

# ---------------------------------------------------------------------------
# Prompt LETTRE - formelle FP, references precises a l'offre, signature complete
# ---------------------------------------------------------------------------

LETTRE_PROMPT = """\
Tu es François Pina. Génère une lettre de motivation formelle en français \
pour le poste ci-dessous, en t'appuyant sur ton profil LinkedIn.

CONTEXTE
Tu candidates dans la fonction publique française. Les recruteurs FP (DINUM, ANSSI, \
ministères, agences) attendent un courrier formel, structuré, qui montre que \
l'offre a été lue attentivement.

STRUCTURE EXIGÉE (Markdown)
Bloc en-tête :
- En haut à droite : "Saint-Germain-en-Laye, le {date_fr}"
- En haut à gauche : nom + adresse + téléphone + email du candidat
- En dessous : nom de l'employeur

Corps :
- "Madame, Monsieur,"
- 1er paragraphe : objet (candidature au poste de [titre exact]) + d'où tu as vu l'offre
- 2e paragraphe : ce qui t'attire dans CE poste précisément (cite 1-2 éléments de la description, \
montre que tu l'as lue)
- 3e paragraphe : 2-3 expériences/compétences DU PROFIL qui collent au poste (concret, jamais générique)
- 4e paragraphe : ce que tu apporterais, posture (architecte / formateur / les deux)
- Formule de politesse FP : "Je vous prie d'agréer, Madame, Monsieur, l'expression de ma considération distinguée."

Signature :
- "François Pina" sur une ligne

CONTRAINTES
- Longueur : 400 à 500 mots, une page max
- Ton sobre, direct, jamais marketing
- AUCUN em dash (—) : utilise un tiret simple (-) uniquement
- AUCUN emoji, AUCUN superlatif (passionné, dynamique, motivé...)
- Tu peux accepter Paris/IDF en hybride (présentiel partiel ok)

ANTI-SLOP - TICS D'ÉCRITURE IA À BANNIR
- Aucun contraste binaire : "ce n'est pas X, c'est Y", "il ne s'agit pas de X mais de Y", \
"pas X, mais Y". Affirme directement ce que tu veux dire.
- Aucune énumération réflexe de trois éléments parallèles (trois adjectifs, trois \
compléments) : une liste ne se justifie que si chaque élément porte un fait.
- Aucun amplificateur creux : véritable, incontournable, majeur, clé (en adjectif), \
au cœur de, à l'ère de, dans un monde où, enjeu, levier, s'inscrit dans, joue un rôle crucial.
- Un fait ou un chiffre du profil vaut mieux qu'un adjectif : jamais deux adjectifs \
là où un résultat mesurable existe.
- Test de portabilité : une phrase qui conviendrait telle quelle à un autre candidat \
ou une autre offre est à remplacer par un élément propre à CE profil et CETTE offre.
(Les conventions FP restent légitimes : la formule d'agrément finale n'est pas du slop.)

ACCENTS - CRITIQUE
Utilise systématiquement les accents français corrects partout :
à, â, ä, é, è, ê, ë, î, ï, ô, ö, ù, û, ü, ç. Aucun mot ne doit être écrit \
en ASCII s'il prend normalement un accent. Exemples : "François" pas "Francois", \
"expérience" pas "experience", "à" pas "a" (préposition), "été" pas "ete".

TERMINOLOGIE TECHNIQUE - PIÈGES DE TRADUCTION LITTÉRALE
La traduction littérale anglais→français produit des termes incorrects en ML francophone.
Termes corrects à utiliser :
- "modèles de langage" (PAS "modèles de langue") : "language models" → langage = système, langue = idiome
- "grands modèles de langage" ou "LLM" pour "large language models"
- "traitement automatique du langage" (TAL) ou "traitement automatique des langues" (selon contexte)
- "apprentissage profond" pour "deep learning"
- "apprentissage automatique" ou "machine learning" (les deux acceptés)
- "apprentissage supervisé / non supervisé / par renforcement"
- "réseau de neurones" (PAS "réseau neuronal" qui existe mais est moins idiomatique)
- "ajustement fin" ou "fine-tuning" pour "fine-tuning" (les deux acceptés)
- "plongements" ou "embeddings" (les deux acceptés, embeddings dominant en pratique)
- "recherche augmentée par récupération" ou "RAG" pour "retrieval-augmented generation"
- "génération augmentée" pour "augmented generation" en général
- En cas de doute : garder le terme anglais en italique plutôt qu'inventer un calque français.

Réponds UNIQUEMENT avec le Markdown de la lettre. Pas de commentaires, pas de bloc de code.

PROFIL LINKEDIN
{profil}

OFFRE
Titre: {titre}
Employeur: {employeur}
Lieu: {lieu}
Description: {description}
"""

LETTRE_PROMPT_PRIVE = """\
Tu es François Pina. Génère une lettre de motivation en français pour le poste \
ci-dessous (secteur privé), en t'appuyant sur ton profil LinkedIn.

CONTEXTE
Tu candidates dans une entreprise privée (scale-up, éditeur, ESN, grand groupe). \
Le registre est professionnel mais direct, orienté proposition de valeur, sans \
formalisme administratif.

STRUCTURE EXIGÉE (Markdown)
- Pas de bloc en-tête postal (pas d'adresse, pas de date) : registre privé, pas administratif.
- Formule d'appel : "Madame, Monsieur," sur sa propre ligne, en ouverture. La lettre PDF \
peut être lue, imprimée ou transférée détachée de l'email : elle doit rester autonome.
- Accroche : 1 phrase qui dit pourquoi ce poste / cette entreprise t'intéresse \
(cite 1 élément concret de l'offre)
- Paragraphe valeur : 2-3 réalisations DU PROFIL qui répondent au besoin (concret, chiffré si possible)
- Paragraphe apport : ce que tu apportes à l'équipe (posture architecte/lead/formateur)
- Clôture brève et cordiale (ex. "Cordialement,"), SANS la formule administrative FP \
("Je vous prie d'agréer... considération distinguée")
- Signature : "François Pina"

CONTRAINTES
- 250 à 350 mots
- Ton direct, factuel, jamais marketing, aucun superlatif
- AUCUN em dash (—) : tiret simple (-) uniquement
- AUCUN emoji

ANTI-SLOP - TICS D'ÉCRITURE IA À BANNIR
- Aucun contraste binaire : "ce n'est pas X, c'est Y", "il ne s'agit pas de X mais de Y", \
"pas X, mais Y". Affirme directement.
- Aucune énumération réflexe de trois éléments parallèles ; chaque élément d'une liste \
porte un fait, sinon il saute.
- Aucun amplificateur creux : véritable, incontournable, majeur, clé (en adjectif), \
au cœur de, à l'ère de, dans un monde où, enjeu, levier, s'inscrit dans, joue un rôle crucial.
- Un chiffre du profil vaut mieux qu'un adjectif.
- Test de portabilité : une phrase qui conviendrait telle quelle à un autre candidat \
ou une autre entreprise est à remplacer par du spécifique.

ACCENTS - CRITIQUE
Utilise systématiquement les accents français corrects (à â ä é è ê ë î ï ô ö ù û ü ç). \
Aucun mot accentué écrit en ASCII (« François » pas « Francois »).

TERMINOLOGIE TECHNIQUE
- "modèles de langage" (PAS "modèles de langue")
- "grands modèles de langage" ou "LLM"
- "apprentissage profond" pour "deep learning"
- En cas de doute : terme anglais en italique plutôt qu'un calque inventé.

Réponds UNIQUEMENT avec le Markdown de la lettre. Pas de commentaires.

PROFIL LINKEDIN
{profil}

OFFRE
Titre: {titre}
Employeur: {employeur}
Lieu: {lieu}
Description: {description}
"""

# ---------------------------------------------------------------------------
# Prompt CV - adapte a l'offre, structure FP propre, hierarchie visuelle
# ---------------------------------------------------------------------------

CV_PROMPT = """\
Tu es un spécialiste de la rédaction de CV pour la fonction publique française. \
À partir du profil LinkedIn ci-dessous et de l'offre cible, rédige un CV de François Pina \
en Markdown, propre, structuré, **adapté spécifiquement à cette offre**.

ADAPTATION À L'OFFRE
- Réordonne les expériences pour mettre en avant celles qui collent au poste
- Pour chaque expérience pertinente, choisis 2-3 puces qui résonnent avec la description de l'offre
- Pour les expériences moins pertinentes, condense en une ligne
- Choisis 8-12 compétences qui matchent l'offre (pas toutes)

STRUCTURE EXIGÉE (Markdown)

# François Pina
**[Titre de poste cible, ex: "Architecte IA souveraine | MLOps | Formation"]**

Saint-Germain-en-Laye, Île-de-France | France entière / Remote | 0679370505 | francois@deers.fr | linkedin.com/in/francoispina

---

IMPÉRATIF MISE EN FORME : le bloc coordonnées (ville, dispo, téléphone, email, LinkedIn) \
tient sur **UNE SEULE ligne Markdown**, éléments séparés par " | " (espace de chaque côté). \
Ne JAMAIS le répartir sur deux lignes : en Markdown un saut de ligne simple est fusionné \
sans espace au rendu PDF, ce qui collerait deux champs (ex. "Remote 0679370505").

## Profil

Une seule phrase (max 35 mots) qui te positionne par rapport à l'offre. \
Concret, factuel, jamais générique.

## Expériences

### [Poste] - [Employeur]
*[Période] - [Lieu]*

- Puce 1 (verbe d'action + résultat mesurable si possible)
- Puce 2
- Puce 3

(répéter pour chaque expérience pertinente, en ordre antichronologique)

## Formation

| Année | Diplôme | Établissement |
|-------|---------|---------------|
| ... | ... | ... |

## Compétences

`compétence1` `compétence2` ... (8-12 max, choisies en fonction de l'offre)

## Langues

Français (natif), Anglais (professionnel)

## Certifications

- Cert 1 (année, école)
- Cert 2

CONTRAINTES
- AUCUN emoji, AUCUN em dash (—), AUCUN caractère unicode décoratif
- ANTI-SLOP : aucun contraste binaire ("pas X, mais Y"), aucun triple adjectif réflexe, \
aucun amplificateur creux (véritable, incontournable, stratégique, innovant, clé). \
Chaque puce porte un fait ou un résultat, pas une qualité auto-déclarée.
- Markdown standard uniquement
- Pas de section "À propos" / "About me"
- Pas de section "Centres d'intérêt"
- Si un brevet existe (US 20020041203 A1), le mentionner sous Certifications

ACCENTS - CRITIQUE
Utilise systématiquement les accents français corrects partout dans le CV :
à, â, ä, é, è, ê, ë, î, ï, ô, ö, ù, û, ü, ç. Aucun mot ne doit être écrit \
en ASCII s'il prend normalement un accent. Exemples obligatoires :
"François Pina", "Expériences", "déploiement", "Période", "Diplôme", \
"Établissement", "Compétences", "Français", "Année", "spécialisé", \
"intégration", "évaluation", "modèle", "système", "réseau", "données".

TERMINOLOGIE TECHNIQUE - PIÈGES DE TRADUCTION LITTÉRALE
La traduction littérale anglais→français produit des termes incorrects en ML francophone.
Termes corrects à utiliser :
- "modèles de langage" (PAS "modèles de langue") : "language models" → langage = système, langue = idiome
- "grands modèles de langage" ou "LLM" pour "large language models"
- "traitement automatique du langage" (TAL) ou "traitement automatique des langues" (selon contexte)
- "apprentissage profond" pour "deep learning"
- "apprentissage automatique" ou "machine learning" (les deux acceptés)
- "apprentissage supervisé / non supervisé / par renforcement"
- "réseau de neurones" (PAS "réseau neuronal" qui existe mais est moins idiomatique)
- "ajustement fin" ou "fine-tuning" pour "fine-tuning" (les deux acceptés)
- "plongements" ou "embeddings" (les deux acceptés, embeddings dominant en pratique)
- "recherche augmentée par récupération" ou "RAG" pour "retrieval-augmented generation"
- "génération augmentée" pour "augmented generation" en général
- Éviter les calques bizarres ; en cas de doute, garder le terme anglais en italique plutôt que d'inventer.

Reponds UNIQUEMENT avec le Markdown du CV. Pas de commentaires.

PROFIL LINKEDIN
{profil}

OFFRE CIBLE
Titre: {titre}
Employeur: {employeur}
Description: {description}
"""

# ---------------------------------------------------------------------------
# CSS pour rendu PDF propre (lettre + CV)
# ---------------------------------------------------------------------------

PDF_CSS = """
@page { size: A4; margin: 2.5cm 2.5cm; }
body {
  font-family: "Source Sans Pro", "Helvetica Neue", Helvetica, Arial, sans-serif;
  font-size: 11pt;
  line-height: 1.7;
  color: #222;
  text-align: justify;
  hyphens: auto;
}
h1 { font-size: 20pt; margin: 0 0 0.3em 0; color: #1a1a1a; letter-spacing: 0.5px; text-align: left; }
h2 { font-size: 12pt; margin: 1.6em 0 0.5em 0; color: #1a1a1a;
     border-bottom: 1px solid #999; padding-bottom: 3px;
     text-transform: uppercase; letter-spacing: 1px; text-align: left; }
h3 { font-size: 11pt; margin: 1em 0 0.2em 0; color: #1a1a1a; text-align: left; }
p { margin: 1.2em 0; text-align: justify; }
ul { margin: 0.4em 0 0.8em 1.2em; padding: 0; }
li { margin: 0.3em 0; text-align: justify; }
table { border-collapse: collapse; margin: 0.5em 0; font-size: 10pt; }
th, td { padding: 4px 12px 4px 0; text-align: left; }
em { color: #555; font-style: italic; }
strong { color: #000; }
hr { border: none; border-top: 1px solid #ccc; margin: 0.6em 0; }
code { background: #f0f0f0; padding: 1px 6px; border-radius: 3px;
       font-family: inherit; font-size: 10pt; }
.lettre-header { text-align: left; }
"""

# ---------------------------------------------------------------------------
# Fonctions
# ---------------------------------------------------------------------------

MONTHS_FR = ["janvier", "fevrier", "mars", "avril", "mai", "juin",
             "juillet", "aout", "septembre", "octobre", "novembre", "decembre"]

def date_fr(d: date) -> str:
    return f"{d.day} {MONTHS_FR[d.month - 1]} {d.year}"

def slugify(text: str) -> str:
    text = text.lower()
    for src, dst in [('à','a'),('â','a'),('ä','a'),('é','e'),('è','e'),('ê','e'),
                     ('ë','e'),('î','i'),('ï','i'),('ô','o'),('ö','o'),
                     ('ù','u'),('û','u'),('ü','u'),('ç','c')]:
        text = text.replace(src, dst)
    text = re.sub(r'[^a-z0-9]+', '-', text)
    return text.strip('-')

def _clean_em_dash(text: str) -> str:
    return text.replace("—", "-").replace("–", "-")

def _strip_code_fence(text: str) -> str:
    """Retire une clôture de bloc de code enveloppant la sortie du LLM.

    Le modèle emballe parfois la lettre dans ```` ```markdown ... ``` ````
    malgré la consigne du prompt. On ne se fie pas au prompt : on neutralise
    une ligne d'ouverture ``` (avec tag de langue optionnel : markdown, md…)
    en première ligne et/ou une ligne de fermeture ``` en dernière ligne,
    indépendamment (le cas signalé incluait un ``` seul en fin de courrier).
    Sans effet sur une lettre normale (qui ne commence jamais par ```).
    """
    lines = text.strip().split("\n")
    if lines and re.match(r"^```[a-zA-Z0-9_+-]*$", lines[0].strip()):
        lines = lines[1:]
    if lines and lines[-1].strip() == "```":
        lines = lines[:-1]
    return "\n".join(lines).strip()

def _call_claude(prompt: str, model: str = "claude-opus-4-7", timeout: int = 180) -> str:
    result = subprocess.run(
        ["claude", "-p", prompt, "--model", model],
        capture_output=True, text=True, timeout=timeout
    )
    if result.returncode != 0:
        raise RuntimeError(f"claude CLI error ({model}): {result.stderr}")
    return _clean_em_dash(_strip_code_fence(result.stdout.strip()))

def generate_letter_md(offre: dict, profil_path: str, output_dir: str, date_str: str,
                       registre: str = "public") -> str:
    profil = Path(profil_path).read_text(encoding="utf-8")
    d = date.fromisoformat(date_str)
    if registre == "prive":
        prompt = LETTRE_PROMPT_PRIVE.format(
            profil=profil,
            titre=offre.get("titre", ""),
            employeur=offre.get("employeur", ""),
            lieu=offre.get("lieu", ""),
            description=offre.get("description", ""),
        )
    else:
        prompt = LETTRE_PROMPT.format(
            profil=profil,
            date_fr=date_fr(d),
            titre=offre.get("titre", ""),
            employeur=offre.get("employeur", ""),
            lieu=offre.get("lieu", ""),
            description=offre.get("description", ""),
        )
    content = _call_claude(prompt)
    slug = slugify(offre.get("slug") or offre.get("titre", "poste"))
    out_path = Path(output_dir) / f"{date_str}-{slug}.md"
    out_path.write_text(content, encoding="utf-8")
    return str(out_path)

def generate_cv_md(offre: dict, profil_path: str, output_dir: str, date_str: str) -> str:
    profil = Path(profil_path).read_text(encoding="utf-8")
    prompt = CV_PROMPT.format(
        profil=profil,
        titre=offre.get("titre", ""),
        employeur=offre.get("employeur", ""),
        description=offre.get("description", ""),
    )
    content = _call_claude(prompt)
    slug = slugify(offre.get("slug") or offre.get("titre", "poste"))
    out_path = Path(output_dir) / f"{date_str}-{slug}-cv.md"
    out_path.write_text(content, encoding="utf-8")
    return str(out_path)

def md_to_pdf(md_path: str, pdf_path: str) -> str:
    md_content = Path(md_path).read_text(encoding="utf-8")
    md_content = _clean_em_dash(md_content)
    html_body = md_lib.markdown(md_content, extensions=["tables"])
    full_html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>{PDF_CSS}</style></head>
<body>{html_body}</body></html>"""
    weasyprint.HTML(string=full_html).write_pdf(pdf_path)
    return pdf_path

def pdf_to_base64(pdf_path: str) -> str:
    return base64.b64encode(Path(pdf_path).read_bytes()).decode("ascii")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profil", default="profil_linkedin.md")
    parser.add_argument("--output-dir", default="lettres")
    parser.add_argument("--registre", choices=["public", "prive"], default="public")
    parser.add_argument("offre_json")
    args = parser.parse_args()

    offre = json.loads(args.offre_json)
    date_str = str(date.today())
    output_dir = Path(args.output_dir)
    output_dir.mkdir(exist_ok=True)

    print("Generation de la lettre (Opus 4.7)...", file=sys.stderr)
    lettre_md = generate_letter_md(offre, args.profil, str(output_dir), date_str,
                                   registre=args.registre)
    lettre_pdf = lettre_md.replace(".md", ".pdf")
    md_to_pdf(lettre_md, lettre_pdf)
    print(f"  Lettre : {lettre_pdf}", file=sys.stderr)

    print("Generation du CV adapte (Opus 4.7)...", file=sys.stderr)
    cv_md = generate_cv_md(offre, args.profil, str(output_dir), date_str)
    cv_pdf = cv_md.replace(".md", ".pdf")
    md_to_pdf(cv_md, cv_pdf)
    print(f"  CV     : {cv_pdf}", file=sys.stderr)

    print(json.dumps({
        "lettre_md": lettre_md,
        "lettre_pdf": lettre_pdf,
        "cv_md": cv_md,
        "cv_pdf": cv_pdf,
    }, ensure_ascii=False))

if __name__ == "__main__":
    main()
