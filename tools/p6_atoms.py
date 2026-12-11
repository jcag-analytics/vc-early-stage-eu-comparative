# -*- coding: utf-8 -*-
"""Atomes de la phase P6 (Partie I cadre analytique, Partie III analyse comparative, tableau synthétique) — consignés après
fetch réel (outil web fetch) le 2026-12-10. Les phrases d'analyse sont des atomes calc: (H-23) ; les seules valeurs dérivées
sont des moyennes glissantes 3 ans (H-21, E284)."""
from p2_atoms import _r

SC = "stored copy (date non communiquée)"
KFWT = "service d'études d'une banque publique de développement (organisme public national)"
R6 = {
 "KFWNEWS25": _r("https://www.kfw.de/%C3%9Cber-die-KfW/Newsroom/Aktuelles/News-Details_874304.html",
   "Nationale Venture Capital-Märkte im Vergleich (KfW Research, Meldung vom 11.12.2025)", "KfW Research", KFWT, "A", "non", "E163.14",
   "E010", "de", "2026-12-03 14:14 UTC (stored copy)", "PRESS", "DE"),
 "KFWVK255": _r("https://www.kfw.de/PDF/Download-Center/Konzernthemen/Research/PDF-Dokumente-Volkswirtschaft-Kompakt/One-Pager-2025/VK-Nr.-255-Dezember-2025-VC-Investitionen.pdf",
   "Nationale Venture Capital-Märkte im Vergleich (Volkswirtschaft Kompakt Nr. 255, 11.12.2025, S. Viete)", "KfW Research", KFWT, "A", "non",
   "E163.14", "E011", "de", SC, "RPRT", "DE"),
 "BBBFF": _r("https://www.british-business-bank.co.uk/news-and-events/news/final-future-fund-final-data-shows-scheme-completed-1-14bn-of-convertible-loan-agreements",
   "Final Future Fund data shows scheme completed £1.14bn of Convertible Loan Agreements", "British Business Bank",
   "organisme public national (banque de développement)", "A", "oui", "", "E011", "en", SC, "PRESS", "UK"),
 "ESTATGDP": _r("https://ec.europa.eu/eurostat/web/products-eurostat-news/w/wdn-20260806-1",
   "EU's GDP valued at €18.8 trillion in 2025 (Eurostat news, 6 août 2026)", "Eurostat (Commission européenne)",
   "office statistique de l'Union européenne (organisme public européen)", "A", "non", "E163.15", "E010", "en", SC, "PRESS", "EU"),
}

