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
ICONS = ('<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">\n'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n<meta name="theme-color" content="#10161f">\n')
EXTRA_CSS = ('.editor{display:flex;align-items:center;gap:10px}.editor img{width:40px;height:40px;border-radius:50%;flex:none}'
             '.byline{display:flex;align-items:center;gap:10px;font-size:.9rem;margin:.9rem 0 0;color:inherit;opacity:.9}.byline img{width:36px;height:36px;border-radius:50%}.byline a{color:inherit}'
             '.footlinks{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:1rem}.footlinks a{color:inherit}')
# The "On this page" tabs scroll sideways on phones; a fade on the edge with more tabs shows that
JUMP_CSS = ('<style>.jumpwrap{position:relative}.jumpwrap::before,.jumpwrap::after{content:"";position:absolute;top:1px;bottom:1px;width:44px;'
            'pointer-events:none;opacity:0;transition:opacity .2s;z-index:1}.jumpwrap::before{left:0;background:linear-gradient(to left,transparent,var(--bg,#fff))}'
            '.jumpwrap::after{right:0;background:linear-gradient(to right,transparent,var(--bg,#fff))}'
            '.jumpwrap.more-r::after,.jumpwrap.more-l::before{opacity:1}</style>\n')
JUMP_JS = ('\n<script>(function(){var w=document.querySelector(".jumpwrap"),n=w&&w.querySelector(".jump");if(!n)return;'
           'function f(){var r=n.scrollWidth-n.clientWidth-n.scrollLeft>4,l=n.scrollLeft>4;w.classList.toggle("more-r",r);w.classList.toggle("more-l",l);}'
           'n.addEventListener("scroll",f,{passive:true});addEventListener("resize",f);f();})();</script>\n')
WAVELOGO = ('<span class="logo wavelogo" role="img" aria-label="Pack4College">'
            '<img alt="" width="199" height="256" src="/logo-l.png"><img class="wave" alt="" width="202" height="256" src="/logo-hand.png">'
            '<img alt="" width="287" height="256" src="/logo-r.png"></span>')
WAVE_CSS = ('.logo.wavelogo{display:flex;gap:0;height:60px;width:auto;align-items:stretch}.wavelogo img{height:100%;width:auto;display:block;max-width:none}'
            '.wave{transform-origin:50% 82%;position:relative;z-index:1}.hand{transform-origin:50% 85%}'
            '@keyframes p4cwave{0%,100%{transform:rotate(0)}18%{transform:rotate(-13deg)}40%{transform:rotate(10deg)}62%{transform:rotate(-7deg)}82%{transform:rotate(4deg)}}'
            '@keyframes p4cwave2{0%,100%{transform:rotate(0)}18%{transform:rotate(-13deg)}40%{transform:rotate(10deg)}62%{transform:rotate(-7deg)}82%{transform:rotate(4deg)}}'
            '@media (prefers-reduced-motion:no-preference){.wave{animation:p4cwave 1.1s ease-in-out .35s 1 both}'
            '.brand a:hover .wave,.wavelogo:hover .wave{animation:p4cwave2 1.1s ease-in-out 1}}'
            '@media (max-width:430px){.logo.wavelogo{height:52px}}'
            '.highfour{position:fixed;left:max(16px,env(safe-area-inset-left,0px));bottom:0;z-index:60;width:150px;pointer-events:none;transform-origin:50% 90%;animation:p4cpop 2.6s ease-in-out both}'
            '.highfour img{width:100%;height:auto;display:block}'
            '.highfour b{position:absolute;right:-10px;top:-14px;background:#f2b705;color:#10161f;font:700 .85rem/1 Inter,system-ui,sans-serif;padding:7px 10px;white-space:nowrap}'
            '@keyframes p4cpop{0%{transform:translateY(110%)}14%{transform:translateY(-4%)}20%{transform:translateY(0)}32%{transform:rotate(-12deg)}44%{transform:rotate(10deg)}56%{transform:rotate(-6deg)}66%{transform:rotate(0)}86%{transform:translateY(0)}100%{transform:translateY(110%)}}')
EDITOR_DD = '<div><dt>Editor</dt><dd class="editor"><img src="/bryan-somers.jpg" alt="Bryan Somers" width="40" height="40"><a href="/about.html">Bryan Somers</a></dd></div>'
BYLINE = '\n    <p class="byline"><img src="/bryan-somers.jpg" alt="" width="36" height="36"><span>By <a href="/about.html">Bryan Somers</a>, Editor. Updated December 2026.</span></p>'
FOOTLINKS = '<p class="footlinks"><a href="/about.html">About</a><a href="/privacy.html">Privacy</a><a href="/#four">Guides</a><a href="/#schools">Find your school</a></p>\n'
BEACON = ('<!-- Cloudflare Web Analytics --><script type=\'module\' src=\'https://static.cloudflareinsights.com/beacon.min.js\' '
          'data-cf-beacon=\'{"token": "541a20f810c842e0921a328d76edd9c4"}\'></script><!-- End Cloudflare Web Analytics -->')
# Google Analytics 4 measurement ID for the Pack4College property (G-...). Empty means no Google tag is added.
GA_ID = 'G-R4LSXC49BC'
if GA_ID:
    # Google signals and ad personalization stay off, so the Privacy page's "no advertising trackers" stays true
    BEACON += ('\n<!-- Google tag (gtag.js) --><script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>'
               '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());'
               'gtag("config","%s",{allow_google_signals:false,allow_ad_personalization_signals:false});</script><!-- End Google tag -->') % (GA_ID, GA_ID)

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
full_names = {}
for short, full, st, slug, _, trade in rows:
    path = '%s/%s-packing-list.html' % (st.lower(), slug)
    full_names[path] = full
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
    r'<div class="pick">.*?</div></div>',
    r'<aside class="adslot".*?</aside>\s*',
    r'<aside class="sponsor".*?</aside>\s*',
    r'<section class="signup".*?</section>\s*',
    r'<p class="disclos[^"]*"[^>]*>.*?</p>\s*',
    r'<p>Some links on this (?:site|page) are affiliate links\..*?</p>\s*',
    r'<div class="thumb"[^>]*>.*?</div>',
    r'<button type="button" class="shop"[^>]*>.*?</button>',
    r'<div class="photo" role="img" aria-label="Photo placeholder">.*?</div>\s*',
    r'\s*<p class="checked">Product picks and photos are placeholders until the links are connected\.</p>',
    r' Product picks and photos are placeholders until the links are connected\.',
    r' On the live site the hotel button becomes a booking link\.',
    r' Product picks never change what the rules say\.',
    r'\s*<section id="check" aria-labelledby="check-h">.*?</section>',
    r'<a href="#check">Can I bring it\?</a>',
    # the sample checker is gone from the homepage, so point its guide link at the school finder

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
    note = 'Every %s list we have for %s so far. <a href="/#schools">Find a school in another state</a>.' % (kind[:-1], sname)
    return re.sub(r'(<section aria-labelledby="next-h">\s*<h2 id="next-h">)[^<]*(</h2>\s*<p class="note">).*?(</p>\s*<ul class="next">).*?(</ul>)',
                  lambda m: m.group(1) + 'More %s in %s' % (kind, sname) + m.group(2) + note + m.group(3) + li + m.group(4),
                  t, count=1, flags=re.S)

REQUEST_HTML = ('<p class="note">Is your college or trade school missing? Email the school name to '
                '<a href="mailto:%s?subject=School%%20request">%s</a> and we will build its list from the school\'s own housing rules. '
                'Requests decide which schools we add next.</p>') % (REQUEST_TO, REQUEST_TO)

OG = []   # (image path, kicker, big name, line) for og_render
OG_PAGES = {
    'index.html': ('Free for every family', 'Pack once.\nPack right.', 'Packing lists for college and trade school'),
    'most-banned.html': ('Dorm rules, counted', 'What colleges ban most', 'Candles, space heaters, air fryers and more'),
    'packing-gear.html': ('Moving day guide', 'Bags, carts and tape', 'What to pack your move with'),
    'nc-packing-lists.html': ('North Carolina', 'College packing lists', 'Dorm rules compared, school by school'),
}
DEFAULT_OG = '/og/pack4college.jpg'
SHORTEN = [
    (r", checked against the school's own housing rules", ''),
    (r'(what is banned) in .*? residence halls\.$', r'\1 in its residence halls.'),
    (r'(CHS student apartment) near (?:the )?[^,]*? includes', r'\1 includes'),
    (r' campus packing list:', ' packing list:'),
    (r'^The Auguste Escoffier School of Culinary Arts', 'The Escoffier'),
    (r'what is not allowed', "what's not allowed"),
    (r', and monthly housing costs\.', ' and housing costs.'),
    (r', and what student housing costs each month\.', ', and monthly housing costs.'),
    (r', and what student housing costs\.', ', and housing costs.'),
    (r', and what CHS lists for student housing\.', '.'),
    (r' for (?:an? [\w .-]+? winter|the desert heat)', ''),
    (r' for the Airline Career Pilot Program', ''),
    (r'What to pack college move-in with', 'What to pack move-in with'),
    (r' in the dorms, school by school', ', school by school'),
    (r' in (\d+) states', ''),
]

def esc(v):
    return html.escape(v, quote=True)

def metadata(t, rel, canon):
    """Search snippet and social card tags for one page."""
    m = re.search(r'<meta name="description" content="([^"]*)">', t)
    desc = html.unescape(m.group(1)) if m else ''
    if m and len(desc) > 158:
        # Google cuts snippets at about 155 to 160 characters, so shorten in steps until it fits
        for a, b in SHORTEN:
            if len(desc) <= 158:
                break
            desc = re.sub(a, b, desc)
        t = t.replace(m.group(0), '<meta name="description" content="%s">' % esc(desc), 1)
    ogt = re.search(r'<meta property="og:title" content="([^"]*)">', t)
    title = html.unescape(ogt.group(1)) if ogt else html.unescape(re.search(r'<title>(.*?)</title>', t, re.S).group(1))
    school = rel.endswith('-packing-list.html')
    trade = 'aria-labelledby="chs-h"' in t
    if school:
        full = full_names.get(rel) or re.sub(r'^What to Pack for (.*?):.*$', r'\1', title)
        full = re.sub(r'\s*\([^)]*\)', '', full)   # cards read better without the bracketed extras
        card = ('Trade school packing list' if trade else 'Dorm packing list', full,
                'Housing, what to bring and the rules' if trade else 'Bed size, what to bring and what is banned')
    else:
        card = OG_PAGES.get(rel)
    img = DEFAULT_OG
    if card:
        img = '/og/' + rel[:-5] + '.jpg'
        OG.append((img[1:], ) + card)
    alt = ('%s: %s' % (card[0], card[1])) if card else 'Pack4College: school-by-school packing lists'
    tags = ''
    if not ogt:
        tags += '<meta property="og:title" content="%s">\n' % esc(title)
    tags += ('<meta property="og:description" content="%s">\n'
             '<meta property="og:url" content="%s">\n'
             '<meta property="og:type" content="%s">\n'
             '<meta property="og:site_name" content="Pack4College">\n'
             '<meta property="og:locale" content="en_US">\n'
             '<meta property="og:image" content="%s%s">\n'
             '<meta property="og:image:width" content="1200">\n'
             '<meta property="og:image:height" content="630">\n'
             '<meta property="og:image:alt" content="%s">\n'
             '<meta name="twitter:card" content="summary_large_image">\n'
             '<meta name="theme-color" content="#16233b">\n') % (
        esc(desc), canon, 'website' if rel == 'index.html' else 'article', SITE, img, esc(alt))
    if rel == 'index.html':
        tags += ('<script type="application/ld+json">%s</script>\n' % json.dumps({
            '@context': 'https://schema.org', '@graph': [
                {'@type': 'WebSite', 'name': 'Pack4College', 'alternateName': 'Pack 4 College', 'url': SITE + '/'},
                {'@type': 'Organization', 'name': 'Pack4College', 'url': SITE + '/', 'logo': SITE + '/icon-512.png',
                 'email': 'hello@pack4college.com'}]}))
    elif school:
        st = rel.split('/')[0] if '/' in rel else ''
        crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'Pack4College', 'item': SITE + '/'}]
        if st == 'nc':
            crumbs.append({'@type': 'ListItem', 'position': 2, 'name': 'North Carolina', 'item': SITE + '/nc-packing-lists.html'})
        crumbs.append({'@type': 'ListItem', 'position': len(crumbs) + 1, 'name': school_name(t) + ' packing list'})
        tags += '<script type="application/ld+json">%s</script>\n' % json.dumps(
            {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': crumbs})
    if ogt:
        return t.replace(ogt.group(0), ogt.group(0) + '\n' + tags.rstrip('\n'), 1)
    return t.replace('<title>', tags + '<title>', 1)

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
    t = t.replace('<li><a href="#check">Can I bring it? Check an item</a></li>', '<li><a href="#schools">Can I bring it? Check your school</a></li>')
    t = t.replace('Trade school lists we are building next. On the live site each one links to its own page.',
                  'More trade school lists are on the way.')
    t = re.sub(r'https://claude\.ai/artifact/(\w+)', lambda m: paths.get(m.group(1), m.group(0)), t)
    t = more_schools(t, rel)
    t = re.sub(r'data:([a-z/+.-]+);base64,([A-Za-z0-9+/=]+)', asset, t)
    t = t.replace('<div><dt>Editor</dt><dd>Bryan Somers</dd></div>', EDITOR_DD)
    if rel in ('most-banned.html', 'packing-gear.html'):
        t = re.sub(r'(</h1>)', lambda m: m.group(1) + BYLINE, t, count=1)
    if '</footer>' in t and 'class="footlinks"' not in t:
        t = t.replace('</footer>', FOOTLINKS + '</footer>', 1)
    t = re.sub(r'(<div class="brand">)(<img class="logo"[^>]*>)', r'\1<a href="/" aria-label="Pack4College home">\2</a>', t, count=1)
    t = re.sub(r'<img class="logo"[^>]*>', lambda m: WAVELOGO, t, count=1)
    t = t.replace('setTimeout(function () { if (box.parentNode) box.parentNode.removeChild(box); }, 3000);',
                  'var hf = document.createElement("div"); hf.className = "highfour"; hf.setAttribute("aria-hidden", "true");'
                  ' hf.innerHTML = \'<b>High four!</b><img src="/hand-pop.png" alt="">\'; document.body.appendChild(hf);'
                  ' setTimeout(function () { if (box.parentNode) box.parentNode.removeChild(box); if (hf.parentNode) hf.parentNode.removeChild(hf); }, 3000);', 1)
    # the big hero hand on school pages becomes its own layer so it can wave
    t = re.sub(r'\.hero > \.wrap\.wide \{ background: (url\([^)]*\)) no-repeat right 48px bottom 0 / auto 380px; min-height: 445px; \}',
               lambda m: '.hero > .wrap.wide { position: relative; min-height: 445px; }\n  .hero > .wrap.wide::after { content: ""; position: absolute; right: 48px; bottom: 0; width: 299px; height: 380px; background: %s no-repeat center / contain; transform-origin: 50%% 85%%; pointer-events: none; }' % m.group(1), t)
    # Claude previews wrapped every page in a doctype, charset and viewport; a real server does not
    if not t.lstrip().lower().startswith('<!doctype'):
        t = ('<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n'
             '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
             '<style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}' + WAVE_CSS + EXTRA_CSS + '</style>\n') + t
    if 'rel="icon"' not in t:
        t = t.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + ICONS, 1)
    canon = SITE + ('/' if rel == 'index.html' else '/' + rel)
    if '<link rel="canonical"' not in t:
        t = t.replace('<title>', '<link rel="canonical" href="%s">\n<title>' % canon, 1)
    t = metadata(t, rel, canon)
    if '<nav class="jump"' in t:
        t = t.replace('<nav class="jump"', '<div class="jumpwrap"><nav class="jump"', 1)
        t = re.sub(r'(<nav class="jump".*?</nav>)', r'\1</div>', t, count=1, flags=re.S)
        t = t.replace('</head>', JUMP_CSS + '</head>', 1) if '</head>' in t else t.replace('<title>', JUMP_CSS + '<title>', 1)
        t = t.rstrip() + JUMP_JS
    t = re.sub(r'(</body>\s*</html>\s*)?$', lambda m: '\n' + BEACON + '\n' + (m.group(1) or ''), t.rstrip(), count=1)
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

from PIL import Image
logo = hand = ''
for u in assets.values():
    w, h = Image.open(os.path.join(OUT, u.lstrip('/'))).size
    if w > h: logo = u
    else: hand = u
open(os.path.join(OUT, '404.html'), 'w').write("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
""" + ICONS + """<title>Page Not Found | Pack4College</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;600;700&display=swap">
<style>
body { margin: 0; background: #10161f; color: #e9ecf1; font: 16px/1.55 Inter, system-ui, sans-serif; }
header { padding: 18px max(16px, env(safe-area-inset-left, 0px)) 0; max-width: 64rem; margin: 0 auto; }
header img { height: 56px; width: auto; display: block; }
main { max-width: 64rem; margin: 0 auto; padding: 40px max(16px, env(safe-area-inset-left, 0px)) 64px; display: flex; flex-wrap: wrap-reverse; align-items: center; gap: 24px 48px; }
.copy { flex: 1 1 22rem; min-width: 0; display: flex; flex-direction: column; gap: 16px; }
.code { font: 400 clamp(5rem, 22vw, 9rem)/0.85 "Bebas Neue", Impact, sans-serif; color: #f2b705; letter-spacing: 2px; }
h1 { font: 400 clamp(2.2rem, 7vw, 3.4rem)/1 "Bebas Neue", Impact, sans-serif; margin: 0; letter-spacing: 0.5px; }
p { margin: 0; color: #b9c0cc; max-width: 34rem; }
.btns { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 6px; }
.btns a { font-weight: 700; padding: 13px 18px; text-decoration: none; }
.go { background: #f2b705; color: #10161f; }
.alt { color: #e9ecf1; border: 2px solid #e9ecf1; }
.hand { flex: 0 1 260px; max-width: 60vw; height: auto; transform-origin: 50% 85%; }
@media (prefers-reduced-motion: no-preference) {
  .hand { animation: wave 1.1s ease-in-out .3s 1 both; }
}
@keyframes wave { 0%,100% { transform: rotate(0); } 18% { transform: rotate(-13deg); } 40% { transform: rotate(10deg); } 62% { transform: rotate(-7deg); } 82% { transform: rotate(4deg); } }
</style>
</head>
<body>
<header><a href="/" aria-label="Pack4College home"><img src="LOGO" alt="Pack4College"></a></header>
<main>
<div class="copy">
<div class="code" aria-hidden="true">4-0-4</div>
<h1>Four fingers up, zero pages found.</h1>
<p>That link is old, or this school does not have a list yet. Try the finder, or tell us which school to add next.</p>
<div class="btns">
<a class="go" href="/#schools">Find your school</a>
<a class="alt" href="/#request">Request a school</a>
</div>
</div>
<img class="hand" src="HAND" alt="The Pack4College foam hand, four fingers up" width="465" height="591">
</main>
BEACON_HERE
</body>
</html>
""".replace('BEACON_HERE', BEACON).replace('LOGO', logo).replace('HAND', hand))

sys.path.insert(0, D)
import site_pages
for fname, title, h1, desc, body in site_pages.PAGES:
    if GA_ID and fname == 'privacy.html':
        body = site_pages.with_google_analytics(body)
    open(os.path.join(OUT, fname), 'w').write(metadata(site_pages.doc(title, h1, desc, body, ICONS, BEACON, FOOTLINKS, logo, SITE + '/' + fname), fname, SITE + '/' + fname))
    urls.append('/' + fname)

open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join('<url><loc>%s%s</loc></url>\n' % (SITE, u) for u in urls) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
open(os.path.join(OUT, '.htaccess'), 'w').write('''# Pack4College
ErrorDocument 404 /404.html
AddDefaultCharset UTF-8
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

for f in os.listdir(os.path.join(D, 'icons')):
    shutil.copy(os.path.join(D, 'icons', f), os.path.join(OUT, f))
open(os.path.join(OUT, 'site.webmanifest'), 'w').write(json.dumps({
    'name': 'Pack4College', 'short_name': 'Pack4College', 'start_url': '/', 'display': 'browser',
    'background_color': '#10161f', 'theme_color': '#10161f',
    'icons': [{'src': '/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, indent=1))

import og_render
OG.append((DEFAULT_OG[1:],) + OG_PAGES['index.html'])
drawn = og_render.render(sorted(set(OG)), OUT, os.path.join(OUT, hand.lstrip('/')))
print('%d share images (%d newly drawn)' % (len(set(OG)), drawn))

# Two zips: the site, and the share images. The images rarely change and are large,
# so they upload once into /og and stay there between site uploads.
OGZIP = os.path.join(D, '..', 'pack4college-og.zip')
for z in (ZIP, OGZIP):
    if os.path.exists(z):
        os.remove(z)
subprocess.run(['zip', '-q', '-r', '-9', ZIP, '.', '-x', 'og/*'], cwd=OUT, check=True)
subprocess.run(['zip', '-q', '-r', '-0', OGZIP, 'og'], cwd=OUT, check=True)
print('%d pages, %d shared images, %.1f MB site zip, %.1f MB share-image zip'
      % (len(urls), len(assets), os.path.getsize(ZIP) / 1e6, os.path.getsize(OGZIP) / 1e6))
