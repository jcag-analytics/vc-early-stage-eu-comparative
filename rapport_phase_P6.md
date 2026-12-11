# RAPPORT DE PHASE — P6 (Semaine 6 du guide) — Projet T7

- Début de phase (T0) : 2026-12-10T21:56:06Z
- Commande : `PHASE P6`, avec l'état joint `vc-early-stage-eu-comparative_P5.zip` (contenu identique à l'état livré en P5)
- Décisions utilisateur appliquées : D-2026-12-10-FINN (P2) et D-2026-12-10-GRAPH (P4). Aucune nouvelle décision n'a été demandée pendant la phase.
- Autotest : `python3 autotest_t7.py . P6 2026-12-10T21:56:06Z` → **`{"pass": true, "failed": []}`** (code retour 0)
- Livrable guide (l.258-263) : 21 pages de paper et tableau synthétique → **20,38 pages rendues (Parties I à III) et tableau synthétique sur une page paysage**

## 1. Correction du format de page

Le .docx livré en P4 et P5 ne portait aucun format de page explicite. LibreOffice et Word l'ouvraient donc au format Letter, et non en A4. Les longueurs annoncées en P4 et P5 avaient été mesurées sur ce rendu Letter.

En P6, le format A4 portrait (marges de 2 cm) est écrit dans chaque section du .docx. Au format A4, chaque section pays ne faisait plus qu'environ 3,0 pages. La Partie II a donc été complétée, avec des phrases toutes sourcées, et les figures sont désormais affichées à 17 cm de large. Les atomes E079, E184, E185, E189 et E190 sont réévalués au journal avec les mesures A4.

| Partie | Pages rendues (A4) | Cible |
|---|---|---|
| I — Cadre analytique | 3,13 | 3 |
| II.A France | 3,35 | 3,5 ± 0,25 |
| II.B Allemagne | 3,31 | 3,5 ± 0,25 |
| II.C Royaume-Uni | 3,33 | 3,5 ± 0,25 |
| II.D Pays-Bas | 3,36 | 3,5 ± 0,25 |
| III — Analyse comparative (dont 1 page paysage) | 3,90 | 4 |
| **Total I à III** | **20,38** | **21 ± 1** |

## 2. Atomes d'exigence dus en P6

Sur les 171 atomes dus, 169 sont VERIFIED et 2 sont UNVERIFIABLE : E283 (nouveau) et E288 (motif inchangé depuis P3). E161 passe à VERIFIED. Les critères sont recalculés par `tools/req_p6.py`, qui rend le .docx avec LibreOffice, mesure les parties et lit les titres, les tableaux et les notes. Le PDF de mesure reste hors du projet.

