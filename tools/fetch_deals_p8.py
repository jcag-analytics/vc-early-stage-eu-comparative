"""P8 — Annexe 4 : collecte des tours Seed / Series A 2024-2025 via l'API Tech.eu Funding Explorer (CC BY 4.0).
Écrit data/processed/deals/techeu_api/<pays>_<stage>.json (réponse brute + URL + horodatage)."""
import json, subprocess, sys, time, urllib.parse, datetime, pathlib
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.') / 'data/processed/deals/techeu_api'
OUT.mkdir(parents=True, exist_ok=True)
COUNTRIES = {'FR': 'France', 'DE': 'Germany', 'UK': 'United Kingdom', 'NL': 'Netherlands'}
STAGES = ['Seed', 'Series A']
def get(url):
    r = subprocess.run(['curl', '-s', '-m', '40', url], capture_output=True, text=True)
    return json.loads(r.stdout)
for cc, cname in COUNTRIES.items():
    for st in STAGES:
        base = 'https://funding.tech.eu/api/v1/rounds?' + urllib.parse.urlencode(
            {'country': cname, 'stage': st, 'from': '2024-01-01', 'to': '2025-12-31', 'minAmount': 5000000, 'limit': 100})
        pages, after = [], None
        while True:
            url = base + (f'&after={urllib.parse.quote(after)}' if after else '')
            j = get(url)
            pages.append({'url': url, 'accessed': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'response': j})
            after = j.get('nextCursor')
            if not after: break
            time.sleep(1)
        fn = OUT / f"{cc.lower()}_{st.replace(' ', '').lower()}.json"
        fn.write_text(json.dumps({'base_url': base, 'pages': pages}, ensure_ascii=False, indent=1))
        print(cc, st, sum(len(p['response']['data']) for p in pages), 'rows', len(pages), 'pages')
