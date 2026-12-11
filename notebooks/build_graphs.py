# -*- coding: utf-8 -*-
"""Produit outputs/fig01-fig08 (PNG, matplotlib) depuis data/processed/graphs_data.csv.
Décision utilisateur D-2026-12-10-GRAPH : séries tous stades ou par phase, titrées « non conforme 1.3 », un pays par figure.
E291 : axe de temps 2020-2025 et unité M€ communs aux graphiques B1 ; même échelle verticale (0-22 500 M€) pour FR, DE, UK et NL.
Usage : python3 notebooks/build_graphs.py <racine_projet>"""
import sys, os, csv
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = sys.argv[1]
TXT = "#1F2A44"               # navy (H-10), réservé au texte
C1, C2, C3 = "#3B5BA5", "#B8912F", "#8A6FB0"   # palette validée (scripts/validate_palette.js, mode clair)
GRID = "#E3E6EC"
YEARS = [str(y) for y in range(2020, 2026)]
YMAX_B1 = 22500
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "text.color": TXT, "axes.labelcolor": TXT,
                     "xtick.color": TXT, "ytick.color": TXT, "axes.edgecolor": "#B8BEC9"})

data = defaultdict(lambda: defaultdict(dict))
for r in csv.DictReader(open(os.path.join(ROOT, "data", "processed", "graphs_data.csv"), encoding="utf-8")):
    if r["serie"] == "legende":
        continue
    data[r["figure"]][r["serie"]][r["annee"]] = float(r["valeur"]) if r["valeur"] else None


def fmt(v, unit="M€"):
    return f"{v:,.0f}".replace(",", " ") + ("" if unit == "%" else "")


from matplotlib.ticker import FuncFormatter
THOUS = FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", " "))


def frame(ax, title, sub):
    ax.set_title(title, loc="left", fontsize=10, fontweight="bold", pad=18)
    ax.text(0, 1.02, sub, transform=ax.transAxes, fontsize=7.5, color="#5A6478")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(THOUS)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(ROOT, "outputs", name), dpi=200)
    plt.close(fig)


os.makedirs(os.path.join(ROOT, "outputs"), exist_ok=True)

# fig01 — FR B1 tous stades
s = data["fig01"]["FR montants levés tous stades (EY)"]
fig, ax = plt.subplots(figsize=(6.3, 3.0))
for i, y in enumerate(YEARS):
    v = s.get(y)
    if v is None:
        ax.text(i, 400, "n.d.", ha="center", fontsize=8, color="#5A6478")
    else:
        ax.bar(i, v, width=0.6, color=C1)
        ax.text(i, v + 300, fmt(v), ha="center", fontsize=8)
ax.set_xticks(range(len(YEARS)), YEARS)
ax.set_xlim(-0.6, len(YEARS) - 0.4)
ax.set_ylim(0, YMAX_B1)
ax.set_ylabel("M€")
frame(ax, "France — montants levés par les start-up, tous stades (EY)",
      "NON CONFORME 1.3 : inclut growth equity et séries B+ ; exclu des comparaisons entre pays")
save(fig, "fig01_fr_volume_evolution.png")

# fig02 — FR B4 par secteur
secs = ["Logiciels", "Greentech", "Life sciences", "Fintech"]
fig, ax = plt.subplots(figsize=(6.3, 3.0))
w = 0.36
for k, (yr, col) in enumerate((("2024", C1), ("2025", C2))):
    xs = [i + (k - 0.5) * (w + 0.03) for i in range(len(secs))]
    vals = [data["fig02"][sec][yr] for sec in secs]
    ax.bar(xs, vals, width=w, color=col, label=yr)
    for x, v in zip(xs, vals):
        ax.text(x, v + 50, fmt(v), ha="center", fontsize=7.5)
ax.set_xticks(range(len(secs)), secs)
ax.set_ylabel("M€")
ax.legend(frameon=False, loc="upper right")
frame(ax, "France — montants levés par secteur, tous stades (EY)", "NON CONFORME 1.3 : tous stades ; exclu des comparaisons entre pays")
save(fig, "fig02_fr_sector_breakdown.png")

# fig03 — DE B1 par phase KfW (empilé)
phases = [("Seed (angels + seed)", C1), ("Start-up (séries A et B, early VC)", C2), ("Scale-up (séries C+, growth, late VC)", C3)]
fig, ax = plt.subplots(figsize=(6.3, 3.0))
for i, y in enumerate(YEARS):
    base = 0
    if data["fig03"][phases[0][0]].get(y) is None:
        ax.text(i, 400, "n.d.", ha="center", fontsize=8, color="#5A6478")
        continue
    for ph, col in phases:
        v = data["fig03"][ph][y]
        ax.bar(i, v, bottom=base, width=0.6, color=col, edgecolor="white", linewidth=1, label=ph if i == 1 else None)
        base += v
    ax.text(i, base + 300, fmt(base), ha="center", fontsize=8)
ax.set_xticks(range(len(YEARS)), YEARS)
ax.set_xlim(-0.6, len(YEARS) - 0.4)
ax.set_ylim(0, YMAX_B1)
ax.set_ylabel("M€")
ax.legend(frameon=False, fontsize=7, loc="upper right")
frame(ax, "Allemagne — volume VC par phase (KfW Research / Dealroom)",
      "NON CONFORME 1.3 : la phase start-up inclut la série B ; exclu des comparaisons entre pays")
