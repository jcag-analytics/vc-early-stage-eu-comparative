# RAPPORT DE PHASE — P5 (Semaine 5 du guide) — Projet T7

- Début de phase (T0) : 2026-12-10T21:46:01Z
- Commande : `PHASE P5`, avec l'état joint `vc-early-stage-eu-comparative_P4.zip` (contenu identique à l'état livré en P4)
- Décisions utilisateur appliquées : D-2026-12-10-FINN (P2) et D-2026-12-10-GRAPH (P4). Aucune nouvelle décision n'a été demandée pendant la phase.
- Autotest : `python3 autotest_t7.py . P5 2026-12-10T21:46:01Z` → **`{"pass": true, "failed": []}`** (code retour 0)
- Livrable guide : Partie II à 14 pages et 8 graphiques → **13,52 pages rendues et 8 graphiques**

## 1. Atomes d'exigence dus en P5

Sur les 142 atomes dus au total, 140 sont VERIFIED. E161 et E288 restent UNVERIFIABLE, comme en P3 et P4. Les 13 atomes clos en P5 sont recalculés par `tools/req_p5.py`. Le script rend le .docx avec LibreOffice, mesure les pages de chaque section pays et contrôle les titres, le contenu des sous-sections et les graphiques. Le PDF de mesure reste hors du projet.

| Atome | Objet | État | Preuve |
|---|---|---|---|
| E079 | Partie II à 14 p, 3,5 p par pays | VERIFIED | 13,52 p au total ; FR 3,42 p, DE 3,41 p, UK 3,38 p, NL 3,31 p (tolérance ± 0,25 p par pays et ± 1 p au total, H-09) |
| E080 | Mêmes sous-titres A-D pour les 4 pays | VERIFIED | Les titres de niveau 3 du .docx forment 4 fois la même suite A, B, C, D |
| E081 | A couvre A1-A5 | VERIFIED | Pour chaque pays, les atomes cités en A couvrent A1 à A5 |
| E082 | B couvre B1-B8 | VERIFIED | Phrase d'analyse « B1 à B8 en n/a » par pays (E184.20, E185.20, E189.20, E190.20), puis les séries non conformes avec leurs périmètres |
| E083 | 2 graphiques par pays | VERIFIED | Une évolution B1 par pays, plus un graphique B4 (FR, DE, UK) ou B5 (NL) |
| E084 | C couvre C1-C4 | VERIFIED | C1 à C4 pour chaque pays ; pour C4 au Royaume-Uni, l'absence de garantie recensée est notée (E189.22) |
| E085 | D : 3-4 phrases, ouverture imposée | VERIFIED | 3 phrases par pays ; la première commence par « Le modèle [adjectif] se caractérise par » |
| E187 | Source éditable de chaque PNG | VERIFIED | `notebooks/02_graph_production.ipynb` appelle `tools/graphs_data.py` et `notebooks/build_graphs.py`, avec `data/processed/graphs_data.csv` comme source |
| E189 | Partie II.C Royaume-Uni | VERIFIED | 3,38 p ; figures 5 et 6 |
| E190 | Partie II.D Pays-Bas | VERIFIED | 3,31 p ; figures 7 et 8 |
| E191 | 4 PNG UK et NL | VERIFIED | fig05 à fig08 générés par matplotlib depuis le CSV |
| E192 | 14 pages et 8 graphiques | VERIFIED | 13,52 p ; 8 images dans le .docx |
| E290 | Reprise entre sessions | VERIFIED | P4 et P5 en sessions distinctes, état reconstruit depuis le zip joint (diff identique) et le journal |
| E291 | Graphiques B1 homogènes | VERIFIED | fig01, fig03, fig05 et fig07 en M€, axe 2020-2025, échelle commune de 0 à 22 500 M€ |

**Note sur E291.** Le guide parle de 8 graphiques. Chaque pays a un graphique B1 et un graphique B4 ou B5 (E083), soit 4 graphiques B1. L'unité, l'axe et l'échelle sont contrôlés sur ces 4 graphiques. Pour accueillir la série britannique, l'échelle B1 commune passe de 0-20 000 à 0-22 500 M€. fig01 et fig03 ont donc été régénérés avec cette échelle.

**Atomes restant UNVERIFIABLE** :
- **E161** attend la Partie III, rédigée en P6. Atomico est désormais cité dans les quatre sections pays : FR E149.1 et E149.5, DE E149.1, UK E149.3, NL E149.5.
- **E288** garde le motif enregistré en P3.

## 2. Contenu rédigé

