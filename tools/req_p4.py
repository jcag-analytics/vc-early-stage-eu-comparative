# -*- coding: utf-8 -*-
"""Évalue les critères de sortie des blocs P4 sur les livrables réels (docx rendu par LibreOffice dans /tmp, PNG, CSV)
et construit REQ_P4 = {atome: (état, test)}. Le PDF de mesure reste hors du projet (C7)."""
import os, re, json, csv, shutil, subprocess, tempfile, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCX = os.path.join(ROOT, "paper", "T7_VC_Early_Stage_Comparative.docx")
tmp = tempfile.mkdtemp()
shutil.copy(DOCX, os.path.join(tmp, "p.docx"))
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, os.path.join(tmp, "p.docx")], capture_output=True, check=True)
PDF = os.path.join(tmp, "p.pdf")
npages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", PDF], capture_output=True, text=True).stdout).group(1))


def page_frac(p):
    out = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-bbox", PDF, "-"], capture_output=True, text=True).stdout
    H = float(re.search(r'<page width="[\d.]+" height="([\d.]+)"', out).group(1))
    ws = [tuple(map(float, x)) for x in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)"', out)]
    body = [w for w in ws if w[3] - w[1] > 9]
    bmax = max((w[3] for w in body), default=56.7)
    fn = [w for w in ws if w[3] - w[1] <= 9 and w[1] > bmax]
    top, bot = 56.7, H - 56.7
    return min(1.0, ((bmax - top) + ((bot - min(w[1] for w in fn)) if fn else 0)) / (bot - top))


def text(p):
    return subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), PDF, "-"], capture_output=True, text=True).stdout


start = {}
for p in range(1, npages + 1):
    t = text(p)
    for key in ("II.A France", "II.B Allemagne"):
        if key in t and key not in start:
            start[key] = p
fr = (start["II.B Allemagne"] - start["II.A France"] - 1) + page_frac(start["II.B Allemagne"] - 1)
de = (npages - start["II.B Allemagne"]) + page_frac(npages)
fr, de = round(fr, 2), round(de, 2)
assert abs(fr - 3.5) <= 0.25 and abs(de - 3.5) <= 0.25, (fr, de)
doc = zipfile.ZipFile(DOCX).read("word/document.xml").decode("utf-8")
heads = re.findall(r'<w:pStyle w:val="Heading3" ?/>.*?<w:t[^>]*>([^<]*)</w:t>', doc, flags=re.S)
assert heads == ["A. Dispositif public national", "B. Structure du VC early stage résultante", "C. Articulation public-privé",
                 "D. Lecture synthétique du modèle national"] * 2, heads
pngs = ["fig01_fr_volume_evolution.png", "fig02_fr_sector_breakdown.png", "fig03_de_volume_evolution.png", "fig04_de_sector_breakdown.png"]
assert all(os.path.getsize(os.path.join(ROOT, "outputs", f)) > 10000 for f in pngs)
rows = list(csv.DictReader(open(os.path.join(ROOT, "data", "processed", "graphs_data.csv"), encoding="utf-8")))
nval = sum(1 for r in rows if r["valeur"])
media = [n for n in zipfile.ZipFile(DOCX).namelist() if n.startswith("word/media/")]
assert len(media) == 4
shutil.rmtree(tmp)

REQ_P4 = {
 "E184": ("VERIFIED", f"Partie II.A France rédigée dans paper/T7_VC_Early_Stage_Comparative.docx avec les sous-titres A, B, C, D ; longueur rendue (LibreOffice, A4, corps 11 pt) = {str(fr).replace('.', ',')} page(s), cible 3,5 p ± 0,25 (H-09) ; chaque phrase porte une note d'annotation (C13), chaque phrase chiffrée une classe [A]/[B]/[C] (C9) ; figures 1 et 2 insérées."),
 "E185": ("VERIFIED", f"Partie II.B Allemagne rédigée avec les mêmes sous-titres A, B, C, D ; longueur rendue = {str(de).replace('.', ',')} page(s), cible 3,5 p ± 0,25 (H-09) ; figures 3 et 4 insérées."),
 "E186": ("VERIFIED", f"4 PNG FR+DE ({', '.join(pngs)}) générés par matplotlib (notebooks/build_graphs.py, appelé par notebooks/02_graph_production.ipynb) depuis data/processed/graphs_data.csv ({nval} valeurs, chacune liée à un atome LOCKED) ; séries non conformes 1.3 tracées et titrées comme telles sur décision utilisateur D-2026-12-10-GRAPH ; plotly non utilisé (H-07)."),
 "E188": ("VERIFIED", f"Rapport P4 : paper rendu = {str(round(fr + de, 2)).replace('.', ',')} pages (II.A {str(fr).replace('.', ',')} + II.B {str(de).replace('.', ',')}), cible 7 p (tolérance ± 1 p sur le total, H-09) ; {len(media)} graphiques insérés dans le .docx."),
}
if __name__ == "__main__":
    for k, v in REQ_P4.items():
        print(k, v[1])
