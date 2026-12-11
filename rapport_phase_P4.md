# RAPPORT DE PHASE — P4 (Semaine 4 du guide) — Projet T7

- Début de phase (T0) : 2026-12-10T21:32:40Z
- Commande : `PHASE P4`, avec l'état joint `vc-early-stage-eu-comparative_P3.zip` (contenu identique à l'état livré en P3)
- Décision utilisateur prise pendant la phase : **D-2026-12-10-GRAPH**. Les graphiques tracent les meilleures séries disponibles, titrées « non conforme 1.3 », un pays par figure, sans superposition entre pays.
- Autotest : `python3 autotest_t7.py . P4 2026-12-10T21:32:40Z` → **`{"pass": true, "failed": []}`** (code retour 0)
- Livrable guide (l.244-249) : 7 pages de paper et 4 graphiques → **6,73 pages rendues et 4 graphiques**

## 1. Atomes d'exigence dus en P4

Sur les 128 atomes dus, 124 étaient déjà traités en P1-P3 et gardent leur état (E161 et E288 restent UNVERIFIABLE). Les 4 atomes propres à P4 sont clos VERIFIED. Les critères sont recalculés par `tools/req_p4.py`, qui rend le .docx avec LibreOffice et mesure les pages ; le PDF de mesure reste hors du projet.

| Atome | Objet | État | Preuve |
|---|---|---|---|
| E184 | Partie II.A France (A-B-C-D, 3,5 p) | VERIFIED | 3,42 pages rendues (tolérance ± 0,25 p, H-09) ; figures 1 et 2 |
| E185 | Partie II.B Allemagne (3,5 p) | VERIFIED | 3,31 pages rendues ; mêmes sous-titres A-D ; figures 3 et 4 |
| E186 | 4 graphiques FR et DE | VERIFIED | fig01-fig04 en PNG (matplotlib) depuis `data/processed/graphs_data.csv` (37 valeurs, chacune liée à un atome LOCKED) |
| E188 | 7 pages et 4 graphiques | VERIFIED | 6,73 pages (tolérance ± 1 p sur le total, H-09) ; 4 images dans le .docx |

**Blocs sur plusieurs phases (portion P4 produite, clôture en P5 ou P7)** :
- **E002 (sujet)** : titre du paper formulé avec les termes du guide. L'Executive Summary viendra en P6-P7.
- **E003 (3 dimensions)** : dans II.A et II.B, A = politiques publiques, B = structure VC résultante, C = articulation public-privé.
- **E079-E085** :
  - Partie II à 6,73 pages sur 14 ;
  - mêmes sous-titres A-D pour FR et DE ;
  - D compte 3 phrases ouvertes par « Le modèle [pays] se caractérise par ».
- **E083 et E187** : 2 graphiques par pays, chacun avec sa source éditable (`notebooks/02_graph_production.ipynb` + CSV).
- **E291** : les graphiques B1 sont en M€, sur l'axe 2020-2025, avec une échelle commune de 0 à 20 000 M€.
- **E290** : reprise depuis le journal.

## 2. Contenu rédigé

