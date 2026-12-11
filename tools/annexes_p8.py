# -*- coding: utf-8 -*-
"""P8 — Annexes 1, 2 et 3 (hors 25 pages, fichiers séparés, H-04 : aucun PDF).
  paper/annexes/Annexe_1_grille_brute.xlsx  : export des 68 cellules documentées (feuilles grille, B_annuel, _methodo, _fx, _calc)
  paper/annexes/Annexe_2_sources.docx       : sources par pays (lien cliquable, date d'accès, classe A/B/C) + classification
  paper/annexes/Annexe_3_methodologie.docx  : définitions, conversions de devise, agrégations, exclusions, règle de l'Annexe 4
Chaque phrase hors tableau porte une note de bas de page = annotation d'un atome LOCKED (C13).
Usage : python3 tools/annexes_p8.py <racine>  (après notebooks/build_grille.py)"""
import sys, os, re, json, subprocess, collections
from urllib.parse import urlparse
from openpyxl import load_workbook

ROOT = sys.argv[1]
REF = os.path.join(ROOT, "tools", "reference_t7.docx")
ANX = os.path.join(ROOT, "paper", "annexes")
GRID = os.path.join(ROOT, "data", "processed", "grille_comparative.xlsx")
latest = {}
for line in open(os.path.join(ROOT, "execution_log.jsonl"), encoding="utf-8"):
    e = json.loads(line)
    if e.get("kind") == "claim":
        latest[e["atom_id"]] = e
locked = {k: v for k, v in latest.items() if v["state"] == "LOCKED"}


def esc(t):
    return re.sub(r'([\\`*_$<>\[\]^~#|])', r'\\\1', str(t))


def annot(aid):
    v = locked[aid]
    s = f'src: {v["source_url"]} | extrait: "{v["verbatim"]}" | atome: {aid} | [{v["reliability"]}]'
    if v.get("conform_1_3") is False:
        s += f' | NON CONFORME 1.3 — stades inclus : {v.get("stages_included", "")}'
    return s


class Doc:
    def __init__(self):
        self.lines, self.notes = [], []

    def p(self, *sentences):
        """Paragraphe : (phrase, [atomes]) ... ; une note par phrase."""
        out = []
        for s, atoms in sentences:
            self.notes.append(" ; ".join(annot(a) for a in atoms))
            out.append(esc(s) + f"[^{len(self.notes)}]")
        self.lines += [" ".join(out), ""]

    def h(self, level, t):
        self.lines += ["#" * level + " " + t, ""]

    def table(self, head, rows, widths):
        self.lines.append("| " + " | ".join(head) + " |")
        self.lines.append("|" + "|".join("-" * w for w in widths) + "|")
        for r in rows:
            self.lines.append("| " + " | ".join(str(c).replace("\n", " ") for c in r) + " |")
        self.lines.append("")

    def write(self, title, out):
        md = ["---", f'title: "{title}"', "lang: fr-FR", "---", ""] + self.lines
        md += [f"[^{i}]: {esc(n)}" for i, n in enumerate(self.notes, 1)]
        mdp = out + ".md.txt"
        open(mdp, "w", encoding="utf-8").write("\n".join(md) + "\n")
        subprocess.run(["pandoc", "-f", "markdown-smart", mdp, "--reference-doc", REF, "-o", out], check=True)
        os.remove(mdp)
        print("->", out, "| notes", len(self.notes))


def link(u):
    host = urlparse(u).netloc.replace("www.", "")
    return f"[{esc(host)}]({u})"


# ------------------------------------------------------------------ Annexe 1
def annexe1():
    wb = load_workbook(GRID)
    for name in list(wb.sheetnames):
        if name not in ("grille", "B_annuel", "_methodo", "_fx", "_calc", "synthese"):
            del wb[name]
    ws = wb.create_sheet("Lisez-moi", 0)
    for t in ["Annexe 1 — Grille brute pays par pays (68 cellules documentées) — guide l.111",
              "Feuille grille : 17 variables × 4 pays = 68 cellules ; chaque cellule renseignée porte en commentaire l'annotation de ses atomes (source, extrait, identifiant, classe A/B/C) ; chaque n/a porte sa raison.",
              "Feuille B_annuel : variables annuelles B1, B2, B7, B8, une colonne par année 2020-2025 (H-02).",
              "Feuilles _methodo, _fx, _calc : définitions et périmètres, taux de change, conversions et moyennes glissantes (détail en Annexe 3).",
              "Feuille synthese : extrait littéral de chaque cellule (tableau synthétique de la Partie III).",
              "Export de data/processed/grille_comparative.xlsx (registre des sources : Annexe 2)."]:
        ws.append([t])
    ws.column_dimensions["A"].width = 150
    from openpyxl.comments import Comment
    ws["A1"].comment = Comment(annot("E098.1"), "T7")
    out = os.path.join(ANX, "Annexe_1_grille_brute.xlsx")
    wb.save(out)
    print("->", out, wb.sheetnames)


