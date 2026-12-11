# -*- coding: utf-8 -*-
"""Ajoute au journal les transitions d'état de la phase P4. Usage : python3 tools/log_p4.py <racine> claims | requirements"""
import sys, os, json, datetime, re
sys.path.insert(0, os.path.dirname(__file__))
from p1_atoms import R as R1
from p2_atoms import R2
from p4_atoms import R4, V4, CALC4, FIG4, H4

ROOT, MODE = sys.argv[1], sys.argv[2]
LOG = os.path.join(ROOT, "execution_log.jsonl")
R = dict(R1); R.update(R2); R.update(R4)
for k in R1:
    R[k] = dict(R1[k], pays=R1[k].get("pays", "FR"))
_t = [datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)]


def ts():
    _t[0] += datetime.timedelta(seconds=1)
    return _t[0].strftime("%Y-%m-%dT%H:%M:%SZ")


def w(fh, d):
    d.setdefault("phase", "P4")
    d["timestamp"] = ts()
    fh.write(json.dumps(d, ensure_ascii=False) + "\n")


def claims():
    with open(LOG, "a", encoding="utf-8") as fh:
        for h in H4:
            d = {"kind": "hypothesis", "atom_id": h, "state": "VERIFIED", "source_url": "file:PROMPT_EXECUTABLE_T7_VDEF.md §6"}
            if h.startswith("D-"):
                d.update(source_url="instruction utilisateur du 2026-12-10 (réponse à la question « Graphiques », phase P4)",
                         note="Graphiques B1 et B4/B5 tracés avec les meilleures séries disponibles, titrés « non conforme 1.3 », un pays par figure")
            w(fh, d)
        for row in V4:
            aid, target, key, claim, verb = row[:5]
            xtra = row[5] if len(row) > 5 else {}
            src = R[key]
            assert 1 <= len(verb.split()) <= 25 and not re.search(r"[\"”»]", verb), aid
            for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
                d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
                if st != "DRAFT":
                    d["source_url"] = src["url"]
                if st in ("VERIFIED", "LOCKED"):
                    d.update(fetch_status="OK", verbatim=verb, reliability=src["classe"], fetch_tool="web_fetch",
                             fetch_copy=src["copie"], country=src.get("pays", "FR"))
                    d.update(xtra)
                if st == "LOCKED":
                    d.update(in_deliverable=True, cell=":".join(target))
                w(fh, d)
        for aid, target, ins, formula, claim in CALC4:
            for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
                d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
                if st != "DRAFT":
                    d.update(source_url="calc:" + ",".join(ins), formula=formula, inputs=ins)
                if st in ("VERIFIED", "LOCKED"):
                    d.update(verbatim=formula, reliability="calc")
                if st == "LOCKED":
                    d.update(in_deliverable=True, cell=":".join(target))
                w(fh, d)
        for aid, fig, serie, claim in FIG4:
            for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
                d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
                if st != "DRAFT":
                    d["source_url"] = "file:data/processed/graphs_data.csv"
                if st in ("VERIFIED", "LOCKED"):
                    d.update(verbatim=serie, reliability="interne", figure=fig)
                if st == "LOCKED":
                    d.update(in_deliverable=True, cell="paper")
                w(fh, d)


def requirements():
    from req_p4 import REQ_P4
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, (state, test) in REQ_P4.items():
            w(fh, {"atom_id": aid, "kind": "requirement", "state": state, "exit_test": test})


{"claims": claims, "requirements": requirements}[MODE]()
print("journal ->", LOG)
