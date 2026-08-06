#!/usr/bin/env bash
# check-slop-livrable.sh - hook PostToolUse (Write|Edit)
# Filet mecanique du skill stop-ai-slop : signale les tics d'ecriture IA
# dans les fichiers potentiellement livrables que Claude vient d'ecrire.
# Lecture seule : il signale (exit 2 = stderr remonte a Claude), il ne
# bloque ni ne corrige rien. Le jugement (regle de trois, contenu creux,
# contraste binaire subtil) reste au skill stop-ai-slop.

set -u

INPUT=$(cat)
FILE=$(printf '%s' "$INPUT" | jq -r '.tool_input.file_path // empty' 2>/dev/null)
[ -n "$FILE" ] && [ -f "$FILE" ] || exit 0

# Seuls les formats de texte redige (un livrable PDF se controle avant conversion)
case "$FILE" in
  *.md|*.txt|*.html|*.eml) ;;
  *) exit 0 ;;
esac

# Fichiers internes du cerveau : exclus. La regle du cerveau est claire :
# le grep anti-slop vise LE LIVRABLE, jamais le repo (em-dashes herites,
# patterns cites en contre-exemple dans les skills, format des history).
# NB : ne pas exclure tout */.claude/* : les brouillons de livrables vivent
# souvent dans ~/.claude/jobs/<id>/tmp/, qui doit rester controle.
case "$FILE" in
  */.claude/hooks/*|*/.claude/skills/*|*/.claude/projects/*|*/skills/*|*/memory/*|*/inbox/*|*/Activity/*|/srv/cerveaux/chat/*) exit 0 ;;
  *CLAUDE.md|*ME.md|*TOOLS.md|*README*|*GUIDE*|*COWORK*|*INDEX.md|*knowledge.md|*history*.md|*MEMORY.md|*profil_linkedin.md|*AGENTS.md) exit 0 ;;
esac

HITS=""

DASH=$(grep -nE "—|–" "$FILE" 2>/dev/null | head -5)
if [ -n "$DASH" ]; then
  HITS="Em/en-dash (regle du cerveau : zero dans un livrable) :
$DASH"
fi

SLOP=$(grep -inE "n.est pas (un|une|juste|seulement)|il ne s.agit pas|que vous soyez|n.hésitez pas|je reste à votre disposition|au plaisir d.échanger|en conclusion|véritable|incontournable|force est de constater|il est important de noter|joue un rôle|s.impose comme|libérer le potentiel|dans un monde où|à l.ère de" "$FILE" 2>/dev/null | head -8)
if [ -n "$SLOP" ]; then
  HITS="$HITS
Formules du lexique stop-ai-slop :
$SLOP"
fi

[ -z "$HITS" ] && exit 0

{
  echo "ALERTE SLOP possible dans $FILE (hook check-slop-livrable) :"
  echo "$HITS"
  echo "Si ce fichier est un texte destine a sortir du cerveau (mail, post, lettre, doc client) : appliquer le skill stop-ai-slop avant livraison. Chaque ligne signalee se justifie ou se reecrit. Si c'est un fichier interne mal classe, l'ajouter aux exclusions du hook."
} >&2
exit 2
