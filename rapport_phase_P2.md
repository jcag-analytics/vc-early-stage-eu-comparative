# RAPPORT DE PHASE — P2 (Semaine 2 du guide) — Projet T7

- Début de phase (T0) : 2026-12-10T18:46:47Z
- Commande : `PHASE 2` + décision utilisateur : remplacement de FINN+ par l'Observatoire de la Fintech
- Interruption : limite d'usage de l'outil web atteinte pendant la phase ; reprise au fetch interrompu (communiqué KfW Capital du 26/02/2026), sans refaire les étapes déjà faites.
- Autotest : `python3 autotest_t7.py . P2 2026-12-10T18:46:47Z` → **`{"pass": true, "failed": []}`** (code retour 0)
- Livrable guide (l.234) : grilles FR/DE/UK complètes, 3/4 des 68 cellules remplies

## 1. Atomes d'exigence dus en P2

Les 19 atomes de P1 restent clos. E105 est rouvert puis clos VERIFIED par le remplacement que vous avez demandé.

| Atome | Objet | État | Preuve |
|---|---|---|---|
| E105 | FINN+ → Observatoire de la Fintech | VERIFIED | E105.2 (étude annuelle), E105.3 (association loi 1901 → classe C) ; source de contexte seulement |
| E115 | BVK Statistik | VERIFIED | E115.1, A |
| E116 | KfW Capital rapport annuel | VERIFIED | E116.1, A |
| E117 | EY Start-up Barometer Deutschland | VERIFIED | E117.1, B |
| E118 | Rapport HTGF | VERIFIED | E118.1, classe C par prudence (HTGF absent des listes l.209-211) |
| E119 | Dealroom Germany | VERIFIED | E119.1, B |
| E120 | Startup-Strategie 2022 | VERIFIED | E120.1, A |
| E121 | Zukunftsfonds | VERIFIED | E121.1, A |
| E122 | « Chips Act allemand » | VERIFIED | E122.1 : le ministère met en œuvre le règlement européen ; aucune loi nationale distincte |
| E123 | Forschungszulage | VERIFIED | E123.1, A |
| E124 | Intitulé BMWK/BMWE | VERIFIED | E124.1 (Drucksache 21/472), E124.2 (page © 2026) — H-11 |
| E125 | « growth exclu : oui/non » sur les valeurs DE | VERIFIED | E048.11, E055.11 marqués « growth exclu : non » |
| E126 | Inclusion du growth dans les données DE (Annexe 3) | VERIFIED | E126.1 (guide), E126.2 (BVK, A) |
| E127 | BVCA Yearbook | VERIFIED | E127.1 — le BVCA s'appelle désormais UK Private Capital |
| E128 | BBB Small Business Equity Tracker | VERIFIED | E128.1, A |
| E129 | BBB Nations and Regions Tracker | VERIFIED | E129.1, A |
| E130 | KPMG UK Venture Pulse | VERIFIED | E130.1, B |
| E131 | Dealroom UK | VERIFIED | E131.1, B |
| E132 | Beauhurst | VERIFIED | E132.1, C |
| E133 | Future Fund: Breakthrough (GOV.UK) | VERIFIED | E133.1, A |
| E134 | DBT policy papers | VERIFIED | E134.1, A |
| E135 | Patient Capital Review | VERIFIED | E135.1, A |
| E136 | EIS/SEIS HMRC | VERIFIED | E136.1, A |
| E137 | BBB Nations and Regions Investment Funds | VERIFIED | E137.1, A |
| E138 | Note Brexit B5 UK | VERIFIED | E138.3 dans la cellule B5 UK |
| E175 | Sources DE + UK traitées | VERIFIED | E115-E123, E127-E137 |
| E176 | 34 cellules DE + UK | VERIFIED | voir §2 |
| E177 | _methodo : retraitement DE + note UK | VERIFIED | feuille `_methodo` |
| E178 | ≥ 51 cellules FR+DE+UK | VERIFIED | 51 cellules renseignées ou n/a |
| E286 | Note UK dans l'Annexe 3 | VERIFIED | `paper/annexes/Annexe_3_methodologie.docx` (version partielle, 6 notes) |
| E287 | Contrôle « growth exclu » sur BVK | VERIFIED | aucune valeur BVK chiffrée retenue ; BVK inclut le Later Stage |

## 2. Taux de remplissage

| Pays | Cellules sourcées | n/a documentés | Taux sourcé |
|---|---|---|---|
| France | 9 (A1-A5, C1-C4) | 8 (B1-B8) | 52,9 % |
| Allemagne | 9 (A1-A5, C1-C4) | 8 (B1-B8) | 52,9 % |
| Royaume-Uni | 8 (A1-A5, C1-C3) | 9 (B1-B8, C4) | 47,1 % |
| **Total FR+DE+UK** | **26** | **25** | **51 / 51 cellules traitées (26 sourcées)** |

Ce que contient la grille DE et UK :

