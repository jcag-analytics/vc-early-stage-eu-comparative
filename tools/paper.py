# -*- coding: utf-8 -*-
"""Construit paper/T7_VC_Early_Stage_Comparative.docx : Partie I [P6], Partie II (II.A France, II.B Allemagne [P4], II.C Royaume-Uni,
II.D Pays-Bas [P5]), Partie III [P6] avec le tableau synthétique sur une page paysage.
Chaque phrase porte une note de bas de page = annotation(s) des atomes LOCKED du journal (H-23, C13).
Usage : python3 tools/paper.py <racine>"""
import sys, os, json, re, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paper_sections_p5 import UK, NL
from paper_sections_p6 import P1, P3_TABLE, P3
from paper_sections_p7 import P4, ES
WITH_ES = os.environ.get("T7_ES", "1") == "1"  # E198 : l'Executive Summary est ajouté une fois ses atomes consignés
from openpyxl import load_workbook
from xml.sax.saxutils import escape as xesc

ROOT = sys.argv[1]
lat = {}
for l in open(os.path.join(ROOT, "execution_log.jsonl"), encoding="utf-8"):
    if l.strip():
        e = json.loads(l)
        if e.get("kind") == "claim":
            lat[e["atom_id"]] = e
locked = {k: v for k, v in lat.items() if v["state"] == "LOCKED"}


def annot(a):
    v = locked[a]
    return f'src: {v["source_url"]} | extrait: "{v["verbatim"]}" | atome: {a} | [{v["reliability"]}]'


def esc(t):
    return re.sub(r'([\\`*_$<>\[\]^~#])', r'\\\1', t)


TITLE = ("Comment les politiques publiques nationales façonnent la structure du VC early stage européen — "
         "comparatif 4 pays (France, Allemagne, Royaume-Uni, Pays-Bas)")
PB = "```{=openxml}\n<w:p><w:r><w:br w:type=\"page\"/></w:r></w:p>\n```"

