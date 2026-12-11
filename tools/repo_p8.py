# -*- coding: utf-8 -*-
"""P8 — fichiers du dépôt GitHub jcag-analytics/vc-early-stage-eu-comparative :
README.md (7 rubriques du guide l.336-343, phrases annotées), outputs/annonce_linkedin_annotee.md (+ .txt par --strip),
feedback_received.md, LICENSE (MIT, code), LICENSE-CC-BY-4.0 (paper, annexes, graphiques), .gitignore, requirements.txt,
data/raw/*/A_TELECHARGER.txt, notebooks/04_paper_annexes.ipynb. Usage : python3 tools/repo_p8.py <racine>"""
import sys, os, json, re, subprocess
from openpyxl import load_workbook

ROOT = sys.argv[1]
sys.path.insert(0, os.path.join(ROOT, "tools"))
AUTHOR = "Jean-Charles Adriaenssens-Gardes"
LINKEDIN = "https://www.linkedin.com/in/jean-charles-adriaenssens-gardes/"
PORTFOLIO = "https://jcag-analytics.github.io/portfolio/"
REPO = "jcag-analytics/vc-early-stage-eu-comparative"
PAPER = "paper/T7_VC_Early_Stage_Comparative.docx"
latest = {}
for line in open(os.path.join(ROOT, "execution_log.jsonl"), encoding="utf-8"):
    e = json.loads(line)
    if e.get("kind") == "claim":
        latest[e["atom_id"]] = e


def ann(aid):
    v = latest[aid]
    assert v["state"] == "LOCKED", aid
    return f'(src: {v["source_url"]} | extrait: "{v["verbatim"]}" | atome: {aid})'


def S(text, atoms):
    """Phrase annotée : annotations insérées avant la ponctuation finale."""
    end = text[-1] if text[-1] in ".!?" else ""
    body = text[:-1] if end else text
    return body + " " + " ".join(ann(a) for a in atoms) + end


def P(*sents):
    return " ".join(S(t, a) for t, a in sents)


def W(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)
    print("->", rel)


# ---------------------------------------------------------------- README
def toc():
    from paper_sections_p7 import ES, P4
    from paper_sections_p6 import P1, P3_TABLE, P3
    rows = [("Executive Summary", " ; ".join(ES))]
    rows.append(("Partie I — Cadre analytique", " ; ".join(P1)))
    rows.append(("Partie II — Les 4 cadres nationaux", "II.A France ; II.B Allemagne ; II.C Royaume-Uni ; II.D Pays-Bas (A. dispositif public, B. structure VC, C. articulation public-privé, D. lecture synthétique)"))
    rows.append(("Partie III — Analyse comparative croisée", " ; ".join(list(P3_TABLE) + list(P3))))
    rows.append(("Partie IV — Enseignements et pistes de politique publique", " ; ".join(P4)))
    rows.append(("Annexes (fichiers séparés)", "[Annexe 1 — grille brute](paper/annexes/Annexe_1_grille_brute.xlsx) ; [Annexe 2 — sources](paper/annexes/Annexe_2_sources.docx) ; "
                 "[Annexe 3 — méthodologie](paper/annexes/Annexe_3_methodologie.docx) ; [Annexe 4 — top deals 2024-2025](paper/annexes/Annexe_4_top_deals.xlsx)"))
    return "\n".join(["| Partie | Sections |", "|---|---|"] + [f"| {a} | {b.replace('|', '/')} |" for a, b in rows])