| Sous-section | Royaume-Uni | Pays-Bas |
|---|---|---|
| A (A1-A5) | British Business Bank (créée en 2014, 100 % État, capacité de 25,6 Md£), British Patient Capital, Future Fund: Breakthrough, EIS et SEIS, Patient Capital Review et Autumn Budget 2017, tutelle DBT et HM Treasury | Invest-NL (2019, ministère des Finances actionnaire unique, capital de 1,7 Md€), Seed Capital-regeling (RVO), Deep Tech Fund, WBSO, Innovatiebox, Machtigingswet Invest-NL, Nationaal Groeifonds |
| B (B1-B8) | n/a au sens 1.3. Small Business Equity Tracker de la BBB, tous stades : 21 056 → 14 356 M€ (2021-2025). Atomico : 12 389 M€ en 2025. Part de l'IA : 44 % des montants, 26 % des deals. Investisseurs étrangers : 74,6 % de la valeur (2021) | n/a au sens 1.3. Techleap/Dealroom, tous stades : 3,1 Md€ (2024) et 2,64 Md€ (2025). Deals par trimestre seulement. Origine des investisseurs dans les tours de 50-100 M€ : européens 25 → 68 %, néerlandais 61 → 15 % |
| C (C1-C4) | British Patient Capital comme LP, part de 15 % des deals soutenus, co-investissement Breakthrough, Enterprise Capital Funds, aucune garantie publique en fonds propres recensée | Dutch Future Fund avec l'EIF, conditions de LP d'Invest-NL, Deep Tech Fund (mobilisation d'environ 2,4), matching Seed Capital, Groeifaciliteit (close fin 2024) |
| D | 3 phrases d'analyse | 3 phrases d'analyse |

Le paper compte maintenant 145 notes de bas de page, qui portent 278 atomes LOCKED. II.B reçoit une phrase Atomico (E149.1). Un saut de page précède II.C et II.D, pour que chaque section commence en haut de page et que la mesure par pays soit nette. Mise en forme inchangée : corps 11 pt, notes 7 pt, A4, titres en navy #1F2A44.

Les montants en GBP sont convertis au taux BCE annuel moyen de l'année concernée. Les taux 2022 et 2023 ont été ajoutés (E021.7 et E021.8, séries Bundesbank).

## 3. Graphiques

| Fichier | Série | Statut |
|---|---|---|
| `outputs/fig05_uk_volume_evolution.png` | BBB, equity des petites entreprises tous stades, 2021-2025 en M€ (2020 : n.d.) | non conforme 1.3 (growth inclus, stades d'entreprise) |
| `outputs/fig06_uk_sector_breakdown.png` | BBB, part de l'IA en 2025 : 44 % des montants, 26 % des deals | non conforme 1.3 (tous stades ; seul secteur publié avec montants et deals) |
| `outputs/fig07_nl_volume_evolution.png` | Techleap/Dealroom, VC levé tous stades, 2024 et 2025 (2020-2023 : n.d.) | non conforme 1.3 (tous stades) |
| `outputs/fig08_nl_origin_breakdown.png` | Techleap, part des investisseurs européens et néerlandais dans les tours de 50-100 M€, 2023 et 2024 | non conforme 1.3 (tours hors early stage, tous investisseurs, pas le siège du lead) |

Le CSV compte 68 lignes pour fig01-fig08. Chaque valeur est liée à un atome LOCKED. La palette est celle validée en P4 (#3B5BA5, #B8912F, #8A6FB0), avec une valeur écrite sur chaque barre.

## 4. Sources et atomes nouveaux

- 5 sources ajoutées au registre, qui compte maintenant 98 URL :
  - 4 pages Small Business Equity Tracker de la British Business Bank (éditions 2022, 2023, 2024 et 2025 ; liste du guide) ;
  - la page « State of Dutch Tech 2026 » d'Invest-NL (hors liste du guide ; le type d'éditeur reprend l'atome LOCKED E163.13).
- 32 atomes LOCKED ajoutés :
  - 12 faits sourcés : 10 faits UK et NL, plus 2 taux de change ;
  - 16 atomes `calc:` : 6 conversions de devise, 1 part en %, 9 phrases d'analyse ;
  - 4 légendes de figure en `file:data/processed/graphs_data.csv`.
- Aucun nouvel atome UNVERIFIABLE.
- La grille compte 68 cellules : 17 par pays, dont 9 sourcées pour FR, DE et NL et 8 pour le Royaume-Uni.

## 5. Observations

- **Millésimes BBB.** Chaque valeur annuelle 2021-2024 vient de la première édition qui la publie. Les éditions suivantes révisent les années passées, à mesure que Beauhurst enregistre des deals annoncés en retard. La figure 5 mêle donc des millésimes différents, ce que précise son sous-titre (« 1re publication »).
- **Stades BBB.** Le Small Business Equity Tracker classe les deals par stade de l'entreprise (seed, venture, growth), pas par stade du tour. Le « seed » de la BBB ne correspond donc pas au pre-seed/seed du guide, et B1 à B8 restent n/a.
- **Origine des capitaux, Royaume-Uni.** La BBB mesure la valeur des deals avec au moins un investisseur étranger, pas le siège du lead. Comme le Royaume-Uni a quitté l'UE en janvier 2020, la section rappelle la règle du guide : pas d'agrégation dans l'origine européenne sans note méthodologique.
- **Pays-Bas, trou de série.** Les rapports Techleap consultés donnent 2024 et 2025. Les valeurs 2020-2023 publiées dans les éditions précédentes n'ont pas été retrouvées sous une forme annotable. La figure 7 les marque n.d.
- **Pays-Bas, écart entre producteurs.** Pour 2025, Techleap compte 2,64 Md€ et le Quarterly Startup Report 2,5 Md€. La NVP signale que ces chiffres diffèrent de ses propres données. La section cite les trois.
- **Future Fund: Breakthrough.** Le programme vise des tours d'au moins 20 M£ selon la BBB et 30 M£ selon l'annonce de 2021, soit au-delà du seuil de ~15 M€ du guide. Il figure en A comme programme direct, sans être compté comme instrument early stage.

## 6. Actions humaines (H-08)

1. Importer le nouveau `sources/zotero_library.ris` (98 sources).
2. Archiver dans `data/raw/uk/` les rapports Small Business Equity Tracker 2022 à 2025 de la BBB, et dans `data/raw/netherlands/` le rapport State of Dutch Tech 2026.
3. Si vous en disposez : un export Beauhurst par stade de tour (seed, série A) pour le Royaume-Uni, ou un export Dealroom par stade pour les Pays-Bas. Il permettrait de remplacer les séries non conformes des figures 5 et 7.

## 7. Reprise

Commande suivante : `PHASE P6`, en joignant `vc-early-stage-eu-comparative_P5.zip`. P6 rédige la Partie III comparative et le tableau synthétique, pour 21 pages de paper au total, et clôt E161.
