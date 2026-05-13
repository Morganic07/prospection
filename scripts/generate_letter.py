#!/usr/bin/env python3
"""Genere lettre de motivation (Opus 4.7) + PDFs (lettre + CV) via weasyprint."""
import json, sys, subprocess, argparse, re
from datetime import date
from pathlib import Path

import markdown as md_lib
import weasyprint

PROMPT_TEMPLATE = """\
Tu es Francois Pina. Genere une lettre de motivation professionnelle en francais \
pour le poste ci-dessous, en t'appuyant sur ton profil LinkedIn.

La lettre doit :
- Etre adressee a l'employeur mentionne
- Mettre en avant les experiences IA/MLOps/formation les plus pertinentes du profil
- Etre sobre, directe, sans formule creuse
- Tenir en une page (400-500 mots)
- Commencer par "Madame, Monsieur," et finir par une formule de politesse standard
- N'utiliser AUCUN em dash (—) : remplacer par un tiret simple (-) ou reformuler la phrase

Reponds UNIQUEMENT avec le contenu Markdown de la lettre (pas de commentaires, pas de blocs de code).

PROFIL LINKEDIN:
{profil}

POSTE:
Titre: {titre}
Employeur: {employeur}
Description: {description}
"""

def slugify(text: str) -> str:
    text = text.lower()
    for src, dst in [('à','a'),('â','a'),('ä','a'),('é','e'),('è','e'),('ê','e'),
                     ('ë','e'),('î','i'),('ï','i'),('ô','o'),('ö','o'),
                     ('ù','u'),('û','u'),('ü','u'),('ç','c')]:
        text = text.replace(src, dst)
    text = re.sub(r'[^a-z0-9]+', '-', text)
    return text.strip('-')

def generate_letter_md(offre: dict, profil_path: str, output_dir: str, date_str: str) -> str:
    with open(profil_path, "r", encoding="utf-8") as f:
        profil = f.read()

    prompt = PROMPT_TEMPLATE.format(
        profil=profil,
        titre=offre.get("titre", ""),
        employeur=offre.get("employeur", ""),
        description=offre.get("description", ""),
    )

    result = subprocess.run(
        ["claude", "-p", prompt, "--model", "claude-opus-4-7"],
        capture_output=True, text=True, timeout=120
    )

    if result.returncode != 0:
        raise RuntimeError(f"claude CLI error: {result.stderr}")

    content = result.stdout.strip()
    # Securite : remplacer les em dashes residuels
    content = content.replace("—", "-")

    slug = slugify(offre.get("titre", "poste"))
    filename = f"{date_str}-{slug}.md"
    out_path = Path(output_dir) / filename
    out_path.write_text(content, encoding="utf-8")
    return str(out_path)

def md_to_pdf(md_path: str, pdf_path: str) -> str:
    content = Path(md_path).read_text(encoding="utf-8")
    html = md_lib.markdown(content)
    styled_html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  body {{ font-family: Arial, sans-serif; font-size: 11pt; margin: 2cm; line-height: 1.5; }}
  h1 {{ font-size: 14pt; }} h2 {{ font-size: 12pt; }}
</style></head><body>{html}</body></html>"""
    weasyprint.HTML(string=styled_html).write_pdf(pdf_path)
    return pdf_path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profil", default="profil_linkedin.md")
    parser.add_argument("--output-dir", default="lettres")
    parser.add_argument("offre_json")
    args = parser.parse_args()

    offre = json.loads(args.offre_json)
    date_str = str(date.today())
    output_dir = Path(args.output_dir)
    output_dir.mkdir(exist_ok=True)

    print("Generation de la lettre via Opus 4.7...")
    md_path = generate_letter_md(offre, args.profil, str(output_dir), date_str)
    print(f"Lettre MD : {md_path}")

    pdf_path = md_path.replace(".md", ".pdf")
    md_to_pdf(md_path, pdf_path)
    print(f"Lettre PDF : {pdf_path}")

    # CV depuis profil_linkedin.md
    cv_pdf = "cv_francois_pina.pdf"
    md_to_pdf(args.profil, cv_pdf)
    print(f"CV PDF : {cv_pdf}")

    print(json.dumps({"lettre_md": md_path, "lettre_pdf": pdf_path, "cv_pdf": cv_pdf}))

if __name__ == "__main__":
    main()
