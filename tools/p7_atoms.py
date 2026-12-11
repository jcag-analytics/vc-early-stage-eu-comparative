# -*- coding: utf-8 -*-
"""Atomes de la phase P7 : Partie IV (enseignements), périodisation (E016), synergies (E293-E297), Executive Summary.
Les phrases d'analyse sont des atomes calc: (H-23). Aucune nouvelle source web : la Partie IV et l'Executive Summary
reprennent des atomes LOCKED. Les atomes de l'Executive Summary (CALC7_ES) sont consignés en dernier (E198)."""

# Partie IV — (atome, entrées, formule)
CALC7 = [
 ("E093.1", ["E184.20", "E185.20", "E189.20", "E190.20"], "performance = pilier B ; B1-B8 = n/a ×4 (E184.20, E185.20, E189.20, E190.20) ⇒ aucun modèle déclaré performant sur mesure conforme"),
 ("E093.2", ["E284.4", "E011.1"], "UK, cellule B1 (non conforme) : moyenne 2023-2025 = 12410,0 M€ (E284.4) ; VC/PIB 0,73 % (E011.1)"),
 ("E093.3", ["E284.2", "E284.3", "E010.2", "E062.11"], "DE, cellule B1 (non conforme) : seed 866,0 et start-up 2972,3 M€ (E284.2, E284.3) ; 0,24 % (E010.2) ; levier C3 4,8 (E062.11)"),
 ("E093.4", ["E284.1", "E051.1"], "FR, cellules B1 et B4 (non conformes) : moyenne 7833,3 M€ (E284.1) ; logiciels 3,3 Md€ en 2025 (E051.1)"),
 ("E093.5", ["E048.31", "E190.1", "E190.2"], "NL, cellules B1 et B5 (non conformes) : 3,1 Md€ 2024 (E048.31), 2,64 Md€ 2025 (E190.1) ; européens 68 % (E190.2)"),
 ("E093.6", ["E093.2", "E093.3", "E093.4", "E093.5", "E091.1"], "valeurs de marché, périmètres hétérogènes ⇒ ni classement ni effet attribuable à un dispositif (E091.1)"),
 ("E094.1", ["E063.3", "E063.4", "E063.11", "E063.31", "E189.22"], "transfert C4 FR, DE (NL jusqu'en 2024) → UK : garantie fonds propres (E063.3, E063.4, E063.11, E063.31) ; C4 UK = n/a (E189.22)"),
 ("E094.2", ["E038.31", "E062.31", "E062.2", "E062.11", "E062.21"], "transfert C3 NL → FR, DE, UK : prêt public sans intérêt contre apport privé ≥ prêt (E038.31, E062.31)"),
 ("E094.3", ["E039.21", "E062.13", "E041.1", "E039.31"], "transfert A3 UK (E039.21) et INVEST DE (E062.13) → FR, NL dont A3 = R&D (E041.1, E039.31)"),
 ("E094.4", ["E057.11", "E058.31", "E058.12"], "transfert C1 DE, NL : apport conditionné à l'investissement national (E057.11, E058.31) ; plafond 19,99 % publié (E058.12)"),
 ("E094.5", ["E094.1", "E094.2", "E094.3", "E094.4", "E090.6"], "transferts = dispositifs observés ailleurs ; effet non mesurable sur la grille (E090.6)"),
 ("E095.1", ["E184.20", "E185.20", "E189.20", "E190.20", "E026.1"], "B1-B3 par tour ≤ ~15 M€ (E026.1) : n/a ×4"),
 ("E095.2", ["E089.11"], "B5 = siège du lead : n/a ×4 (E089.11)"),
 ("E095.3", ["E184.20", "E185.20", "E189.20", "E190.20"], "B6-B8 par stade : n/a ×4"),
 ("E095.4", ["E088.6", "E189.22"], "C2 rang pari-passu/subordonné n/a ×4 (E088.6) ; C4 UK n/a (E189.22)"),
 ("E095.5", ["E078.7", "E048.2", "E185.7", "E048.22", "E048.31"], "séries non conformes 1.3 : EY (E048.2), KfW/Dealroom (E185.7), BBB (E048.22), Techleap (E048.31) ⇒ description, pas comparaison (E078.7)"),
 ("E093.7", ["E041.1", "E041.12", "E041.33"], "A3 mesurée : CIR 7850 M€ 2023 (E041.1) ; Forschungszulage 1,4 Md€ versés (E041.12) ; WBSO 1,9 Md€ 2025 (E041.33) ; coût public, pas effet"),
 ("E094.6", ["E094.5", "E096.3"], "transfert conditionné à la preuve d'effet dans le pays d'origine (E094.5) ; preuve visée par la piste 3 (E096.3)"),
 ("E095.6", ["E087.1", "E078.6", "E189.22"], "grille : 35 cellules renseignées, 33 n/a = 32 B (E078.6) + C4 UK (E189.22) ; feuille synthese (E087.1)"),
 ("E096.1", ["E026.1", "E095.1"], "piste 1 : série par tour et par stade, seuil ~15 M€ appliqué au deal (E026.1) ; comble E095.1"),
 ("E096.2", ["E026.5", "E095.2", "E095.3"], "piste 2 : B5 par siège du lead (E026.5) ; cohortes de tours pour B6-B7 (E095.2, E095.3)"),
 ("E096.3", ["E090.4", "E090.6"], "piste 3 : évaluation contrefactuelle des fonds soutenus (C1, C3) au lieu des leviers déclarés (E090.4, E090.6)"),
 ("E096.5", ["E096.1", "E096.3", "E077.5"], "pistes 1 et 3 : bases de deals ou micro-données d'opérateurs, hors des sources publiques consultées (E077.5)"),
 ("E096.4", ["E078.5", "E078.2"], "piste 4 : intégrer 2026 après les rapports annuels d'avril-mai 2027 (E078.2, E078.5)"),
]

