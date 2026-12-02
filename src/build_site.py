"""Builds the copy of the site that goes on pack4college.com, into ../dist, and zips it.

Run after every other generator. It never changes the preview pages in src/.
What it does:
  - homepage becomes index.html, built with real links (P4C_MODE=site)
  - Claude preview links become real paths on the site
  - the logo and hand images move out of the pages into /assets
  - pieces that are not connected to anything yet come out: empty ad slots, the open sponsor
    box, the email signup, Shop buttons and photo boxes, the affiliate notice, the homepage
    sample checker, and the unconfirmed CHS stat line
  - "Report a correction" and "Request a school" become email links to pack4college.com addresses
  - each school page's "More schools" list becomes every school in the same state
  - scripts that pointed at removed pieces are guarded so the rest of the page still works
  - writes sitemap.xml, robots.txt, 404.html and .htaccess, then ../pack4college-site.zip
"""
import os, re, glob, shutil, hashlib, base64, subprocess, sys, json, html
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, '..', 'dist')
ZIP = os.path.join(D, '..', 'pack4college-site.zip')
SITE = 'https://pack4college.com'
FIX_TO = 'corrections@pack4college.com'
REQUEST_TO = 'requests@pack4college.com'

paths = {}
for line in open(os.path.join(D, '..', 'ARTIFACTS.md')):
    m = re.match(r'\| (\S+\.html) \| https://claude\.ai/artifact/(\w+) \|', line)
    if m:
        paths[m.group(2)] = '/' if m.group(1) == 'p4c-homepage.html' else '/' + m.group(1)

subprocess.run([sys.executable, 'gen_home.py'], cwd=D, env=dict(os.environ, P4C_MODE='site'), check=True, stdout=subprocess.DEVNULL)
home = open(os.path.join(D, 'p4c-homepage.html')).read()
subprocess.run([sys.executable, 'gen_home.py'], cwd=D, check=True, stdout=subprocess.DEVNULL)

# every school, from the homepage finder: [short, full, STATE, slug, preview id, trade]
rows = json.loads(re.search(r'/\*FINDER-DATA\*/(.*?)/\*END-FINDER-DATA\*/', home, re.S).group(1))
STATES = dict(re.findall(r'(\w\w):"([^"]+)"', re.search(r'var NAMES = \{(.*?)\}', home).group(1)))
by_state = {}
for short, full, st, slug, _, trade in rows:
    path = '%s/%s-packing-list.html' % (st.lower(), slug)
    if os.path.exists(os.path.join(D, path)):
        by_state.setdefault(st.lower(), []).append((short, path, trade))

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
    r'<p class="disclos[^"]*"[^>]*>.*?</p>\s*',
    r'<p>Some links on this (?:site|page) are affiliate links\..*?</p>\s*',
    r'<div class="thumb"[^>]*>.*?</div>',
    r'<button type="button" class="shop"[^>]*>.*?</button>',
    r'<div class="photo" role="img" aria-label="Photo placeholder">.*?</div>\s*',
    r'<li>Since 1988</li><li>150\+ campuses</li>',
    r' Product picks and photos are placeholders until the links are connected\.',
    r' On the live site the hotel button becomes a booking link\.',
    r'\s*<section id="check" aria-labelledby="check-h">.*?</section>',
    r'<a href="#check">Can I bring it\?</a>',
]

def guard(t):
    """A script line that wires up a piece we removed would stop every script after it."""
    def fix(m):
        if ('id="%s"' % m.group(1)) in t:
            return m.group(0)
        return '(document.getElementById("%s")||{addEventListener:function(){}}).addEventListener(' % m.group(1)
    return re.sub(r'document\.getElementById\("([\w-]+)"\)\.addEventListener\(', fix, t)

def school_name(t):
    m = re.search(r'<title>(.*?)</title>', t, re.S)
    name = html.unescape(m.group(1)) if m else 'this page'
    return re.sub(r'\s*(Dorm )?Packing List.*$', '', name).strip()

def more_schools(t, rel):
    st = rel.split('/')[0]
    if st not in by_state:
        return t
    items = by_state[st]
    trade_page = 'aria-labelledby="chs-h"' in t
    same = [x for x in items if x[1] != rel and bool(x[2]) == trade_page] or [x for x in items if x[1] != rel]
    if not same:
        return t
    li = ''.join('<li class="on"><a href="/%s">%s</a></li>' % (p, html.escape(s)) for s, p, _ in same)
    kind = 'trade schools' if trade_page else 'schools'
    sname = STATES.get(st.upper(), st.upper())
    note = 'Every %s list we have for %s so far. <a href="/#schools">Find a school in another state</a>.' % (kind, sname)
    return re.sub(r'(<section aria-labelledby="next-h">\s*<h2 id="next-h">)[^<]*(</h2>\s*<p class="note">).*?(</p>\s*<ul class="next">).*?(</ul>)',
                  lambda m: m.group(1) + 'More %s in %s' % (kind, sname) + m.group(2) + note + m.group(3) + li + m.group(4),
                  t, count=1, flags=re.S)

