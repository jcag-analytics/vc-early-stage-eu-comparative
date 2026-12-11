# -*- coding: utf-8 -*-
"""Écrit data/processed/graphs_data.csv (fig01-fig08) : chaque valeur renvoie à un atome LOCKED (atom_id, source_url, verbatim)
lu dans execution_log.jsonl ; les lignes « legende » portent l'atome de légende (source file:). Usage : python3 tools/graphs_data.py <racine>"""
import sys, os, json, csv
ROOT = sys.argv[1]
lat = {}
for l in open(os.path.join(ROOT, "execution_log.jsonl"), encoding="utf-8"):
    if l.strip():
        e = json.loads(l)
        if e.get("kind") == "claim":
            lat[e["atom_id"]] = e
ST = "non conforme 1.3 (D-2026-12-10-GRAPH)"
ROWS = [  # figure, série, année, valeur, unité, atome
 ("fig01", "FR montants levés tous stades (EY)", "2020", "", "M€", None),
 ("fig01", "FR montants levés tous stades (EY)", "2021", "", "M€", None),
 ("fig01", "FR montants levés tous stades (EY)", "2022", 13500, "M€", "E184.1"),
 ("fig01", "FR montants levés tous stades (EY)", "2023", 8300, "M€", "E184.2"),
 ("fig01", "FR montants levés tous stades (EY)", "2024", 7800, "M€", "E184.3"),
 ("fig01", "FR montants levés tous stades (EY)", "2025", 7400, "M€", "E048.1"),
 ("fig02", "Logiciels", "2024", 3000, "M€", "E184.5"), ("fig02", "Logiciels", "2025", 3300, "M€", "E051.1"),
 ("fig02", "Greentech", "2024", 1900, "M€", "E184.6"), ("fig02", "Greentech", "2025", 1000, "M€", "E184.4"),
 ("fig02", "Life sciences", "2024", 811, "M€", "E184.8"), ("fig02", "Life sciences", "2025", 970, "M€", "E051.2"),
 ("fig02", "Fintech", "2024", 840, "M€", "E184.7"), ("fig02", "Fintech", "2025", 543, "M€", "E051.3"),
]
for ph, aid, vals in (("Seed (angels + seed)", "E185.3", [985, 1158, 847, 907, 844]),
                      ("Start-up (séries A et B, early VC)", "E185.4", [6544, 4206, 2967, 3139, 2811]),
                      ("Scale-up (séries C+, growth, late VC)", "E185.5", [11240, 5286, 3241, 3431, 3538])):
    ROWS.append(("fig03", ph, "2020", "", "M€", None))
    for y, v in zip(range(2021, 2026), vals):
        ROWS.append(("fig03", ph, str(y), v, "M€", aid))
for sec, aid, v24, v25 in (("Santé", "E185.10", 15, 18), ("Logiciels d'entreprise", "E185.13", 10, 13), ("Énergie", "E185.11", 11, 10),
                           ("Fintech", "E185.12", 10, 10), ("Transport", "E185.14", 7, 7)):
    ROWS.append(("fig04", sec, "2024", v24, "% des deals", aid))
    ROWS.append(("fig04", sec, "2025", v25, "% des deals", aid))
# P5 — Royaume-Uni (conversions BCE, H-21) et Pays-Bas
ROWS.append(("fig05", "UK equity levée tous stades (BBB, M€)", "2020", "", "M€", None))
for y, aid in (("2021", "E021.32"), ("2022", "E021.33"), ("2023", "E021.34"), ("2024", "E021.35"), ("2025", "E021.25")):
    ROWS.append(("fig05", "UK equity levée tous stades (BBB, M€)", y, lat[aid]["result_meur"], "M€", aid))
ROWS += [("fig06", "Part des montants investis", "2025", 44, "%", "E189.6"), ("fig06", "Part des deals", "2025", 26, "%", "E189.6")]
for y in ("2020", "2021", "2022", "2023"):
    ROWS.append(("fig07", "NL VC tous stades (Techleap/Dealroom)", y, "", "M€", None))
ROWS += [("fig07", "NL VC tous stades (Techleap/Dealroom)", "2024", 3100, "M€", "E048.31"),
         ("fig07", "NL VC tous stades (Techleap/Dealroom)", "2025", 2640, "M€", "E190.1")]
ROWS += [("fig08", "Investisseurs européens", "2023", 25, "%", "E190.2"), ("fig08", "Investisseurs européens", "2024", 68, "%", "E190.2"),
         ("fig08", "Investisseurs néerlandais", "2023", 61, "%", "E190.3"), ("fig08", "Investisseurs néerlandais", "2024", 15, "%", "E190.3")]
LEG = {"fig01": "E186.1", "fig02": "E186.2", "fig03": "E186.3", "fig04": "E186.4",
       "fig05": "E191.1", "fig06": "E191.2", "fig07": "E191.3", "fig08": "E191.4"}
out = os.path.join(ROOT, "data", "processed", "graphs_data.csv")
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["figure", "serie", "annee", "valeur", "unite", "statut", "atom_id", "source_url", "verbatim"])
    for f, a in LEG.items():
        e = lat[a]
        w.writerow([f, "legende", "", "", "", ST, a, e["source_url"], e["verbatim"]])
    for f, s, y, v, u, a in ROWS:
        if a is None:
            w.writerow([f, s, y, "", u, "n.d. (aucune valeur publiée dans les sources fetchées)", "", "", ""])
        else:
            e = lat[a]
            assert e["state"] == "LOCKED", a
            w.writerow([f, s, y, v, u, ST, a, e["source_url"], e["verbatim"]])
print("OK", out, len(ROWS) + len(LEG), "lignes")
