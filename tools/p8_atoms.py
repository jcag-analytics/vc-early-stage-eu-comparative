# -*- coding: utf-8 -*-
"""Atomes de la phase P8 — Annexe 4 (top deals early stage 2024-2025) et contrôle Pappers des entreprises françaises (E113).
Sources fetchées le 2026-12-11 depuis le shell (curl) : API Tech.eu Funding Explorer (CC BY 4.0) et API de suggestions Pappers.
Réponses brutes archivées : data/processed/deals/techeu_api/*.json et data/processed/deals/pappers/pappers_fr_2026-12-11.json.
Extrait (verbatim) d'une réponse JSON = paires champ valeur de l'enregistrement, guillemets retirés (format imposé : pas de « " »)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from p2_atoms import _r
from select_deals_p8 import select

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CC_NAME = {"FR": "France", "DE": "Allemagne", "UK": "Royaume-Uni", "NL": "Pays-Bas"}
API_DOC = "https://funding.tech.eu/api-docs"
TECHEU_T = "base de données d'une publication spécialisée (presse spécialisée tech européenne)"

# ---- type d'éditeur (H-22) : Tech.eu hors liste du guide -> classe C (presse spécialisée, guide l.211)
TYPE8 = [("E165.1", "Type d'éditeur : Tech.eu Funding Explorer, base de données ouverte de la publication spécialisée Tech.eu — presse spécialisée, classe C.",
          API_DOC, "A read-only JSON API over the Tech.eu Funding Explorer dataset", "C")]


def _fmt(r):
    return f"{r['amountEur']:,}".replace(",", " ")


def deal_atoms():
    """E101.n : top 20 par pays (Seed/Series A, ≤ 15 M€, confiance high) puis séries A > 15 M€ signalées (H-19)."""
    top, flagged = select()
    rows, n = [], 0
    for kind, src in (("top", top), ("signale", flagged)):
        for cc in ("FR", "DE", "UK", "NL"):
            for rank, r in enumerate(src[cc], 1):
                n += 1
                name = r["company"]["name"]
                verb = f"name {name} · stage {r['stage']} · date {r['date']} · amountEur {r['amountEur']}"
                assert len(verb.split()) <= 25 and '"' not in verb, verb
                claim = (f"Annexe 4 ({CC_NAME[cc]}) — {name} : tour {r['stage']} du {r['date']}, {_fmt(r)} € "
                         f"(montant converti au taux BCE du jour du tour par la source)"
                         + (" ; série A > 15 M€ signalée (H-19), hors classement." if kind == "signale" else "."))
                rows.append(dict(atom_id=f"E101.{n}", claim=claim, source_url=r["_src"], verbatim=verb, reliability="C",
                                 country=cc, cell=f"annexe4:{kind}:{cc}:{rank}", deal=r, kind=kind, rank=rank))
    return rows


# ---- E113 : entreprises françaises de l'Annexe 4 -> SIREN Pappers (correspondance : nom exact, statut Inscrit, ville/NAF cohérents)
PAPPERS_SIREN = {"AZmed": "841673601", "Cure51": "922435433", "Inbolt": "853337665", "Hubcycle": "820071843", "EverDye": "901979211",
                 "One Biosciences": "884033531", "Chipiron": "888822129", "Gladia": "909935736", "RDS": "882347958", "Raidium": "909501991",
                 "Kraaft": "847598117", "Memority": "920613478", "Probabl": "979093523", "Bitstack": "899125090", "Jow": "828508903",
                 "aive": "848706800"}
PAPPERS_UNV = {
    "Dust": ("aucune entrée Pappers au nom DUST ne correspond (dates de création et codes NAF incompatibles avec une société d'IA créée en 2023)",
             "identifier l'entité juridique de Dust (dust.tt) : mentions légales du site ou registre étranger"),
    "Arcads.ai": ("aucune entrée Pappers au nom ARCADS ne correspond ; la société exploitante n'est pas identifiable par le nom commercial",
                  "confirmer la raison sociale de l'éditeur d'Arcads.ai (mentions légales) puis relever son SIREN sur Pappers"),
    "Carbonfact": ("la recherche Pappers au nom CARBONFACT ne renvoie aucune entreprise",
                   "relever la raison sociale de Carbonfact (mentions légales ; entité possiblement de droit étranger)"),
    "Lago": ("aucune entrée Pappers au nom LAGO ne correspond (activités et sièges sans rapport avec un éditeur de logiciel de facturation)",
             "relever la raison sociale de Lago (getlago.com, mentions légales ; entité possiblement de droit étranger)"),
}


def pappers_atoms():
    P = json.load(open(os.path.join(ROOT, "data/processed/deals/pappers/pappers_fr_2026-12-11.json"), encoding="utf-8"))
    top, _ = select()
    names = [r["company"]["name"] for r in top["FR"]]
    rows, unv, n = [], [], 0
    for name in names:
        n += 1
        aid = f"E113.{n}"
        if name in PAPPERS_SIREN:
            siren = PAPPERS_SIREN[name]
            ent = [e for L in P[name]["response"].values() for e in L if e["siren"] == siren]
            assert ent, name
            e = ent[0]
            verb = f"siren {siren} · nom_entreprise {e['nom_entreprise']} · statut_rcs {e.get('statut_rcs')} · date_creation {e.get('date_creation')}"
            assert len(verb.split()) <= 25 and '"' not in verb, verb
            claim = (f"Entreprise française de l'Annexe 4 : {name} — {e['nom_entreprise']}, SIREN {siren}, "
                     f"siège {(e.get('siege') or {}).get('ville')} (fiche Pappers : https://www.pappers.fr/entreprise/{siren}).")
            rows.append(dict(atom_id=aid, claim=claim, source_url=P[name]["url"], verbatim=verb, reliability="B", country="FR",
                             cell=f"annexe4:pappers:{name}", name=name, siren=siren))
        else:
            motif, need = PAPPERS_UNV[name]
            unv.append((aid, f"Entreprise française de l'Annexe 4 : {name} — SIREN (Pappers/InfoGreffe).", motif, need, name))
    return rows, unv


def registry():
    R = {"TECHEUDOC": _r(API_DOC, "European startup funding API · Tech.eu Funding Explorer", "Tech.eu", TECHEU_T, "C", "non", "E165.1",
                         "E101", "en", "fetch outil web 2026-12-11", "WEB", "EU")}
    seen = set()
    for a in deal_atoms():
        u = a["source_url"]
        if u in seen:
            continue
        seen.add(u)
        R[f"TECHEU{len(seen):02d}"] = _r(u, f"Tech.eu Funding Explorer API — tours {a['deal']['stage']} {CC_NAME[a['country']]} 2024-2025",
                                          "Tech.eu", TECHEU_T, "C", "non", "E165.1", "E101", "en", "fetch curl 2026-12-11", "DATA", a["country"])
    for p in pappers_atoms()[0]:
        R[f"PAPPERS_{p['siren']}"] = _r(p["source_url"], f"Pappers — recherche « {p['name']} » (SIREN {p['siren']})", "Pappers",
                                         "plateforme de données d'entreprises (registres RCS/INSEE)", "B", "oui", "", "E113", "fr",
                                         "fetch curl 2026-12-11", "DATA", "FR")
    R["PORTFOLIO"] = _r("https://jcag-analytics.github.io/portfolio/", "Portfolio — Jean-Charles Adriaenssens-Gardes (jcag-analytics)",
                        "jcag-analytics (auteur)", "site personnel de l'auteur", "C", "oui", "", "E248", "fr", "fetch curl 2026-12-11", "WEB", "FR")
    for k in R:
        R[k]["date_acces"] = "2026-12-11"
    return R


R8 = registry()

if __name__ == "__main__":
    d = deal_atoms(); p, u = pappers_atoms()
    print(len(d), "deals |", sum(a["kind"] == "top" for a in d), "top |", len(p), "pappers |", len(u), "UNV |", len(R8), "registre")
