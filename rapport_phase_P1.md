# RAPPORT DE PHASE — P1 (Semaine 1 du guide) — Projet T7

- Début de phase (T0) : 2026-12-10T18:24:46Z
- Commande : `PHASE P1`
- Autotest : `python3 autotest_t7.py . P1 2026-12-10T18:24:46Z` → **résultat en fin de rapport**
- Livrable guide (l.227) : grille France complète + bibliographie France, 50-70 % rempli

## 1. Atomes d'exigence dus en P1 (atoms_due.json : 19)

| Atome | Objet (guide) | État | Preuve |
|---|---|---|---|
| E103 | France Invest « Activité des acteurs… » (l.123) | VERIFIED | E103.1, _sources classe A |
| E104 | Bpifrance Rapport annuel (l.124) | VERIFIED | E104.1 (rapport annuel EPIC 2025) |
| E105 | FINN+ (l.125) | **UNVERIFIABLE** | E105.1 — source introuvable sous ce nom |
| E106 | Baromètre EY du capital-risque (l.126) | VERIFIED | E106.1, classe B |
| E107 | Dealroom.co France (l.128) | VERIFIED | E107.1, classe B |
| E108 | Documents France 2030 (l.131) | VERIFIED | E108.1 (info.gouv.fr, pages SGPI) |
| E109 | Loi PACTE sur Légifrance (l.132) | VERIFIED | E109.1 |
| E110 | Loi Industrie Verte (l.133) | VERIFIED | E110.1 (texte JO, copie FAOLEX) |
| E111 | Plan Deeptech (l.134) | VERIFIED | E111.1 (dossier de presse France 2030, 9/01/2023) |
| E112 | Rapport annuel Caisse des Dépôts (l.135) | VERIFIED | E112.1 (rapport d'activité 2024) |
| E113 | InfoGreffe + Pappers (l.127) | VERIFIED (portée P1) | aucune entreprise nommée dans paper/Annexe 4 en P1 |
| E114 | Sifted / Echos START / Maddyness = contexte (l.138) | VERIFIED | 0 usage dans les livrables |
| E168 | Arborescence projet (l.221) | VERIFIED | data/, notebooks/, outputs/, paper/, sources/ |
| E169 | git init + dépôt vc-early-stage-eu-comparative (l.222) | VERIFIED | .git présent ; dépôt distant = action humaine |
| E170 | grille_comparative.xlsx 17 × 4 (l.223) | VERIFIED | feuille `grille` |
| E171 | Bibliothèque Zotero par pays (l.224) | VERIFIED | `sources/zotero_library.ris`, 19 entrées KW FR |
| E172 | Collecte sources FR (l.225) | VERIFIED | 19 URL + date d'accès dans `_sources` ; PDF listés dans `data/raw/france/A_TELECHARGER.txt` |
| E173 | Grille France 17 cellules (l.226) | VERIFIED | 9 cellules sourcées + 8 n/a documentés |
| E174 | Livrable semaine 1 (l.227) | VERIFIED | présent rapport (§2, §3) |

Blocs multi-phases ouverts en P1 (portion P1 traitée, état final fixé en P3/P8) : E001, E005, E014, E015, E017-E025, E027, E028, E030-E063 (portion FR), E102, E163-E165, E232-E239 (contrôle d'outillage consigné), E280, E281.

## 2. Taux de remplissage de la grille France

**9 / 17 cellules sourcées = 52,9 %** (cible du guide : 50-70 %). Les 8 autres cellules sont en n/a documenté (raison + ce qu'il faudrait pour vérifier).

| Variable | Statut FR | Contenu vérifié (résumé) |
|---|---|---|
| A1 | sourcée | Bpifrance « French Sovereign Fund » ; loi n°2012-1559 du 31/12/2012 (EPIC né en 2005, ex-OSEO) ; structure mixte direct + fonds de fonds ; EPIC Bpifrance et CDC 49,18 % chacun. AUM global : n/a |
| A2 | sourcée | Plan deeptech confié à Bpifrance en 2019 ; ~1,5 Md€ déployés au 9/01/2023 ; stratégie France 2030 start-ups industrielles et deep tech 2,3 Md€ ; cibles pre-seed → série A ; subventions/avances, prêts, investissement + fonds de fonds |
| A3 | sourcée | CIR + JEI (créé en 2004) ; 23 526 bénéficiaires CIR en 2023, créance 7 850 M€ (toutes entreprises). Montant moyen : n/a |
| A4 | sourcée | Loi PACTE n° 2019-486 (2019) ; PEA-PME ouvert aux FPCI et aux obligations convertibles |
| A5 | sourcée | SGPI, sous l'autorité du Premier ministre ; Bpifrance opérateur de France 2030 |
| B1-B8 | n/a | aucune source fetchée n'isole pre-seed + seed + série A (section 1.3) ; valeurs relevées conservées en commentaire « NON CONFORME 1.3 » |
| C1 | sourcée | Fonds de fonds Bpifrance (76 investissements, 1,8 Md€ en 2025 ; 21,7 Md€ sous gestion) ; FNA géré pour l'État par Bpifrance ; FNA 3 doté de 400 M€ |
| C2 | sourcée | French Tech Seed : co-investissement aux côtés des premiers financeurs privés, obligations convertibles de 50 à 250 k€, premières levées, deep tech. Pari-passu/subordonné : n/a |
| C3 | sourcée | FNA : 14,6 Md€ levés par les sociétés des fonds partenaires ; taux d'emprise 45 % → 29 % ; French Tech Seed : contrepartie privée requise |
| C4 | sourcée | Garantie de fonds propres Relance : PME innovantes, apports de sociétés de capital-risque, quotité 50 % (70 % < 3 ans), 10 ans, plafond d'indemnisation 30 % (fiche Banque de France 05/2022) |

Grille annuelle (feuille `B_annuel`) : colonnes 2019 (référence pré-crise, H-03) puis 2020 à 2025, aucune colonne 2026 (H-02).

## 3. Bibliographie France (registre `_sources`, export `sources/zotero_library.ris`)

| # | Source | Classe | Liste guide |
|---|---|---|---|
| 1 | France Invest — Activité des acteurs du capital-investissement français 2024 | A | oui |
| 2 | Bpifrance EPIC — Rapport annuel 2025 | A | oui |
| 3 | EY — Baromètre du capital-risque en France, bilan 2025 | B | oui |
| 4 | Dealroom — France startup ecosystem profile | B | oui |
| 5 | France 2030 — Gouvernance unifiée (SGPI) | A | oui |
| 6 | Légifrance — Loi PACTE n° 2019-486 | A | oui |
| 7 | Loi n° 2023-973 Industrie verte (texte JO, copie FAOLEX) | A | oui |
| 8 | France 2030 — dossier de presse plan deeptech (9/01/2023) | A | oui |
| 9 | Caisse des Dépôts — Rapport d'activité 2024 | A | oui |
| 10 | France 2030 — FNA 3 (29/02/2024) | A | oui |
| 11 | MESR — Le CIR en 2023 (provisoire) | A | non (type E163.1) |
| 12 | MESR — Le CIR en 2019 (publication longue) | A | non (type E163.1) |
| 13 | economie.gouv.fr — PACTE : financer la croissance des entreprises | A | non (type E163.2) |
| 14 | DGE — Stratégie start-ups industrielles et deep tech (20/01/2022) | A | non (type E163.3) |
| 15 | DGE — AMI label French Tech Seed | A | non (type E163.3) |
| 16 | Bpifrance — Private Equity / Funds of funds | A | non (type E112.1) |
| 17 | Bpifrance — Bilan d'activité 2025 | A | non (type E112.1) |
| 18 | Banque de France — Fiche 504 Les garanties Bpifrance | A | non (type E163.4) |
| 19 | Banque de France — présentation institutionnelle | A | non (type E163.4) |

Toutes les sources sont d'accès gratuit (E102). Aucune source [C] n'alimente une cellule.

## 4. Atomes UNVERIFIABLE (retirés du livrable, consignés au journal)

| Atome | Objet | Motif | Ce qu'il faudrait |
|---|---|---|---|
| E105.1 | FINN+ | aucune page portant ce nom ; seule « l'Observatoire de la Fintech » apparaît | URL officielle de FINN+, ou décision de remplacement par l'Observatoire de la Fintech (H-22) |
| E032.1 | AUM global Bpifrance | non publié dans le rapport EPIC 2025 | rapport de Bpifrance Investissement |
| E040.1 | CIR moyen par entreprise | non publié ; le ratio n'est pas une dérivation admise par H-21 | publication MESR, ou extension de H-21 aux ratios |
| E048.4 / E049.3 | B1 / B2 conformes 1.3 | EY = tous stades + growth ; France Invest = sans stade, déclaratif, entreprises ≠ tours | série par stade (export Dealroom « startup $0–15M » ou équivalent) |
| E050.1 | B3 ticket médian | non publié | médianes par stade (Dealroom, Atomico) |
| E051.4 | B4 % par secteur | EY : montants absolus tous stades | ventilation sectorielle early stage |
| E052.1 | B5 siège du lead | aucune mesure | donnée par siège de l'investisseur lead |
| E053.1 | B6 abondement A → B | aucune source publique | cohortes Dealroom/PitchBook (payant) |
| E054.1 | B7 exits | graphique Dealroom non renseigné | série d'exits M&A + IPO |
| E055.1 | B8 licornes | chiffres Dealroom incohérents sur la même page (56 / 70 / 122) | série annuelle cohérente A ou B |
| E060.1 | C2 pari-passu/subordonné | rang des obligations convertibles non qualifié | règlement du fonds French Tech Seed |

## 5. Observations d'exécution

- Accès refusés : bpifrance.fr (client_error), aides-territoires.beta.gouv.fr (robots_disallowed), tresor.economie.gouv.fr (robots inaccessibles), economie.gouv.fr/actualites (client_error), mentions légales préfecture Normandie (client_error) ; vie-publique.fr ne renvoie que l'avertissement JavaScript. La fiche préfectorale sur la garantie de fonds propres n'est pas retenue (type d'éditeur non vérifiable, H-22 condition 4).
- L'outil web fetch sert des copies en cache ; leur horodatage figure dans la colonne `copie_outil_web_fetch` de `_sources`.
- Écart signalé : la page bpifrance.com (« as of December 2025 ») indique 21,5 Md€ d'actifs sous gestion en fonds de fonds, le bilan d'activité 2025 indique 21,7 Md€. La grille retient le bilan d'activité (E058.2).
- La page Légifrance utilisée (article 169 de la loi PACTE) sert uniquement au nom et à la date de la loi ; la disposition de financement (E044.1) provient d'economie.gouv.fr.
- Toutes les valeurs EY et France Invest relevées sont NON CONFORMES 1.3 : elles sont conservées en commentaire (B_annuel, B4) et exclues de la grille.
- La tutelle A5 reprend le libellé de la page (« la Première ministre ») : la fonction de tutelle est celle du Premier ministre.

## 6. Outillage (contrôle §3)

python 3 + pandas 3.0.5, matplotlib 3.11.2, plotly 7.2.0 (installé par pip en P1), openpyxl 3.1.5, python-docx, pandoc 3.1.3, LibreOffice 24.2.7.2, pdftoppm 24.02.0, git 2.43.0. Zotero absent → substitut `.ris` (H-07).

## 7. Hypothèses appliquées

H-01, H-02, H-03, H-04, H-06, H-07, H-08, H-17, H-18, H-19, H-20, H-21, H-22 (consignées au journal, `kind:"hypothesis"`). Couleurs : navy #1F2A44 / gold #B8912F par défaut (H-10), remplaçables par vos codes.

## 8. Actions humaines (H-08)

1. Créer le dépôt GitHub `vc-early-stage-eu-comparative` et pousser le dossier (git est initialisé, aucun commit n'a été fait).
2. Importer `sources/zotero_library.ris` dans Zotero (bibliothèque `sources_T7`, collection FR).
3. Télécharger les PDF listés dans `data/raw/france/A_TELECHARGER.txt` dans `data/raw/france/`.
4. Décider pour FINN+ (URL officielle, ou remplacement par l'Observatoire de la Fintech).
5. Pour remplir B1-B8 en P3 : joindre tout export par stade (Dealroom, Atomico, France Invest) dont vous disposez.

## 9. Reprise

Commande suivante : `PHASE P2`, en joignant `vc-early-stage-eu-comparative_P1.zip` (journal, grille, registre, atoms_due.json).

## 10. Résultat de l'autotest

Exécuté le 2026-12-10T18:40:48Z : `python3 autotest_t7.py . P1 2026-12-10T18:24:46Z` → `{"pass": true, "failed": []}` (code retour 0).
Contrôles passés : C0, C1, C2, C3, C5, C6, C7, C8, C10, C11, C12, C13 (C4 réservé à FINAL ; C9 et C14 sans objet en P1, aucun paper ni annonce LinkedIn).
Journal : 328 lignes ; 66 atomes LOCKED (tous annotés dans la grille) ; 12 atomes UNVERIFIABLE ; 19 URL au registre `_sources`.

**Statut : PHASE P1 LIVRÉE.**
