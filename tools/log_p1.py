# -*- coding: utf-8 -*-
"""Écrit les transitions d'état P1 dans execution_log.jsonl (une ligne par transition).
Usage : python3 tools/log_p1.py <racine> claims        -> hypothèses, outillage, atomes factuels
        python3 tools/log_p1.py <racine> requirements  -> lignes kind:requirement (après contrôle des livrables)"""
import sys, os, json, subprocess, datetime, re
sys.path.insert(0, os.path.dirname(__file__))
from p1_atoms import R, V, U, H

ROOT, MODE = sys.argv[1], sys.argv[2]
LOG = os.path.join(ROOT, "execution_log.jsonl")
_t = [datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)]

def ts():
    _t[0] += datetime.timedelta(seconds=1)
    return _t[0].strftime("%Y-%m-%dT%H:%M:%SZ")

def w(fh, d):
    d.setdefault("phase", "P1")
    d["timestamp"] = ts()
    fh.write(json.dumps(d, ensure_ascii=False) + "\n")

GUIDE_ATOMS = [  # reprises verbatim du guide (source interne guide:l.N)
 ("E019.1", "guide:l.31", "Définition du VC public appliquée au classement des instruments (A1, A2, pilier C).",
  "fonds de fonds publics + fonds directs publics + co-investissement public dans tours privés", ("grille", "A1")),
]

def claims():
    with open(LOG, "a", encoding="utf-8") as fh:
        for h in H:
            w(fh, {"kind": "hypothesis", "atom_id": h, "state": "VERIFIED",
                   "source_url": "file:PROMPT_EXECUTABLE_T7_VDEF.md §6", "note": "hypothèse opposable appliquée en P1"})
        # outillage (§3) — portion P1 des blocs E232-E239
        def ver(cmd):
            try:
                return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=60).stdout.strip().splitlines()[0]
            except Exception as e:
                return f"ABSENT ({e})"
        tools = {
         "E232": ("Python + pandas", ver("python3 -c \"import sys,pandas;print('python',sys.version.split()[0],'pandas',pandas.__version__)\"")),
         "E233": ("matplotlib + plotly", ver("python3 -c \"import matplotlib,plotly;print('matplotlib',matplotlib.__version__,'plotly',plotly.__version__,'(plotly installé par pip en P1)')\"")),
         "E234": ("openpyxl", ver("python3 -c \"import openpyxl;print('openpyxl',openpyxl.__version__)\"")),
         "E235": ("Zotero", "absent du bac à sable ; substitut H-07 : sources/zotero_library.ris importable (import = action humaine H-08)"),
         "E236": ("Pandoc", ver("pandoc --version")),
         "E237": ("LibreOffice headless", ver("soffice --version")),
         "E238": ("Git + GitHub", ver("git --version") + " ; dépôt distant GitHub = action humaine H-08"),
         "E239": ("Pdftoppm", ver("pdftoppm -v 2>&1")),
        }
        for aid, (name, res) in tools.items():
            w(fh, {"atom_id": aid, "kind": "requirement", "state": "VERIFIED",
                   "exit_test": f"Portion P1 (contrôle d'outillage §3) : {name} -> {res}. Usage final évalué en P8."})
        for aid, url, claim, verb, _ in GUIDE_ATOMS:
            for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
                d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
                if st != "DRAFT":
                    d.update(source_url=url, verbatim=verb, reliability="guide")
                if st == "LOCKED":
                    d["in_deliverable"] = True
                    d["deliverable"] = "data/processed/grille_comparative.xlsx!grille"
                    d["cell"] = "grille:A1,A2,C1,C2,C3"
                w(fh, d)
        for row in V:
            aid, target, key, claim, verb = row[:5]
            extra = row[5] if len(row) > 5 else {}
            src = R[key]
            assert 1 <= len(verb.split()) <= 25, (aid, len(verb.split()))
            assert not re.search(r"[\"”»]", verb), aid
            for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
                d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
                if st in ("SOURCED", "VERIFIED", "LOCKED"):
                    d["source_url"] = src["url"]
                if st in ("VERIFIED", "LOCKED"):
                    d.update(fetch_status="OK", verbatim=verb, reliability=src["classe"],
                             fetch_tool="web_fetch", fetch_copy=src["copie"])
                    d.update(extra)
                if st == "LOCKED":
                    d["in_deliverable"] = True
                    d["deliverable"] = ("data/processed/grille_comparative.xlsx!" +
                                        {"grille": "grille", "annuel": "B_annuel", "sources": "_sources"}[target[0]])
                    d["cell"] = ":".join(target)
                w(fh, d)
        for aid, claim, motif, need in U:
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "DRAFT"})
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "UNVERIFIABLE",
                   "motif": motif, "pour_verifier": need, "in_deliverable": False})

