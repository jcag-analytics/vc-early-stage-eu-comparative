# -*- coding: utf-8 -*-
"""Atomes de la phase P4 (Parties II.A France et II.B Allemagne, graphiques fig01-fig04) — consignés après fetch réel
(outil web fetch) le 2026-12-10. Décision utilisateur D-2026-12-10-GRAPH : les graphiques tracent les meilleures séries
disponibles, titrées « non conforme 1.3 », sans superposition entre pays.
Cibles : ("grille"|"grilleDE", "B4") | ("annuel"|"annuelDE", var, année) | ("sources", clé, champ) | ("methodo", clé) | ("paper",)"""
from p2_atoms import _r

SC = "stored copy (date non communiquée)"
R4 = {
 "EYN22": _r("https://www.ey.com/fr_fr/newsroom/2023/01/barometre-ey-du-capital-risque-2022-une-annee-contrastee",
   "Baromètre EY du capital-risque 2022 : une année contrastée (communiqué, 16/01/2023)", "EY", "cabinet d'audit", "B", "oui", "", "E106", "fr",
   "2026-10-24 09:31 UTC", "PRESS", "FR"),
 "EYN23": _r("https://www.ey.com/fr_fr/newsroom/2024/01/barometre-ey-du-capital-risque-2023-une-annee-charniere",
   "Baromètre EY du capital-risque 2023 : une année charnière (communiqué, 10/01/2024)", "EY", "cabinet d'audit", "B", "oui", "", "E106", "fr",
   "2026-11-22 15:44 UTC", "PRESS", "FR"),
 "EYN24": _r("https://www.ey.com/fr_fr/newsroom/2024/12/barometre-ey-du-capital-risque-2024---la-french-tech-face-au-def",
   "Baromètre EY du capital risque 2024 : la French Tech face au défi (communiqué)", "EY", "cabinet d'audit", "B", "oui", "", "E106", "fr",
   "2026-11-19 21:29 UTC", "PRESS", "FR"),
 "KFWDASH": _r("https://www.kfw.de/PDF/Download-Center/Konzernthemen/Research/PDF-Dokumente-Dashboard/KfW-VC-Dashboard-Q4-2025_EN.pdf",
   "KfW Research — Dashboard VC Market Q4 2025 (données Dealroom.co, état au 05.01.2026)", "KfW Research (groupe KfW)",
   "service d'études d'une banque publique de développement (organisme public national)", "A", "non", "E163.14", "E185", "en", SC, "RPRT", "DE"),
}

NC_FR = dict(stages_included="tous stades (EY : capital-risque < 100 M€ + growth equity > 100 M€)", conform_1_3=False)
NC_SECT = dict(stages_included="tous stades (montants par secteur EY)", conform_1_3=False)
NC_KFW = lambda s: dict(stages_included=s, conform_1_3=False)

