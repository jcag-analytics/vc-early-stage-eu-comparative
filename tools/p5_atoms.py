# -*- coding: utf-8 -*-
"""Atomes de la phase P5 (Parties II.C Royaume-Uni et II.D Pays-Bas, graphiques fig05-fig08) — consignés après fetch réel
(outil web fetch) le 2026-12-10. Décision utilisateur D-2026-12-10-GRAPH appliquée aux graphiques UK et NL."""
from p2_atoms import _r

SC = "stored copy (date non communiquée)"
R5 = {
 "SBET22N": _r("https://www.british-business-bank.co.uk/news-and-events/news/equity-investment-smaller-uk-businesses-hit-record-ps181-billion-last-year",
   "Equity investment in smaller UK businesses hit a record £18.1 billion last year (Small Business Equity Tracker 2022)", "British Business Bank",
   "organisme public national (banque de développement)", "A", "oui", "", "E128", "en", SC, "PRESS", "UK"),
 "SBET23N": _r("https://www.british-business-bank.co.uk/news-and-events/news/uk-small-business-equity-investment-declined-11-in-2022-driven-by-a-downturn-in-market-conditions-in-second-half-of-the-year-as-ongoing-market-challenges-continue-into-2023",
   "UK small business equity investment declined 11% in 2022 (Small Business Equity Tracker 2023)", "British Business Bank",
   "organisme public national (banque de développement)", "A", "oui", "", "E128", "en", SC, "PRESS", "UK"),
 "SBET24": _r("https://british-business-bank.co.uk/about/research-and-publications/small-business-equity-tracker-2024",
   "Small Business Equity Tracker 2024", "British Business Bank", "organisme public national (banque de développement)", "A", "oui", "", "E128", "en",
   SC, "RPRT", "UK"),
 "SBET25": _r("https://www.british-business-bank.co.uk/about-research-and-publications/small-business-equity-tracker-2025",
   "Small Business Equity Tracker 2025", "British Business Bank", "organisme public national (banque de développement)", "A", "oui", "", "E128", "en",
   SC, "RPRT", "UK"),
 "INLSODT26": _r("https://invest-nl.nl/en/news/state-of-dutch-tech-2026-ready-for-scaling-to-global-size",
   "State of Dutch Tech 2026: ready for scaling up to a global level (Invest-NL, 11/02/2026)", "Invest-NL",
   "institution nationale de promotion (organisme public national)", "A", "non", "E163.13", "E190", "en", SC, "PRESS", "NL"),
}

