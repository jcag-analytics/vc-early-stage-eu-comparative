# -*- coding: utf-8 -*-
"""Construit, exclusivement depuis execution_log.jsonl :
  data/processed/grille_comparative.xlsx (grille, B_annuel, _sources, _methodo, _fx, _calc)
  sources/zotero_library.ris
Les métadonnées de registre (titre, éditeur, classe) viennent de tools/p1_atoms.R, tools/p2_atoms.R2 et tools/p3_atoms.R3.
Usage : python3 notebooks/build_grille.py <racine_projet>"""
import sys, os, json, subprocess
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Font, Alignment, PatternFill

ROOT = sys.argv[1]
sys.path.insert(0, os.path.join(ROOT, "tools"))
from p1_atoms import R as R1
from p2_atoms import R2
from p3_atoms import R3, CLASSIF3, FX3
from p4_atoms import R4
from p5_atoms import R5, FX5
from p6_atoms import R6
from p8_atoms import R8
R = {k: dict(v, pays=v.get("pays", "FR")) for k, v in R1.items()}
R.update(R2)
R.update(R3)
R.update(R4)
R.update(R5)
R.update(R6)
R.update(R8)

NAVY = "1F2A44"  # H-10 : code par défaut
ACCESS_DATE = "2026-12-10"
COUNTRIES = ["FR", "DE", "UK", "NL"]
VARS = [("A1", "A", "Fonds souverain tech ou équivalent : nom, année de création, AUM, structure juridique (fonds de fonds, direct, mixte), gouvernance", 46),
        ("A2", "A", "Programme direct de soutien à l'innovation : nom, enveloppe pluriannuelle, cibles (pre-seed / seed / série A), mix subvention/prêt/equity", 47),
        ("A3", "A", "Incitations fiscales R&D/innovation pour startups : nom (CIR/JEI équivalents), montant moyen capté par entreprise, nombre de bénéficiaires", 48),
        ("A4", "A", "Loi-cadre récente de politique d'innovation : nom, année, dispositions clés touchant au financement de l'early stage", 49),
        ("A5", "A", "Autorité de pilotage opérationnel : organisme, tutelle ministérielle, interaction avec les autres piliers", 50),
        ("B1", "B", "Volume total annuel levé en early stage 2020-2026 (M€, par année)", 54),
        ("B2", "B", "Nombre de deals early stage par an 2020-2026", 55),
        ("B3", "B", "Ticket médian par stage (pre-seed, seed, série A) en 2023-2026", 56),
        ("B4", "B", "Breakdown par secteur : fintech, deeptech, climatetech/greentech, healthtech/biotech, SaaS/enterprise software, consumer (% du volume en 2024-2026)", 57),
        ("B5", "B", "Origine des capitaux lead : part européen / US / asiatique / autre (% du volume en 2024-2026)", 58),
        ("B6", "B", "Taux d'abondement de tours (séries A suivies de séries B dans un délai de 24 mois)", 59),
        ("B7", "B", "Nombre d'exits de startups passées par l'early stage 2020-2026 (M&A + IPO)", 60),
        ("B8", "B", "Nombre de nouvelles licornes 2020-2026 (startups ayant atteint valorisation ≥ 1 Md€)", 61),
        ("C1", "C", "LP publics dans fonds privés : lesquels, à quels fonds, à quelle hauteur", 65),
        ("C2", "C", "Dispositifs de co-investissement direct : règles, pari-passu ou subordonné, cibles", 66),
        ("C3", "C", "Dispositifs d'abondement/matching : mécaniques qui démultiplient l'investissement privé", 67),
        ("C4", "C", "Dispositifs de garantie : couverture publique du risque en equity", 68)]