# ------------------------------------------------------------------ Annexe 2
PAYS = [("FR", "France"), ("DE", "Allemagne"), ("UK", "Royaume-Uni"), ("NL", "Pays-Bas"), ("EU", "Sources européennes"),
        ("INT", "Sources internationales")]


def annexe2():
    ws = load_workbook(GRID)["_sources"]
    hdr = [c.value for c in ws[1]]
    rows = [dict(zip(hdr, [c.value for c in r])) for r in ws.iter_rows(min_row=2) if r[0].value]
    d = Doc()
    d.h(1, "Objet")
    d.p(("Cette annexe liste chaque source par pays, avec un lien cliquable, sa date d'accès et sa classe de fiabilité.", ["E099.1"]),
        ("Elle intègre la classification de fiabilité des sources prévue par le guide.", ["E162.1"]))
    d.p((f"Le registre compte {len(rows)} URL, dont {sum(r['classe'] == 'A' for r in rows)} de classe A, "
         f"{sum(r['classe'] == 'B' for r in rows)} de classe B et {sum(r['classe'] == 'C' for r in rows)} de classe C.", ["E077.5"]))
    d.h(1, "Classification de fiabilité (guide, section 4.6)")
    d.p(("La classe A, fiabilité maximale, regroupe les associations nationales de VC, les organismes publics, le Fonds européen d'investissement et l'OCDE.", ["E077.1"]),
        ("La classe B, fiabilité forte, couvre les rapports d'auditeurs réputés et des plateformes de données reconnues.", ["E077.2"]),
        ("La classe C comprend CB Insights, PitchBook, Sifted, Maddyness et la presse spécialisée.", ["E077.3"]))
    cls = [("France Invest", "FR", "A"), ("BVK", "DE", "A"), ("BVCA", "UK", "A"), ("NVP", "NL", "A"), ("Bpifrance", "FR", "A"),
           ("KfW Capital", "DE", "A"), ("British Business Bank (BBB)", "UK", "A"), ("Invest-NL", "NL", "A"),
           ("European Investment Fund (EIF)", "EU", "A"), ("OCDE", "INT", "A"), ("EY", "—", "B"), ("KPMG", "—", "B"), ("Atomico", "—", "B"),
           ("Dealroom", "—", "B"), ("CB Insights", "—", "C"), ("PitchBook", "—", "C"), ("Sifted", "—", "C"), ("Maddyness", "—", "C"),
           ("Presse spécialisée (dont Tech.eu)", "—", "C")]
    ref = {"A": "guide l.209", "B": "guide l.210", "C": "guide l.211"}
    d.table(["Organisation", "Pays", "Classe", "Référence"], [(esc(o), p, f"[{c}]", ref[c]) for o, p, c in cls], [40, 8, 8, 14])
    for cc, lab in PAYS:
        rr = sorted([r for r in rows if r["pays"] == cc], key=lambda r: (r["classe"], str(r["editeur"]), str(r["titre"])))
        if not rr:
            continue
        d.h(1, f"{lab} ({len(rr)} sources)")
        d.table(["Titre", "Éditeur", "Lien", "Accès", "Classe", "Guide"],
                [(esc(r["titre"]), esc(r["editeur"]), link(r["url"]), r["date_acces"], f"[{r['classe']}]", r["liste_guide"]) for r in rr],
                [40, 20, 18, 15, 7, 7])
    d.write("Annexe 2 — Sources par pays, liens, dates d'accès et classification de fiabilité",
            os.path.join(ANX, "Annexe_2_sources.docx"))


