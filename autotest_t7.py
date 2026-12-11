#!/usr/bin/env python3
# autotest_t7.py — auto-test verrouillant du projet T7 (régime CVE).
# Usage : python3 autotest_t7.py <racine_projet> <phase: P1..P8|FINAL> <timestamp_debut_phase_ISO>
#         python3 autotest_t7.py --strip <annonce_linkedin_annotee.md> <annonce_linkedin_a_publier.txt>
# Sortie : autotest_report.json + code retour 0 (PASS) / 1 (FAIL). Aucune livraison si FAIL.
import sys, os, re, json, zipfile, glob, html
from collections import defaultdict

STRIP = re.compile(r"\s*\(src:.*?\|\s*atome:\s*E\d{3}\.\d+\)", re.S)

def strip_annotations(md):
    """Texte publiable = texte annoté moins les annotations et la section Sources (dérivation mécanique)."""
    md = md.split("\n## Sources")[0]
    return re.sub(r"[ \t]+\n", "\n", STRIP.sub("", md)).strip() + "\n"

if len(sys.argv) == 4 and sys.argv[1] == "--strip":
    open(sys.argv[3], "w", encoding="utf-8").write(strip_annotations(open(sys.argv[2], encoding="utf-8").read()))
    print("strip OK ->", sys.argv[3])
    sys.exit(0)

ROOT, PHASE, T0 = sys.argv[1], sys.argv[2], sys.argv[3]
N_ATOMS = 302
PH_ORDER = ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "FINAL"]
BANNED = ["si possible", "idéalement", "dans la mesure du raisonnable", "à vérifier plus tard",
          "j'ai fait de mon mieux", "basé sur ma compréhension", "à vérifier"]
ALLOWED = ["fiabilité à vérifier"]  # vocabulaire verbatim du guide (l.211)
ANNOT = re.compile(r"src:\s*(\S+)\s*\|\s*extrait:\s*[\"“«]\s*([^\"”»]+?)\s*[\"”»]\s*\|\s*atome:\s*(E\d{3}\.\d+)")
ANNOT_FULL = re.compile(r"\(src:.*?\|\s*atome:\s*E\d{3}\.\d+\)", re.S)
res, fails = {}, []

def check(name, ok, detail=""):
    res[name] = {"pass": bool(ok), "detail": detail}
    if not ok:
        fails.append(name)

# ---------- journal ----------
log_path = os.path.join(ROOT, "execution_log.jsonl")
entries = []
if os.path.exists(log_path):
    for i, l in enumerate(open(log_path, encoding="utf-8"), 1):
        if l.strip():
            try:
                entries.append(json.loads(l))
            except Exception as e:
                check(f"C0_json_ligne_{i}", False, str(e))
check("C0_journal_present", bool(entries), log_path)
latest = {}
for e in entries:
    if e.get("kind") in ("requirement", "claim"):
        latest[e["atom_id"]] = e

# C1 — atomes d'exigence de la phase traités (VERIFIED ou UNVERIFIABLE)
req_ids = {k for k, v in latest.items() if v.get("kind") == "requirement" and v.get("state") in ("VERIFIED", "LOCKED", "UNVERIFIABLE")}
due = json.load(open(os.path.join(ROOT, "atoms_due.json"))) if os.path.exists(os.path.join(ROOT, "atoms_due.json")) else {}
if PHASE == "FINAL":
    expected = {f"E{i:03d}" for i in range(1, N_ATOMS + 1)}
else:
    expected = set(due.get(PHASE, []))
check("C1_exigences_traitees", expected <= req_ids, f"manquants: {sorted(expected - req_ids)[:40]}")

# C2 — aucun état intermédiaire
inter = [k for k, v in latest.items() if v.get("state") in ("DRAFT", "SOURCED")]
check("C2_zero_etat_intermediaire", not inter, f"{inter[:40]}")

