"""Guide page: what colleges ban most often. One single-series bar list counted from the 17 school pages.
Counts were tallied from all.json (collect.py) and then checked row by row by hand."""
import os, re, json, html
D = os.path.dirname(os.path.abspath(__file__))
e = html.escape
CSS = re.search(r'<style>(.*?)</style>', open(D + '/jmu-packing-list.html').read(), re.S).group(1)
A = 'https://claude.ai/artifact/'
SCH = [('JMU', 'V8H2ZJbSSJuGVxpcPnJTZc'), ('Clemson', 'P6jhN8eaQTAJMmrMm9E5UG'), ('App State', 'QuJ7DiwDvadrcRGHJoYVhi'),
       ('UNC Charlotte', '2snAeVNFT6PUXniGnPByu7'), ('Texas A&M', 'FuS1u3o2kTJUyEiQ3bvFde'), ('NC State', 'WDnsJz7a9XnkfdjGyg7bB2'),
       ('UNC', 'BZMHeQEbatXodQnTakME5x'), ('ECU', '7441846wgS5rHWnoqFugKz'), ('UNCW', '1gj7fs9AJQEtxcc2ExMb3i'),
       ('UNCG', 'VZnkuKsejYsHvup1wkKfoN'), ('WCU', 'Rr4bdL1fTgBARtWtkyrcT6'), ('UNCP', 'QLMa5CTA21nw4MCjJJDnXW'),
       ('NC A&T', 'UaHtrFEk9TrnMB5B9ZPUfm'), ('NCCU', 'UwghgjBA1jFq1RQA8cSrCg'), ('WSSU', 'E4zzoF5SvzEFMCkeX7QD5y'),
       ('ECSU', '6anDL8xV97kWkzhigLRRGn'), ('Chowan', 'ArYNZg1Lt8vZ37UPdok2cA')]
NAMES = [s for s, _ in SCH]
N = len(SCH)
ALLBUT = lambda *x: [s for s in NAMES if s not in x]
# item, schools that ban it in standard rooms, {school: what it says instead}, one-line takeaway
ITEMS = [
 ('Candles', ALLBUT('UNCP'), {}, 'Buy a flameless one. A few schools ban wax warmers too.'),
 ('Space heaters', ALLBUT('UNC'), {}, 'Pack a warm blanket instead.'),
 ('Pets other than fish', ALLBUT('UNC Charlotte', 'Texas A&M', 'UNC'),
  {'UNC Charlotte': 'only in pet-friendly housing'}, 'Fish are the usual exception, often with a 10 gallon limit.'),
 ('Halogen lamps', ALLBUT('ECU', 'UNCP', 'NC A&T'), {}, 'Any LED desk lamp is fine.'),
 ('Hot plates', ['Clemson', 'App State', 'UNC Charlotte', 'Texas A&M', 'NC State', 'UNC', 'ECU', 'UNCG', 'WCU', 'NC A&T', 'NCCU', 'WSSU', 'ECSU'],
  {'UNCP': 'listed as permitted', 'JMU': 'bans open heating elements without naming hot plates', 'Chowan': 'bans glowing elements without naming hot plates'},
  'Leave it home.'),
 ('Toasters and toaster ovens', ['JMU', 'Clemson', 'App State', 'UNC Charlotte', 'Texas A&M', 'UNC', 'ECU', 'UNCW', 'WCU', 'NC A&T', 'NCCU', 'WSSU'],
  {'NC State': 'its two pages disagree', 'JMU': 'allowed in one apartment building', 'UNC Charlotte': 'allowed in apartment kitchens', 'UNC': 'allowed in apartment kitchens'},
  'Apartment kitchens are the common exception.'),
 ('Extension cords', ['JMU', 'Clemson', 'App State', 'Texas A&M', 'NC State', 'ECU', 'UNCW', 'UNCG', 'WCU', 'NC A&T', 'NCCU'],
  {'UNC Charlotte': 'only with a fuse', 'UNC': 'three-prong only', 'WSSU': 'no daisy chains'}, 'Bring a power strip with a breaker or surge protection.'),
 ('Hoverboards and e-scooters', ['Clemson', 'UNC Charlotte', 'NC State', 'UNC', 'UNCW', 'UNCG', 'WCU', 'UNCP', 'NC A&T', 'WSSU'], {},
  'The worry is lithium batteries charging indoors.'),
 ('Wi-Fi routers', ['JMU', 'Clemson', 'App State', 'UNC Charlotte', 'Texas A&M', 'UNC', 'UNCW', 'UNCG', 'WCU', 'WSSU'], {},
  'They interfere with campus Wi-Fi. Bring an Ethernet cable.'),
 ('Air fryers', ['JMU', 'UNC Charlotte', 'ECU', 'UNCG', 'WCU', 'UNCP', 'NC A&T', 'NCCU', 'WSSU'],
  {'UNC': 'allowed under 1000 watts', 'NC State': 'its two pages disagree', 'JMU': 'allowed in one apartment building', 'UNC Charlotte': 'allowed in apartment kitchens', 'NCCU': 'allowed in two apartment kitchens'},
  'The least settled item on the list. Check your school before you buy.'),
 ('LED strip lights', ['UNC Charlotte', 'UNC', 'ECU', 'UNCW', 'UNCG', 'NC A&T', 'NCCU', 'WSSU'],
  {'Clemson': 'allowed if not stuck on with adhesive'}, 'The adhesive is usually the problem, not the lights.'),
 ('Loft kits from home', ['Clemson', 'App State', 'UNC Charlotte', 'UNCW', 'UNCG', 'NC A&T'],
  {'JMU': 'allowed if it meets the loft policy', 'ECU': 'UL-listed bed lifts only', 'UNC': 'beds already loft', 'WCU': 'beds already loft'},
  'Many beds raise or loft on their own.'),
 ('Your own microwave', ['JMU', 'Clemson', 'ECU', 'NC A&T'],
  {'12 other schools': 'allowed, most with a wattage limit between 700 and 1200'}, 'These four supply one or rent one.'),
 ('Electric blankets', ['App State', 'UNCG', 'WCU', 'WSSU'], {}, 'Easy to miss on a winter shopping list.'),
 ('Command strips', ['App State', 'NC A&T', 'WSSU'],
  {'Clemson': 'allowed, but it warns about drywall', 'UNC Charlotte': 'allowed, but it warns about wall damage', 'ECU': 'cinder block walls only', 'UNCW': 'some halls only', 'UNCG': 'traditional halls only', 'UNCP': 'recommended'},
  'The item parents assume is always safe. It is not.'),
]
ITEMS.sort(key=lambda r: -len(r[1]))
for name, ban, other, _ in ITEMS:
    assert all(b in NAMES for b in ban), name
    assert len(set(ban)) == len(ban)