# Chaque paragraphe = liste de phrases (texte, [atomes]) ; ("FIG", fichier) insère une figure.
FR = {
 "A. Dispositif public national": [
  [("Bpifrance se présente comme le fonds souverain français, et sa création a été officialisée par la loi du 31 décembre 2012 [A].", ["E030.1", "E031.1"]),
   ("Son actionnaire public, l'EPIC Bpifrance, est un établissement public industriel et commercial né en 2005 sous le nom d'OSEO [A].", ["E034.2", "E031.2"]),
   ("L'EPIC Bpifrance et la Caisse des Dépôts détiennent chacun 49,18 % du capital de Bpifrance [A].", ["E034.1"]),
   ("Bpifrance investit à la fois en direct et par des fonds de fonds, ce qui en fait une structure mixte [A].", ["E033.1"]),
   ("L'OCDE confirme ce partage : le portefeuille de Bpifrance est investi à 45 % en direct et à 55 % en fonds de fonds [A].", ["E181.1"]),
   ("L'encours le plus large publié est celui de l'activité Fonds de fonds, soit 21,7 Md€ fin 2025 [A].", ["E058.2"])],
  [("Le programme direct de soutien à l'innovation est le plan deeptech, confié par l'État à Bpifrance en 2019 [A].", ["E035.1"]),
   ("Bpifrance y a déployé près de 1,5 Md€ en près de quatre ans, selon le bilan du 9 janvier 2023 [A].", ["E036.1"]),
   ("La stratégie France 2030 « Start-ups industrielles et deep tech » est dotée de 2,3 Md€ [A].", ["E036.2"]),
   ("Le plan couvre le pre-seed, par une bourse réservée aux entreprises de moins d'un an, et fait levier sur une première levée en série A [A].", ["E037.1", "E037.2"]),
   ("Son mix associe subventions et avances remboursables jusqu'à 2 M€ par entreprise, 1,2 Md€ en investissement direct et 1,1 Md€ en fonds de fonds [A].", ["E038.1", "E038.2"])],
  [("Côté fiscal, 23 526 entreprises bénéficient du crédit d'impôt recherche en 2023, pour une créance de 7 850 M€ toutes tailles confondues [A].", ["E041.1"]),
   ("Le statut de jeune entreprise innovante, créé en 2004, est réservé aux PME qui mènent des projets de R&D et se cumule avec le CIR [A].", ["E039.2", "E039.3"]),
   ("La loi-cadre la plus récente est la loi PACTE du 22 mai 2019, qui ouvre le PEA-PME aux FPCI et aux obligations convertibles [A].", ["E042.1", "E043.1", "E044.1"])],
  [("Le pilotage relève du Secrétariat général pour l'investissement, placé sous l'autorité du Premier ministre [A].", ["E045.1", "E046.1"]),
   ("L'État distribue les financements de France 2030 par des opérateurs, parmi lesquels figure Bpifrance [A].", ["E047.1", "E047.2"])],
 ],
 "B. Structure du VC early stage résultante": [
  [("Aucune série française publiée n'isole le pre-seed, le seed et la série A : les huit variables B1 à B8 restent en n/a dans la grille.", ["E184.20"]),
   ("Le baromètre EY, la série nationale la plus longue, classe comme capital-risque toutes les opérations de moins de 100 M€ et reclasse les autres en growth equity [B].", ["E184.9", "E048.2"]),
   ("Les montants levés par les start-up françaises passent de 13,5 Md€ en 2022 à 8,3 Md€ en 2023, 7,8 Md€ en 2024 et 7,4 Md€ en 2025, tous stades confondus [B].", ["E184.1", "E184.2", "E184.3", "E048.1"])],
  ("FIG", "fig01_fr_volume_evolution.png", "Figure 1 — France : montants levés par les start-up, tous stades, 2022-2025, en M€ ; série non conforme à la section 1.3 [B].", ["E186.1"]),
  [("Atomico définit l'early stage par la taille de tour, moins de 15 M$, et non par le stade, si bien que la série A n'est pas isolable non plus [B].", ["E149.1"]),
   ("France Invest déclare 2 689 M€ investis en capital-innovation en 2024 dans 1 206 entreprises, sans ventilation par stade [A].", ["E048.3", "E049.2"]),
   ("Le nombre de deals n'existe que tous stades confondus, soit 618 opérations en 2025 selon EY [B].", ["E049.1"])],
  [("En 2025, les logiciels lèvent 3,3 Md€, la greentech environ 1 Md€, les life sciences 970 M€ et la fintech 543 M€, tous stades [B].", ["E051.1", "E184.4", "E051.2", "E051.3"]),
   ("En 2024, les logiciels avaient levé 3 Md€, la greentech 1,9 Md€, la fintech 840 M€ et les life sciences 811 M€ [B].", ["E184.5", "E184.6", "E184.7", "E184.8"])],
  ("FIG", "fig02_fr_sector_breakdown.png", "Figure 2 — France : montants levés par secteur, tous stades, 2024 et 2025, en M€ ; série non conforme à la section 1.3 [B].", ["E186.2"]),
  [("Atomico observe qu'aux stades les plus précoces la majorité des fonds vient d'investisseurs locaux, sans mesurer le siège du lead [B].", ["E149.5"]),
   ("Le ticket médian, le passage de la série A à la série B, les exits et les nouvelles licornes ne sont pas publiés sous une forme conforme à la définition du guide.", ["E184.20"])],
 ],
 "C. Articulation public-privé": [
  [("Comme LP public, l'activité Fonds de fonds de Bpifrance a réalisé 76 investissements pour 1,8 Md€ en 2025 [A].", ["E058.1"]),
   ("Le Fonds national d'amorçage, géré pour l'État par Bpifrance, renforce les fonds actifs à l'amorçage, et sa troisième génération est dotée de 400 M€ [A].", ["E056.2", "E057.1", "E058.3"]),
   ("En co-investissement, French Tech Seed apporte de 50 à 250 k€ en obligations convertibles, aux côtés des premiers financeurs privés [A].", ["E059.1", "E059.2", "E059.3"]),
   ("Les sociétés investies par les fonds partenaires du FNA ont levé 14,6 Md€, et l'emprise moyenne du FNA est passée de 45 % à 29 % entre FNA 1 et FNA 2 [A].", ["E062.1", "E062.2"]),
   ("La garantie de fonds propres couvre 50 % des apports des sociétés de capital-risque, 70 % pour les entreprises de moins de trois ans, avec un plafond d'indemnisation de 30 % [A].", ["E063.2", "E063.3", "E063.4", "E063.5"])],
 ],
 "D. Lecture synthétique du modèle national": [
  [("Le modèle français se caractérise par un opérateur public unique, Bpifrance, qui cumule investissement direct, fonds de fonds et distribution des crédits de France 2030.", ["E184.21"]),
   ("Les instruments publics y ciblent explicitement le pre-seed, l'amorçage et la série A, du plan deeptech au FNA et à French Tech Seed.", ["E184.22"]),
   ("L'effet de levier est documenté, mais la structure early stage qui en résulte reste non mesurable, faute de série publique par stade.", ["E184.23"])],
 ],
}

