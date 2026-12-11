# -*- coding: utf-8 -*-
"""Mesure P8 : rendu LibreOffice -> PDF, longueur de chaque partie depuis la position de son titre (marges 1,8 cm)."""
import sys, re, subprocess, shutil, tempfile
DOCX=sys.argv[1]
tmp=tempfile.mkdtemp(); shutil.copy(DOCX, tmp+"/p.docx")
subprocess.run(["soffice","--headless","--convert-to","pdf","--outdir",tmp,tmp+"/p.docx"],capture_output=True)
PDF=tmp+"/p.pdf"
n=int(re.search(r"Pages:\s+(\d+)",subprocess.run(["pdfinfo",PDF],capture_output=True,text=True).stdout).group(1))
pages={}
for p in range(1,n+1):
    out=subprocess.run(["pdftotext","-f",str(p),"-l",str(p),"-bbox",PDF,"-"],capture_output=True,text=True).stdout
    W,H=map(float,re.search(r'<page width="([\d.]+)" height="([\d.]+)"',out).groups())
    ws=[(float(a),float(b),float(c),float(d),t) for a,b,c,d,t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',out)]
    pages[p]=(W,H,ws)
TOP=51.05
def frac(p):
    W,H,ws=pages[p]; bot=H-51.05
    body=[w for w in ws if w[3]-w[1]>14]; bmax=max((w[3] for w in body),default=TOP)
    fn=[w for w in ws if w[3]-w[1]<=14 and w[1]>bmax]
    return min(1.0,((bmax-TOP)+((bot-min(w[1] for w in fn)) if fn else 0))/(bot-TOP))
def pos(p,y):
    W,H,ws=pages[p]; return max(0.0,(y-TOP)/(H-2*TOP))
def find(seq):
    toks=seq.split()
    for p in range(1,n+1):
        ws=pages[p][2]
        for i in range(len(ws)-len(toks)+1):
            if all(ws[i+k][4]==toks[k] for k in range(len(toks))) and ws[i][3]-ws[i][1]>14:
                return p, ws[i][1]
    raise KeyError(seq)
HEADS=[("ES","Executive Summary"),("I","Partie I —"),("II.A","II.A France"),("II.B","II.B Allemagne"),("II.C","II.C Royaume-Uni"),("II.D","II.D Pays-Bas"),("III","Partie III —"),("IV","Partie IV —")]
loc={k:find(s) for k,s in HEADS}
def length(i):
    k=HEADS[i][0]; ps,ys=loc[k]; a=pos(ps,ys)
    if i+1<len(HEADS):
        pe,ye=loc[HEADS[i+1][0]]; b=pos(pe,ye)
        if b<0.08 and pe>ps:   # section suivante en haut de page (saut imposé) : fin = remplissage de la page précédente
            pe=pe-1; b=frac(pe)
    else:
        pe=n; b=frac(n)
    if pe==ps: return b-a
    return (1-a)+(pe-ps-1)+b
L={HEADS[i][0]:round(length(i),2) for i in range(len(HEADS))}
L["II"]=round(sum(L[k] for k in L if k.startswith("II.")),2)
L["total"]=round(sum(L[k] for k in ("ES","I","II","III","IV")),2)
print("pages",n,loc); print(L)
