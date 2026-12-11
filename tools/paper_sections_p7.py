# -*- coding: utf-8 -*-
"""Partie IV (enseignements) et Executive Summary — phase P7. Même format que paper_sections_p6."""
from registry_counts import REG

P4 = {
 "§1. Les modèles qui marchent (performance mesurée) et sur quelles dimensions": [
  [("Dans la grille, la performance se mesure au pilier B, dont aucune des 32 cellules n'est renseignée au sens de la section 1.3 : aucun des quatre modèles ne peut donc être déclaré performant sur une mesure conforme.", ["E093.1", "E078.6"]),
   ("Des résultats existent toutefois sur des périmètres plus larges, cellule par cellule.", ["E093.6"])],
  ("LIST", [
   (("Royaume-Uni (cellule B1) : la série BBB tous stades atteint en moyenne 12 410 M€ sur 2023-2025, et KfW Research en fait le premier marché VC d'Europe, à 0,73 % du PIB [A].", ["E093.2"]),),
   (("Allemagne (cellule B1) : les phases seed et start-up atteignent en moyenne 866 M€ et 2 972 M€, pour un VC à 0,24 % du PIB, et KfW Capital déclare un levier de 4,8 fois son apport (cellule C3) [A].", ["E093.3"]),),
   (("France (cellules B1 et B4) : la série EY tous stades atteint en moyenne 7 833 M€, et les logiciels lèvent 3,3 Md€ en 2025 [B].", ["E093.4"]),),
   (("Pays-Bas (cellules B1 et B5) : le VC tous stades atteint 3,1 Md€ en 2024 et 2,64 Md€ en 2025, et les investisseurs européens apportent 68 % du volume des tours de 50 à 100 M€ en 2024 [B].", ["E093.5"]),),
  ]),
  [("Ces valeurs décrivent des marchés, sur des périmètres différents : elles ne permettent ni de classer les modèles ni d'attribuer un résultat à un dispositif.", ["E093.6"]),
   ("Le Royaume-Uni, premier marché VC d'Europe, est aussi le seul des quatre pays sans garantie publique recensée sur les fonds propres, une coexistence dont la Partie III a montré qu'elle ne prouve aucun lien de cause à effet [A].", ["E091.2"]),
   ("Les aides fiscales à la R&D ont, elles, un volume mesuré : une créance de CIR de 7 850 M€ en 2023, environ 1,4 Md€ de Forschungszulage versés et 1,9 Md€ d'avantage WBSO accordé en 2025, ce qui mesure un coût public et non un effet sur le VC early stage [A].", ["E093.7"])],
 ],
 "§2. Les transferts possibles entre pays": [
  [("Les cellules A et C font apparaître quatre transferts possibles, dont la grille ne permet pas de mesurer l'effet.", ["E094.5"])],
  ("LIST", [
   (("De la France, de l'Allemagne et, jusqu'en 2024, des Pays-Bas vers le Royaume-Uni : une garantie publique des fonds propres (cellules C4), que la France accorde à hauteur de 50 % des apports, et de 70 % pour les entreprises de moins de trois ans [A].", ["E094.1", "E063.3", "E063.4"]),),
   (("Des Pays-Bas vers les trois autres pays : le matching par prêt public sans intérêt au fonds, contre un apport privé au moins égal (cellules C3).", ["E094.2"]),),
   (("Du Royaume-Uni et de l'Allemagne vers la France et les Pays-Bas : une incitation fiscale accordée à l'investisseur, comme l'EIS, le SEIS ou INVEST, à côté de l'aide fiscale à la R&D (cellules A3).", ["E094.3"]),),
   (("De l'Allemagne et des Pays-Bas vers la France et le Royaume-Uni, où la grille ne recense pas de règle de ce type : un apport du LP public conditionné à l'investissement dans le pays, avec une part maximale publiée comme les 19,99 % de KfW Capital (cellules C1) [A].", ["E094.4"]),),
  ]),
  [("Chacun de ces transferts suppose d'établir d'abord, par les pistes du §4, que le dispositif produit un effet dans son pays d'origine.", ["E094.6"])],
 ],
 "§3. Les zones d'ignorance : ce que les données publiques ne permettent pas de trancher": [
  [("Sur les 68 cellules de la grille, 35 sont renseignées et 33 restent en n/a : les 32 cellules du pilier B et la cellule C4 du Royaume-Uni.", ["E095.6"]),
   ("Les données publiques ne permettent donc pas de trancher cinq points.", ["E095.1", "E095.3", "E095.4"])],
  ("LIST", [
   (("Le volume, le nombre de deals et le ticket médian early stage par tour (B1 à B3), faute de série séparant pre-seed, seed et série A jusqu'à ~15 M€ [A].", ["E095.1"]),),
   (("La répartition sectorielle et l'origine des capitaux au sens du guide (B4 et B5), car les séries publiées couvrent tous les stades et mesurent la localisation ou la participation des investisseurs, non le siège du lead.", ["E095.2", "E095.5"]),),
   (("L'abondement des tours, les exits et les licornes issues de l'early stage (B6 à B8), qui ne sont pas publiés par stade.", ["E095.3"]),),
   (("Le rang, pari-passu ou subordonné, des co-investissements publics (C2) et l'existence d'une garantie publique des fonds propres au Royaume-Uni (C4).", ["E095.4"]),),
   (("L'effet propre de chaque dispositif, que les leviers déclarés par les opérateurs ne mesurent pas.", ["E090.4"]),),
  ]),
  [("Les séries non conformes d'EY, de KfW Research et Dealroom, de la BBB et de Techleap décrivent chaque marché, mais ne permettent pas de les comparer.", ["E095.5"])],
 ],
 "§4. Agenda de recherche prolongée": [
  [("Quatre pistes permettraient de réduire ces zones d'ignorance.", ["E096.1", "E096.2", "E096.3", "E096.4"])],
  ("LIST", [
   (("Constituer, à partir d'une base de deals comme Dealroom, PitchBook ou Beauhurst, une série par tour et par stade, en appliquant au deal le seuil de ~15 M€ [A].", ["E096.1"]),),
   (("Mesurer l'origine des capitaux par le siège de l'investisseur lead, et suivre des cohortes de tours pour l'abondement et les exits.", ["E096.2"]),),
   (("Évaluer les dispositifs de LP public et de matching en comparant fonds soutenus et non soutenus, à partir des données des opérateurs, plutôt que par les leviers qu'ils déclarent.", ["E096.3"]),),
   (("Étendre l'analyse à 2026 après la parution des rapports annuels, en avril-mai 2027.", ["E096.4"]),),
  ]),
  [("Les deux premières pistes et la troisième supposent des bases de deals payantes ou des données détenues par les opérateurs, qui sortent du cadre des sources publiques retenu pour ce paper.", ["E096.5"])],
 ],
}

