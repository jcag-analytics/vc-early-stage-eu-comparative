# -*- coding: utf-8 -*-
"""Décompte du registre des sources lu dans le dernier extrait LOCKED de l'atome E077.5 (journal)."""
import json, os, re
_LOG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "execution_log.jsonl")
_v = [json.loads(l) for l in open(_LOG, encoding="utf-8") if '"E077.5"' in l]
_verb = [d for d in _v if d.get("atom_id") == "E077.5" and d.get("state") == "LOCKED"][-1]["verbatim"]
_m = re.match(r"_sources : (\d+) URL ; classe A = (\d+) ; B = (\d+) ; C = (\d+) ; liste_guide = non : (\d+)", _verb)
REG = dict(zip(("n", "A", "B", "C", "hors"), map(int, _m.groups())))