| Variable | Allemagne | Royaume-Uni |
|---|---|---|
| A1 | KfW Capital, filiale à 100 % de la KfW créée en 2018, agit sur mandat du Bund ; fonds VC + start-ups/scale-ups. AUM : n/a | British Business Bank, créée en novembre 2014, détenue à 100 % par le gouvernement ; capacité de 25,6 Md£ (pas un AUM) |
| A2 | Zukunftsfonds : 10 Md€ publics auprès de la KfW, plus de 13 Md€ disponibles d'ici 2030 ; modules HTGF Opportunity (500 M€) et DTCF (430 M€). Stades : n/a | Future Fund: Breakthrough : 375 M£ initiaux (425 M£), tours d'au moins 20 M£ (page BBB) ou 30 M£ (GOV.UK 2021), soit au-delà du seuil early stage |
| A3 | Forschungszulage depuis le 1/1/2020, 25 % (35 % PME), moyenne ≈ 90 000 €, plus de 16 000 entreprises attestées | EIS 2024-25 : 3 735 entreprises, 1 575 M£ ; SEIS : 2 430 entreprises, 276 M£. Moyenne : n/a |
| A4 | Zukunftsfinanzierungsgesetz (2023) : mobilisation de capital privé ; actionnariat salarié 1 440 → 2 000 € | Patient Capital Review (revue de politique, pas une loi) → Autumn Budget 2017 : plan de 20 Md£, fonds de 2,5 Md£, EIS knowledge-intensive |
| A5 | KfW Capital coordonne le Zukunftsfonds ; tutelle BMWE (ex-BMWK) | BBB ; tutelle DBT + HM Treasury ; British Patient Capital, NRIF |
| C1 | KfW Capital : 153 fonds, ≈ 2,9 Md€ ; ≤ 25 M€ et ≤ 19,99 % par fonds ; 748 M€ engagés en 2025 | British Patient Capital (2,5 Md£, 7,5 Md£ visés) ; 15 % des deals 2023-2025 soutenus par la BBB |
| C2 | HTGF : seed jusqu'à 1 M€ (4 M€ au total), co-investisseurs invités. Rang : n/a | Future Fund: Breakthrough : mené par des VC établis, R&D-intensive. Rang : n/a |
| C3 | Levier de 4,8× (KfW Capital) ; objectif de 30 Md€ (Zukunftsfonds) ; INVEST 15 % | Enterprise Capital Funds : jusqu'aux 2/3 publics, solde privé, 50 M£ max, 5 M£ par tour initial |
| C4 | Garanties des Bürgschaftsbanken sur les participations des MBG, contre-garanties Bund + Land | n/a — aucune garantie equity publique trouvée |

## 3. Bibliographie

Le registre `_sources` et le fichier `sources/zotero_library.ris` contiennent 54 sources : FR 20 (19 + Observatoire de la Fintech), DE 18, UK 16. Toutes ont une date d'accès (2026-12-10) et une classe. Les sources hors liste du guide sont admises selon H-22, avec un atome de type d'éditeur LOCKED : E163.5 Bundestag, E163.6 Bundesregierung, E163.7 British Business Bank, E105.3 Observatoire. Aucune source [C] n'alimente seule une cellule.

## 4. Atomes UNVERIFIABLE nouveaux (P2)

| Atome | Objet | Ce qu'il faudrait |
|---|---|---|
| E032.12 / E032.21 | AUM KfW Capital / BBB | rapports publiant l'encours géré |
| E037.11 | Stades ciblés par le Zukunftsfonds | documentation des modules |
| E060.11 / E060.21 | Rang pari-passu du HTGF / de Future Fund: Breakthrough | term sheets ou page British Patient Capital |
| E040.21 | Moyenne EIS/SEIS par entreprise | tableau HMRC ou extension de H-21 aux ratios |
| E063.21 | Garantie equity UK | documentation BBB/HMT |
| E048-E055 (.14, .13, .11, .12, .24, .23, .21) | B1-B8 DE et UK conformes 1.3 | séries par stade de tour (Dealroom, Atomico, Beauhurst), cohortes payantes pour B6 |

## 5. Observations

- **Valeurs B DE et UK relevées mais non conformes à la section 1.3** (conservées en commentaire, exclues de la grille) :
  - EY DE : 8,4 Md€ en 2025, tous stades ;
  - Dealroom DE : 93 licornes (un stock, pas un nombre par an) ;
  - BBB : 12,3 Md£ sur 2 002 deals en 2025, growth inclus (dont 5,7 Md£ au stade growth) ; deals seed −27 %.
- **Écart Future Fund: Breakthrough** : la taille minimale de tour est de 20 M£ sur la page BBB et de 30 M£ dans l'annonce GOV.UK de 2021. Les deux valeurs figurent dans la cellule.
- **BVK** : les montants de la statistique 2025 sont lus sur des graphiques dont l'extraction n'est pas citable verbatim. Aucune valeur BVK chiffrée n'est retenue.
- **coparion** (co-investissement pari passu) : la page BEI qui le décrit n'a pas de preuve du type d'éditeur. Elle est écartée (H-22, condition 4) et C2 DE repose sur le HTGF.
- **Accès refusés** : bundesfinanzministerium.de (robots). La loi ZuFinG est donc sourcée sur bundesregierung.de.
- **Devises** : les montants GBP restent en devise d'origine en P2. La conversion au taux moyen annuel BCE se fait dans la portion P3 du bloc E021 (phases P1-P3).

## 6. Actions humaines (H-08)

1. Importer le nouveau `sources/zotero_library.ris` (collections DE et UK).
2. Archiver dans `data/raw/germany/` et `data/raw/uk/` les PDF du registre : BVK, HTGF, Bundestag 21/472 et 21/7999, Autumn Budget 2017.
3. Si vous en disposez : exports Dealroom, Atomico ou Beauhurst ventilés par stade de tour, pour B1-B8.

## 7. Reprise

Commande suivante : `PHASE P3`, en joignant `vc-early-stage-eu-comparative_P2.zip`. P3 couvre les Pays-Bas, les sources transnationales et la conversion GBP (E021).