UNV = {  # atomes UNVERIFIABLE -> (pays, variable)
 "E032.1": ("FR", "A1"), "E040.1": ("FR", "A3"), "E060.1": ("FR", "C2"), "E048.4": ("FR", "B1"), "E049.3": ("FR", "B2"),
 "E050.1": ("FR", "B3"), "E051.4": ("FR", "B4"), "E052.1": ("FR", "B5"), "E053.1": ("FR", "B6"), "E054.1": ("FR", "B7"), "E055.1": ("FR", "B8"),
 "E032.12": ("DE", "A1"), "E037.11": ("DE", "A2"), "E060.11": ("DE", "C2"), "E048.14": ("DE", "B1"), "E049.13": ("DE", "B2"),
 "E050.11": ("DE", "B3"), "E051.11": ("DE", "B4"), "E052.11": ("DE", "B5"), "E053.11": ("DE", "B6"), "E054.11": ("DE", "B7"), "E055.12": ("DE", "B8"),
 "E032.21": ("UK", "A1"), "E040.21": ("UK", "A3"), "E060.21": ("UK", "C2"), "E063.21": ("UK", "C4"), "E048.24": ("UK", "B1"), "E049.23": ("UK", "B2"),
 "E050.21": ("UK", "B3"), "E051.21": ("UK", "B4"), "E052.21": ("UK", "B5"), "E053.21": ("UK", "B6"), "E054.21": ("UK", "B7"), "E055.21": ("UK", "B8"),
 "E032.31": ("NL", "A1"), "E040.31": ("NL", "A3"), "E060.31": ("NL", "C2"), "E048.35": ("NL", "B1"), "E049.36": ("NL", "B2"),
 "E050.31": ("NL", "B3"), "E051.32": ("NL", "B4"), "E052.32": ("NL", "B5"), "E053.31": ("NL", "B6"), "E054.32": ("NL", "B7"), "E055.32": ("NL", "B8"),
}
CLASSIF = {  # classement VC public (guide l.31, atome E019.1)
 ("FR", "A1"): "Catégorie VC public : fonds directs publics + fonds de fonds publics (structure mixte).",
 ("FR", "A2"): "Catégorie VC public : fonds directs publics (investissement) + fonds de fonds publics.",
 ("FR", "C1"): "Catégorie VC public : fonds de fonds publics.",
 ("FR", "C2"): "Catégorie VC public : co-investissement public dans tours privés.",
 ("FR", "C3"): "Catégorie VC public : fonds de fonds publics (FNA) + co-investissement public (French Tech Seed).",
 ("DE", "A1"): "Catégorie VC public : fonds de fonds publics (fonds VC européens), plus investissements cités en start-ups et scale-ups.",
 ("DE", "A2"): "Catégorie VC public : modules d'investissement en fonds (HTGF Opportunity, DTCF) — fonds de fonds publics.",
 ("DE", "C1"): "Catégorie VC public : fonds de fonds publics.",
 ("DE", "C2"): "Catégorie VC public : fonds direct public-privé (HTGF) avec co-investisseurs privés.",
 ("DE", "C3"): "Catégorie VC public : fonds de fonds publics à effet de levier ; INVEST = subvention aux business angels (hors 3 catégories).",
 ("DE", "C4"): "Garantie : hors des 3 catégories de VC public du guide.",
 ("UK", "A1"): "Catégorie VC public : fonds de fonds publics (British Patient Capital) + co-investissement public (Future Fund: Breakthrough).",
 ("UK", "A2"): "Catégorie VC public : co-investissement public dans tours privés.",
 ("UK", "C1"): "Catégorie VC public : fonds de fonds publics.",
 ("UK", "C2"): "Catégorie VC public : co-investissement public dans tours privés.",
 ("UK", "C3"): "Catégorie VC public : fonds de fonds publics (Enterprise Capital Funds).",
}
CLASSIF.update(CLASSIF3)

# ---------- journal -> dernier état par atome
latest = {}
for line in open(os.path.join(ROOT, "execution_log.jsonl"), encoding="utf-8"):
    if line.strip():
        e = json.loads(line)
        if e.get("kind") == "claim":
            latest[e["atom_id"]] = e