# Compléments Partie II (mise en page continue, P7)
CALC7_II = [
 ("E184.25", ["E181.1", "E181.2"], "Bpifrance 45 % direct (E181.1) ≠ KfW Capital uniquement via fonds privés (E181.2)"),
 ("E184.26", ["E063.3", "E189.22"], "garantie FR ≤ 10 ans (E063.3) ; C4 UK = n/a (E189.22)"),
 ("E184.27", ["E057.1", "E061.1", "E184.20"], "instruments ciblés amorçage (E057.1, E061.1) ; B1-B8 FR n/a (E184.20) ⇒ effet non isolable"),
 ("E189.28", ["E056.21", "E057.21", "E038.21", "E181.2"], "UK : LP (E056.21, E057.21) + co-investissement direct (E038.21) ≠ DE : fonds privés uniquement (E181.2)"),
 ("E189.27", ["E042.21", "E043.21", "E042.1", "E042.11", "E042.31"], "A4 UK = revue + budget 2017 (E042.21, E043.21) ≠ lois FR, DE, NL (E042.1, E042.11, E042.31)"),
]
CALC7 = CALC7 + CALC7_II

# Périodisation du guide (E016) et synergies (E293-E297) : non reprises
U7 = [
 ("E016.1", "Période « post-Covid acceleration 2021-2022 » (guide l.26).",
  "Aucune série B1 conforme à la section 1.3 dans les 4 pays (E078.6) ; qualification non reprise dans le paper.", "Série B1 conforme 2020-2025 par pays."),
 ("E016.2", "Période « normalisation 2023-2024 » (guide l.26).",
  "Aucune série B1 conforme à la section 1.3 dans les 4 pays (E078.6) ; qualification non reprise dans le paper.", "Série B1 conforme 2020-2025 par pays."),
 ("E016.3", "Période « cycle baissier 2024-2025 » (guide l.26).",
  "Aucune série B1 conforme à la section 1.3 dans les 4 pays (E078.6) ; qualification non reprise dans le paper.", "Série B1 conforme 2020-2025 par pays."),
 ("E016.4", "Période « premiers signes de redémarrage 2026 » (guide l.26).",
  "2026 hors horizon (H-02) ; non qualifié dans le paper.", "Rapports annuels 2026 (publiés en avril-mai 2027)."),
 ("E293.1", "Synergie avec P3 (fintech France) (guide l.427).", "Document P3 non joint ; synergie non citée dans le paper.", "Document P3 joint par l'utilisateur."),
 ("E294.1", "Synergie avec T3+5 (AI Act UE) (guide l.428).", "Document T3+5 non joint ; synergie non citée dans le paper.", "Document T3+5 joint par l'utilisateur."),
 ("E295.1", "Synergie avec T8+11 (quantum prospectif) (guide l.429).", "Document T8+11 non joint ; synergie non citée dans le paper.", "Document T8+11 joint par l'utilisateur."),
 ("E296.1", "Synergie avec le corpus Delors (guide l.430).", "Référence non fournie (H-13, E283.1) ; synergie non citée dans le paper.", "Référence du corpus Delors fournie par l'utilisateur."),
 ("E297.1", "Synergie avec la thèse monoculture algorithmique (guide l.431).", "Document non joint ; synergie non citée dans le paper.", "Document de la thèse joint par l'utilisateur."),
]

# Executive Summary — consigné en dernier (E198)
CALC7_ES = [
 ("E068.1", ["E072.1", "E072.2", "E076.1", "E078.5"], "question = sujet du guide (E072.1) ; 3 dimensions (E072.2) ; 17 variables × 4 pays (E076.1) ; horizon 2020-2025 (E078.5)"),
 ("E069.1", ["E088.1", "E088.3", "E056.11", "E058.12"], "constat 1 : investisseur public ×4 (E088.1) ; LP ×4 (E088.3) ; KfW Capital 153 fonds (E056.11), ≤ 19,99 % (E058.12)"),
 ("E069.2", ["E089.3", "E041.1", "E041.31", "E089.6", "E063.3"], "constat 2 : A3 R&D vs investisseur (E089.3 ; E041.1, E041.31) ; C4 UK n/a (E089.6) ; FR 50 % (E063.3)"),
 ("E069.3", ["E011.1", "E010.2", "E284.1", "E284.4", "E284.7"], "constat 3 : VC/PIB 0,73 % vs 0,24 % (E011.1, E010.2) ; moyennes 7833,3 et 12410,0 M€ (E284.1, E284.4) ; non classables (E284.7)"),
 ("E069.4", ["E078.6", "E062.11", "E059.32", "E090.4"], "constat 4 : B n/a ×32 (E078.6) ; leviers déclarés 4,8 (E062.11) et ~2,4 (E059.32), non homogènes (E090.4)"),
 ("E070.1", ["E088.1", "E088.3", "E088.5", "E088.7", "E093.1"], "enseignement : instruments convergents (E088.1, E088.3, E088.5, E088.7) ; aucune mesure de performance conforme (E093.1)"),
 ("E070.2", ["E096.1", "E096.3", "E094.5"], "priorité statistique : série par tour (E096.1) et suivi contrefactuel des fonds (E096.3), préalables à tout transfert (E094.5)"),
 ("E070.3", ["E094.1", "E094.2", "E094.3"], "transferts retenus en Partie IV : garantie → UK (E094.1) ; prêt de matching (E094.2) ; incitation investisseur (E094.3)"),
 ("E067.1", ["E077.5", "E090.2"], "méthode : 102 URL classées A/B/C (E077.5) ; hypothèse non testable sur la grille (E090.2)"),
]
