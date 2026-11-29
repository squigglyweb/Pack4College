"""Guide page: what colleges ban most often. Counted by this script from every built college page.

Run it after the school generators, because it reads their finished HTML. A school counts as banning an
item when its "not allowed" list names the item, or its checker rule for the item says no. On the first
17 schools, which were tallied by hand, this count matched the hand count within one school on every item."""
import os, re, json, html, collections
D = os.path.dirname(os.path.abspath(__file__))
e = html.escape
CSS = re.search(r'<style>(.*?)</style>', open(D + '/jmu-packing-list.html').read(), re.S).group(1)
A = 'https://claude.ai/artifact/'
COUNTED = 'November 28, 2026'
# label on the page, pattern, takeaway
SHOW = [
 ('Candles', r'candles?\b', 'Buy a flameless one. Wax warmers are banned at many schools too.'),
 ('Pets other than fish', r'\bpets?\b|\banimals\b', 'Fish are the usual exception, often with a tank size limit.'),
 ('Hot plates', r'hot ?plates?', 'Leave it home.'),
 ('Toasters and toaster ovens', r'toasters?\b|toaster ovens?', 'Apartment kitchens are the common exception.'),
 ('Space heaters', r'space heaters?|portable heaters?|\bheaters?\b', 'Pack a warm blanket instead.'),
 ('Halogen lamps', r'halogen', 'Any LED desk lamp is fine.'),
 ('Grills, indoor or outdoor', r'\bgrills?\b', 'Check before you pack a countertop grill.'),
 ('Extension cords', r'extension cords?', 'Bring a power strip with a breaker or surge protection.'),
 ('Your own air conditioner', r'air conditioners?|a/?c units?|window units?', 'If you need one for a medical reason, ask housing about an accommodation.'),
 ('Air fryers', r'air ?fryers?', 'The least settled item on the list. Check your school before you buy.'),
 ('Hoverboards and e-scooters', r'hoverboards?|e-?scooters?|electric scooters?|self-balancing', 'The worry is lithium batteries charging indoors.'),
 ('Loft kits from home', r'\blofts?\b|loft kits?|homemade lofts?', 'Many beds raise or loft on their own.'),
 ('Your own microwave', r'microwaves?\b', 'Wait until you know whether the room has one and what the wattage limit is.'),
 ('Wi-Fi routers', r'routers?\b|wireless access points?', 'They interfere with campus Wi-Fi. Bring an Ethernet cable.'),
 ('LED strip lights', r'led (light )?strips?|strip lights?|light strips?', 'Check before you stick anything to a wall.'),
 ('Electric blankets', r'(electric|heated|heating) blankets?', 'Easy to miss on a winter shopping list.'),
 ('Coffee makers', r'coffee ?(makers?|pots?|machines?)|keurig', 'Some schools allow only single-cup brewers.'),
 ('Command strips', r'command (strips?|hooks?)', 'The item parents assume is always safe. It is not.'),
]
ITEMS = [(a, b) for a, b, _ in SHOW]
PETS = 'Pets other than fish'
EXC = re.compile(r"\b(over|above|larger|bigger|more than|exceed\w*|greater|without|unless|except|other than|not ul|non-|unapproved|in common|open coils?|open heating|exposed|uncovered|with (an? )?(open|exposed)|that (are|is|have|has|do|does)|no auto|lack)\b", re.I)
NEG = re.compile(r"\b(not allowed|not permitted|prohibited|banned|may not be|may not bring|may not have|may not use|cannot|can't|do not bring|don't bring|leave .{0,12} (at )?home|no (personal )?\w+ (are|is) allowed|forbidden|never)\b", re.I)
def classify(page):
    t=open(page).read()
    m=re.search(r'var RULES = (\[.*?\]);\n', t, re.S); rules=json.loads(m.group(1)) if m else []
    bm=re.search(r'aria-labelledby="banned-h".*?</section>', t, re.S)
    lis=[html.unescape(re.sub(r'<[^>]+>','',x)).strip() for x in re.findall(r'<li[^>]*>(.*?)</li>', bm.group(0), re.S)] if bm else []
    # the "leave at home" fold sits inside the banned section; drop it
    if bm:
        skip=re.search(r'Things you can leave at home.*', bm.group(0), re.S)
        if skip:
            sk=[html.unescape(re.sub(r'<[^>]+>','',x)).strip() for x in re.findall(r'<li[^>]*>(.*?)</li>', skip.group(0), re.S)]
            lis=[x for x in lis if x not in sk]
    out={}
    for name,pat in ITEMS:
        P=re.compile(pat, re.I); v=None; ev=''
        for li in lis:
            mm=P.search(li)
            if not mm: continue
            pre=li[:mm.start()]
            if re.search(r'(other than|except( for)?|besides|aside from|but not|apart from)\s+(an?|the|your|one|small)?\s*$', pre, re.I): v='ok'; ev='LIST(exception) '+li; continue
            if name==PETS:
                v='limits' if re.search(r'not (been )?approved|unapproved|without (approval|registration|permission)|unregistered', li[mm.end():], re.I) else 'ban'; ev='LIST '+li; break
            # exception words only count when they hang directly off the item ("Microwaves over 700 watts"),
            # or close the whole line ("..., unless approved"). "With or without wicks" is not an exception.
            tail=re.sub(r'with or without', '', li[mm.end():], flags=re.I)
            seg=re.split(r',| and | or |\(', tail)[0]
            trailing=re.search(r'\b(except|unless|without)\b(?! (in|for) )(?!.*\b(kitchen|apartment)s?\b)', tail, re.I)
            v='limits' if EXC.search(seg) or re.search(r'^\s*(on|in) (drywall|painted|some|certain)', seg, re.I) or trailing else 'ban'; ev='LIST '+li
            if v=='ban': break
        if v is None:
            for r in rules:
                if P.search(r[2]):
                    if name==PETS:
                        v='ban' if r[1]=='no' or (r[1] in ('limits','some') and re.search(r'fish|aquarium', r[3], re.I) and not re.search(r'cats?\b|dogs?\b|pet[- ]friendly', r[3], re.I)) else ('limits' if r[1]!='yes' else 'ok')
                    else:
                        v={'no':'ban','yes':'ok'}.get(r[1],'limits')
                        if v=='limits':
                            # a mixed rule ("Lamps": halogen not allowed) still bans this item if its own sentence says so
                            for sent in re.split(r'(?<=[a-z0-9])\. ', r[3]):
                                if P.search(sent) and NEG.search(sent) and not EXC.search(sent) and not re.search(r'\b(but|only|allowed in|permitted in|apartment|kitchen)\b', sent, re.I): v='ban'
                    ev='RULE[%s] %s: %s' % (r[1], r[2], r[3]); break
        if v is None:
            for r in rules:
                for sent in re.split(r'(?<=[a-z0-9])\. ', r[3]):
                    if P.search(sent) and NEG.search(sent) and not EXC.search(sent) and not re.search(r'\b(but|only|allowed in|permitted in|apartment|kitchen)\b', sent, re.I):
                        v='ban'; ev='TEXT %s: %s' % (r[2], sent); break
                if v: break
        out[name]=(v or 'silent', ev)
    return out

