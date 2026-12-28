import json,glob,re,sys
sys.path.insert(0,'.')
from cluster_common import words
L='/home/claude/lit'
slugs=set()
for f in glob.glob(L+'/articles/pack-*.json'): slugs|={a['slug'] for a in json.load(open(f))['articles']}
slugs|={p['slug'] for p in json.load(open(L+'/backend/public_html/lpx/seed_posts.json'))}
prod=json.load(open(L+'/backend/public_html/lpx/seed_products.json'))
pages={'/service','/contact','/catalogue','/dealers','/lithium-battery-manufacturer-india','/blog','/privacy','/exports','/about'}|{p['url'] for p in prod['products']}|{c['url'] for c in prod['categories']}
def check(B):
    bad=0
    for s,b in B.items():
        assert s in slugs, s
        w=words(b); t=b.count('<table>'); q=b.split('<h2>FAQ</h2>')[-1].count('<h3>')
        bl=[]
        for h in re.findall(r'href="([^"]+)"',b):
            h=h.split('#')[0]
            if h.startswith('/blog/'):
                if h[6:] not in slugs: bl.append(h)
            elif h not in pages: bl.append(h)
        ok = w>=1200 and t>=2 and q>=5 and not bl
        bad+= not ok
        print('OK ' if ok else 'FIX',w,t,q,s,bl)
    return bad
if __name__=='__main__':
    m=__import__(sys.argv[1]); sys.exit(check(m.B))
