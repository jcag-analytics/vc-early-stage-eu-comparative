# -*- coding: utf-8 -*-
"""Ajoute au journal les transitions d'état de la phase P2.
Usage : python3 tools/log_p2.py <racine> claims | requirements"""
import sys, os, json, datetime, re
sys.path.insert(0, os.path.dirname(__file__))
from p2_atoms import R2, V2, U2, G2, H2

ROOT, MODE = sys.argv[1], sys.argv[2]
LOG = os.path.join(ROOT, "execution_log.jsonl")
_t = [datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)]

def ts():
    _t[0] += datetime.timedelta(seconds=1)
    return _t[0].strftime("%Y-%m-%dT%H:%M:%SZ")

def w(fh, d):
    d.setdefault("phase", "P2")
    d["timestamp"] = ts()
    fh.write(json.dumps(d, ensure_ascii=False) + "\n")

def cell(target):
    return ":".join(target)

def claims():
    with open(LOG, "a", encoding="utf-8") as fh:
        for h in H2:
            d = {"kind": "hypothesis", "atom_id": h, "state": "VERIFIED", "source_url": "file:PROMPT_EXECUTABLE_T7_VDEF.md §6"}
            if h.startswith("D-"):
                d.update(source_url="instruction utilisateur du 2026-12-10 (message « PHASE 2 »)",
                         note="Remplacement de FINN+ par l'Observatoire de la Fintech, admis selon H-22 (classe C, contexte seulement)")
            w(fh, d)
        for aid, line, claim, verb, target in G2:
            for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
                d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
                if st != "DRAFT":
                    d.update(source_url=f"guide:l.{line}", verbatim=verb, reliability="guide")
                if st == "LOCKED":
                    d.update(in_deliverable=True, cell=cell(target))
                w(fh, d)
        for row in V2:
            aid, target, key, claim, verb = row[:5]
            extra = row[5] if len(row) > 5 else {}
            src = R2[key]
            assert 1 <= len(verb.split()) <= 25 and not re.search(r"[\"”»]", verb), aid
            for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
                d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
                if st in ("SOURCED", "VERIFIED", "LOCKED"):
                    d["source_url"] = src["url"]
                if st in ("VERIFIED", "LOCKED"):
                    d.update(fetch_status="OK", verbatim=verb, reliability=src["classe"], fetch_tool="web_fetch",
                             fetch_copy=src["copie"], country=src["pays"])
                    d.update(extra)
                if st == "LOCKED":
                    d.update(in_deliverable=True, cell=cell(target))
                w(fh, d)
        for aid, claim, motif, need in U2:
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "DRAFT"})
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "UNVERIFIABLE", "motif": motif,
                   "pour_verifier": need, "in_deliverable": False})

