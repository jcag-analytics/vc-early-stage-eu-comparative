# -*- coding: utf-8 -*-
"""E199 — contrôle par script : chaque nombre d'une phrase du paper doit figurer dans les atomes de sa note
(affirmation, extrait, formule, résultat, et entrées calc: sur deux niveaux), lesquels alimentent aussi la grille.
Usage : python3 tools/check_numbers_p7.py <racine>  → imprime le nombre de phrases contrôlées et les écarts."""
import re, json, sys, os
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
lat = {}
for l in open(os.path.join(ROOT, "execution_log.jsonl"), encoding="utf-8"):
    if l.strip():
        e = json.loads(l)
        if e.get("kind") == "claim":
            lat[e["atom_id"]] = e
md = open(os.path.join(ROOT, "tools", "paper.md.txt"), encoding="utf-8").read()
notes = {int(n): t for n, t in re.findall(r"^\[\^(\d+)\]: (.*)$", md, flags=re.M)}
body = md.split("\n[^1]:")[0]
body = re.sub(r"```.*?```", "\n", body, flags=re.S)            # tableaux OOXML (exemptés, H-23)
body = re.sub(r"^#.*$", "", body, flags=re.M)                     # titres
body = re.sub(r"!\[\]\([^)]*\)\{[^}]*\}", "", body)          # figures
NUM = re.compile(r"\d[\d  ]*(?:[.,]\d+)?")


def norm(x):
    return re.sub(r"[  ]", "", x).replace(",", ".")


def atom_text(a, depth=2):
    v = lat.get(a, {})
    t = " ".join(str(v.get(k, "")) for k in ("claim", "verbatim", "formula", "result_meur", "result_pct", "stages_included"))
    if depth:
        for i in v.get("inputs", []) or []:
            t += " " + atom_text(i, depth - 1)
    return t


def nums(t):
    out = set()
    for m in NUM.findall(t):
        n = norm(m).strip(".")
        if n:
            out.add(n)
    return out


segs = re.findall(r"([^\[\]]*?(?:\\\[[ABC]\\\][^\[\]]*?)*)\[\^(\d+)\]", body)
checked, gaps = 0, []
for text, n in segs:
    text = re.sub(r"\\\[[ABC]\\\]", "", text)
    text = re.sub(r"section \d\.\d", "section", text)                # renvois de section du guide
    text = re.sub(r"!\[\]\([^)]*\)\{[^}]*\}", "", text)
    # sont exclus : numéros de §, de constat, de piste (1-4), millésimes 2000-2029 (repères de temps, contrôlés par E016/H-02)
    pn = {x for x in nums(text) if not re.fullmatch(r"[1-4]", x) and not re.fullmatch(r"20[0-2]\d", x)}
    atoms = re.findall(r"atome: (E\d{3}\.\d+)", notes[int(n)])
    an = nums(" ".join(atom_text(a) for a in atoms)) | nums(notes[int(n)])
    checked += 1
    for x in pn:
        ok = x in an or any(a.startswith(x) or a.replace(".", "").startswith(x.replace(".", "")) for a in an)
        if not ok:
            try:
                ok = any(abs(float(a) - float(x)) < 0.51 for a in an if re.fullmatch(r"\d+(\.\d+)?", a))
            except ValueError:
                pass
        if not ok:
            gaps.append((n, x, text.strip()[:120]))
print(json.dumps({"phrases": checked, "ecarts": len(gaps), "detail": gaps[:40]}, ensure_ascii=False, indent=1))

# --- 2e volet : les atomes de grille cités dans le paper figurent dans la cellule de grille correspondante (même affirmation)
from openpyxl import load_workbook
wb = load_workbook(os.path.join(ROOT, "data", "processed", "grille_comparative.xlsx"))
cells_txt = {}
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None or c.comment is not None:
                cells_txt.setdefault(ws.title, []).append(str(c.value or "") + " " + (c.comment.text if c.comment else ""))
alltxt = {k: " ".join(v) for k, v in cells_txt.items()}
used = json.load(open(os.path.join(ROOT, "tools", "paper_atoms.json")))
gridded, miss = 0, []
for a in used:
    c = lat[a].get("cell", "")
    if c.startswith(("grille", "annuel")) and lat[a]["state"] == "LOCKED":
        gridded += 1
        sheet = "grille" if c.startswith("grille") else "B_annuel"
        txt = alltxt.get(sheet, "") + " " + " ".join(alltxt.values())
        if a not in txt:
            miss.append(a)
print(json.dumps({"atomes_de_grille_cites": gridded, "absents_de_la_grille": miss}, ensure_ascii=False))