# C3 — chaque VERIFIED a URL + statut de fetch OK + extrait non vide (≤ 25 mots)
bad = []
for k, v in latest.items():
    if v.get("kind") == "claim" and v.get("state") in ("VERIFIED", "LOCKED"):
        url = v.get("source_url", "")
        web = url.startswith("http://") or url.startswith("https://")
        internal = url.startswith("guide:l.") or url.startswith("file:")
        calc = url.startswith("calc:")
        words = len(str(v.get("verbatim", "")).split())
        if calc:
            ins = v.get("inputs") or []
            if not ins or any(latest.get(i, {}).get("state") not in ("VERIFIED", "LOCKED") for i in ins) or not v.get("formula"):
                bad.append(k)
        elif not (web or internal) or (web and v.get("fetch_status") != "OK") or words == 0 or words > 25:
            bad.append(k)
check("C3_verified_sources", not bad, f"{bad[:40]}")

# C4 — re-fetch (phase FINAL) : chaque URL web citée re-fetchée après T0, verbatim retrouvé
if PHASE == "FINAL":
    cited = {v["source_url"] for v in latest.values() if v.get("kind") == "claim" and v.get("state") == "LOCKED"
             and str(v.get("source_url", "")).startswith("http")}
    ok_ref = {e["source_url"] for e in entries if e.get("kind") == "refetch" and e.get("fetch_status") == "OK"
              and e.get("verbatim_found") is True and e.get("timestamp", "") >= T0}
    check("C4_refetch_100pc", cited <= ok_ref, f"non re-vérifiées: {sorted(cited - ok_ref)[:40]}")

# ---------- annotations dans les livrables ----------
deliv = [p for p in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True)
         if os.path.isfile(p) and "/data/raw/" not in p and "/.git/" not in p]
annot_ids, annot_bad, texts, docxml, mdann = set(), [], {}, {}, {}

def scan(text, where):
    for m in ANNOT.finditer(text):
        url, ext, aid = m.groups()
        annot_ids.add(aid)
        if not url.startswith(("http://", "https://", "guide:l.", "file:", "calc:")) or len(ext.split()) > 25:
            annot_bad.append(f"{where}:{aid}")

for p in deliv:
    low = p.lower()
    if low.endswith(".docx"):
        z = zipfile.ZipFile(p)
        body = html.unescape(re.sub(r"<[^>]+>", "", z.read("word/document.xml").decode("utf-8")))
        texts[p] = body
        if "/paper/" in p.replace("\\", "/"):
            docxml[p] = z.read("word/document.xml").decode("utf-8")
        if "word/footnotes.xml" in z.namelist():
            fn = z.read("word/footnotes.xml").decode("utf-8")
            for f in re.findall(r"<w:footnote [^>]*>(.*?)</w:footnote>", fn, flags=re.S):
                scan(html.unescape(re.sub(r"<[^>]+>", "", f)), os.path.basename(p))
    elif low.endswith(".xlsx"):
        from openpyxl import load_workbook
        wb = load_workbook(p)
        for ws in wb.worksheets:
            for row in ws.iter_rows():
                for c in row:
                    if c.comment:
                        scan(c.comment.text, f"{os.path.basename(p)}!{ws.title}!{c.coordinate}")
    elif low.endswith(".pptx"):
        from pptx import Presentation
        for i, s in enumerate(Presentation(p).slides, 1):
            if s.has_notes_slide:
                scan(s.notes_slide.notes_text_frame.text, f"{os.path.basename(p)}#diapo{i}")
    elif low.endswith(".csv"):
        import csv as _csv
        with open(p, encoding="utf-8") as fh:
            rd = _csv.DictReader(fh)
            if rd.fieldnames and {"atom_id", "source_url", "verbatim"} <= set(rd.fieldnames):
                for r in rd:
                    scan(f'src: {r["source_url"]} | extrait: "{r["verbatim"]}" | atome: {r["atom_id"]}', os.path.basename(p))
    elif low.endswith((".md", ".html")) and not os.path.basename(p).startswith(("rapport_", "blocage_")):
        t = open(p, encoding="utf-8").read()
        texts[p] = t
        mdann[p] = t
        scan(t, os.path.basename(p))

log_ids = {k for k, v in latest.items() if v.get("kind") == "claim" and v.get("state") == "LOCKED"}
check("C5_annotations_egal_journal", annot_ids == log_ids,
      f"annotées sans VERIFIED: {sorted(annot_ids - log_ids)[:30]} | VERIFIED non annotées: {sorted(log_ids - annot_ids)[:30]}")