def readme():
    from registry_counts import REG
    md = f"""# vc-early-stage-eu-comparative

{S("**Projet T7 — Comment les politiques publiques nationales façonnent la structure du VC early stage européen : comparatif 4 pays (France, Allemagne, Royaume-Uni, Pays-Bas)**", ["E072.1"])}

{P(("Le paper est disponible directement ici : [T7_VC_Early_Stage_Comparative.docx](" + PAPER + ").", ["E249.1"]))}

## Objectif du paper

{P(("Le paper étudie comment les politiques publiques nationales façonnent la structure du VC early stage européen, en comparant la France, l'Allemagne, le Royaume-Uni et les Pays-Bas.", ["E241.1", "E072.1"]),
   ("Il croise les politiques publiques, la structure VC qui en résulte et l'articulation public-privé.", ["E072.2"]),
   ("La comparaison repose sur une grille analytique fixe appliquée de façon identique aux quatre pays, soit 68 cellules à renseigner.", ["E072.3", "E076.1"]))}

## Méthodologie en 3 paragraphes

{P(("La grille compte trois piliers : le dispositif public national (5 variables), la structure du VC early stage résultante (8 variables) et l'articulation public-privé (4 variables).", ["E076.3", "E076.4", "E076.5"]),
   ("Elle est appliquée strictement de la même façon aux quatre pays, et chaque cellule reçoit une donnée sourcée ou un n/a motivé.", ["E029.1", "E076.2"]))}

{P(("Le VC early stage est défini comme le pre-seed, le seed et la série A jusqu'à environ 15 M€ par tour, hors séries B et suivantes et growth equity.", ["E026.1"]),
   ("Chaque donnée porte une classe de fiabilité A, B ou C, et chaque phrase renvoie en note à sa source, à la ligne du guide ou à sa formule de calcul.", ["E077.4", "E077.6"]),
   (f"Le registre des sources compte {REG['n']} URL, dont {REG['A']} de classe A.", ["E077.5"]))}

{P(("Les seuls calculs admis sont les conversions de devises, les moyennes glissantes sur trois ans et les parts en pourcentage.", ["E075.1", "E284.5", "E078.10"]),
   ("L'analyse couvre 2020-2025, car les rapports annuels paraissent en avril-mai de l'année suivante.", ["E078.5"]),
   ("Les corrélations observées ne sont pas traitées comme des causalités.", ["E091.1"]))}

## Résultats clés en 3-4 bullets

- {S("Les quatre pays disposent d'un investisseur public national de référence, Bpifrance, KfW Capital, la British Business Bank et Invest-NL, qui investit comme LP dans des fonds privés.", ["E088.1", "E088.3"])}
- {S("En Allemagne, KfW Capital est investi dans 153 fonds VC pour environ 2,9 Md€ fin 2025 [A].", ["E056.11"])}
- {S("Selon KfW Research, le VC pèse 0,73 % du PIB au Royaume-Uni et 0,24 % en Allemagne, mais ces séries tous stades ne permettent aucun classement des modèles [A].", ["E011.1", "E010.2", "E284.7"])}
- {S("Sur les 68 cellules de la grille, 35 sont renseignées et 33 restent en n/a, dont les 32 cellules du pilier B : aucune série publique n'isole l'early stage au sens du guide.", ["E095.6", "E078.6"])}

## Table des matières du paper

{toc()}

## Instructions de reproduction (`pip install -r requirements.txt` + jupyter notebook)

{P(("La chaîne complète se reproduit à partir du journal execution_log.jsonl, avec les commandes ci-dessous.", ["E245.1"]))}

```bash
pip install -r requirements.txt
jupyter notebook            # puis exécuter dans l'ordre :
# notebooks/01_data_extraction.ipynb   -> data/processed/grille_comparative.xlsx (grille, B_annuel, _sources, _methodo, _fx, _calc)
# notebooks/02_graph_production.ipynb  -> data/processed/graphs_data.csv + outputs/fig01-fig08
# notebooks/03_comparative_table.ipynb -> feuille synthese + outputs/tableau_synthese_4pays.png
# notebooks/04_paper_annexes.ipynb     -> paper/T7_VC_Early_Stage_Comparative.docx + paper/annexes/Annexe_1..4
# prérequis système : pandoc (conversion Markdown -> DOCX) ; LibreOffice (mesure des pages, facultatif)
python3 autotest_t7.py . P8 <T0>      # auto-test de conformité (PASS attendu)
```

## Contenu du dépôt

{P(("Le dépôt contient le paper, les annexes, la grille Excel et le code Python des graphiques.", ["E204.1"]))}

| Chemin | Contenu |
|---|---|
| `paper/T7_VC_Early_Stage_Comparative.docx` | paper (25 pages ± 1, Georgia 11 pt) |
| `paper/annexes/` | Annexes 1 à 4 (hors 25 pages) |
| `data/processed/grille_comparative.xlsx` | grille 17 variables × 4 pays + registre des sources |
| `data/processed/graphs_data.csv` | données des 8 graphiques |
| `data/processed/deals/` | réponses brutes Tech.eu, Pappers, Crunchbase (Annexe 4) |
| `data/raw/{{france,germany,uk,netherlands}}/` | liste des PDF sources à archiver (A_TELECHARGER.txt) |
| `notebooks/` | notebooks 01-04 et scripts build_*.py |
| `outputs/` | fig01-fig08, tableau synthétique, annonce LinkedIn |
| `tools/` | atomes par phase, journalisation, mise en page |
| `sources/zotero_library.ris` | bibliographie importable dans Zotero |
| `execution_log.jsonl`, `autotest_t7.py` | journal de vérification et auto-test |

## Auteur

{P((f"Auteur : {AUTHOR} — [LinkedIn]({LINKEDIN}) — [portfolio jcag-analytics]({PORTFOLIO}).", ["E246.1", "E248.1"]))}

## Licence

{P(("Le paper, les annexes et les graphiques sont publiés sous licence CC-BY 4.0, et le code sous licence MIT ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0), [LICENSE](LICENSE)).", ["E247.1"]),
   ("Les données de l'Annexe 4 proviennent de Tech.eu Funding Explorer, base sous licence CC BY 4.0, chaque tour renvoyant à sa source publiée.", ["E101.232"]))}
"""
    W("README.md", md)


