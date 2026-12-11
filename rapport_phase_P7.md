# RAPPORT DE PHASE — P7 (Semaine 7 du guide) — Projet T7

- Début de phase (T0) : 2026-12-11T06:26:49Z
- Commande : `PHASE P7`, avec l'état joint `vc-early-stage-eu-comparative_P6.zip` (contenu identique à l'état livré en P6)
- Décisions utilisateur appliquées : D-2026-12-10-FINN (P2) et D-2026-12-10-GRAPH (P4). Aucune nouvelle décision n'a été demandée pendant la phase.
- Autotest : `python3 autotest_t7.py . P7 2026-12-11T06:26:49Z` → **`{"pass": true, "failed": []}`** (code retour 0)
- Livrable guide (l.270) : paper de 25 pages intégralement rédigé en version 1 → **paper complet (Executive Summary, Parties I à IV) : 26 pages au rendu, 24,84 pages de longueur cumulée**

## 1. Longueurs

En P7, le paper passe en mise en page continue. Les sauts de page entre sections, ajoutés en P5, laissaient des fins de page vides : le PDF comptait 28 pages pour une longueur réelle de 24,2 pages, ce qui ne permettait pas de respecter le décompte de 25 pages ± 1 (E066). Seuls restent les deux sauts de section qui encadrent la page paysage du tableau synthétique.

Comme une section peut désormais commencer en milieu de page, sa longueur est mesurée à partir de la position de son titre dans le rendu (`tools/req_p7.py`). Les longueurs des Parties I, II et III ont été réévaluées au journal avec cette méthode (E071, E079, E086, E184, E185, E189, E190).

| Partie | Pages rendues (A4) | Cible |
|---|---|---|
| Executive Summary | 1,80 | 2 ± 0,25 |
| I — Cadre analytique | 3,11 | 3 ± 0,25 |
| II.A France | 3,29 | 3,5 ± 0,25 |
| II.B Allemagne | 3,73 | 3,5 ± 0,25 |
| II.C Royaume-Uni | 3,72 | 3,5 ± 0,25 |
| II.D Pays-Bas | 3,36 | 3,5 ± 0,25 |
| III — Analyse comparative (dont 1 page paysage) | 3,85 | 4 ± 0,25 |
| IV — Enseignements | 1,98 | 2 ± 0,25 |
| **Total** | **24,84 (26 pages au rendu)** | **25 ± 1** |

Plusieurs parties sont proches d'une borne : l'Executive Summary (1,80 pour un minimum de 1,75), l'Allemagne (3,73) et le Royaume-Uni (3,72) pour un maximum de 3,75. Ces longueurs dépendent de l'endroit où les figures tombent dans la page.

## 2. Atomes d'exigence dus en P7

Sur les 193 atomes dus, 186 sont VERIFIED et 7 sont UNVERIFIABLE : E283 et E288, comme en P6, et les 5 synergies E293-E297. Les critères sont recalculés par `tools/req_p7.py`.

| Atome | Objet | État | Preuve |
|---|---|---|---|
| E002 | Sujet repris sans modification | VERIFIED | Les trois termes figurent dans le titre et dans le premier paragraphe de l'Executive Summary |
| E003 | 3 dimensions en II.x et III | VERIFIED | Sous-sections A, B et C dans chaque pays ; la Partie III cite des cellules des piliers A, B et C |
| E016 | Périodisation du guide | VERIFIED | Aucune qualification de période dans le paper ; les 4 qualifications du guide sont consignées UNVERIFIABLE (E016.1-E016.4) ; 2026 n'est pas qualifié |
| E066 | 25 pages hors annexes | VERIFIED | 26 pages au rendu ; 24,84 p cumulées |
| E067-E070 | Executive Summary | VERIFIED | 1,80 p ; question en un paragraphe ; 4 constats chiffrés ; paragraphe « Enseignement central » |
| E092, E197 | Partie IV, 2 p | VERIFIED | 1,98 p |
| E093 | Modèles et dimension mesurée | VERIFIED | Cellule B citée pour chaque pays (UK B1, DE B1 et C3, FR B1 et B4, NL B1 et B5) ; aucun modèle déclaré performant |
| E094 | Transferts | VERIFIED | 4 transferts adossés à des cellules A ou C |
| E095 | Zones d'ignorance | VERIFIED | 33 cellules n/a, rang des co-investissements (C2), séries non conformes 1.3 |
| E096 | Agenda de recherche | VERIFIED | 4 pistes |
| E198 | Executive Summary rédigé en dernier | VERIFIED | Ses atomes sont horodatés après tous les autres atomes du paper |
| E199 | Révision globale | VERIFIED | 77 URL re-vérifiées, 77 accessibles ; 318 phrases contrôlées, 0 écart |
| E200 | Paper complet en version 1 | VERIFIED | Ce rapport |
| E293-E297 | Synergies | UNVERIFIABLE | Documents non joints ; aucune synergie citée dans le paper |

## 3. Contenu rédigé

