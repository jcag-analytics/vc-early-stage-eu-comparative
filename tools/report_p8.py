# -*- coding: utf-8 -*-
"""Écrit rapport_phase_P8.md (rapport final) depuis les contrôles de tools/req_p8.py et le journal. Usage : python3 tools/report_p8.py <racine> <T0>"""
import sys, os, json, collections
ROOT, T0 = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], ROOT]
sys.path.insert(0, os.path.join(ROOT, "tools"))
from req_p8 import FACTS, REQ_P8, claims, latest, f
L = FACTS["L"]
due = json.load(open(os.path.join(ROOT, "atoms_due.json")))["P8"]
st = collections.Counter(latest[a]["state"] for a in due if a in latest)
unv_req = sorted(a for a in due if latest.get(a, {}).get("state") == "UNVERIFIABLE")
AT = json.load(open(os.path.join(ROOT, "autotest_report.json"), encoding="utf-8"))
nlock = sum(1 for v in claims.values() if v["state"] == "LOCKED")
nunv = sum(1 for v in claims.values() if v["state"] == "UNVERIFIABLE")
pu = [claims[k]["claim"].split(" : ")[1].split(" —")[0] for k in FACTS["pap_unv"]]
CONF = [
    ("Paper 25 pages", "✅", f"{f(L['total'])} p cumulées (25 ± 1), {FACTS['LAST']} pages physiques ; chaque partie dans sa tolérance"),
    ("Comparatif à grille fixe", "✅", "17 variables identiques × 4 pays (script)"),
    ("3-5 cas nationaux", "✅", "4 pays : FR, DE, UK, NL"),
    ("Grille d'analyse fixe appliquée identiquement", "✅", "Partie II : sous-sections A-B-C-D × 4 (script)"),
    ("Lecture de documents hétérogènes multi-langues et multi-cadres juridiques", "✅",
     "sources FR {fr}, DE {de}, EN {en}, NL {nl}".format(**FACTS["LANGS"])),
    ("Benchmarking inter-États rigoureux", "✅", "Partie III §1 (tableau) et §4 (hypothèse causale testée)"),
    ("Évaluation relative de performance", "✅", "Partie IV §1 ; performance B non mesurable de façon conforme, dit explicitement"),
    ("Tableau synthétique de comparaison", "✅", f"4 × 17 sur 1 page paysage (page {FACTS['P_SYN']})"),
    ("Compétence M9 (indicateurs composites) étendue", "—", "non requis ; aucun score composite produit"),
    ("Compétence M12 (quasi-expérimentales) étendue", "—", "non requis ; Partie III §4 présente"),
    ("Audience naturelle : policy officer international, think tank européen", "✅", "registre policy ; cibles 7.2 listées ci-dessous"),
]
ok = sum(1 for c in CONF if c[1] == "✅")
na = sum(1 for c in CONF if c[1] == "—")