DE = {
 "A. Dispositif public national": [
  [("L'équivalent allemand d'un fonds souverain tech est KfW Capital, filiale à 100 % de la KfW créée en 2018 [A].", ["E030.11", "E031.12"]),
   ("KfW Capital agit sur mandat du gouvernement fédéral et entre en 2025 dans sa huitième année d'activité [A].", ["E034.11", "E031.11"]),
   ("L'OCDE la décrit comme investissant uniquement par des fonds de VC privés, alors que KfW Capital indique investir aussi dans des start-ups et scale-ups liées à l'Allemagne [A].", ["E181.2", "E033.11"]),
   ("Elle conseille en outre le fonds de fonds Wachstumsfonds Deutschland [A].", ["E033.12"]),
   ("Fin 2025, KfW Capital est investie dans 153 fonds de VC pour environ 2,9 Md€ [A].", ["E056.11"])],
  [("Le programme direct retenu est le Zukunftsfonds, composé de modules complémentaires et doté de 10 Md€ de fonds publics jusqu'en 2030 [A].", ["E035.11", "E035.12", "E036.11"]),
   ("Plus de 13 Md€ sont disponibles d'ici 2030 pour des fonds VC et des start-ups ; parmi les modules, 500 M€ vont au HTGF Opportunity Fonds et 430 M€ au Deep Tech & Climate Fonds [A].", ["E036.12", "E038.11", "E038.12"])],
  [("La Forschungszulage, en vigueur depuis le 1er janvier 2020, est ouverte à toutes les entreprises imposables et couvre 25 % des coûts éligibles, 35 % pour les PME [A].", ["E039.11", "E039.12", "E039.13", "E039.14"]),
   ("Plus de 16 000 entreprises ont obtenu une attestation d'ici août 2025, pour un montant moyen d'environ 90 000 € [A].", ["E041.11", "E040.11"]),
   ("Environ 1,4 Md€ avaient été versés et 1,65 Md€ fixés au 1er octobre 2025 [A].", ["E041.12"])],
  [("La loi-cadre récente est le Zukunftsfinanzierungsgesetz, adopté en 2023 par le Bundestag et le Bundesrat pour les start-ups et entreprises de croissance [A].", ["E042.11", "E043.11", "E043.12"]),
   ("Elle facilite la mobilisation de capital privé et relève l'exonération de l'actionnariat salarié de 1 440 € à 2 000 € par an [A].", ["E044.11", "E044.12"])],
  [("KfW Capital coordonne le Zukunftsfonds pour le gouvernement fédéral, sous la tutelle du ministère fédéral de l'Économie, nommé en 2025 Bundesministerium für Wirtschaft und Energie [A].", ["E045.11", "E046.11", "E124.1"]),
   ("Elle investit dans des fonds VC européens avec l'ERP-Sondervermögen et le Zukunftsfonds [A].", ["E047.11"])],
 ],
 "B. Structure du VC early stage résultante": [
  [("Aucune série allemande publiée n'isole le pre-seed, le seed et la série A : les variables B1 à B8 restent en n/a dans la grille.", ["E185.20"]),
   ("Le guide signale que les données VC allemandes incluent souvent le growth equity, et la statistique du BVK classe le capital-risque en Seed, Start-up et Later Stage.", ["E126.1", "E126.2"]),
   ("Le tableau de bord de KfW Research, fondé sur Dealroom, range dans la phase start-up les séries A et B et l'early VC, ce qui empêche d'isoler la série A [A].", ["E185.1", "E185.7"]),
   ("Selon cette source, la phase seed, qui regroupe angels et seed, représente 985 M€ en 2021, 1 158 M€ en 2022, 847 M€ en 2023, 907 M€ en 2024 et 844 M€ en 2025 [A].", ["E185.6", "E185.2", "E185.3"]),
   ("La phase start-up passe de 6 544 M€ en 2021 à 2 811 M€ en 2025, et la phase scale-up de 11 240 M€ à 3 538 M€ [A].", ["E185.4", "E185.5"])],
  ("FIG", "fig03_de_volume_evolution.png", "Figure 3 — Allemagne : volume VC par phase KfW, 2021-2025, en M€ ; série non conforme à la section 1.3 [A].", ["E186.3"]),
  [("EY compte de son côté 8,4 Md€ de capital-risque en 2025, en hausse de 19 %, sans ventilation par stade [B].", ["E048.11"]),
   ("Atomico définit pour sa part l'early stage par la taille de tour, moins de 15 M$, ce qui ne recoupe pas non plus la définition du guide [B].", ["E149.1"]),
   ("Les parts sectorielles publiées portent sur le nombre de deals et non sur le volume [A].", ["E185.15"]),
   ("En 2025, la santé représente 18 % des deals, les logiciels d'entreprise 13 %, l'énergie et la fintech 10 % chacune, le transport 7 % [A].", ["E185.10", "E185.13", "E185.11", "E185.12", "E185.14"])],
  ("FIG", "fig04_de_sector_breakdown.png", "Figure 4 — Allemagne : part des deals par secteur, tous stades, 2024 et 2025, en % ; série non conforme à la section 1.3 [A].", ["E186.4"]),
  [("Pour l'origine des capitaux, KfW Research mesure la localisation de tous les investisseurs et non le siège du lead : les investisseurs américains apportent 26 % des fonds de 2025 [A].", ["E185.8"]),
   ("Les investisseurs domestiques apportent près d'un tiers des fonds la même année [A].", ["E185.9"]),
   ("Dealroom recense 93 entreprises allemandes valorisées au moins 1 Md$, un stock qui ne donne pas le nombre de nouvelles licornes par an [B].", ["E055.11"])],
 ],
 "C. Articulation public-privé": [
  [("KfW Capital intervient comme LP dans des fonds européens qui investissent en Allemagne au moins l'équivalent de son apport, avec au plus 25 M€ et 19,99 % par fonds [A].", ["E057.11", "E058.11", "E058.12"]),
   ("Ses engagements atteignent 748 M€ en 2025 [A].", ["E058.13"]),
   ("Le High-Tech Gründerfonds investit en seed jusqu'à 1 M€, comme lead ou avec des partenaires, et jusqu'à 4 M€ au total par entreprise [A].", ["E059.12", "E059.13"]),
   ("Il invite business angels et autres investisseurs comme co-investisseurs et cible les start-ups technologiques allemandes depuis 2005 [A].", ["E059.11", "E061.11"]),
   ("Les fonds soutenus investissent près de 4,8 fois l'apport de KfW Capital en Allemagne, et le Zukunftsfonds vise 30 Md€ de capital public et privé [A].", ["E062.11", "E062.12"]),
   ("Le programme INVEST rembourse aux business angels 15 % de leur investissement en franchise d'impôt [A].", ["E062.13"]),
   ("Les Bürgschaftsbanken garantissent les participations des MBG, avec une contre-garantie du Bund et du Land concerné [A].", ["E063.11", "E063.12"])],
 ],
 "D. Lecture synthétique du modèle national": [
  [("Le modèle allemand se caractérise par un investisseur public, KfW Capital, qui agit surtout comme LP dans des fonds privés, sur mandat fédéral et adossé au Zukunftsfonds.", ["E185.21"]),
   ("L'amorçage public direct passe par le High-Tech Gründerfonds, et l'effet de levier recherché sur les fonds est explicite, à 4,8 fois l'apport public.", ["E185.22"]),
   ("Comme la statistique disponible mêle séries A et B, la structure early stage au sens du guide ne peut pas être isolée.", ["E185.23"])],
 ],
}


