# -*- coding: utf-8 -*-
"""Ajoute au journal les transitions d'état de la phase P3.
Usage : python3 tools/log_p3.py <racine> claims | requirements"""
import sys, os, json, datetime, re
sys.path.insert(0, os.path.dirname(__file__))
from p2_atoms import R2
from p3_atoms import R3, V3, U3, H3, FX3, FXR, CONV, RELOG, V3_ADD, CONV_ADD

ROOT, MODE = sys.argv[1], sys.argv[2]
LOG = os.path.join(ROOT, "execution_log.jsonl")
R = dict(R2); R.update(R3)
_t = [datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)]


def ts():
    _t[0] += datetime.timedelta(seconds=1)
    return _t[0].strftime("%Y-%m-%dT%H:%M:%SZ")


def w(fh, d):
    d.setdefault("phase", "P3")
    d["timestamp"] = ts()
    fh.write(json.dumps(d, ensure_ascii=False) + "\n")


def cell(target):
    return ":".join(target)


def fr(x):
    return f"{x:,.1f}".replace(",", " ").replace(".", ",")


def conv_rows(lst=None):
    """(id, cible, entrées, formule, extrait, affirmation, résultat)"""
    out = []
    for cid, target, ins, amount, cur, year, label in (CONV if lst is None else lst):
        g, u, fxid = FXR[year]
        rate = g if cur == "GBP" else u
        res = round(amount / rate, 1)
        sym = "M£" if cur == "GBP" else "M$"
        formula = f"M€ = {sym} / taux EUR {year} : {amount} / {rate} = {res}"
        claim = (f"Conversion (H-21) : {label} = {fr(res)} M€ au taux moyen annuel BCE {year} "
                 f"(1 € = {str(rate).replace('.', ',')} {'£' if cur == 'GBP' else '$'}).")
        out.append((cid, target, ins + [fxid], formula, formula, claim, res))
    return out


def claims(extra=False):
    with open(LOG, "a", encoding="utf-8") as fh:
        for h in ([] if extra else H3):
            w(fh, {"kind": "hypothesis", "atom_id": h, "state": "VERIFIED", "source_url": "file:PROMPT_EXECUTABLE_T7_VDEF.md §6"})
        rows = list(V3_ADD) if extra else list(V3)
        for fid, year, g, u, verb in ([] if extra else FX3):
            rows.append((fid, ("fx", year), "BBKFX",
                         f"Taux moyen annuel BCE {year} (Bundesbank, bloc Annual averages) : 1 € = {str(g).replace('.', ',')} £ (8e colonne) et 1 € = {str(u).replace('.', ',')} $ (9e colonne).",
                         verb))
        for row in rows:
            aid, target, key, claim, verb = row[:5]
            xtra = row[5] if len(row) > 5 else {}
            src = R[key]
            assert 1 <= len(verb.split()) <= 25 and not re.search(r"[\"”»]", verb), aid
            for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
                d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
                if st in ("SOURCED", "VERIFIED", "LOCKED"):
                    d["source_url"] = src["url"]
                if st in ("VERIFIED", "LOCKED"):
                    d.update(fetch_status="OK", verbatim=verb, reliability=src["classe"], fetch_tool="web_fetch",
                             fetch_copy=src["copie"], country=src["pays"])
                    d.update(xtra)
                if st == "LOCKED":
                    d.update(in_deliverable=True, cell=cell(target))
                w(fh, d)
        for cid, target, ins, formula, verb, claim, res in conv_rows(CONV_ADD if extra else None):
            for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
                d = {"atom_id": cid, "kind": "claim", "claim": claim, "state": st}
                if st != "DRAFT":
                    d.update(source_url="calc:" + ",".join(ins), formula=formula, inputs=ins)
                if st in ("VERIFIED", "LOCKED"):
                    d.update(verbatim=verb, reliability="calc", result_meur=res)
                    if target[0].startswith("annuel"):
                        d.update(conform_1_3=False, stages_included="conversion d'une valeur non conforme 1.3")
                if st == "LOCKED":
                    d.update(in_deliverable=True, cell=cell(target))
                w(fh, d)
        for aid, claim, motif, need in ([] if extra else U3):
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "DRAFT"})
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "UNVERIFIABLE", "motif": motif,
                   "pour_verifier": need, "in_deliverable": False})


def relog():
    latest = {}
    for line in open(LOG, encoding="utf-8"):
        if line.strip():
            e = json.loads(line)
            if e.get("kind") == "claim":
                latest[e["atom_id"]] = e
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, claim in RELOG:
            old = latest[aid]
            for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
                d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
                if st != "DRAFT":
                    d["source_url"] = old["source_url"]
                if st in ("VERIFIED", "LOCKED"):
                    for k in ("fetch_status", "verbatim", "reliability", "fetch_tool", "fetch_copy", "country"):
                        if k in old:
                            d[k] = old[k]
                if st == "LOCKED":
                    d.update(in_deliverable=True, cell=old["cell"])
                w(fh, d)



def requirements():
    from req_p3 import REQ_P3
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, (state, test) in REQ_P3.items():
            d = {"atom_id": aid, "kind": "requirement", "state": state, "exit_test": test}
            w(fh, d)


if __name__ == "__main__":
    {"claims": claims, "extra": lambda: claims(True), "relog": relog, "requirements": requirements}[MODE]()
    print("journal ->", LOG)
