"""Checks every article in the given pack files (Jan 2027 rules)."""
import json, glob, re, sys, os
L = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
seed = open(L + '/backend/public_html/lpx/seed.php').read()
pages = set(re.findall(r"^\s*'(/[^']*)'\s*=>\s*\['", seed, re.M))
pages |= {'/catalogue', '/dealers', '/service', '/contact', '/blog'}
prod = json.load(open(L + '/backend/public_html/lpx/seed_products.json'))
pages |= {p['url'] for p in prod['products']} | {c['url'] for c in prod['categories']}
slugs = set()
for f in glob.glob(L + '/articles/pack-*.json'):
    slugs |= {a['slug'] for a in json.load(open(f))['articles']}
slugs |= {p['slug'] for p in json.load(open(L + '/backend/public_html/lpx/seed_posts.json'))}
covers = set(os.listdir(L + '/backend/public_html/uploads/products'))
bad = 0
for f in sys.argv[1:]:
    d = json.load(open(f))
    for a in d['articles']:
        b = a['body_html']; e = []
        w = len(re.sub(r'<[^>]+>', ' ', b).split())
        if w < 1200: e.append(f'words {w}')
        if b.count('<table>') < 2: e.append('tables')
        if '<h2>FAQ</h2>' not in b: e.append('no FAQ')
        q = b.split('<h2>FAQ</h2>')[-1].count('<h3>')
        if not 5 <= q <= 6: e.append(f'faq {q}')
        if '{' in b or '}' in b: e.append('brace')
        if '<h1' in b: e.append('h1')
        for h in re.findall(r'href="([^"]*)"', b):
            if re.match(r'https?:|//|mailto|www', h): e.append('external ' + h); continue
            p = h.split('#')[0]
            if p.startswith('/blog/'):
                if p[6:] not in slugs: e.append('blog ' + h)
            elif p not in pages: e.append('page ' + h)
        if not a['cover'].startswith('/uploads/products/') or a['cover'].split('/')[-1] not in covers: e.append('cover')
        st = a['seo_title']
        if not d.get('update'):
            if len(st) > 60 or not st.endswith('| Litpax'): e.append(f'seo_title {len(st)}')
            if not 120 <= len(a['seo_desc']) <= 155: e.append(f"seo_desc {len(a['seo_desc'])}")
        print('OK ' if not e else 'FIX', w, b.count('<table>'), q, a['slug'], e)
        bad += bool(e)
sys.exit(bad)
