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
    <div class="brand"><b>PACK<svg class="h4" viewBox="0 0 120 160" role="img" aria-label="4"><g fill="var(--tape)"><rect x="34" y="128" width="52" height="28" rx="5"/><rect x="22" y="72" width="76" height="66" rx="18"/><rect x="24" y="22" width="16" height="70" rx="8"/><rect x="43" y="8" width="16" height="84" rx="8"/><rect x="62" y="14" width="16" height="78" rx="8"/><rect x="81" y="32" width="16" height="60" rx="8"/><rect x="26" y="98" width="50" height="17" rx="8.5" stroke="var(--band)" stroke-width="4"/></g></svg>COLLEGE</b><a class="sample" href="%(home)s">Find your school</a></div>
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