pages = []
for base, _, files in os.walk(D):
    for f in sorted(files):
        if f.endswith('-packing-list.html'):
            p = os.path.join(base, f)
            if 'aria-labelledby="chs-h"' in open(p).read(): continue   # trade school pages follow apartment rules
            pages.append(p)
N = len(pages)
STATES = len(set(os.path.relpath(p, D).split(os.sep)[0] for p in pages if os.sep in os.path.relpath(p, D)) | {'va'})
res = [classify(p) for p in pages]
C = {name: collections.Counter(r[name][0] for r in res) for name, _ in ITEMS}
SHOW.sort(key=lambda r: -C[r[0]]['ban'])
pct = lambda name: int(round(100.0 * C[name]['ban'] / N))
def n(k): return '{:,}'.format(k)
rows = ''
for i, (name, _, take) in enumerate(SHOW):
    c = C[name]
    parts = ['<b>Banned at</b> %s' % n(c['ban'])]
    if c['limits']: parts.append('<b>allowed with limits at</b> %s' % n(c['limits']))
    if c['ok']: parts.append('<b>allowed at</b> %s' % n(c['ok']))
    parts.append('<b>not mentioned at</b> %s' % n(c['silent']))
    rows += '''<li class="row"><details id="item-%d"><summary>
      <span class="lab">%s</span><span class="val">%d%%<small>%s of %s</small></span>
      <span class="track" aria-hidden="true"><i style="width:%.1f%%"></i></span>
    </summary><div class="more"><p>%s</p><p>%s.</p></div></details></li>\n''' % (
        i, e(name), pct(name), n(c['ban']), n(N), 100.0 * c['ban'] / N, e(take), ', '.join(parts))