# ---------------------------------------------------------------- annonce LinkedIn
LI = [
    [("Nouveau paper : comment les politiques publiques nationales façonnent le VC early stage européen.", ["E072.1"])],
    [("J'ai comparé la France, l'Allemagne, le Royaume-Uni et les Pays-Bas avec une grille fixe de 17 variables, appliquée de façon identique aux quatre pays.", ["E072.3", "E076.1"]),
     ("Chaque donnée est classée selon sa fiabilité, de A à C, et chaque phrase du paper renvoie à sa source.", ["E077.4", "E077.6"])],
    [("Premier constat : les quatre États interviennent avec le même instrument, un investisseur public national qui place des capitaux dans des fonds privés.", ["E088.1", "E088.3"]),
     ("En Allemagne, KfW Capital est ainsi investi dans 153 fonds VC.", ["E056.11"]),
     ("Les outils divergent ensuite : la France garantit la moitié des apports des sociétés de capital-risque, alors qu'aucune garantie publique sur les fonds propres n'est recensée au Royaume-Uni.", ["E063.3", "E089.6"])],
    [("Deuxième constat : les marchés diffèrent fortement par leur taille, et, entre 2020 et le 3e trimestre 2025, seul le Royaume-Uni dépasse l'Allemagne en volume annuel moyen de VC.", ["E011.2", "E010.4"]),
     ("Selon KfW Research, le VC pèse **0,73 %** du PIB au Royaume-Uni, contre **0,24 %** en Allemagne.", ["E011.1", "E010.2"]),
     ("Mais ces séries mêlent tous les stades et ne permettent pas de classer les modèles.", ["E284.7"])],
    [("Troisième constat, le plus net : **32 des 68 cellules** de la grille restent vides, toutes dans le pilier qui mesure la structure du VC early stage.", ["E078.6", "E095.6"]),
     ("Dans aucun des quatre pays, une série publique n'isole les tours de pre-seed, de seed et de série A jusqu'à 15 M€.", ["E095.1"])],
    [("Le paper identifie néanmoins trois transferts possibles entre pays : une garantie publique sur les fonds propres, un prêt public de matching et une incitation fiscale à l'investisseur.", ["E070.3"]),
     ("Il propose aussi une priorité statistique : une série par tour et par stade, et un suivi contrefactuel des fonds soutenus.", ["E070.2"])],
    [("Le paper complet est en pièce jointe, avec ses quatre annexes : grille brute, sources, méthodologie et principaux deals 2024-2025.", ["E253.1", "E098.1", "E099.1", "E100.1", "E101.231"]),
     ("Données, code et graphiques sont en accès libre sur GitHub.", ["E204.1"])],
    [("Retours et critiques bienvenus : lien dans la bio.", ["E254.1"])],
]


