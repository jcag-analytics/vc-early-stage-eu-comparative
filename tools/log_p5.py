# -*- coding: utf-8 -*-
"""Ajoute au journal les transitions d'état de la phase P5. Usage : python3 tools/log_p5.py <racine> claims | requirements"""
import sys, os, json, datetime, re
sys.path.insert(0, os.path.dirname(__file__))
from p1_atoms import R as R1
from p2_atoms import R2
from p3_atoms import R3, FX3
from p4_atoms import R4
from p5_atoms import R5, V5, FX5, CONV5, PCT5, CALC5, FIG5

ROOT, MODE = sys.argv[1], sys.argv[2]
LOG = os.path.join(ROOT, "execution_log.jsonl")
R = {k: dict(v, pays=v.get("pays", "FR")) for k, v in R1.items()}
for d in (R2, R3, R4, R5):
    R.update(d)
FXR = {y: (g, i) for i, y, g, u, _ in FX3 + FX5}
_t = [datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)]


def ts():
    _t[0] += datetime.timedelta(seconds=1)
    return _t[0].strftime("%Y-%m-%dT%H:%M:%SZ")


def w(fh, d):
    d.setdefault("phase", "P5")
    d["timestamp"] = ts()
    fh.write(json.dumps(d, ensure_ascii=False) + "\n")


def fr(x):
    return f"{x:,.1f}".replace(",", " ").replace(".", ",")


def cycle(fh, aid, claim, src_url, verified, cell, extra=None):
    for st in ("DRAFT", "SOURCED", "VERIFIED", "LOCKED"):
        d = {"atom_id": aid, "kind": "claim", "claim": claim, "state": st}
        if st != "DRAFT":
            d["source_url"] = src_url
            d.update({k: v for k, v in (extra or {}).items() if k in ("formula", "inputs")})
        if st in ("VERIFIED", "LOCKED"):
            d.update(verified)
            d.update({k: v for k, v in (extra or {}).items() if k not in ("formula", "inputs")})
        if st == "LOCKED":
            d.update(in_deliverable=True, cell=cell)
        w(fh, d)


def claims():
    with open(LOG, "a", encoding="utf-8") as fh:
        rows = list(V5) + [(i, ("fx", y), "BBKFX",
                            f"Taux moyen annuel BCE {y} (Bundesbank, bloc Annual averages) : 1 € = {str(g).replace('.', ',')} £ (8e colonne) et 1 € = {str(u).replace('.', ',')} $ (9e colonne).",
                            v) for i, y, g, u, v in FX5]
        for row in rows:
            aid, target, key, claim, verb = row[:5]
            xtra = row[5] if len(row) > 5 else {}
            src = R[key]
            assert 1 <= len(verb.split()) <= 25 and not re.search(r"[\"”»]", verb), aid
            cycle(fh, aid, claim, src["url"], dict(fetch_status="OK", verbatim=verb, reliability=src["classe"], fetch_tool="web_fetch",
                                                    fetch_copy=src["copie"], country=src.get("pays", "FR")), ":".join(target), xtra)
        for cid, target, ins, amount, year, label in CONV5:
            rate, fxid = FXR[year]
            res = round(amount / rate, 1)
            formula = f"M€ = M£ / taux EUR {year} : {amount} / {rate} = {res}"
            claim = f"Conversion (H-21) : {label} = {fr(res)} M€ au taux moyen annuel BCE {year} (1 € = {str(rate).replace('.', ',')} £)."
            extra = dict(formula=formula, inputs=ins + [fxid], result_meur=res)
            if target[0].startswith(("annuel", "grilleUK")) and target[1] != "A1":
                extra.update(conform_1_3=False, stages_included="conversion d'une valeur non conforme 1.3")
            cycle(fh, cid, claim, "calc:" + ",".join(ins + [fxid]), dict(verbatim=formula, reliability="calc"), ":".join(target), extra)
        for cid, target, ins, num, den, claim in PCT5:
            res = round(100 * num / den, 1)
            formula = f"part % = {num} / {den} × 100 = {res}"
            cycle(fh, cid, claim, "calc:" + ",".join(ins), dict(verbatim=formula, reliability="calc"), ":".join(target),
                  dict(formula=formula, inputs=ins, result_pct=res, conform_1_3=False, stages_included="part calculée sur des valeurs non conformes 1.3"))
        for aid, target, ins, formula, claim in CALC5:
            cycle(fh, aid, claim, "calc:" + ",".join(ins), dict(verbatim=formula, reliability="calc"), ":".join(target),
                  dict(formula=formula, inputs=ins))
        for aid, fig, serie, claim in FIG5:
            cycle(fh, aid, claim, "file:data/processed/graphs_data.csv", dict(verbatim=serie, reliability="interne", figure=fig), "paper")


def requirements():
    from req_p5 import REQ_P5
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, (state, test) in REQ_P5.items():
            w(fh, {"atom_id": aid, "kind": "requirement", "state": state, "exit_test": test})


{"claims": claims, "requirements": requirements}[MODE]()
print("journal ->", LOG)