| Atome | Objet | État | Preuve |
|---|---|---|---|
| E009-E012 | Raison d'être des 4 pays (Partie I §3) | VERIFIED | Faits vérifiés par URL (Eurostat, KfW Research, BBB) ou par la grille ; faits non étayés retirés et consignés UNVERIFIABLE (voir §5) |
| E013 | Choix de 4 pays et non 5 | VERIFIED | Les 3 motifs du guide (l.22) |
| E026 | 5 définitions verbatim | VERIFIED | Contrôle par script sur le texte du .docx |
| E029 | Grille, cœur du mandat | VERIFIED | Partie I §5 (guide l.42) |
| E071, E195 | Partie I, 3 p | VERIFIED | 3,13 p |
| E072-E078 | Titres §1 à §7 de la Partie I | VERIFIED | Titres de niveau 2 contrôlés ; §7 expose l'horizon 2020-2025 (H-02) et les 36 URL hors liste (H-22) |
| E086, E194 | Partie III, 4 p | VERIFIED | 3,90 p |
| E087 | Tableau 4 × 17 sur 1 page paysage | VERIFIED | Page 21 du rendu ; 68 cellules du .docx = feuille `synthese` = sélection mot pour mot de la feuille `grille` |
| E088 | Convergences | VERIFIED | 7 dimensions, chacune adossée à 3 à 6 cellules VERIFIED |
| E089 | Divergences | VERIFIED | 10 dimensions adossées à des cellules VERIFIED, plus les volumes en moyennes glissantes |
| E090 | Hypothèse causale | VERIFIED | Énoncée en I §2, confrontée à la grille en III §4 |
| E091, E282 | Corrélation ≠ causalité | VERIFIED | Avertissement explicite en III §5 |
| E193 | Tableau généré depuis la grille | VERIFIED | `notebooks/03_synthese.ipynb` → `build_synthese.py` |
| E196 | 21 pages + tableau | VERIFIED | 20,38 p + tableau synthétique |
| E284 | Moyennes glissantes 3 ans | VERIFIED | E284.1-E284.4, feuille `_calc` |
| E285 | Pas de qualificatif d'année sans série B1 | VERIFIED | 0 occurrence ; règle énoncée en I §7 |
| E283 | Corpus Delors | UNVERIFIABLE | Référence non fournie (H-13) ; corpus non cité |
| E161 | Atomico dans les 4 sections et en Partie III | VERIFIED | E149.1, E149.2, E149.3, E149.5 |

## 3. Contenu rédigé

**Partie I — Cadre analytique**
- **§1. Motivation :** l'écart de taille des marchés (seul le Royaume-Uni dépasse l'Allemagne en volume moyen sur 2020-2025, selon KfW Research), avec des dispositifs publics de même nature dans les 4 pays.
- **§2. Question et hypothèse :** H = l'État LP dans des fonds privés et par matching (C1, C3) s'accompagne d'un volume early stage plus élevé (B1).
- **§3. Choix des pays :** les 3 motifs du guide et la raison d'être de chaque pays, vérifiée fait par fait.
- **§4. Définitions :** les 5 définitions verbatim et la règle de conversion des devises.
- **§5. Grille :** le tableau 1 des 17 variables.
- **§6. Sources :** les classes A, B et C, et le registre de 102 URL (82 A, 16 B, 4 C).
- **§7. Limites :** horizon 2020-2025, sources hors liste, pilier B en n/a, valeurs non conformes exclues de tout classement, aucune année qualifiée.

**Partie III — Analyse comparative croisée**
- **§1 :** tableau synthétique 4 × 17 sur une page paysage. Il contient 35 cellules renseignées et 33 n/a, dont les 32 cellules du pilier B et C4 Royaume-Uni.
- **§2. Convergences :**
  - investisseur public de référence et contrôle public (A1) ;
  - LP publics à part bornée ou conditionnée (C1) ;
  - co-investissement (C2), dont le rang pari-passu ou subordonné n'est documenté nulle part ;
  - incitation fiscale (A3) ;
  - pilotage sous tutelle (A5) ;
  - lacunes statistiques communes, et définition de l'early stage par Atomico.
- **§3. Divergences :**
  - dates de création et cadre juridique (loi contre revue de politique au Royaume-Uni) ;
  - incitation à la R&D contre incitation à l'investisseur ;
  - stade visé par les instruments directs ;
  - échelle des LP ;
  - garantie absente au Royaume-Uni et formes de matching ;
  - mesures d'origine des capitaux non homogènes ;
  - volumes en moyennes glissantes 2023-2025 : FR 7 833 M€, UK 12 410 M€, DE 866 M€ (phase seed) et 2 972 M€ (phase start-up). Ces chiffres sont présentés sans classement, car leurs périmètres diffèrent.
- **§4. Hypothèse :** elle n'est pas testable sur la grille. C1 et C3 sont présentes dans les 4 pays, et B1 est en n/a partout. Les leviers déclarés par les opérateurs ne sont pas homogènes : 4,8 fois l'apport, 1,5 Md€ mobilisés, 7,5 Md£ visés, 14,6 Md€ levés.
- **§5. Avertissement :** corrélation ≠ causalité, avec deux exemples de coexistence non causale.

