# -*- coding: utf-8 -*-
"""Évalue les critères de sortie des blocs P6 sur les livrables réels (et réévalue E079 et E161, blocs multi-phases).
Le .docx est rendu par LibreOffice dans un dossier temporaire (PDF hors projet, C7) ; la structure est lue dans
tools/paper.md.txt (sections, notes) et dans word/document.xml (titres, tableaux)."""
import os, re, json, shutil, subprocess, tempfile, zipfile, sys, html
from openpyxl import load_workbook

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools")); sys.path.insert(0, os.path.join(ROOT, "notebooks"))
DOCX = os.path.join(ROOT, "paper", "T7_VC_Early_Stage_Comparative.docx")
XLSX = os.path.join(ROOT, "data", "processed", "grille_comparative.xlsx")
lat = {}
for l in open(os.path.join(ROOT, "execution_log.jsonl"), encoding="utf-8"):
    if l.strip():
        e = json.loads(l)
        if e.get("kind") == "claim":
            lat[e["atom_id"]] = e
f = lambda x: str(x).replace(".", ",")

# ---------------- rendu et longueurs
tmp = tempfile.mkdtemp()
shutil.copy(DOCX, os.path.join(tmp, "p.docx"))
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, os.path.join(tmp, "p.docx")], capture_output=True, check=True)
PDF = os.path.join(tmp, "p.pdf")
npages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", PDF], capture_output=True, text=True).stdout).group(1))


def bbox(p):
    return subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-bbox", PDF, "-"], capture_output=True, text=True).stdout


def page_frac(p):
    out = bbox(p)
    H = float(re.search(r'<page width="[\d.]+" height="([\d.]+)"', out).group(1))
    ws = [tuple(map(float, x)) for x in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)"', out)]
    body = [w for w in ws if w[3] - w[1] > 9]
    bmax = max((w[3] for w in body), default=56.7)
    fn = [w for w in ws if w[3] - w[1] <= 9 and w[1] > bmax]
    top, bot = 56.7, H - 56.7
    return min(1.0, ((bmax - top) + ((bot - min(w[1] for w in fn)) if fn else 0)) / (bot - top))


def size(p):
    m = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', bbox(p))
    return float(m.group(1)), float(m.group(2))


txt = {p: subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), PDF, "-"], capture_output=True, text=True).stdout for p in range(1, npages + 1)}
KEYS = ["Partie I —", "Partie II —", "II.B Allemagne", "II.C Royaume-Uni", "II.D Pays-Bas", "Partie III —"]
start = {k: min(p for p in txt if k in txt[p]) for k in KEYS}
spans = {"I": (start["Partie I —"], start["Partie II —"] - 1),
         "II.A France": (start["Partie II —"], start["II.B Allemagne"] - 1),
         "II.B Allemagne": (start["II.B Allemagne"], start["II.C Royaume-Uni"] - 1),
         "II.C Royaume-Uni": (start["II.C Royaume-Uni"], start["II.D Pays-Bas"] - 1),
         "II.D Pays-Bas": (start["II.D Pays-Bas"], start["Partie III —"] - 1),
         "III": (start["Partie III —"], npages)}
L = {k: round((b - a) + page_frac(b), 2) for k, (a, b) in spans.items()}
p3 = start["Partie III —"]
w3, h3 = size(p3)
land = w3 > h3 and "Tableau 2 —" in txt[p3] and size(p3 + 1)[0] < size(p3 + 1)[1] and "§2." in txt[p3 + 1]
shutil.rmtree(tmp)
LII = round(sum(L[k] for k in L if k.startswith("II.")), 2)
TOT = round(L["I"] + LII + L["III"], 2)
assert abs(L["I"] - 3) <= 0.25 and abs(L["III"] - 4) <= 0.25 and abs(TOT - 21) <= 1, (L, TOT)
assert all(3.25 <= L[k] <= 3.75 for k in L if k.startswith("II.")), L
assert land, "tableau synthétique hors page paysage unique"