NC_BBB = dict(stages_included="tous stades (equity des petites entreprises, Beauhurst) ; GBP ; valeur de première publication", conform_1_3=False)
V5 = [
 ("E189.1", ("annuelUK", "B1", "2021"), "SBET22N", "BBB : 18,1 Md£ d'equity levés par les petites entreprises en 2021 (+88 %) — tous stades.",
  "Equity investment in the UK's smaller businesses increased by 88% in 2021 to £18.1 billion compared to the previous year", NC_BBB),
 ("E189.2", ("annuelUK", "B1", "2022"), "SBET23N", "BBB : 16,7 Md£ en 2022 (-11 %) — tous stades.",
  "The total value of equity investment in the UK’s small businesses declined by 11% to £16.7 billion in 2022", NC_BBB),
 ("E189.3", ("annuelUK", "B1", "2023"), "SBET24", "BBB : 8,8 Md£ en 2023 (-48 %) — tous stades.",
  "After a strong year in 2022, equity investment in UK smaller businesses declined by 48% to £8.8bn in 2023.", NC_BBB),
 ("E189.4", ("annuelUK", "B1", "2024"), "SBET25", "BBB : 10,8 Md£ en 2024 (-2,5 %) — tous stades.",
  "Equity investment in smaller businesses declined by 2.5% to £10.8 billion in 2024.", NC_BBB),
 ("E189.5", ("grilleUK", "B4"), "SBET26", "BBB : record de 5,4 Md£ investis dans les entreprises d'IA en 2025 — tous stades.",
  "Investment into AI companies reached a record high of £5.4 billion in 2025", dict(stages_included="tous stades ; GBP", conform_1_3=False)),
 ("E189.6", ("grilleUK", "B4"), "SBET26", "BBB : l'IA représente 44 % des montants et 26 % des deals des petites entreprises en 2025 — tous stades.",
  "accounting for 44% of total investment into smaller businesses and 26% of deals.", dict(stages_included="tous stades", conform_1_3=False)),
 ("E189.7", ("grilleUK", "B5"), "SBET22N", "BBB 2021 : des investisseurs étrangers ont participé à des deals pour 13,5 Md£ — participation, pas siège du lead.",
  "Overseas investors were involved in equity deals to the value of £13.5 billion",
  dict(stages_included="tous stades ; GBP", conform_1_3=False, origin_basis="participation d'investisseurs étrangers aux deals (valeur des deals) ; ni siège du lead ni localisation du fonds")),
 ("E190.1", ("annuelNL", "B1", "2025"), "INLSODT26", "Techleap (State of Dutch Tech 2026) : 2,64 Md€ investis en 2025 — tous stades.",
  "With 11,301 active tech companies and € 2.64 billion in investments in 2025, the Netherlands has a solid foundation.",
  dict(stages_included="tous stades (données Dealroom) ; valeur de première publication", conform_1_3=False)),
 ("E190.2", ("grilleNL", "B5"), "TLSODT", "Techleap : dans les tours de 50 à 100 M€, la part européenne passe de 25 % à 68 % (2023 → 2024).",
  "In the breakout VC segment (€50M-€100M), European investments rose significantly from 25% to 68%,",
  dict(stages_included="tours de 50 à 100 M€ (hors early stage)", conform_1_3=False,
       origin_basis="part du volume par origine des investisseurs ; ni siège du lead ni localisation du fonds")),
 ("E190.3", ("grilleNL", "B5"), "TLSODT", "Techleap : dans le même segment, la part néerlandaise passe de 61 % à 15 % (2023 → 2024).",
  "while domestic Dutch investments declined from 61% to just 15%.",
  dict(stages_included="tours de 50 à 100 M€ (hors early stage)", conform_1_3=False,
       origin_basis="part du volume par origine des investisseurs ; ni siège du lead ni localisation du fonds")),
]

# Taux BCE complémentaires (Bundesbank, bloc Annual averages) : (id, année, EUR->GBP, EUR->USD, extrait)
FX5 = [
 ("E021.7", "2022", 0.85276, 1.0530, "2022 57.314 – 1.4512 17.2086 1.0047 36.856 17.4088 0.85276 1.0530"),
 ("E021.8", "2023", 0.86979, 1.0813, "2023 60.163 – 1.4523 19.9551 0.9718 37.631 25.7597 0.86979 1.0813"),
]
# Conversions (H-21) : (id, cible, entrées, montant M£, année du taux, libellé)
CONV5 = [
 ("E021.32", ("annuelUK", "B1", "2021"), ["E189.1"], 18100, "2021", "BBB 2021 : 18,1 Md£ (non conforme 1.3)"),
 ("E021.33", ("annuelUK", "B1", "2022"), ["E189.2"], 16700, "2022", "BBB 2022 : 16,7 Md£ (non conforme 1.3)"),
 ("E021.34", ("annuelUK", "B1", "2023"), ["E189.3"], 8800, "2023", "BBB 2023 : 8,8 Md£ (non conforme 1.3)"),
 ("E021.35", ("annuelUK", "B1", "2024"), ["E189.4"], 10800, "2024", "BBB 2024 : 10,8 Md£ (non conforme 1.3)"),
 ("E021.36", ("grilleUK", "B4"), ["E189.5"], 5400, "2025", "BBB 2025 : IA 5,4 Md£ (non conforme 1.3)"),
 ("E021.37", ("grilleUK", "B5"), ["E189.7"], 13500, "2021", "BBB 2021 : deals avec investisseurs étrangers 13,5 Md£ (non conforme 1.3)"),
]
# Part en % (H-21) : (id, cible, entrées, numérateur, dénominateur, affirmation)
PCT5 = [("E189.21", ("grilleUK", "B5"), ["E189.7", "E189.1"], 13500, 18100,
         "Part (H-21) : les deals avec participation d'investisseurs étrangers représentent 74,6 % de la valeur investie en 2021 (13,5 / 18,1 Md£).")]

