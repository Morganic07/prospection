#!/usr/bin/env python3
"""Pass 1 scoring: keyword match. Lit JSON lines depuis stdin, écrit JSON lines sur stdout."""
import json, sys, argparse, re, unicodedata

KEYWORDS = {
    "ia_core":    ["ia", "intelligence artificielle", "llm", "mlops",
                   "machine learning", "deep learning", "nlp", "gen ai", "rag",
                   "ai factory", "ai engineer", "ai scientist", "ai model",
                   "ai act", "ai ops", "genai"],
    "formation":  ["formateur", "formation", "pedagogie", "acculturation", "academy"],
    "architecture": ["architecte", "architecture", "souverain", "on-premise",
                     "cloud", "devops", "infra"],
    "management": ["cto", "chef de projet", "responsable", "lead", "directeur", "manager"],
    "data":       ["data scientist", "data engineer", "donnees", "analytics"],
}

WEIGHTS = {"ia_core": 4, "formation": 3, "architecture": 2, "management": 2, "data": 1}

KEYWORDS_PRIVE = {
    "ia_core":    KEYWORDS["ia_core"] + ["data scientist", "data engineer",
                  "ml engineer", "computer vision", "generative ai", "agentic"],
    "tech":       ["software engineer", "platform engineer", "backend", "devops",
                   "kubernetes", "sre", "staff engineer", "principal engineer"],
    "architecture": KEYWORDS["architecture"],
    "management": KEYWORDS["management"] + ["head of", "vp engineering", "engineering manager"],
    "data":       KEYWORDS["data"],
}

WEIGHTS_PRIVE = {"ia_core": 4, "tech": 3, "architecture": 2, "management": 2, "data": 1}

def _strip_accents(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(c for c in nfkd if not unicodedata.combining(c))

def score_offre(offre: dict, secteur: str = "public") -> int:
    raw = (offre.get("titre", "") + " " + offre.get("domaine", "")).lower()
    text = _strip_accents(raw)
    kw_map = KEYWORDS_PRIVE if secteur == "prive" else KEYWORDS
    w_map = WEIGHTS_PRIVE if secteur == "prive" else WEIGHTS
    total = 0
    for cat, kws in kw_map.items():
        hits = sum(1 for kw in kws if re.search(r'\b' + re.escape(_strip_accents(kw)) + r'\b', text))
        total += w_map[cat] * hits
    return min(10, total)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seuil", type=int, default=4)
    parser.add_argument("--secteur", choices=["public", "prive"], default="public")
    args = parser.parse_args()

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        offre = json.loads(line)
        s = score_offre(offre, secteur=args.secteur)
        if s >= args.seuil:
            offre["score_keyword"] = s
            print(json.dumps(offre, ensure_ascii=False))

if __name__ == "__main__":
    main()
