# -*- coding: utf-8 -*-
"""Atomes P8 hors Annexe 4 : lignes du guide (annexes, README, annonce, feedback), documentation de l'API Tech.eu et portfolio
de l'auteur (fetché le 2026-12-11). Format FETCH8 : (atome, affirmation, source, extrait, fiabilité, pays, cible, outil)."""
API_DOC = "https://funding.tech.eu/api-docs"
PORTFOLIO = "https://jcag-analytics.github.io/portfolio/"


def g(aid, line, verb, claim, cell):
    return (aid, claim, f"guide:l.{line}", verb, "guide", "INT", cell, "guide")


FETCH8 = [
    g("E098.1", 111, "Annexe 1 : grille brute pays par pays (68 cellules documentées)", "Contenu attendu de l'Annexe 1.", "annexe1"),
    g("E099.1", 112, "Annexe 2 : sources par pays avec liens et date d'accès", "Contenu attendu de l'Annexe 2.", "annexe2"),
    g("E100.1", 113, "Annexe 3 : méthodologie détaillée (conversions de devise, agrégations, choix d'exclusion)", "Contenu attendu de l'Annexe 3.", "annexe3"),
    g("E101.231", 114, "liste des 20-30 deals early stage les plus importants de chaque pays 2024-2026 (contexte)", "Contenu attendu de l'Annexe 4.", "annexe3"),
    ("E101.232", "Tech.eu Funding Explorer : chaque tour est rattaché à sa source publiée et converti en euros au taux de référence BCE du jour du tour.",
     API_DOC, "Every round is cited to its published source and EUR-normalized at the ECB reference rate on the round date.", "C", "EU", "annexe3",
     "firecrawl_scrape"),
    g("E113.21", 127, "InfoGreffe + Pappers", "Sources de vérification des entreprises françaises citées.", "annexe3"),
    g("E162.1", 207, "Classification de fiabilité des sources (à intégrer en annexe 2)", "La classification A/B/C figure en Annexe 2.", "annexe2"),
    g("E204.1", 277, "Push sur GitHub : paper PDF + annexes + grille Excel + code graphiques Python", "Contenu du dépôt GitHub.", "readme"),
    g("E241.1", 337, "Objectif du paper", "Rubrique README.", "readme"),
    g("E245.1", 341, "Instructions de reproduction (`pip install -r requirements.txt` + jupyter notebook)", "Rubrique README : reproduction.", "readme"),
    g("E246.1", 342, "Mention auteur + lien LinkedIn + lien jcag-analytics.github.io/portfolio/", "Rubrique README : auteur.", "readme"),
    g("E247.1", 343, "Licence : CC-BY 4.0 pour le paper et les graphiques, MIT pour le code", "Rubrique README : licences.", "readme"),
    ("E248.1", "Le portfolio de l'auteur (jcag-analytics.github.io/portfolio/) renvoie au profil LinkedIn jean-charles-adriaenssens-gardes.",
     PORTFOLIO, "https://www.linkedin.com/in/jean-charles-adriaenssens-gardes/", "C", "FR", "readme", "curl"),
    g("E249.1", 351, "PDF du paper sur le repo GitHub, lien direct dans le README", "Le README pointe directement vers le paper.", "readme"),
    g("E253.1", 353, "Annonce LinkedIn de 300 mots avec PDF en pièce jointe, 2-3 chiffres clés en gras",
      "Format de l'annonce LinkedIn.", "linkedin"),
    g("E254.1", 353, "call-to-action", "L'annonce LinkedIn se termine par un appel à l'action (lien dans la bio).", "linkedin"),
    g("E265.1", 372, "Notes des retours/critiques reçus dans un fichier `feedback_received.md`", "Objet du fichier feedback_received.md.",
      "feedback"),
]

CALC8 = []  # (atome, entrées, formule, cible) — complété si une phrase de synthèse P8 combine plusieurs atomes
