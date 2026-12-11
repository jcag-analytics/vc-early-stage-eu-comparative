# RAPPORT DE PHASE — P3 (Semaine 3 du guide) — Projet T7

- Début de phase (T0) : 2026-12-10T21:01:37Z
- Commande : `PHASE P3`, avec l'état joint `vc-early-stage-eu-comparative_P2.zip` (contenu identique à l'état livré en P2)
- Autotest : `python3 autotest_t7.py . P3 2026-12-10T21:01:37Z` → **`{"pass": true, "failed": []}`** (code retour 0)
- Livrable guide (l.236-242) : grille complète pour les 4 pays, 95-100 % des 68 cellules remplies ou n/a documentées → **68/68 (100 %)**

## 1. Atomes d'exigence dus en P3

Sur les 124 atomes dus en P3, 49 étaient déjà clos en P1 ou P2 et le restent (E103-E138, E168-E178, E286, E287). Les 75 autres ont été traités dans cette phase : **73 VERIFIED** et **2 UNVERIFIABLE** (E161, E288). Les critères de sortie sont recalculés par `tools/req_p3.py` sur la grille et le journal réels.

| Atome(s) | Objet | État | Preuve |
|---|---|---|---|
| E015 | Colonne 2019 (référence pré-crise) | VERIFIED | `B_annuel` : colonne 2019 distincte de 2020-2025, pas de 2026 (H-02, H-03) |
| E019 | Classement du VC public | VERIFIED | 23 cellules sourcées A1, A2, C1-C4 classées (fonds de fonds / fonds directs / co-investissement, ou « hors catégories » pour les garanties) |
| E020 | B1 en M€, montants publics | VERIFIED | 4 cellules B1 en n/a ; valeurs relevées en commentaire, converties en M€ |
| E021 | Conversion GBP | VERIFIED | 25 atomes en GBP, tous convertis (E021.11-E021.31) ; taux BCE 2014, 2017, 2018, 2021, 2024 et 2025 dans `_fx` |
| E022-E024 | Annonces retirées, définition du deal, extensions | VERIFIED | 9 sources × 3 lignes dans `_methodo` ; aucune source ne documente ces points → « non conforme 1.3 » |
| E025, E281 | B5 = siège du lead | VERIFIED | 4 cellules B5 en n/a ; la seule valeur relevée (E052.31) précise ce qu'elle mesure réellement |
| E030-E063 | 34 composantes × 4 pays | VERIFIED | chaque composante est VERIFIED, ou n/a avec un atome UNVERIFIABLE, dans les 4 cellules ; le détail par pays figure dans le journal |
| E064, E065, E182, E183 | Complétude | VERIFIED | 68 cellules, 0 vide ; 35 sourcées avec URL + extrait ; 33 n/a avec raison |
| E102 | Gratuit ou payant | VERIFIED | colonne `acces` renseignée pour les 89 sources ; 8 portent la mention payante ou réservée |
| E139-E148, E179 | 10 sources NL | VERIFIED | NVP, Techleap (rapport et position paper), Invest-NL, Dutch Future Fund, Dealroom, ministère, Innovatiebox, WBSO, Nationaal Groeifonds |
| E150-E158 | Sources transnationales | VERIFIED | Atomico, Dealroom Europe, KPMG, OECD SME Outlook (remplace OECD Entrepreneurship at a Glance, H-14), OECD STI Outlook, ESBFO, EIF VC Survey, European Innovation Scoreboard (remplace State of the Innovation Union, H-15), PitchBook |
| E159, E160 | Sifted « State of Startups », CB Insights « European Tech Report » | VERIFIED | critère tenu par la consignation UNVERIFIABLE (E159.1, E160.1) : aucune publication de ce titre n'a été trouvée |
| E149 | Croisement transnational de B1, B2, B4 et B5 | VERIFIED | 16 lignes « Croisement transnational » dans `_methodo`, chacune annotée, écart consigné |
| E180 | 17 cellules NL | VERIFIED | 9 sourcées (A1-A5, C1-C4), 8 n/a (B1-B8) |
| E181 | Atomico, EIF et OCDE utilisés pour croiser | VERIFIED | Atomico (B1, B4, B5), EIF (C1 NL, B1), OCDE (A1 FR, DE, NL ; B1, B2) |
| **E161** | Atomico cité dans les 4 sections pays et en Partie III | **UNVERIFIABLE** | le paper n'est pas encore rédigé (voir § 4) |
| **E288** | Valeurs NL Dealroom croisées avec la NVP | **UNVERIFIABLE** | croisement qualitatif seulement (voir § 4) |