locked = {k: v for k, v in latest.items() if v["state"] == "LOCKED"}
unver = {k: v for k, v in latest.items() if v["state"] == "UNVERIFIABLE"}

def annot(aid):
    v = locked[aid]
    s = f'src: {v["source_url"]} | extrait: "{v["verbatim"]}" | atome: {aid} | [{v["reliability"]}]'
    if v.get("conform_1_3") is False:
        s += f' | NON CONFORME 1.3 — stades inclus : {v.get("stages_included", "")}'
    if v.get("growth_excluded"):
        s += f' | growth exclu : {v["growth_excluded"]}'
    if v.get("exclu"):
        s += f' | NON RETENUE — motif : {v["exclu"]}'
    if v.get("origin_basis"):
        s += f' | origine mesurée : {v["origin_basis"]} — la variable B5 exige le siège du lead'
    return s


def excluded(a):
    return locked[a].get("conform_1_3") is False or bool(locked[a].get("exclu"))

def cells_of(aid):
    """Normalise la cible en tuples : ('grille', pays, var) | ('annuel', pays, var, année) | ('sources', clé, champ) | ('annexe3',)"""
    c = locked[aid].get("cell", "")
    parts = c.split(":")
    kind = parts[0]
    if kind.startswith("grille"):
        cc = kind[6:] or "FR"
        return [("grille", cc, x) for x in parts[1].split(",")]
    if kind.startswith("annuel"):
        cc = kind[6:] or "FR"
        return [("annuel", cc, parts[1], parts[2])]
    if kind == "methodo":
        return [("methodo", x) for x in parts[1].split(",")]
    return [tuple(parts)]

def place(target):
    return [a for a in sorted(locked) if target in cells_of(a)]

def na(aid):
    u = unver[aid]
    return f'n/a — {u["claim"]} — raison : {u["motif"]} — il faudrait : {u["pour_verifier"]}'

def style_head(ws, ncol):
    for j in range(1, ncol + 1):
        c = ws.cell(1, j)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=NAVY)
        c.alignment = Alignment(wrap_text=True, vertical="top")

def put_comment(cell, lines):
    if lines:
        cell.comment = Comment("\n".join(lines), "T7-executor", width=600, height=300)

wb = Workbook()
# ---------- grille (17 variables × 4 pays)
ws = wb.active
ws.title = "grille"
ws.append(["variable"] + COUNTRIES + ["intitulé (guide)", "pilier"])
filled = {}
for i, (var, pil, label, gl) in enumerate(VARS, 2):
    ws.cell(i, 1, var); ws.cell(i, 6, f"{label} (guide l.{gl})"); ws.cell(i, 7, pil)
    for j, cc in enumerate(COUNTRIES, 2):
        atoms = place(("grille", cc, var))
        if cc == "FR":  # cible P1 historique ('grille:A1,A2,...' sans pays) = France
            atoms = atoms
        unv = [u for u, (c2, v2) in UNV.items() if (c2, v2) == (cc, var) and u in unver]
        if not atoms and not unv:
            continue
        c = ws.cell(i, j)
        conform = [a for a in atoms if not excluded(a) and locked[a]["reliability"] != "guide"]
        conform.sort(key=lambda x: (locked[x]["reliability"] == "calc", x))
        notes = [a for a in atoms if locked[a]["reliability"] == "guide" and a != "E019.1"]
        if conform:
            parts = [f'{locked[a]["claim"]} [{locked[a]["reliability"]}]' for a in conform]
            parts += [f'Repère du guide : {locked[a]["claim"]}' for a in notes]
            parts += [na(u) for u in unv]
            lines = [annot(a) for a in atoms]
            if (cc, var) in CLASSIF:
                parts.append(CLASSIF[(cc, var)])
                if "E019.1" not in atoms:
                    lines.append(annot("E019.1"))
            c.value = "\n".join("• " + p for p in parts)
            filled[(cc, var)] = "sourcée"
        else:
            c.value = "\n".join(na(u) for u in unv) + "".join(f' — note méthodologique (guide) : {locked[a]["claim"]}' for a in notes)
            lines = [annot(a) for a in atoms]
            filled[(cc, var)] = "n/a"
        put_comment(c, lines)
        c.alignment = Alignment(wrap_text=True, vertical="top")