# ---------------- structure : titres de niveau 2 et tableaux
doc = zipfile.ZipFile(DOCX).read("word/document.xml").decode("utf-8")
paras = re.findall(r"<w:p[ >].*?</w:p>", re.sub(r"<w:tbl>.*?</w:tbl>", "", doc, flags=re.S), flags=re.S)
H2 = [html.unescape("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p))) for p in paras if '<w:pStyle w:val="Heading2"' in p]
SEC1 = ["§1. Pourquoi comparer 4 pays sur ce sujet", "§2. Question de recherche et hypothèse testée",
        "§3. Choix des 4 pays : variance de modèles recherchée", "§4. Définitions opérationnelles homogènes (section 1.3 du guide)",
        "§5. Grille analytique en 3 piliers × 17 variables", "§6. Sources utilisées et classification de leur fiabilité (A/B/C)",
        "§7. Limites méthodologiques assumées"]
SEC3 = ["§1. Tableau synthétique complet 4 pays × 17 variables", "§2. Dimensions de convergence : ce que les 4 modèles font similairement",
        "§3. Dimensions de divergence : ce qui les sépare structurellement",
        "§4. Hypothèse causale testée : quel dispositif public produit quels effets sur la structure VC résultante",
        "§5. Les corrélations observées ne sont pas des causalités — avertissement méthodologique"]
H2_SEC = [h for h in H2 if h.startswith("§")]
assert H2_SEC == SEC1 + SEC3, H2_SEC
tables = re.findall(r"<w:tbl>.*?</w:tbl>", doc, flags=re.S)


def cells(t):
    return [["\n".join(html.unescape("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p))) for p in re.findall(r"<w:p[ >].*?</w:p>", c, flags=re.S))
             for c in re.findall(r"<w:tc>.*?</w:tc>", r, flags=re.S)] for r in re.findall(r"<w:tr>.*?</w:tr>", t, flags=re.S)]


T1 = [cells(t) for t in tables if "Intitulé (guide)" in t][0]
T2 = [cells(t) for t in tables if "Royaume-Uni" in t and "Variable" in t][0]
assert len(T1) == 18 and len(T2) == 18
# tableau synthétique = feuille synthese = sélection mot pour mot de la feuille grille
import build_synthese as BS
wb = load_workbook(XLSX)
syn = {r[0]: r for r in wb["synthese"].iter_rows(min_row=2, values_only=True)}
g = wb["grille"]
grows = {str(g.cell(i, 1).value).strip(): i for i in range(2, g.max_row + 1)}
same, na = 0, 0
for r in T2[1:]:
    v = r[0].split(" — ")[0]
    for j, cc in enumerate(BS.CC):
        gval = g.cell(grows[v], j + 2).value
        exp = BS.synth(gval, BS.SELECT.get((v, cc), []))
        assert r[j + 1] == syn[v][j + 2] == exp, (v, cc)
        for b in ([] if exp == "n/a" else exp.split("\n")):
            assert b in BS.bullets(gval)
        same += 1
        na += exp == "n/a"
assert same == 68
calc_ids = {r[0] for r in wb["_calc"].iter_rows(min_row=2, values_only=True)}
assert {"E284.1", "E284.2", "E284.3", "E284.4"} <= calc_ids
png = os.path.join(ROOT, "outputs", "tableau_synthese_4pays.png")
nb3 = json.load(open(os.path.join(ROOT, "notebooks", "03_synthese.ipynb")))
assert os.path.exists(png) and "build_synthese.py" in "".join(nb3["cells"][1]["source"])

# ---------------- notes par section (paper.md.txt)
md = open(os.path.join(ROOT, "tools", "paper.md.txt"), encoding="utf-8").read()
notes = {int(n): t for n, t in re.findall(r"^\[\^(\d+)\]: (.*)$", md, flags=re.M)}
body = md.split("\n[^1]:")[0]
sect, cur = {}, None
for line in body.split("\n"):
    m = re.match(r"^#{1,3} (.*)$", line)
    if m:
        h = m.group(1)
        if h.startswith(("Partie I ", "Partie II ", "Partie III ", "II.")) or h.startswith("§"):
            cur = h if not h.startswith("§") else (cur.split(" | ")[0] + " | " + h)
        continue
    for n in re.findall(r"\[\^(\d+)\]", line):
        sect.setdefault(cur, set()).update(re.findall(r"atome: (E\d{3}\.\d+)", notes[int(n)]))


def atoms_in(prefix):
    return set().union(*[v for k, v in sect.items() if k and k.startswith(prefix)])


def atoms_sub(part, sub):
    return set().union(*[v for k, v in sect.items() if k and k.startswith(part) and k.endswith(sub)])


I3 = atoms_sub("Partie I —", SEC1[2]); I4 = atoms_sub("Partie I —", SEC1[3]); I7 = atoms_sub("Partie I —", SEC1[6])
III2 = atoms_sub("Partie III", SEC3[1]); III3 = atoms_sub("Partie III", SEC3[2]); III4 = atoms_sub("Partie III", SEC3[3]); III5 = atoms_sub("Partie III", SEC3[4])
atomico = {k: sorted(a for a in atoms_in(k) if a.split(".")[0] in ("E149", "E150")) for k in ("II.A", "II.B", "II.C", "II.D", "Partie III")}
assert all(atomico.values()), atomico
# définitions verbatim (E026)
plain = html.unescape(re.sub(r"<[^>]+>", "", doc))
for aid in ("E026.1", "E019.1", "E026.3", "E026.4", "E026.5"):
    vb = lat[aid]["verbatim"]
    if aid == "E019.1":
        vb = "VC public = " + vb
    assert vb.replace("(jusqu'à ~15 M€ de tour). ", "(jusqu'à ~15 M€ de tour) [A]. ") in plain, aid
assert "anormalement" not in plain.lower()
assert "Delors" not in plain


def grid_cells(aid, seen=None):
    """Cellules de grille VERIFIED atteintes par un atome (directement ou par ses entrées calc:)."""
    seen = seen or set()
    v = lat[aid]
    out = set()
    c = v.get("cell", "")
    if c.startswith("grille") and v["state"] == "LOCKED":
        cc = c.split(":")[0][6:] or "FR"
        out |= {f"{x}/{cc}" for x in c.split(":")[1].split(",")}
    for i in v.get("inputs", []) or []:
        if i not in seen:
            seen.add(i); out |= grid_cells(i, seen)
    return out


CONV = ["E088.1", "E088.2", "E088.3", "E088.4", "E088.5", "E088.7", "E088.9"]
DIV = ["E089.1", "E089.2", "E089.3", "E089.4", "E089.5", "E089.6", "E089.7", "E089.8", "E089.9", "E089.10"]
conv = {a: sorted(grid_cells(a)) for a in CONV}
div = {a: sorted(grid_cells(a)) for a in DIV}
assert all(len(v) >= 2 for v in conv.values()) and set(CONV) <= III2, conv
assert all(len(v) >= 1 for v in div.values()) and set(DIV) <= III3, div
assert {"E090.1", "E090.2", "E090.4", "E090.5"} <= III4 and {"E091.1", "E091.2", "E091.4", "E091.5"} <= III5
assert {"E013.1", "E013.2", "E009.1", "E009.3", "E010.1", "E010.6", "E010.7", "E011.1", "E011.4", "E011.7", "E012.1", "E030.31", "E056.31"} <= I3
assert {"E078.5", "E077.5"} <= I7 and {"E026.1", "E019.1", "E026.3", "E026.4", "E026.5", "E026.6"} <= I4
UNV = {a: lat[a]["state"] for a in ("E009.5", "E009.6", "E012.3", "E012.4", "E283.1")}
assert set(UNV.values()) == {"UNVERIFIABLE"}

LP = lambda k: f"{f(L[k])} p"
REQ_P6 = {
 "E009": ("VERIFIED", "Partie I §3 reprend la raison d'être FR : pays d'ancrage du producteur (guide, E009.3), deuxième économie de l'UE avec 15,8 % du PIB (Eurostat, E009.1), Bpifrance opérateur de France 2030 et stratégie deep tech de 2,3 Md€ (E047.2, E036.2). Retirés et consignés UNVERIFIABLE : « forte croissance 2020-2025 » (E009.5 ; la phrase du paper indique qu'elle n'est pas établie, série EY 13,5 → 7,4 Md€) et « économie de référence » (E009.6)."),
 "E010": ("VERIFIED", "Partie I §3 reprend la raison d'être DE : première économie de l'UE, 23,8 % du PIB (Eurostat, E010.1) ; modèle fédéral + Länder (garanties contre-garanties par le Bund et le Land, E010.6/E063.12) ; KfW Capital + Zukunftsfonds + HTGF (E010.7) ; VC à 0,24 % du PIB, milieu du classement européen, contre 0,73 % au Royaume-Uni (KfW Research, E010.2, E010.3)."),
 "E011": ("VERIFIED", "Partie I §3 reprend la raison d'être UK : premier marché VC d'Europe (KfW Research, E011.1), seul à dépasser l'Allemagne en volume moyen sur 2020-T3 2025, période post-Brexit (E011.2, E011.8) ; BBB + Future Fund lancé en mai 2020 pendant la pandémie, apport privé au moins égal (E011.3-E011.5) ; articulation distincte du continent = incitation fiscale à l'investisseur (E011.7)."),
 "E012": ("VERIFIED", "Partie I §3 reprend la raison d'être NL : Invest-NL et Dutch Future Fund (E030.31, E056.31), modèle « petit pays agile » cité comme qualification du guide (E012.1). Retirés et consignés UNVERIFIABLE : « taille moyenne » (E012.3) et « écosystème VC densifié » (E012.4)."),
 "E013": ("VERIFIED", "Partie I §3 justifie le choix de 4 pays par les 3 motifs du guide l.22 : densité analytique, charge de collecte, variance de modèles (E013.1, E013.2)."),
 "E026": ("VERIFIED", "Les 5 définitions de la section 1.3 figurent verbatim en Partie I §4 (contrôle par script sur le texte du .docx : E026.1, E019.1, E026.3, E026.4, E026.5) ; seul ajout : le tag [A] après la parenthèse du seuil ~15 M€ (contrôle C9)."),
 "E029": ("VERIFIED", "Partie I §5 présente la grille comme le cœur du mandat T7 (E029.1, guide l.42)."),
 "E071": ("VERIFIED", f"Partie I présente ; longueur rendue (LibreOffice, A4, corps 11 pt) = {LP('I')}, cible 3 p (tolérance retenue ± 0,25 p)."),
 "E072": ("VERIFIED", "Titre « §1. Pourquoi comparer 4 pays sur ce sujet » présent (titre de niveau 2) ; motivation sourcée (E072.1-E072.4, E011.2)."),
 "E073": ("VERIFIED", "Titre « §2. Question de recherche et hypothèse testée » présent ; question = sujet du guide (E072.1), hypothèse H = (C1 ∧ C3) → B1 plus élevé (E073.2)."),
 "E074": ("VERIFIED", "Titre « §3. Choix des 4 pays : variance de modèles recherchée » présent (E013, E009-E012)."),
 "E075": ("VERIFIED", "Titre « §4. Définitions opérationnelles homogènes (section 1.3 du guide) » présent ; 5 définitions verbatim + règle de conversion (E075.1)."),
 "E076": ("VERIFIED", f"Titre « §5. Grille analytique en 3 piliers × 17 variables » présent ; tableau 1 de {len(T1) - 1} variables (pilier, intitulé du guide, ligne), légende annotée (E076.3-E076.5)."),
 "E077": ("VERIFIED", f"Titre « §6. Sources utilisées et classification de leur fiabilité (A/B/C) » présent ; classes A/B/C du guide (E077.1-E077.4) ; registre : {lat['E077.5']['verbatim']} (E077.5)."),
 "E078": ("VERIFIED", "Titre « §7. Limites méthodologiques assumées » présent ; §7 expose la réduction d'horizon à 2020-2025 et sa raison, rapports annuels publiés en avril-mai (H-02, E078.5), et l'usage de 36 URL hors liste du guide (H-22, E077.5)."),
 "E086": ("VERIFIED", f"Partie III présente ; longueur rendue = {LP('III')} (1 page paysage + texte), cible 4 p (tolérance retenue ± 0,25 p)."),
 "E087": ("VERIFIED", f"Tableau synthétique 4 × 17 sur une page paysage unique (page {p3} du rendu, {int(w3)} × {int(h3)} pt ; légende sur la même page) ; contrôle par script : 68 cellules du .docx = feuille synthese = sélection mot pour mot de la feuille grille ({68 - na} cellules renseignées, {na} n/a = n/a de la grille) ; PNG outputs/tableau_synthese_4pays.png."),
 "E088": ("VERIFIED", "Partie III §2 liste 7 dimensions de convergence adossées chacune à ≥ 2 cellules VERIFIED : " + " ; ".join(f"{a} ({len(v)} cellules)" for a, v in conv.items()) + " ; constat complémentaire : B1-B8 en n/a dans les 4 pays (E088.8), Atomico (E149.1, E149.5)."),
 "E089": ("VERIFIED", "Partie III §3 liste les dimensions de divergence adossées à des cellules VERIFIED : " + " ; ".join(f"{a} ({', '.join(v[:4])}{'…' if len(v) > 4 else ''})" for a, v in div.items()) + " ; volumes en moyennes glissantes 3 ans (E284.6)."),
 "E090": ("VERIFIED", "Partie III §4 énonce H (E090.1) et la confronte à la grille : C1 et C3 sourcées dans les 4 pays (pas de variance de la cause), B1 en n/a (E090.2) ; leviers déclarés non homogènes (E090.3-E090.5) ; donnée manquante pour tester (E090.6)."),
 "E091": ("VERIFIED", "Partie III §5 contient l'avertissement explicite « Les corrélations observées ne sont pas des causalités » (E091.1) et deux exemples de coexistence non causale (E091.2, E091.3)."),
 "E193": ("VERIFIED", "Tableau synthétique 4 × 17 généré depuis la grille par notebooks/03_synthese.ipynb (build_synthese.py) : feuille synthese de data/processed/grille_comparative.xlsx + outputs/tableau_synthese_4pays.png."),
 "E194": ("VERIFIED", f"Partie III rédigée (§1-§5) : {LP('III')}."),
 "E195": ("VERIFIED", f"Partie I rédigée (§1-§7) : {LP('I')}."),
 "E196": ("VERIFIED", f"Rapport P6 : Parties I-III = {f(TOT)} pages rendues (I {LP('I')}, II {f(LII)} p, III {LP('III')} ; cible 21 p ± 1) + tableau synthétique (page paysage, PNG, feuille synthese)."),
 "E282": ("VERIFIED", "Partie III §5 présente (cf. guide l.102) : avertissement corrélation ≠ causalité (E091.1-E091.5)."),
 "E283": ("UNVERIFIABLE", "Motif : référence du corpus Delors non fournie par l'utilisateur (H-13) ; le corpus n'est pas cité dans le paper (contrôle : 0 occurrence de « Delors » dans le .docx) ; atome E283.1 UNVERIFIABLE. Déblocage : référence bibliographique fournie par l'utilisateur."),
 "E284": ("VERIFIED", "La seule comparaison inter-pays de B1 en Partie III (§3) utilise des moyennes glissantes 3 ans 2023-2025 calculées par script et inscrites dans la feuille _calc : FR 7 833,3 (E284.1), DE seed 866,0 (E284.2), DE start-up 2 972,3 (E284.3), UK 12 410,0 M€ (E284.4) ; NL sans moyenne (2 années, E284.8) ; aucune comparaison B2."),
 "E285": ("VERIFIED", "Aucun qualificatif « anormalement hauts/bas » dans le paper (contrôle par script) ; faute de série B1 conforme, le paper ne qualifie aucune année (E285.1, Partie I §7)."),
 "E161": ("VERIFIED", "Atomico « State of European Tech » cité dans les 4 sections pays et en Partie III : " + " ; ".join(f"{k} {', '.join(v)}" for k, v in atomico.items()) + "."),
 "E079": ("VERIFIED", f"Partie II = {f(LII)} p rendues au format A4 effectif (II.A {LP('II.A France')}, II.B {LP('II.B Allemagne')}, II.C {LP('II.C Royaume-Uni')}, II.D {LP('II.D Pays-Bas')} ; cible 3,5 p ± 0,25 par pays, 14 p ± 1). Réévaluation P6 : les mesures P4-P5 portaient sur un .docx sans format de page explicite (rendu Letter) ; le format A4 est désormais écrit dans le .docx et la Partie II a été complétée en conséquence."),
}
# Réévaluation des sections pays au format A4 effectif (mesures P4-P5 faites sur un rendu Letter)
for aid, k, figs in (("E184", "II.A France", "1 et 2"), ("E185", "II.B Allemagne", "3 et 4"), ("E189", "II.C Royaume-Uni", "5 et 6"), ("E190", "II.D Pays-Bas", "7 et 8")):
    REQ_P6[aid] = ("VERIFIED", f"Partie {k} rédigée (A-B-C-D) : {LP(k)} rendues au format A4 effectif, cible 3,5 p ± 0,25 (H-09) ; figures {figs}. Réévaluation P6 (format de page A4 désormais écrit dans le .docx).")
if __name__ == "__main__":
    print(L, "II", LII, "total", TOT)
    for k, v in REQ_P6.items():
        print(k, v[0], v[1][:260])