V4 = [
 # ---- France : série B1 tous stades (EY) et secteurs (B4)
 ("E184.1", ("annuel", "B1", "2022"), "EYN22", "EY : 13,5 Md€ levés par les start-up françaises en 2022 pour 735 opérations — tous stades.",
  "En 2022, 13,5 milliards d’euros ont été levés pour 735 opérations", NC_FR),
 ("E184.2", ("annuel", "B1", "2023"), "EYN23", "EY : 8,3 Md€ levés en 2023 pour 715 opérations — tous stades.",
  "En 2023, 8,3 milliards d’euros ont été levés pour 715 opérations", NC_FR),
 ("E184.3", ("annuel", "B1", "2024"), "EYN24", "EY : 7,8 Md€ levés en 2024 par 723 sociétés — tous stades.",
  "En 2024, 723 sociétés de la French Tech ont levé 7,8 Md€ soit une baisse en valeur de 7 % et une quasi-stagnation en volume.", NC_FR),
 ("E184.4", ("grille", "B4"), "EY25", "EY 2025 : greentech environ 1 Md€ (-46 %) — tous stades.", "un milliard d'euros (-46 %) pour la Greentech", NC_SECT),
 ("E184.5", ("grille", "B4"), "EYN24", "EY 2024 : logiciels 3 Md€ — tous stades.",
  "le secteur des logiciels retrouve la 1ère place du podium avec des montants levés de 3 Md€", NC_SECT),
 ("E184.6", ("grille", "B4"), "EYN24", "EY 2024 : greentech 1,9 Md€ — tous stades.", "Les Greentech se placent en deuxième position avec 1,9 Md€", NC_SECT),
 ("E184.7", ("grille", "B4"), "EYN24", "EY 2024 : fintech 840 M€ — tous stades.", "Enfin les fintech font un retour en force avec 840 M€", NC_SECT),
 ("E184.8", ("grille", "B4"), "EYN24", "EY 2024 : life sciences 811 M€ et services internet 535 M€ — tous stades.",
  "observent tous deux une baisse des montants levés avec respectivement 811 M€ (-17 %) et 535 M€ (-38 %).", NC_SECT),
 ("E184.9", ("annuel", "B1", "2025"), "EY25", "EY 2025 : le capital-risque recense toutes les opérations inférieures à 100 M€.",
  "Le capital-risque recense toutes les opérations inférieures à 100 M€.", dict(stages_included="définition EY : seuil de taille 100 M€", conform_1_3=False)),
 # ---- Allemagne : KfW Research (Dealroom)
 ("E163.14", ("sources", "KFWDASH", "type"), "KFWDASH", "Type d'éditeur : KfW Research, service d'études du groupe KfW (banque publique de développement) — organisme public national.",
  "KfW Research – Dashboard VC Market Q4 2025"),
 ("E185.1", ("sources", "KFWDASH", "titre"), "KFWDASH", "Les graphiques du tableau de bord KfW reposent sur Dealroom.co (état au 05.01.2026).",
  "Source: Dealroom.co, KfW Research (as at: 05.01.2026)."),
 ("E185.2", ("methodo", "FIG_DE"), "KFWDASH", "Annexe I du tableau de bord KfW : colonnes T1 à T4 2025, puis années 2021 à 2025.",
  "2025 2025 2025 2025 2021 2022 2023 2024 2025"),
 ("E185.3", ("annuelDE", "B1", "2025"), "KFWDASH", "KfW/Dealroom : volume seed (angels et seed) de 985, 1 158, 847, 907 et 844 M€ de 2021 à 2025.",
  "Seed 162 224 230 227 985 1,158 847 907 844", NC_KFW("phase seed (angel + seed) seulement, sans pre-seed distinct ni série A")),
 ("E185.4", ("annuelDE", "B1", "2025"), "KFWDASH", "KfW/Dealroom : phase start-up (séries A et B, early VC) de 6 544, 4 206, 2 967, 3 139 et 2 811 M€ de 2021 à 2025.",
  "Start-up 813 805 508 684 6,544 4,206 2,967 3,139 2,811", NC_KFW("phase start-up = séries A et B + early VC (série B incluse)")),
 ("E185.5", ("annuelDE", "B1", "2025"), "KFWDASH", "KfW/Dealroom : phase scale-up (séries C+, growth, late VC) de 11 240, 5 286, 3 241, 3 431 et 3 538 M€ de 2021 à 2025.",
  "Scale-up 648 1,383 467 1,040 11,240 5,286 3,241 3,431 3,538", NC_KFW("phase scale-up = séries C+, growth, late VC (hors early stage)")),
 ("E185.6", ("annuelDE", "B1", "2025"), "KFWDASH", "Définition KfW : la phase seed regroupe angels et seed.",
  "The following financing stages/occasions are counted as venture capital deals: Angel and seed (phase: 'seed'),", NC_KFW("définition de phase")),
 ("E185.7", ("annuelDE", "B1", "2025"), "KFWDASH", "Définition KfW : la phase start-up regroupe séries A, séries B et early VC.",
  "Series A / Round 1, Series B / Round 2 and early VC (phase: 'start-up'),", NC_KFW("définition de phase (série B incluse)")),
 ("E185.8", ("grilleDE", "B5"), "KFWDASH", "KfW : les investisseurs américains apportent 26 % des fonds en 2025 — localisation des investisseurs, pas siège du lead.",
  "US investors took a similar share as in the years 2022 and 2023, with 26% for the year as a whole,",
  dict(stages_included="tous stades", conform_1_3=False, origin_basis="localisation de tous les investisseurs participants (volume) ; ni siège du lead ni localisation du fonds")),
 ("E185.9", ("grilleDE", "B5"), "KFWDASH", "KfW : près d'un tiers des fonds viennent d'investisseurs domestiques en 2025.",
  "Almost one third of funds came from domestic investors in 2025.",
  dict(stages_included="tous stades", conform_1_3=False, origin_basis="localisation de tous les investisseurs participants (volume) ; ni siège du lead ni localisation du fonds")),
 ("E185.10", ("grilleDE", "B4"), "KFWDASH", "KfW : santé, 13 %, 14 %, 13 %, 15 % et 18 % des deals de 2021 à 2025.", "Health 112 76 39 30 13 % 14 % 13 % 15 % 18 %",
  NC_KFW("tous stades ; part du nombre de deals, pas du volume")),
 ("E185.11", ("grilleDE", "B4"), "KFWDASH", "KfW : énergie, 14 %, 11 %, 12 %, 11 % et 10 % des deals de 2021 à 2025.", "Energy 55 56 25 10 14 % 11 % 12 % 11 % 10 %",
  NC_KFW("tous stades ; part du nombre de deals, pas du volume")),
 ("E185.12", ("grilleDE", "B4"), "KFWDASH", "KfW : fintech, 10 %, 9 %, 10 %, 10 % et 10 % des deals de 2021 à 2025.", "Fintech 46 52 30 14 10 % 9 % 10 % 10 % 10 %",
  NC_KFW("tous stades ; part du nombre de deals, pas du volume")),
 ("E185.13", ("grilleDE", "B4"), "KFWDASH", "KfW : logiciels d'entreprise, 7 %, 8 %, 12 %, 10 % et 13 % des deals de 2021 à 2025.",
  "Enterprise Software 58 59 49 18 7 % 8 % 12 % 10 % 13 %", NC_KFW("tous stades ; part du nombre de deals, pas du volume")),
 ("E185.14", ("grilleDE", "B4"), "KFWDASH", "KfW : transport, 8 %, 8 %, 8 %, 7 % et 7 % des deals de 2021 à 2025.", "Transportation 50 29 20 9 8 % 8 % 8 % 7 % 7 %",
  NC_KFW("tous stades ; part du nombre de deals, pas du volume")),
 ("E185.15", ("grilleDE", "B4"), "KFWDASH", "Les parts sectorielles de l'annexe II du tableau KfW sont des parts du nombre de deals.", "Share of deals (%)",
  NC_KFW("définition de la mesure")),
]