# ---------- compléments P6 à la Partie II (passage au format A4 effectif : chaque section pays ramenée à 3,5 p ± 0,25)
def attach(body, start, atoms):
    for paras in body.values():
        for p in paras:
            if isinstance(p, list):
                for i, (t, a) in enumerate(p):
                    if t.startswith(start):
                        p[i] = (t, a + atoms)
                        return
    raise KeyError(start)


SA, SB, SC_ = "A. Dispositif public national", "B. Structure du VC early stage résultante", "C. Articulation public-privé"
FR[SA].append([("La stratégie France 2030 comprend aussi des prêts de 3 à 15 M€ pour les démonstrateurs industriels [A].", ["E038.3"])])
FR[SB].append([("Selon KfW Research, le VC français a bénéficié d'un soutien public important, dont le Plan Deeptech et l'initiative Tibi [A].", ["E009.2"]),
               ("En moyenne glissante sur 2023-2025, la série EY tous stades s'établit à 7 833 M€ [B].", ["E284.1"])])
FR[SC_].append([("French Tech Seed vise les toutes premières levées, notamment dans la deep tech, et exige une contrepartie de financement privé [A].", ["E061.1", "E061.2", "E062.3"]),
                ("La garantie de fonds propres Relance vise les PME à fort caractère innovant [A].", ["E063.1"])])
