# -*- coding: utf-8 -*-
"""Construit paper/annexes/Annexe_4_top_deals.xlsx depuis le journal (atomes E101.n LOCKED, E113.n) et les réponses API archivées.
Usage : python3 tools/annexe4_p8.py <racine>"""
import sys, os, json
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Font, Alignment, PatternFill

ROOT = sys.argv[1]
sys.path.insert(0, os.path.join(ROOT, "tools"))
from p8_atoms import deal_atoms, pappers_atoms, CC_NAME

NAVY, GOLD = "1F2A44", "B8912F"
latest = {}
for line in open(os.path.join(ROOT, "execution_log.jsonl"), encoding="utf-8"):
    e = json.loads(line)
    if e.get("kind") == "claim":
        latest[e["atom_id"]] = e


def annot(aid):
    v = latest[aid]
    assert v["state"] == "LOCKED", aid
    return f'src: {v["source_url"]} | extrait: "{v["verbatim"]}" | atome: {aid} | [{v["reliability"]}]'


def comment(cell, text):
    c = Comment(text, "T7")
    c.width, c.height = 420, 160
    cell.comment = c


F = Font(name="Georgia", size=10)
HEAD = ["Pays", "Rang", "Entreprise", "Ville", "Stade", "Date du tour", "Montant (€, taux BCE du jour)", "Montant natif", "Devise",
        "Investisseurs cités", "Source primaire (domaine)", "Fiche du tour (Tech.eu)", "Requête API (source de l'atome)", "Atome",
        "SIREN (FR)", "Fiche Pappers (FR)"]
WID = [12, 6, 26, 14, 10, 12, 16, 14, 8, 44, 22, 34, 34, 10, 12, 34]


def sheet(ws, rows, pap, unv):
    ws.append(HEAD)
    for j, w in enumerate(WID, 1):
        c = ws.cell(1, j)
        c.font = Font(name="Georgia", size=10, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=NAVY)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.column_dimensions[c.column_letter].width = w
    for a in rows:
        r = a["deal"]
        name = r["company"]["name"]
        ws.append([CC_NAME[a["country"]], a["rank"], name, r["company"].get("city") or "", r["stage"], r["date"], r["amountEur"],
                   r["amountNative"], r["currency"], ", ".join(r.get("investors") or []), r["source"]["domain"], r["pageUrl"],
                   a["source_url"], a["atom_id"], "", ""])
        i = ws.max_row
        comment(ws.cell(i, 7), annot(a["atom_id"]))
        ws.cell(i, 7).number_format = '# ##0'
        ws.cell(i, 8).number_format = '# ##0'
        for j in (12, 13):
            ws.cell(i, j).hyperlink = ws.cell(i, j).value
            ws.cell(i, j).font = Font(name="Georgia", size=10, color="3B5BA5", underline="single")
        if a["country"] == "FR" and a["kind"] == "top":
            if name in pap:
                p = pap[name]
                ws.cell(i, 15, p["siren"])
                u = f"https://www.pappers.fr/entreprise/{p['siren']}"
                ws.cell(i, 16, u).hyperlink = u
                ws.cell(i, 16).font = Font(name="Georgia", size=10, color="3B5BA5", underline="single")
                comment(ws.cell(i, 15), annot(p["atom_id"]))
            elif name in unv:
                aid, motif, need = unv[name]
                ws.cell(i, 15, "n/a")
                ws.cell(i, 16, f"UNVERIFIABLE ({aid}) — raison : {motif} — il faudrait : {need}")
        for j in range(1, len(HEAD) + 1):
            if ws.cell(i, j).font.color is None or ws.cell(i, j).font.color.rgb in (None, "FF000000"):
                ws.cell(i, j).font = F
            ws.cell(i, j).alignment = Alignment(wrap_text=j in (10, 16), vertical="top")
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = ws.dimensions


def build():
    D = deal_atoms()
    P, U = pappers_atoms()
    pap = {p["name"]: p for p in P}
    unv = {u[4]: (u[0], u[2], u[3]) for u in U}
    wb = Workbook()
    ws0 = wb.active
    ws0.title = "Lisez-moi"
    notes = [
        ("Annexe 4 — Deals early stage les plus importants par pays, 2024-2025 (contexte)", True),
        ("Périmètre : guide l.114 ; horizon 2024-2025 (H-02) ; seuil ~15 M€ appliqué au niveau du deal (H-19).", False),
        ("Règle de sélection : tours Seed et Series A datés du 2024-01-01 au 2025-12-31, montant en euros ≤ 15 000 000 au taux BCE du jour du tour,"
         " confiance « high » attribuée par la source ; tri par montant décroissant puis date ; 20 premiers tours par pays.", False),
        ("Feuille series_A_signalees : tours étiquetés Series A au-dessus de 15 M€, signalés et exclus du classement (H-19).", False),
        ("Source unique et homogène pour les 4 pays : Tech.eu Funding Explorer (API publique, licence CC BY 4.0), classe [C] (presse spécialisée, guide l.211).", False),
        ("Chaque montant porte en commentaire l'annotation de son atome LOCKED (URL de la requête API, extrait, identifiant). Réponses brutes : data/processed/deals/techeu_api/.", False),
        ("Entreprises françaises : SIREN et fiche Pappers (exigence E113) ; correspondance retenue = nom exact, statut RCS Inscrit, ville ou code NAF cohérents.", False),
        ("Attribution CC BY 4.0 : données « Tech.eu Funding Explorer », https://funding.tech.eu — chaque ligne renvoie à la fiche du tour et à la requête API.", False),
        ("Usage : contexte qualitatif uniquement ; l'Annexe 4 n'alimente aucune cellule de la grille comparative.", False),
    ]
    for t, b in notes:
        ws0.append([t])
        ws0.cell(ws0.max_row, 1).font = Font(name="Georgia", size=12 if b else 10, bold=b, color=NAVY if b else "000000")
        ws0.cell(ws0.max_row, 1).alignment = Alignment(wrap_text=True, vertical="top")
    ws0.column_dimensions["A"].width = 140
    for cc in ("FR", "DE", "UK", "NL"):
        sheet(wb.create_sheet(f"top20_{cc}"), [a for a in D if a["kind"] == "top" and a["country"] == cc], pap, unv)
    sheet(wb.create_sheet("series_A_signalees"), [a for a in D if a["kind"] == "signale"], pap, unv)
    out = os.path.join(ROOT, "paper", "annexes", "Annexe_4_top_deals.xlsx")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wb.save(out)
    print("->", out, len(D), "lignes")


build()