# (atome, cible, clé registre, affirmation, extrait verbatim)
V6 = [
 ("E163.15", ("sources", "ESTATGDP", "type"), "ESTATGDP",
  "Type d'éditeur : Eurostat, direction générale de la Commission européenne, office statistique de l'Union européenne — organisme public européen.",
  "Directorate-General Eurostat, the statistical office of the European Union"),
 ("E010.1", ("paper",), "ESTATGDP", "Eurostat : l'Allemagne est la première économie de l'UE en 2025 (4,5 billions d'euros, 23,8 % du total).",
  "Germany had the largest economy among EU countries (€4.5 trillion, or 23.8% of the EU total)"),
 ("E009.1", ("paper",), "ESTATGDP", "Eurostat : la France suit l'Allemagne, avec 15,8 % du PIB de l'UE en 2025.",
  "followed by France (15.8%) and Italy (12.0%)"),
 ("E010.2", ("paper",), "KFWNEWS25", "KfW Research : le VC allemand représente 0,24 % du PIB, juste au-dessus de la moyenne de l'UE à 27 (0,23 %).",
  "rangiert der deutsche VC-Markt mit 0,24 % nur knapp über dem Durchschnitt der EU27-Länder (0,23%)."),
 ("E010.3", ("paper",), "KFWVK255", "KfW Research : rapporté au PIB, le marché VC allemand se situe au milieu du classement européen sur 2020-2025.",
  "Gemessen an der Wirtschaftskraft rangiert er über den Zeitraum 2020–2025 jedoch im europäischen Mittelfeld."),
 ("E010.4", ("paper",), "KFWNEWS25", "KfW Research : entre 2020 et le 3e trimestre 2025, 10,4 Md$ ont été investis en moyenne chaque année dans les start-up allemandes.",
  "Zwischen 2020 und dem dritten Quartal 2025 wurden jährlich im Durchschnitt 10,4 Mrd. USD in Start-ups investiert."),
 ("E011.1", ("paper",), "KFWVK255", "KfW Research : le Royaume-Uni est historiquement le premier marché VC d'Europe (0,73 % du PIB).",
  "Historisch gesehen ist darüber hinaus das Vereinigte Königreich der wichtigste VC-Markt in Europa (0,73 %)."),
 ("E011.2", ("paper",), "KFWNEWS25", "KfW Research : en Europe, seul le Royaume-Uni dépasse le volume annuel moyen de VC allemand sur 2020-T3 2025.",
  "In Europa wurde dieser Wert nur im Vereinigten Königreich übertroffen (23,8 Mrd. USD)."),
 ("E009.2", ("paper",), "KFWVK255", "KfW Research : le marché VC français a bénéficié ces dernières années d'un soutien financier public important (Plan Deeptech, initiative Tibi).",
  "Andere nationale VC-Märkte wie in Frankreich haben in den vergangenen Jahren von umfangreicher staatlicher finanzieller Förderung profitiert (Plan Deeptech, Tibi Initiative)."),
 ("E011.3", ("paper",), "BBBFF", "BBB : le Future Fund a soutenu les entreprises pendant la pandémie.",
  "Today the British Business Bank publishes data that gives a final comprehensive picture of how the Future Fund has supported businesses during the pandemic."),
 ("E011.4", ("paper",), "BBBFF", "BBB : le Future Fund a été lancé en mai 2020.", "since the scheme was launched in May 2020"),
 ("E011.5", ("paper",), "BBBFF", "BBB : le Future Fund exigeait que les investisseurs privés apportent au moins autant que l'État.",
  "third-party investors at least match the Government's commitment"),
]