DE[SB].append([("Rapporté au PIB, le VC allemand représente 0,24 % sur 2020-2025, juste au-dessus de la moyenne de l'UE à 27, ce qui le place au milieu du classement européen [A].", ["E010.2", "E010.3"]),
               ("En volume annuel moyen, seul le Royaume-Uni le dépasse en Europe sur la même période [A].", ["E011.2", "E010.4"]),
               ("En moyenne glissante sur 2023-2025, la phase seed atteint 866 M€ et la phase start-up 2 972 M€ [A].", ["E284.2", "E284.3"])])
attach(DE, "Le guide signale que les données VC allemandes incluent souvent le growth equity", ["E078.4"])
UK[SA].append([("Pendant la pandémie, la BBB a aussi opéré le Future Fund, lancé en mai 2020, qui exigeait des investisseurs privés un apport au moins égal à celui de l'État [A].", ["E011.3", "E011.4", "E011.5"])])
UK[SB].append([("KfW Research désigne le Royaume-Uni comme le premier marché VC d'Europe, à 0,73 % du PIB [A].", ["E011.1"]),
               ("En moyenne glissante sur 2023-2025, la série BBB s'établit à 12 410 M€, growth compris [A].", ["E284.4"])])
attach(UK, "Le guide demande de ne pas agréger les flux venus de l'Union européenne", ["E078.9"])
NL[SA].append([("Le Deep Tech Fund cible les entreprises à technologie innovante et complexe [A].", ["E037.33"])])
NL[SB].append([("Le nombre de tours recule de 20 % en 2024 selon Techleap [B].", ["E049.34"]),
               ("Au deuxième trimestre 2025, le nombre de deals passe de 79 à 101, tous investissements confondus [A].", ["E049.33"]),
               ("Le guide signale un risque de surreprésentation des Pays-Bas dans les données de Dealroom, basé à Amsterdam, d'où le croisement avec la NVP.", ["E078.8", "E078.3"]),
               ("Les deux années publiées ne permettent pas de moyenne glissante sur trois ans.", ["E284.8"])])


