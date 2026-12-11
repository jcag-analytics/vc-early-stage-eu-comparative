# -*- coding: utf-8 -*-
"""Partie I (cadre analytique) et Partie III (analyse comparative croisée) — phase P6.
Paragraphe = liste de (phrase, [atomes]) ; ("LIST", [(phrase, [atomes]), ...]) = liste à puces (une puce peut contenir
plusieurs phrases : (("p1", [a]), ("p2", [b])) ) ; ("RAW", nom) = tableau inséré par paper.py."""
from registry_counts import REG

P1 = {
 "§1. Pourquoi comparer 4 pays sur ce sujet": [
  [("Ce paper étudie comment les politiques publiques nationales façonnent la structure du VC early stage européen, en comparant quatre pays : la France, l'Allemagne, le Royaume-Uni et les Pays-Bas.", ["E072.1"]),
   ("Il croise trois dimensions, les politiques publiques, la structure VC qui en résulte et l'articulation public-privé, au moyen d'une grille analytique fixe appliquée de façon identique aux quatre pays.", ["E072.2", "E072.3"])],
  [("Les quatre marchés diffèrent nettement par leur taille : sur 2020-2025, le Royaume-Uni est le seul pays européen dont le volume annuel moyen de VC dépasse celui de l'Allemagne, selon KfW Research [A].", ["E011.2", "E010.4"]),
   ("Les quatre pays disposent pourtant chacun d'un investisseur public national de référence, ce qui permet de comparer des dispositifs de même nature.", ["E072.4"])],
 ],
 "§2. Question de recherche et hypothèse testée": [
  [("La question de recherche est celle du sujet : comment les politiques publiques nationales façonnent-elles la structure du VC early stage ?", ["E072.1"]),
   ("Le guide demande de tester une hypothèse causale : quel dispositif public produit quels effets sur la structure VC résultante.", ["E073.1"]),
   ("L'hypothèse retenue, confrontée à la grille en Partie III, est la suivante : les pays où l'État intervient comme LP dans des fonds privés et par des mécanismes de matching (variables C1 et C3) présentent un volume early stage plus élevé (variable B1).", ["E073.2", "E073.3"])],
 ],
 "§3. Choix des 4 pays : variance de modèles recherchée": [
  [("Le choix de quatre pays, et non cinq, est volontaire : densité analytique par pays supérieure, charge de collecte réaliste et variance de modèles suffisante.", ["E013.1", "E013.2"])],
  [("La France, pays d'ancrage du producteur, est la deuxième économie de l'Union en 2025, avec 15,8 % du PIB de l'UE selon Eurostat [A].", ["E009.3", "E009.1", "E010.1"]),
   ("Son dispositif associe Bpifrance, opérateur de France 2030, et la stratégie « Start-ups industrielles et deep tech », dotée de 2,3 Md€ [A].", ["E047.2", "E036.2"]),
   ("La forte croissance du VC early stage français sur 2020-2025 qu'évoque le guide n'est pas établie : aucune série ne l'isole, et la série EY tous stades passe de 13,5 Md€ en 2022 à 7,4 Md€ en 2025 [B].", ["E009.7", "E009.4", "E184.1", "E048.1"])],
  [("L'Allemagne est la première économie de l'Union, avec 23,8 % du PIB de l'UE en 2025 [A].", ["E010.1"]),
   ("Son modèle combine le niveau fédéral et les Länder, comme le montrent les garanties des Bürgschaftsbanken, contre-garanties par le Bund et par le Land concerné [A].", ["E010.6", "E010.5", "E063.12"]),
   ("Le dispositif fédéral réunit KfW Capital, le Zukunftsfonds et le High-Tech Gründerfonds [A].", ["E010.7"]),
   ("Rapporté au PIB, son marché VC se situe au milieu du classement européen sur 2020-2025, à 0,24 %, juste au-dessus de la moyenne de l'UE [A].", ["E010.3", "E010.2"])],
  [("Le Royaume-Uni est, selon KfW Research, le premier marché VC d'Europe, et il le reste sur 2020-2025, période postérieure à sa sortie de l'UE [A].", ["E011.1", "E011.8"]),
   ("Son dispositif repose sur la British Business Bank, qui a aussi opéré pendant la pandémie le Future Fund, lancé en mai 2020 et conditionné à un apport privé au moins égal à celui de l'État [A].", ["E030.21", "E011.3", "E011.4", "E011.5"]),
   ("Il se distingue du continent par une incitation fiscale accordée à l'investisseur, l'EIS et le SEIS, quand la France, l'Allemagne et les Pays-Bas aident la R&D de l'entreprise.", ["E011.7", "E011.6"])],
  [("Les Pays-Bas reposent sur Invest-NL, institution nationale de promotion, et sur le Dutch Future Fund, doté de 300 M€ avec le Fonds européen d'investissement [A].", ["E030.31", "E056.31"]),
   ("Le guide les présente comme un modèle de « petit pays agile » qui contraste avec les trois autres.", ["E012.1", "E012.2"])],
 ],
 "§4. Définitions opérationnelles homogènes (section 1.3 du guide)": [
  [("Les cinq définitions de la section 1.3 du guide sont posées ici, en préambule, pour éviter tout débat méthodologique.", ["E026.6"])],
  ("LIST", [
   (("VC early stage = pre-seed + seed + série A (jusqu'à ~15 M€ de tour) [A].", ["E026.1"]), ("Les séries B+ et growth equity sont exclus.", ["E026.1"])),
   (("VC public = fonds de fonds publics + fonds directs publics + co-investissement public dans tours privés.", ["E019.1"]),),
   (("Volume levé = montants annoncés publiquement en milliers/millions d'euros, converti au taux moyen annuel, net des annonces retirées ou non abouties.", ["E026.3"]),),
   (("Deal = tour levé par une startup, un deal = un tour, un abondement en continuation ne compte pas comme nouveau deal.", ["E026.4"]),),
   (("Origine des capitaux = siège social de l'investisseur lead du tour.", ["E026.5"]),),
  ]),
  [("Les montants en livres et en dollars sont convertis au taux moyen annuel de la BCE de l'année de la valeur, publié par la Bundesbank.", ["E075.1"])],
 ],
 "§5. Grille analytique en 3 piliers × 17 variables": [
  [("La grille est appliquée strictement identiquement aux quatre pays : c'est le cœur du mandat T7.", ["E029.1"]),
   ("Elle compte 17 variables réparties en trois piliers, soit 68 cellules, chacune renseignée par une donnée sourcée ou par un n/a documenté avec sa raison.", ["E076.1", "E076.2"])],
  ("RAW", "TABLE1"),
  [("Tableau 1 — Les trois piliers et les 17 variables de la grille, avec les intitulés du guide.", ["E076.3", "E076.4", "E076.5", "E076.1"])],
 ],
 "§6. Sources utilisées et classification de leur fiabilité (A/B/C)": [
  [("La classe A, fiabilité maximale, regroupe les associations nationales de VC, les organismes publics, le Fonds européen d'investissement et l'OCDE.", ["E077.1"]),
   ("La classe B, fiabilité forte, couvre les rapports d'auditeurs réputés, comme EY et KPMG, et ceux des plateformes de données reconnues, comme Atomico et Dealroom.", ["E077.2"]),
   ("La classe C, fiabilité à vérifier, comprend CB Insights, PitchBook, Sifted, Maddyness et la presse spécialisée.", ["E077.3"]),
   ("Chaque donnée du paper porte l'indicateur [A], [B] ou [C] de sa source.", ["E077.4"])],
  [(f"Le registre des sources du projet, paper et annexes, compte {REG['n']} URL : {REG['A']} de classe A, {REG['B']} de classe B et {REG['C']} de classe C.", ["E077.5"]),
   ("Chaque phrase renvoie en note à l'URL consultée, à la ligne du guide ou à la formule de calcul qui la fonde, avec l'extrait et l'identifiant de l'atome.", ["E077.6"]),
   ("Les seuls calculs admis sont les conversions de devises, les moyennes glissantes sur trois ans et les parts en pourcentage.", ["E075.1", "E284.5", "E078.10"])],
 ],
 "§7. Limites méthodologiques assumées": [
  [("Le guide fixe l'horizon à 2020-2026, mais les rapports annuels paraissent en avril-mai de l'année suivante : l'analyse s'arrête donc à 2020-2025, et l'année 2026 n'est ni mesurée ni qualifiée.", ["E078.5", "E078.1", "E078.2"]),
   (f"Les sources ne se limitent pas à la liste du guide : {REG['hors']} URL hors liste sont retenues, chacune après vérification du type de son éditeur, qui détermine sa classe.", ["E077.5"])],
  [("Aucune des 32 cellules du pilier B n'est renseignée au sens de la section 1.3, car les séries publiées mêlent les stades ou ne couvrent qu'un trimestre.", ["E078.6"]),
   ("Les valeurs disponibles sont citées avec leur périmètre et ne servent à aucun classement entre pays.", ["E078.7"]),
   ("Faute de série B1 conforme, le paper ne qualifie aucune année de haute ou de basse.", ["E285.1"]),
   ("Atomico, référence transnationale du guide, ne fournit pas non plus de mesure conforme : il définit l'early stage par une taille de tour inférieure à 15 M$ et exclut biotech, dette et subventions [B].", ["E149.1", "E149.2", "E078.7"]),
   ],
 ],
}