style_head(ws, 7)
for col, wdt in zip("ABCDEFG", (9, 70, 70, 70, 30, 60, 7)):
    ws.column_dimensions[col].width = wdt

# ---------- B_annuel (E014 : 2020-2025, pas de 2026 — H-02 ; E015 : 2019 référence — H-03)
UNV_ANNUAL = {("FR", "B1"): "E048.4", ("FR", "B2"): "E049.3", ("FR", "B7"): "E054.1", ("FR", "B8"): "E055.1",
              ("DE", "B1"): "E048.14", ("DE", "B2"): "E049.13", ("DE", "B7"): "E054.11", ("DE", "B8"): "E055.12",
              ("UK", "B1"): "E048.24", ("UK", "B2"): "E049.23", ("UK", "B7"): "E054.21", ("UK", "B8"): "E055.21",
              ("NL", "B1"): "E048.35", ("NL", "B2"): "E049.36", ("NL", "B7"): "E054.32", ("NL", "B8"): "E055.32"}
wa = wb.create_sheet("B_annuel")
years = ["2019 (réf. pré-crise, H-03)", "2020", "2021", "2022", "2023", "2024", "2025"]
wa.append(["variable", "pays"] + years)
r = 2
for var in ("B1", "B2", "B7", "B8"):
    for cc in COUNTRIES:
        wa.cell(r, 1, var); wa.cell(r, 2, cc)
        if (cc, var) in UNV_ANNUAL and UNV_ANNUAL[(cc, var)] in unver:
            for j, y in enumerate(years, 3):
                yk = y[:4]
                val = ("hors champ : la colonne 2019 ne concerne que B1 et B2 (H-03)"
                       if var not in ("B1", "B2") and yk == "2019" else na(UNV_ANNUAL[(cc, var)]))
                c = wa.cell(r, j, val)
                put_comment(c, [annot(a) for a in place(("annuel", cc, var, yk))])
                c.alignment = Alignment(wrap_text=True, vertical="top")
        r += 1
style_head(wa, 9)
wa.column_dimensions["C"].width = 40

# ---------- _sources (registre §5)
wsrc = wb.create_sheet("_sources")
need = ["url", "titre", "editeur", "type_editeur", "classe", "liste_guide", "atome_type_editeur", "atome_exigence", "date_acces"]
wsrc.append(need + ["langue", "acces", "copie_outil_web_fetch", "pays"])
used = sorted({v["source_url"] for v in locked.values() if v["source_url"].startswith("http")})
for k, rr in R.items():
    if rr["url"] not in used:
        continue
    wsrc.append([rr["url"], rr["titre"], rr["editeur"], rr["type_editeur"], rr["classe"], rr["liste_guide"],
                 rr["atome_type_editeur"], rr["atome_exigence"], rr.get("date_acces", ACCESS_DATE), rr["langue"], rr["acces"], rr["copie"], rr["pays"]])
    row = wsrc.max_row
    put_comment(wsrc.cell(row, 2), [annot(a) for a in place(("sources", k, "titre"))])
    tlines = [annot(a) for a in place(("sources", k, "type"))]
    if rr["liste_guide"] == "non" and annot(rr["atome_type_editeur"]) not in tlines:
        tlines.append(annot(rr["atome_type_editeur"]))
    put_comment(wsrc.cell(row, 4), tlines)
style_head(wsrc, 13)
wsrc.column_dimensions["A"].width = 60; wsrc.column_dimensions["B"].width = 60

# ---------- _methodo (E017-E025, E149, E177, E181, E281, E288)
def fr(x):
    return f"{x:,.1f}".replace(",", " ").replace(".", ",")

