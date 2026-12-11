# -*- coding: utf-8 -*-
"""Ajoute au journal les transitions d'état de la phase P6. Usage : python3 tools/log_p6.py <racine> claims | requirements"""
import sys, os, json, datetime, re
sys.path.insert(0, os.path.dirname(__file__))
from p1_atoms import R as R1
from p2_atoms import R2
from p3_atoms import R3
from p4_atoms import R4
from p5_atoms import R5
from p6_atoms import R6, V6, G6, ROLL6, F6, U6, CALC6

ROOT, MODE = sys.argv[1], sys.argv[2]
LOG = os.path.join(ROOT, "execution_log.jsonl")
R = {k: dict(v, pays=v.get("pays", "FR")) for k, v in R1.items()}
for d in (R2, R3, R4, R5, R6):
    R.update(d)
_t = [datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)]


def ts():
    _t[0] += datetime.timedelta(seconds=1)
    return _t[0].strftime("%Y-%m-%dT%H:%M:%SZ")


def w(fh, d):
    d.setdefault("phase", "P6")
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


def registry_counts():
    """Compte les URL distinctes du registre _sources = URL web des atomes LOCKED (journal + atomes V6), comme build_grille."""
    used = {R[k]["url"] for _, _, k, _, _ in V6}
    for l in open(LOG, encoding="utf-8"):
        if l.strip():
            e = json.loads(l)
            if e.get("kind") == "claim" and e.get("state") == "LOCKED" and str(e.get("source_url", "")).startswith("http"):
                used.add(e["source_url"])
    byurl = {v["url"]: v for v in R.values()}
    assert used <= set(byurl), sorted(used - set(byurl))[:5]
    cls = {c: sum(1 for u in used if byurl[u]["classe"] == c) for c in "ABC"}
    hors = sum(1 for u in used if byurl[u]["liste_guide"] == "non")
    return len(used), cls, hors


def claims():
    n, cls, hors = registry_counts()
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, target, key, claim, verb in V6:
            src = R[key]
            assert 1 <= len(verb.split()) <= 25 and not re.search(r"[\"”»]", verb), aid
            cycle(fh, aid, claim, src["url"], dict(fetch_status="OK", verbatim=verb, reliability=src["classe"], fetch_tool="web_fetch",
                                                    fetch_copy=src["copie"], country=src.get("pays", "FR")), ":".join(target))
        for aid, line, claim, verb in G6:
            assert 1 <= len(verb.split()) <= 25 and not re.search(r"[\"”»]", verb), aid
            cycle(fh, aid, claim, f"guide:l.{line}", dict(verbatim=verb, reliability="guide"), "paper")
        for aid, ins, vals, label in ROLL6:
            res = round(sum(vals) / 3, 1)
            formula = "moyenne glissante 3 ans = (" + " + ".join(str(v).replace(".", ",") for v in vals) + f") / 3 = {fr(res)} M€"
            claim = f"Moyenne glissante 3 ans (H-21, E284) : {label} = {fr(res)} M€ (non conforme 1.3)."
            cycle(fh, aid, claim, "calc:" + ",".join(ins), dict(verbatim=formula, reliability="calc"), "paper",
                  dict(formula=formula, inputs=ins, result_meur=res, conform_1_3=False, stages_included=label))
        verb = f"_sources : {n} URL ; classe A = {cls['A']} ; B = {cls['B']} ; C = {cls['C']} ; liste_guide = non : {hors}"
        f6 = list(F6) + [("E077.5", "file:data/processed/grille_comparative.xlsx",
                          f"Registre des sources : {n} URL, dont {cls['A']} de classe A, {cls['B']} de classe B et {cls['C']} de classe C ; {hors} hors liste du guide.", verb)]
        for aid, src, claim, verb in f6:
            assert 1 <= len(verb.split()) <= 25 and not re.search(r"[\"”»]", verb), aid
            cycle(fh, aid, claim, src, dict(verbatim=verb, reliability="interne"), "paper")
        for aid, ins, formula in CALC6:
            cycle(fh, aid, "Phrase d'analyse : " + formula, "calc:" + ",".join(ins), dict(verbatim=formula, reliability="calc"), "paper",
                  dict(formula=formula, inputs=ins))
        for aid, claim, motif, need in U6:
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "DRAFT"})
            w(fh, {"atom_id": aid, "kind": "claim", "claim": claim, "state": "UNVERIFIABLE", "motif": motif,
                   "pour_verifier": need, "in_deliverable": False})
    print("registre :", n, cls, "hors liste", hors)


def relog(ids):
    """Nouveau cycle complet pour des phrases d'analyse dont la formule a été raccourcie (extrait ≤ 25 mots, C6)."""
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, ins, formula in CALC6:
            if aid in ids:
                cycle(fh, aid, "Phrase d'analyse : " + formula, "calc:" + ",".join(ins), dict(verbatim=formula, reliability="calc"), "paper",
                      dict(formula=formula, inputs=ins))


def requirements():
    from req_p6 import REQ_P6
    with open(LOG, "a", encoding="utf-8") as fh:
        for aid, (state, test) in REQ_P6.items():
            w(fh, {"atom_id": aid, "kind": "requirement", "state": state, "exit_test": test})


if MODE == "relog":
    relog(sys.argv[3].split(","))
else:
    {"claims": claims, "requirements": requirements}[MODE]()
print("journal ->", LOG)