## 2. Taux de remplissage (68 cellules)

| Pays | Cellules sourcées | n/a documentés | Taux sourcé |
|---|---|---|---|
| France | 9 (A1-A5, C1-C4) | 8 (B1-B8) | 52,9 % |
| Allemagne | 9 (A1-A5, C1-C4) | 8 (B1-B8) | 52,9 % |
| Royaume-Uni | 8 (A1-A5, C1-C3) | 9 (B1-B8, C4) | 47,1 % |
| Pays-Bas | 9 (A1-A5, C1-C4) | 8 (B1-B8) | 52,9 % |
| **Total** | **35** | **33** | **68/68 traitées (51,5 % sourcées)** |

Contenu de la colonne NL :

| Variable | Pays-Bas |
|---|---|
| A1 | Invest-NL, institution nationale de promotion ; société créée le 12/12/2019 ; capital de 1,7 Md€ ; 400 M€ engagés en 2025 ; investit en direct et en fonds ; actionnaire unique : ministère des Finances. AUM : n/a |
| A2 | Seed Capital-regeling : prêt de l'État sans intérêt (12 ans maximum) aux fonds, qui investissent de 100 000 € à 5 M€ dans des technostarters ; 131 fonds Seed ont reçu un prêt. Deep Tech Fund : 250 M€ au lancement (dont 175 M€ du ministère EZK), porté à 610 M€ en 2026 |
| A3 | WBSO 2025 : 18 932 entreprises, dont 2 389 starters, pour 1,9 Md€ d'avantage fiscal ; Innovatiebox au taux effectif de 9 %. Moyenne par entreprise : n/a |
| A4 | Machtigingswet oprichting Invest-NL, en vigueur le 4/12/2019 : capital de 1,7 Md€ pour la mission d'investissement, ciblage des start-ups et scale-ups ; Nationaal Groeifonds (2020) : 20 Md€ sur cinq ans |
| A5 | RVO (Seed Capital, WBSO) et Invest-NL ; tutelle datée selon H-16 : EZK (2020), création de KGG (2 juillet 2024), EZ (2025), EZK (2026) ; Techleap prolongé de 3 ans ; 25 M€ du ministère dans la part d'Invest-NL au DFF |
| C1 | Dutch Future Fund : 150 M€ d'Invest-NL et 150 M€ de l'EIF pour des fonds de VC et de growth ; tickets d'Invest-NL de 5 à 25 M€ par fonds, dans des fonds d'au moins 50 M€ qui investissent aux Pays-Bas au moins le double |
| C2 | Deep Tech Fund : fonds de co-investissement au sein d'Invest-NL, facteur de mobilisation d'environ 2,4. Rang pari passu ou subordonné : n/a |
| C3 | Seed Capital : au moins 3 actionnaires indépendants apportent au minimum autant que le prêt public ; prêt plafonné à 12 M€ par fonds |
| C4 | Groeifaciliteit : garantie de 50 % sur les prêts subordonnés et les participations ; dernière ouverture close le 31/12/2024 |

## 3. Conversions et croisements

- **Taux de change.** Les taux sont ceux de la BCE, en moyenne annuelle, tirés du tableau II.3 de la Bundesbank (atomes E021.1-E021.6, classe A). Pour la livre : 0,80612 (2014), 0,87667 (2017), 0,88471 (2018), 0,85960 (2021), 0,84662 (2024), 0,85679 (2025) £ pour 1 €.
- **Montants convertis** (H-21, détail dans `_calc`) :
  - capacité de la BBB : 25,6 Md£ = 29 879,0 M€ ;
  - EIS 2024-25 : 1 575 M£ = 1 860,3 M€ ;
  - SEIS 2024-25 : 276 M£ = 326,0 M€ ;
  - Future Fund: Breakthrough : 375 M£ = 436,2 M€ ;
  - British Patient Capital : 2,5 Md£ = 2 825,8 M€.
- **Règles d'année** : une page sans date est convertie au taux 2025 ; l'année fiscale britannique 2024-25 au taux 2024.
- **Seul écart chiffré entre sources (UK, B1, 2025)** : 14 355,9 M€ pour la BBB (equity des petites entreprises, tous stades) contre 12 389,4 M€ pour Atomico (14 Md$, tech VC hors biotech). Aucune des deux valeurs n'est early stage.
- **Autres croisements B1, B2, B4 et B5** : les sources transnationales fetchées ne publient pas de valeur early stage par pays. L'écart est donc consigné de façon qualitative : définition par taille de tour chez Atomico (moins de 15 M$), tendances mondiales de l'OCDE, parts européennes par secteur.
- **Concordances relevées** :
  - OCDE : Bpifrance détient 45 % en direct et 55 % en fonds de fonds ; KfW Capital a été créée en 2018 et n'investit que via des fonds ; Invest-NL relève du ministère des Finances ;
  - EIF : les 25 M€ du ministère EZK dans le DFF, chiffre qu'Invest-NL donne aussi.