ES = {
 "Question de recherche": [
  [("Ce paper examine comment les politiques publiques nationales façonnent la structure du VC early stage européen, par un comparatif de 4 pays : la France, l'Allemagne, le Royaume-Uni et les Pays-Bas.", ["E068.1", "E072.1"]),
   ("Il applique à chacun la même grille de 17 variables, réparties entre le dispositif public national, la structure du VC early stage résultante et l'articulation public-privé, sur la période 2020-2025.", ["E068.1"])],
 ],
 "Méthode": [
  [("La grille est appliquée de façon strictement identique aux quatre pays, et chaque cellule est renseignée par une donnée sourcée ou par un n/a documenté avec sa raison.", ["E029.1", "E076.2"]),
   (f"Le registre du projet compte {REG['n']} sources, dont {REG['A']} de classe A, {REG['B']} de classe B et {REG['C']} de classe C, et chaque phrase renvoie en note à sa source, à la ligne du guide ou à sa formule de calcul.", ["E067.1", "E077.5", "E077.6"]),
   ("Les valeurs qui ne respectent pas la définition de l'early stage du guide sont citées avec leur périmètre, mais ne servent à aucun classement, et l'année 2026, dont les rapports annuels ne paraîtront qu'en 2027, n'est pas qualifiée.", ["E078.7", "E078.5"])],
 ],
 "Lecture par pays": [
  ("LIST", [
   (("France : un opérateur public unique, Bpifrance, cumule investissement direct, fonds de fonds et distribution des crédits de France 2030.", ["E184.21"]),),
   (("Allemagne : KfW Capital agit surtout comme LP dans des fonds privés, sur mandat fédéral et avec l'appui du Zukunftsfonds.", ["E185.21"]),),
   (("Royaume-Uni : la British Business Bank agit par des filiales spécialisées, comme LP et comme co-investisseur.", ["E189.23"]),),
   (("Pays-Bas : une institution récente, Invest-NL, combine investissement direct, co-investissement deep tech et fonds de fonds avec l'EIF.", ["E190.21"]),),
  ]),
 ],
 "Key findings": [
  ("LIST", [
   (("Constat 1 — Une architecture publique commune : les quatre pays disposent d'un investisseur public national et interviennent comme LP dans des fonds privés ; KfW Capital, par exemple, est présent dans 153 fonds et limite sa part à 19,99 % de chacun [A].", ["E069.1"]),
    ("Chaque LP public borne ou conditionne sa part : l'emprise moyenne du FNA est passée de 45 % à 29 %, et Invest-NL exige que le fonds investisse aux Pays-Bas au moins le double de son apport [A].", ["E088.4", "E062.2", "E058.31"]),
    ("Tous ont aussi un instrument de co-investissement direct et une incitation fiscale à l'innovation.", ["E088.5", "E088.7"])),
   (("Constat 2 — Des choix de conception divergents : l'incitation fiscale porte sur la R&D de l'entreprise sur le continent, avec 23 526 bénéficiaires du CIR en 2023 et 18 932 entreprises aidées par la WBSO en 2025, mais sur l'investisseur au Royaume-Uni [A].", ["E069.2"]),
    ("Le Royaume-Uni est aussi le seul pays sans garantie publique recensée des fonds propres, que la France accorde à hauteur de 50 % des apports [A].", ["E069.2", "E063.3"]),
    ("Le cadre juridique diverge enfin : la France, l'Allemagne et les Pays-Bas ont adopté une loi-cadre entre 2019 et 2023, le Royaume-Uni s'appuyant sur une revue de politique [A].", ["E089.2", "E189.27"])),
   (("Constat 3 — Des marchés de tailles très inégales : le VC représente 0,73 % du PIB au Royaume-Uni contre 0,24 % en Allemagne [A].", ["E069.3", "E011.1", "E010.2"]),
    ("Sur 2020-2025, seul le Royaume-Uni dépasse l'Allemagne en volume annuel moyen de VC en Europe, selon KfW Research [A].", ["E011.2", "E010.4"]),
    ("Les moyennes 2023-2025 des séries disponibles vont de 7 833 M€ pour la France, tous stades, à 12 410 M€ pour le Royaume-Uni, growth inclus, sur des périmètres qui interdisent tout classement [B].", ["E069.3", "E284.1", "E284.4"])),
   (("Constat 4 — Une lacune statistique commune : aucune des 32 cellules du pilier B n'est renseignée au sens du guide [A].", ["E069.4", "E078.6"]),
    ("Les seuls effets chiffrés des dispositifs sont des leviers déclarés par les opérateurs, de 4,8 fois l'apport pour KfW Capital à un facteur d'environ 2,4 pour le Deep Tech Fund néerlandais, qui ne mesurent pas la même chose [A].", ["E069.4", "E062.11", "E059.32"])),
  ]),
 ],
 "Enseignement central": [
  [("Enseignement central : les quatre pays ont convergé vers les mêmes instruments, mais aucun ne publie la mesure qui permettrait de savoir lesquels fonctionnent.", ["E070.1"]),
   ("La priorité de politique publique qui en découle est statistique : publier, pays par pays, une série early stage par tour et un suivi des fonds soutenus, condition préalable à tout transfert de dispositif.", ["E070.2"]),
   ("Parmi les transferts envisageables, la Partie IV retient la garantie des fonds propres pour le Royaume-Uni, le matching par prêt public sans intérêt et l'incitation fiscale à l'investisseur pour les pays qui n'en disposent pas.", ["E070.3"]),
   ("Ces transferts restent des hypothèses de politique publique tant que leur effet dans le pays d'origine n'est pas établi.", ["E094.6"]),
   ("Le paper ne classe donc pas les modèles nationaux et ne qualifie aucune période, faute de série conforme.", ["E093.1", "E285.1"]),
   ("L'hypothèse causale testée, qui relie l'État LP et le matching au volume early stage, ne peut être tranchée sur les données publiques.", ["E067.1", "E090.2"])],
 ],
}