SD = "D. Lecture synthétique du modèle national"
# P7 : compléments et retraits liés à la mise en page continue (sections pays ramenées à 3,5 p ± 0,25)
FR[SA].append([("À la différence de KfW Capital, qui n'investit que par des fonds privés, Bpifrance consacre 45 % de son portefeuille à l'investissement direct [A].", ["E184.25"])])
FR[SC_].append([("Cette garantie, accordée pour dix ans au plus, n'a pas d'équivalent recensé au Royaume-Uni [A].", ["E184.26"])])
FR[SB].append([("France Invest recense les investissements des fonds de capital-innovation, EY les levées de moins de 100 M€ : les périmètres diffèrent [B].", ["E048.3", "E048.2", "E184.9"])])
FR[SC_].append([("Le FNA et French Tech Seed visent explicitement l'amorçage, sans que leur effet soit isolable dans les séries publiées.", ["E184.27"])])
UK[SC_].append([("Comme KfW Capital en Allemagne, British Patient Capital investit dans des fonds aux côtés du privé, mais la BBB co-investit aussi en direct, avec Future Fund: Breakthrough, ce que KfW Capital ne fait pas [A].", ["E189.28"])])
UK[SA].append([("À la différence des trois autres pays, le Royaume-Uni n'a pas adopté de loi-cadre : la Patient Capital Review et l'Autumn Budget 2017 en tiennent lieu [A].", ["E189.27"])])
FR[SD][-1].append(("Comme en Allemagne et aux Pays-Bas, l'incitation fiscale y porte sur la R&D de l'entreprise, et non sur l'investisseur comme au Royaume-Uni.", ["E184.24"]))
DE[SD][-1].append(("Rapporté au PIB, le marché qui en résulte se situe au milieu du classement européen, à 0,24 %, malgré un LP public présent dans 153 fonds [A].", ["E185.24"]))
UK[SD][-1].append(("Ce modèle coexiste avec le premier marché VC d'Europe et avec l'absence de garantie publique recensée sur les fonds propres, sans que la grille relie ces constats [A].", ["E189.26"]))
NL[SD][-1].append(("Il est le seul des quatre pays où le matching early stage passe par un prêt public sans intérêt au fonds, adossé à un apport privé au moins égal.", ["E190.24"]))
UK[SB].append([("Sur 2020-2025, il est le seul pays européen dont le volume annuel moyen de VC dépasse celui de l'Allemagne, selon KfW Research [A].", ["E011.2", "E010.4"])])


FR[SB].append([("Ces montants se rapportent à la deuxième économie de l'UE, qui pèse 15,8 % du PIB de l'Union en 2025 [A].", ["E009.1"])])
DE[SA].append([("L'Allemagne est la première économie de l'UE, avec 23,8 % du PIB de l'Union en 2025 [A].", ["E010.1"])])
DE[SA].append([("En mars 2025, KfW Capital indique que onze modules du Zukunftsfonds sont actifs [A].", ["E121.1"])])  # P8
DE[SC_].append([("Sur mandat du gouvernement fédéral, le HTGF prépare la cinquième génération de son fonds d'amorçage public-privé [C].", ["E118.1"])])  # P8
UK[SC_].append([("Comme la Seed Capital néerlandaise, le Future Fund de 2020 conditionnait l'apport public à un apport privé au moins égal [A].", ["E089.7", "E011.5"])])
NL[SC_].append([("Comme KfW Capital, qui exige que les fonds investissent en Allemagne au moins son apport, Invest-NL conditionne le sien à un investissement national, du double de sa mise [A].", ["E088.4", "E057.11", "E058.31"])])


def note_for(s, atoms):
    for a in atoms:
        assert a in locked, a
    notes.append(" ; ".join(annot(a) for a in atoms))
    return esc(s) + f"[^{len(notes)}]"


def body_md(body, level="###"):
    out = []
    for sub, paras in body.items():
        out += [f"{level} {sub}", ""]
        for p in paras:
            if isinstance(p, tuple) and p[0] == "FIG":
                _, f, cap, atoms = p
                out += [f"![]({os.path.join(ROOT, 'outputs', f)}){{width={FIGW.get(f[:5], 13)}cm}}", ""]
                out += [note_for(cap, atoms), ""]
            elif isinstance(p, tuple) and p[0] == "LIST":
                for item in p[1]:
                    out.append("- " + " ".join(note_for(s, a) for s, a in item))
                out.append("")
            elif isinstance(p, tuple) and p[0] == "RAW":
                out += ["```{=openxml}", RAW[p[1]](), "```", ""]
            else:
                out += [" ".join(note_for(s, a) for s, a in p), ""]
    return out


def section(title, body):
    return [f"## {title}", ""] + body_md(body)