check("C6_annotations_bien_formees", not annot_bad, f"{annot_bad[:30]}")

# C7 — aucun PDF livré
pdfs = [p for p in deliv if p.lower().endswith(".pdf")]
check("C7_zero_pdf", not pdfs, f"{pdfs}")

# C8 — grille : 17 variables × 4 pays, cellule sourcée ou n/a documenté
g = os.path.join(ROOT, "data", "processed", "grille_comparative.xlsx")
if os.path.exists(g):
    from openpyxl import load_workbook
    ws = load_workbook(g)["grille"]
    VARS = ["A1", "A2", "A3", "A4", "A5", "B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "C1", "C2", "C3", "C4"]
    head = [str(ws.cell(1, j).value).strip() for j in range(2, 6)]
    rows = {str(ws.cell(i, 1).value).strip(): i for i in range(2, ws.max_row + 1)}
    cells_bad = []
    countries = {"P1": ["FR"], "P2": ["FR", "DE", "UK"]}.get(PHASE, ["FR", "DE", "UK", "NL"])
    for v in VARS:
        for j, cc in enumerate(["FR", "DE", "UK", "NL"], 2):
            if cc not in countries:
                continue
            c = ws.cell(rows.get(v, 1), j)
            val = "" if c.value is None else str(c.value).strip()
            if v not in rows or not val:
                cells_bad.append(f"{v}/{cc}:vide")
            elif val.lower().startswith("n/a"):
                if len(val) < 8:
                    cells_bad.append(f"{v}/{cc}:n/a sans raison")
            elif not (c.comment and "src:" in c.comment.text):
                cells_bad.append(f"{v}/{cc}:sans source")
    check("C8_grille_complete", head == ["FR", "DE", "UK", "NL"] and len(VARS) == 17 and not cells_bad, f"{cells_bad[:40]}")
elif PHASE not in ("P1",):
    check("C8_grille_complete", False, "grille absente")

# C9 — paper : chaque phrase chiffrée porte [A]/[B]/[C]
paper = os.path.join(ROOT, "paper", "T7_VC_Early_Stage_Comparative.docx")
if paper in texts:
    sent = re.split(r"(?<=[.!?])\s+", texts[paper])
    num = re.compile(r"\d[\d\s.,]*\s*(%|M€|Md€|€|M£|£|deals?|licornes?|startups?|fonds)", re.I)
    missing = [s[:80] for s in sent if num.search(s) and not re.search(r"\[(A|B|C)\]", s)]
    check("C9_tags_fiabilite", not missing, f"{missing[:15]}")

# C10 — aucune formulation molle dans les livrables
hits = []
for p, t in texts.items():
    low = t.lower()
    for a in ALLOWED:
        low = low.replace(a, "")
    for b in BANNED:
        if b in low:
            hits.append(f"{os.path.basename(p)}:{b}")
check("C10_zero_formulation_molle", not hits, f"{hits[:20]}")

# C11 — cohérence comptable journal ↔ livrables
check("C11_nb_locked_egal_nb_annotations", len(log_ids) == len(annot_ids), f"journal={len(log_ids)} annotations={len(annot_ids)}")

# C12 — registre _sources : toute URL web citée y figure ; classe A/B/C ; source hors liste = type d'éditeur LOCKED
if os.path.exists(g):
    from openpyxl import load_workbook
    wbs = load_workbook(g)
    reg_bad = []
    if "_sources" not in wbs.sheetnames:
        reg_bad.append("feuille _sources absente")
    else:
        ws = wbs["_sources"]
        hdr = [str(c.value).strip() if c.value else "" for c in ws[1]]
        need = ["url", "titre", "editeur", "type_editeur", "classe", "liste_guide", "atome_type_editeur", "atome_exigence", "date_acces"]
        miss = [h for h in need if h not in hdr]
        if miss:
            reg_bad.append(f"colonnes manquantes {miss}")
        else:
            ix = {h: hdr.index(h) for h in need}
            reg = {}
            for r in ws.iter_rows(min_row=2, values_only=True):
                if not r or not r[ix["url"]]:
                    continue
                d = {h: ("" if r[ix[h]] is None else str(r[ix[h]]).strip()) for h in need}
                reg[d["url"]] = d
                if d["classe"] not in ("A", "B", "C"):
                    reg_bad.append(f"{d['url']}: classe")
                if not re.fullmatch(r"E\d{3}", d["atome_exigence"]):
                    reg_bad.append(f"{d['url']}: atome_exigence")
                if d["liste_guide"] not in ("oui", "non"):
                    reg_bad.append(f"{d['url']}: liste_guide")
                if d["liste_guide"] == "non" and latest.get(d["atome_type_editeur"], {}).get("state") != "LOCKED":
                    reg_bad.append(f"{d['url']}: type d'éditeur non LOCKED")
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d["date_acces"]):
                    reg_bad.append(f"{d['url']}: date_acces")
            used = {v["source_url"] for v in latest.values() if v.get("kind") == "claim" and v.get("state") == "LOCKED"
                    and str(v.get("source_url", "")).startswith("http")}
            for u in sorted(used - set(reg)):
                reg_bad.append(f"URL citée absente du registre: {u}")
    check("C12_registre_sources", not reg_bad, f"{reg_bad[:30]}")

