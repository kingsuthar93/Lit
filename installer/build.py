"""Build litpax-installer.php: the PHP installer with the website zip appended after __halt_compiler()."""
import os, zipfile, io, datetime, re

SRC = '/home/claude/litpax/backend/public_html'
OUT = '/home/claude/litpax/installer/litpax-installer.php'
SKIP = {'lpx/config.php', 'lpx/installed.lock'}

buf = io.BytesIO(); n = 0
with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for r, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if not (os.path.relpath(os.path.join(r, d), SRC) == 'lpx/cache')]
        for f in sorted(files):
            full = os.path.join(r, f); rel = os.path.relpath(full, SRC).replace(os.sep, '/')
            if rel in SKIP or f.endswith('.sqlite'): continue
            if rel.startswith('uploads/') and not (rel.startswith('uploads/products/') and rel.count('/') == 2) and rel != 'uploads/.htaccess': continue
            z.write(full, rel); n += 1
data = buf.getvalue()
version = re.search(r"define\('LPX_VERSION', '([^']+)'\)", open(SRC + '/lpx/bootstrap.php').read())
tpl = open('/home/claude/litpax/installer/template.php').read()
tpl = (tpl.replace('__VERSION__', version.group(1) if version else '1')
          .replace('__BUILT__', datetime.date.today().isoformat())
          .replace('__FILES__', str(n)).replace('__ZIPSIZE__', str(len(data))))
assert tpl.rstrip().endswith('__halt_compiler();')
with open(OUT, 'wb') as f:
    f.write(tpl.rstrip().encode())
    f.write(data)
print(n, 'files,', round(len(data) / 1048576, 2), 'MB zip ->', OUT, round(os.path.getsize(OUT) / 1048576, 2), 'MB')