# ---------- tableaux en OOXML brut (exemptés de note par phrase, H-23 ; légende annotée)
BORD = ('<w:tblBorders>' + "".join(f'<w:{b} w:val="single" w:sz="4" w:space="0" w:color="9AA3B5"/>'
        for b in ("top", "left", "bottom", "right", "insideH", "insideV")) + '</w:tblBorders>')


def tc(lines, width, sz, head=False, bold=False, fill=None):
    fill = "1F2A44" if head else fill
    shd = f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>' if fill else ""
    rpr = f'<w:rPr>{"<w:b/>" if (head or bold) else ""}<w:color w:val="{"FFFFFF" if head else "1F2A44"}"/><w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/></w:rPr>'
    ps = "".join(f'<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="{int(sz * (11 if sz < 14 else 11.5))}" w:lineRule="exact"/></w:pPr>'
                 f'<w:r>{rpr}<w:t xml:space="preserve">{xesc(l)}</w:t></w:r></w:p>' for l in lines)
    return f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/>{shd}<w:tcMar><w:top w:w="{10 if sz < 14 else 20}" w:type="dxa"/><w:bottom w:w="{10 if sz < 14 else 20}" w:type="dxa"/></w:tcMar></w:tcPr>{ps}</w:tc>'


def tbl(rows, widths):
    grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)
    return (f'<w:tbl><w:tblPr><w:tblW w:w="{sum(widths)}" w:type="dxa"/>{BORD}<w:tblLayout w:type="fixed"/>'
            f'<w:tblCellMar><w:left w:w="57" w:type="dxa"/><w:right w:w="57" w:type="dxa"/></w:tblCellMar></w:tblPr>'
            f'<w:tblGrid>{grid}</w:tblGrid>{"".join(rows)}</w:tbl>')


PILIERS = {"A": "A — Dispositif public national", "B": "B — Structure du VC early stage résultante", "C": "C — Articulation public-privé"}
GUIDE_L = {"A1": 46, "A2": 47, "A3": 48, "A4": 49, "A5": 50, "B1": 54, "B2": 55, "B3": 56, "B4": 57, "B5": 58, "B6": 59, "B7": 60, "B8": 61,
           "C1": 65, "C2": 66, "C3": 67, "C4": 68}


def synth_sheet():
    ws = load_workbook(os.path.join(ROOT, "data", "processed", "grille_comparative.xlsx"))["synthese"]
    return [list(r) for r in ws.iter_rows(min_row=2, values_only=True)]


def table1():
    # ordre des colonnes : aucun code de variable n'est suivi d'un intitulé commençant par une unité (contrôle C9 sur le texte concaténé)
    w = [600, 3900, 4538, 600]
    rows = ['<w:tr><w:trPr><w:tblHeader/></w:trPr>' + "".join(tc([h], x, 17, head=True) for h, x in zip(["Var.", "Pilier", "Intitulé (guide)", "Ligne"], w)) + "</w:tr>"]
    for v, lab, *_ in synth_sheet():
        rows.append("<w:tr>" + tc([v], w[0], 17, bold=True) + tc([PILIERS[v[0]]], w[1], 17) + tc([lab], w[2], 17) + tc([f"l.{GUIDE_L[v]}"], w[3], 17) + "</w:tr>")
    return tbl(rows, w)


def synth_table():
    w = [1690] + [3220] * 4
    hd = ["Variable", "France", "Allemagne", "Royaume-Uni", "Pays-Bas"]
    rows = ['<w:tr>' + "".join(tc([h], x, 13, head=True) for h, x in zip(hd, w)) + "</w:tr>"]
    for v, lab, *cells in synth_sheet():
        fill = "EEF1F7" if v[0] == "B" else None
        rows.append("<w:tr><w:trPr><w:cantSplit/></w:trPr>" + tc([f"{v} — {lab}"], w[0], 11, bold=True, fill=fill)
                    + "".join(tc(str(c).split("\n"), x, 12, fill=fill) for c, x in zip(cells, w[1:])) + "</w:tr>")
    return tbl(rows, w)