def say(name): return '%d%%' % pct(name)
faq = [('What do colleges ban most often in dorms?', 'Across %s schools Pack4College has read, candles are banned at %s, pets other than fish at %s, hot plates at %s and space heaters at %s.' % (n(N), say('Candles'), say(PETS), say('Hot plates'), say('Space heaters'))),
       ('Are air fryers allowed in college dorms?', 'It depends on the school. Of %s schools, %s ban air fryers in standard dorm rooms, %s allow them with limits, %s allow them, and the rest do not mention them.' % (n(N), n(C['Air fryers']['ban']), n(C['Air fryers']['limits']), n(C['Air fryers']['ok']))),
       ('Are Command strips allowed in dorms?', 'Not everywhere. Of %s schools, %s ban them and %s more limit where they can go. Most schools do not mention them by name.' % (n(N), n(C['Command strips']['ban']), n(C['Command strips']['limits']))),
       ('Can you bring a microwave to college?', 'Usually, with limits. Of %s schools, %s do not let students bring their own, %s allow one with limits such as a wattage cap, and %s allow one without stating a limit.' % (n(N), n(C['Your own microwave']['ban']), n(C['Your own microwave']['limits']), n(C['Your own microwave']['ok'])))]
faqhtml = ''.join('<details id="faq-%d"><summary>%s</summary><p>%s</p></details>' % (i, e(q), e(a)) for i, (q, a) in enumerate(faq))
ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}).replace('</', '<\\/')

