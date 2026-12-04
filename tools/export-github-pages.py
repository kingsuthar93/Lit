"""Export the PHP site to static files for GitHub Pages under /Lit/.
Runs against a local install whose base_url is https://kingsuthar93.github.io/Lit."""
import os, re, shutil, sqlite3, urllib.request

SRV = 'http://127.0.0.1:8098'
ROOT = '/home/claude/litpax/backend/public_html'
OUT = '/home/claude/ghp/out'
BASE = '/Lit'
DB = '/tmp/lpx-gh.sqlite'

keep_git = os.path.isdir(OUT + '/.git')
if keep_git: shutil.move(OUT + '/.git', '/tmp/ghp-git')
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
if keep_git: shutil.move('/tmp/ghp-git', OUT + '/.git')

def is_page(p):
    return not re.match(r'^/(assets|uploads|api|admin)/', p) and not re.search(r'\.[a-z0-9]{2,5}$', p)

def page_url(p):
    path, hash_ = (p.split('#', 1) + [''])[:2]
    path = path.split('?')[0]
    u = BASE + ('/' if path in ('', '/') else path.rstrip('/') + '/')
    return u + ('#' + hash_ if hash_ else '')

def rewrite(s):
    # attributes pointing at site paths
    def attr(m):
        a, q, p = m.group(1), m.group(2), m.group(3)
        if p.startswith(BASE + '/'): return m.group(0)
        return f'{a}={q}{page_url(p) if is_page(p) else BASE + p}{q}'
    s = re.sub(r'\b(href|src|action|poster|data-src)=(["\'])(/(?!/)[^"\']*)\2', attr, s)
    # asset paths inside CSS and JS strings
    s = re.sub(r'(?<![\w/])(["\'`(])/(assets|uploads)/', lambda m: f'{m.group(1)}{BASE}/{m.group(2)}/', s)
    s = re.sub(r'url\(/(assets|uploads)/', rf'url({BASE}/\1/', s)
    # JS route strings such as '/products/e-mobility'
    s = re.sub(r"(['`])(/products/[a-z0-9-]+)\1", lambda m: f"{m.group(1)}{page_url(m.group(2))}{m.group(1)}", s)
    # no backend here: drop the enquiry-capture script
    s = re.sub(r'<script src="[^"]*assets/forms\.js[^"]*" defer></script>', '', s)
    return s

def fetch(path):
    r = urllib.request.urlopen(SRV + path)
    return r.read().decode('utf-8')

def save(path, html):
    d = OUT + ('' if path == '/' else path)
    os.makedirs(d, exist_ok=True)
    open(d + '/index.html', 'w', encoding='utf-8').write(html)

db = sqlite3.connect(DB)
pages = [r[0] for r in db.execute('SELECT path FROM seo_pages ORDER BY id')]
posts = [r[0] for r in db.execute("SELECT slug FROM posts WHERE status='published'")]
for p in pages + ['/blog', '/privacy'] + ['/blog/' + s for s in posts]:
    save(p, rewrite(fetch(p)))

# redirect stubs: database redirects + dealer form (needs the PHP backend)
redirects = dict(db.execute('SELECT from_path, to_path FROM redirects').fetchall())
redirects['/dealers'] = '/contact'
for src, dst in redirects.items():
    t = page_url(dst) if dst.startswith('/') else dst
    save(src, f'<!doctype html><meta charset="utf-8"><title>Redirecting…</title><meta name="robots" content="noindex">'
              f'<link rel="canonical" href="{t}"><meta http-equiv="refresh" content="0;url={t}">'
              f'<script>location.replace("{t}"+location.hash)</script><a href="{t}">Continue</a>')

# 404 page from the backend's own design
r = urllib.request.Request(SRV + '/this-page-does-not-exist')
try: urllib.request.urlopen(r)
except urllib.error.HTTPError as e: open(OUT + '/404.html', 'w', encoding='utf-8').write(rewrite(e.read().decode('utf-8')))

# static files
for sub in ['assets/img', 'assets/media', 'assets/docs', 'uploads/products']:
    shutil.copytree(f'{ROOT}/{sub}', f'{OUT}/{sub}')
for f in os.listdir(OUT + '/assets/media'):
    if f.endswith('.html'):
        p = OUT + '/assets/media/' + f
        txt = rewrite(open(p, encoding='utf-8').read())
        open(p, 'w', encoding='utf-8').write(txt)
open(OUT + '/.nojekyll', 'w').write('')
# preview copy: keep it out of Google so it never competes with the real domain
open(OUT + '/robots.txt', 'w').write('User-agent: *\nDisallow: /\n')

# check: no root-relative paths left without the /Lit prefix
left = set()
for r_, _, fs in os.walk(OUT):
    if '.git' in r_: continue
    for f in fs:
        if f.endswith('.html'):
            t = open(os.path.join(r_, f), encoding='utf-8').read()
            for m in re.finditer(r'(?:href|src|action|poster)=["\'](/[^"\']*)', t):
                if not m.group(1).startswith(BASE + '/'): left.add(m.group(1))
            for m in re.finditer(r'["\'(`]/(assets|uploads)/', t): left.add(m.group(0))
print('pages', len(pages), 'posts', len(posts), 'redirects', len(redirects))
print('unprefixed:', sorted(left)[:15])
for f in os.listdir(OUT + '/assets/media'):
    assert os.path.getsize(OUT + '/assets/media/' + f) > 1000, f + ' is empty'
print('files', sum(len(fs) for r_, _, fs in os.walk(OUT) if '.git' not in r_))