**Partie II — compléments liés au passage en A4**
- **Moyennes glissantes :** une par pays.
- **KfW Research :** les ratios VC/PIB (DE 0,24 %, UK 0,73 %) et le soutien public au marché français (Plan Deeptech, initiative Tibi).
- **Royaume-Uni :** le Future Fund de 2020.
- **Pays-Bas :** l'évolution du nombre de tours, et la note du guide sur le biais Dealroom.
- **Sections D :** une 4e phrase par pays ; la règle du guide en admet 3 ou 4.

**Mise en forme**
- Le paper compte 255 notes de bas de page, qui portent 392 atomes LOCKED.
- Les tableaux sont exemptés de note par phrase (H-23) ; leurs légendes sont annotées.

## 4. Sources et atomes nouveaux

- **4 sources ajoutées** ; le registre compte 102 URL.
  - **KfW Research, 2 sources hors liste :** une Meldung du 11/12/2025 et le *Volkswirtschaft Kompakt* n° 255. Leur type d'éditeur reprend l'atome LOCKED E163.14.
  - **British Business Bank (sur la liste du guide) :** les données finales du Future Fund.
  - **Eurostat (hors liste) :** la note sur le PIB 2025. Son type d'éditeur est établi par la page elle-même (E163.15, office statistique de l'UE, classe A).
- **106 atomes LOCKED ajoutés :**
  - 12 faits sourcés par URL ;
  - 33 reprises du guide ;
  - 58 atomes `calc:` : 4 moyennes glissantes et 54 phrases d'analyse ;
  - 3 atomes `file:` : le registre, le format des notes et la feuille `synthese`.
- **5 atomes UNVERIFIABLE :**
  - E009.5 : « forte croissance 2020-2025 » pour la France. La série EY tous stades recule de 13,5 à 7,4 Md€ entre 2022 et 2025 ;
  - E009.6 : « économie de référence », un qualificatif non mesurable ;
  - E012.3 : « taille moyenne » des Pays-Bas ;
  - E012.4 : « écosystème densifié » aux Pays-Bas ;
  - E283.1 : corpus Delors.

## 5. Observations

- **Raisons d'être du guide :** quatre affirmations du guide ne sont pas reprises comme des faits : la forte croissance du VC early stage français, la France « économie de référence », la taille moyenne et la densification de l'écosystème néerlandais. Pour la France, la Partie I §3 indique explicitement que la croissance n'est pas établie.
- **Seuil ~15 M€ :** la définition verbatim de l'early stage contient un montant. Elle porte donc le tag [A] exigé par le contrôle C9, comme en P5. C'est le seul écart avec le texte du guide.
- **Hypothèse causale :** elle est formulée pour être testée, mais la grille ne le permet pas. Ce constat est le résultat de la Partie III §4.
- **Ratios KfW Research :** seuls les ratios cités dans le texte de KfW sont repris (DE 0,24 %, UE 0,23 %, UK 0,73 %). Les valeurs lues sur le graphique (FR, NL) ne le sont pas, car l'association entre pays et valeur n'est pas fiable dans l'extraction.

## 6. Actions humaines (H-08)

1. Importer le nouveau `sources/zotero_library.ris`, qui compte 102 sources.
2. Archiver dans `data/raw/germany/` le *Volkswirtschaft Kompakt* n° 255 de KfW Research.
3. Si vous l'avez : la référence du corpus Delors. Elle permettrait de citer cet hommage en Partie III §5 (E283).

## 7. Reprise

Commande suivante : `PHASE P7`, en joignant `vc-early-stage-eu-comparative_P6.zip`. P7 rédige la Partie IV (2 p) et l'Executive Summary (2 p), puis fait la révision globale (E016, périodisation) pour un paper de 25 pages en version 1.