save(fig, "fig03_de_volume_evolution.png")

# fig04 — DE B4 part des deals par secteur
secs = ["Santé", "Logiciels d'entreprise", "Énergie", "Fintech", "Transport"]
fig, ax = plt.subplots(figsize=(6.3, 3.0))
for k, (yr, col) in enumerate((("2024", C1), ("2025", C2))):
    xs = [i + (k - 0.5) * (w + 0.03) for i in range(len(secs))]
    vals = [data["fig04"][sec][yr] for sec in secs]
    ax.bar(xs, vals, width=w, color=col, label=yr)
    for x, v in zip(xs, vals):
        ax.text(x, v + 0.4, f"{v:.0f} %", ha="center", fontsize=7.5)
ax.set_xticks(range(len(secs)), secs)
ax.set_ylabel("% du nombre de deals")
ax.set_ylim(0, 22)
ax.legend(frameon=False, loc="upper right")
frame(ax, "Allemagne — part des deals par secteur (KfW Research / Dealroom)",
      "NON CONFORME 1.3 : tous stades, part du nombre de deals et non du volume")
save(fig, "fig04_de_sector_breakdown.png")
# fig05 — UK B1 tous stades (BBB, converti en M€)
s = data["fig05"]["UK equity levée tous stades (BBB, M€)"]
fig, ax = plt.subplots(figsize=(6.3, 3.0))
for i, y in enumerate(YEARS):
    v = s.get(y)
    if v is None:
        ax.text(i, 400, "n.d.", ha="center", fontsize=8, color="#5A6478")
    else:
        ax.bar(i, v, width=0.6, color=C1)
        ax.text(i, v + 300, fmt(v), ha="center", fontsize=8)
ax.set_xticks(range(len(YEARS)), YEARS)
ax.set_xlim(-0.6, len(YEARS) - 0.4)
ax.set_ylim(0, YMAX_B1)
ax.set_ylabel("M€")
frame(ax, "Royaume-Uni — equity des petites entreprises, tous stades (BBB)",
      "NON CONFORME 1.3 : growth inclus ; GBP → M€ au taux BCE annuel ; 1re publication")
save(fig, "fig05_uk_volume_evolution.png")

# fig06 — UK B4 part de l'IA en 2025
labels = ["Part des montants investis", "Part des deals"]
fig, ax = plt.subplots(figsize=(6.3, 3.0))
vals = [data["fig06"][l]["2025"] for l in labels]
ax.bar([0, 1], vals, width=0.5, color=[C1, C2])
for x, v in zip([0, 1], vals):
    ax.text(x, v + 1, f"{v:.0f} %", ha="center", fontsize=8.5)
ax.set_xticks([0, 1], labels)
ax.set_xlim(-0.7, 1.7)
ax.set_ylim(0, 60)
ax.set_ylabel("% (IA, 2025)")
frame(ax, "Royaume-Uni — part de l'IA, 2025 (BBB)",
      "NON CONFORME 1.3 : tous stades ; seul secteur publié avec montants et deals")
save(fig, "fig06_uk_sector_breakdown.png")

# fig07 — NL B1 tous stades (Techleap/Dealroom)
s = data["fig07"]["NL VC tous stades (Techleap/Dealroom)"]
fig, ax = plt.subplots(figsize=(6.3, 3.0))
for i, y in enumerate(YEARS):
    v = s.get(y)
    if v is None:
        ax.text(i, 400, "n.d.", ha="center", fontsize=8, color="#5A6478")
    else:
        ax.bar(i, v, width=0.6, color=C1)
        ax.text(i, v + 300, fmt(v), ha="center", fontsize=8)
ax.set_xticks(range(len(YEARS)), YEARS)
ax.set_xlim(-0.6, len(YEARS) - 0.4)
ax.set_ylim(0, YMAX_B1)
ax.set_ylabel("M€")
frame(ax, "Pays-Bas — VC levé, tous stades (Techleap / Dealroom)",
      "NON CONFORME 1.3 : tous stades ; valeurs de première publication (rapports 2025 et 2026)")
save(fig, "fig07_nl_volume_evolution.png")

# fig08 — NL B5 origine des investisseurs (tours de 50 à 100 M€)
orig = [("Investisseurs européens", C1), ("Investisseurs néerlandais", C2)]
fig, ax = plt.subplots(figsize=(6.3, 3.0))
yrs = ["2023", "2024"]
for k, (o, col) in enumerate(orig):
    xs = [i + (k - 0.5) * (w + 0.03) for i in range(len(yrs))]
    vals = [data["fig08"][o][y] for y in yrs]
    ax.bar(xs, vals, width=w, color=col, label=o)
    for x, v in zip(xs, vals):
        ax.text(x, v + 1.5, f"{v:.0f} %", ha="center", fontsize=8)
ax.set_xticks(range(len(yrs)), yrs)
ax.set_ylim(0, 90)
ax.set_ylabel("% du volume")
ax.legend(frameon=False, loc="upper center", ncol=2)
frame(ax, "Pays-Bas — origine des investisseurs, tours de 50-100 M€ (Techleap)",
      "NON CONFORME 1.3 : tours hors early stage ; tous les investisseurs, pas le siège du lead")
save(fig, "fig08_nl_origin_breakdown.png")
print("OK fig01-fig08 ->", os.path.join(ROOT, "outputs"))
