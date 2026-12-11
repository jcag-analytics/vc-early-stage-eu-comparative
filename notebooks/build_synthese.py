# -*- coding: utf-8 -*-
"""Tableau synthétique 4 pays × 17 variables (Partie III §1, E087, E193).
Lit la feuille « grille » de data/processed/grille_comparative.xlsx, retient pour chaque cellule un ou deux éléments
mot pour mot (sélection ci-dessous, par début de puce), écrit la feuille « synthese » dans le même classeur et
produit outputs/tableau_synthese_4pays.png. Une cellule n/a de la grille reste « n/a ».
Usage : python3 notebooks/build_synthese.py <racine>"""
import sys, os, textwrap
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = sys.argv[1] if len(sys.argv) > 1 else ".."
XLSX = os.path.join(ROOT, "data", "processed", "grille_comparative.xlsx")
PNG = os.path.join(ROOT, "outputs", "tableau_synthese_4pays.png")
CC = ["FR", "DE", "UK", "NL"]
NAMES = {"FR": "France", "DE": "Allemagne", "UK": "Royaume-Uni", "NL": "Pays-Bas"}
LABELS = {  # intitulés des variables, guide l.46-68
 "A1": "Fonds souverain tech ou équivalent", "A2": "Programme direct de soutien à l'innovation",
 "A3": "Incitations fiscales R&D/innovation pour startups", "A4": "Loi-cadre récente de politique d'innovation",
 "A5": "Autorité de pilotage opérationnel", "B1": "Volume total annuel levé en early stage", "B2": "Nombre de deals early stage par an",
 "B3": "Ticket médian par stage", "B4": "Breakdown par secteur", "B5": "Origine des capitaux lead", "B6": "Taux d'abondement de tours",
 "B7": "Nombre d'exits de startups passées par l'early stage", "B8": "Nombre de nouvelles licornes",
 "C1": "LP publics dans fonds privés", "C2": "Dispositifs de co-investissement direct", "C3": "Dispositifs d'abondement/matching",
 "C4": "Dispositifs de garantie"}
VARS = list(LABELS)
# Sélection : début des puces de la cellule de grille retenues (dans l'ordre d'affichage)
SELECT = {
 ("A1", "FR"): ["Bpifrance se présente comme le fonds souverain", "Bpifrance investit en direct"],
 ("A1", "DE"): ["Équivalent fonds souverain tech : KfW Capital", "Gouvernance : KfW Capital agit sur mandat"],
 ("A1", "UK"): ["Équivalent fonds souverain : la British Business Bank", "Création : novembre 2014"],
 ("A1", "NL"): ["Équivalent fonds souverain : Invest-NL", "Création juridique de la société Invest-NL"],
 ("A2", "FR"): ["Le plan deeptech a été confié", "La stratégie France 2030"],
 ("A2", "DE"): ["Plus de 13 Md€ sont disponibles"],
 ("A2", "UK"): ["Programme : Future Fund: Breakthrough, 425 M£"],
 ("A2", "NL"): ["Programme : Seed Capital-regeling", "Programme : Deep Tech Fund"],
 ("A3", "FR"): ["En 2023, 23 526 entreprises bénéficient du CIR"],
 ("A3", "DE"): ["Forschungszulage : loi", "Montant moyen de la Forschungszulage"],
 ("A3", "UK"): ["Incitations fiscales : Enterprise Investment Scheme"],
 ("A3", "NL"): ["Incitation R&D : WBSO", "WBSO 2025 : 18 932 entreprises"],
 ("A4", "FR"): ["Loi-cadre retenue : loi n° 2019-486", "La loi PACTE ouvre le PEA-PME"],
 ("A4", "DE"): ["Loi-cadre : Zukunftsfinanzierungsgesetz", "Année : 2023"],
 ("A4", "UK"): ["Cadre de politique : Patient Capital Review", "Réponse gouvernementale : Autumn Budget 2017"],
 ("A4", "NL"): ["Loi-cadre : loi d'habilitation", "Entrée en vigueur de la Machtigingswet"],
 ("A5", "FR"): ["Organisme de pilotage : le Secrétariat", "Bpifrance figure parmi les opérateurs"],
 ("A5", "DE"): ["Pilotage opérationnel : KfW Capital coordonne", "Tutelle (Fördergeber)"],
 ("A5", "UK"): ["Organisme de pilotage : British Business Bank", "Tutelle : Department for Business and Trade"],
 ("A5", "NL"): ["Organisme opérationnel : RVO", "Tutelle 2026"],
 ("C1", "FR"): ["Fin 2025, les actifs sous gestion", "La 3e génération du FNA"],
 ("C1", "DE"): ["LP public : KfW Capital est investi dans 153 fonds", "Hauteur : au maximum 19,99 %"],
 ("C1", "UK"): ["LP public : British Patient Capital"],
 ("C1", "NL"): ["LP publics : Invest-NL et l'EIF", "Hauteur : Invest-NL participe"],
 ("C2", "FR"): ["Règle French Tech Seed", "Montants French Tech Seed"],
 ("C2", "DE"): ["Le HTGF investit en seed", "Jusqu'à 4 M€"],
 ("C2", "UK"): ["Mix : co-investissement en fonds propres", "Règle : la candidature doit être menée"],
 ("C2", "NL"): ["Règle : le DTF fonctionne", "Effet : co-investissements"],
 ("C3", "FR"): ["Le taux d'emprise moyen du FNA", "French Tech Seed exige"],
 ("C3", "DE"): ["Effet de levier : les fonds VC investissent près de 4,8 fois"],
 ("C3", "UK"): ["ECF : jusqu'aux deux tiers", "Le solde provient"],
 ("C3", "NL"): ["Matching : au moins 3 actionnaires", "Prêt public maximal par fonds"],
 ("C4", "FR"): ["Garantie de fonds propres Relance", "Quotité garantie : 50 %"],
 ("C4", "DE"): ["Les Bürgschaftsbanken garantissent", "Ces garanties sont contre-garanties"],
 ("C4", "NL"): ["Garantie : la Groeifaciliteit", "Fin de la dernière période"],
}