- **Divergence sur le DFF** : l'EIF parle de 300 M€ rendus disponibles, Invest-NL de 1,5 Md€ de capital mobilisé au total.

## 4. Atomes UNVERIFIABLE (P3)

| Atome | Objet | Motif | Déblocage |
|---|---|---|---|
| **E288** (exigence) | Écart chiffré entre Dealroom et la NVP | La valeur annuelle de la NVP n'existe que dans le Trendrapport (xlsx/pptx), que l'outil ne sait pas lire. La NVP indique seulement que les chiffres du Quarterly Startup Report diffèrent des siens (E288.1) | Joindre le Trendrapport Nederland 2007–2025 (xlsx) |
| **E161** (exigence) | Atomico cité dans les Parties II.x et III | Ces parties ne sont pas encore rédigées. Atomico est déjà inscrit (E150.1) et sert aux croisements des 4 pays | Citer E150.1 et E149.x lors de la rédaction (P4-P6) |
| E032.31 | AUM d'Invest-NL | Les sources donnent le capital, les engagements et le capital mobilisé, mais pas l'encours | Encours géré, dans les comptes 2025 |
| E040.31 | Montant moyen WBSO par entreprise | Ce ratio n'est pas une dérivation admise par H-21 | Moyenne publiée par RVO, ou extension de H-21 |
| E048.35-E055.32 | B1-B8 NL conformes 1.3 | Les sources publient des totaux tous stades, des trimestres isolés ou des variations | Série par stade de tour (Dealroom ou NVP) |
| E060.31 | Rang du Deep Tech Fund | Le rang n'est pas qualifié dans les pages fetchées | Conditions d'investissement du DTF |
| E159.1, E160.1 | Sifted « State of Startups », CB Insights « European Tech Report » | Aucune publication de ce titre trouvée | URL à fournir |

## 5. Observations

- **Valeurs B NL relevées mais non retenues** (en commentaire) :
  - Techleap/Dealroom : 3,1 Md€ en 2024 tous stades, avec une baisse de 23 % de l'early stage, une variation sans niveau ;
  - Quarterly Startup Report : 2,5 Md€ en 2025 ;
  - Q4 2025 : 24 tours seed et 20 tours pre-seed ;
  - Dealroom : stock de 1 140 entreprises pre-seed, 830 seed et 480 série A ;
  - santé : 12 % du VC ;
  - participation domestique de 61 % à 15 % dans les tours de 50-100 M€ ;
  - une seule IPO (Nebius) ;
  - deux licornes en 2024.
- **Classe de Techleap** : B, retenue par prudence. Techleap est un programme public, mais ses chiffres viennent de Dealroom.
- **Mises à jour d'atomes d'une phase antérieure** :
  - E032.22 (UK) : affirmation mise à jour par un nouveau cycle complet, puisque la conversion est faite (E021.11) ;
  - E033.21, E033.22 et E045.21 : ajoutés pour couvrir les composantes « structure » et « organisme » du Royaume-Uni.
- **Groeifaciliteit** : la page RVO donne le 31/12/2024 comme fin de la dernière ouverture. Seule cette date est retenue.
- **Annexe 3** : inchangée depuis P2.
- **Version de l'OCDE** : la source OCDE retenue pour les croisements est *Financing SMEs and Entrepreneurs 2026* (admise selon H-22, OCDE → A).

## 6. Actions humaines (H-08)

1. Importer le nouveau `sources/zotero_library.ris` : 89 sources, collections FR, DE, UK, NL, EU et INT.
2. Archiver les fichiers listés dans `data/raw/netherlands/A_TELECHARGER.txt`, notamment le Trendrapport NVP en xlsx, qui débloque E288.
3. Si vous en disposez : exports Dealroom, Atomico ou NVP ventilés par stade de tour, pour remplir B1-B8 dans les 4 pays.

## 7. Reprise

Commande suivante : `PHASE P4`, en joignant `vc-early-stage-eu-comparative_P3.zip`. P4 ouvre la rédaction du paper (7 pages, 4 graphiques). E161 se clôt pendant la rédaction des Parties II.x et III.
