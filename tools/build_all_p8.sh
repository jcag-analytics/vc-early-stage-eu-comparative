#!/bin/sh
# Chaîne complète P8 (depuis le journal) : grille -> synthèse -> graphiques -> référence Georgia -> paper -> annexes -> fichiers du dépôt
set -e
R=${1:-.}
python3 $R/notebooks/build_grille.py $R
python3 $R/notebooks/build_synthese.py $R
python3 $R/tools/graphs_data.py $R
python3 $R/notebooks/build_graphs.py $R
python3 $R/tools/make_reference_p8.py $R
python3 $R/tools/paper.py $R
python3 $R/tools/annexe4_p8.py $R
python3 $R/tools/annexes_p8.py $R
python3 $R/tools/repo_p8.py $R