def bullets(cell):
    return [b[2:] if b.startswith("• ") else b for b in str(cell).split("\n") if b.strip()]


def synth(gval, picks):
    """Valeur de synthèse d'une cellule : « n/a » si la cellule de grille est n/a, sinon les puces retenues, mot pour mot."""
    if str(gval).startswith("n/a"):
        return "n/a"
    bl = bullets(gval)
    out = []
    for p in picks:
        hit = [b for b in bl if b.startswith(p)]
        assert len(hit) == 1, (p, hit)
        out.append(hit[0])
    return "\n".join(out)


def build():
    wb = load_workbook(XLSX)
    g = wb["grille"]
    rows = {str(g.cell(i, 1).value).strip(): i for i in range(2, g.max_row + 1)}
    cols = {str(g.cell(1, j).value).strip(): j for j in range(2, 6)}
    table = {}
    for v in VARS:
        for cc in CC:
            gval = g.cell(rows[v], cols[cc]).value
            na = str(gval).startswith("n/a")
            assert na == ((v, cc) not in SELECT), (v, cc)
            table[(v, cc)] = synth(gval, SELECT.get((v, cc), []))
    if "synthese" in wb.sheetnames:
        del wb["synthese"]
    ws = wb.create_sheet("synthese", 1)
    ws.append(["variable", "intitulé (guide)"] + CC)
    for v in VARS:
        ws.append([v, LABELS[v]] + [table[(v, cc)] for cc in CC])
    head = PatternFill("solid", fgColor="1F2A44")
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = head
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["B"].width = 32
    for col in "CDEF":
        ws.column_dimensions[col].width = 55
    wb.save(XLSX)
    return table


def png(table):
    W, H = 11.69, 8.27
    fig = plt.figure(figsize=(W, H), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")
    x0, top = 0.35, 0.5
    widths = [2.0] + [(W - 0.7 - 2.0) / 4] * 4
    fs, lh = 5.2, 0.104
    ax.text(x0, 0.32, "Tableau synthétique 4 pays × 17 variables (extrait mot pour mot de la grille ; n/a = cellule n/a documentée)",
            fontsize=9, fontweight="bold", color="#1F2A44", va="center")
    wraps = [max(10, int(w * 21)) for w in widths]
    lines = [[["Variable"]] + [[NAMES[cc]] for cc in CC]]
    for v in VARS:
        r = [textwrap.wrap(f"{v}. {LABELS[v]}", wraps[0])]
        for k, cc in enumerate(CC, 1):
            cell = []
            for b in table[(v, cc)].split("\n"):
                cell += textwrap.wrap(b, wraps[k])
            r.append(cell)
        lines.append(r)
    y = top
    for i, r in enumerate(lines):
        h = max(len(c) for c in r) * lh + 0.08
        x = x0
        for k, c in enumerate(r):
            fill = "#1F2A44" if i == 0 else ("#EEF1F7" if VARS[i - 1][0] == "B" else "white")
            ax.add_patch(Rectangle((x, y), widths[k], h, facecolor=fill, edgecolor="#9AA3B5", linewidth=0.4))
            ax.text(x + 0.04, y + 0.04, "\n".join(c), fontsize=fs + (1 if i == 0 else 0), va="top", ha="left",
                    color="white" if i == 0 else "#1F2A44", fontweight="bold" if (i == 0 or k == 0) else "normal", linespacing=1.15)
            x += widths[k]
        y += h
    assert y < H - 0.2, y
    ax.text(x0, y + 0.18, "Source : data/processed/grille_comparative.xlsx, feuilles grille et synthese ; [A]/[B]/[C] = classe de la source (guide l.209-213).",
            fontsize=6, color="#4A5468", va="top")
    os.makedirs(os.path.dirname(PNG), exist_ok=True)
    fig.savefig(PNG, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    t = build()
    png(t)
    print("OK synthese", len(t), "cellules ;", sum(1 for x in t.values() if x == "n/a"), "n/a ->", PNG)