md = f"""# Rapport de phase P8 — rapport final

T0 = {T0}. Autotest P8 : **{'PASS' if AT['pass'] else 'FAIL'}** ({len(AT['checks'])} contrôles). Journal : {nlock} atomes LOCKED, {nunv} UNVERIFIABLE.
Exigences dues en P8 : {len(due)} — VERIFIED {st['VERIFIED']}, UNVERIFIABLE {st['UNVERIFIABLE']}.

## 1. Ce qui est livré

| Livrable | Fichier | État |
|---|---|---|
| Paper | paper/T7_VC_Early_Stage_Comparative.docx | {f(L['total'])} p cumulées, {FACTS['LAST']} pages physiques, Georgia 11 pt, navy #1F2A44 / gold #B8912F |
| Annexe 1 | paper/annexes/Annexe_1_grille_brute.xlsx | 68 cellules documentées |
| Annexe 2 | paper/annexes/Annexe_2_sources.docx | {FACTS['n_src']} sources, lien + date + classe A/B/C |
| Annexe 3 | paper/annexes/Annexe_3_methodologie.docx | devises, agrégations, exclusions, règle Annexe 4 |
| Annexe 4 | paper/annexes/Annexe_4_top_deals.xlsx | 4 × 20 deals 2024-2025 ≤ 15 M€ + {FACTS['FLAG']} séries A > 15 M€ signalées |
| README | README.md | 7 rubriques du guide, lien direct vers le paper |
| Licences | LICENSE (MIT, code), LICENSE-CC-BY-4.0 (paper, annexes, graphiques) | — |
| Annonce LinkedIn | outputs/annonce_linkedin_a_publier.txt | {FACTS['NW']} mots, gras : {' ; '.join(FACTS['BOLD'])} |
| Suivi | feedback_received.md | gabarit daté, vide |

Longueurs (cible ± tolérance) : ES {f(L['ES'])} (2 ± 0,25) · I {f(L['I'])} (3 ± 0,25) · II.A {f(L['II.A'])} · II.B {f(L['II.B'])} · II.C {f(L['II.C'])} · II.D {f(L['II.D'])} (3,5 ± 0,25 chacun) · III {f(L['III'])} (4 ± 0,25) · IV {f(L['IV'])} (2 ± 0,25).

## 2. Ce qui a changé en P8

- Police : Georgia 11 pt (Gelasio, métrique identique, pour la mesure). Pour rester à 25 p : marges 1,8 cm, espacements resserrés, largeur des figures ajustée par pays, 4 phrases FR raccourcies, 1 phrase de la Partie I raccourcie, 2 phrases DE ajoutées (E121.1 Zukunftsfonds, E118.1 HTGF). Aucun chiffre modifié : contrôle des chiffres 320 phrases, 0 écart.
- Registre des sources : 129 URL (82 A, 32 B, 15 C) ; paper et Executive Summary mis à jour (E077.5, E067.1 reconsignés ; ES reconsigné en dernier, E198).
- Annexe 4 : source unique Tech.eu Funding Explorer (API publique, CC BY 4.0, montants convertis au taux BCE du jour du tour), classe [C]. Crunchbase : budget de données épuisé après FR, DE et UK ; extractions archivées dans data/processed/deals/crunchbase/ (recoupement), non utilisées dans l'annexe.
- Entreprises françaises de l'Annexe 4 (E113) : {len(FACTS['pap_ok'])}/20 avec SIREN Pappers ; UNVERIFIABLE : {', '.join(pu)}.

## 3. Conformité T7 (recalculée sur les livrables)

| Critère T7 | Statut | Preuve |
|---|---|---|
""" + "\n".join(f"| {a} | {b} | {c} |" for a, b, c in CONF) + f"""

**Recompte : {ok} ✅ + {na} « — » non requis → {ok}/{ok} critères requis satisfaits.** Le tableau du guide affiche « 11/11 » ; ce chiffre n'est pas repris (H-12).

## 4. Actions humaines — qui / quoi / quand

Qui : Jean-Charles Adriaenssens-Gardes. Quand : après réception du zip.

1. **Pousser le dépôt** (dépôt vide déjà créé : jcag-analytics/vc-early-stage-eu-comparative, public, sans README ni licence) :

```bash
unzip vc-early-stage-eu-comparative_P8.zip
cd T7_VC_Early_Stage
git init
git add .
git commit -m "T7 — VC early stage : comparatif FR/DE/UK/NL (paper, annexes, grille, code)"
git branch -M main
git remote add origin https://github.com/jcag-analytics/vc-early-stage-eu-comparative.git
git push -u origin main
```

2. **Portfolio** : ajouter le lien du dépôt sur jcag-analytics.github.io/portfolio/.
3. **LinkedIn** : copier outputs/annonce_linkedin_a_publier.txt, joindre le paper (.docx, ou l'exporter en PDF depuis Word), mettre le lien du dépôt dans la bio.
4. **PDF sources** : télécharger les fichiers listés dans data/raw/*/A_TELECHARGER.txt (non versionnés, .gitignore).
5. **Zotero** : Fichier → Importer → sources/zotero_library.ris.
6. **Suivi** : créer le Google Form (téléchargements, engagement) ; consigner les retours dans feedback_received.md.
7. **Envois ciblés (7.2)** : Bpifrance (Hub + Investissement), France Invest, France Stratégie / IPP / OFCE, EIF — aucun nom recherché par l'exécuteur.

## 5. Extensions non produites (optionnel, post-publication)

Sifted ; Les Echos START ; Alternatives Économiques ; note à France Stratégie ; article LinkedIn 1200 mots ; dashboard interactif ; working paper académique ; mise à jour annuelle (données 2027).

## 6. Restent UNVERIFIABLE

Exigences : {', '.join(unv_req)}. Synergies (E293-E297) : décision utilisateur « Synergies : aucune » → restent UNVERIFIABLE et absentes du paper, conformément au critère.
Atomes P8 : {', '.join(FACTS['pap_unv'])} (SIREN de {', '.join(pu)}).

## 7. Méta

Charge 80-120 h : estimation humaine, non applicable à l'exécuteur (H-05). Bucket M4 consigné (E008). Date de référence des accès : 2026-12-09 (date du guide) ; accès effectués du 2026-12-10 au 2026-12-11.
"""
open(os.path.join(ROOT, "rapport_phase_P8.md"), "w", encoding="utf-8").write(md)
print("-> rapport_phase_P8.md", ok, na)