conv = {a: locked[a] for a in locked if str(locked[a].get("source_url", "")).startswith("calc:") and ("result_meur" in locked[a] or "result_pct" in locked[a])}
def cv(aid):
    return fr(conv[aid]["result_meur"]) if aid in conv and "result_meur" in conv[aid] else "?"

wm = wb.create_sheet("_methodo")
wm.append(["élément", "contenu", "référence"])
NOCROSS = "aucune valeur early stage par pays dans les parties fetchées des sources transnationales : écart non chiffrable, consigné qualitativement"
rows = [
 (None, "Définition VC early stage (1.3)", "pre-seed + seed + série A (jusqu'à ~15 M€ de tour) ; séries B+ et growth equity exclus", "guide l.30"),
 (None, "Seuil ~15 M€", "appliqué uniquement aux données au niveau du deal (B3, Annexe 4) ; agrégats nationaux = définition de stade de la source, consignée", "H-19"),
 (None, "Horizon", "2020-2025 ; 2026 exclu (rapports annuels 2026 publiés avril-mai 2027) ; 2019 = référence pré-crise pour B1 et B2 (colonne présente dans B_annuel)", "H-02, H-03, E015"),
 (None, "Volume levé (E020)", "montants annoncés publiquement, M€, taux moyen annuel, net des annonces retirées ; aucune valeur B1 conforme 1.3 dans les 4 pays : cellules n/a, valeurs relevées en commentaire et converties en M€ si elles sont en GBP ou USD", "guide l.32, E020, E021"),
 (None, "Deal (E023)", "un deal = un tour ; un abondement en continuation n'est pas un nouveau deal", "guide l.33"),
 (None, "Origine des capitaux (E025, E281)", "siège social de l'investisseur lead, pas la localisation du fonds ; aucune source FR, DE, UK ou NL fetchée ne mesure le siège du lead ; la seule valeur relevée (Techleap, E052.31) mesure la participation domestique : non conforme 1.3, exclue ; les 4 cellules B5 sont n/a", "guide l.34, l.404"),
 (None, "Classement VC public (E019)", "chaque instrument des cellules A1, A2, C1-C4 est rangé dans l'une des 3 catégories du guide (fonds directs publics, fonds de fonds publics, co-investissement public) ; garanties et subventions aux business angels signalées hors catégories", "guide l.31, E019.1"),
 (None, "Devises (E021)", "toute valeur GBP de la grille et la valeur USD d'Atomico sont converties en M€ au taux moyen annuel BCE de l'année de la valeur (Bundesbank, tableau II.3, bloc Annual averages) : M€ = M devise / taux (1 € = x devise) ; page non datée → taux 2025 ; année fiscale UK 2024-25 → taux 2024 ; détail dans _fx et _calc", "E021.1-E021.28, H-21"),
 (None, "FR — EY 2025", "tous stades : VC (< 100 M€) + growth equity (> 100 M€) ; montants publics/retraits non établis → non conforme 1.3", "E048.1, E048.2, E022"),
 (None, "FR — France Invest 2024", "capital-innovation sans ventilation par stade ; déclaratif ; unité = entreprise → non conforme 1.3", "E048.3, E049.2, E020, E023"),
 (None, "DE — retraitement growth (E177)", "les données VC allemandes incluent souvent le growth equity (guide l.156) ; la statistique BVK classe le VC en Seed / Start-up / Later Stage : toute valeur incluant le Later Stage est marquée « growth exclu : non », NON CONFORME 1.3, et exclue de la grille", "E125.1, E126.1, E126.2"),
 (None, "DE — EY Startup-Barometer 2026", "8,4 Md€ en 2025, stades non ventilés → growth exclu : non → non conforme 1.3", "E048.11"),
 (None, "DE — Dealroom (licornes)", "stock de 93 entreprises valorisées 1 Md$+, pas de flux annuel, USD → non conforme (B8 = nouvelles licornes par an)", "E055.11"),
 (None, "UK — note post-Brexit (E177)", "le Royaume-Uni n'est plus dans l'UE depuis janvier 2020 ; les flux de capital européen vers le UK ne sont pas agrégés dans « origine européenne » sans note (guide l.176)", "E138.1-E138.3"),
 (None, "UK — BBB Equity Tracker 2026", f"stades d'entreprise (seed / venture / growth, classification Beauhurst), growth inclus ; 12,3 Md£ = {cv('E021.25')} M€ ; 5,7 Md£ = {cv('E021.26')} M€ → non conforme 1.3", "E048.21, E048.22, E021.25, E021.26"),
 (None, "NL — tutelle datée (H-16)", "2020 : ministère EZK ; 2 juillet 2024 : création du ministère KGG (Klimaat en Groene Groei) ; 2025 : ministère EZ ; 2026 : ministère EZK", "E046.31-E046.34, H-16"),
 (None, "NL — Techleap / Dealroom", "données Dealroom, tous stades ; early stage défini par taille de tour (< 15 M€) ; la baisse de 23 % de 2024 est une variation sans niveau → non conforme 1.3", "E048.31, E048.32, E140.2"),
 (None, "NL — Quarterly Startup Report (KPMG, dSa, Dealroom, NVP…)", "tous investissements startup ; seed = tours de 1 à 4 M€, pre-seed < 1 M€ (définitions de taille) ; trimestres isolés → non conforme 1.3", "E048.33, E049.31-E049.33"),
 (None, "NL — NVP", "Trendrapport Nederland 2007–2025 publié en xlsx/pptx, non lisible par l'outil web fetch ; la NVP indique que ses données diffèrent de celles du Quarterly Startup Report", "E139.1, E288.1"),
 (None, "NL — Groeifaciliteit", "page RVO : fin de la dernière période d'ouverture le 31/12/2024, dispositif fermé aux demandes", "E063.33"),
]
B_SOURCES = [("FR — EY 2025", "levées annoncées"), ("FR — France Invest 2024", "entreprises financées (déclaratif)"),
             ("DE — EY Startup-Barometer", "levées annoncées"), ("DE — BVK 2025", "investissements déclarés par les membres"),
             ("UK — BBB Equity Tracker (Beauhurst)", "deals equity annoncés"), ("NL — Techleap / Dealroom", "tours recensés par Dealroom"),
             ("NL — Quarterly Startup Report", "deals annoncés"), ("NL — NVP", "investissements déclarés par les membres"),
             ("NL — Dealroom (entonnoir)", "entreprises par dernier stade (stock)")]