def linkedin():
    md = "\n\n".join(P(*para) for para in LI) + "\n"
    W("outputs/annonce_linkedin_annotee.md", md)
    subprocess.run([sys.executable, os.path.join(ROOT, "autotest_t7.py"), "--strip", os.path.join(ROOT, "outputs/annonce_linkedin_annotee.md"),
                    os.path.join(ROOT, "outputs/annonce_linkedin_a_publier.txt")], check=True)
    txt = open(os.path.join(ROOT, "outputs/annonce_linkedin_a_publier.txt"), encoding="utf-8").read()
    print("mots :", len(txt.split()), "| gras :", re.findall(r"\*\*(.+?)\*\*", txt))


# ---------------------------------------------------------------- autres fichiers
def others():
    W("feedback_received.md", f"""# Retours et critiques reçus

{P(("Ce fichier consigne les retours et critiques reçus après publication du paper.", ["E265.1"]))}

| Date | Source (canal, personne ou organisation) | Retour ou critique | Suite donnée |
|---|---|---|---|
| 2026-12-11 | — | gabarit créé, aucun retour consigné à cette date | — |
""")
    W("LICENSE", open(os.path.join(ROOT, "tools/licences/mit.txt"), encoding="utf-8").read().replace("[year]", "2026").replace("[fullname]", AUTHOR))
    W("LICENSE-CC-BY-4.0", "Le paper (paper/T7_VC_Early_Stage_Comparative.docx), les annexes (paper/annexes/) et les graphiques (outputs/*.png)\n"
      f"sont publiés sous licence Creative Commons Attribution 4.0 International (CC BY 4.0), © 2026 {AUTHOR}.\n"
      "Texte officiel : https://creativecommons.org/licenses/by/4.0/legalcode\n\n"
      + open(os.path.join(ROOT, "tools/licences/cc-by-4.0.txt"), encoding="utf-8").read())
    W(".gitignore", "# PDF sources archivés localement (H-06) : non versionnés\ndata/raw/**/*.pdf\n\n# Python / Jupyter\n__pycache__/\n*.pyc\n.ipynb_checkpoints/\n\n"
      "# fichiers intermédiaires de conversion\n*.tmp\ntools/*.md.txt\n~$*\n.DS_Store\n")
    W("requirements.txt", "pandas\nmatplotlib\nplotly\nopenpyxl\npython-docx\npython-pptx\nnbformat\njupyter\n")
    ws = load_workbook(os.path.join(ROOT, "data/processed/grille_comparative.xlsx"))["_sources"]
    hdr = [c.value for c in ws[1]]
    rows = [dict(zip(hdr, [c.value for c in r])) for r in ws.iter_rows(min_row=2) if r[0].value]
    for cc, folder in (("DE", "germany"), ("UK", "uk")):
        rr = [r for r in rows if r["pays"] == cc]
        txt = (f"Sources {cc} à archiver dans ce dossier (téléchargement = action humaine, H-06/H-08). "
               "Liste extraite du registre data/processed/grille_comparative.xlsx (feuille _sources).\n\n")
        txt += "\n".join(f"{r['titre']} — {r['editeur']} [{r['classe']}] (accès {r['date_acces']})\n  {r['url']}\n" for r in rr)
        W(f"data/raw/{folder}/A_TELECHARGER.txt", txt)
    nb = {"cells": [
        {"cell_type": "markdown", "metadata": {}, "source": ["# 04 — Paper et annexes\n", "\n",
         "Construit `paper/T7_VC_Early_Stage_Comparative.docx` (pandoc, référence Georgia 11 pt navy/gold) puis les annexes 1 à 4 ",
         "dans `paper/annexes/`, exclusivement depuis `execution_log.jsonl`. À exécuter après les notebooks 01 à 03."]},
        {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [
         "import subprocess, sys\n",
         "for s in ['make_reference_p8.py', 'paper.py', 'annexe4_p8.py', 'annexes_p8.py']:\n",
         "    subprocess.run([sys.executable, '../tools/' + s, '..'], check=True)"]}],
        "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}},
        "nbformat": 4, "nbformat_minor": 5}
    W("notebooks/04_paper_annexes.ipynb", json.dumps(nb, ensure_ascii=False, indent=1))


readme()
linkedin()
others()