REQUEST_HTML = ('<p class="note">Is your college or trade school missing? Email the school name to '
                '<a href="mailto:%s?subject=School%%20request">%s</a> and we will build its list from the school\'s own housing rules. '
                'Requests decide which schools we add next.</p>') % (REQUEST_TO, REQUEST_TO)

def clean(t, rel):
    for p in STRIP:
        t = re.sub(p, '', t, flags=re.S)
    if 'id="check-school"' not in t and 'var sel = document.getElementById("check-school")' in t:
        # the homepage sample checker is gone; keep its script from stopping the rest
        t = t.replace('cout = document.getElementById("check-out");',
                      'cout = document.getElementById("check-out");\n  var NOCHECK = !sel; if (NOCHECK) { sel = cin = { addEventListener: function () {}, value: "" }; }', 1)
        t = t.replace('function run() { check(', 'function run() { if (NOCHECK) return; check(', 1)
    t = t.replace('<button type="button" class="fix" id="fix-btn">Report a correction</button>',
                  '<a class="fix" href="mailto:%s?subject=%s">Report a correction</a>'
                  % (FIX_TO, ('Correction: ' + school_name(t)).replace(' ', '%20').replace('&', 'and')))
    t = t.replace('.fix {', 'a.fix { text-decoration: none; display: inline-block; }\n.fix {', 1)
    t = re.sub(r'<p class="note">Is your college or trade school missing\?.*?</p>\s*<form id="request-form".*?</form>\s*<div role="status" id="request-status"></div>',
               REQUEST_HTML, t, flags=re.S)
    t = t.replace('Trade school lists we are building next. On the live site each one links to its own page.',
                  'More trade school lists are on the way.')
    t = re.sub(r'https://claude\.ai/artifact/(\w+)', lambda m: paths.get(m.group(1), m.group(0)), t)
    t = more_schools(t, rel)
    t = re.sub(r'data:([a-z/+.-]+);base64,([A-Za-z0-9+/=]+)', asset, t)
    t = re.sub(r'(<div class="brand">)(<img class="logo"[^>]*>)', r'\1<a href="/" aria-label="Pack4College home">\2</a>', t, count=1)
    canon = SITE + ('/' if rel == 'index.html' else '/' + rel)
    if '<link rel="canonical"' not in t:
        t = t.replace('<title>', '<link rel="canonical" href="%s">\n<title>' % canon, 1)
    return guard(t)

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

logo = next((u for u in assets.values() if u.endswith('.png')), '')
for h, u in assets.items():
    if os.path.getsize(os.path.join(OUT, u.lstrip('/'))) < 20000:
        logo = u
open(os.path.join(OUT, '404.html'), 'w').write('''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Page Not Found | Pack4College</title>
<style>
body { margin: 0; background: #10161f; color: #e9ecf1; font: 16px/1.5 Inter, system-ui, sans-serif; }
main { max-width: 40rem; margin: 0 auto; padding: 48px 16px; display: flex; flex-direction: column; gap: 18px; }
img { height: 60px; width: auto; align-self: flex-start; }
h1 { font: 400 3rem/1 "Bebas Neue", Impact, sans-serif; margin: 12px 0 0; }
a.btn { align-self: flex-start; background: #f2b705; color: #10161f; font-weight: 700; padding: 12px 18px; text-decoration: none; }
</style>
</head>
<body>
<main>
<a href="/"><img src="%s" alt="Pack4College"></a>
<h1>That page is not here</h1>
<p>The link may be old, or the school may not have a list yet.</p>
<a class="btn" href="/#schools">Find your school</a>
</main>
</body>
</html>
''' % logo)

open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join('<url><loc>%s%s</loc></url>\n' % (SITE, u) for u in urls) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
open(os.path.join(OUT, '.htaccess'), 'w').write('''# Pack4College
ErrorDocument 404 /404.html
Options -Indexes

# Turn on once the SSL certificate shows as active in cPanel:
# RewriteEngine On
# RewriteCond %{HTTPS} off [OR]
# RewriteCond %{HTTP_HOST} ^www\\. [NC]
# RewriteRule ^ https://pack4college.com%{REQUEST_URI} [L,R=301]

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript application/xml text/plain image/svg+xml
</IfModule>
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/png "access plus 1 year"
ExpiresByType text/html "access plus 1 hour"
</IfModule>
''')

if os.path.exists(ZIP):
    os.remove(ZIP)
subprocess.run(['zip', '-q', '-r', '-9', ZIP, '.'], cwd=OUT, check=True)
print('%d pages, %d shared images, %.1f MB zip' % (len(urls), len(assets), os.path.getsize(ZIP) / 1e6))