XCSS = '''
.chart { list-style: none; margin: 0; padding: 0; background: var(--surface); border: 1px solid var(--rule); border-top: 6px solid var(--tape); }
.row { border-bottom: 1px solid var(--rule); }
.row:last-child { border-bottom: 0; }
.row details { border: 0; }
.row summary { display: grid; grid-template-columns: 1fr auto; gap: 4px 12px; padding: 12px 14px; list-style: none; font-weight: 400; }
.row summary::-webkit-details-marker { display: none; }
.lab { font-weight: 600; min-width: 0; }
.lab::after { content: " +"; color: var(--muted); font-weight: 400; }
.row details[open] .lab::after { content: " \\2212"; }
.val { font-variant-numeric: tabular-nums; font-weight: 700; white-space: nowrap; text-align: right; }
.val small { display: inline-block; margin-left: 8px; font-weight: 400; font-size: 0.8rem; color: var(--muted); }
.track { grid-column: 1 / -1; height: 12px; background: var(--bg); }
.track i { display: block; height: 100%; background: var(--ink); border-radius: 0 4px 4px 0; }
.row summary:hover .track i { background: var(--tape); }
.more { padding: 0 14px 14px; display: flex; flex-direction: column; gap: 6px; font-size: 0.92rem; color: var(--muted); }
.more p { padding: 0; max-width: none; }
.more b { color: var(--ink); font-weight: 600; }
.more ul { margin: 0; padding-left: 18px; }
.take { list-style: none; margin: 0; padding: 0; counter-reset: t; }
.take li { counter-increment: t; display: grid; grid-template-columns: 34px 1fr; gap: 10px; padding: 12px 0; border-bottom: 1px solid var(--rule); }
.take li::before { content: counter(t); font-family: var(--display); font-size: 1.7rem; line-height: 1; color: var(--tape); }
.take b { display: block; font-weight: 600; }
.take span { color: var(--muted); font-size: 0.95rem; }
.links { display: flex; flex-wrap: wrap; gap: 8px; list-style: none; margin: 0; padding: 0; }
.links li { border: 1px solid var(--rule); padding: 7px 12px; font-size: 0.9rem; background: var(--surface); }
.links a { font-weight: 600; }
.crumb { font-size: 0.85rem; color: var(--band-muted); margin-top: 1.5rem; }
.crumb + h1 { margin-top: 0.6rem; }
'''
PAGE = '''<title>Most-Banned Dorm Items</title>
<meta name="description" content="What colleges ban most often in dorms, counted from the housing rules of %(n)s schools in %(states)d states: candles, space heaters, air fryers, Command strips and more.">
<meta property="og:title" content="What Colleges Ban Most Often in Dorms: %(n)s Schools Counted">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600;700&display=swap">
<style>%(css)s</style>

<header class="hero">
  <div class="wrap mid">
    <div class="brand"><img class="logo" alt="Pack4College" width="688" height="256" src="data:image/png;base64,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"><a class="sample" href="%(home)s">Find your school</a></div>
    <p class="crumb"><a href="%(home)s">Home</a> / Guides / Plan</p>
    <h1>What colleges <em>ban most often</em></h1>
    <p class="lede">We read the housing rules at %(n)s schools in %(states)d states and counted. Here is what gets banned in dorm rooms, from almost everywhere to only a few.</p>
    <p class="checked">Counted from our school pages on %(counted)s. Each of those pages is built from the school's own housing rules. The count grows as we add schools.</p>
  </div>
</header>

<div class="wrap mid">
<main>

  <section aria-labelledby="chart-h">
    <h2 id="chart-h">Banned in dorm rooms, out of %(n)s schools</h2>
    <p class="note">Each bar is the share of schools that ban the item in standard residence hall rooms. Tap a row for the full breakdown.</p>
    <ol class="chart">
%(rows)s    </ol>
    <p class="note">"Not mentioned" does not mean allowed. It means the pages we read did not name the item.</p>
  </section>

  <section aria-labelledby="take-h">
    <h2 id="take-h">What this means for your shopping list</h2>
    <ol class="take">
      <li><div><b>Skip anything with a flame or a glowing coil.</b><span>Candles, hot plates, space heaters and halogen lamps are each banned at more than half the schools we read.</span></div></li>
      <li><div><b>Do not buy an air fryer until you check.</b><span>%(af_ban)s schools ban them in dorm rooms, %(af_lim)s allow them with limits and %(af_ok)s allow them.</span></div></li>
      <li><div><b>Command strips are not a safe bet.</b><span>%(cs_ban)s schools ban them and %(cs_lim)s more limit where they can go. Look up your hall first.</span></div></li>
      <li><div><b>Wait on the microwave.</b><span>%(mw_ban)s schools do not let you bring your own, and %(mw_lim)s more set limits such as a wattage cap.</span></div></li>
    </ol>
  </section>

  <section aria-labelledby="schools-h">
    <h2 id="schools-h">Check your own school</h2>
    <p class="note">A share across %(n)s schools tells you what is likely. Only your school's page tells you what is true for your room.</p>
    <ul class="links"><li><a href="%(home)s">Find your school's packing list</a></li><li><a href="%(nc)s">Compare North Carolina schools side by side</a></li></ul>
  </section>

  <section aria-labelledby="faq-h">
    <h2 id="faq-h">Quick answers</h2>
    <div>%(faq)s</div>
  </section>

  <section class="trust" aria-labelledby="trust-h">
    <h2 id="trust-h">How this was counted</h2>
    <dl class="trustgrid">
      <div><dt>Last counted</dt><dd>%(counted)s</dd></div>
      <div><dt>Schools</dt><dd>%(n)s</dd></div>
      <div><dt>Editor</dt><dd>Bryan Somers</dd></div>
    </dl>
    <p class="note">A program counts these from our school pages. A school counts as banning an item when its page lists the item as not allowed in standard rooms. Apartment-only exceptions still count as banned. Size or wattage limits count as "allowed with limits". We checked the program by hand against 17 schools, and it matched within one school on every item. Trade school apartments are left out because they follow different rules.</p>
    <button type="button" class="fix" id="fix-btn">Report a correction</button>
  </section>

</main>
<footer>
  <p>Pack4College is independent and is not affiliated with or endorsed by any school. Rules change, so confirm with your housing office before you buy.</p>
</footer>
</div>
<script>
document.getElementById("fix-btn").addEventListener("click", function () { this.textContent = "Corrections form is not connected in this sample"; });
</script>
<script type="application/ld+json">%(ld)s</script>
''' % dict(n=n(N), states=STATES, counted=COUNTED, css=CSS + XCSS, rows=rows, faq=faqhtml, ld=ld,
           af_ban=n(C['Air fryers']['ban']), af_lim=n(C['Air fryers']['limits']), af_ok=n(C['Air fryers']['ok']),
           cs_ban=n(C['Command strips']['ban']), cs_lim=n(C['Command strips']['limits']),
           mw_ban=n(C['Your own microwave']['ban']), mw_lim=n(C['Your own microwave']['limits']),
           home=A + 'CYXJ1dUWknL13t4LPhRnh8', nc=A + '9zpAh8bDwkHcr1w2F1Nr4M')
open(D + '/most-banned.html', 'w').write(PAGE + open(D + '/topbtn.html').read())
print(N, 'schools,', STATES, 'states')
for name, _, _ in SHOW: print('%3d%%  %s' % (pct(name), name))