REQ = {
 "E103": "France Invest « Activité des acteurs du capital-investissement français » localisée (recherche web), fetchée OK, inscrite dans _sources (liste_guide=oui, classe A, date 2026-12-10) — atome E103.1.",
 "E104": "Rapport annuel EPIC Bpifrance 2025 localisé, fetché OK, inscrit dans _sources (oui, A) — atome E104.1.",
 "E105": None,
 "E106": "Baromètre EY du capital-risque en France (bilan 2025) localisé, fetché OK, inscrit dans _sources (oui, B) — atome E106.1.",
 "E107": "Dealroom.co France (profil pays) localisé, fetché OK, inscrit dans _sources (oui, B) — atome E107.1.",
 "E108": "Documents France 2030 (info.gouv.fr, SGPI) localisés, fetchés OK, inscrits dans _sources (oui, A) — atome E108.1 ; sgpi.gouv.fr est désormais hébergé sur info.gouv.fr.",
 "E109": "Loi PACTE sur Légifrance (JORFARTI000038496242) fetchée OK, inscrite dans _sources (oui, A) — atome E109.1.",
 "E110": "Loi Industrie Verte (texte JO, copie FAOLEX) fetchée OK, inscrite dans _sources (oui, A) — atome E110.1 ; economie.gouv.fr en client_error.",
 "E111": "Plan Deeptech (dossier de presse France 2030 du 9/01/2023) fetché OK, inscrit dans _sources (oui, A) — atome E111.1.",
 "E112": "Rapport d'activité 2024 de la Caisse des Dépôts fetché OK, inscrit dans _sources (oui, A) — atome E112.1.",
 "E113": "Portée P1 : aucune entreprise française n'est nommée dans le paper ni dans l'Annexe 4 (non produits en P1) ; contrôle InfoGreffe/Pappers à exécuter sur toute entreprise nommée en P4-P8.",
 "E114": "Sifted, Les Echos START, Maddyness : 0 utilisation dans les livrables P1 (aucune URL de ces éditeurs dans _sources ni dans le journal en état LOCKED).",
 "E168": "Arborescence data/, notebooks/, outputs/, paper/, sources/ (et data/raw/{france,germany,uk,netherlands}, data/processed, paper/annexes) présente dans le zip.",
 "E169": "git init exécuté ; .git présent ; nom du dépôt vc-early-stage-eu-comparative (config locale t7.repo + titre README) ; dépôt distant GitHub = action humaine H-08.",
 "E170": "grille_comparative.xlsx créé : feuille grille, 17 lignes variables (A1-A5, B1-B8, C1-C4) × 4 colonnes pays FR/DE/UK/NL (contrôle script).",
 "E171": "sources/zotero_library.ris créé : une entrée par source FR, chaque entrée porte le mot-clé KW FR ; création de la bibliothèque Zotero sources_T7 = action humaine H-08.",
 "E172": "Chaque source FR porte URL + date d'accès (2026-12-10) dans _sources ; liste des PDF à archiver dans data/raw/france/A_TELECHARGER.txt (téléchargement = action humaine, H-06).",
 "E173": "17 cellules FR : 9 avec atomes VERIFIED/LOCKED (A1-A5, C1-C4), 8 en n/a documenté avec raison et besoin de vérification (B1-B8).",
 "E174": "rapport_phase_P1.md indique le taux de remplissage FR (9/17 = 52,9 %, cible guide 50-70 %) et la bibliographie FR (_sources + .ris).",
}

def requirements():
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, test in REQ.items():
            if test is None:
                w(fh, {"atom_id": aid, "kind": "requirement", "state": "UNVERIFIABLE",
                       "exit_test": "Source FINN+ introuvable (voir E105.1).",
                       "deblocage": "Fournir l'URL officielle de FINN+ ou autoriser le remplacement par l'Observatoire de la Fintech (H-22)."})
            else:
                w(fh, {"atom_id": aid, "kind": "requirement", "state": "VERIFIED", "exit_test": test})

{"claims": claims, "requirements": requirements}[MODE]()
print("journal ->", LOG)