CALC5 = [
 ("E189.20", ("paper",), ["E048.21", "E048.22", "E049.21"], "B1-B8(UK) = n/a ⇐ E048.21 tous stades ∧ E048.22 growth inclus ∧ E049.21 stade d'entreprise",
  "Aucune série britannique publiée n'isole pre-seed, seed et série A : B1 à B8 sont en n/a."),
 ("E189.22", ("paper",), ["E056.21", "E059.21", "E062.21"], "C4(UK) = n/a ; instruments recensés = LP (E056.21), co-investissement (E059.21), matching (E062.21)",
  "Aucune garantie publique sur les fonds propres n'est recensée au Royaume-Uni."),
 ("E189.23", ("paper",), ["E030.21", "E033.21", "E056.21", "E047.21"], "A1(UK) = BBB (E030.21) ∧ filiales (E033.21, E047.21) ∧ LP (E056.21)",
  "Le modèle britannique repose sur une banque publique de développement agissant par filiales comme LP et co-investisseur."),
 ("E189.24", ("paper",), ["E039.21", "E041.21", "E037.21", "E017.1"], "incitations early stage = EIS, SEIS (E039.21, E041.21) ∧ cible FF:B ≥ 20 M£ > ~15 M€ (E037.21, E017.1)",
  "Les incitations early stage britanniques passent par l'impôt de l'investisseur ; Future Fund: Breakthrough cible des tours au-delà du seuil."),
 ("E189.25", ("paper",), ["E049.21", "E048.22"], "stade d'entreprise (E049.21) ∧ growth inclus (E048.22) ⇒ structure early stage non isolable",
  "La structure early stage britannique au sens du guide n'est pas isolable."),
 ("E190.20", ("paper",), ["E048.31", "E048.32"], "B1-B8(NL) = n/a ⇐ E048.31 tous stades ∧ E048.32 variation sans niveau",
  "Aucune série néerlandaise publiée n'isole pre-seed, seed et série A : B1 à B8 sont en n/a."),
 ("E190.21", ("paper",), ["E031.31", "E033.31", "E059.31", "E056.31"], "A1(NL) = Invest-NL créée 2019 (E031.31) ∧ direct + fonds (E033.31) ∧ co-investissement DTF (E059.31) ∧ DFF avec l'EIF (E056.31)",
  "Le modèle néerlandais repose sur une institution publique récente combinant direct, co-investissement et fonds de fonds."),
 ("E190.22", ("paper",), ["E038.31", "E062.31", "E041.32"], "early stage(NL) = matching Seed Capital (E038.31, E062.31) ∧ WBSO starters (E041.32)",
  "Les instruments early stage néerlandais reposent sur le matching Seed Capital et sur la WBSO."),
 ("E190.23", ("paper",), ["E048.31", "E049.31"], "séries tous stades (E048.31) ∨ trimestrielles (E049.31) ⇒ structure early stage non isolable",
  "La structure early stage néerlandaise au sens du guide n'est pas isolable."),
]

FIG5 = [
 ("E191.1", "fig05", "fig05 UK B1 BBB tous stades 2021-2025 M€ premiere publication",
  "Figure 5 : equity levée par les petites entreprises britanniques, tous stades, 2021-2025, en M€ (BBB), non conforme 1.3."),
 ("E191.2", "fig06", "fig06 UK B4 BBB part de l IA 2025 %",
  "Figure 6 : part de l'IA dans les montants et les deals des petites entreprises britanniques en 2025 (BBB), non conforme 1.3."),
 ("E191.3", "fig07", "fig07 NL B1 Techleap Dealroom tous stades 2024-2025 M€ premiere publication",
  "Figure 7 : VC levé aux Pays-Bas, tous stades, 2024-2025, en M€ (Techleap/Dealroom), non conforme 1.3."),
 ("E191.4", "fig08", "fig08 NL B5 Techleap origine des investisseurs tours 50-100 M€ 2023-2024 %",
  "Figure 8 : part du volume des tours de 50 à 100 M€ par origine des investisseurs aux Pays-Bas, 2023 et 2024 (Techleap), non conforme 1.3."),
]
