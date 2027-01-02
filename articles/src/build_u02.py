"""Builds pack-2026-u02.json from u5.py + u6.py and writes the same bodies into the c-pack files."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import u5, u6
B = dict(u5.B); B.update(u6.B)
D = os.path.join(H, '..')
order = ['48v-lithium-battery-voltage-chart','lithium-battery-for-ups-computer','scooty-lithium-battery-kitne-ki-aati-hai',
 'e-rickshaw-battery-warranty-what-is-covered','portable-power-station-price-india','lithium-battery-not-charging-causes-fixes',
 'e-rickshaw-battery-kitne-km-chalti-hai','e-rickshaw-battery-weight-lithium-vs-lead-acid','what-is-bms-in-lithium-battery',
 'electric-scooter-battery-replacement-cost']
assert set(order) == set(B)
arts = {}
for i in range(1, 9):
    f = os.path.join(D, f'pack-2026-c0{i}.json'); d = json.load(open(f)); ch = False
    for a in d['articles']:
        if a['slug'] in B:
            a['body_html'] = B[a['slug']].strip(); arts[a['slug']] = dict(a); ch = True
    if ch: json.dump(d, open(f, 'w'), ensure_ascii=False, indent=1)
pack = {'pack': '2026-u02', 'created': '2027-01-02', 'update': True,
        'note': 'Longer versions (1,200+ words, 2+ tables, 6 FAQs) of the next 10 cluster articles still waiting to be published. Live articles are not changed.',
        'articles': [arts[s] for s in order]}
json.dump(pack, open(os.path.join(D, 'pack-2026-u02.json'), 'w'), ensure_ascii=False, indent=1)
idx = json.load(open(os.path.join(D, 'index.json')))
if 'pack-2026-u02.json' not in idx['updates']: idx['updates'].append('pack-2026-u02.json')
if 'pack-2027-w01.json' not in idx['packs']: idx['packs'].append('pack-2027-w01.json')
json.dump(idx, open(os.path.join(D, 'index.json'), 'w'), ensure_ascii=False, indent=1)
print(len(pack['articles']))