# Reprises du guide : (atome, ligne, affirmation, extrait verbatim)
G6 = [
 ("E072.1", 3, "Sujet validé du guide (question de recherche).", "Comment les politiques publiques nationales façonnent la structure du VC early stage européen — comparatif 4 pays (France, Allemagne, Royaume-Uni, Pays-Bas)."),
 ("E072.2", 5, "Angle validé : politiques publiques × structure VC résultante × articulation public-privé.", "E2c (politiques publiques × structure VC résultante × articulation public-privé)."),
 ("E072.3", 7, "Format : grille analytique fixe appliquée identiquement aux 4 pays.", "grille analytique fixe appliquée identiquement aux 4 pays"),
 ("E009.3", 17, "Raison d'être France : pays d'ancrage du producteur.", "pays d'ancrage du producteur"),
 ("E009.4", 17, "Raison d'être France : VC early stage en forte croissance 2020-2025 (affirmation du guide).", "VC early stage en forte croissance 2020-2025"),
 ("E010.5", 18, "Raison d'être Allemagne (guide).", "première économie UE, modèle fédéral + Länder, KfW Capital + Zukunftsfonds + HTGF, VC traditionnellement sous-dimensionné par rapport au PIB"),
 ("E011.6", 19, "Raison d'être Royaume-Uni (guide).", "premier marché VC européen même post-Brexit, British Business Bank + Future Fund post-Covid, modèle anglo-saxon articulé différemment du continent"),
 ("E012.1", 20, "Raison d'être Pays-Bas : modèle « petit pays agile » (guide).", "petit pays agile"),
 ("E012.2", 20, "Raison d'être Pays-Bas : taille moyenne, écosystème densifié, Invest-NL + Dutch Future Fund (guide).", "taille moyenne mais écosystème VC densifié, Invest-NL + Dutch Future Fund, modèle"),
 ("E013.1", 22, "Choix de 4 pays et non 5 : choix volontaire.", "Le choix de 4 pays (et non 5) est volontaire"),
 ("E013.2", 22, "Trois motifs du choix de 4 pays.", "densité analytique par pays supérieure, charge de collecte réaliste, variance de modèles suffisante pour tirer des enseignements comparatifs"),
 ("E078.1", 26, "Horizon du guide : 2020-2026.", "2020-2026 (7 années pleines)"),
 ("E026.1", 30, "Définition VC early stage (verbatim).", "VC early stage = pre-seed + seed + série A (jusqu'à ~15 M€ de tour). Les séries B+ et growth equity sont exclus."),
 ("E026.3", 32, "Définition Volume levé (verbatim).", "Volume levé = montants annoncés publiquement en milliers/millions d'euros, converti au taux moyen annuel, net des annonces retirées ou non abouties."),
 ("E026.4", 33, "Définition Deal (verbatim).", "Deal = tour levé par une startup, un deal = un tour, un abondement en continuation ne compte pas comme nouveau deal."),
 ("E026.5", 34, "Définition Origine des capitaux (verbatim).", "Origine des capitaux = siège social de l'investisseur lead du tour."),
 ("E026.6", 36, "Les définitions sont posées en préambule du paper.", "Ces définitions sont posées en préambule du paper pour éviter tout débat méthodologique."),
 ("E029.1", 42, "La grille est le cœur du mandat T7.", "La grille est appliquée strictement identiquement aux 4 pays. C'est le cœur du mandat T7."),
 ("E076.1", 70, "68 cellules à remplir.", "Total : 17 variables × 4 pays = 68 cellules à remplir"),
 ("E076.2", 70, "Chaque cellule : donnée sourcée ou n/a documenté.", "soit une donnée chiffrée ou textuelle sourcée"),
 ("E076.3", 44, "Pilier A (5 variables).", "Pilier A — Dispositif public national (5 variables)"),
 ("E076.4", 52, "Pilier B (8 variables).", "Pilier B — Structure du VC early stage résultante (8 variables)"),
 ("E076.5", 63, "Pilier C (4 variables).", "Pilier C — Articulation public-privé (4 variables)"),
 ("E073.1", 101, "Hypothèse causale testée (Partie III §4).", "Hypothèse causale testée : quel dispositif public produit quels effets sur la structure VC résultante"),
 ("E091.1", 102, "Avertissement corrélation ≠ causalité.", "Les corrélations observées ne sont pas des causalités — avertissement méthodologique"),
 ("E077.1", 209, "Classe A.", "A — Fiabilité maximale : associations nationales de VC (France Invest, BVK, BVCA, NVP), organismes publics (Bpifrance, KfW Capital, BBB, Invest-NL), European Investment Fund, OCDE"),
 ("E077.2", 210, "Classe B.", "B — Fiabilité forte : rapports d'auditeurs réputés (EY, KPMG), rapports de plateformes de données reconnues (Atomico, Dealroom)"),
 ("E077.3", 211, "Classe C.", "C — Fiabilité à vérifier : CB Insights, PitchBook (quand accessible), Sifted, Maddyness, articles de presse spécialisés"),
 ("E077.4", 213, "Indicateur de fiabilité sur chaque donnée.", "Chaque donnée dans le paper porte un indicateur [A], [B] ou [C]."),
 ("E284.5", 406, "Comparer sur moyennes glissantes 3 ans.", "Comparer sur moyennes glissantes 3 ans, pas sur années isolées"),
 ("E078.2", 413, "Rapports annuels publiés en avril-mai.", "publication rapports annuels avril-mai"),
 ("E078.3", 412, "Biais Dealroom pour les Pays-Bas.", "Dealroom étant basé à Amsterdam, risque de sur-représentation NL dans les données globales ; croiser avec NVP"),
 ("E078.4", 411, "Allemagne : growth inclus dans les rapports BVK.", "les rapports BVK incluent souvent du growth ; appliquer la définition stricte early stage"),
]

