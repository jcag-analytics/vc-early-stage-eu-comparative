# -*- coding: utf-8 -*-
"""Transitions d'état de la phase P8. Usage : python3 tools/log_p8.py <racine> annex4 | calc | relog <ids> | requirements"""
import sys, os, json, datetime
sys.path.insert(0, os.path.dirname(__file__))

ROOT, MODE = sys.argv[1], sys.argv[2]
LOG = os.path.join(ROOT, "execution_log.jsonl")
_last = max((json.loads(l)["timestamp"] for l in open(LOG, encoding="utf-8") if l.strip()), default="")
_now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
if _last:
    _now = max(_now, datetime.datetime.strptime(_last, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc))
_t = [_now]


def ts():
    _t[0] += datetime.timedelta(seconds=1)
    return _t[0].strftime("%Y-%m-%dT%H:%M:%SZ")


def w(fh, d):
    d.setdefault("phase", "P8")
    d["timestamp"] = ts()
    fh.write(json.dumps(d, ensure_ascii=False) + "\n")


def fetched(fh, aid, claim, url, verb, rel, cc, cell, tool):
    assert len(verb.split()) <= 25 and not any(q in verb for q in '"”»'), aid
    base = {"atom_id": aid, "kind": "claim", "claim": claim}
    w(fh, dict(base, state="DRAFT"))
    w(fh, dict(base, state="SOURCED", source_url=url))
    v = dict(base, state="VERIFIED", source_url=url, fetch_status="OK", verbatim=verb, reliability=rel, fetch_tool=tool,
             fetch_copy="fetch direct 2026-12-11", country=cc)
    w(fh, v)
    w(fh, dict(v, state="LOCKED", in_deliverable=True, cell=cell))


def calc(fh, aid, ins, formula, cell="paper"):
    assert len(formula.split()) <= 25, aid
    claim = "Phrase d'analyse : " + formula
    for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
        d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
        if st != "DRAFT":
            d.update(source_url="calc:" + ",".join(ins), formula=formula, inputs=ins)
        if st in ("VERIFIED", "LOCKED"):
            d.update(verbatim=formula, reliability="calc")
        if st == "LOCKED":
            d.update(in_deliverable=True, cell=cell)
        w(fh, d)


if MODE == "annex4":
    from p8_atoms import TYPE8, deal_atoms, pappers_atoms
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, claim, url, verb, rel in TYPE8:
            fetched(fh, aid, claim, url, verb, rel, "EU", "sources:TECHEUDOC:type", "firecrawl_scrape")
        for a in deal_atoms():
            fetched(fh, a["atom_id"], a["claim"], a["source_url"], a["verbatim"], a["reliability"], a["country"], a["cell"], "curl")
        rows, unv = pappers_atoms()
        for a in rows:
            fetched(fh, a["atom_id"], a["claim"], a["source_url"], a["verbatim"], a["reliability"], "FR", a["cell"], "curl")
        for aid, claim, motif, need, _ in unv:
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "DRAFT"})
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "UNVERIFIABLE", "motif": motif, "pour_verifier": need,
                   "in_deliverable": False})
elif MODE in ("calc", "relog"):
    from p8_atoms_txt import CALC8, FETCH8
    ids = set(sys.argv[3].split(",")) if MODE == "relog" else None
    with open(LOG, "a", encoding="utf-8") as fh:
        for row in FETCH8:
            if ids is None or row[0] in ids:
                fetched(fh, *row)
        for aid, ins, formula, cell in CALC8:
            if ids is None or aid in ids:
                calc(fh, aid, ins, formula, cell)
elif MODE in ("registry", "es"):
    # E077.5 (registre) et E067.1 (Executive Summary, consigné en dernier — E198) recalculés depuis la feuille _sources
    from openpyxl import load_workbook
    import collections
    ws = load_workbook(os.path.join(ROOT, "data/processed/grille_comparative.xlsx"))["_sources"]
    hdr = [c.value for c in ws[1]]
    rows = [dict(zip(hdr, [c.value for c in r])) for r in ws.iter_rows(min_row=2) if r[0].value]
    n, cls, hors = len(rows), collections.Counter(r["classe"] for r in rows), sum(r["liste_guide"] == "non" for r in rows)
    with open(LOG, "a", encoding="utf-8") as fh:
        if MODE == "registry":
            verb = f"_sources : {n} URL ; classe A = {cls['A']} ; B = {cls['B']} ; C = {cls['C']} ; liste_guide = non : {hors}"
            claim = (f"Registre des sources (paper et annexes) : {n} URL, dont {cls['A']} de classe A, {cls['B']} de classe B et "
                     f"{cls['C']} de classe C ; {hors} hors liste du guide.")
            base = {"atom_id": "E077.5", "kind": "claim", "claim": claim}
            src = "file:data/processed/grille_comparative.xlsx"
            w(fh, dict(base, state="DRAFT"))
            w(fh, dict(base, state="SOURCED", source_url=src))
            w(fh, dict(base, state="VERIFIED", source_url=src, verbatim=verb, reliability="interne"))
            w(fh, dict(base, state="LOCKED", source_url=src, verbatim=verb, reliability="interne", in_deliverable=True, cell="paper"))
        else:
            # E198 : tous les atomes de l'Executive Summary sont reconsignés après E077.5 (seul atome du paper modifié en P8)
            from p7_atoms import CALC7_ES
            for aid, ins, formula in CALC7_ES:
                if aid == "E067.1":
                    formula = f"méthode : {n} URL classées A/B/C (E077.5) ; hypothèse non testable sur la grille (E090.2)"
                calc(fh, aid, ins, formula)
elif MODE == "requirements":
    from req_p8 import REQ_P8
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, (state, test) in REQ_P8.items():
            w(fh, {"atom_id": aid, "kind": "requirement", "state": state, "exit_test": test})
print("journal ->", LOG)