P3_TABLE = {
 "§1. Tableau synthétique complet 4 pays × 17 variables": [
  ("RAW", "SYNTH"),
  [("Tableau 2 — Synthèse 4 pays × 17 variables, extraite mot pour mot de la grille (feuille synthese) ; n/a : raison consignée dans la grille.", ["E087.1", "E087.2", "E076.1"])],
 ],
}

P3 = {
 "§2. Dimensions de convergence : ce que les 4 modèles font similairement": [
  [("Les quatre pays s'appuient sur un investisseur public national de référence (cellules A1) : Bpifrance, KfW Capital, la British Business Bank et Invest-NL.", ["E088.1"]),
   ("Tous sont contrôlés par l'État ou par une banque publique : l'EPIC Bpifrance et la Caisse des Dépôts détiennent chacun 49,18 % de Bpifrance, KfW Capital est une filiale à 100 % de la KfW, la BBB appartient à 100 % au gouvernement et Invest-NL a le ministère des Finances pour unique actionnaire [A].", ["E088.2", "E034.1", "E030.11", "E034.21", "E034.31"])],
  [("Les quatre pays interviennent comme LP dans des fonds privés (cellules C1) : fonds de fonds de Bpifrance et FNA, participations de KfW Capital dans 153 fonds, British Patient Capital et Dutch Future Fund [A].", ["E088.3", "E056.11"]),
   ("Chacun borne ou conditionne la part publique : KfW Capital limite sa part à 19,99 % du fonds, l'emprise moyenne du FNA est passée de 45 % à 29 %, et Invest-NL exige que le fonds investisse aux Pays-Bas au moins deux fois son apport [A].", ["E088.4", "E058.12", "E062.2", "E058.31"])],
  [("Les quatre pays disposent aussi d'un instrument de co-investissement aux côtés d'investisseurs privés (cellules C2) : French Tech Seed, High-Tech Gründerfonds, Future Fund: Breakthrough et Deep Tech Fund.", ["E088.5"]),
   ("Aucune des sources consultées ne précise si ces co-investissements sont pari-passu ou subordonnés, si bien que ce point reste en n/a dans les quatre cellules C2.", ["E088.6"]),
   ("Tous recourent à l'impôt pour soutenir l'innovation (cellules A3), avec le CIR, la Forschungszulage, l'EIS et le SEIS, et la WBSO.", ["E088.7"]),
   ("Dans les quatre pays enfin, le pilotage opérationnel relève d'un organisme placé sous tutelle gouvernementale (cellules A5) : le SGPI sous l'autorité du Premier ministre, KfW Capital pour le ministère fédéral de l'Économie, la BBB sous celle du DBT et du Trésor, et RVO pour le ministère néerlandais de l'Économie.", ["E088.9"])],
  [("Les quatre pays convergent enfin par leurs lacunes statistiques : aucune série publiée n'isole l'early stage par tour, et les 32 cellules du pilier B sont en n/a.", ["E088.8"]),
   ("Atomico, référence transnationale du guide, ne comble pas ce manque, car il définit l'early stage par une taille de tour inférieure à 15 M$, sans distinguer les stades [B].", ["E149.1"]),
   ("Il observe toutefois qu'aux stades les plus précoces, la majorité des financements européens vient d'investisseurs locaux [B].", ["E149.5"])],
 ],
 "§3. Dimensions de divergence : ce qui les sépare structurellement": [
  [("Les investisseurs publics n'ont pas le même âge : Bpifrance a été créée en 2012, la BBB en 2014, KfW Capital en 2018 et Invest-NL en 2019 [A].", ["E089.1", "E031.1", "E031.21", "E031.12", "E031.31"]),
   ("Le cadre juridique diverge aussi : la France (loi PACTE, 2019), l'Allemagne (ZuFinG, 2023) et les Pays-Bas (loi d'habilitation d'Invest-NL, 2019) ont légiféré, alors que le Royaume-Uni s'appuie sur une revue de politique, la Patient Capital Review [A].", ["E089.2"])],
  [("L'incitation fiscale vise l'entreprise sur le continent, avec 23 526 bénéficiaires du CIR en 2023, plus de 16 000 attestations de Forschungszulage et 18 932 entreprises aidées par la WBSO en 2025 [A].", ["E089.3", "E041.1", "E041.11", "E041.31"]),
   ("Au Royaume-Uni, la cellule A3 décrit au contraire une incitation accordée à l'investisseur ; en Allemagne, une aide de ce type, INVEST, figure en C3 et rembourse 15 % de leur mise aux business angels [A].", ["E089.4", "E039.21", "E062.13"])],
  [("Les instruments directs ne visent pas le même stade : French Tech Seed investit de 50 à 250 k€, le HTGF jusqu'à 1 M€ en seed et 4 M€ au total par entreprise, la Seed Capital de 100 000 € à 5 M€, tandis que Future Fund: Breakthrough cible des tours d'au moins 20 M£, au-delà du seuil de ~15 M€ du guide [A].", ["E089.8"]),
   ("L'échelle des LP publics diverge aussi, même si les grandeurs publiées ne sont pas de même nature : 21,7 Md€ d'actifs sous gestion pour les fonds de fonds de Bpifrance, environ 2,9 Md€ investis par KfW Capital, un programme de 2,5 Md£ pour British Patient Capital et 300 M€ engagés dans le Dutch Future Fund [A].", ["E089.9"])],
  [("La garantie publique des fonds propres sépare le Royaume-Uni des trois autres pays (cellules C4).", ["E089.6"]),
   ("La France garantit 50 % des apports en fonds propres, et 70 % pour les entreprises de moins de trois ans, l'Allemagne passe par les Bürgschaftsbanken, et les Pays-Bas ont couvert 50 % du capital apporté par la Groeifaciliteit jusqu'à la fin de 2024 [A].", ["E089.5", "E063.3", "E063.4", "E063.11", "E063.31", "E063.33"]),
   ("Aucune garantie de ce type n'est recensée au Royaume-Uni.", ["E189.22"]),
   ("Les mécanismes de matching diffèrent aussi : aux Pays-Bas, un prêt public sans intérêt est accordé contre un apport privé au moins égal ; au Royaume-Uni, la BBB apporte jusqu'aux deux tiers des Enterprise Capital Funds, et le Future Fund de 2020 exigeait un apport privé au moins égal à celui de l'État.", ["E089.7"])],
  [("Les mesures publiées de l'origine des capitaux divergent elles aussi : 26 % des fonds viennent d'investisseurs américains en Allemagne en 2025 [A], des investisseurs étrangers participent à des deals représentant 74,6 % de la valeur investie au Royaume-Uni en 2021 [A], et 68 % du volume des tours de 50 à 100 M€ vient d'investisseurs européens aux Pays-Bas en 2024 [B].", ["E089.10", "E185.8", "E189.21", "E190.2"]),
   ("Aucune ne mesure le siège de l'investisseur lead, que retient la définition du guide, si bien que B5 reste en n/a dans les quatre pays.", ["E089.11"])],
  [("Pour le volume, le guide demande de comparer des moyennes glissantes sur trois ans plutôt que des années isolées.", ["E284.5"]),
   ("Sur 2023-2025, ces moyennes s'établissent à 7 833 M€ pour la France (EY, tous stades), 12 410 M€ pour le Royaume-Uni (BBB, growth inclus), et à 866 M€ pour la phase seed et 2 972 M€ pour la phase start-up en Allemagne (KfW/Dealroom) [B].", ["E284.6", "E284.1", "E284.2", "E284.3", "E284.4"]),
   ("Ces périmètres diffèrent : les moyennes ne mesurent pas l'early stage au sens du guide et ne permettent pas de classer les pays.", ["E284.7"]),
   ("Les Pays-Bas ne publient que deux années, 2024 et 2025, ce qui exclut une moyenne sur trois ans.", ["E284.8"])],
 ],
 "§4. Hypothèse causale testée : quel dispositif public produit quels effets sur la structure VC résultante": [
  [("L'hypothèse de la Partie I relie l'intervention de l'État comme LP et par matching (C1, C3) à un volume early stage plus élevé (B1).", ["E090.1"]),
   ("La grille ne permet pas de la tester : C1 et C3 sont renseignées dans les quatre pays, si bien que la cause supposée ne varie pas, et B1 est en n/a partout.", ["E090.2"])],
  [("Les seuls effets chiffrés sont des leviers déclarés par les opérateurs eux-mêmes, que le paper cite sans les recalculer.", ["E090.3", "E078.10"]),
   ("KfW Capital indique que les fonds investissent en Allemagne près de 4,8 fois son apport [A].", ["E062.11"]),
   ("Invest-NL attend une mobilisation totale de 1,5 Md€ pour les 300 M€ du Dutch Future Fund, et un facteur d'environ 2,4 pour le Deep Tech Fund [A].", ["E058.32", "E056.31", "E059.32"]),
   ("British Patient Capital vise 7,5 Md£ d'investissement total, soit 8 477 M€, pour un programme de 2,5 Md£, soit 2 826 M€ [A].", ["E057.21", "E021.22", "E056.21", "E021.21"]),
   ("Pour le FNA, les sociétés investies par les fonds partenaires ont levé 14,6 Md€ [A].", ["E062.1"])],
  [("Ces indicateurs ne mesurent pas la même chose : un multiple de l'apport, un capital mobilisé, une cible d'investissement ou un montant levé par les sociétés en portefeuille.", ["E090.4"]),
   ("Ils ne permettent ni de classer les dispositifs ni d'attribuer un effet à l'un d'eux.", ["E090.5"]),
   ("Tester l'hypothèse exigerait une série B1 conforme par pays, que les sources publiques consultées ne fournissent pas.", ["E090.6"])],
 ],
 "§5. Les corrélations observées ne sont pas des causalités — avertissement méthodologique": [
  [("Les corrélations observées ne sont pas des causalités.", ["E091.1"]),
   ("Que le Royaume-Uni, premier marché VC d'Europe, soit aussi le seul des quatre pays sans garantie publique recensée sur les fonds propres ne prouve pas que l'absence de garantie favorise le VC.", ["E091.2"]),
   ("De même, en Allemagne, un ratio VC/PIB proche de la moyenne de l'UE coexiste avec un LP public présent dans 153 fonds, sans que la grille permette de dire si ce LP élève le niveau du marché ou se substitue à des investisseurs privés [A].", ["E091.3"])],
  [("La grille ne décrit que des dispositifs et une structure de marché : les autres déterminants du VC n'y figurent pas, et un écart entre pays ne peut donc être imputé à un dispositif.", ["E091.4"]),
   ("Les constats de cette partie décrivent des dispositifs et des écarts ; ils n'établissent aucune relation de cause à effet.", ["E091.5"])],
 ],
}
