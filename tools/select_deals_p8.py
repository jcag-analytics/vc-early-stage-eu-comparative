"""P8 — sélection Annexe 4 : top 20 tours Seed/Series A ≤ 15 M€ (taux BCE du jour du tour), confiance high, 2024-2025."""
import json, glob, collections, sys, pathlib
ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
N, SEUIL = 20, 15_000_000
def load():
    rows = collections.defaultdict(dict)
    for f in sorted(glob.glob(str(ROOT / 'data/processed/deals/techeu_api/*.json'))):
        cc = pathlib.Path(f).name[:2].upper(); d = json.load(open(f))
        for p in d['pages']:
            for r in p['response']['data']:
                r = dict(r); r['_src'] = p['url']; r['_accessed'] = p['accessed']
                rows[cc].setdefault(r['id'], r)
    return rows
def select():
    out, flagged = {}, {}
    for cc, D in load().items():
        U = list(D.values())
        le = [r for r in U if r['amountEur'] and r['amountEur'] <= SEUIL and r['confidence'] == 'high']
        le.sort(key=lambda r: (-r['amountEur'], r['date']))
        out[cc] = le[:N]
        fl = [r for r in U if r['stage'] == 'Series A' and r['amountEur'] and r['amountEur'] > SEUIL]
        fl.sort(key=lambda r: -r['amountEur']); flagged[cc] = fl
    return out, flagged
if __name__ == '__main__':
    o, f = select()
    for cc in o: print(cc, len(o[cc]), 'flagged', len(f[cc]))