**Executive Summary** (rédigé en dernier)
- **Question de recherche :** un paragraphe, avec les termes exacts du sujet.
- **Méthode :** la grille, les 102 sources (82 A, 16 B, 4 C) et la règle sur les valeurs non conformes.
- **Lecture par pays :** une ligne par pays.
- **4 constats chiffrés :**
  1. Une architecture publique commune (KfW Capital dans 153 fonds, sa part limitée à 19,99 % ; emprise du FNA passée de 45 % à 29 %).
  2. Des choix de conception divergents : incitation fiscale à la R&D sur le continent, à l'investisseur au Royaume-Uni, seul pays sans garantie des fonds propres recensée ; loi-cadre partout sauf au Royaume-Uni.
  3. Des marchés de tailles inégales (VC à 0,73 % du PIB au Royaume-Uni, 0,24 % en Allemagne), sans classement possible.
  4. Une lacune statistique commune : 32 cellules B en n/a, et des leviers déclarés qui ne sont pas homogènes.
- **Enseignement central :** les quatre pays ont convergé vers les mêmes instruments, mais aucun ne publie la mesure qui permettrait de savoir lesquels fonctionnent. La priorité est donc statistique : publier une série par tour et suivre les fonds soutenus, avant tout transfert de dispositif.

**Partie IV — Enseignements**
- **§1. Modèles qui marchent :** aucun modèle n'est déclaré performant, car le pilier B n'a aucune mesure conforme. Pour chaque pays, le paragraphe donne les valeurs mesurées et la cellule B concernée, ainsi que le coût public des aides fiscales à la R&D (7 850 M€ de créance de CIR en 2023).
- **§2. Transferts possibles :**
  - garantie des fonds propres vers le Royaume-Uni ;
  - matching par prêt public sans intérêt (Pays-Bas) ;
  - incitation fiscale à l'investisseur vers la France et les Pays-Bas ;
  - apport du LP public conditionné à l'investissement national, avec une part maximale publiée.

  Chaque transfert suppose d'établir d'abord que le dispositif a un effet dans son pays d'origine.
- **§3. Zones d'ignorance :** les cellules B1 à B8, le rang des co-investissements (C2), la garantie au Royaume-Uni (C4) et l'effet propre des dispositifs.
- **§4. Agenda de recherche :**
  - série par tour et par stade ;
  - origine des capitaux par le siège de l'investisseur lead, et cohortes de tours ;
  - évaluation contrefactuelle des fonds soutenus ;
  - extension à 2026 après les rapports d'avril-mai 2027.

**Compléments à la Partie II** (équilibrage des sections dans la mise en page continue)
- **France :** part directe de Bpifrance (45 %) comparée au modèle de KfW Capital, durée de la garantie, périmètres différents de France Invest et d'EY, instruments d'amorçage.
- **Royaume-Uni :** absence de loi-cadre, co-investissement direct de la BBB.

Le paper compte 318 notes, qui portent 430 atomes LOCKED.

## 4. Révision globale (E199)

- **Re-vérification des sources :** les 77 URL citées dans le paper ont été re-vérifiées le 2026-12-11 avec l'outil web_fetch. Les 77 sont accessibles, et les extraits ou chiffres contrôlés sont retrouvés.
  - Les détails, URL par URL, sont dans `data/processed/refetch_P7.json`.
  - Pour quelques pages, l'outil a refusé de citer mot pour mot ; le contrôle a alors porté sur les chiffres (EY 2022 et 2023, KfW, documents officiels néerlandais).
  - Seul écart relevé, typographique : la phrase de l'atome E038.21 (gov.uk, Future Fund: Breakthrough) se poursuit dans la source au-delà du point final retenu dans l'extrait.
- **Contrôle des chiffres :** `tools/check_numbers_p7.py` vérifie que chaque nombre des 318 phrases figure dans les atomes de sa note, y compris les entrées des calculs. Résultat : 0 écart. Les millésimes, les renvois de section et les numéros de liste sont exclus du contrôle.
- **Cohérence avec la grille :** les 245 atomes de grille cités dans le paper figurent tous dans la grille. Le résultat est dans `data/processed/controle_chiffres_P7.json`.

## 5. Atomes nouveaux

- **38 atomes LOCKED,** tous `calc:` : 24 pour la Partie IV, 5 pour la Partie II et 9 pour l’Executive Summary. Aucune nouvelle source web ; le registre reste à 102 URL.
- **9 atomes UNVERIFIABLE :**
  - E016.1-E016.4 : les qualifications de période du guide ;
  - E293.1-E297.1 : les synergies, dont les documents n'ont pas été joints.

## 6. Observations

- **Périodisation du guide :** « accélération 2021-2022 », « normalisation 2023-2024 » et « cycle baissier 2024-2025 » ne sont pas reprises. Aucune série B1 conforme ne permet de les vérifier.
- **Partie IV §1 :** le guide demande « les modèles qui marchent ». Le paper n'en désigne aucun, parce que le pilier B n'a aucune mesure conforme. Il indique à la place, pour chaque pays, ce qui est mesuré et dans quelle cellule.
- **Transferts :** les transferts de la Partie IV décrivent des dispositifs qui existent dans un autre pays. La grille ne permet pas d'en mesurer l'effet, et le paper le dit.

## 7. Actions humaines (H-08)

1. Relire le paper en version 1 et indiquer les corrections de fond attendues avant P8.
2. Si vous les avez : les documents P3, T3+5, T8+11, la thèse « monoculture algorithmique » et la référence Delors. Ils permettraient de traiter les synergies E293-E297 en P8.

## 8. Reprise

Commande suivante : `PHASE P8`, en joignant `vc-early-stage-eu-comparative_P7.zip`. P8 couvre la finalisation, les annexes et la publication.