rows = ''
for i, (name, ban, other, take) in enumerate(ITEMS):
    k = len(ban)
    rest = ['UNCW'] if name == 'Your own microwave' else [s for s in NAMES if s not in ban and s not in other]
    oth = ''.join('<li><b>%s:</b> %s</li>' % (e(s), e(t)) for s, t in other.items())
    silent = '<p><b>Not on the list at:</b> %s. That is not the same as allowed.</p>' % e(', '.join(rest)) if rest else ''
    rows += '''<li class="row"><details id="item-%d"><summary>
      <span class="lab">%s</span><span class="val">%d of %d</span>
      <span class="track" aria-hidden="true"><i style="width:%.1f%%"></i></span>
    </summary><div class="more"><p>%s</p><p><b>Banned at:</b> %s.</p>%s%s</div></details></li>\n''' % (
        i, e(name), k, N, 100.0 * k / N, e(take), e(', '.join(ban)), ('<ul>%s</ul>' % oth) if oth else '', silent)

schools = ''.join('<li><a href="%s%s">%s</a></li>' % (A, u, e(s)) for s, u in SCH)
top = ITEMS[0]
faq = [('What do colleges ban most often in dorms?', 'At the %d schools Pack4College has checked, candles and space heaters are each banned at %d, pets other than fish at %d, and halogen lamps at %d.' % (N, len(ITEMS[0][1]), len(ITEMS[2][1]), len(ITEMS[3][1]))),
       ('Are air fryers allowed in college dorms?', 'It depends on the school. Of %d schools checked, 9 ban air fryers in standard dorm rooms, one allows them under 1000 watts, one has pages that disagree, and 6 do not mention them.' % N),
       ('Are Command strips allowed in dorms?', 'Not everywhere. Three of %d schools checked ban them outright, and five more limit them to certain halls or wall types.' % N),
       ('Can you bring a microwave to college?', 'Usually, with a wattage limit. Four of %d schools checked do not let students bring their own because the room has one or the school rents one.' % N)]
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
.val { font-variant-numeric: tabular-nums; font-weight: 600; white-space: nowrap; }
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
<meta name="description" content="What colleges ban most often in dorms, counted from the housing rules of %(n)d schools: candles, space heaters, air fryers, Command strips and more.">
<meta property="og:title" content="What Colleges Ban Most Often in Dorms: %(n)d Schools Counted">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600;700&display=swap">
<style>%(css)s</style>

