# -*- coding: utf-8 -*-
"""Transitions d'état de la phase P7. Usage : python3 tools/log_p7.py <racine> claims | es | relog <ids> | requirements
L'Executive Summary (mode es) est consigné après toutes les autres parties (E198)."""
import sys, os, json, datetime
sys.path.insert(0, os.path.dirname(__file__))
from p7_atoms import CALC7, U7, CALC7_ES

ROOT, MODE = sys.argv[1], sys.argv[2]
LOG = os.path.join(ROOT, "execution_log.jsonl")
# horodatage strictement croissant : départ = max(maintenant, dernier horodatage du journal)
_last = max((json.loads(l)["timestamp"] for l in open(LOG, encoding="utf-8") if l.strip()), default="")
_now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
if _last:
    _now = max(_now, datetime.datetime.strptime(_last, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc))
_t = [_now]


def ts():
    _t[0] += datetime.timedelta(seconds=1)
    return _t[0].strftime("%Y-%m-%dT%H:%M:%SZ")


def w(fh, d):
    d.setdefault("phase", "P7")
    d["timestamp"] = ts()
    fh.write(json.dumps(d, ensure_ascii=False) + "\n")


def cycle(fh, aid, ins, formula):
    claim = "Phrase d'analyse : " + formula
    for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
        d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
        if st != "DRAFT":
            d.update(source_url="calc:" + ",".join(ins), formula=formula, inputs=ins)
        if st in ("VERIFIED", "LOCKED"):
            d.update(verbatim=formula, reliability="calc")
        if st == "LOCKED":
            d.update(in_deliverable=True, cell="paper")
        w(fh, d)


def run(rows, ids=None):
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, ins, formula in rows:
            if ids is None or aid in ids:
                assert len(formula.split()) <= 25, aid
                cycle(fh, aid, ins, formula)


if MODE == "claims":
    run(CALC7)
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, claim, motif, need in U7:
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "DRAFT"})
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "UNVERIFIABLE", "motif": motif, "pour_verifier": need, "in_deliverable": False})
elif MODE == "es":
    run(CALC7_ES)
elif MODE == "relog":
    ids = set(sys.argv[3].split(","))
    run(CALC7 + CALC7_ES, ids)
elif MODE == "requirements":
    from req_p7 import REQ_P7
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, (state, test) in REQ_P7.items():
            w(fh, {"atom_id": aid, "kind": "requirement", "state": state, "exit_test": test})
print("journal ->", LOG)
