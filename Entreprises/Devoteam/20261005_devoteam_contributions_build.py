from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import copy

CORAL = "F8485E"; GREY = "4B5563"; DARK = "3C3C3A"; INK = "111111"; MUTED = "666666"
PINK = "FEE2E2"; ROSE = "FF9EAB"; ICE = "D9DEE5"; PAPER = "F4F4F2"; WHITE = "FFFFFF"
FONT = "Montserrat"; FONT_B = "Montserrat SemiBold"

prs = Presentation("/home/ubuntu/cerveaux/francois/projets/devoteam-thales-elancourt/livrables/20260925_thales-elancourt_demarche-architecte_v2-core-tlas-ecartee.pptx")
# remove every existing slide
sldIdLst = prs.slides._sldIdLst
for sldId in list(sldIdLst):
    prs.part.drop_rel(sldId.rId)
    sldIdLst.remove(sldId)
BLANK = prs.slide_layouts[10]


def rgb(h):
    return RGBColor.from_string(h)


def text(slide, x, y, w, h, runs, size=11, color=INK, bold=False, align="l",
         anchor="t", spacing=4, name=None):
    """runs: str, or list of paragraphs; a paragraph is str or list of (text, opts)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
    paras = runs if isinstance(runs, list) else [runs]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER}[align]
        para.space_after = Pt(spacing)
        segs = p if isinstance(p, list) else [(p, {})]
        for t, o in segs:
            r = para.add_run()
            r.text = t
            f = r.font
            b = o.get("bold", bold)
            f.name = FONT_B if b else FONT
            f.size = Pt(o.get("size", size))
            f.color.rgb = rgb(o.get("color", color))
    return tb


def box(slide, x, y, w, h, fill, shape=MSO_SHAPE.RECTANGLE, line=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
    if line:
        s.line.color.rgb = rgb(line); s.line.width = Pt(0.75)
    else:
        s.line.fill.background()
    s.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.06
    return s


def header(slide, title, sub):
    text(slide, 0.34, 0.26, 9.3, 0.45, title, size=22, color=CORAL, name="Titre")
    text(slide, 0.34, 0.68, 9.3, 0.3, sub, size=11, color=MUTED, name="Sous-titre")


def band(slide, msg):
    box(slide, 0, 4.9, 10, 0.725, PINK)
    text(slide, 0.5, 4.9, 9, 0.725, msg, size=11, color=CORAL, align="c", anchor="m", spacing=0)


def card(slide, x, y, w, h, head, headfill, body, size=10.5):
    box(slide, x, y, w, h, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, line="DDDDDA")
    box(slide, x, y, w, 0.42, headfill, MSO_SHAPE.ROUNDED_RECTANGLE)
    box(slide, x, y + 0.3, w, 0.12, headfill)
    text(slide, x + 0.15, y, w - 0.3, 0.42, head, size=11, color=WHITE, bold=True, anchor="m", spacing=0)
    text(slide, x + 0.18, y + 0.58, w - 0.36, h - 0.7, body, size=size, color=INK, spacing=5)


def table(slide, x, y, w, rows, colw, size=10, rowh=0.36):
    shp = slide.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(rowh * len(rows)))
    tbl = shp.table
    tblPr = tbl._tbl.tblPr
    for attr in ("firstRow", "bandRow"):
        tblPr.set(attr, "0")
    style = tblPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}tableStyleId")
    if style is not None:
        tblPr.remove(style)
    for i, cw in enumerate(colw):
        tbl.columns[i].width = Inches(cw)
    for r, row in enumerate(rows):
        tbl.rows[r].height = Inches(rowh)
        for c, val in enumerate(row):
            cell = tbl.cell(r, c)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.05)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            head = r == 0
            cell.fill.fore_color.rgb = rgb(DARK if head else (WHITE if r % 2 else PAPER))
            tf = cell.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]
            run = p.add_run(); run.text = val
            run.font.size = Pt(size - (0.5 if head else 0))
            b = head or c == 0
            run.font.name = FONT_B if b else FONT
            run.font.color.rgb = rgb(WHITE if head else (CORAL if c == 0 else INK))
    return shp


def new(notes=None):
    s = prs.slides.add_slide(BLANK)
    if notes:
        s.notes_slide.notes_text_frame.text = notes
    return s


# 1. Titre ------------------------------------------------------------------
s = new("Ouvrir sur l'objet de l'échange : au-delà de la mission, trois façons de contribuer.")
box(s, 0, 0, 10, 5.625, CORAL)
text(s, 0.6, 0.55, 8.8, 0.3, "DEVOTEAM AI APPS · 6 OCTOBRE 2026", size=11, color=WHITE)
text(s, 0.6, 1.25, 8.8, 1.6, "Ce que j'apporte à Devoteam AI Apps", size=36, color=WHITE, anchor="b")
text(s, 0.6, 3.05, 8.8, 0.5, "Architecte IA, formateur et auteur : trois façons de contribuer.", size=16, color=WHITE)
text(s, 0.6, 4.4, 8.8, 0.6, [[("François Pina, architecte IA, arrivé le 5 octobre 2026", {})], [("Présenté à Frédéric Simons, CTO de Devoteam AI Apps", {})]], size=12, color=WHITE)

# 2. Profil -----------------------------------------------------------------
s = new("Le freelance m'a appris à vendre ce que je sais faire. Je l'apporte ici.")
header(s, "D'où je viens", "Je forme, je conseille et je construis des agents. Je l'ai fait en freelance avant d'arriver.")
rows = [
    ("Formation", "IA générative et Claude Code, pour débutants comme pour équipes techniques"),
    ("Conseil et architecture", "Grands comptes à systèmes critiques : Thales, Safran, ArianeGroup"),
    ("Agents", "Claude, MCP (Model Context Protocol, le standard qui branche un modèle sur des outils), n8n"),
    ("Écriture", "La Forge, roman d'entreprise publié en français et en anglais"),
]
for i, (k, v) in enumerate(rows):
    y = 1.15 + i * 0.88
    box(s, 0.34, y, 0.62, 0.62, CORAL if i % 2 == 0 else GREY, MSO_SHAPE.OVAL)
    text(s, 0.34, y, 0.62, 0.62, str(i + 1), size=16, color=WHITE, bold=True, align="c", anchor="m", spacing=0)
    text(s, 1.15, y + 0.02, 4.6, 0.7, [[(k, {"bold": True, "color": INK, "size": 12})], v], size=10.5, color=MUTED, spacing=3)
box(s, 6.15, 1.15, 3.5, 3.4, DARK, MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 6.45, 1.45, 2.9, 0.3, "EXPÉRIENCE", size=10, color=ROSE, bold=True)
text(s, 6.45, 1.75, 2.9, 0.3, "près de", size=12, color=WHITE)
text(s, 6.45, 2.0, 2.9, 0.8, "25 ans", size=40, color=WHITE)
text(s, 6.45, 2.8, 2.9, 1.5, "de systèmes critiques, du logiciel embarqué au modèle de langage servi sur site.", size=11.5, color=WHITE)

# 3. Vue d'ensemble -----------------------------------------------------------
s = new("Chaque thème a un usage principal. Certains servent aussi ailleurs, je le signale sur chaque planche.")
header(s, "Trois façons de contribuer", "Chaque thème a un usage principal. Certains en ont un second.")
cols = [
    ("Afterwork, forum", CORAL, "5", "thèmes", "Pour les consultants, en soirée. Des sujets vécus, qui font parler une salle."),
    ("Formation, cours", GREY, "2", "thèmes", "Pour les équipes, en interne ou via Campus. Des contenus déjà éprouvés."),
    ("Génération de business", DARK, "2", "thèmes", "Pour les clients. Deux sujets qui ouvrent une conversation commerciale."),
]
for i, (h, c, n, u, d) in enumerate(cols):
    x = 0.34 + i * 3.13
    card(s, x, 1.15, 2.95, 3.1, h, c, [])
    text(s, x + 0.2, 1.75, 2.6, 0.9, [[(n, {"size": 40, "color": c}), ("  " + u, {"size": 12, "color": MUTED})]], spacing=0)
    text(s, x + 0.2, 2.75, 2.55, 1.4, d, size=11, color=INK)
band(s, "Neuf thèmes au total, chacun prêt à être daté.")

# 4. Afterworks ---------------------------------------------------------------
s = new("Cinq sujets que je peux tenir dès ce trimestre.")
header(s, "Afterworks et forums", "Des sujets vécus, qui font parler une salle de consultants.")
table(s, 0.34, 1.12, 9.32, [
    ["Thème", "Ce que la salle repart avec", "Second usage"],
    ["Le roman d'entreprise", "Comment une mission devient un livre, et ce qu'il change pour le consultant et ses clients", ""],
    ["100 % humain avec un second cerveau", "Déléguer la mémoire et la routine pour garder le jugement", ""],
    ["Votre jeu de baston avec Claude Code", "Un jeu construit en direct, pour voir ce qu'un agent sait faire", ""],
    ["Vos IA pour la famille", "Des usages concrets à la maison, et leurs limites", ""],
    ["Écrire avec l'IA sans texte d'IA", "Pourquoi un texte « sent l'IA », et comment l'éviter", "Formation"],
], [2.75, 5.3, 1.27], size=10, rowh=0.55)
band(s, "Premier afterwork possible dès que Campus me donne une date et une salle.")

# 5. Formations ---------------------------------------------------------------
s = new("Les deux contenus dérivent de supports que j'utilise déjà en freelance.")
header(s, "Formations et cours", "Des contenus prêts à dériver de supports que j'utilise déjà.")
card(s, 0.34, 1.15, 4.55, 2.6, "Claude Code, de A à Z", CORAL, [
    [("Objectif. ", {"bold": True}), ("Utiliser Claude de A à Z, puis créer ses propres applications et agents IA.", {})],
    [("Public. ", {"bold": True}), ("Débutants en IA et en code, professionnels qui automatisent, futurs architectes IA.", {})],
    [("Prérequis. ", {"bold": True}), ("Aucun.", {})],
    [("Retour stagiaires. ", {"bold": True}), ("Formation notée 5 étoiles.", {})],
])
card(s, 5.11, 1.15, 4.55, 2.6, "Claude pour la gestion d'entreprise", GREY, [
    [("Objectif. ", {"bold": True}), ("Assister le juridique et le contrôle de gestion avec l'IA.", {})],
    [("Second usage. ", {"bold": True}), ("Business : le sujet ouvre une porte chez le client.", {})],
])
band(s, "Durée et format de chaque module à caler avec Campus.")

# 6. Business -----------------------------------------------------------------
s = new("Deux offres pour les PME, qui s'enseignent aussi en formation.")
header(s, "Génération de business", "Deux sujets qui ouvrent une conversation commerciale chez un client.")
for i, (h, c, prob, rep) in enumerate([
    ("La Forge", CORAL, "Pas d'informaticiens, et des processus métier qui attendent d'être automatisés.",
     "Créer dans l'entreprise une capacité de développement portée par les métiers."),
    ("L'IA souveraine sur site pour les PME", GREY, "Des données qui ne doivent pas sortir de l'entreprise.",
     "Un LLM (grand modèle de langage) local sur Apple Silicon, à coût maîtrisé."),
]):
    x = 0.34 + i * 4.77
    card(s, x, 1.15, 4.55, 3.15, h, c, [
        [("PROBLÈME CLIENT", {"bold": True, "size": 9.5, "color": MUTED})], prob, "",
        [("RÉPONSE", {"bold": True, "size": 9.5, "color": MUTED})], rep, "",
        [("Second usage : formation", {"bold": True, "color": c})],
    ], size=11)
band(s, "Chaque offre se vend à un client, puis s'enseigne aux équipes Devoteam.")

# 7. Affaires -----------------------------------------------------------------
s = new("Groupe MP : la condition reste à lever avec Mickaël Lorvin. Élancourt : le compte est porté par Aurore.")
header(s, "Deux affaires en cours", "La Forge intéresse déjà deux clients.")
card(s, 0.34, 1.15, 4.55, 2.5, "Groupe MP", CORAL, [
    [("Objet. ", {"bold": True}), ("Mettre en place une Forge, une équipe interne qui automatise ses processus avec l'IA.", {})],
    [("Volume. ", {"bold": True}), ("Environ 20 k€, soit à peu près 18 jours de conseil.", {})],
    [("Contact. ", {"bold": True}), ("Mickaël Lorvin.", {})],
    [("Condition. ", {"bold": True}), ("Groupe MP accepte de contracter avec Devoteam.", {})],
])
card(s, 5.11, 1.15, 4.55, 2.5, "Thales LAS, Élancourt", GREY, [
    [("Objet. ", {"bold": True}), ("Forge présentée le 28 septembre, dans le cadre de la squad IA.", {})],
    [("Accueil. ", {"bold": True}), ("Intérêt marqué du client.", {})],
    [("Volume. ", {"bold": True}), ("Montant non défini à ce stade.", {})],
    [("Suite. ", {"bold": True}), ("Portée par Aurore Bourçois.", {})],
])
band(s, "Le même dispositif sert Groupe MP et un site Thales.")

# 8. Projection ---------------------------------------------------------------
s = new("Hypothèses : TJM de 1 100 €. Pas de revenu récurrent après le transfert, seulement des missions ponctuelles de coaching, non comptées. La baisse de 18 à 14 jours par Forge n'est pas encore mesurée.")
header(s, "Projection : une Forge générique, personnalisée par client",
       "Chaque Forge réutilise le même socle. Seule la personnalisation se refait chez le client.")
box(s, 0.34, 1.12, 9.32, 1.55, DARK, MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 0.6, 1.3, 1.9, 1.2, [[("Sur 12 mois", {"bold": True})], "Prix d'une Forge : 20 k€"], size=11, color=WHITE, anchor="m")
for i, (lab, n, ca, j, fill) in enumerate([("Prudent", "2 Forges", "40 k€", "36 jours", ICE),
                                            ("Central", "4 Forges", "80 k€", "64 jours", ROSE),
                                            ("Ambitieux", "8 Forges", "160 k€", "120 jours", ICE)]):
    x = 2.65 + i * 2.3
    box(s, x, 1.25, 2.15, 1.29, fill)
    text(s, x + 0.15, 1.31, 1.9, 1.2, [
        [(lab.upper() + " · " + n, {"bold": True, "size": 9.5, "color": DARK})],
        [(ca, {"size": 24, "color": INK})],
        [(j + " de conseil", {"size": 10, "color": DARK})]], spacing=2)
text(s, 0.34, 2.95, 9.32, 1.6, [
    [("Jours par Forge. ", {"bold": True}), ("18 pour les deux premières, 14 ensuite, grâce au socle réutilisé.", {})],
    [("Capacité. ", {"bold": True}), ("Une Forge demande environ un jour par semaine pendant six mois.", {})],
    [("Seuil. ", {"bold": True}), ("Au-delà de quatre Forges en parallèle, il faut former un second animateur.", {})],
    [("Socle réutilisé. ", {"bold": True}), ("La progression des katas, les supports de formation, la méthode d'accompagnement.", {})],
], size=11, spacing=7)
band(s, "TJM de 1 100 €. Aucun revenu récurrent compté après le transfert.")

# 9. Focus Forge ---------------------------------------------------------------
s = new("Le client n'est pas nommé ici. Le roman La Forge sert d'illustration.")
header(s, "Comment marche une Forge", "Six mois pour qu'une entreprise sans informaticiens produise ses propres automatisations.")
steps = [("Mois 1", "Des volontaires", "Trois ou quatre volontaires internes, issus des métiers."),
         ("Mois 1 à 5", "Des katas", "De petits défis d'automatisation interne, de difficulté croissante."),
         ("Mois 1 à 6", "Un accompagnement", "Un jour par semaine au départ, puis de moins en moins."),
         ("Mois 6", "Un transfert", "Le jour où la Forge se déclare prête, elle continue seule.")]
box(s, 0.6, 1.62, 8.8, 0.06, "DDDDDA")
for i, (m, h, d) in enumerate(steps):
    x = 0.34 + i * 2.36
    c = CORAL if i in (0, 3) else GREY
    text(s, x, 1.15, 2.1, 0.3, m.upper(), size=9.5, color=MUTED, bold=True)
    box(s, x, 1.5, 0.3, 0.3, c, MSO_SHAPE.OVAL)
    box(s, x, 2.0, 2.18, 1.75, PAPER, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.15, 2.15, 1.9, 2.3, [[(h, {"bold": True, "size": 12, "color": c})], d], size=10.5, color=INK, spacing=6)
band(s, "Au bout de six mois, la Forge tourne sans moi.")

# 10. Demande ----------------------------------------------------------------
s = new("Trois décisions, chacune avec un interlocuteur à nommer.")
header(s, "Ce dont j'ai besoin", "Trois décisions pour démarrer.")
for i, (h, d) in enumerate([("Un contact Campus", "Pour caler le premier afterwork : date, salle, public."),
                            ("Les formations à produire en premier", "Valider les thèmes, la durée et le format."),
                            ("Un porteur technique pour l'offre Forge", "Pour industrialiser le socle et former un second animateur.")]):
    y = 1.15 + i * 1.12
    box(s, 0.34, y, 9.32, 0.95, PAPER, MSO_SHAPE.ROUNDED_RECTANGLE)
    box(s, 0.55, y + 0.18, 0.6, 0.6, CORAL, MSO_SHAPE.OVAL)
    text(s, 0.55, y + 0.18, 0.6, 0.6, str(i + 1), size=16, color=WHITE, bold=True, align="c", anchor="m", spacing=0)
    text(s, 1.4, y + 0.14, 8.0, 0.7, [[(h, {"bold": True, "size": 13})], [(d, {"color": MUTED})]], size=11, spacing=3)
band(s, "Chaque décision a besoin d'un interlocuteur nommé.")

prs.save("20261005_devoteam_contributions.pptx")
print("ok", len(prs.slides))