# C13 — une annotation par phrase : paper et annexes .docx (hors tableaux), .md annotés
import html as _html
SENT = re.compile(r"(?<=[.!?…⟧»])\s+(?=[A-ZÀ-ÖØ-Þ«\"(\[])")
naked = []

def sentences_ok(text, where):
    for snt in SENT.split(text):
        words = [x for x in snt.replace("⟦FN⟧", " ").split() if x.strip()]
        if len(words) >= 4 and "⟦FN⟧" not in snt:
            naked.append(f"{where}: {' '.join(words)[:90]}")

for p, xml in docxml.items():
    body = re.sub(r"<w:tbl>.*?</w:tbl>", "", xml, flags=re.S)
    for para in re.findall(r"<w:p[ >].*?</w:p>", body, flags=re.S):
        sty = re.search(r'<w:pStyle w:val="([^"]+)"', para)
        if sty and re.search(r"Heading|Titre|Title|Subtitle|TOC", sty.group(1), re.I):
            continue
        toks = []
        for m in re.finditer(r"<w:t(?: [^>]*)?>([^<]*)</w:t>|<w:footnoteReference[^>]*/>|<w:tab/>|<w:br/>", para):
            toks.append(_html.unescape(m.group(1)) if m.group(1) is not None else (" ⟦FN⟧" if "footnote" in m.group(0) else " "))
        txt = "".join(toks).strip()
        if txt:
            sentences_ok(txt, os.path.basename(p))

for p, t in mdann.items():
    t = t.split("\n## Sources")[0]
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    t = ANNOT_FULL.sub(" ⟦FN⟧", t)
    for line in t.split("\n"):
        ls = line.strip()
        if not ls or ls.startswith(("#", "|", "<!--")):
            continue
        sentences_ok(re.sub(r"^[-*+]\s+|^\d+\.\s+", "", ls), os.path.basename(p))
check("C13_une_source_par_phrase", not naked, f"{len(naked)} phrase(s) sans source : {naked[:15]}")

# C14 — texte LinkedIn publiable = dérivation mécanique du texte annoté
ann = os.path.join(ROOT, "outputs", "annonce_linkedin_annotee.md")
pub = os.path.join(ROOT, "outputs", "annonce_linkedin_a_publier.txt")
if os.path.exists(ann) or os.path.exists(pub):
    same = os.path.exists(ann) and os.path.exists(pub) and \
        strip_annotations(open(ann, encoding="utf-8").read()) == open(pub, encoding="utf-8").read()
    check("C14_linkedin_derive_sans_ajout", same, "le .txt doit être produit par : python3 autotest_t7.py --strip <annotee.md> <a_publier.txt>")

out = {"phase": PHASE, "t0": T0, "pass": not fails, "failed": fails, "checks": res}
json.dump(out, open(os.path.join(ROOT, "autotest_report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({"pass": not fails, "failed": fails}, ensure_ascii=False))
sys.exit(0 if not fails else 1)