| Sous-section | France | Allemagne |
|---|---|---|
| A (A1-A5) | Bpifrance (structure mixte, 45 % en direct et 55 % en fonds de fonds selon l'OCDE), plan deeptech et France 2030, CIR et JEI, loi PACTE, SGPI | KfW Capital (mandat fédéral, 153 fonds, 2,9 Md€), Zukunftsfonds, Forschungszulage, ZuFinG 2023, BMWE |
| B (B1-B8) | n/a au sens 1.3 ; EY tous stades : 13,5 → 8,3 → 7,8 → 7,4 Md€ (2022-2025) ; secteurs 2024-2025 | n/a au sens 1.3 ; KfW/Dealroom par phase 2021-2025 (seed : 985 → 844 M€) ; parts sectorielles des deals ; origine des investisseurs |
| C (C1-C4) | Fonds de fonds Bpifrance, FNA, French Tech Seed, garantie de fonds propres | KfW Capital LP (≤ 25 M€, ≤ 19,99 %), HTGF, levier de 4,8×, INVEST, Bürgschaftsbanken |
| D | 3 phrases d'analyse (atomes calc:) | 3 phrases d'analyse (atomes calc:) |

Les 73 notes de bas de page portent les annotations de 131 atomes LOCKED. Corps en 11 pt, notes en 7 pt, A4 avec marges de 2 cm (`tools/reference_t7.docx`), titres en navy #1F2A44 (H-10).

## 3. Graphiques

| Fichier | Série | Statut |
|---|---|---|
| `outputs/fig01_fr_volume_evolution.png` | EY, montants levés tous stades, 2022-2025 (2020-2021 : n.d.) | non conforme 1.3 (growth et séries B+ inclus) |
| `outputs/fig02_fr_sector_breakdown.png` | EY, logiciels, greentech, life sciences et fintech, 2024 et 2025 | non conforme 1.3 (tous stades) |
| `outputs/fig03_de_volume_evolution.png` | KfW Research/Dealroom, seed, start-up et scale-up, 2021-2025 (2020 : n.d.) | non conforme 1.3 (la phase start-up inclut la série B) |
| `outputs/fig04_de_sector_breakdown.png` | KfW Research, part des deals par secteur, 2024 et 2025 | non conforme 1.3 (tous stades, part du nombre de deals) |

La palette a été validée par le script du guide de visualisation : bleu #3B5BA5, or #B8912F, violet #8A6FB0. L'or est sous le contraste 3:1, d'où les valeurs écrites sur chaque barre.

## 4. Sources et atomes nouveaux

- 4 sources ajoutées au registre, qui compte maintenant 93 URL :
  - 3 communiqués annuels EY (2022, 2023, 2024 ; classe B) ;
  - le tableau de bord VC Q4 2025 de KfW Research (classe A, hors liste du guide, type d'éditeur LOCKED E163.14).
- 37 atomes LOCKED ajoutés :
  - 25 faits sourcés ;
  - 8 phrases d'analyse en `calc:` (H-23) ;
  - 4 légendes de figure en `file:data/processed/graphs_data.csv`.
- Aucun nouvel atome UNVERIFIABLE.

## 5. Observations

- **Ventilation par stade EY** : les baromètres publient un tableau Seed / Séries A / Séries B. L'extraction de l'outil mélange cependant libellés et montants, et l'association n'est pas fiable. Aucune valeur par stade n'est retenue.
- **EY 2020 et 2021** : les montants figurent dans un graphique historique dont l'année n'est pas liée au chiffre dans le texte extrait. Ils ne sont pas retenus (n.d. sur la figure 1).
- **KfW Capital** : l'OCDE la décrit comme investissant uniquement via des fonds privés, alors que KfW Capital indique investir aussi dans des start-ups et scale-ups. La Partie II.B présente les deux descriptions.
- **KfW, somme des phases** : 18 769 M€ en 2021, contre 18 781 M€ pour le « Market overall ». L'écart de 12 M€ correspond à la ligne « unknown » du tableau.

## 6. Actions humaines (H-08)

1. Importer le nouveau `sources/zotero_library.ris` (93 sources).
2. Archiver dans `data/raw/germany/` le PDF du tableau de bord KfW Research Q4 2025.
3. Si vous en disposez : un export EY ou Dealroom avec les montants par stade (Seed, Séries A). Il permettrait de remplacer les séries non conformes des figures 1 et 3.

## 7. Reprise

Commande suivante : `PHASE P5`, en joignant `vc-early-stage-eu-comparative_P4.zip`. P5 rédige les Parties II.C Royaume-Uni et II.D Pays-Bas, produit fig05-fig08 et clôt les blocs E079-E085, E187, E290 et E291.