# P8 : largeur des figures (cm) ajustée par pays pour tenir chaque cas national dans 3,5 p ± 0,25 en Georgia 11 pt
FIGW = {"fig01": 11.5, "fig02": 11.5, "fig03": 15.5, "fig04": 15.5, "fig05": 10.5, "fig06": 10.5, "fig07": 12, "fig08": 12}
RAW = {"TABLE1": table1, "SYNTH": synth_table}
MAR = '<w:pgMar w:top="1021" w:right="1021" w:bottom="1021" w:left="1021" w:header="567" w:footer="567" w:gutter="0"/>'  # P8 : 1,8 cm
SECT_PORTRAIT = "```{=openxml}\n<w:p><w:pPr><w:sectPr><w:pgSz w:w=\"11906\" w:h=\"16838\"/>" + MAR + "</w:sectPr></w:pPr></w:p>\n```"
MAR_L = MAR.replace('w:top="1021"', 'w:top="794"').replace('w:bottom="1021"', 'w:bottom="794"')  # P8 : page paysage, marges haut/bas 1,4 cm
SECT_LANDSCAPE = ("```{=openxml}\n<w:p><w:pPr><w:sectPr><w:pgSz w:w=\"16838\" w:h=\"11906\" w:orient=\"landscape\"/>" + MAR_L
                  + "</w:sectPr></w:pPr></w:p>\n```")


notes = []
md = ["---", f'title: "{TITLE}"', "lang: fr-FR", "---", ""]
if WITH_ES:
    md += ["# Executive Summary", ""] + body_md(ES, "##")
md += ["# Partie I — Cadre analytique", ""] + body_md(P1, "##")
md += ["# Partie II — Les 4 cadres nationaux analysés individuellement", ""]
md += section("II.A France", FR)
md += section("II.B Allemagne", DE)
md += section("II.C Royaume-Uni", UK)
md += section("II.D Pays-Bas", NL)
md += [SECT_PORTRAIT, "", "# Partie III — Analyse comparative croisée", ""] + body_md(P3_TABLE, "##")
md += [SECT_LANDSCAPE, ""] + body_md(P3, "##")
md += ["# Partie IV — Enseignements et pistes de politique publique", ""] + body_md(P4, "##")
md += [""] + [f"[^{i}]: {esc(n)}" for i, n in enumerate(notes, 1)]
mdp = os.path.join(ROOT, "tools", "paper.md.txt")
open(mdp, "w", encoding="utf-8").write("\n".join(md) + "\n")
os.makedirs(os.path.join(ROOT, "paper"), exist_ok=True)
out = os.path.join(ROOT, "paper", "T7_VC_Early_Stage_Comparative.docx")
subprocess.run(["pandoc", "-f", "markdown-smart", mdp, "--reference-doc", os.path.join(ROOT, "tools", "reference_t7.docx"), "-o", out], check=True)
# Section finale : pandoc écrit <w:sectPr /> ; on y met la page A4 portrait du document de référence (sinon format Letter après la page paysage)
import zipfile, shutil
tmp = out + ".tmp"
with zipfile.ZipFile(out) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for it in zin.infolist():
        data = zin.read(it.filename)
        if it.filename == "word/document.xml":
            x = data.decode("utf-8")
            assert x.count("<w:sectPr />") == 1
            x = x.replace("<w:sectPr />", '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>' + MAR + "</w:sectPr>")
            data = x.encode("utf-8")
        zout.writestr(it, data)
shutil.move(tmp, out)
def atoms_of(body):
    out = []
    for paras in body.values():
        for p in paras:
            if isinstance(p, tuple) and p[0] == "FIG":
                out += p[3]
            elif isinstance(p, tuple) and p[0] == "LIST":
                out += [a for item in p[1] for _, atoms in item for a in atoms]
            elif isinstance(p, tuple) and p[0] == "RAW":
                continue
            else:
                out += [a for _, atoms in p for a in atoms]
    return out


used = sorted({a for s in ((ES,) if WITH_ES else ()) + (P1, FR, DE, UK, NL, P3_TABLE, P3, P4) for a in atoms_of(s)})
json.dump(used, open(os.path.join(ROOT, "tools", "paper_atoms.json"), "w"))
print("OK", out, "| notes", len(notes), "| atomes", len(used))