for src, unit in B_SOURCES:
    rows.append((None, f"Annonces retirées (E022) — {src}", "l'exclusion des annonces retirées n'est pas documentée dans la partie fetchée → valeur non nette — non conforme 1.3", "guide l.32, E022"))
    rows.append((None, f"Définition du deal (E023) — {src}", f"unité de comptage de la source : {unit} ; définition « un deal = un tour » non publiée dans la partie fetchée → non conforme 1.3", "guide l.33, E023"))
    rows.append((None, f"Extensions / continuations (E024) — {src}", "traitement des extensions et continuations non documenté dans la partie fetchée → toute valeur B2 de la source reste non conforme 1.3", "guide l.33, E024"))
X = {
 "B1": {
   "FR": f"national : EY 2025 tous stades (non conforme) ; transnational : Atomico définit l'early stage par taille (< 15 M$) et exclut biotech, dette, subventions ; OCDE : VC mondial -19 % en 2022, -34 % en 2023 ; EIF : la France parmi les 3 pays jugés les plus prometteurs ; écart : {NOCROSS}",
   "DE": f"national : EY 2026 et BVK (growth inclus, non conformes) ; transnational : Atomico (définition par taille, exclusions), OCDE (tendance mondiale), EIF (Allemagne citée en tête) ; écart : {NOCROSS}",
   "UK": f"BBB 12,3 Md£ = {cv('E021.28')} M€ (2025, equity des smaller businesses, tous stades) ; Atomico 14 Md$ = {cv('E021.27')} M€ (2025, tech VC hors biotech, dette, subventions) ; écart de périmètre et de définition, aucune des deux valeurs n'est early stage",
   "NL": f"Techleap/Dealroom 3,1 Md€ (2024) et Quarterly Startup Report 2,5 Md€ (2025), tous stades ; NVP : ses données diffèrent du QSR (périmètre VC seul) ; Atomico (définitions), OCDE (tendance) ; écart : {NOCROSS}"},
 "B2": {cc: f"OCDE : croissance des stades seed et série A sur quinze ans, sans série par pays ; PitchBook [C] : baisse de valeur des tours seed en 2025 ; écart : aucune série annuelle de deals early stage par pays dans les sources transnationales fetchées" for cc in ("FR", "DE", "UK")},
 "B4": {cc: "Atomico : 36 % du VC européen en deep tech (2025) ; PitchBook [C] : 35,5 % de la valeur des deals liée à l'IA ; écart : parts européennes tous stades, aucune part sectorielle early stage par pays" for cc in ("FR", "DE", "UK", "NL")},
 "B5": {cc: "Atomico : aux stades les plus précoces, la majorité du financement vient d'investisseurs locaux ; mesure de provenance des fonds, pas du siège du lead ; écart : aucune donnée par siège du lead" for cc in ("FR", "DE", "UK", "NL")},
}
X["B2"]["NL"] = "KPMG/QSR : 24 tours seed (1-4 M€) et 20 pre-seed au Q4 2025 ; NVP Q2 2025 : 79 → 101 deals ; Dealroom : stock de 1 140 pre-seed, 830 seed, 480 série A ; la NVP précise que les chiffres QSR (dont Dealroom) diffèrent des siens ; écart : trimestres et stock, pas de série annuelle"
for var in ("B1", "B2", "B4", "B5"):
    for cc in ("FR", "DE", "UK", "NL"):
        rows.append((f"X_{cc}_{var}", f"Croisement transnational {var} {cc} (E149)", X[var][cc], "E149"))