<header class="hero">
  <div class="wrap mid">
    <div class="brand"><b>PACK<svg class="h4" viewBox="0 0 120 160" role="img" aria-label="4"><g fill="var(--tape)"><rect x="34" y="128" width="52" height="28" rx="5"/><rect x="22" y="72" width="76" height="66" rx="18"/><rect x="24" y="22" width="16" height="70" rx="8"/><rect x="43" y="8" width="16" height="84" rx="8"/><rect x="62" y="14" width="16" height="78" rx="8"/><rect x="81" y="32" width="16" height="60" rx="8"/><rect x="26" y="98" width="50" height="17" rx="8.5" stroke="var(--band)" stroke-width="4"/></g></svg>COLLEGE</b><span class="sample">Sample page</span></div>
    <p class="crumb"><a href="%(home)s">Home</a> / Guides / Plan</p>
    <h1>What colleges <em>ban most often</em></h1>
    <p class="lede">We read the housing rules at %(n)d schools and counted. Here is what gets banned in dorm rooms, from almost everywhere to only a few.</p>
    <p class="checked">Counted from each school's own housing pages on November 26, 2026. %(n)d schools is a small sample, mostly in North Carolina, and it grows as we add schools.</p>
  </div>
</header>

<div class="wrap mid">
<main>

  <section aria-labelledby="chart-h">
    <h2 id="chart-h">Banned in dorm rooms, out of %(n)d schools</h2>
    <p class="note">Each bar counts schools that ban the item in standard residence hall rooms. Tap a row to see which schools, and what the others say.</p>
    <ol class="chart">
%(rows)s    </ol>
    <p class="note">If an item is not on a school's list, that does not mean it is allowed. It means the school did not say.</p>
  </section>

  <aside class="adslot" aria-label="Advertising space"><span>Ad space</span><small>Empty in this sample. Reserved so the layout does not shift when ads are added.</small></aside>

  <section aria-labelledby="take-h">
    <h2 id="take-h">What this means for your shopping list</h2>
    <ol class="take">
      <li><div><b>Skip anything with a flame or a glowing coil.</b><span>Candles, space heaters, hot plates and halogen lamps are banned almost everywhere we looked.</span></div></li>
      <li><div><b>Do not buy an air fryer until you check.</b><span>Nine schools ban them in dorm rooms, one allows them, and one cannot agree with itself.</span></div></li>
      <li><div><b>Command strips are not a safe bet.</b><span>Three schools ban them and five more limit where they can go. Look up your hall first.</span></div></li>
      <li><div><b>Wait on the microwave.</b><span>Four schools supply or rent one, and the rest set wattage limits that many store models exceed.</span></div></li>
    </ol>
  </section>

  <section aria-labelledby="schools-h">
    <h2 id="schools-h">Check your own school</h2>
    <p class="note">Every count above comes from these pages. Each one has the full list and the school's sources.</p>
    <ul class="links">%(schools)s</ul>
    <p class="note">Coming from North Carolina? <a href="%(nc)s"><b>Compare 14 NC schools side by side</b></a>.</p>
  </section>

  <section aria-labelledby="read-h">
    <h2 id="read-h">Read next</h2>
    <ul class="next"><li>Twin XL, explained (soon)</li><li>What to buy after you arrive (soon)</li><li>The general packing list for any school (soon)</li></ul>
  </section>

  <section aria-labelledby="faq-h">
    <h2 id="faq-h">Quick answers</h2>
    <div>%(faq)s</div>
  </section>

  <section class="trust" aria-labelledby="trust-h">
    <h2 id="trust-h">How this was counted</h2>
    <dl class="trustgrid">
      <div><dt>Last counted</dt><dd>November 26, 2026</dd></div>
      <div><dt>Schools</dt><dd>%(n)d</dd></div>
      <div><dt>Editor</dt><dd>Bryan Somers</dd></div>
    </dl>
    <p class="note">A school counts only when its own housing page names the item as banned in standard rooms. Apartment-only exceptions still count as banned. Where a school limits an item, allows it, or contradicts itself, the row says so when you open it. We do not guess at schools that say nothing.</p>
    <button type="button" class="fix" id="fix-btn">Report a correction</button>
  </section>

</main>
<footer>
  <p>Pack4College is independent and is not affiliated with or endorsed by any school named here. Rules change, so confirm with your housing office before you buy.</p>
</footer>
</div>
<script>
document.getElementById("fix-btn").addEventListener("click", function () { this.textContent = "Corrections form is not connected in this sample"; });
</script>
<script type="application/ld+json">%(ld)s</script>
''' % dict(n=N, css=CSS + XCSS, rows=rows, schools=schools, faq=faqhtml, ld=ld,
           home=A + 'CYXJ1dUWknL13t4LPhRnh8', nc=A + '9zpAh8bDwkHcr1w2F1Nr4M')
out = D + '/most-banned.html'
open(out, 'w').write(PAGE + open(D + '/topbtn.html').read())
for name, ban, other, _ in ITEMS: print('%2d  %s' % (len(ban), name))