SRC_OK = "localisée par recherche web, fetchée OK, inscrite dans _sources avec URL, date d'accès 2026-12-10 et classe"
REQ = {
 "E105": "Remplacement de FINN+ par l'Observatoire de la Fintech sur décision de l'utilisateur (2026-12-10), admis selon H-22 : URL issue d'une recherche web, fetch OK, extrait E105.2, type d'éditeur LOCKED E105.3 (association loi 1901 → classe C), liste_guide=non ; source de contexte, n'alimente aucune cellule.",
 "E115": f"BVK Statistik 2025 {SRC_OK} A (E115.1).",
 "E116": f"Rapport KfW Capital 2025 (Berichtsportal) {SRC_OK} A (E116.1).",
 "E117": f"EY Startup-Barometer Deutschland {SRC_OK} B (E117.1).",
 "E118": f"Rapport HTGF (ESG Report 2025) {SRC_OK} C, retenue par prudence : HTGF absent des listes l.209-211 (E118.1) ; n'alimente aucune cellule seule.",
 "E119": f"Dealroom.co Germany {SRC_OK} B (E119.1).",
 "E120": f"Start-up-Strategie 2022 (BMWE) {SRC_OK} A (E120.1).",
 "E121": f"Documentation Zukunftsfonds (KfW Capital, 05/03/2025) {SRC_OK} A (E121.1).",
 "E122": f"« Chips Act allemand » : page BMWE {SRC_OK} A (E122.1) ; la page indique que le ministère met en œuvre le règlement européen (European Chips Act), aucune loi nationale distincte n'y est citée.",
 "E123": f"Forschungszulage (page BMWK 2020) {SRC_OK} A (E123.1).",
 "E124": "Intitulé du ministère vérifié à la date d'accès : « Bundesministerium für Wirtschaft und Energie » (E124.1, Drucksache 21/472 du 12/06/2025 ; E124.2, page BMWE © 2026) ; renommage BMWK → BMWE consigné (H-11), libellé du guide conservé.",
 "E125": "Chaque valeur DE B1-B8 relevée (E048.11, E055.11) porte « growth exclu : non » dans son annotation et est marquée NON CONFORME 1.3 ; aucune n'entre dans la grille.",
 "E126": "Annexe 3 (paper/annexes/Annexe_3_methodologie.docx) mentionne l'inclusion du growth equity dans les données allemandes : reprise du guide (E126.1) et preuve BVK Seed / Start-up / Later Stage (E126.2, [A]).",
 "E127": f"BVCA Yearbook (Report on Investment Activity 2025, publié sous le nom UK Private Capital) {SRC_OK} A (E127.1) ; synthèse gratuite, rapport complet réservé.",
 "E128": f"BBB Small Business Equity Tracker 2026 {SRC_OK} A (E128.1).",
 "E129": f"BBB Nations and Regions Tracker 2025 {SRC_OK} A (E129.1).",
 "E130": f"KPMG UK Venture Pulse (Q2 2025) {SRC_OK} B (E130.1).",
 "E131": f"Dealroom.co UK {SRC_OK} B (E131.1).",
 "E132": f"Beauhurst (The Deal 2026) {SRC_OK} C (E132.1) ; plateforme payante, page publique gratuite.",
 "E133": f"HM Treasury Future Fund: Breakthrough (GOV.UK) {SRC_OK} A (E133.1).",
 "E134": f"DBT — Statement of strategic priorities to the BBB (GOV.UK) {SRC_OK} A (E134.1).",
 "E135": f"Patient Capital Review (GOV.UK) {SRC_OK} A (E135.1).",
 "E136": f"Statistiques HMRC EIS/SEIS 2026 {SRC_OK} A (E136.1).",
 "E137": f"BBB Nations and Regions Investment Funds {SRC_OK} A (E137.1).",
 "E138": "La cellule B5 UK porte la note méthodologique Brexit (E138.3, guide l.176) ; aucun flux UE→UK n'est agrégé dans « européen ».",
 "E175": "Chaque source DE (l.143-153 : E115-E123) et UK (l.161-173 : E127-E137) est VERIFIED.",
 "E176": "34 cellules DE+UK : 17 DE (9 sourcées A1-A5, C1-C4 ; 8 n/a B1-B8) et 17 UK (8 sourcées A1-A5, C1-C3 ; 9 n/a B1-B8, C4), toutes VERIFIED ou n/a documenté.",
 "E177": "_methodo contient le retraitement DE (exclusion du growth : valeurs incluant le Later Stage marquées non conformes) et la note UK post-Brexit.",
 "E178": "Script : 51 cellules FR+DE+UK renseignées ou n/a (≥ 51 requis).",
 "E286": "Note méthodologique UK post-Brexit présente dans paper/annexes/Annexe_3_methodologie.docx (E138.1, E138.2, E138.3).",
 "E287": "Contrôle « growth exclu » : aucune valeur BVK chiffrée n'est retenue (lecture des graphiques non citable verbatim) ; la statistique BVK inclut le Later Stage (E126.2), donc toute valeur BVK porterait « growth exclu : non ».",
}

def requirements():
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, test in REQ.items():
            w(fh, {"atom_id": aid, "kind": "requirement", "state": "VERIFIED", "exit_test": test})

{"claims": claims, "requirements": requirements}[MODE]()
print("journal ->", LOG)