rows += [
 ("X_FR_A1", "Croisement OCDE — A1 FR (E181)", "OCDE : portefeuille Bpifrance à 45 % en direct et 55 % en fonds de fonds — concordant avec le classement mixte de la cellule A1 FR", "E181.1"),
 ("X_DE_A1", "Croisement OCDE — A1 DE (E181)", "OCDE : KfW Capital créée en 2018, investissement uniquement via des fonds — concordant avec E031.12 (filiale créée en 2018) et le classement fonds de fonds", "E181.2"),
 ("X_NL_A1", "Croisement OCDE — A1 NL (E181)", "OCDE : Invest-NL institution publique sous le ministère des Finances, soutien VC direct et indirect — concordant avec E034.31 et E033.31", "E181.3, E181.4"),
 ("X_NL_C1", "Croisement EIF — C1 NL (E181)", "EIF : 25 M€ du ministère EZK inclus dans la part d'Invest-NL et cible fonds VC/growth — concordant avec Invest-NL (E047.31) ; écart : Invest-NL annonce une mobilisation totale de 1,5 Md€, l'EIF 300 M€ disponibles", "E181.5, E181.6, E058.32"),
 ("E288", "Croisement Dealroom × NVP (E288)", "valeurs NL issues de Dealroom (E048.31, E049.35) et du QSR (E048.33) ; la NVP indique que ces chiffres diffèrent des siens ; écart chiffré impossible : valeur annuelle NVP publiée seulement dans le Trendrapport xlsx", "E288.1"),
 ("FIG_DE", "Graphiques P4 — KfW Research (fig03, fig04)", "annexe I : colonnes T1-T4 2025 puis 2021-2025 ; phase seed = angels + seed ; phase start-up = séries A et B + early VC ; parts sectorielles = part du nombre de deals ; 2020 absent du tableau de bord", "E185.2, E185.6, E185.7, E185.15"),
 (None, "Graphiques non conformes (D-2026-12-10-GRAPH)", "décision utilisateur du 2026-12-10 : fig01-fig04 tracent les meilleures séries disponibles (EY tous stades ; KfW par phase), titrées « non conforme 1.3 », un pays par figure, sans superposition ; échelle B1 commune 0-20 000 M€, axe 2020-2025 (E291) ; données et atomes dans data/processed/graphs_data.csv", "D-2026-12-10-GRAPH, H-21"),
 (None, "Verdict P3", "aucune valeur B conforme 1.3 pour FR, DE, UK, NL : valeurs relevées conservées en commentaire « NON CONFORME 1.3 » ou « NON RETENUE », exclues de la grille et des comparaisons ; grille 68/68 renseignée ou n/a documenté", "prompt §4"),
]
for key, el, ct, ref in rows:
    wm.append([el, ct, ref])
    if key:
        put_comment(wm.cell(wm.max_row, 2), [annot(a) for a in place(("methodo", key))])
    wm.cell(wm.max_row, 2).alignment = Alignment(wrap_text=True, vertical="top")
