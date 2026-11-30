"""Builds the copy of the site that goes on pack4college.com, into ../dist.

Run after every other generator. It never changes the preview pages in src/.
What it does to each page:
  - homepage becomes index.html, built with real links (P4C_MODE=site)
  - Claude preview links become real paths on the site
  - the logo and hand images move out of the page into /assets
  - pieces that are not connected to anything yet are removed: empty ad slots, the open
    sponsor box, the email signup form, Shop buttons and photo boxes, the affiliate notice
  - writes sitemap.xml, robots.txt and a 404 page
"""
import os, re, glob, shutil, hashlib, base64, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, '..', 'dist')
SITE = 'https://pack4college.com'

paths = {}
for line in open(os.path.join(D, '..', 'ARTIFACTS.md')):
    m = re.match(r'\| (\S+\.html) \| https://claude\.ai/artifact/(\w+) \|', line)
    if m:
        paths[m.group(2)] = '/' if m.group(1) == 'p4c-homepage.html' else '/' + m.group(1)

subprocess.run([sys.executable, 'gen_home.py'], cwd=D, env=dict(os.environ, P4C_MODE='site'), check=True, stdout=subprocess.DEVNULL)
home = open(os.path.join(D, 'p4c-homepage.html')).read()
subprocess.run([sys.executable, 'gen_home.py'], cwd=D, check=True, stdout=subprocess.DEVNULL)

shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, 'assets'))
assets = {}
def asset(m):
    ext = {'image/png': 'png', 'image/jpeg': 'jpg', 'image/svg+xml': 'svg', 'image/webp': 'webp'}.get(m.group(1))
    if not ext or len(m.group(2)) < 3000:
        return m.group(0)
    h = hashlib.sha1(m.group(2).encode()).hexdigest()[:10]
    if h not in assets:
        assets[h] = '/assets/%s.%s' % (h, ext)
        open(os.path.join(OUT, 'assets', '%s.%s' % (h, ext)), 'wb').write(base64.b64decode(m.group(2)))
    return assets[h]

STRIP = [
    r'<aside class="adslot".*?</aside>\s*',
    r'<aside class="sponsor".*?</aside>\s*',
    r'<section class="signup".*?</section>\s*',
    r'<p class="disclose[^"]*"[^>]*>.*?</p>\s*',
    r'<div class="thumb"[^>]*>.*?</div>',
    r'<button type="button" class="shop"[^>]*>.*?</button>',
    r' Product picks and photos are placeholders until the links are connected\.',
]
def clean(t, rel):
    for p in STRIP:
        t = re.sub(p, '', t, flags=re.S)
    t = re.sub(r'https://claude\.ai/artifact/(\w+)', lambda m: paths.get(m.group(1), m.group(0)), t)
    t = re.sub(r'data:([a-z/+.-]+);base64,([A-Za-z0-9+/=]+)', asset, t)
    # the header logo links home
    t = re.sub(r'(<div class="brand">)(<img class="logo"[^>]*>)', r'\1<a href="/" aria-label="Pack4College home">\2</a>', t, count=1)
    canon = SITE + ('/' if rel == 'index.html' else '/' + rel)
    if '<link rel="canonical"' not in t:
        t = t.replace('<title>', '<link rel="canonical" href="%s">\n<title>' % canon, 1)
    return t

urls = []
def put(rel, t):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(clean(t, rel))
    urls.append('/' if rel == 'index.html' else '/' + rel)

put('index.html', home)
for f in sorted(glob.glob(os.path.join(D, '*.html')) + glob.glob(os.path.join(D, '*', '*.html'))):
    rel = os.path.relpath(f, D)
    if rel in ('p4c-homepage.html', 'topbtn.html'):
        continue
    put(rel, open(f).read())

open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join('<url><loc>%s%s</loc></url>\n' % (SITE, u) for u in urls) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
print('%d pages, %d shared images, in %s' % (len(urls), len(assets), os.path.normpath(OUT)))