# ------------------------------------------------------------------ Annexe 3
def annexe3():
    wb = load_workbook(GRID)
    d = Doc()
    d.h(1, "Objet")
    d.p(("Cette annexe détaille la méthodologie : conversions de devise, agrégations et choix d'exclusion.", ["E100.1"]))
    d.h(1, "1. Définitions et périmètre")
    d.p(("Le VC early stage regroupe le pre-seed, le seed et la série A jusqu'à environ 15 M€ par tour ; les séries B et suivantes et le growth equity sont exclus.", ["E026.1"]),
        ("Le volume levé correspond aux montants annoncés publiquement, convertis en euros.", ["E026.3"]),
        ("Un deal est un tour levé par une start-up, et un abondement en continuation ne compte pas comme un nouveau deal.", ["E026.4"]),
        ("L'origine des capitaux est le siège social de l'investisseur lead du tour.", ["E026.5"]))
    d.p(("L'analyse couvre 2020-2025, car les rapports annuels d'une année paraissent en avril-mai de l'année suivante.", ["E078.5"]))
    ws = wb["_methodo"]
    rows = [r for r in ws.iter_rows(min_row=2, values_only=True) if r[0]]
    d.table(["Élément", "Contenu", "Référence"], [(esc(a), esc(b), esc(c or "")) for a, b, c in rows[:8]], [22, 60, 18])
    d.h(1, "2. Conversions de devise")
    d.p(("Les montants en livres sterling et en dollars sont convertis en euros au taux moyen annuel de référence publié par la Bundesbank.", ["E021.5", "E021.6"]),
        ("Les seuls calculs admis sont les conversions de devises, les moyennes glissantes sur trois ans et les parts en pourcentage.", ["E075.1", "E284.5", "E078.10"]))
    fx = [r for r in wb["_fx"].iter_rows(min_row=2, values_only=True) if r[0]]
    d.table(["Devise", "Année", "1 € =", "Source", "Atome"], [(a, b, c, link(u), e) for a, b, c, u, e in fx], [10, 10, 12, 30, 12])
    calc = [r for r in wb["_calc"].iter_rows(min_row=2, values_only=True) if r[0]]
    conv = [r for r in calc if str(r[0]).startswith("E021")]
    d.table(["Atome", "Conversion", "Entrées", "Résultat (M€)"], [(a, esc(b), esc(c), r) for a, b, c, r in conv], [12, 48, 24, 14])
    d.h(1, "3. Agrégations")
    d.p(("Les comparaisons de volume portent sur des moyennes glissantes de trois ans, et non sur des années isolées.", ["E284.5"]),
        ("Aucune moyenne ne sert à classer les pays, car les périmètres des séries diffèrent.", ["E284.7"]))
    agg = [r for r in calc if not str(r[0]).startswith("E021")]
    d.table(["Atome", "Calcul", "Entrées", "Résultat"], [(a, esc(b), esc(c), r) for a, b, c, r in agg], [12, 48, 24, 14])
    d.h(1, "4. Choix d'exclusion")
    d.p(("Les données VC allemandes incluent souvent le growth equity.", ["E126.1"]),
        ("La statistique du BVK ventile le capital-risque allemand en Seed, Start-up et Later Stage [A].", ["E126.2"]),
        ("Le guide impose d'appliquer la définition early stage stricte aux données allemandes.", ["E125.1"]))
    d.p(("Le Royaume-Uni n'est plus membre de l'Union européenne depuis janvier 2020.", ["E138.1"]),
        ("Les flux de capital européen vers le Royaume-Uni ont changé de nature après le Brexit.", ["E138.2"]),
        ("Les flux venant de l'Union européenne ne sont pas agrégés dans l'origine européenne de la variable B5 britannique sans note méthodologique.", ["E138.3"]))
    d.p(("Les rapports BVK incluent souvent du growth, d'où l'application de la définition stricte.", ["E078.4"]),
        ("Dealroom étant basé à Amsterdam, ses données présentent un risque de sur-représentation néerlandaise.", ["E078.3"]))
    nc = sorted(k for k, v in locked.items() if v.get("conform_1_3") is False)
    d.table(["Atome", "Cellule", "Valeur (affirmation)", "Stades inclus par la source"],
            [(k, esc(locked[k].get("cell", "")), esc(locked[k]["claim"][:160]), esc(locked[k].get("stages_included", ""))) for k in nc],
            [10, 16, 50, 24])
    d.h(1, "5. Annexe 4 : règle de sélection des deals")
    d.p(("L'Annexe 4 liste, à titre de contexte, les deals early stage les plus importants de chaque pays.", ["E101.231"]),
        ("Elle retient les 20 tours seed et série A les plus élevés de 2024-2025 sous le seuil d'environ 15 M€ par tour, et signale à part les séries A au-delà.", ["E026.1", "E078.5"]),
        ("Les montants sont repris tels que convertis en euros par la source, au taux de référence BCE du jour du tour.", ["E101.232"]),
        ("La source, Tech.eu Funding Explorer, relève de la presse spécialisée et porte donc la classe C.", ["E165.1"]),
        ("Les entreprises françaises citées sont vérifiées sur InfoGreffe ou Pappers.", ["E113.21"]))
    d.write("Annexe 3 — Méthodologie détaillée (conversions de devise, agrégations, choix d'exclusion)",
            os.path.join(ANX, "Annexe_3_methodologie.docx"))


os.makedirs(ANX, exist_ok=True)
annexe1()
annexe2()
annexe3()