style_head(wm, 3)
wm.column_dimensions["A"].width = 40; wm.column_dimensions["B"].width = 120

# ---------- _fx et _calc (E021, H-21)
wf = wb.create_sheet("_fx")
wf.append(["devise", "année", "taux moyen annuel EUR (1 € = x devise)", "source_url", "atome"])
for fid, year, g, u, _v in sorted(FX3 + FX5, key=lambda r: r[1]):
    for cur, rate in (("GBP", g), ("USD", u)):
        wf.append([cur, year, rate, R["BBKFX"]["url"], fid])
        put_comment(wf.cell(wf.max_row, 3), [annot(fid)])
style_head(wf, 5)
wf.column_dimensions["C"].width = 30; wf.column_dimensions["D"].width = 60
wc = wb.create_sheet("_calc")
wc.append(["atom_id", "formula", "inputs", "résultat (M€ ou %)"])
for aid in sorted(conv, key=lambda x: (x.split(".")[0], int(x.split(".")[1]))):
    v = conv[aid]
    wc.append([aid, v["formula"], ", ".join(v["inputs"]), v.get("result_meur", v.get("result_pct"))])
    put_comment(wc.cell(wc.max_row, 2), [annot(aid)])
style_head(wc, 4)
wc.column_dimensions["B"].width = 60
out = os.path.join(ROOT, "data", "processed", "grille_comparative.xlsx")
wb.save(out)

# ---------- bibliographie .ris (E171, E175)
with open(os.path.join(ROOT, "sources", "zotero_library.ris"), "w", encoding="utf-8") as fh:
    for k, rr in R.items():
        if rr["url"] not in used:
            continue
        fh.write(f"TY  - {rr['ris']}\nTI  - {rr['titre']}\nAU  - {rr['editeur']}\nPB  - {rr['editeur']}\n"
                 f"UR  - {rr['url']}\nY2  - 2026/12/10\nLA  - {rr['langue']}\nKW  - {rr['pays']}\n"
                 f"N1  - classe {rr['classe']} ; liste_guide={rr['liste_guide']} ; atome_exigence={rr['atome_exigence']} ; collection sources_T7/{rr['pays']}\nER  - \n\n")

# ---------- Annexe 3 : depuis P8, produite par tools/annexes_p8.py (version complète, reprend E125.1, E126.1-2, E138.1-3)

n = {cc: sum(1 for (c2, _), _s in filled.items() if c2 == cc) for cc in COUNTRIES}
s = {cc: sum(1 for (c2, _), st in filled.items() if c2 == cc and st == "sourcée") for cc in COUNTRIES}
print("OK", out, "| LOCKED", len(locked), "| UNVERIFIABLE", len(unver), "| URL", len(used),
      "| cellules renseignées/n/a", n, "| sourcées", s)