# Moyennes glissantes 3 ans (H-21, E284) : (atome, entrées, valeurs M€, libellé)
ROLL6 = [
 ("E284.1", ["E184.2", "E184.3", "E048.1"], [8300, 7800, 7400], "France, EY tous stades, 2023-2025"),
 ("E284.2", ["E185.3"], [847, 907, 844], "Allemagne, phase seed KfW/Dealroom, 2023-2025"),
 ("E284.3", ["E185.4"], [2967, 3139, 2811], "Allemagne, phase start-up KfW/Dealroom (séries A et B), 2023-2025"),
 ("E284.4", ["E021.34", "E021.35", "E021.25"], [10117.4, 12756.6, 14355.9], "Royaume-Uni, BBB tous stades (growth inclus), 2023-2025"),
]

# Fichiers internes : (atome, source file:, affirmation, extrait) — l'extrait de E077.5 est calculé par log_p6 depuis le registre
F6 = [
 ("E077.6", "file:paper/T7_VC_Early_Stage_Comparative.docx", "Chaque note de bas de page du paper donne la source, l'extrait, l'atome et la classe.",
  "note = src: <url | guide:l.N | file: | calc:> | extrait | atome | [classe]"),
 ("E087.1", "file:data/processed/grille_comparative.xlsx", "La feuille synthese reprend mot pour mot un ou deux éléments de chaque cellule de la feuille grille, ou n/a.",
  "feuille synthese : 68 cellules = extrait littéral de la feuille grille, ou n/a si la cellule est n/a"),
]

# Atomes non vérifiables (E009-E012 : faits du guide retirés du paper ; E283)
U6 = [
 ("E009.5", "France : VC early stage en forte croissance 2020-2025 (guide l.17).",
  "Aucune série conforme à la section 1.3 (E184.20) ; la série EY tous stades recule de 13,5 Md€ (2022, E184.1) à 7,4 Md€ (2025, E048.1). Affirmation retirée du paper.",
  "Série annuelle early stage France 2020-2025 au sens de la section 1.3."),
 ("E009.6", "France : économie européenne de référence (guide l.17).",
  "Qualificatif non mesurable ; le paper reprend à la place le rang Eurostat (deuxième économie de l'UE, E009.1).",
  "Critère mesurable de « référence » fourni par l'utilisateur."),
 ("E012.3", "Pays-Bas : économie de taille moyenne (guide l.20).",
  "La page Eurostat fetchée (E010.1) ne cite que l'Allemagne, la France, l'Italie et les plus petites économies ; aucune part néerlandaise fetchée. Affirmation retirée du paper.",
  "Part du PIB néerlandais dans l'UE (Eurostat nama_10_gdp)."),
 ("E012.4", "Pays-Bas : écosystème VC densifié (guide l.20).",
  "Aucune série 2020-2025 de densité (VC par habitant, nombre de start-up) fetchée ; les séries Techleap sont tous stades et commencent en 2024. Affirmation retirée du paper.",
  "Série de densité de l'écosystème NL 2020-2025."),
 ("E283.1", "Mention du corpus Delors (guide l.405).",
  "Référence non fournie par l'utilisateur (H-13) ; le corpus n'est pas cité dans le paper.",
  "Référence bibliographique du corpus Delors fournie par l'utilisateur."),
]