# Atomes d'analyse (H-21, H-23) : relation énoncée en formule, entrées LOCKED. (id, cible, entrées, formule, affirmation)
CALC4 = [
 ("E184.20", ("paper",), ["E048.1", "E048.2"], "B1-B8(FR) = n/a ⇐ E048.1 tous stades ∧ E048.2 growth inclus",
  "Aucune série française publiée n'isole pre-seed, seed et série A : B1 à B8 sont en n/a."),
 ("E184.21", ("paper",), ["E030.1", "E033.1", "E181.1", "E047.2"], "A1(FR) = Bpifrance ∧ structure mixte (E033.1, E181.1) ∧ opérateur France 2030 (E047.2)",
  "Le modèle français repose sur un opérateur public unique qui cumule direct, fonds de fonds et distribution de France 2030."),
 ("E184.22", ("paper",), ["E037.1", "E037.2", "E057.1", "E061.1"], "cibles(FR) ⊇ {pre-seed (E037.1), série A (E037.2), amorçage (E057.1, E061.1)}",
  "Les instruments publics français ciblent explicitement pre-seed, amorçage et série A."),
 ("E184.23", ("paper",), ["E062.1", "E048.2"], "levier documenté (E062.1) ∧ structure early stage non isolable (E048.2)",
  "Le levier public est documenté mais la structure early stage résultante n'est pas mesurable."),
 ("E185.20", ("paper",), ["E185.7", "E126.2"], "B1-B8(DE) = n/a ⇐ start-up = A + B (E185.7) ∧ BVK inclut Later Stage (E126.2)",
  "Aucune série allemande publiée n'isole pre-seed, seed et série A : B1 à B8 sont en n/a."),
 ("E185.21", ("paper",), ["E030.11", "E034.11", "E056.11", "E035.11"], "A1(DE) = KfW Capital (E030.11) ∧ mandat fédéral (E034.11) ∧ LP de 153 fonds (E056.11) ∧ Zukunftsfonds (E035.11)",
  "Le modèle allemand repose sur un investisseur public agissant surtout comme LP, sur mandat fédéral, adossé au Zukunftsfonds."),
 ("E185.22", ("paper",), ["E059.12", "E062.11"], "amorçage direct = HTGF (E059.12) ∧ levier fonds = 4,8 × (E062.11)",
  "L'amorçage public direct passe par le HTGF et le levier recherché sur les fonds est de 4,8 fois l'apport."),
 ("E185.23", ("paper",), ["E185.7", "E126.2"], "série A non séparable de la série B (E185.7) ∧ BVK Later Stage inclus (E126.2) ⇒ structure early stage non isolable",
  "La structure early stage allemande au sens du guide ne peut pas être isolée."),
]

# Légendes de figures (source interne file:) : (id, figure, série = extrait, affirmation)
FIG4 = [
 ("E186.1", "fig01", "fig01 FR B1 EY tous stades 2022-2025 M€",
  "Figure 1 : montants levés par les start-up françaises, tous stades, 2022-2025 (EY), non conforme 1.3."),
 ("E186.2", "fig02", "fig02 FR B4 EY montants par secteur 2024-2025 M€",
  "Figure 2 : montants levés par secteur en France, tous stades, 2024 et 2025 (EY), non conforme 1.3."),
 ("E186.3", "fig03", "fig03 DE B1 KfW Dealroom seed start-up scale-up 2021-2025 M€",
  "Figure 3 : volume VC allemand par phase KfW, 2021-2025 (Dealroom), non conforme 1.3."),
 ("E186.4", "fig04", "fig04 DE B4 KfW part des deals par secteur 2024-2025 %",
  "Figure 4 : part des deals par secteur en Allemagne, 2024 et 2025 (KfW/Dealroom), non conforme 1.3."),
]

H4 = ["D-2026-12-10-GRAPH", "H-09", "H-10", "H-23"]