# Phrases d'analyse (calc:) : (atome, entrées, formule)
CALC6 = [
 # Partie I
 ("E072.4", ["E030.1", "E030.11", "E030.21", "E030.31"], "A1 sourcée ×4 : Bpifrance (E030.1), KfW Capital (E030.11), BBB (E030.21), Invest-NL (E030.31) ⇒ dispositifs de même catégorie comparables"),
 ("E073.2", ["E073.1", "E019.1"], "H = (C1 LP public ∧ C3 matching) → B1 plus élevé ; formulation de l'hypothèse causale demandée (E073.1) ; VC public défini par E019.1"),
 ("E073.3", ["E076.1", "E073.1"], "test de H = confrontation aux 68 cellules (E076.1) en Partie III §4 (E073.1)"),
 ("E009.7", ["E009.4", "E184.20", "E184.1", "E048.1"], "croissance 2020-2025 (E009.4) non vérifiable : B1 FR = n/a (E184.20) ∧ EY tous stades 13,5 Md€ 2022 (E184.1) > 7,4 Md€ 2025 (E048.1)"),
 ("E010.6", ["E010.5", "E063.11", "E063.12"], "modèle fédéral + Länder (E010.5) ⇐ garanties Bürgschaftsbanken (E063.11) contre-garanties par le Bund et le Land (E063.12)"),
 ("E010.7", ["E030.11", "E035.11", "E059.12"], "dispositif fédéral = KfW Capital (E030.11) + Zukunftsfonds (E035.11) + HTGF (E059.12)"),
 ("E011.7", ["E039.21", "E041.1", "E039.11", "E039.31", "E011.6"], "A3 UK = aide à l'investisseur (E039.21) ≠ A3 FR, DE, NL = aide à la R&D (E041.1, E039.11, E039.31) ⇒ articulation distincte (E011.6)"),
 ("E011.8", ["E138.1", "E011.2"], "Brexit au 31/01/2020 (E138.1) ⇒ fenêtre 2020-T3 2025 de E011.2 postérieure au Brexit"),
 ("E075.1", ["E021.6", "E026.3"], "volume levé converti au taux moyen annuel (E026.3) = taux BCE annuels publiés par la Bundesbank (E021.6, feuille _fx)"),
 ("E078.5", ["E078.1", "E078.2"], "horizon 2020-2026 (E078.1) ∧ rapports annuels publiés en avril-mai de l'année suivante (E078.2) ⇒ analyse 2020-2025, 2026 non mesuré ni qualifié (H-02)"),
 ("E078.6", ["E184.20", "E185.20", "E189.20", "E190.20"], "B1-B8 = n/a pour FR (E184.20), DE (E185.20), UK (E189.20), NL (E190.20) ⇒ 32 cellules B en n/a"),
 ("E078.7", ["E184.20", "E185.20", "E189.20", "E190.20"], "valeurs non conformes 1.3 citées avec périmètre ∧ exclues de tout classement (conform_1_3 = False)"),
 ("E285.1", ["E184.20", "E185.20", "E189.20", "E190.20"], "aucune série B1 conforme ×4 ⇒ aucun qualificatif de niveau (haut, bas) appliqué à une année (E285)"),
 ("E078.8", ["E288.1", "E078.3"], "biais Dealroom NL signalé par le guide (E078.3) ⇒ croisement NVP consigné (E288.1)"),
 ("E078.9", ["E138.1", "E138.3"], "Brexit (E138.1) ⇒ flux UE vers UK non agrégés dans l'origine européenne (E138.3)"),
 ("E078.10", ["E062.11", "E058.32", "E062.1", "E057.21"], "leviers et montants mobilisés = déclarations des opérateurs (E062.11, E058.32, E062.1, E057.21) ; aucun recalcul (H-21 : conversion, moyenne 3 ans, part %)"),
 # Partie III §2 convergences
 ("E088.1", ["E030.1", "E030.11", "E030.21", "E030.31"], "A1 ×4 = investisseur public national de référence : Bpifrance, KfW Capital, BBB, Invest-NL"),
 ("E088.2", ["E034.1", "E030.11", "E034.21", "E034.31"], "contrôle public ×4 : EPIC+CDC 49,18 % chacun (E034.1) ; KfW 100 % (E030.11) ; État 100 % (E034.21) ; Finances seul actionnaire (E034.31)"),
 ("E088.3", ["E056.1", "E056.2", "E056.11", "E056.21", "E056.31"], "C1 sourcée ×4 : Bpifrance fonds de fonds et FNA (E056.1, E056.2), KfW Capital 153 fonds (E056.11), British Patient Capital (E056.21), Dutch Future Fund (E056.31)"),
 ("E088.4", ["E058.12", "E062.2", "E058.31", "E057.11"], "part publique bornée : ≤19,99 % (E058.12) ; emprise 45→29 % (E062.2) ; investissement NL ≥2×apport (E058.31) ; DE ≥apport (E057.11)"),
 ("E088.5", ["E059.1", "E059.12", "E038.21", "E059.31"], "C2 sourcée ×4 : French Tech Seed (E059.1), HTGF (E059.12), Future Fund: Breakthrough (E038.21), Deep Tech Fund (E059.31)"),
 ("E088.6", ["E059.1", "E059.12", "E038.21", "E059.31"], "rang pari-passu/subordonné = n/a ×4 (E060.1, E060.11, E060.21, E060.31 UNVERIFIABLE) pour les instruments C2 sourcés"),
 ("E088.7", ["E041.1", "E039.11", "E039.21", "E039.31"], "A3 sourcée ×4 : CIR (E041.1), Forschungszulage (E039.11), EIS/SEIS (E039.21), WBSO (E039.31)"),
 ("E088.8", ["E184.20", "E185.20", "E189.20", "E190.20"], "B1-B8 = n/a ×4 ⇒ convergence des lacunes statistiques (32 cellules)"),
 # Partie III §3 divergences
 ("E089.1", ["E031.1", "E031.21", "E031.12", "E031.31"], "créations : Bpifrance 2012 (E031.1), BBB 2014 (E031.21), KfW Capital 2018 (E031.12), Invest-NL 2019 (E031.31)"),
 ("E089.2", ["E042.1", "E043.1", "E042.11", "E043.11", "E042.31", "E043.31", "E042.21"], "A4 : loi FR 2019 (E042.1, E043.1), loi DE 2023 (E042.11, E043.11), loi NL 2019 (E042.31, E043.31) ≠ revue de politique UK (E042.21)"),
 ("E089.3", ["E041.1", "E041.11", "E041.31", "E039.21"], "A3 : aide à l'entreprise FR (E041.1), DE (E041.11), NL (E041.31) ≠ aide à l'investisseur UK (E039.21)"),
 ("E089.4", ["E062.13", "E039.21"], "seule A3 orientée investisseur = UK (E039.21) ; INVEST (DE) classé en C3 (E062.13)"),
 ("E089.5", ["E063.3", "E063.4", "E063.11", "E063.31", "E063.33"], "C4 sourcée FR (E063.3, E063.4), DE (E063.11), NL (E063.31, close 31/12/2024 : E063.33)"),
 ("E089.6", ["E189.22", "E063.1", "E063.11", "E063.31"], "C4 UK = n/a (E189.22) ≠ C4 FR, DE, NL sourcées (E063.1, E063.11, E063.31)"),
 ("E089.7", ["E038.31", "E062.31", "E062.21", "E011.5"], "matching : prêt NL contre privé ≥ prêt (E038.31, E062.31) ; ECF ≤ 2/3 BBB (E062.21) ; Future Fund privé ≥ État (E011.5)"),
 ("E284.6", ["E284.1", "E284.2", "E284.3", "E284.4", "E284.5"], "B1 inter-pays, moyennes 3 ans (E284.5) : FR 7833,3 (E284.1) ; DE seed 866,0 (E284.2) ; start-up 2972,3 (E284.3) ; UK 12410,0 M€ (E284.4)"),
 ("E284.7", ["E284.1", "E284.2", "E284.3", "E284.4", "E048.2", "E048.22", "E185.7"], "périmètres ≠ : EY tous stades (E048.2), BBB growth inclus (E048.22), KfW phases (E185.7) ⇒ aucun classement"),
 ("E284.8", ["E048.31", "E190.1"], "NL : 2 années publiées (2024 : E048.31 ; 2025 : E190.1) < 3 ⇒ pas de moyenne glissante 3 ans"),
 # Partie III §4 hypothèse
 ("E090.1", ["E073.2"], "rappel de H (E073.2)"),
 ("E090.2", ["E088.3", "E088.5", "E062.1", "E062.11", "E062.21", "E062.31", "E078.6"], "C1, C3 sourcées ×4 (E088.3 ; E062.1, E062.11, E062.21, E062.31) ⇒ cause invariante ; B1 = n/a ×4 (E078.6) ⇒ H non testable"),
 ("E090.3", ["E062.11", "E058.32", "E059.32", "E057.21", "E062.1"], "effets chiffrés disponibles = leviers déclarés par les opérateurs"),
 ("E090.4", ["E062.11", "E058.32", "E057.21", "E062.1"], "multiple d'apport (E062.11) ≠ mobilisation totale (E058.32) ≠ investissement visé (E057.21) ≠ montant levé par les sociétés (E062.1)"),
 ("E090.5", ["E090.4"], "indicateurs non homogènes (E090.4) ⇒ ni classement ni attribution d'effet"),
 ("E090.6", ["E078.6", "E026.1"], "test de H requiert B1 conforme (E026.1) par pays ; B1 = n/a ×4 (E078.6)"),
 # Partie III §5 avertissement
 ("E091.2", ["E011.1", "E189.22"], "UK premier marché (E011.1) ∧ C4 UK = n/a (E189.22) : coexistence, pas causalité"),
 ("E091.3", ["E010.2", "E056.11"], "DE VC/PIB 0,24 % ≈ UE27 0,23 % (E010.2) ∧ LP KfW Capital dans 153 fonds (E056.11) : coexistence ; effet non identifiable"),
 ("E091.4", ["E076.1", "E029.1"], "grille = 17 variables de dispositifs et de structure (E076.1, E029.1) ; déterminants hors grille non observés ⇒ écart non imputable à un dispositif"),
 ("E091.5", ["E091.1"], "Partie III décrit dispositifs et écarts ; aucune relation causale établie (E091.1)"),
 ("E087.2", ["E087.1", "E076.2"], "n/a du tableau synthétique = n/a documenté dans la feuille grille (E087.1, E076.2)"),
]

CALC6B = [
 ("E088.9", ["E045.1", "E046.1", "E045.11", "E046.11", "E045.21", "E046.21", "E045.31", "E046.34"], "A5 ×4 sous tutelle : SGPI (E045.1, E046.1) ; KfW Capital (E045.11, E046.11) ; BBB (E045.21, E046.21) ; RVO (E045.31, E046.34)"),
 ("E089.8", ["E059.3", "E059.12", "E059.13", "E037.32", "E037.21", "E017.1"], "tickets : FTS 50-250 k€ (E059.3) ; HTGF ≤1/≤4 M€ (E059.12, E059.13) ; Seed Capital ≤5 M€ (E037.32) ; FF:B ≥20 M£ (E037.21) >seuil (E017.1)"),
 ("E089.9", ["E058.2", "E056.11", "E056.21", "E056.31"], "échelle LP, grandeurs hétérogènes : encours 21,7 Md€ (E058.2) ; investi 2,9 Md€ (E056.11) ; programme 2,5 Md£ (E056.21) ; engagé 300 M€ (E056.31)"),
 ("E089.10", ["E185.8", "E189.21", "E190.2"], "B5 publiées hétérogènes : DE investisseurs US 26 % (E185.8) ; UK participation étrangère 74,6 % (E189.21) ; NL européens 68 % (E190.2)"),
 ("E089.11", ["E026.5", "E185.8", "E189.7", "E052.31"], "B5 = siège du lead (E026.5) ≠ localisation (E185.8) ou participation (E189.7, E052.31) ⇒ B5 n/a ×4"),
]
CALC6 = CALC6 + CALC6B

CALC6C = [
 ("E184.24", ["E041.1", "E039.11", "E039.31", "E039.21"], "A3 FR = aide à la R&D (E041.1) ≈ DE (E039.11), NL (E039.31) ≠ UK aide à l'investisseur (E039.21)"),
 ("E185.24", ["E010.2", "E010.3", "E056.11"], "VC/PIB 0,24 %, milieu de classement (E010.2, E010.3) ∧ LP dans 153 fonds (E056.11) : coexistence, pas causalité"),
 ("E189.26", ["E011.1", "E189.22", "E091.1"], "UK premier marché (E011.1) ∧ C4 UK = n/a (E189.22) ; aucun lien établi (E091.1)"),
 ("E190.24", ["E038.31", "E062.31", "E062.2", "E062.11", "E062.21"], "C3 NL = prêt public au fonds (E038.31) contre privé ≥ prêt (E062.31) ≠ C3 FR, DE, UK = fonds propres (E062.2, E062.11, E062.21)"),
]
CALC6 = CALC6 + CALC6C

