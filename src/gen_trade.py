"""Trade school page template. Housing is a furnished apartment, not a dorm, so the page leads with
what the apartment includes, then the housing partner, then the list. Reuses the shared stylesheet and helpers."""
import os, re, json
D = os.path.dirname(os.path.abspath(__file__))
exec(open(D + '/gen.py').read().split("\nNO2027")[0])

CHECKED = 'November 26, 2026'
XCSS = '''
/* CHS ad: wears the CHS new-look colors (deep navy, gold), not the Pack4College theme, so it reads as CHS's own ad */
.chsad { background: #061E39; color: #fff; border-radius: 10px; padding: 22px 18px 20px; margin: 1.75rem 0; position: relative; overflow: hidden; font-family: Inter, system-ui, sans-serif; }
.chsad::after { content: ""; position: absolute; right: -60px; top: -60px; width: 200px; height: 200px; border-radius: 50%; border: 28px solid rgba(233,183,70,0.14); pointer-events: none; }
.chsad .adlabel { font-size: 0.66rem; letter-spacing: 0.09em; text-transform: uppercase; color: #9FB3C8; }
.chsad .who { display: block; margin-top: 0.7rem; font-family: Montserrat, Inter, sans-serif; font-weight: 700; font-size: 0.8rem; letter-spacing: 0.06em; text-transform: uppercase; color: #FFD45B; }
.chsad .big { font-family: Montserrat, Inter, sans-serif; font-weight: 700; font-size: clamp(1.5rem, 5.2vw, 2.1rem); line-height: 1.12; margin: 0.35rem 0 0.5rem; color: #fff; text-wrap: balance; letter-spacing: 0; text-transform: none; }
.chsad .big em { font-style: normal; color: #E9B746; }
.chsad p.say { margin: 0; color: #D7E1EC; max-width: 34rem; font-size: 0.98rem; }
.chsad ul { list-style: none; display: flex; flex-wrap: wrap; gap: 6px 8px; padding: 0; margin: 0.9rem 0 0; }
.chsad ul li { font-size: 0.78rem; font-weight: 600; color: #061E39; background: #FFD45B; border-radius: 999px; padding: 4px 11px; }
.chsad .row { display: flex; flex-wrap: wrap; gap: 10px 16px; align-items: center; margin-top: 1.1rem; }
.chsad a.go { display: inline-flex; align-items: center; text-align: center; min-height: 52px; background: #E9B746; color: #061E39; font-family: Montserrat, Inter, sans-serif; font-weight: 700; text-decoration: none; padding: 14px 22px; border-radius: 7px; }
.chsad a.go:hover, .chsad a.go:focus-visible { background: #FFD45B; }
.chsad .tel { font-size: 0.9rem; color: #D7E1EC; }
.chsad .tel b { color: #fff; }
.chsad.slim { padding: 16px 16px; margin: 1rem 0; }
.chsad.slim .big { font-size: 1.2rem; margin: 0.3rem 0 0; }
.chsad.slim .row { margin-top: 0.8rem; }
.chsad.slim a.go { min-height: 46px; padding: 10px 18px; }
@media (max-width: 520px) { .chsad a.go { width: 100%; justify-content: center; } }
@media (min-width: 760px) { .chsad { padding: 30px 32px 28px; } .chsad.slim { display: flex; align-items: center; justify-content: space-between; gap: 20px; padding: 18px 24px; } .chsad.slim .row { margin-top: 0; flex: none; } }
.track { display: inline-block; margin-top: 1.5rem; font-size: 0.7rem; font-weight: 700; letter-spacing: 0.09em; text-transform: uppercase; color: var(--tape); border: 1px solid var(--tape); padding: 3px 8px; }
.tagline { margin-top: 0.9rem; font-weight: 600; color: var(--band-ink); max-width: 34rem; }
.track + h1 { margin-top: 0.75rem; }
.chs { background: var(--surface); border: 1px solid var(--rule); border-top: 6px solid var(--tape); padding: 20px 16px; }
.badge { align-self: flex-start; background: var(--tape); color: var(--tape-ink); font-size: 0.7rem; font-weight: 700; letter-spacing: 0.09em; text-transform: uppercase; padding: 4px 9px; }
.chs .lead { font-size: 1.05rem; max-width: 38rem; }
.photo { min-height: 150px; display: grid; place-items: center; text-align: center; padding: 14px; font-size: 0.8rem; color: var(--muted); border: 1px dashed var(--muted); background: repeating-linear-gradient(135deg, transparent 0 9px, var(--rule) 9px 10px); }
.why { list-style: none; margin: 0; padding: 0; counter-reset: why; }
.why li { counter-increment: why; display: grid; grid-template-columns: 34px 1fr; gap: 10px; padding: 12px 0; border-bottom: 1px solid var(--rule); }
.why li::before { content: counter(why); font-family: var(--display); font-size: 1.7rem; line-height: 1; color: var(--tape); }
.why b { font-weight: 600; }
.whyd { border: 0; min-width: 0; }
.whyd > summary { list-style: none; cursor: pointer; padding: 0; display: flex; justify-content: space-between; gap: 12px; align-items: baseline; }
.whyd > summary::-webkit-details-marker { display: none; }
.whyd > summary::after { content: "+"; color: var(--muted); font-weight: 700; }
.whyd[open] > summary::after { content: "\\2212"; }
.whyd > span { display: block; margin-top: 4px; }
.why span { color: var(--muted); font-size: 0.92rem; }
.chs h3 { margin-top: 0.5rem; }
.tablewrap { overflow-x: auto; }
.prices { border-collapse: collapse; width: 100%; min-width: 300px; font-size: 0.95rem; font-variant-numeric: tabular-nums; }
.prices th, .prices td { text-align: left; padding: 9px 12px 9px 0; border-bottom: 1px solid var(--rule); }
.prices th { font-size: 0.72rem; letter-spacing: 0.09em; text-transform: uppercase; color: var(--muted); }
.prices td:first-child { font-weight: 600; }
.know { list-style: none; margin: 0; padding: 0; }
.know li { padding: 9px 0 9px 14px; border-left: 4px solid var(--warn); margin-bottom: 8px; font-size: 0.95rem; }
.cta { display: flex; flex-wrap: wrap; gap: 10px 16px; align-items: center; }
.cta a.btn { background: var(--ink); color: var(--bg); font-weight: 700; text-decoration: none; padding: 14px 20px; }
.cta { margin-top: 0.5rem; }
.cta span { font-size: 0.92rem; color: var(--muted); }
.conn { font-size: 0.9rem; border-left: 4px solid var(--tape); padding: 2px 0 2px 12px; max-width: 38rem; }
'''

TPL = open(D + '/trade_tpl.html').read() if os.path.exists(D + '/trade_tpl.html') else None

def chsad(s, slim=False):
    """CHS ad in the CHS new-look colors, linked to this school's CHS housing page."""
    a = (e(s['applyurl']), e(s['short']))
    if slim:
        return ('<aside class="chsad slim" aria-label="Advertisement"><div><span class="adlabel">Advertisement</span>'
                '<p class="big">Still need a place near %s? <em>CHS has you.</em></p></div>'
                '<div class="row"><a class="go" rel="sponsored" href="%s">Find your housing</a></div></aside>') % (a[1], a[0])
    return ('<aside class="chsad" aria-label="Advertisement"><span class="adlabel">Advertisement</span>'
            '<span class="who">%s</span>'
            '<p class="big">Start at %s with <em>Confidence.</em></p>'
            '<p class="say">Furnished apartments near campus, a roommate matched for you, and real people to call when you need them.</p>'
            '<ul><li>Since 1988</li><li>150+ campuses</li><li>Real people</li></ul>'
            '<div class="row"><a class="go" rel="sponsored" href="%s">Find your %s housing</a>'
            '<span class="tel">Or call <b>%s</b></span></div></aside>') % (e(s['partner']), a[1], a[0], a[1], e(s['phone']))

def tpage(s):
    short = s['short']
    n = 0
    groups = ''
    for gi, (gname, items) in enumerate(s['list']):
        lis = ''
        for it in items:
            n += 1
            p = pick('l%d' % n, it[2], False, short) if len(it) > 2 else ''
            lis += ('<li><label><input type="checkbox" id="i-%d"><div><b>%s</b><span>%s</span></div></label>%s</li>\n'
                    % (n, e(it[0]), e(it[1]), p))
        groups += ('<details class="group"%s><summary><h3>%s</h3><span class="gc"></span></summary><ul class="items">\n%s</ul></details>\n'
                   % ('', e(gname), lis))
        if gi == 1:
            groups += chsad(s, True) + '\n'
    facts = ''.join('<div><dt>%s</dt><dd>%s<small>%s</small></dd></div>' % (e(a), e(b), e(c)) for a, b, c in s['facts'])
    if len(s['facts']) > 4:
        fl = ['<div><dt>%s</dt><dd>%s<small>%s</small></dd></div>' % (e(a), e(b), e(c)) for a, b, c in s['facts']]
        facts = ''.join(fl[:4]) + '</dl><details class="fold"><summary>Show all %d quick facts</summary><dl class="facts">%s</dl></details><dl hidden>' % (len(fl), ''.join(fl[4:]))
    bl = ['<li>%s</li>' % e(b) for b in s['banned']]
    banned = ''.join(bl[:6]) + '</ul><details class="fold"><summary>Show all %d</summary><ul class="banned">%s</ul></details><ul hidden>' % (len(bl), ''.join(bl[6:]))
    chips = ''.join('<button type="button" id="chip-%d" data-q="%s">%s</button>' % (i, e(c.lower()), e(c)) for i, c in enumerate(s['chips']))
    skip = ''.join('<li><b>%s</b> <span>%s</span></li>' % (e(a), e(b)) for a, b in s['skip'])
    faq = ''.join('<details id="faq-%d"><summary>%s</summary><p>%s</p></details>' % (i, e(q), e(a)) for i, (q, a) in enumerate(s['faq']))
    srcs = ''.join('<li><a href="%s">%s</a></li>' % (e(u), e(t)) for t, u in s['sources'])
    TU = {'UTI Mooresville': 'TbYrqtHjvysqvWu4B6Zfba', 'UTI Houston': 'HXMdUePeQCiZSpL6FWB3vJ', 'UTI Exton': 'WoXU16GtrweonueKDSa2mQ'}
    others = ''.join('<li class="on"><a href="https://claude.ai/artifact/%s">%s</a></li>' % (TU[o], e(o)) if o in TU else '<li>%s</li>' % e(o) for o in s['others'])
    why = ''.join('<li><details class="whyd"><summary><b>%s</b></summary><span>%s</span></details></li>' % (e(a), e(b)) for a, b in s['why'])
    know = ''.join('<li>%s</li>' % e(k) for k in s['know'])
    prices = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (e(a), e(b), e(c)) for a, b, c in s['prices'])
    gear = [('Zippered moving bags', 'Soft bags fold flat once they are empty, which matters in a shared apartment.', 'Heavy-duty zippered moving bags, set of 4'),
            ('Folding hand truck', 'Apartments can be a long walk from the parking lot, and some are upstairs.', 'Folding hand truck with bungee cords'),
            ('Packing tape and labels', 'Put your name on every bag. Up to five roommates are moving in around the same time.', 'Packing tape and adhesive labels')]
    gearhtml = ''.join('<li><div><h3>%s</h3><p>%s</p></div>%s</li>' % (e(a), e(b), pick('g%d' % i, c, False, short)) for i, (a, b, c) in enumerate(gear))
    WORD = {'yes': 'Yes', 'no': 'No', 'limits': 'Yes, with limits', 'both': 'The list says both'}
    qa = [(r[4], '%s. %s' % (WORD[r[1]], r[3])) for r in s['rules']]
    qahtml = ''.join('<details id="qa-%d"><summary>%s</summary><p>%s</p></details>' % (i, e(q), e(a)) for i, (q, a) in enumerate(qa))
    flag = '<p class="flag"><b>Worth knowing</b>%s</p>' % e(s['trustnote']) if s.get('trustnote') else ''
    first = s['chips'][0].lower()
    v = dict(chip=chip(s['facts'], s.get('checked', CHECKED), 'Prices'), short=e(short), name=e(s['name']), partner=e(s['partner']), pshort=e(s['pshort']), css=CSS + XCSS, checked=s.get('checked', CHECKED),
             lede=e(s['lede']), metadesc=e(s['metadesc']), facts=facts, factnote=e(s['factnote']), chips=chips, first=e(first),
             banned=banned, bannednote=e(s['bannednote']), groups=groups, gear=gearhtml, skip=skip, faq=faq, others=others,
             srcs=srcs, slug=s['slug'], why=why, know=know, prices=prices, pricenote=e(s['pricenote']), chslead=e(s['chslead']),
             versus=e(s['versus']), applyurl=e(s['applyurl']), phone=e(s['phone']), listnote=e(s['listnote']),
             src_school=srcline(*s['sources'][0]), src_partner=srcline(*s['sources'][1]), src_list=srcline(*s['sources'][2]),
             qahtml=qahtml, qan=str(len(qa)), topbtn=TOPBTN, go=go(s['name'] + ', ' + s.get('state', 'North Carolina')), weather=weather(s['slug']), ld=faq_ld(list(s['faq']) + qa), ad=chsad(s), flag=flag,
             rules=json.dumps([r[:4] for r in s['rules']]), shortjs=json.dumps(short), firstjs=json.dumps(first))
    out = PAGE
    for k, val in v.items():
        out = out.replace('[[%s]]' % k, val)
    assert not re.findall(r'\[\[[a-z_]+\]\]', out), re.findall(r'\[\[[a-z_]+\]\]', out)
    return re.sub(r"\b([A-Z][A-Za-z.&-]*s)'s\b", r"\1'", out)

PAGE = '''<title>[[short]] Packing List</title>
<meta name="description" content="[[metadesc]]">
<meta property="og:title" content="What to Pack for [[name]]: Apartment Packing List and Student Housing">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600;700&family=Montserrat:wght@700&display=swap">
<style>[[css]]</style>

<header class="hero">
  <div class="wrap wide">
    <div class="brand"><img class="logo" alt="Pack4College" width="688" height="256" src="data:image/png;base64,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">[[chip]]</div>
    <span class="track">Trade school</span>
    <h1>What to pack for <em>[[name]]</em></h1>
    <p class="lede">[[lede]]</p>
    <p class="tagline">We search the internet for student housing information so you don't have to.</p>
    <p class="checked">Facts checked against [[short]] and [[partner]] pages on [[checked]]. Product picks and photos are placeholders until the links are connected.</p>
  </div>
</header>

<div class="wrap wide">
<nav class="jump" aria-label="On this page"><a href="#facts-h">Quick facts</a><a href="#wx-h">Weather</a><a href="#chs-h">Housing</a><a href="#check-h">Can I bring it?</a><a href="#banned-h">Not allowed</a><a href="#list-h">Packing list</a><a href="#faq-h">Questions</a></nav>
<main>

  <p class="disclosure">Pack4College was founded by Bryan Somers, who works in student housing at [[partner]]. This page recommends [[pshort]] housing, so you should know that up front. Some product links are affiliate links, and Pack4College may earn a commission at no extra cost to you.</p>

  <section aria-labelledby="facts-h">
    <h2 id="facts-h">[[short]] housing quick facts</h2>
    <dl class="facts">[[facts]]</dl>
    <p class="note">[[factnote]]</p>
    [[src_partner]]
  </section>

  [[weather]]

  <section class="chs" aria-labelledby="chs-h">
    <span class="badge">Our housing pick</span>
    <h2 id="chs-h">Where [[short]] students live: [[partner]]</h2>
    <p class="lead">[[chslead]]</p>
    <div class="photo" role="img" aria-label="Photo placeholder">Photo of a real [[pshort]] apartment near campus goes here</div>
    <ol class="why">[[why]]</ol>
    <p class="note">[[versus]]</p>
    [[src_school]]

    <details class="fold"><summary>What it costs each month</summary>
    <div class="tablewrap">
      <table class="prices">
        <thead><tr><th>Category</th><th>Shared bedroom</th><th>Private bedroom</th></tr></thead>
        <tbody>[[prices]]</tbody>
      </table>
    </div>
    <p class="note">[[pricenote]]</p>
    [[src_partner]]
    </details>

    <details class="fold"><summary>Know before you apply</summary>
    <ul class="know">[[know]]</ul>
    </details>

    <div class="cta">
      <a class="btn" id="chs-apply" href="[[applyurl]]">See apartments and apply at [[pshort]]</a>
      <span>Or call [[pshort]] at <b>[[phone]]</b></span>
    </div>
    <p class="conn">Why we say this plainly: Pack4College's founder works for [[partner]]. That is how we know trade school housing, and it is why we tell you when we are recommending them.</p>
  </section>

  <section aria-labelledby="check-h">
    <h2 id="check-h">Can I bring it to [[pshort]] housing?</h2>
    <div class="checker">
      <input type="search" id="check-input" placeholder="Type an item, like [[first]]" aria-label="Item to check" autocomplete="off">
      <div class="chips" id="check-chips">[[chips]]</div>
      <div class="verdict" id="check-out" role="status" aria-live="polite"></div>
    </div>
    <p class="note">Answers come only from [[pshort]]'s published lists. If an item is not here, that does not mean it is allowed.</p>
  </section>

  <section aria-labelledby="banned-h">
    <h2 id="banned-h">What not to bring to [[pshort]] housing</h2>
    <ul class="banned">[[banned]]</ul>
    <p class="note">[[bannednote]]</p>
    <details class="fold"><summary>Things you can leave at home</summary><ul class="plain">[[skip]]</ul></details>
    [[src_list]]
  </section>

  <section aria-labelledby="list-h">
    <h2 id="list-h">What to bring to [[short]]</h2>
    <p class="note">[[listnote]]</p>
    <div class="progress">
      <output id="count" for="list">0 of 0 packed</output>
      <div class="bar" aria-hidden="true"><i id="fill"></i></div>
      <button type="button" id="reset">Clear</button>
    </div>
    <p class="note taphint">Tap a section to open it.</p>
    <div id="list" style="display:flex;flex-direction:column;gap:1.75rem">
[[groups]]
    </div>
    <p class="note"><b>Moving tip.</b> Most trade school students drive in with everything in one vehicle, so pack it to carry in two or three trips. <a href="https://claude.ai/artifact/X5Mioka6CJbfCvmGE2bUcW"><b>See what to pack it with</b></a>.</p>
    [[src_list]]
  </section>

  [[go]]
  <section class="signup" aria-labelledby="signup-h">
    <h2 id="signup-h">Get the printable [[short]] checklist</h2>
    <p>One page for the truck dashboard. On the live site this form adds you to the email list.</p>
    <form id="signup-form" novalidate>
      <input type="email" id="signup-email" placeholder="you@example.com" aria-label="Email address" autocomplete="email">
      <button type="submit" id="signup-btn">Send it</button>
    </form>
    <div role="status" id="signup-status"></div>
  </section>

  <section aria-labelledby="faq-h">
    <h2 id="faq-h">[[short]] housing questions</h2>
    <div>[[faq]]</div>
  </section>

  [[ad]]

  <section aria-labelledby="qa-h">
    <h2 id="qa-h">[[pshort]] housing rules, item by item</h2>
    <p class="note">One direct answer per item, taken from [[pshort]]'s published lists.</p>
    <details class="fold"><summary>Show all [[qan]] answers</summary><div>[[qahtml]]</div></details>
  </section>

  <section class="trust" aria-labelledby="trust-h">
    <h2 id="trust-h">How this page was checked</h2>
    <dl class="trustgrid">
      <div><dt>Last checked</dt><dd>[[checked]]</dd></div>
      <div><dt>Next check</dt><dd>By February 2027</dd></div>
      <div><dt>Editor</dt><dd>Bryan Somers</dd></div>
    </dl>
    <details class="fold"><summary>How we check</summary>
    <p class="note">Every fact here comes from [[short]]'s and [[partner]]'s own pages, which are linked at the bottom. Where they do not say, this page says so. Where their pages disagree, both versions are shown. The editor works for [[partner]]. Prices are checked more often than rules because they change through the year.</p>
    </details>
    [[flag]]
    <button type="button" class="fix" id="fix-btn">Report a correction</button>
  </section>

  <section aria-labelledby="next-h">
    <h2 id="next-h">More trade schools</h2>
    <p class="note">Trade school lists we are building next. On the live site each one links to its own page.</p>
    <ul class="next">[[others]]</ul>
  </section>

</main>

<footer>
  <p>Pack4College is not affiliated with or endorsed by [[name]]. Its founder works for [[partner]]. Prices and rules change, so confirm with [[pshort]] before you apply or buy.</p>
  <p>Sources:</p>
  <ul>[[srcs]]</ul>
</footer>
</div>

<script>
(function () {
  var KEY = "p4c-[[slug]]-packed";
  var boxes = Array.prototype.slice.call(document.querySelectorAll(".items input"));
  var count = document.getElementById("count"), fill = document.getElementById("fill");
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save() { var s = {}; boxes.forEach(function (b) { if (b.checked) s[b.id] = 1; }); try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }
  function burst() {
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var box = document.createElement("div"), cols = ["#f2b705", "#16233b", "#7fb2ff"];
    box.className = "confetti"; box.setAttribute("aria-hidden", "true");
    for (var i = 0; i < 80; i++) {
      var p = document.createElement("i");
      p.style.left = (Math.random() * 100) + "%"; p.style.background = cols[i % 3];
      p.style.animationDelay = (Math.random() * 0.5) + "s"; p.style.transform = "rotate(" + (Math.random() * 360) + "deg)";
      box.appendChild(p);
    }
    document.body.appendChild(box);
    setTimeout(function () { if (box.parentNode) box.parentNode.removeChild(box); }, 3000);
  }
  function render() {
    var n = boxes.filter(function (b) { return b.checked; }).length;
    count.textContent = n + " of " + boxes.length + " packed";
    if (boxes.length && n === boxes.length) count.textContent = "High four! All " + n + " packed";
    fill.style.width = (boxes.length ? (n / boxes.length) * 100 : 0) + "%";
    Array.prototype.forEach.call(document.querySelectorAll(".group"), function (gp) {
      var gb = Array.prototype.slice.call(gp.querySelectorAll("input"));
      gp.querySelector(".gc").textContent = gb.filter(function (b) { return b.checked; }).length + " of " + gb.length;
    });
  }
  var saved = load();
  boxes.forEach(function (b) { if (saved[b.id]) b.checked = true; b.addEventListener("change", function () { save(); render(); if (boxes.every(function (x) { return x.checked || x.closest("li").hidden; })) burst(); }); });
  document.getElementById("reset").addEventListener("click", function () { boxes.forEach(function (b) { b.checked = false; }); save(); render(); });
  document.getElementById("signup-form").addEventListener("submit", function (e) {
    e.preventDefault();
    document.getElementById("signup-status").textContent = "Sample only. Nothing was sent, because signup is not connected yet.";
  });
  Array.prototype.forEach.call(document.querySelectorAll(".shop"), function (b) {
    b.addEventListener("click", function () { b.textContent = "Link not connected yet"; });
  });
  var RULES = [[rules]];
  var SHORT = [[shortjs]], FIRST = [[firstjs]];
  var WORD = { yes: "Yes", no: "No", limits: "Yes, with limits", both: "The list says both" };
  var CLS = { yes: "yes", no: "no", limits: "limits", both: "limits" };
  var cin = document.getElementById("check-input"), cout = document.getElementById("check-out");
  function esc(t) { var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
  function check(q, example) {
    q = (q || "").toLowerCase().trim();
    if (!q) return;
    var hit = null;
    for (var i = 0; i < RULES.length && !hit; i++) {
      for (var j = 0; j < RULES[i][0].length; j++) {
        var k = RULES[i][0][j];
        if (q.indexOf(k) !== -1 || (q.length > 2 && k.indexOf(q) === 0)) { hit = RULES[i]; break; }
      }
    }
    if (hit) {
      cout.innerHTML = '<span class="tag">' + (example ? "Example: " : "") + esc(hit[2]) + '</span><strong class="' + CLS[hit[1]] + '">' + WORD[hit[1]] + '</strong><p>' + esc(hit[3]) + '</p>';
    } else {
      cout.innerHTML = '<span class="tag">' + esc(q) + '</span><strong class="unknown">Not on the list</strong><p>The published list is not complete. Ask the housing office before you buy it.</p>';
    }
  }
  cin.addEventListener("input", function () { if (cin.value.trim()) check(cin.value, false); else check(FIRST, true); });
  Array.prototype.forEach.call(document.querySelectorAll("#check-chips button"), function (b) {
    b.addEventListener("click", function () { cin.value = b.getAttribute("data-q"); check(cin.value, false); });
  });
  document.getElementById("fix-btn").addEventListener("click", function () { this.textContent = "Corrections form is not connected in this sample"; });
  if (window.matchMedia && window.matchMedia("(min-width: 1040px)").matches) {
    Array.prototype.forEach.call(document.querySelectorAll("details.group, details.fold, details.whyd"), function (d) { d.open = true; });
  }
  check(FIRST, true);
  render();
})();
</script>
[[topbtn]]
[[ld]]
'''

UTI = 'https://www.uti.edu/support-services/housing-assistance/mooresville-student-housing'
CHSU = 'https://housingservices.com/uti/mooresville-nc/'
CHSL = 'https://www.housingservices.com/suggested-items/'
s = dict(slug='uti-mooresville', short='UTI Mooresville', name='UTI Mooresville', partner='Collegiate Housing Services', pshort='CHS',
  metadesc='The UTI Mooresville packing list: what a CHS student apartment includes, what to bring, what is not allowed, and what student housing costs each month.',
  lede='Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where UTI Mooresville students live. The campus was formerly NASCAR Technical Institute.',
  facts=[('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services, usually within 10 miles of campus.'),
         ('Bed size', 'Twin', 'Standard twin sheets, not the Twin XL that dorms use.'),
         ('Already there', 'Furniture, heat and A/C', 'Living room, dining room and bedroom furniture, with a utility allowance.'),
         ('You bring', 'Linens, cookware, food', 'Plus clothes and cleaning supplies.'),
         ('Roommates', 'Two to a shared bedroom', 'No apartment has a private bathroom.'),
         ('Tools', 'Mostly provided by UTI', 'Some programs may need a digital multimeter.'),
         ('Next class starts', 'Jan 4, Jan 25, Feb 15', 'The 2027 dates UTI lists, with more through the year.')],
  factnote='Most apartments have a dishwasher and full-size appliances, and the communities typically have laundry on site. CHS does not say whether internet is included, so ask before you sign.',
  chslead="UTI Mooresville sends students who need a place to live to Collegiate Housing Services. If you are moving to Mooresville on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why.",
  why=[('One payment covers it', 'Rent, furniture and basic utilities are in a single monthly payment. There is no power bill to split and no couch to buy.'),
       ('Your lease is yours alone', 'Every student signs an individual lease. If a roommate leaves, you do not owe extra rent.'),
       ('The lease ends when school does', 'CHS can tailor the lease to your graduation date, so you are not stuck paying for months you do not need.'),
       ('It is furnished before you get there', 'Living room, dining room and bedroom furniture, with twin beds. You carry in bags, not a mattress.'),
       ('Roommates are sorted for you', 'CHS coordinates roommates by lifestyle preferences. Friends can apply together by listing each other on their applications.'),
       ('No security deposit with a guarantor', 'CHS does not require one when you have an approved lease guarantor, and its credit review is built for students and military.'),
       ('There is someone to call', 'UTI lists a housing coordinator for Mooresville, and CHS has Resident Assistants in most markets.')],
  versus='The other route is renting your own place. UTI says that option tends to be more expensive and typically requires good credit or a cosigner. It is the better fit if you are bringing family or a pet, and CHS helps with that search too.',
  prices=[('Budget', '$759', 'Not listed'), ('Basic', '$789', '$1,159'), ('Moderate', '$839', '$1,239'), ('Premium', '$859', '$1,279'), ('Premium Plus', '$889', '$1,359')],
  pricenote='Per student, per month, as listed on November 26, 2026. CHS places students by category, not by a specific apartment community, and says categories tend to change each quarter. There is also a $50 application fee, which is not refundable, and a $180 program service fee, which is refundable until 30 days before your scheduled move-in.',
  know=['No apartment has a private bathroom. A private bedroom is the only private space, and those are limited.',
        'Pets are not allowed in shared housing. If you are bringing one, ask CHS about independent housing.',
        'UTI says public transportation in Mooresville is limited. Plan on a car, or ask the school about its carpool list.',
        'Placement goes by when you apply and pay the service fee, so earlier is better.',
        'No smoking or vaping inside any CHS apartment. Some communities ban it outdoors too.',
        'CHS does not say whether internet is included. Ask.'],
  applyurl=CHSU, phone='1-800-866-8346',
  chips=['Air fryer', 'Toaster oven', 'Pets', 'Extension cord', 'Pocket knife'],
  rules=[[['air fryer', 'airfryer'], 'yes', 'Air fryer', 'On the CHS suggested items list.', 'Can you bring an air fryer to CHS housing?'],
         [['toaster oven'], 'both', 'Toaster oven', 'It is on the suggested list and on the do-not-bring list. Ask CHS before you pack one.', 'Can you bring a toaster oven to CHS housing?'],
         [['warmer'], 'yes', 'Candle warmer', 'On the suggested list. Candles themselves are not allowed.', 'Can you use a candle warmer in CHS housing?'],
         [['candle', 'incense'], 'no', 'Candles and incense', 'On the do-not-bring list. A candle warmer is fine.', 'Can you burn candles in CHS housing?'],
         [['pet', 'dog', 'cat', 'animal'], 'no', 'Pets', 'Animals are on the do-not-bring list for shared housing. UTI points students with pets to independent housing.', 'Are pets allowed in CHS housing?'],
         [['extension cord'], 'no', 'Extension cord', 'On the do-not-bring list. A power strip is on the suggested list.', 'Can you use an extension cord in CHS housing?'],
         [['power strip', 'surge'], 'yes', 'Power strip', 'On the suggested items list.', 'Can you bring a power strip to CHS housing?'],
         [['pocket kni', 'swiss army', 'hunting kni', 'knife', 'knives'], 'no', 'Pocket and hunting knives', 'Pocket knives, Swiss Army knives and hunting knives are all on the do-not-bring list.', 'Can you have a pocket knife in CHS housing?'],
         [['gun', 'firearm', 'weapon', 'ammo', 'paintball', 'pellet', 'sword', 'martial'], 'no', 'Weapons', 'Any weapon is on the do-not-bring list, including firearms, ammunition, paintball and pellet guns, swords and martial arts equipment.', 'Are guns or other weapons allowed in CHS housing?'],
         [['george foreman', 'grill'], 'no', 'Grills', 'Charcoal, electric, gas and George Foreman grills are on the do-not-bring list.', 'Can you bring a grill to CHS housing?'],
         [['fry pan', 'frying pan', 'skillet'], 'no', 'Electric fry pan', 'On the do-not-bring list.', 'Can you bring an electric frying pan to CHS housing?'],
         [['heater'], 'no', 'Portable heater', 'On the do-not-bring list. Heat is included with the apartment.', 'Can you bring a space heater to CHS housing?'],
         [['halogen'], 'no', 'Halogen lamp', 'Any lamp with a halogen bulb is on the do-not-bring list.', 'Can you bring a halogen lamp to CHS housing?'],
         [['lamp'], 'limits', 'Desk lamp', 'On the suggested list, as long as it does not use a halogen bulb.', 'Can you bring a desk lamp to CHS housing?'],
         [['coffee', 'keurig'], 'yes', 'Coffee maker', 'On the suggested items list.', 'Can you bring a coffee maker to CHS housing?'],
         [['crock', 'slow cooker'], 'yes', 'Crock-Pot', 'On the suggested items list.', 'Can you bring a Crock-Pot to CHS housing?'],
         [['hot plate', 'coil'], 'no', 'Appliances with an exposed heating coil', 'On the do-not-bring list. Ask CHS about a specific appliance.', 'Can you bring a hot plate to CHS housing?'],
         [['firework', 'compressed gas', 'propane'], 'no', 'Fireworks and compressed gas', 'Both are on the do-not-bring list.', 'Can you keep fireworks or compressed gas in CHS housing?'],
         [['tv', 'television'], 'yes', 'TV', 'On the suggested list. See what your roommates bring first.', 'Can you bring a TV to CHS housing?'],
         [['fan'], 'yes', 'Fan', 'On the suggested items list.', 'Can you bring a fan to CHS housing?'],
         [['vacuum'], 'yes', 'Vacuum', 'On the suggested list. CHS says shared items like this are worth bringing if you want them.', 'Should you bring a vacuum to CHS housing?'],
         [['vape', 'smok', 'cigarette'], 'no', 'Smoking and vaping', 'Not allowed inside any CHS apartment. Some communities ban it outdoors as well.', 'Can you smoke or vape in CHS housing?']],
  banned=['Candles and incense', 'Animals and pets', 'Extension cords', 'Pocket knives and Swiss Army knives', 'Portable heaters',
          'Charcoal, electric, gas and George Foreman grills', 'Electric fry pans', 'Appliances with an exposed heating coil', 'Lamps with halogen bulbs',
          'Fireworks', 'Compressed gas containers', 'Firearms and ammunition', 'Paintball and pellet guns', 'Hunting knives and swords', 'Martial arts equipment'],
  bannednote='Toaster ovens appear on both the suggested list and the do-not-bring list, so ask CHS before you pack one. Smoking and vaping are not allowed inside any apartment.',
  listnote='Taken from the CHS suggested items list. CHS suggests waiting to see what your roommates bring for shared spaces before you buy things like a vacuum or a TV.',
  list=[('Bedroom', [('Standard twin sheets', 'The beds are twin. Twin XL dorm sheets will be too long.', 'Twin sheet set'),
                     ('Pillow and pillowcases', 'On the CHS list.'),
                     ('Blankets and a comforter', 'On the CHS list.'),
                     ('Bed bug mattress cover', 'CHS lists one by name.', 'Zippered twin mattress cover')]),
        ('Bathroom', [('Towels', 'On the CHS list.'),
                      ('Shower liner and a bathroom rug', 'The apartment bathroom is yours and your roommates\' to set up.', 'Shower curtain liner'),
                      ('Plunger and toilet paper', 'Both are on the CHS list.'),
                      ('Toiletries and a hair dryer', 'On the CHS list.'),
                      ('First aid kit and medications', 'On the CHS list.')]),
        ('Kitchen', [('Pots and pans', 'Cookware is not provided.', 'Starter pots and pans set'),
                     ('Dishes and silverware', 'Not provided.', 'Dishes and silverware set for one'),
                     ('Can opener, dish rags and paper towels', 'On the CHS list, along with zip bags.'),
                     ('Coffee maker (optional)', 'On the CHS list.'),
                     ('Crock-Pot or air fryer (optional)', 'Both are on the CHS list.', 'Small slow cooker'),
                     ('Food for the first few days', 'Food is not provided, and you may not have found the grocery store yet.')]),
        ('Cleaning and laundry', [('Laundry basket, detergent and dryer sheets', 'Laundry is typically on site at the community.'),
                                  ('Hangers', 'On the CHS list.'),
                                  ('Broom and dustpan', 'On the CHS list.'),
                                  ('Disinfecting wipes and a waste basket', 'Cleaning supplies are not provided.'),
                                  ('Vacuum (check with roommates)', 'A shared item. One per apartment is enough.')]),
        ('Power, school and shop', [('Power strip', 'Extension cords are not allowed, so this is how you add outlets.', 'Surge-protected power strip'),
                                    ('Desk lamp, no halogen bulb', 'On the CHS list.', 'LED desk lamp'),
                                    ('Fan and a flashlight', 'Both are on the CHS list.'),
                                    ('Computer and school supplies', 'On the CHS list.'),
                                    ('Digital multimeter, if your program needs one', 'UTI provides most tools and equipment. Ask your program before you buy.'),
                                    ('TV (check with roommates)', 'On the CHS list as a shared item.')])],
  skip=[('Furniture.', 'The apartment comes with living room, dining room and bedroom furniture.'),
        ('Twin XL sheets.', 'The beds are standard twin.'),
        ('A pet.', 'Not allowed in shared housing.'),
        ('Candles.', 'Bring a candle warmer if you want one.'),
        ('Extension cords.', 'Bring a power strip.'),
        ('A grill.', 'Charcoal, gas, electric and George Foreman grills are all on the do-not-bring list.'),
        ('A pocket knife.', 'On the do-not-bring list, along with hunting knives.'),
        ('A full tool chest.', 'UTI provides most of the tools and equipment for training.')],
  faq=[('Where do UTI Mooresville students live?', 'UTI works with Collegiate Housing Services. Most students who move alone choose CHS shared housing, which is a furnished apartment shared with other students, typically within 10 miles of campus. Students who want their own place use CHS independent housing.'),
       ('What size sheets do you need?', 'Standard twin. CHS apartments come with twin beds, not the Twin XL beds most college dorms use.'),
       ('How much is housing at UTI Mooresville?', 'On November 26, 2026, CHS listed a shared bedroom at $759 to $889 a month and a private bedroom at $1,159 to $1,359 a month, depending on the category. That covers rent, furniture and a utility allowance. There is also a $50 application fee and a $180 program service fee.'),
       ('Is the apartment furnished?', 'Yes. CHS provides living room, dining room and bedroom furniture, including twin beds. Heat and air conditioning are included. You bring linens, cookware, food, clothes and cleaning supplies.'),
       ('How many roommates will you have?', 'UTI says the typical setup is four students in a two-bedroom apartment. CHS says a two-bedroom holds two to four students and a three-bedroom holds three to six, with two students in each shared bedroom.'),
       ('Do you need your own tools?', 'UTI says it provides access to most of the industry-standard tools and equipment you need for training. Some programs may ask you to buy a digital multimeter.'),
       ('Do you need a car in Mooresville?', 'It helps a lot. UTI says public transportation is limited and that students commonly bike, walk or take a taxi. The school keeps a carpool list organized by where students live.'),
       ('Can you bring a pet?', 'Not to CHS shared housing. UTI suggests independent housing for students relocating with pets, and CHS can help with that search.')],
  trustnote="The CHS suggested items page lists toaster ovens under both what to bring and what not to bring. CHS and UTI also describe apartment occupancy slightly differently, so both versions are shown.",
  sources=[('UTI: Mooresville student housing assistance', UTI),
           ('Collegiate Housing Services: UTI Mooresville housing', CHSU),
           ('Collegiate Housing Services: suggested items to bring', CHSL),
           ('Collegiate Housing Services: FAQ', 'https://www.housingservices.com/faq/'),
           ('UTI: Mooresville campus', 'https://www.uti.edu/locations/north-carolina/mooresville')],
  others=['UTI Avondale', 'UTI Sacramento', 'Tulsa Welding School', 'Northwest Lineman College', 'Escoffier', 'LIFT Academy', 'Skyborne Airline Academy'])

import copy
def swap(x, a, b):
    if isinstance(x, str): return x.replace(a, b)
    if isinstance(x, list): return [swap(v, a, b) for v in x]
    if isinstance(x, tuple): return tuple(swap(v, a, b) for v in x)
    if isinstance(x, dict): return {k: swap(v, a, b) for k, v in x.items()}
    return x
def campus(city, state, slug, uti, chs, prices, pricetext, carknow, carfaq, others, checked='November 27, 2026'):
    d = swap(copy.deepcopy(s), 'Mooresville', city)
    d.update(slug=slug, state=state, applyurl=chs, prices=prices, others=others)
    d['lede'] = 'Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where UTI %s students live.' % city
    d['facts'] = [f for f in d['facts'] if f[0] not in ('Tools', 'Next class starts')]
    d['pricenote'] = d['pricenote'].replace('November 26, 2026', checked)
    d['know'] = [carknow if 'public transportation' in k else k for k in d['know']]
    d['list'] = [(gname, [it for it in items if 'multimeter' not in it[0]]) for gname, items in d['list']]
    d['skip'] = [x for x in d['skip'] if 'tool chest' not in x[0]]
    faq = []
    for q, a in d['faq']:
        if 'tools' in q: continue
        if q.startswith('How much is housing'): a = 'On %s, CHS listed %s. That covers rent, furniture and a utility allowance. There is also a $50 application fee and a $180 program service fee.' % (checked, pricetext)
        if q.startswith('Do you need a car'): a = carfaq
        faq.append((q, a))
    d['faq'] = faq
    d['sources'] = [('UTI: %s student housing assistance' % city, uti), ('Collegiate Housing Services: UTI %s housing' % city, chs)] + [x for x in d['sources'] if 'suggested items' in x[0] or x[0].endswith('FAQ')]
    return d
W = 'https://en.wikipedia.org/wiki/'
WEATHER['uti-houston'] = ('Houston', 'Houston Intercontinental Airport', 63.8, 43.7, 94.5, 51.84, 0.1, W + 'Houston', True)
WEATHER['uti-exton'] = ('Exton', 'West Chester', 39.0, 22.2, 85.4, 46.7, 27.7, W + 'West_Chester,_Pennsylvania', True,
    'Weatherbase averages for West Chester, about 10 miles away, as listed in <a href="%sWest_Chester,_Pennsylvania">Wikipedia\'s climate table</a>. These are not NOAA normals' % W)
ALL = [s,
  campus('Houston', 'Texas', 'uti-houston', 'https://www.uti.edu/support-services/housing-assistance/houston-student-housing', 'https://www.housingservices.com/uti/houston-tx/',
         [('Budget', '$769', 'Not listed'), ('Basic', '$799', 'Not listed'), ('Moderate', '$859', '$1,119'), ('Premium', '$899', '$1,299')],
         'a shared bedroom at $769 to $899 a month and a private bedroom at $1,119 to $1,299 a month, depending on the category',
         'UTI does not say whether you need a car in Houston. Ask the campus about the commute from your apartment before you move.',
         'UTI does not say. Its housing page says there are many ways to get around Houston and links to route information. Ask the campus about the commute from your apartment.',
         ['UTI Mooresville', 'UTI Exton', 'UTI Avondale', 'Tulsa Welding School', 'Northwest Lineman College']),
  campus('Exton', 'Pennsylvania', 'uti-exton', 'https://www.uti.edu/support-services/housing-assistance/exton-student-housing', 'https://www.housingservices.com/uti/exton-pa/',
         [('Budget', '$859', 'Not listed'), ('Basic', '$919', 'Not listed'), ('Moderate', '$999', 'Not listed'), ('Premium', '$1,059', 'Not listed')],
         'a shared bedroom at $859 to $1,059 a month, depending on the category. No private bedroom price was listed',
         'UTI calls public transportation limited at this campus. SEPTA Regional Rail stations are nearby, and the school keeps a carpool list.',
         'It helps. UTI calls public transportation limited at this campus. The school keeps a carpool list, and a shuttle runs between campus and Center City Philadelphia. Ask the campus for the details.',
         ['UTI Mooresville', 'UTI Houston', 'UTI Avondale', 'Tulsa Welding School', 'Northwest Lineman College'])]
s['others'] = ['UTI Houston', 'UTI Exton', 'UTI Avondale', 'Tulsa Welding School', 'Northwest Lineman College']

# UTI Avondale. Facts checked November 27, 2026 against UTI's Avondale housing and campus pages and the CHS Avondale shared housing page.
# The CHS Avondale page lists no Premium Plus price. UTI's own housing page names CHS in its text, but its meta description names Compass Rose.
WEATHER['uti-avondale'] = ('Avondale', 'Avondale', 65, 42, 105, 8.9, None, W + 'Avondale,_AZ', True,
    'Monthly averages from <a href="%sAvondale,_AZ">Wikipedia\'s climate table for Avondale</a>, which names no station. These are not NOAA normals' % W)
av = campus('Avondale', 'Arizona', 'uti-avondale', 'https://www.uti.edu/support-services/housing-assistance/avondale-student-housing', 'https://www.housingservices.com/uti/avondale-az/shared/',
     [('Budget', '$799', '$1,229'), ('Basic', '$849', '$1,349'), ('Moderate', '$899', '$1,429'), ('Premium', '$919', '$1,469'), ('Premium Plus', 'Not listed', 'Not listed')],
     'a shared bedroom at $799 to $919 a month and a private bedroom at $1,229 to $1,469 a month, depending on the category',
     'Valley Metro runs buses here, and UTI sells monthly passes at the campus Accounting Office. Zoom is a city bus that serves Avondale and Goodyear.',
     'Not always. Valley Metro runs bus service, and UTI sells monthly bus passes at the campus Accounting Office. Zoom is an in-city bus that serves Avondale and Goodyear.',
     ['UTI Mooresville', 'UTI Houston', 'UTI Exton', 'Tulsa Welding School', 'Northwest Lineman College'])
av['metadesc'] = 'The UTI Avondale packing list: what a CHS student apartment near Phoenix includes, what to bring for the desert heat, what is not allowed, and what student housing costs each month.'
av['lede'] = 'Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, where UTI Avondale students live, and how to pack for a desert where summer highs sit above 100 degrees for three months straight.'
av['facts'] = [('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services, typically within 10 miles of campus.'),
         ('Bed size', 'Twin', 'Standard twin sheets, not the Twin XL that dorms use.'),
         ('Already there', 'Furniture, heat and A/C', 'Living room, dining room and bedroom furniture, with a utility allowance.'),
         ('You bring', 'Linens, cookware, food', 'Plus clothes and cleaning supplies.'),
         ('Roommates', 'Two to a shared bedroom', 'No apartment has a private bathroom.'),
         ('Programs', 'Auto, diesel, aviation, HVAC, welding', 'All five are taught at the Avondale campus.'),
         ('Tools', 'Mostly provided by UTI', 'Some programs may need a digital multimeter.'),
         ('Next class starts', 'Jan 4, Jan 25, Feb 15', 'The 2027 dates UTI lists for Avondale.')]
av['factnote'] = 'CHS says most apartments have a dishwasher and full-size appliances, and the communities typically have on-site laundry, and often a pool or a gym. CHS does not say whether internet is included, so ask before you sign.'
av['chslead'] = "UTI Avondale's Student Services team works with Collegiate Housing Services to house students. If you are moving to the Phoenix area on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why."
av['why'] = [('One payment covers it', 'Rent, furniture, basic utilities and roommate matching are all in one monthly payment. Where the A/C runs half the year, not splitting a power bill matters.'),
       ('Your lease is yours alone', 'Every student signs an individual lease, so your price is locked in and a roommate moving out does not change it.'),
       ('It is furnished before you get there', 'Living room, dining room and bedroom furniture, with twin beds. You carry in bags, not a mattress.'),
       ('Roommates are matched for you', 'Matching is part of the program. Some arrangements offer private bedrooms or a 21-and-older option.'),
       ('No security deposit with a guarantor', 'CHS does not require one when you have an approved lease guarantor.'),
       ('Pools are common', 'CHS says its communities typically have on-site laundry, clubhouses, pools or gyms. In Avondale, a pool earns its keep.'),
       ('There is someone to call', 'UTI lists CHS as the housing contact for Avondale, at the number below.')]
av['versus'] = 'The other route is independent housing: an apartment of your own or a rented room. UTI says it tends to be more expensive. It is the better fit if you are bringing family or a pet, and CHS helps with that search too.'
av['pricenote'] = 'Per student, per month, as listed on November 27, 2026. CHS places students by price category, not by a specific apartment community, and you pick your top three categories on the application. There is also a $50 application fee, which is not refundable, and a $180 program service fee, which is refundable up to 30 days before your scheduled move-in.'
av['know'] = [k.replace('Pets are not allowed in shared housing.', 'Pets are on the CHS do-not-bring list.') for k in av['know']]
for r in av['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the do-not-bring list for shared housing. Ask CHS about independent housing.'
    if r[2] == 'Vacuum': r[3] = 'On the suggested list. One per apartment is enough, so check with your roommates.'
av['chips'] = ['Air fryer', 'Toaster oven', 'Pets', 'Extension cord', 'Grill']
av['listnote'] = 'Built from the CHS suggested items list, plus a section for the desert sun. For shared things like a vacuum or a TV, see what your roommates bring before you buy.'
sun = ('Desert sun', [('Big insulated water bottle', 'Summer highs average over 100 degrees. Ice water that stays cold through a shop day is worth it.', '40 oz insulated bottle'),
                      ('Sunscreen and sunglasses', 'Avondale gets about 9 inches of rain a year, so expect sun most days.'),
                      ('A hat with a brim', 'For the walk from the parking lot or the bus stop.'),
                      ('Windshield sunshade', 'If you drive, a car parked in July gets too hot to touch.', 'Foldable windshield sunshade'),
                      ('Light, breathable clothes and one hoodie', 'Mornings from December to February average in the low 40s.')])
lst = []
for gname, items in av['list']:
    if gname.startswith('Power'):
        items = items[:4] + [('Digital multimeter, if your program needs one', 'UTI provides most tools and equipment. Ask your program before you buy.')] + items[4:]
    if gname == 'Kitchen':
        items = [('Crock-Pot or air fryer (optional)', 'Both are on the CHS list. Neither heats up the kitchen like an oven in August.', 'Small air fryer') if it[0].startswith('Crock') else it for it in items]
    lst.append((gname, items))
    if gname == 'Bedroom': lst.append(sun)
av['list'] = lst
av['skip'] = [x for x in av['skip'] if 'pocket knife' not in x[0]] + [('A space heater.', 'On the do-not-bring list, and heat comes with the apartment.'), ('A full tool chest.', 'UTI provides most of the tools and equipment for training.')]
av['skip'] = [('A pet.', 'On the do-not-bring list for shared housing.') if x[0] == 'A pet.' else x for x in av['skip']]
faq = []
for q, a in av['faq']:
    if q.startswith('Where do'): a = 'UTI Avondale works with Collegiate Housing Services. Students moving alone usually choose CHS shared housing, a furnished apartment shared with other students, typically within 10 miles of campus. Students who want their own place can use CHS independent housing.'
    if q.startswith('Is the apartment'): a = 'Yes. CHS provides living room, dining room and bedroom furniture, including twin beds. Heat and air conditioning are included in a utility allowance. You bring linens, cookware, food, clothes and cleaning supplies.'
    if q.startswith('How many roommates'): a = 'UTI says the typical setup is four students in a two-bedroom, two-bathroom apartment. CHS says a two-bedroom is typically shared by three or four students and larger apartments by four to six, with two students in each shared bedroom.'
    if q.startswith('Do you need a car'): q = 'Do you need a car in Avondale?'
    if q.startswith('Can you bring a pet'): a = 'Not to CHS shared housing, where animals are on the do-not-bring list. Ask CHS about independent housing if you are bringing a pet.'
    faq.append((q, a))
    if q.startswith('How many roommates'):
        faq.append(('How hot does it get in Avondale?', 'Very. Average highs are 103 to 105 degrees in June, July and August, and they stay at or above 100 all summer. Winters are mild, with highs in the mid 60s and lows in the low 40s.'))
        faq.append(('Do you need your own tools?', 'UTI says it provides access to most of the industry-standard tools and equipment you need for training. Some programs may ask you to buy a digital multimeter.'))
av['faq'] = faq
av['sources'] = av['sources'] + [('UTI: Avondale campus', 'https://www.uti.edu/locations/arizona/avondale')]
ALL.append(av)
# Tulsa Welding School, Atlanta Metro campus (Decatur, GA). Facts checked November 27, 2026 against TWS's housing and Atlanta campus pages and the CHS TWS Atlanta page.
# TWS's Atlanta campus page still names EDUrent; its housing page and CHS name CHS. Bryan (CHS) confirmed on November 27, 2026 that CHS now runs it.
TWSH = 'https://www.tws.edu/student-resources/student-housing-assistance/'
TWSC = 'https://www.tws.edu/campus/atlanta/'
CHST = 'https://www.housingservices.com/tws/tws-atl/'
WEATHER['tws-atlanta'] = ('Decatur', 'Atlanta Hartsfield-Jackson Airport', 54.0, 35.6, 90.1, 50.43, 2.2, W + 'Atlanta', True,
    'Normals for Atlanta Hartsfield-Jackson Airport, the nearest major station to Decatur, from <a href="%sAtlanta">Wikipedia\'s climate table</a>' % W)
tw = campus('Atlanta', 'Georgia', 'tws-atlanta', TWSH, CHST,
     [('Basic', '$729', '$1,109'), ('Moderate', '$989', '$1,329'), ('Premium', '$1,109', '$1,469'), ('Premium Plus', 'Not listed', 'Not listed')],
     'a shared bedroom at $729 to $1,109 a month and a private bedroom at $1,109 to $1,469 a month, depending on the category',
     'CHS says its locations are close to campus, shopping and public transit. The campus sits off I-285 near I-20. Neither TWS nor CHS says anything about parking, so ask before you move.',
     'Neither TWS nor CHS says. CHS says its locations are close to campus, shopping and public transit, and TWS says apartments are typically within 10 miles of campus, which sits off I-285 near I-20. Ask about the commute from your apartment before you sign.',
     ['UTI Mooresville', 'UTI Houston', 'UTI Exton', 'UTI Avondale', 'Northwest Lineman College'])
tw = swap(tw, 'UTI Atlanta', 'TWS Atlanta')
tw.update(short='TWS Atlanta', name='Tulsa Welding School Atlanta')
tw['metadesc'] = 'The Tulsa Welding School Atlanta packing list: what a CHS student apartment near the Decatur campus includes, what to bring, what is not allowed, and what student housing costs each month.'
tw['lede'] = 'Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where students at the Tulsa Welding School Atlanta Metro campus in Decatur live.'
tw['facts'] = [('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services, typically within 10 miles of campus.'),
         ('Bed size', 'Twin', 'Standard twin sheets, not the Twin XL that dorms use.'),
         ('Already there', 'Furniture, heat and A/C', 'Living room, dining room and bedroom furniture, with a utility allowance.'),
         ('You bring', 'Linens, cookware, food', 'Plus clothes and cleaning supplies.'),
         ('Roommates', 'Two to a shared bedroom', 'No apartment has a private bathroom.'),
         ('Programs', 'Welding, refrigeration, electrical', 'TWS lists each as a 7 month program at this campus.')]
tw['factnote'] = 'CHS does not say whether internet is included, so ask before you sign.'
tw['chslead'] = "Tulsa Welding School's Atlanta Metro campus partners with Collegiate Housing Services to house students. If you are moving to Decatur on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why."
tw['why'] = [('One payment covers it', 'TWS says the payment covers rent, furniture, basic utilities and roommate coordination. There is no power bill to split and no couch to buy.'),
       ('Your lease is yours alone', 'Every student signs an individual lease, so your housing cost is not affected by your roommates.'),
       ('The lease fits your program', 'CHS says the lease complements your training term and allows transfers.'),
       ('It is furnished before you get there', 'Living room, dining room and bedroom furniture, with twin beds. You carry in bags, not a mattress.'),
       ('Roommates are matched for you', 'CHS coordinates roommates by lifestyle preferences.'),
       ('No security deposit with a guarantor', 'CHS does not require one when you have an approved lease guarantor.'),
       ('There is someone to call', 'CHS has Resident Assistants in most markets, and the number below reaches CHS.')]
tw['versus'] = 'The other route is finding an apartment of your own near Decatur. That is the better fit if you are bringing family or a pet.'
tw['pricenote'] = 'Per student, per month, as listed on November 27, 2026. CHS places students by price category, not by a specific apartment community, and you pick your top three categories on the application. CHS lists no Premium Plus price for Atlanta. There is also a $50 application fee, which is not refundable, and a $200 program service fee, which is refundable up to 30 days before your scheduled move-in.'
tw['know'] = ['No apartment has a private bathroom. A private bedroom is the only private space, and those are limited.',
        'Pets are on the CHS do-not-bring list for shared housing. If you are bringing one, plan on independent housing.',
        'Neither TWS nor CHS says anything about parking. CHS says its locations are close to public transit.',
        'Placement priority goes by the date you apply and pay the program service fee, so earlier is better.',
        'No smoking or vaping inside any CHS apartment.',
        'CHS does not say whether internet is included. Ask.']
for r in tw['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list for shared housing.'
tw['skip'] = [('A pet.', 'On the CHS do-not-bring list for shared housing.') if x[0] == 'A pet.' else x for x in tw['skip']]
faq = []
for q, a in tw['faq']:
    if q.startswith('Where do'): q, a = 'Where do TWS Atlanta students live?', 'Tulsa Welding School works with Collegiate Housing Services. Students who move on their own can choose CHS shared housing, a furnished apartment shared with other students, typically within 10 miles of the Decatur campus.'
    if q.startswith('How much is housing'): a = 'On November 27, 2026, CHS listed %s. That covers rent, furniture and a utility allowance. There is also a $50 application fee and a $200 program service fee.' % 'a shared bedroom at $729 to $1,109 a month and a private bedroom at $1,109 to $1,469 a month, depending on the category'
    if q.startswith('How many roommates'): a = 'TWS says most apartments house four students in a two-bedroom, two-bathroom layout. CHS says a two-bedroom holds two to four students and a three-bedroom holds three to six, and another part of the same CHS page says three to four and four to six.'
    if q.startswith('Can you bring a pet'): a = 'Not to CHS shared housing, where animals are on the do-not-bring list. Plan on independent housing if you are bringing a pet.'
    faq.append((q, a))
tw['faq'] = faq
tw['trustnote'] = "TWS's Atlanta campus page still names EDUrent as its housing partner. TWS's student housing page and CHS both name CHS, and the editor, who works for CHS, confirms CHS recently took over the Atlanta program. The CHS suggested items page lists toaster ovens under both what to bring and what not to bring."
tw['sources'] = [('Tulsa Welding School: student housing assistance', TWSH), ('Collegiate Housing Services: Tulsa Welding School Atlanta housing', CHST),
                 ('Collegiate Housing Services: suggested items to bring', CHSL), ('Collegiate Housing Services: FAQ', 'https://www.housingservices.com/faq/'),
                 ('Tulsa Welding School: Atlanta Metro campus', TWSC)]
ALL.append(tw)
# Florida CHS campuses. Facts checked November 27, 2026 against UTI's and TWS's own housing and campus pages and the CHS pages for each campus.
FLO = ['UTI Mooresville', 'UTI Houston', 'UTI Exton', 'UTI Avondale', 'Tulsa Welding School']
WEATHER['uti-orlando'] = ('Orlando', 'Orlando International Airport', 71.8, 49.5, 92.0, 51.45, None, W + 'Orlando,_Florida', True,
    'Normals for Orlando International Airport from <a href="%sOrlando,_Florida">Wikipedia\'s climate table</a>' % W)
uo = campus('Orlando', 'Florida', 'uti-orlando', 'https://www.uti.edu/support-services/housing-assistance/orlando-student-housing', 'https://www.housingservices.com/uti/orlando-fl/',
     [('Budget', '$809', 'Not listed'), ('Basic', '$849', 'Not listed'), ('Moderate', '$899', '$1,319'), ('Premium', '$989', '$1,359'), ('Premium Plus', '$1,079', 'Not listed')],
     'a shared bedroom at $809 to $1,079 a month, depending on the category. Private bedrooms were listed only in two categories, at $1,319 and $1,359 a month',
     'Orlando has the Lynx bus system and the SunRail train, and UTI keeps a carpool list of students willing to share rides.',
     'Not always. UTI points to the Lynx bus system and the SunRail train, and the school keeps a carpool list of students willing to share rides. Ask about the commute from your apartment before you sign.',
     ['UTI Miramar', 'TWS Jacksonville'] + FLO, checked='November 27, 2026')
uo['facts'] += [('Programs', 'Auto, diesel, HVACR, motorcycle, marine', 'All listed for the Orlando campus.'),
                ('Next class starts', 'Jan 4, Jan 25, Feb 15', 'The 2027 dates UTI lists for Orlando.')]
uo['trustnote'] += ' CHS also has a separate page for UTI MSAT Orlando with the same prices. One block on that page lists a $25 application fee instead of $50, so confirm the fee when you apply.'
uo['sources'] = uo['sources'] + [('UTI: Orlando campus', 'https://www.uti.edu/locations/florida/orlando-uti'), ('Collegiate Housing Services: UTI MSAT Orlando housing', 'https://www.housingservices.com/uti/msat-orlando-fl/')]
ALL.append(uo)

WEATHER['uti-miramar'] = ('Miramar', 'Fort Lauderdale-Hollywood International Airport', 75.6, 60.9, 90.0, 60.95, None, W + 'Fort_Lauderdale,_Florida', True,
    'Normals for Fort Lauderdale-Hollywood International Airport, the nearest major station to Miramar, from <a href="%sFort_Lauderdale,_Florida">Wikipedia\'s climate table</a>' % W)
um = campus('Miramar', 'Florida', 'uti-miramar', 'https://www.uti.edu/support-services/housing-assistance/miramar-student-housing', 'https://www.housingservices.com/uti/miramar-fl/',
     [('Budget', 'Not listed', 'Not listed'), ('Basic', '$1,149', 'Not listed'), ('Moderate', '$1,199', 'Not listed'), ('Premium', '$1,289', 'Not listed'), ('Premium Plus', 'Not listed', 'Not listed')],
     'a shared bedroom at $1,149 to $1,289 a month, depending on the category. No private bedroom price was listed',
     'The city of Miramar runs a free community shuttle with four routes, weekdays from 7 a.m. to 4:30 p.m. UTI lists nearby neighborhoods 4 to 9 miles from campus.',
     'It helps. The city of Miramar runs a free community shuttle with four routes on weekdays, and UTI lists nearby neighborhoods 4 to 9 miles from campus. UTI does not mention a carpool list here. Ask about the commute from your apartment before you sign.',
     ['UTI Orlando', 'TWS Jacksonville'] + FLO, checked='November 27, 2026')
um['facts'] += [('Programs', 'Auto, diesel, HVACR, welding, aviation', 'All listed for the Miramar campus.'),
                ('Next class starts', 'Jan 4, Jan 25, Feb 15', 'The 2027 dates UTI lists for Miramar. It does not say which programs start when.')]
um['sources'] = um['sources'] + [('UTI: Miramar campus', 'https://www.uti.edu/locations/florida/miramar')]
ALL.append(um)

TWSJ = 'https://www.tws.edu/campus/jacksonville/'
CHSJ = 'https://www.housingservices.com/tws/tws-jax/'
WEATHER['tws-jacksonville'] = ('Jacksonville', 'Jacksonville International Airport', 65.5, 42.4, 91.9, 53.40, None, W + 'Jacksonville,_Florida', True,
    'Normals for Jacksonville International Airport from <a href="%sJacksonville,_Florida">Wikipedia\'s climate table</a>' % W)
tj = copy.deepcopy(tw)
tj = swap(tj, 'TWS Atlanta', 'TWS Jacksonville')
tj = swap(tj, 'Tulsa Welding School Atlanta', 'Tulsa Welding School Jacksonville')
tj = swap(tj, 'Atlanta Metro campus', 'Jacksonville campus')
tj = swap(tj, 'near Decatur', 'in Jacksonville')
tj = swap(tj, 'to Decatur', 'to Jacksonville')
tj = swap(tj, 'Decatur', 'Jacksonville')
tj = swap(tj, 'Atlanta', 'Jacksonville')
tj.update(slug='tws-jacksonville', state='Florida', applyurl=CHSJ, short='TWS Jacksonville', name='Tulsa Welding School Jacksonville',
          others=['UTI Orlando', 'UTI Miramar', 'TWS Atlanta'] + FLO[:4])
tj['prices'] = [('Basic', '$669', '$1,099'), ('Moderate', '$749', '$1,299'), ('Premium', '$839', '$1,479'), ('Premium Plus', 'Not listed', 'Not listed')]
JP = 'a shared bedroom at $669 to $839 a month and a private bedroom at $1,099 to $1,479 a month, depending on the category'
tj['pricenote'] = tj['pricenote'].replace('Atlanta', 'Jacksonville').replace('Jacksonville', 'Jacksonville')
tj['lede'] = 'Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where students at the Tulsa Welding School Jacksonville campus live.'
tj['facts'] = [f if f[0] != 'Programs' else ('Programs', 'Welding, HVAC/R, electrical', 'Next starts listed: Dec 1, 2026 and Jan 11, 2027.') for f in tj['facts']]
tj['know'] = [k if 'parking' not in k else 'Neither TWS nor CHS says anything about parking or public transit for Jacksonville. The campus is on Southside Boulevard just north of the Arlington Expressway.' for k in tj['know']]
faq = []
for q, a in tj['faq']:
    if q.startswith('How much is housing'): a = 'On November 27, 2026, CHS listed %s. That covers rent, furniture and a utility allowance. There is also a $50 application fee and a $200 program service fee.' % JP
    if q.startswith('Do you need a car'): a = 'Neither TWS nor CHS says. TWS says apartments are typically within 10 miles of campus, which sits on Southside Boulevard just north of the Arlington Expressway. Ask about the commute from your apartment before you sign.'
    faq.append((q, a))
tj['faq'] = faq
tj['trustnote'] = "TWS's Jacksonville campus page names EDUrent as its housing partner. TWS's student housing page and CHS's Jacksonville page both name CHS, which is the housing shown here. Ask TWS which applies before you sign. The CHS suggested items page lists toaster ovens under both what to bring and what not to bring."
tj['sources'] = [('Tulsa Welding School: student housing assistance', TWSH), ('Collegiate Housing Services: Tulsa Welding School Jacksonville housing', CHSJ),
                 ('Collegiate Housing Services: suggested items to bring', CHSL), ('Collegiate Housing Services: FAQ', 'https://www.housingservices.com/faq/'),
                 ('Tulsa Welding School: Jacksonville campus', TWSJ)]
for x in (uo, um, tj): x['checked'] = 'November 27, 2026'
ALL.append(tj)

# Oklahoma CHS campus. Facts checked November 27, 2026 against TWS's housing and Tulsa campus pages and CHS's Tulsa page.
TWST = 'https://www.tws.edu/campus/tulsa/'
CHSU = 'https://www.housingservices.com/tws/tws-tul/'
WEATHER['tws-tulsa'] = ('Tulsa', 'Tulsa International Airport', 48.9, 28.0, 93.6, 40.96, 8.7, W + 'Tulsa,_Oklahoma', True,
    'Normals for Tulsa International Airport from <a href="%sTulsa,_Oklahoma">Wikipedia\'s climate table</a>' % W)
tt = copy.deepcopy(tw)
tt = swap(tt, 'TWS Atlanta', 'TWS Tulsa')
tt = swap(tt, 'Tulsa Welding School Atlanta Metro campus in Decatur', 'Tulsa Welding School Tulsa campus')
tt = swap(tt, 'Tulsa Welding School Atlanta', 'Tulsa Welding School Tulsa campus')
tt = swap(tt, 'Atlanta Metro campus', 'Tulsa campus')
tt = swap(tt, 'near Decatur', 'in Tulsa')
tt = swap(tt, 'to Decatur', 'to Tulsa')
tt = swap(tt, 'Decatur', 'Tulsa')
tt = swap(tt, 'Atlanta', 'Tulsa')
tt.update(slug='tws-tulsa', state='Oklahoma', applyurl=CHSU, short='TWS Tulsa', name='Tulsa Welding School Tulsa campus',
          others=['TWS Atlanta', 'TWS Jacksonville', 'UTI Houston', 'UTI Avondale', 'UTI Orlando', 'UTI Mooresville'])
tt['metadesc'] = 'The Tulsa Welding School Tulsa campus packing list: what a CHS student apartment near campus includes, what to bring, what is not allowed, and what student housing costs each month.'
tt['lede'] = 'Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where students at the Tulsa Welding School Tulsa campus live.'
tt['prices'] = [('Basic', '$599', '$1,109'), ('Moderate', '$659', '$1,329'), ('Premium', '$799', '$1,469'), ('Premium Plus', 'Not listed', 'Not listed')]
TP = 'a shared bedroom at $599 to $799 a month and a private bedroom at $1,109 to $1,469 a month, depending on the category'
tt['pricenote'] = tw['pricenote'].replace('Atlanta', 'Tulsa')
tt['facts'] = [f if f[0] != 'Programs' else ('Programs', 'Welding, refrigeration, electrical', 'Plus electro-mechanical. Next starts listed: Dec 1, 2026 and Jan 11, 2027.') for f in tt['facts']]
tt['know'] = [k if 'parking' not in k else 'Neither TWS nor CHS says anything about parking or public transit for Tulsa. The campus is at 2545 East 11th Street, on old Route 66.' for k in tt['know']]
faq = []
for q, a in tt['faq']:
    if q.startswith('How much is housing'): a = 'On November 27, 2026, CHS listed %s. That covers rent, furniture and a utility allowance. There is also a $50 application fee and a $200 program service fee.' % TP
    if q.startswith('Do you need a car'): a = 'Neither TWS nor CHS says. TWS says apartments are typically within 10 miles of campus, which sits at 2545 East 11th Street in Tulsa. Ask about the commute from your apartment before you sign.'
    faq.append((q, a))
tt['faq'] = faq
tt['trustnote'] = "TWS's Tulsa campus page names EDUrent as its housing partner. TWS's student housing page and CHS's Tulsa page both name CHS, which is the housing shown here. Ask TWS which applies before you sign. CHS's Tulsa page says both that you can pick up to five price categories and that you must pick your top three. The CHS suggested items page lists toaster ovens under both what to bring and what not to bring."
tt['sources'] = [('Tulsa Welding School: student housing assistance', TWSH), ('Collegiate Housing Services: Tulsa Welding School Tulsa housing', CHSU),
                 ('Collegiate Housing Services: suggested items to bring', CHSL), ('Collegiate Housing Services: FAQ', 'https://www.housingservices.com/faq/'),
                 ('Tulsa Welding School: Tulsa campus', TWST)]
tt['checked'] = 'November 27, 2026'
ALL.append(tt)
TXO = ['UTI Houston', 'TWS Tulsa', 'UTI Avondale', 'UTI Orlando', 'UTI Mooresville']
WEATHER['uti-dallas'] = ('Irving', 'Dallas Love Field', 57.7, 37.9, 96.9, 39.33, 1.7, W + 'Dallas', True,
    'Normals for Dallas Love Field, about 10 miles from campus, from <a href="%sDallas">Wikipedia\'s climate table</a>' % W)
ud = campus('Irving', 'Texas', 'uti-dallas', 'https://www.uti.edu/support-services/housing-assistance/dallas-student-housing', 'https://www.housingservices.com/uti/dallas-tx/',
     [('Budget', '$799', 'Not listed'), ('Basic', '$879', '$1,309'), ('Moderate', 'Not listed', '$1,339'), ('Premium', '$959', '$1,489'), ('Premium Plus', 'Not listed', 'Not listed')],
     'a shared bedroom at $799 to $959 a month and a private bedroom at $1,309 to $1,489 a month, depending on the category',
     'Dallas Area Rapid Transit (DART) runs buses and rail across much of Dallas County, and UTI Student Services has applications for a discounted student bus pass.',
     'It helps, but DART buses and rail cover much of Dallas County, and UTI Student Services has applications for a discounted student bus pass. Ask about the commute from your apartment before you sign.',
     ['UTI San Antonio'] + TXO, checked='November 28, 2026')
ud = swap(ud, 'UTI Irving', 'UTI Dallas')
ud['facts'] += [('Programs', 'Auto, diesel, HVAC, welding, aviation and more', 'Also electrical, industrial maintenance, robotics and wind turbine.'),
                ('Next class starts', 'Jan 4, Jan 25, Feb 15', 'The 2027 dates UTI lists for this campus. It does not say which programs start when.')]
ud['trustnote'] += ' CHS does not label its Dallas prices as monthly; its FAQ talks about monthly housing costs, so confirm the billing period when you apply. The campus is in Irving, and UTI calls it Dallas/Fort Worth.'
ud['sources'] = ud['sources'] + [('UTI: Dallas/Fort Worth campus', 'https://www.uti.edu/locations/texas/dallas-fort-worth/uti-dallas-fort-worth-campus')]
ALL.append(ud)

WEATHER['uti-san-antonio'] = ('San Antonio', 'San Antonio International Airport', 63.3, 41.0, 94.9, 32.38, 0.2, W + 'San_Antonio', True,
    'Normals for San Antonio International Airport from <a href="%sSan_Antonio">Wikipedia\'s climate table</a>' % W)
us = campus('San Antonio', 'Texas', 'uti-san-antonio', 'https://www.uti.edu/support-services/housing-assistance/san-antonio-student-housing', 'https://www.housingservices.com/uti/san-antonio/',
     [('Budget', '$649', 'Not listed'), ('Basic', 'Not listed', '$1,049'), ('Moderate', 'Not listed', 'Not listed'), ('Premium', '$919', '$1,169'), ('Premium Plus', 'Not listed', 'Not listed')],
     'a shared bedroom at $649 to $919 a month and a private bedroom at $1,049 to $1,169 a month, depending on the category',
     'UTI does not say whether you need a car in San Antonio. Ask the campus about the commute from your apartment before you move.',
     'UTI does not say. Neither its housing page nor CHS mentions transit or parking for San Antonio. Ask the campus about the commute from your apartment before you sign.',
     ['UTI Dallas'] + TXO, checked='November 28, 2026')
us['facts'] += [('Programs', 'HVAC, welding, aviation, electrical and more', 'Also industrial maintenance, robotics and wind turbine. No auto or diesel listed.'),
                ('Next class starts', 'Jan 4, Jan 25, Feb 15', 'The 2027 dates UTI lists for this campus. It does not say which programs start when.')]
us['trustnote'] += ' CHS does not label its San Antonio prices as monthly; UTI describes one monthly payment, so confirm the billing period when you apply.'
us['sources'] = us['sources'] + [('UTI: San Antonio campus', 'https://www.uti.edu/locations/texas/san-antonio')]
ALL.append(us)
def twscampus(slug, city, campusname, campusurl, chsurl, prices, ptext, prog, know, carfaq, extra_trust, others):
    d = copy.deepcopy(tw)
    short = 'TWS ' + city
    d = swap(d, 'TWS Atlanta', short)
    d = swap(d, 'Tulsa Welding School Atlanta Metro campus in Decatur', 'Tulsa Welding School ' + campusname)
    d = swap(d, 'Tulsa Welding School Atlanta', 'Tulsa Welding School ' + campusname)
    d = swap(d, 'Atlanta Metro campus', campusname)
    d = swap(d, 'near Decatur', 'in ' + city)
    d = swap(d, 'to Decatur', 'to ' + city)
    d = swap(d, 'Decatur', city)
    d = swap(d, 'Atlanta', city)
    d.update(slug=slug, state='Texas', applyurl=chsurl, short=short, name='Tulsa Welding School ' + campusname, others=others)
    d['metadesc'] = 'The Tulsa Welding School %s packing list: what a CHS student apartment near campus includes, what to bring, what is not allowed, and what student housing costs each month.' % campusname
    d['lede'] = 'Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where students at the Tulsa Welding School %s live.' % campusname
    d['prices'] = prices
    d['pricenote'] = tw['pricenote'].replace('Atlanta', city).replace('November 27, 2026', 'November 28, 2026')
    d['facts'] = [f if f[0] != 'Programs' else ('Programs', prog[0], prog[1]) for f in d['facts']]
    d['know'] = [k if 'parking' not in k else know for k in d['know']]
    faq = []
    for q, a in d['faq']:
        if q.startswith('How much is housing'): a = 'On November 28, 2026, CHS listed %s. That covers rent, furniture and a utility allowance. There is also a $50 application fee and a $200 program service fee.' % ptext
        if q.startswith('Do you need a car'): a = carfaq
        faq.append((q, a))
    d['faq'] = faq
    d['trustnote'] = ("TWS's %s campus page names EDUrent as its housing partner. TWS's student housing page and CHS's %s page both name CHS, which is the housing shown here. Ask TWS which applies before you sign. " % (city, city)) + extra_trust + " The CHS suggested items page lists toaster ovens under both what to bring and what not to bring."
    d['sources'] = [('Tulsa Welding School: student housing assistance', TWSH), ('Collegiate Housing Services: Tulsa Welding School %s housing' % city, chsurl),
                    ('Collegiate Housing Services: suggested items to bring', CHSL), ('Collegiate Housing Services: FAQ', 'https://www.housingservices.com/faq/'),
                    ('Tulsa Welding School: %s campus' % city, campusurl)]
    d['checked'] = 'November 28, 2026'
    return d

WEATHER['tws-houston'] = ('Houston', 'Houston Intercontinental Airport', 63.8, 43.7, 94.5, 51.84, 0.1, W + 'Houston', True,
    'Normals for Houston Intercontinental Airport, a few miles from campus, from <a href="%sHouston">Wikipedia\'s climate table</a>' % W)
HP = 'a shared bedroom at $639 to $739 a month and a private bedroom at $1,069 to $1,299 a month, depending on the category'
th = twscampus('tws-houston', 'Houston', 'Houston campus', 'https://www.tws.edu/campus/houston/', 'https://www.housingservices.com/tws/tws-hou/',
     [('Basic', '$639', '$1,069'), ('Moderate', '$679', '$1,199'), ('Premium', '$739', '$1,299'), ('Premium Plus', 'Not listed', 'Not listed')], HP,
     ('Welding, pipefitting, refrigeration, electrical', 'Plus welding inspection and electro-mechanical. Next starts listed: Jan 11 and Feb 15, 2027.'),
     'Neither TWS nor CHS says anything about parking or public transit for Houston. The campus is at 243A Greens Road, just east of I-45 and north of Beltway 8.',
     'Neither TWS nor CHS says. TWS says apartments are typically within 10 miles of campus, which sits at 243A Greens Road in Houston. Ask about the commute from your apartment before you sign.',
     "CHS's Houston page names one apartment community, The Preakness, without saying which price category it falls in.",
     ['TWS Dallas', 'UTI Houston', 'UTI Dallas', 'UTI San Antonio', 'TWS Tulsa', 'TWS Atlanta'])
ALL.append(th)

WEATHER['tws-dallas'] = ('Irving', 'Dallas Love Field', 57.7, 37.9, 96.9, 39.33, 1.7, W + 'Dallas', True,
    'Normals for Dallas Love Field, the nearest major station to Irving, from <a href="%sDallas">Wikipedia\'s climate table</a>' % W)
DP = 'a shared bedroom at $769 to $1,089 a month and a private bedroom at $1,289 to $1,639 a month, depending on the category'
tdl = twscampus('tws-dallas', 'Irving', 'Dallas Metro campus', 'https://www.tws.edu/campus/dallas/', 'https://www.housingservices.com/tws/tws-dal/',
     [('Basic', '$769', '$1,289'), ('Moderate', '$919', '$1,529'), ('Premium', '$1,089', '$1,639'), ('Premium Plus', 'Not listed', 'Not listed')], DP,
     ('Welding, refrigeration, electrical', 'Plus welding inspection. Next welding starts listed: Dec 4, 2026 and Jan 11, 2027.'),
     'Neither TWS nor CHS says anything about parking or public transit for this campus. It is at 700 East Airport Freeway in Irving, off TX-183 near Loop 12.',
     'Neither TWS nor CHS says. TWS says apartments are typically within 10 miles of campus, which sits at 700 East Airport Freeway in Irving. Ask about the commute from your apartment before you sign.',
     "CHS's page for this campus names no apartment communities yet and shows a coming soon image.",
     ['TWS Houston', 'UTI Dallas', 'UTI Houston', 'UTI San Antonio', 'TWS Tulsa', 'TWS Atlanta'])
tdl = swap(tdl, 'TWS Irving', 'TWS Dallas')
tdl['short'] = 'TWS Dallas'
ALL.append(tdl)
# Escoffier Austin. Facts checked November 28, 2026 against Escoffier's housing, Austin campus and program pages and CHS's Austin page.
ESCH = 'https://www.escoffier.edu/admissions-aid/student-housing/'
ESCC = 'https://www.escoffier.edu/about/campuses/austin/'
ESCU = 'https://www.housingservices.com/auguste-escoffier/austin-tx/'
WEATHER['escoffier-austin'] = ('Austin', 'Camp Mabry in Austin', 62.5, 41.8, 96.6, 36.25, 0.2, W + 'Austin,_Texas', True,
    'Normals for Camp Mabry in Austin from <a href="%sAustin,_Texas">Wikipedia\'s climate table</a>' % W)
EP = 'a shared bedroom at $859 to $989 a month and a private bedroom at $1,399 to $1,599 a month, depending on the category'
es = copy.deepcopy(th)
es.update(slug='escoffier-austin', state='Texas', applyurl=ESCU, short='Escoffier Austin', name='Auguste Escoffier School of Culinary Arts Austin campus',
          others=['UTI Dallas', 'UTI San Antonio', 'UTI Houston', 'TWS Houston', 'TWS Dallas', 'UTI Avondale'])
es['metadesc'] = 'The Auguste Escoffier School of Culinary Arts Austin packing list: what a CHS student apartment near campus includes, what to bring, what is not allowed, and what student housing costs each month.'
es['lede'] = 'Culinary school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where students at the Auguste Escoffier School of Culinary Arts in Austin live.'
es['facts'] = [('Housing', 'Furnished shared apartments', 'Through Collegiate Housing Services, which Escoffier refers students to.') if f[0] == 'Housing' else
               ('Programs', 'Culinary arts, baking and pastry', 'Diplomas and associate degrees. Next start listed: January 4, 2027.') if f[0] == 'Programs' else f for f in es['facts']]
es['chslead'] = "Escoffier's Austin campus refers students to Collegiate Housing Services for housing. If you are moving to Austin on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why."
es['why'] = [('One payment covers it', 'CHS says the payment covers rent, a basic furniture package and a utility allowance. There is no power bill to split and no couch to buy.') if w[0] == 'One payment covers it' else w for w in es['why']]
es['versus'] = 'The other route is finding an apartment of your own in Austin. That is the better fit if you are bringing family or a pet.'
es['prices'] = [('Basic', '$859', '$1,399'), ('Moderate', 'Not listed', '$1,509'), ('Premium', '$989', '$1,599'), ('Premium Plus', 'Not listed', 'Not listed')]
es['pricenote'] = th['pricenote'].replace('Houston', 'Austin')
es['know'] = [k if 'parking' not in k else 'Neither Escoffier nor CHS says anything about parking or public transit for Austin. The campus is at 6020-B Dillard Circle.' for k in es['know']]
es['list'] = [(g if g != 'Power, school and shop' else 'Power and school', items) for g, items in es['list']]
faq = []
for q, a in es['faq']:
    if q.startswith('Where do'): q, a = 'Where do Escoffier Austin students live?', 'Escoffier does not have on-campus housing. It refers Austin students to Collegiate Housing Services, which places students in furnished apartments shared with other students near campus.'
    if q.startswith('How much is housing'): q, a = 'How much is housing at Escoffier Austin?', 'On November 28, 2026, CHS listed %s. That covers rent, furniture and a utility allowance. There is also a $50 application fee and a $200 program service fee.' % EP
    if q.startswith('How many roommates'): a = 'Two students share a bedroom in shared housing. CHS says a two-bedroom holds two to four students and a three-bedroom holds three to six, and another part of the same CHS page says three to four and four to six.'
    if q.startswith('Do you need a car'): q, a = 'Do you need a car in Austin?', 'Neither Escoffier nor CHS says. CHS says its locations are close to campus, shopping and public transit. Ask about the commute from your apartment before you sign.'
    faq.append((q, a))
es['faq'] = faq
es['trustnote'] = ("Escoffier calls its housing referral provider a third-party entity that operates independently of the school. Escoffier says tuition includes a toolkit and uniforms but does not list what the toolkit holds. "
                   "If it includes knives, ask CHS how to keep them, since its do-not-bring list includes pocket knives. CHS's Austin page says both that you can pick up to five price categories and that you must pick your top three. "
                   "The CHS suggested items page lists toaster ovens under both what to bring and what not to bring.")
es['sources'] = [('Auguste Escoffier School of Culinary Arts: student housing', ESCH), ('Collegiate Housing Services: Escoffier Austin housing', ESCU),
                 ('Collegiate Housing Services: suggested items to bring', CHSL), ('Collegiate Housing Services: FAQ', 'https://www.housingservices.com/faq/'),
                 ('Auguste Escoffier School of Culinary Arts: Austin campus', ESCC), ('Escoffier: tuition', 'https://www.escoffier.edu/admissions-aid/tuition/')]
es['checked'] = 'November 28, 2026'
ALL.append(es)
# Escoffier Boulder. Facts checked November 28, 2026 against Escoffier's housing, Boulder campus and program pages and CHS's Boulder page.
ESBC = 'https://www.escoffier.edu/about/campuses/boulder/'
ESBU = 'https://www.housingservices.com/auguste-escoffier/boulder-co/'
WEATHER['escoffier-boulder'] = ('Boulder', 'the Boulder weather station', 47.0, 21.5, 88.0, 21.23, 92.8, W + 'Boulder,_Colorado', True,
    'Normals for the Boulder weather station from <a href="%sBoulder,_Colorado">Wikipedia\'s climate table</a>' % W)
EBP = 'a shared bedroom at $1,039 to $1,199 a month and a private bedroom at $1,779 a month, depending on the category'
eb = copy.deepcopy(es)
eb = swap(eb, 'Escoffier Austin', 'Escoffier Boulder')
eb.update(slug='escoffier-boulder', state='Colorado', applyurl=ESBU, short='Escoffier Boulder', name='Auguste Escoffier School of Culinary Arts Boulder campus',
          others=['Escoffier Austin', 'UTI Avondale', 'TWS Tulsa', 'UTI Dallas', 'UTI Houston', 'TWS Houston'])
eb['metadesc'] = 'The Auguste Escoffier School of Culinary Arts Boulder packing list: what a CHS student apartment near campus includes, what to bring, what is not allowed, and what student housing costs each month.'
eb['lede'] = 'Culinary school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where students at the Auguste Escoffier School of Culinary Arts in Boulder live.'
eb['facts'] = [('Programs', 'Culinary arts, baking and pastry', 'Diplomas and Associate of Occupational Studies degrees. Next start listed: January 4, 2027.') if f[0] == 'Programs' else f for f in eb['facts']]
eb['chslead'] = "Escoffier's Boulder campus refers students to Collegiate Housing Services for housing. If you are moving to Boulder on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why."
eb['versus'] = 'The other route is finding an apartment of your own in Boulder. That is the better fit if you are bringing family or a pet.'
eb['prices'] = [('Basic', '$1,039', 'Not listed'), ('Moderate', '$1,119', '$1,779'), ('Premium', '$1,199', 'Not listed'), ('Premium Plus', 'Not listed', 'Not listed')]
eb['pricenote'] = es['pricenote'].replace('Austin', 'Boulder')
eb['know'] = [k if 'parking' not in k else 'Neither Escoffier nor CHS says anything about parking or public transit for Boulder. The campus is at 637 South Broadway, Suite H.' for k in eb['know']]
faq = []
for q, a in eb['faq']:
    if q.startswith('Where do'): q, a = 'Where do Escoffier Boulder students live?', 'Escoffier does not have on-campus housing. It refers Boulder students to Collegiate Housing Services, which places students in furnished apartments shared with other students near campus.'
    if q.startswith('How much is housing'): q, a = 'How much is housing at Escoffier Boulder?', 'On November 28, 2026, CHS listed %s. That covers rent, furniture and a utility allowance. There is also a $50 application fee and a $200 program service fee.' % EBP
    if q.startswith('How many roommates'): a = 'Two students share a bedroom in shared housing. CHS says a two-bedroom holds three to four students and a three or four-bedroom holds four to six, while its FAQ says two to four and three to six, and the same Boulder page also says three bedrooms is the most.'
    if q.startswith('Do you need a car'): q, a = 'Do you need a car in Boulder?', 'Neither Escoffier nor CHS says. CHS says its locations are close to campus, shopping and public transit. Ask about the commute from your apartment before you sign.'
    faq.append((q, a))
eb['faq'] = faq
eb['trustnote'] = ("Escoffier calls its housing referral provider a third-party entity that operates independently of the school. Escoffier says tuition includes a toolkit and uniforms but does not list what the toolkit holds. "
                   "If it includes knives, ask CHS how to keep them, since its do-not-bring list includes pocket knives. CHS's Boulder page says both that you can pick up to five price categories and that you must pick your top three, and only three categories show a price. "
                   "CHS does not label its Boulder prices as monthly; we read them as per student per month, as on its other campus pages.")
eb['sources'] = [('Auguste Escoffier School of Culinary Arts: student housing', ESCH), ('Collegiate Housing Services: Escoffier Boulder housing', ESBU),
                 ('Collegiate Housing Services: suggested items to bring', CHSL), ('Collegiate Housing Services: FAQ', 'https://www.housingservices.com/faq/'),
                 ('Auguste Escoffier School of Culinary Arts: Boulder campus', ESBC), ('Escoffier: tuition', 'https://www.escoffier.edu/admissions-aid/tuition/')]
eb['checked'] = 'November 28, 2026'
ALL.append(eb)
# UTI Lisle (Illinois). Facts checked November 28, 2026 against UTI's Lisle housing and campus pages, the CHS UTI Lisle page,
# the CHS suggested items and FAQ pages, and Wikipedia's climate table for Chicago (O'Hare). Needs 'uti-lisle': 'il' added to TRADE_STATES.
# Wikipedia's Lisle table (Morton Arboretum station) has no snowfall row, and weather() would then print "with little snow", so O'Hare is used.
WEATHER['uti-lisle'] = ('Lisle', "Chicago O'Hare International Airport", 31.6, 18.8, 84.5, 37.86, 38.4, W + 'Chicago', True,
    'Normals for Chicago O\'Hare International Airport from <a href="%sChicago">Wikipedia\'s climate table for Chicago</a>. Wikipedia\'s table for Lisle itself, from the Morton Arboretum station, has no snowfall figure' % W)
ULH = 'https://www.uti.edu/support-services/housing-assistance/lisle-student-housing'
ULC = 'https://www.housingservices.com/uti/lisle/'
ul = campus('Lisle', 'Illinois', 'uti-lisle', ULH, ULC,
     [('Budget', 'Not listed', 'Not listed'), ('Basic', '$989', 'Not listed'), ('Moderate', '$1,019', 'Not listed'), ('Premium', '$1,099', '$1,519'), ('Premium Plus', 'Not listed', 'Not listed')],
     'a shared bedroom at $989 to $1,099, depending on the category. A private bedroom was listed only in the Premium category, at $1,519',
     'UTI says public transportation options in Lisle are limited. Students without a car typically bike, walk, take a taxi or use the Pace bus route, which UTI says has limited access. The school keeps a carpool list.',
     'It helps. UTI says there are limited public transportation options in Lisle, and students without a car typically bike, walk, use a taxi or ride the Pace bus route, which has limited access. The school keeps a carpool list of students willing to share rides. Ask about the commute from your apartment before you sign.',
     ['UTI Mooresville', 'UTI Houston', 'UTI Exton', 'UTI Avondale', 'UTI Dallas', 'Tulsa Welding School'], checked='November 28, 2026')
ul['metadesc'] = 'The UTI Lisle packing list: what a CHS student apartment near the Lisle, Illinois campus includes, what to bring for a Chicago-area winter, what is not allowed, and what student housing costs.'
ul['lede'] = 'Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where UTI Lisle students live. UTI says Lisle is about 27 miles west of downtown Chicago, and the winters bring real snow.'
ul['facts'] = [('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services, typically within 10 miles of campus.') if f[0] == 'Housing' else f for f in ul['facts']]
ul['facts'] += [('Tools', 'Mostly provided by UTI', 'Some programs may need a digital multimeter.'),
                ('Programs', 'Auto, diesel, HVAC, welding and more', 'Also electrical and electronics, industrial maintenance, robotics and automation, and wind turbine.'),
                ('Next class starts', 'Jan 4, Jan 25, Feb 15', 'The 2027 dates UTI lists for the Lisle campus.')]
ul['pricenote'] = ('As listed on November 28, 2026. CHS lists no Budget or Premium Plus price for Lisle, and a private bedroom only in the Premium category. '
                   'CHS places students by price category, not by a specific apartment community, you pick your top three categories on the application, and CHS says categories tend to expire each quarter. '
                   'There is also a $50 application fee, which is not refundable, and a $180 program service fee, which is refundable up to 30 days before your originally scheduled move-in.')
ul['know'] = [k.replace('Pets are not allowed in shared housing.', 'Pets are on the CHS do-not-bring list.') for k in ul['know']]
for r in ul['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list. UTI points students relocating with pets to independent housing.'
ul['skip'] = [('A pet.', 'On the CHS do-not-bring list.') if x[0] == 'A pet.' else x for x in ul['skip']] + [('A full tool chest.', 'UTI provides most of the tools and equipment for training.')]
lst = []
for gname, items in ul['list']:
    if gname.startswith('Power'):
        items = items[:4] + [('Digital multimeter, if your program needs one', 'UTI provides most tools and equipment. Ask your program before you buy.')] + items[4:]
    lst.append((gname, items))
ul['list'] = lst
faq = []
for q, a in ul['faq']:
    if q.startswith('Where do'): a = 'UTI Lisle works with Collegiate Housing Services. Students moving on their own can choose CHS shared housing, a furnished full-size apartment shared with other students, typically within 10 miles of campus. Students who want their own place, or who are relocating with family or pets, can use CHS independent housing.'
    if q.startswith('How much is housing'): a = 'On November 28, 2026, CHS listed a shared bedroom at $989 to $1,099, depending on the category, and a private bedroom only in the Premium category, at $1,519. Its price table does not say whether that is monthly. That covers rent, furniture and a utility allowance. There is also a $50 application fee and a $180 program service fee.'
    if q.startswith('How many roommates'): a = 'UTI says the typical setup is four students in a two-bedroom apartment. CHS says a two-bedroom holds two to four students and a three-bedroom holds three to six. Another part of the same CHS page says two-bedrooms are typically shared by three or four students and three and four bedroom apartments by four to six. Shared bedrooms hold two students.'
    if q.startswith('Can you bring a pet'): a = 'Not to CHS shared housing, where animals are on the do-not-bring list. UTI suggests independent housing for students relocating with pets, and CHS can help with that search.'
    faq.append((q, a))
    if q.startswith('How many roommates'):
        faq.append(('Do you need your own tools?', 'UTI says it provides access to the majority of industry-standard tools and equipment needed for your training. Some programs may require the additional purchase of a digital multimeter.'))
ul['faq'] = faq
ul['trustnote'] += (' CHS does not label its Lisle prices as monthly in its price table; the same page talks about your monthly housing payment, so confirm the billing period when you apply.'
                    ' The CHS Lisle page says shared apartments have two bedrooms minimum and three maximum, but also mentions three and four bedroom apartments.')
ul['sources'] = ul['sources'] + [('UTI: Lisle campus', 'https://www.uti.edu/locations/illinois/lisle')]
ul['checked'] = 'November 28, 2026'
ul['costhead'] = 'What it costs'
ALL.append(ul)

# UTI Canton (Michigan). Facts checked November 28, 2026 against UTI's Canton housing and campus pages, the CHS UTI Canton shared housing page,
# the CHS suggested items and FAQ pages, and Wikipedia's climate table for Detroit (DTW). Needs 'uti-canton': 'mi' added to TRADE_STATES.
# Wikipedia's Canton, Michigan article has no climate table, so the Detroit Metro Airport (DTW) normals are used.
# Neither UTI Canton page mentions MIAT College of Technology, so the page does not say "formerly MIAT".
WEATHER['uti-canton'] = ('Canton', 'Detroit Metro Airport (DTW)', 32.3, 19.2, 83.7, 34.32, 45.0, W + 'Detroit', True,
    'Normals for Detroit Metro Airport (DTW) from <a href="%sDetroit">Wikipedia\'s climate table for Detroit</a>. Wikipedia\'s article on Canton itself has no climate table' % W)
UCH = 'https://www.uti.edu/support-services/housing-assistance/canton-student-housing'
UCC = 'https://www.housingservices.com/uti/canton-mi/shared/'
uc = campus('Canton', 'Michigan', 'uti-canton', UCH, UCC,
     [('Budget', 'Not listed', 'Not listed'), ('Basic', '$759', 'Not listed'), ('Moderate', '$809', 'Not listed'), ('Premium', '$859', 'Not listed'), ('Premium Plus', '$909', 'Not listed')],
     'a shared bedroom at $759 to $909, depending on the category, with no billing period shown next to the prices. No Budget or private bedroom price was listed',
     'UTI does not say whether you need a car in Canton. CHS says its shared housing locations are close to campus, shopping and public transit. Ask about the commute from your apartment before you move.',
     'UTI does not say. Its Canton housing and campus pages do not mention transit, parking or a carpool list. CHS says its shared housing locations are close to campus, shopping and public transit. Ask about the commute from your apartment before you sign.',
     ['UTI Lisle', 'UTI Mooresville', 'UTI Houston', 'UTI Exton', 'UTI Avondale', 'Tulsa Welding School'], checked='November 28, 2026')
uc['metadesc'] = 'The UTI Canton packing list: what a CHS student apartment near the Canton, Michigan campus includes, what to bring for a Michigan winter, what is not allowed, and what CHS lists for student housing.'
uc['lede'] = 'Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where UTI Canton students live. Winters near Detroit bring real snow, about 45 inches a year at Detroit Metro Airport.'
uc['facts'] = [('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services, typically within 10 miles of campus.') if f[0] == 'Housing' else f for f in uc['facts']]
uc['facts'] += [('Tools', 'Mostly provided by UTI', 'Some programs may need a digital multimeter.'),
                ('Programs', 'HVACR, welding, aviation and more', 'Also energy, industrial maintenance, robotics and wind power. No auto or diesel listed.'),
                ('Next class starts', 'Jan 4, Jan 13', 'The 2027 dates UTI lists for the Canton campus. It does not say which programs start when.')]
uc['factnote'] = 'CHS says most apartments include dishwashers and full-size appliances, and lists on-site laundry among typical amenities. CHS does not say whether internet is included, so ask before you sign.'
uc['chslead'] = "UTI Canton teams with Collegiate Housing Services to help students who need housing. If you are moving to Canton on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why."
uc['why'] = [('There is someone to call', 'UTI lists CHS as the housing contact for Canton, at the number below, and CHS has Resident Assistants in most markets.') if w[0] == 'There is someone to call' else w for w in uc['why']]
uc['pricenote'] = ('As listed on November 28, 2026. CHS shows no billing period next to these prices. The CHS Canton page lists six apartment communities, two at $759 (Basic), one at $809 (Moderate), two at $859 (Premium) and one at $909 (Premium Plus), '
                   'and lists no Budget price and no private bedroom price. CHS says placements are based on availability in the pricing categories you choose and that it cannot guarantee placement at any specific property. '
                   'You pick your top three categories on the application, and CHS says categories tend to expire each quarter. '
                   'There is also a $50 application fee, which is not refundable, and a $180 program service fee, which is refundable up to 30 days before your originally scheduled move-in.')
uc['know'] = [k.replace('Pets are not allowed in shared housing.', 'Pets are on the CHS do-not-bring list.') for k in uc['know']]
for r in uc['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list. UTI points students relocating with pets to independent housing.'
uc['skip'] = [('A pet.', 'On the CHS do-not-bring list.') if x[0] == 'A pet.' else x for x in uc['skip']] + [('A full tool chest.', 'UTI provides most of the tools and equipment for training.')]
lst = []
for gname, items in uc['list']:
    if gname.startswith('Power'):
        items = items[:4] + [('Digital multimeter, if your program needs one', 'UTI provides most tools and equipment. Ask your program before you buy.')] + items[4:]
    lst.append((gname, items))
uc['list'] = lst
faq = []
for q, a in uc['faq']:
    if q.startswith('Where do'): a = 'UTI Canton works with Collegiate Housing Services. CHS says its most popular option at UTI Canton is shared housing, a furnished full-size apartment shared with other students, which UTI says is typically within 10 miles of campus. Students who want their own place, or who are relocating with family or pets, can use CHS independent housing.'
    if q.startswith('How many roommates'): a = 'UTI says the typical setup is four students in a two-bedroom apartment. The CHS FAQ says a two-bedroom holds two to four students and a three-bedroom holds three to six. The CHS Canton page says two-bedrooms are typically shared by three or four students and three and four bedroom apartments by four to six. Shared bedrooms hold two students.'
    if q.startswith('Can you bring a pet'): a = 'Not to CHS shared housing, where animals are on the do-not-bring list. UTI suggests independent housing for students relocating with pets, and CHS can help with that search.'
    faq.append((q, a))
    if q.startswith('How many roommates'):
        faq.append(('Do you need your own tools?', 'UTI says it provides access to the majority of industry-standard tools and equipment needed for your training. Some programs may require the additional purchase of a digital multimeter.'))
uc['faq'] = faq
uc['trustnote'] += (' CHS shows no billing period next to its Canton prices; the same page talks about your monthly housing payment, so confirm the billing period when you apply.'
                    ' The CHS Canton page lists six apartment communities, and a message that no properties are available at this time sits next to one of them, Green Meadows, so ask CHS which are open.'
                    ' The same page says shared apartments have two bedrooms minimum and three maximum, but also mentions three and four bedroom apartments.'
                    " UTI's Canton campus page has a housing heading that names Sacramento; the text under it describes CHS housing typically within 10 miles of campus.")
uc['sources'] = uc['sources'] + [('UTI: Canton campus', 'https://www.uti.edu/locations/michigan/canton')]
uc['checked'] = 'November 28, 2026'
uc['costhead'] = 'What it costs'
ALL.append(uc)

# LIFT Academy Indianapolis (Indiana). Facts checked November 28, 2026 against LIFT's housing, campus and location FAQ pages on flywithlift.com,
# the CHS LIFT Academy Indianapolis page, the CHS suggested items and FAQ pages, and Wikipedia's climate table for Indianapolis
# (Indianapolis International Airport). Needs 'lift-indy': 'in' added to TRADE_STATES.
# The CHS Indianapolis page shows "No properties available at this time" and lists no rents, so every price is 'Not listed'.
# LIFT's only Indianapolis price is in a 2023 blog post and is left off the page on purpose.
# LIFT's own Indianapolis location page and FAQ page render with JavaScript and could not be read, so no programs or class dates are shown.
WEATHER['lift-indy'] = ('Indianapolis', 'Indianapolis International Airport', 36.1, 20.9, 85.2, 43.63, 25.5, W + 'Indianapolis', True,
    'Normals for Indianapolis International Airport, 1991 to 2020, from <a href="%sIndianapolis">Wikipedia\'s climate table for Indianapolis</a>' % W)
LIH = 'https://flywithlift.com/life-at-lift/find-the-right-housing-at-lift-academy/'
LIC = 'https://www.housingservices.com/lift-academy/indy/'
la = campus('Indianapolis', 'Indiana', 'lift-indy', LIH, LIC,
     [('Budget', 'Not listed', 'Not listed'), ('Basic', 'Not listed', 'Not listed'), ('Moderate', 'Not listed', 'Not listed'), ('Premium', 'Not listed', 'Not listed'), ('Premium Plus', 'Not listed', 'Not listed')],
     'no current prices and no available properties for Indianapolis',
     'LIFT does not say whether you need a car in Indianapolis. CHS says its shared housing locations are close to campus, shopping and public transit, and LIFT says housing options are only minutes away from the airport. Ask about the commute from your apartment before you move.',
     'LIFT does not say. Its housing and campus pages do not mention transit, parking or cars in Indianapolis. CHS says its shared housing locations are close to campus, shopping and public transit, and LIFT says housing options are only minutes away from the airport or the Republic Aviation Campus. Ask about the commute from your apartment before you sign.',
     ['Skyborne Airline Academy', 'UTI Lisle', 'UTI Canton', 'UTI Mooresville', 'Tulsa Welding School', 'Escoffier'], checked='November 28, 2026')
la['short'] = 'LIFT Academy Indianapolis'
la['name'] = 'LIFT Academy Indianapolis'
la['metadesc'] = 'The LIFT Academy Indianapolis packing list: what a CHS student apartment near Indianapolis International Airport includes, what to bring for an Indiana winter, what is not allowed, and what CHS lists for student housing.'
la['lede'] = 'Flight school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where LIFT Academy students in Indianapolis live. LIFT is headquartered at Indianapolis International Airport, and winters there bring real snow, about 25 inches a year.'
la['facts'] = [('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services. LIFT says options are only minutes away from the airport.') if f[0] == 'Housing' else f for f in la['facts']]
la['facts'] += [('Training at', 'Indianapolis International Airport', "LIFT's headquarters. LIFT says it was founded there in 2018."),
                ('Program', 'Pilot flight training', 'LIFT describes a defined career pathway. The airport is the base of operation for Republic Airways.')]
la['factnote'] = "CHS says most apartments include dishwashers and full-size appliances, and that communities typically have on-site laundry. The CHS page does not mention internet. LIFT's 2023 housing post says CHS utilities include WiFi, so confirm before you sign."
la['chslead'] = 'LIFT Academy partners with Collegiate Housing Services for student housing in Indianapolis. If you are moving to Indianapolis on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why.'
WHY = {'One payment covers it': 'Your monthly housing payment covers the apartment, a basic furniture package and utilities up to a generous allowance. There is no couch to buy.',
       'There is someone to call': 'LIFT names CHS as its housing partner, CHS lists the number below, and CHS has Resident Assistants in most markets.'}
la['why'] = [(w[0], WHY.get(w[0], w[1])) for w in la['why']]
la['versus'] = 'The other route is renting your own place. CHS calls this independent housing, and LIFT calls it referral housing: CHS connects you with local landlords and you sign a lease directly with the landlord. LIFT says it suits students with good credit who might be moving families or pets.'
la['pricenote'] = ('As checked on November 28, 2026, the CHS Indianapolis page lists no current prices and says no properties are available at this time. Check prices with CHS when you apply. '
                   'CHS places students by price category (Budget, Basic, Moderate, Premium and Premium Plus), not by apartment property, and you select your top three categories on the application. '
                   'There is also a $50 application fee, which is not refundable, and a $180 program service fee, which is refundable up to 30 days before your originally scheduled move-in date.')
KNOW = []
for k in la['know']:
    if k.startswith('Pets are not allowed'): k = 'Pets are on the CHS do-not-bring list. LIFT says CHS referral housing suits students moving with families or pets.'
    if k.startswith('No smoking'): k = 'No smoking or vaping inside any CHS room or shared apartment.'
    if k.startswith('CHS does not say whether internet'): k = "The CHS page does not mention internet. LIFT's 2023 housing post says CHS utilities include WiFi. Confirm when you apply."
    KNOW.append(k)
la['know'] = ['On November 28, 2026, the CHS Indianapolis page showed no properties available and listed no prices. Ask CHS about openings for your class start.'] + KNOW
for r in la['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list. LIFT says CHS referral housing suits students moving with pets.'
    if r[2] == 'Smoking and vaping': r[3] = 'Not allowed inside any CHS room or shared apartment.'
la['skip'] = [('A pet.', 'On the CHS do-not-bring list.') if x[0] == 'A pet.' else x for x in la['skip']]
faq = []
for q, a in la['faq']:
    q = q.replace('UTI Indianapolis', 'LIFT Academy Indianapolis')
    if q.startswith('Where do'): a = ('LIFT Academy partners with Collegiate Housing Services. CHS says shared housing is its most popular option at LIFT Academy in Indianapolis: a furnished apartment shared with other students, '
                                      'with options LIFT says are only minutes away from the airport. Students who want their own place, or who are moving with family or pets, can use CHS independent housing, which LIFT calls referral housing.')
    if q.startswith('How much is housing'): a = ('On November 28, 2026, the CHS Indianapolis page listed no current prices and said no properties were available at this time. Check prices and openings with CHS when you apply. '
                                                 'CHS lists a $50 application fee, which is not refundable, and a $180 program service fee, which is refundable up to 30 days before your originally scheduled move-in date.')
    if q.startswith('Is the apartment furnished'): a = 'Yes. CHS says apartments typically include living room, dining room and bedroom furniture, twin beds, and heat and air conditioning with budgeted utility costs. You bring linens, cookware, food, clothes and cleaning supplies.'
    if q.startswith('How many roommates'): a = ('LIFT says you share a two or three bedroom apartment, with shared and private bedrooms depending on the unit. The CHS Indianapolis page says two bedroom apartments are typically shared by three or four students '
                                                'and three and four bedroom apartments by four to six. Its FAQ section says two to four students in a two bedroom and three to six in a three bedroom. Shared bedrooms hold two students.')
    if q.startswith('Can you bring a pet'): a = 'Not to CHS shared housing, where animals are on the do-not-bring list. LIFT says CHS referral housing, which connects students with local landlords, suits students with good credit who might be moving families or pets.'
    faq.append((q, a))
la['faq'] = faq
la['trustnote'] = ('The CHS suggested items page lists toaster ovens under both what to bring and what not to bring.'
                   ' On November 28, 2026, the CHS Indianapolis page listed no prices and showed no properties available, so this page shows no prices. LIFT gives an Indianapolis price only in a 2023 blog post, which may be out of date.'
                   ' The CHS Indianapolis page gives two occupancy ranges, and says shared apartments have two bedrooms minimum and three maximum while also mentioning three and four bedroom apartments, so the versions are shown together.'
                   " LIFT's 2023 housing post says CHS utilities include WiFi, but the current CHS page does not mention internet."
                   " LIFT's Indianapolis location page could not be read, so programs and class start dates are not shown.")
la['sources'] = [('LIFT Academy: find the right housing at LIFT Academy', LIH),
                 ('Collegiate Housing Services: LIFT Academy Indianapolis housing', LIC)] + la['sources'][2:] + [
                 ('LIFT Academy: housing options at LIFT Academy (2023)', 'https://flywithlift.com/life-at-lift/housing-options-at-lift-academy/'),
                 ('LIFT Academy: which campus is right for you', 'https://flywithlift.com/life-at-lift/which-campus-is-right-for-you/'),
                 ('LIFT Academy: where is LIFT located', 'https://flywithlift.com/faqs/where-is-lift-located-are-classes-on-site-or-remote/')]
la['checked'] = 'November 28, 2026'
la['costhead'] = 'What it costs'
ALL.append(la)

# Ohio Technical College (Ohio Tech), Cleveland, Ohio. Facts checked November 28, 2026 against Ohio Tech's student housing and programs pages
# and its 2026 to 2027 catalog on ohiotech.edu, the CHS Ohio Technical College Cleveland page, the CHS suggested items and FAQ pages,
# and Wikipedia's climate table for Cleveland (Hopkins Airport). Needs 'ohio-tech': 'oh' added to TRADE_STATES.
# The CHS Cleveland page lists five example communities with prices and, below them, "No properties available at this time", so both are reported.
# CHS and the Ohio Tech catalog both give a $200 program service fee, not the $180 the helper writes, so every fee line is overridden.
# Ohio Tech's pages list no class start dates and do not say whether students must buy tools, so neither is shown as a fact.
WEATHER['ohio-tech'] = ('Cleveland', 'Cleveland Hopkins Airport', 35.8, 22.3, 83.7, 41.03, 63.8, W + 'Cleveland', True,
    'Normals for Cleveland Hopkins Airport, 1991 to 2020, from <a href="%sCleveland">Wikipedia\'s climate table for Cleveland</a>' % W)
OTH = 'https://www.ohiotech.edu/student-services/student-housing/'
OTC = 'https://www.housingservices.com/otc/cleveland-oh/'
FEES = ('There is also a $50 application fee, which is not refundable, and a $200 program service fee, '
        'which is refundable up to 30 days before your originally scheduled move-in date.')
ot = campus('Cleveland', 'Ohio', 'ohio-tech', OTH, OTC,
     [('Budget', '$679', 'Not listed'), ('Basic', '$699', '$999'), ('Moderate', '$769', '$1,119'), ('Premium', 'Not listed', 'Not listed'), ('Premium Plus', 'Not listed', 'Not listed')],
     'a shared bedroom at $679 to $769 and a private bedroom at $999 to $1,119, depending on the category, with no billing period shown next to the prices. No Premium or Premium Plus price was listed',
     'Ohio Tech does not say whether you need a car. It says some apartment complexes offer an optional parking garage, and CHS says its locations are close to campus, shopping and public transit. Ask about the commute from your apartment before you move.',
     'Ohio Tech does not say. Its housing page says the apartments are typically within 20 minutes of Ohio Tech and that some complexes offer an optional parking garage. CHS says its shared housing locations are close to campus, shopping and public transit. Ask about the commute from your apartment before you sign.',
     ['UTI Canton', 'UTI Lisle', 'LIFT Academy', 'UTI Mooresville', 'Tulsa Welding School', 'Escoffier'], checked='November 28, 2026')
ot['short'] = 'Ohio Tech'
ot['name'] = 'Ohio Technical College'
ot['metadesc'] = 'The Ohio Tech packing list: what a CHS student apartment near Ohio Technical College in Cleveland includes, what to bring for a Cleveland winter, what is not allowed, and what CHS lists for student housing.'
ot['lede'] = 'Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where Ohio Tech students in Cleveland live. Winters bring real snow, about 64 inches a year at Cleveland Hopkins Airport.'
FACT = {'Housing': ('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services. Ohio Tech says they are typically within 20 minutes of Ohio Tech.'),
        'Already there': ('Already there', 'Furniture, heat and A/C', 'Beds, a dinette set, a couch, lamps and kitchen appliances, with a utility allowance.')}
ot['facts'] = [FACT.get(f[0], f) for f in ot['facts']]
ot['facts'] += [('Programs', 'Auto, collision, diesel, welding and more', 'Also PowerSport and High Performance Motorsports and Racing. Ohio Tech lists six programs.')]
ot['factnote'] = ('CHS says most apartments include dishwashers and full-size appliances, and that communities typically have on-site laundry. '
                  'Ohio Tech says some complexes offer a pool, workout facilities and an optional parking garage. The CHS page does not mention internet, so ask before you sign.')
ot['chslead'] = 'Ohio Tech offers student housing through Collegiate Housing Services. If you are moving to Cleveland on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why.'
WHY = {'One payment covers it': 'Your monthly housing payment covers the apartment, a basic furniture package and utilities up to a generous allowance. There is no couch to buy.',
       'There is someone to call': 'Ohio Tech says a Collegiate Housing representative is available at the College to help with housing questions, CHS lists the number below, and CHS has Resident Assistants in most markets.'}
ot['why'] = [(w[0], WHY.get(w[0], w[1])) for w in ot['why']]
ot['versus'] = ('The other route is finding a place on your own. Ohio Tech says students may seek housing on their own, and that Collegiate Housing Services can provide additional apartment listings. '
                'CHS also runs an Independent Housing program, which it says offers the flexibility to live on your own or with roommates.')
ot['pricenote'] = ('As listed on November 28, 2026. CHS shows no billing period next to these prices. The CHS Cleveland page lists five apartment communities as examples: '
                   'shared bedrooms at $679 (Budget) at two, $699 (Basic) at two and $769 (Moderate) at one, and private bedrooms at $999 (Basic) at one and $1,119 (Moderate) at two. '
                   'It lists no Premium or Premium Plus price. The same page also says no properties are available at this time, so check with CHS which communities are open when you apply. '
                   'CHS places students by pricing category, not by apartment property, you pick your top three categories on the application, and CHS says categories tend to expire on a quarterly basis. ' + FEES)
KNOW = []
for k in ot['know']:
    if k.startswith('Pets are not allowed'): k = 'Pets are on the CHS do-not-bring list.'
    if k.startswith('Placement goes by'): k = 'CHS bases placement on the date you pay your Program Service Fee and your school start date. Ohio Tech recommends reserving housing at least 90 days before your start date.'
    if k.startswith('No smoking'): k = 'No smoking or vaping inside any CHS room or shared apartment. Some complexes ban it outdoors too.'
    if k.startswith('CHS does not say whether internet'): k = 'The CHS Cleveland page does not mention internet. Ask.'
    KNOW.append(k)
ot['know'] = (['On November 28, 2026, the CHS Cleveland page listed example communities and prices but also said no properties were available at this time. Ask CHS about openings for your class start.'] + KNOW +
              ['Ohio Tech says students may be required to have a parent or guardian guarantee the housing agreement.',
               "Ohio Tech's catalog says students relocating to Cleveland should plan to have $1,200 to $1,500 available before classes start."])
for r in ot['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list.'
    if r[2] == 'Smoking and vaping': r[3] = 'Not allowed inside any CHS room or shared apartment. Some complexes ban it outdoors as well.'
ot['skip'] = [('A pet.', 'On the CHS do-not-bring list.') if x[0] == 'A pet.' else x for x in ot['skip']]
ot['list'] = [(g, [('Desk lamp, no halogen bulb', 'On the CHS list. Ohio Tech says the apartments come with lamps, so you may not need one.', it[2]) if it[0].startswith('Desk lamp') else it for it in items])
              for g, items in ot['list']]
faq = []
for q, a in ot['faq']:
    q = q.replace('UTI Cleveland', 'Ohio Tech')
    if q.startswith('Where do'):
        q = 'Where do Ohio Tech students live?'
        a = ('Ohio Tech offers housing through Collegiate Housing Services. CHS shared housing is a furnished apartment shared with other students, in residential apartment complexes '
             'that Ohio Tech says are typically within 20 minutes of Ohio Tech. Students may also seek housing on their own, and CHS runs an Independent Housing program for students who want to live on their own or with roommates.')
    if q.startswith('How much is housing'):
        q = 'How much is housing at Ohio Tech?'
        a = ('On November 28, 2026, CHS listed example communities with a shared bedroom at $679 to $769 and a private bedroom at $999 to $1,119, depending on the category, with no billing period shown next to the prices. '
             'The same page also said no properties were available at this time, so check prices and openings with CHS when you apply. '
             'CHS says the housing payment covers housing costs, a basic furniture package and utilities up to a generous allowance. ' + FEES)
    if q.startswith('Is the apartment furnished'):
        a = ('Yes. Ohio Tech says all apartments are fully furnished with a refrigerator, dishwasher, stove, dinette set, beds, nightstand, lamps, a chest of drawers per bedroom, a couch, coffee table and end table. '
             'CHS says apartments typically include twin beds, and heat and air conditioning with budgeted utility costs. You bring linens, cookware, food, clothes and cleaning supplies.')
    if q.startswith('How many roommates'):
        a = ('The CHS Cleveland page says shared housing comes in two bedroom apartments with two to four occupants and three bedroom apartments with three to six. '
             'Another part of the same page says two bedroom apartments are typically shared by three or four students and three and four bedroom apartments by four to six. '
             'Shared bedrooms hold two students, and private bedrooms have limited availability.')
    if q.startswith('Can you bring a pet'):
        a = "Not to CHS shared housing, where animals are on the do-not-bring list. Ohio Tech's housing page does not mention pets, so ask CHS before you plan around one."
    faq.append((q, a))
    if q.startswith('How many roommates'):
        faq.append(('Do you need your own tools?', "Ohio Tech's catalog says it maintains a fully stocked tool room available to all students during class hours. It does not say whether your program asks you to buy tools, so ask admissions before you buy."))
ot['faq'] = faq
ot['trustnote'] = ('The CHS suggested items page lists toaster ovens under both what to bring and what not to bring.'
                   ' On November 28, 2026, the CHS Cleveland page listed five example communities with prices but also said no properties are available at this time, so ask CHS which communities are open.'
                   ' CHS shows no billing period next to its Cleveland prices; the same page talks about your monthly housing payment, so confirm the billing period when you apply.'
                   ' The CHS Cleveland page gives two occupancy ranges, and says shared apartments have two bedrooms minimum and three maximum while also mentioning three and four bedroom apartments, so the versions are shown together.'
                   " Ohio Tech's pages list its programs but no class start dates, so none are shown.")
ot['sources'] = [('Ohio Tech: student housing', OTH),
                 ('Collegiate Housing Services: Ohio Technical College housing', OTC)] + ot['sources'][2:] + [
                 ('Ohio Tech: programs', 'https://www.ohiotech.edu/programs/'),
                 ('Ohio Tech: 2026 to 2027 college catalog', 'https://ohiotech.edu/wp-content/uploads/2026/08/2026-2027-Catalog_FINAL.pdf')]
ot['checked'] = 'November 28, 2026'
ot['costhead'] = 'What it costs'
ALL.append(ot)

# Infinity Flight Group, Trenton, New Jersey (flight school at Trenton-Mercer Airport). Facts checked November 29, 2026 against Infinity's
# collegiate housing, home, FAST/FLEX TRACK and non-degree program pages on infinityflightgroup.com, the CHS Infinity Flight Group Trenton page,
# the CHS Trenton pricing guide PDF that Infinity's housing page links to, the CHS suggested items and FAQ pages, and Wikipedia's climate table
# for Trenton (Trenton-Mercer Airport). Infinity's housing page lists shared housing "starting at $749/month", but the CHS Trenton page lists
# $1039 and $1199 for a shared bedroom and $2079 and $2299 for a private bedroom. The $749 matches the linked CHS guide, whose rates were good
# from 7/1/24 thru 10/31/24, so both are shown with the date each was read. CHS gives a $200 program service fee, not the $180 the helper writes,
# so every fee line is overridden. Infinity lists its New Jersey programs but no class start dates, so no start dates are shown.
WEATHER['infinity-flight-trenton'] = ('Trenton', 'Trenton-Mercer Airport', 39.7, 24.3, 86.0, 45.47, 26.8, W + 'Trenton,_New_Jersey', True,
    'Normals for Trenton-Mercer Airport, 1991 to 2020, from <a href="%sTrenton,_New_Jersey">Wikipedia\'s climate table for Trenton</a>' % W)
IFH = 'https://infinityflightgroup.com/collegiate-housing/'
IFC = 'https://www.housingservices.com/infinity-flight-group/tren/'
IFPDF = 'https://marketing.housingservices.com/2024/SHO/IFG/IFG-TREN-7-1-9-30-2024-SR-SHO.pdf'
FEES = ('There is also a $50 application fee, which is not refundable, and a $200 program service fee, '
        'which is refundable up to 30 days before your originally scheduled move-in date.')
ift = campus('Trenton', 'New Jersey', 'infinity-flight-trenton', IFH, IFC,
     [('Budget', 'Not listed', 'Not listed'), ('Basic', '$1,039', '$2,079'), ('Moderate', '$1,199', '$2,299'), ('Premium', 'Not listed', 'Not listed'), ('Premium Plus', 'Not listed', 'Not listed')],
     'a shared bedroom at $1039 (Basic) or $1199 (Moderate) and a private bedroom at $2079 (Basic) or $2299 (Moderate), with no billing period shown next to the prices',
     'Infinity does not say whether you need a car in Trenton. CHS says its shared housing locations are close to campus, shopping and public transit. Ask about the commute from your apartment to Trenton-Mercer Airport before you move.',
     'Infinity does not say. Its housing and program pages do not mention transit, parking or cars. CHS says its shared housing locations are close to campus, shopping and public transit. Ask about the commute from your apartment to Trenton-Mercer Airport before you sign.',
     ['LIFT Academy', 'Skyborne Airline Academy', 'UTI Exton', 'UTI Mooresville', 'Tulsa Welding School', 'Escoffier'], checked='November 29, 2026')
ift['short'] = 'Infinity Flight Group Trenton'
ift['name'] = 'Infinity Flight Group Trenton'
ift['metadesc'] = 'The Infinity Flight Group Trenton packing list: what a CHS student apartment near the Trenton-Mercer Airport flight school includes, what to bring for a New Jersey winter, what is not allowed, and what CHS lists for student housing.'
ift['lede'] = ('Flight school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where Infinity Flight Group students in Trenton live. '
              "Infinity's flagship location is at Trenton-Mercer Airport, and winters there bring real snow, about 27 inches a year.")
FACT = {'Housing': ('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services. CHS says its locations are close to campus, shopping and public transit.')}
ift['facts'] = [FACT.get(f[0], f) for f in ift['facts']]
ift['facts'] += [('Training at', 'Trenton-Mercer Airport', "Infinity's flagship location. Infinity calls itself the largest professional flight training provider in the Northeast."),
                ('Programs', 'FAST/FLEX TRACK and more', 'Infinity lists FAST/FLEX TRACK, AA Cadet Academy, Rotary Transition and a two year Mercer County Community College program in New Jersey.'),
                ('FAST/FLEX length', 'About 12 to 18 months', 'Private Pilot through CFI/CFII, per Infinity. FAST is 5 to 6 flight lessons a week, FLEX is 3 to 4.')]
ift['factnote'] = ('CHS says most apartments include dishwashers and full-size appliances, and that communities typically have on-site laundry. '
                  "The CHS Trenton page does not mention internet, and Infinity's page marks \"Furniture & Utilities Provided\" with an asterisk it does not explain, so ask before you sign.")
ift['chslead'] = 'Infinity Flight Group has partnered with Collegiate Housing Services for student housing in Trenton. If you are moving to Trenton on your own for flight training, it is the housing we would choose, and we recommend it wholeheartedly. Here is why.'
WHY = {'One payment covers it': 'Your monthly housing payment covers the apartment, a basic furniture package and utilities up to a generous allowance. There is no couch to buy.',
       'There is someone to call': 'Infinity names CHS as its housing partner, CHS lists the number below, and CHS has Resident Assistants in most markets.'}
ift['why'] = [(w[0], WHY.get(w[0], w[1])) for w in ift['why']]
ift['versus'] = ('The other route is renting your own place. Infinity calls this referral housing: pre-screened communities, help with the search, and a direct lease with the landlord. '
                'CHS also runs an Independent Housing program, which it says offers the flexibility to live on your own or with roommates. CHS says referral rent does not include utilities.')
ift['pricenote'] = ('As listed on November 29, 2026. CHS shows no billing period next to these prices. The CHS Trenton page lists two apartment communities: '
                   'The Crossings at Ewing (Basic) at $1039 for a shared bedroom and $2079 for a private bedroom, and Heritage Court (Moderate) at $1199 shared and $2299 private. '
                   'It lists no Budget, Premium or Premium Plus price, and the same page also shows the message "No properties available at this time, please modify your selection," so check with CHS which communities are open when you apply. '
                   'Infinity\'s own housing page, also read on November 29, 2026, lists shared housing "starting at $749/month" and referral housing "starting at $1443/month." '
                   'Those figures match a CHS Trenton pricing guide that the page links to, which says its rates were good from 7/1/24 thru 10/31/24, so go by what CHS quotes when you apply. '
                   'CHS places students by pricing category, not by apartment property, you pick your top three categories on the application, and CHS says categories tend to expire on a quarterly basis. ' + FEES)
KNOW = []
for k in ift['know']:
    if k.startswith('Pets are not allowed'): k = 'Pets are on the CHS do-not-bring list.'
    if k.startswith('Placement goes by'): k = 'CHS bases placement on the date you pay your Program Service Fee and your school start date, so earlier is better.'
    if k.startswith('No smoking'): k = 'No smoking or vaping inside any CHS room or shared apartment. Some complexes ban it outdoors too.'
    if k.startswith('CHS does not say whether internet'): k = 'The CHS Trenton page does not mention internet. Ask.'
    KNOW.append(k)
ift['know'] = (['On November 29, 2026, Infinity\'s housing page said shared housing starts at $749/month, while the CHS Trenton page listed $1039 and up for a shared bedroom. Go by what CHS quotes when you apply.'] + KNOW)
for r in ift['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list.'
    if r[2] == 'Smoking and vaping': r[3] = 'Not allowed inside any CHS room or shared apartment. Some complexes ban it outdoors as well.'
ift['skip'] = [('A pet.', 'On the CHS do-not-bring list.') if x[0] == 'A pet.' else x for x in ift['skip']]
faq = []
for q, a in ift['faq']:
    q = q.replace('UTI Trenton', 'Infinity Flight Group Trenton')
    if q.startswith('Where do'):
        a = ('Infinity Flight Group has partnered with Collegiate Housing Services. CHS says shared housing is its most popular option at Infinity Flight Group in Trenton: a furnished apartment shared with other students, '
             'in locations CHS says are close to campus, shopping and public transit. Students who want their own place can use CHS Independent Housing, and Infinity also lists referral housing, with a direct lease with the landlord.')
    if q.startswith('How much is housing'):
        a = ('On November 29, 2026, the CHS Trenton page listed a shared bedroom at $1039 (Basic) or $1199 (Moderate) and a private bedroom at $2079 (Basic) or $2299 (Moderate), with no billing period shown next to the prices. '
             'Infinity\'s own housing page, read the same day, says shared housing starts at $749/month; that matches a 2024 CHS pricing guide, so check current prices with CHS when you apply. '
             'CHS says the housing payment covers a basic furniture package and utilities up to a generous allowance. ' + FEES)
    if q.startswith('Is the apartment furnished'):
        a = ('Yes. CHS says apartments typically include living room, dining room and bedroom furniture, twin beds, and heat and air conditioning with budgeted utility costs. '
             'Infinity lists furniture and utilities as provided. You bring linens, cookware, food, clothes and cleaning supplies.')
    if q.startswith('How many roommates'):
        a = ('The CHS Trenton page says shared housing comes in two bedroom apartments with two to four occupants and three bedroom apartments with three to six. '
             'Another part of the same page says two bedroom apartments are typically shared by three or four students and three and four bedroom apartments by four to six. '
             'Shared bedrooms hold two students, and private bedrooms have limited availability.')
    if q.startswith('Can you bring a pet'):
        a = "Not to CHS shared housing, where animals are on the do-not-bring list. Infinity's housing page does not mention pets, so ask CHS before you plan around one."
    faq.append((q, a))
ift['faq'] = faq
ift['trustnote'] = ('The CHS suggested items page lists toaster ovens under both what to bring and what not to bring.'
                   ' On November 29, 2026, Infinity\'s housing page listed shared housing "starting at $749/month" and the CHS Trenton page listed $1039 and $1199 for a shared bedroom; the $749 matches a CHS pricing guide with rates good from 7/1/24 thru 10/31/24, so both are shown.'
                   ' CHS shows no billing period next to its Trenton prices; the same page talks about your monthly housing payment, so confirm the billing period when you apply.'
                   ' The CHS Trenton page also shows "No properties available at this time, please modify your selection," so ask CHS which communities are open.'
                   ' The CHS Trenton page gives two occupancy ranges, and says shared apartments have two bedrooms minimum and three maximum while also mentioning three and four bedroom apartments, so the versions are shown together.'
                   ' Infinity\'s housing page marks "Furniture & Utilities Provided" with an asterisk but gives no footnote.'
                   " Infinity's pages list its programs but no class start dates, so none are shown.")
ift['sources'] = [('Infinity Flight Group: Collegiate Housing', IFH),
                 ('Collegiate Housing Services: Infinity Flight Group Trenton housing', IFC)] + ift['sources'][2:] + [
                 ('Infinity Flight Group: home page', 'https://infinityflightgroup.com/'),
                 ('Infinity Flight Group: FAST/FLEX TRACK', 'https://infinityflightgroup.com/fast-track/'),
                 ('Infinity Flight Group: non-degree programs', 'https://infinityflightgroup.com/non-degree-program/'),
                 ('Collegiate Housing Services: Trenton pricing guide, rates good 7/1/24 thru 10/31/24', IFPDF)]
ift['checked'] = 'November 29, 2026'
ift['costhead'] = 'What it costs'
ALL.append(ift)

# Tulsa Welding School, Phoenix campus (formerly The Refrigeration School). Facts checked November 29, 2026 against TWS's student housing
# and Phoenix campus pages, the CHS TWS Phoenix page, the CHS suggested items and FAQ pages, and Wikipedia's climate table for Phoenix Int'l.
# Needs 'tws-phoenix': 'az' added to TRADE_STATES. CHS lists a $200 program service fee here, not the $180 that campus() writes.
TWPC = 'https://www.tws.edu/campus/phoenix/'
CHSPX = 'https://www.housingservices.com/tws/tws-phx/'
WEATHER['tws-phoenix'] = ('Phoenix', "Phoenix International Airport", 67.6, 46.0, 106.5, 7.22, None, W + 'Phoenix,_Arizona', True,
    'NOAA 1991 to 2020 normals from the Phoenix Int\'l table in <a href="%sPhoenix,_Arizona">Wikipedia\'s article on Phoenix</a>, the table used here for Phoenix. The table has no snowfall row' % W)
TWPP = 'a shared bedroom at $719 to $949 a month and a private bedroom at $1,199 to $1,499 a month, depending on the category'
twp = campus('Phoenix', 'Arizona', 'tws-phoenix', TWSH, CHSPX,
     [('Budget', 'Not listed', 'Not listed'), ('Basic', '$719', '$1,199'), ('Moderate', '$819', '$1,399'), ('Premium', '$949', '$1,499'), ('Premium Plus', 'Not listed', 'Not listed')],
     TWPP,
     'CHS says its locations are close to campus, shopping and public transit. TWS says the campus sits just off I-10 near the US-60 and Loop 202 interchange. Neither TWS nor CHS says anything about parking, so ask before you move.',
     'Neither TWS nor CHS says. CHS says its locations are close to campus, shopping and public transit, and TWS says apartments are typically within 10 miles of campus, which sits just off I-10 near the US-60 and Loop 202 interchange. Ask about the commute from your apartment before you sign.',
     ['UTI Avondale', 'TWS Dallas', 'TWS Houston', 'TWS Tulsa', 'TWS Atlanta'], checked='November 29, 2026')
twp = swap(twp, 'UTI Phoenix', 'TWS Phoenix')
twp.update(short='TWS Phoenix', name='Tulsa Welding School Phoenix')
twp['metadesc'] = 'The Tulsa Welding School Phoenix packing list: what a CHS student apartment near the Phoenix campus includes, what to bring for the desert heat, what is not allowed, and what student housing costs.'
twp['lede'] = 'Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where students at the Tulsa Welding School Phoenix campus live. The campus was formerly The Refrigeration School.'
twp['facts'] = [('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services, typically within 10 miles of campus.'),
         ('Bed size', 'Twin', 'Standard twin sheets, not the Twin XL that dorms use.'),
         ('Already there', 'Furniture, heat and A/C', 'Living room, dining room and bedroom furniture, with a utility allowance.'),
         ('You bring', 'Linens, cookware, food', 'Plus clothes and cleaning supplies.'),
         ('Roommates', 'Two to a shared bedroom', 'No apartment has a private bathroom.'),
         ('Programs', 'Welding, refrigeration, electrical', 'TWS lists each as a 7 month program here, plus electro-mechanical at 10 months.'),
         ('Next class starts', 'Jan 11 and Feb 15, 2027', 'The dates TWS lists for welding, HVAC/R and electrical.')]
twp['factnote'] = 'CHS says amenities generally include A/C, a dishwasher and on-site laundry, and the communities typically have clubhouses, pools or gyms. CHS does not say whether internet is included, so ask before you sign.'
twp['chslead'] = "Tulsa Welding School partners with Collegiate Housing Services to house students at its Phoenix campus. If you are moving to Phoenix on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why."
twp['why'] = [('One payment covers it', 'TWS says the payment covers rent, furniture, basic utilities and roommate coordination. In a Phoenix summer, not splitting a power bill matters.'),
       ('Your lease is yours alone', 'Every student signs an individual lease, so your housing cost is not affected by your roommates.'),
       ('The lease fits your program', 'CHS says the lease complements your training term and allows transfers.'),
       ('It is furnished before you get there', 'Living room, dining room and bedroom furniture, with twin beds. You carry in bags, not a mattress.'),
       ('Roommates are matched for you', 'CHS coordinates roommates by lifestyle preferences.'),
       ('No security deposit with a guarantor', 'CHS does not require one when you have an approved lease guarantor.'),
       ('Pools are common', 'CHS says its communities typically have on-site laundry, clubhouses, pools or gyms. In Phoenix, a pool earns its keep.'),
       ('There is someone to call', 'CHS has Resident Assistants in most markets, and the number below reaches CHS.')]
twp['versus'] = 'The other route is CHS independent housing, which CHS says lets you live on your own or with roommates. Animals are on the CHS do-not-bring list, so ask about independent housing if you are bringing a pet.'
twp['pricenote'] = ('As listed on November 29, 2026. CHS places students by price category, not by a specific apartment community, and you pick your top three categories on the application. '
                    'CHS lists no Budget or Premium Plus price for this campus. There is also a $50 application fee, which is not refundable, and a $200 program service fee, which is refundable up to 30 days before your originally scheduled move-in.')
twp['know'] = ['No apartment has a private bathroom. A private bedroom is the only private space, and those are limited.',
        'Pets are on the CHS do-not-bring list. If you are bringing one, ask CHS about independent housing.',
        'Neither TWS nor CHS says anything about parking. CHS says its locations are close to public transit.',
        'Placement priority goes by the date you apply and pay the program service fee, so earlier is better.',
        'No smoking or vaping inside any CHS apartment. Some communities ban it outdoors too.',
        'CHS does not say whether internet is included. Ask.']
for r in twp['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list.'
twp['chips'] = ['Air fryer', 'Toaster oven', 'Pets', 'Extension cord', 'Grill']
twp['listnote'] = 'Built from the CHS suggested items list, plus a section for the desert sun. For shared things like a vacuum or a TV, see what your roommates bring before you buy.'
twp_sun = ('Desert sun', [('Big insulated water bottle', 'Average highs run above 100 degrees from June through August. Ice water that stays cold through a shop day is worth it.', '40 oz insulated bottle'),
                          ('Sunscreen and sunglasses', 'Phoenix gets about 7 inches of rain a year, so expect sun most days.'),
                          ('A hat with a brim', 'For the walk from the parking lot or the bus stop.'),
                          ('Windshield sunshade', 'If you drive, a car parked in July gets too hot to touch.', 'Foldable windshield sunshade'),
                          ('Light, breathable clothes and one hoodie', 'Lows from December to February average in the mid to upper 40s.')])
lst = []
for gname, items in twp['list']:
    if gname == 'Kitchen':
        items = [('Crock-Pot or air fryer (optional)', 'Both are on the CHS list. Neither heats up the kitchen like an oven in August.', 'Small air fryer') if it[0].startswith('Crock') else it for it in items]
    lst.append((gname, items))
    if gname == 'Bedroom': lst.append(twp_sun)
twp['list'] = lst
twp['skip'] = [('A pet.', 'On the CHS do-not-bring list.') if x[0] == 'A pet.' else x for x in twp['skip']] + [('A space heater.', 'On the do-not-bring list, and heat comes with the apartment.')]
faq = []
for q, a in twp['faq']:
    if q.startswith('Where do'): q, a = 'Where do TWS Phoenix students live?', 'Tulsa Welding School works with Collegiate Housing Services. Students who move on their own can choose CHS shared housing, a furnished apartment shared with other students, typically within 10 miles of the Phoenix campus.'
    if q.startswith('How much is housing'): a = 'On November 29, 2026, CHS listed %s. That covers rent, furniture and a utility allowance. There is also a $50 application fee and a $200 program service fee.' % TWPP
    if q.startswith('How many roommates'): a = 'TWS says most apartments house four students in a two-bedroom, two-bathroom layout. CHS says a two-bedroom holds two to four students and a three-bedroom holds three to six, and another part of the same CHS page says three to four and four to six. Shared bedrooms hold two students.'
    if q.startswith('Can you bring a pet'): a = 'Not to CHS shared housing, where animals are on the do-not-bring list. Ask CHS about independent housing if you are bringing a pet.'
    faq.append((q, a))
    if q.startswith('How many roommates'):
        faq.append(('How hot does it get in Phoenix?', 'Very. Average highs are 104 to 107 degrees in June, July and August. Winters are mild, with January highs in the upper 60s and lows in the mid 40s.'))
twp['faq'] = faq
twp['trustnote'] = ("CHS lists a $200 program service fee for this campus, and that is the figure shown here. "
                    "CHS's Phoenix page says both that you can pick up to five price categories and that you must pick your top three. "
                    "The same CHS page says shared apartments have two bedrooms minimum and three maximum, but also mentions three and four bedroom apartments. "
                    "The CHS suggested items page lists toaster ovens under both what to bring and what not to bring.")
twp['sources'] = [('Tulsa Welding School: student housing assistance', TWSH), ('Collegiate Housing Services: Tulsa Welding School Phoenix housing', CHSPX),
                  ('Collegiate Housing Services: suggested items to bring', CHSL), ('Collegiate Housing Services: FAQ', 'https://www.housingservices.com/faq/'),
                  ('Tulsa Welding School: Phoenix campus', TWPC)]
twp['checked'] = 'November 29, 2026'
ALL.append(twp)

# UTI Phoenix (formerly Motorcycle Mechanics Institute, MMI), UTI's motorcycle campus at 10695 West Pierce Street, Suite 200, Avondale, AZ.
# UTI Avondale is Suite 100 at the same street address. UTI gives this campus its own campus page and its own housing page, and CHS
# calls it "Universal Technical Institute - MOTO - Avondale, AZ" with the same prices and communities as UTI Avondale.
# Facts checked November 29, 2026 against UTI's Phoenix housing and campus pages, the CHS UTI MOTO page, the CHS suggested items and FAQ pages,
# and Wikipedia's climate table for Avondale (the same table the Avondale block uses). Needs 'uti-phoenix': 'az' added to TRADE_STATES.
UPXH = 'https://www.uti.edu/support-services/housing-assistance/phoenix-student-housing'
UPXC = 'https://www.housingservices.com/uti/phoenix/'
UPXP = 'a shared bedroom at $799 to $919 a month and a private bedroom at $1,229 to $1,469 a month, depending on the category'
WEATHER['uti-phoenix'] = ('Avondale', 'Avondale', 65, 42, 105, 8.9, None, W + 'Avondale,_AZ', True,
    'Monthly averages from <a href="%sAvondale,_AZ">Wikipedia\'s climate table for Avondale</a>, the table used here for Avondale, where the campus is. The table names no station. These are not NOAA normals' % W)
upx = campus('Phoenix', 'Arizona', 'uti-phoenix', UPXH, UPXC,
     [('Budget', '$799', '$1,229'), ('Basic', '$849', '$1,349'), ('Moderate', '$899', '$1,429'), ('Premium', '$919', '$1,469'), ('Premium Plus', 'Not listed', 'Not listed')],
     UPXP,
     'UTI says Valley Metro Transit offers a variety of public transportation options. Students without a car typically bike, walk or use Uber, Lyft or a taxi, and the school keeps a carpool list divided by the cities students live in.',
     'Not always. UTI says Valley Metro Transit offers a variety of public transportation options, and students without a car typically bike, walk or use car services like Uber, Lyft or a taxi. The school keeps a carpool list of students willing to ride-share, divided by the cities they live in. Ask about the commute from your apartment before you sign.',
     ['UTI Avondale', 'UTI Houston', 'UTI Dallas', 'UTI Mooresville', 'TWS Atlanta'], checked='November 29, 2026')
upx['metadesc'] = 'The UTI Phoenix packing list: what a CHS student apartment near the motorcycle campus in Avondale includes, what to bring for the desert heat, what is not allowed, and what student housing costs each month.'
upx['lede'] = 'Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where UTI Phoenix students live. UTI Phoenix, formerly Motorcycle Mechanics Institute (MMI), is the motorcycle campus, and its address is on West Pierce Street in Avondale.'
upx['facts'] = [('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services, typically within 10 miles of campus.'),
         ('Bed size', 'Twin', 'Standard twin sheets, not the Twin XL that dorms use.'),
         ('Already there', 'Furniture, heat and A/C', 'Living room, dining room and bedroom furniture, with a utility allowance.'),
         ('You bring', 'Linens, cookware, food', 'Plus clothes and cleaning supplies.'),
         ('Roommates', 'Two to a shared bedroom', 'No apartment has a private bathroom.'),
         ('Campus', 'Avondale, Arizona', '10695 West Pierce Street, Suite 200. UTI Avondale is Suite 100 at the same street address.'),
         ('Programs', 'Motorcycle and powersports', 'Plus manufacturer-specific advanced technician training.'),
         ('Tools', 'Mostly provided by UTI', 'Some programs may need a digital multimeter.'),
         ('Next class starts', 'Jan 4 and Feb 15, 2027', 'The 2027 dates UTI lists for this campus.')]
upx['factnote'] = 'CHS says most apartments have a dishwasher and full-size appliances, and the communities typically have on-site laundry, and often a pool or a gym. CHS does not say whether internet is included, so ask before you sign.'
upx['chslead'] = "UTI Phoenix's Student Services team works with Collegiate Housing Services to house students. If you are moving to the Phoenix area on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why."
upx['why'] = [('One payment covers it', 'Rent, furniture, a basic utility allowance and roommate matching are all in one monthly payment. In a desert summer, not splitting a power bill matters.'),
       ('Your lease is yours alone', 'Every student signs an individual lease, so your price is locked in and a roommate moving out does not change it.'),
       ('The lease ends when school does', 'UTI and CHS both say the lease can be tailored to your graduation date.'),
       ('It is furnished before you get there', 'Living room, dining room and bedroom furniture, with twin beds. You carry in bags, not a mattress.'),
       ('Roommates are matched for you', 'Matching is part of the program. Friends can apply together by listing each other on their applications.'),
       ('No security deposit with a guarantor', 'CHS does not require one when you have an approved lease guarantor.'),
       ('Pools are common', 'CHS says its communities typically have on-site laundry, clubhouses, pools or gyms. In the desert, a pool earns its keep.'),
       ('There is someone to call', 'UTI lists CHS as the housing contact for this campus, at the number below, and CHS has Resident Assistants in most markets.')]
upx['versus'] = 'The other route is independent housing: an apartment of your own or a rented room. UTI says that, except for rooms for rent, it tends to be more expensive and typically requires good credit or a cosigner. It is the better fit if you are bringing family or a pet, and CHS helps with that search too.'
upx['pricenote'] = ('As listed on November 29, 2026. CHS places students by price category, not by a specific apartment community, you pick your top three categories on the application, and CHS says categories tend to expire each quarter. '
                    'CHS lists no Premium Plus price for this campus. There is also a $50 application fee, which is not refundable, and a $180 program service fee, which is refundable up to 30 days before your originally scheduled move-in.')
upx['know'] = [k.replace('Pets are not allowed in shared housing. If you are bringing one, ask CHS about independent housing.', 'Pets are on the CHS do-not-bring list. UTI points students relocating with pets to independent housing.') for k in upx['know']]
for r in upx['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list. UTI points students relocating with pets to independent housing.'
    if r[2] == 'Vacuum': r[3] = 'On the suggested list. One per apartment is enough, so check with your roommates.'
upx['chips'] = ['Air fryer', 'Toaster oven', 'Pets', 'Extension cord', 'Grill']
upx['listnote'] = 'Built from the CHS suggested items list, plus a section for the desert sun. For shared things like a vacuum or a TV, see what your roommates bring before you buy.'
upx_sun = ('Desert sun', [('Big insulated water bottle', 'Summer highs average over 100 degrees. Ice water that stays cold through a shop day is worth it.', '40 oz insulated bottle'),
                          ('Sunscreen and sunglasses', 'Avondale gets about 9 inches of rain a year, so expect sun most days.'),
                          ('A hat with a brim', 'For the walk from the parking lot or the bus stop.'),
                          ('Windshield sunshade', 'If you drive, a car parked in July gets too hot to touch.', 'Foldable windshield sunshade'),
                          ('Light, breathable clothes and one hoodie', 'Mornings from December to February average in the low to mid 40s.')])
lst = []
for gname, items in upx['list']:
    if gname.startswith('Power'):
        items = items[:4] + [('Digital multimeter, if your program needs one', 'UTI provides most tools and equipment. Ask your program before you buy.')] + items[4:]
    if gname == 'Kitchen':
        items = [('Crock-Pot or air fryer (optional)', 'Both are on the CHS list. Neither heats up the kitchen like an oven in August.', 'Small air fryer') if it[0].startswith('Crock') else it for it in items]
    lst.append((gname, items))
    if gname == 'Bedroom': lst.append(upx_sun)
upx['list'] = lst
upx['skip'] = [('A pet.', 'On the CHS do-not-bring list.') if x[0] == 'A pet.' else x for x in upx['skip']] + [('A space heater.', 'On the do-not-bring list, and heat comes with the apartment.'), ('A full tool chest.', 'UTI provides most of the tools and equipment for training.')]
faq = []
for q, a in upx['faq']:
    if q.startswith('Where do'): a = 'UTI Phoenix works with Collegiate Housing Services. Students moving to the area by themselves can choose CHS shared housing, a furnished full-size apartment shared with other students, typically within 10 miles of campus. Students who want their own place, or who are relocating with family or pets, can use CHS independent housing.'
    if q.startswith('How many roommates'): a = 'UTI does not say for this campus. CHS says a two-bedroom holds two to four students and a three-bedroom holds three to six. Another part of the same CHS page says two-bedrooms are typically shared by three or four students and three and four bedroom apartments by four to six. Shared bedrooms hold two students.'
    if q.startswith('Do you need a car'): q = 'Do you need a car at UTI Phoenix?'
    if q.startswith('Can you bring a pet'): a = 'Not to CHS shared housing, where animals are on the do-not-bring list. UTI suggests independent housing for students relocating with pets, and CHS can help with that search.'
    faq.append((q, a))
    if q.startswith('How many roommates'):
        faq.append(('How hot does it get in Avondale?', 'Very. Average highs are 103 to 105 degrees in June, July and August, and they stay at or above 100 all summer. Winters are mild, with highs in the mid 60s and lows in the low 40s.'))
        faq.append(('Do you need your own tools?', 'UTI says it provides access to the majority of industry-standard tools and equipment needed for your training. Some programs may require the additional purchase of a digital multimeter.'))
upx['faq'] = faq
upx['trustnote'] = ("The CHS suggested items page lists toaster ovens under both what to bring and what not to bring."
                    " UTI's Phoenix housing page names Collegiate Housing Services in its text, but its page description names Compass Rose. CHS calls this campus UTI MOTO, in Avondale."
                    " CHS's page says both that you can pick up to five price categories and that you must pick your top three."
                    " The same CHS page says shared apartments have two bedrooms minimum and three maximum, but also mentions three and four bedroom apartments."
                    " UTI's Phoenix housing page lists nearby cities with distances from campus, such as Glendale at 5 miles and Tempe at 30. We could not confirm those against the campus's Avondale address, so they are left out here.")
upx['sources'] = upx['sources'] + [('UTI: Phoenix campus', 'https://www.uti.edu/locations/arizona/phoenix')]
upx['checked'] = 'November 29, 2026'
ALL.append(upx)

# UTI Long Beach (California). Facts checked December 1, 2026 against UTI's Long Beach housing assistance page, UTI's Long Beach campus pages,
# UTI's Long Beach housing overview on utigo.uti.edu, the CHS UTI Long Beach page, the CHS suggested items and FAQ pages, and Wikipedia's
# climate table for Long Beach (Long Beach Airport). Needs 'uti-long-beach': 'ca' added to TRADE_STATES.
# The CHS Long Beach page returned server errors on several tries and was read on the fourth try. It lists two communities, both in the
# Moderate shared bedroom group at $1359, then "No properties available at this time", and no other category or private bedroom price.
# CHS gives $50 and $180 fees here, which match what campus() writes. UTI's Long Beach campus page listed only July and August 2026 start
# dates when read on December 1, 2026, so no start dates are shown. UTI's housing page lists nearby cities with distances; they are left out.
WEATHER['uti-long-beach'] = ('Long Beach', 'Long Beach Airport', 67.4, 46.9, 81.4, 12.02, None, W + 'Long_Beach,_California', True,
    '1991 to 2020 normals from the Long Beach Airport table in <a href="%sLong_Beach,_California">Wikipedia\'s article on Long Beach</a>, the table used here for Long Beach. The table has no snowfall row' % W)
ULBH = 'https://www.uti.edu/support-services/housing-assistance/long-beach-student-housing'
ULBC = 'https://www.housingservices.com/uti/long-beach-ca/'
ULBG = 'https://utigo.uti.edu/visitor/housing_assistance/_/long_beach_ca_24'
ulb = campus('Long Beach', 'California', 'uti-long-beach', ULBH, ULBC,
     [('Budget', 'Not listed', 'Not listed'), ('Basic', 'Not listed', 'Not listed'), ('Moderate', '$1,359', 'Not listed'), ('Premium', 'Not listed', 'Not listed'), ('Premium Plus', 'Not listed', 'Not listed')],
     'a shared bedroom at $1,359 in the Moderate category, with no billing period shown next to the price. No other category and no private bedroom price was listed',
     'UTI says Long Beach Transit runs about 38 bus routes through Long Beach, Signal Hill and Lakewood, with a bus stop near campus, and that many students bike. UTI does not mention parking.',
     'Not always. UTI says Long Beach Transit provides about 38 bus routes throughout Long Beach, Signal Hill and Lakewood, that there is a bus stop near campus, and that many students bike to school because Long Beach is a bicycle-friendly city. UTI does not mention parking or a carpool list. Ask about the commute from your apartment before you sign.',
     ['UTI Avondale', 'UTI Phoenix', 'UTI Houston', 'UTI Mooresville', 'Tulsa Welding School'], checked='December 1, 2026')
ulb['metadesc'] = 'The UTI Long Beach packing list: what a CHS student apartment near the Long Beach, California campus includes, what to bring, what is not allowed, and what CHS lists for student housing.'
ulb['lede'] = ('Trade school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where UTI Long Beach students live. '
               'UTI says Long Beach sits between Los Angeles and Orange County, and it barely rains here, about 12 inches a year.')
ulb['facts'] = [('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services, typically within 10 miles of campus.') if f[0] == 'Housing' else f for f in ulb['facts']]
ulb['facts'] += [('Programs', 'Auto, diesel, welding, aviation and more', 'Also auto body, HVACR, and electrical, electronics, industrial and robotics programs, per UTI.'),
                 ('Campus', 'East Conant Street', '4175 East Conant Street, Long Beach. UTI says a bus stop is near campus.')]
ulb['factnote'] = 'CHS says most apartments include dishwashers and full-size appliances, and lists on-site laundry, clubhouses, pools or exercise facilities among typical community features. CHS does not say whether internet is included, so ask before you sign.'
ulb['chslead'] = "At the Long Beach campus, UTI's Student Services team teams with Collegiate Housing Services to help students who need housing. If you are moving to Long Beach on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why."
ULBWHY = {'One payment covers it': 'UTI says apartment rent, furniture, basic utilities and roommate matching are all included in your monthly housing payment. There is no power bill to split and no couch to buy.',
          'Your lease is yours alone': 'UTI says all students are on individual leases, which locks in pricing that is not affected by roommates.',
          'Roommates are sorted for you': 'CHS coordinates roommates by lifestyle preferences, and friends can apply together by listing each other on their applications. UTI says some CHS arrangements allow private rooms or 21-and-older options.',
          'There is someone to call': 'UTI lists a Long Beach housing coordinator at the number below, which is also the CHS number, and CHS has Resident Assistants in most markets.'}
ulb['why'] = [(w[0], ULBWHY.get(w[0], w[1])) for w in ulb['why']]
ulb['versus'] = ('The other route is independent housing: an apartment of your own or a rented room. UTI says it tends to be more expensive, so budget before you arrive. '
                 'It is the better fit if you are bringing someone with you or a pet, and CHS can help with that search too.')
ulb['pricenote'] = ('As listed on December 1, 2026. CHS shows no billing period next to this price. The CHS Long Beach page lists two apartment communities, both in the Moderate shared bedroom category at $1359, '
                    'then the message "No properties available at this time, please modify your selection." It lists no Budget, Basic, Premium or Premium Plus price and no private bedroom price, so ask CHS which categories are open. '
                    'CHS places students by price category, not by a specific apartment community, you pick your top three categories on the application, and CHS says categories tend to expire each quarter. '
                    'There is also a $50 application fee, which is not refundable, and a $180 program service fee, which is refundable up to 30 days before your originally scheduled move-in.')
ULBKNOW = []
for k in ulb['know']:
    if k.startswith('Pets are not allowed'): k = 'Pets are on the CHS do-not-bring list. UTI points students bringing pets to independent housing.'
    if k.startswith('Placement goes by'): k = 'Placement priority goes by the date you apply and pay the program service fee, so earlier is better.'
    ULBKNOW.append(k)
ulb['know'] = ['On December 1, 2026, the CHS Long Beach page listed only the Moderate shared bedroom category and also showed "No properties available at this time." Ask CHS what is open for your class start.'] + ULBKNOW
for r in ulb['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list. UTI points students bringing pets to independent housing.'
ulb['skip'] = [('A pet.', 'On the CHS do-not-bring list.') if x[0] == 'A pet.' else x for x in ulb['skip']]
faq = []
for q, a in ulb['faq']:
    if q.startswith('Where do'): a = ("UTI Long Beach's Student Services team works with Collegiate Housing Services. CHS offers shared housing, a furnished full-size apartment shared with other students, which UTI says is typically within 10 miles of campus. "
                                     'Students who want their own place, or who are bringing someone with them or a pet, can use independent housing, and CHS can help with that search too.')
    if q.startswith('How much is housing'): a = ('On December 1, 2026, the CHS Long Beach page listed a shared bedroom at $1359 in the Moderate category, with no billing period shown next to the price, and no other category or private bedroom price. '
                                                 'UTI says rent, furniture, basic utilities and roommate matching are all included in your monthly housing payment. There is also a $50 application fee and a $180 program service fee.')
    if q.startswith('How many roommates'): a = ('UTI says the typical setup is four students in a two-bedroom apartment. The CHS FAQ says a two-bedroom holds two to four students and a three-bedroom holds three to six. '
                                                'The CHS Long Beach page says two-bedrooms are typically shared by three or four students and three and four bedroom apartments by four to six. Shared bedrooms hold two students.')
    if q.startswith('Do you need a car'): q = 'Do you need a car in Long Beach?'
    if q.startswith('Can you bring a pet'): a = 'Not to CHS shared housing, where animals are on the do-not-bring list. UTI suggests independent housing for students bringing pets, and CHS can help with that search.'
    faq.append((q, a))
ulb['faq'] = faq
ulb['trustnote'] += (' CHS shows no billing period next to its Long Beach price; the same page talks about your monthly housing payment, so confirm the billing period when you apply.'
                     ' The CHS Long Beach page lists two communities in one category and also shows "No properties available at this time," so ask CHS which are open.'
                     ' The same page says shared apartments have two bedrooms minimum and three maximum, but also mentions three and four bedroom apartments.'
                     ' The CHS Long Beach page returned server errors on several tries before it could be read on December 1, 2026.'
                     " UTI's Long Beach campus page listed only July and August 2026 start dates when we checked, so no class start dates are shown."
                     " UTI's two Long Beach housing pages describe the buses slightly differently (about 38 routes with a stop near campus, and more than 30 routes with a stop less than a 15-minute walk away); the housing assistance page's version is used.")
ulb['sources'] = ulb['sources'] + [('UTI: Long Beach campus', 'https://www.uti.edu/locations/california/long-beach/uti-long-beach-campus'),
                                   ('UTI: Long Beach housing overview', ULBG)]
ulb['checked'] = 'December 1, 2026'
ulb['costhead'] = 'What it costs'
ALL.append(ulb)

# Westcliff University, Irvine, California. Facts checked December 1, 2026 against Westcliff's student housing page, its Irvine campus page,
# its 2026 housing resources guide, the CHS housing proposal that Westcliff's housing page links as "View Services & Pricing", the CHS WCU Irvine
# page that Westcliff links as its application, the CHS suggested items and FAQ pages, and Wikipedia's climate table for Irvine (Irvine Ranch).
# Needs 'westcliff-university': 'ca' added to TRADE_STATES. Westcliff's housing page spells the partner three different ways; the page uses the
# correct name, Collegiate Housing Services, and does not quote the misspellings. CHS gives a $200 program service fee here, not the $180 the
# helper writes, so every fee line is overridden. The CHS proposal PDF shows no date; its file name says 2026-27.
# Westcliff is a university, not a trade school. The template hard-codes the trade school track label, tagline and a few trade school phrases,
# so tpage() is wrapped once, below, to apply a page's own 'swaps' list. Pages without 'swaps' render exactly as before.
if not getattr(tpage, 'wcf_wrapped', False):
    wcf_tpage0 = tpage
    def tpage(s):
        out = wcf_tpage0(s)
        for a, b in s.get('swaps', []):
            assert a in out, a
            out = out.replace(a, b)
        return out
    tpage.wcf_wrapped = True
WEATHER['westcliff-university'] = ('Irvine', 'Irvine Ranch', 69.0, 48.6, 88.1, 13.06, None, W + 'Irvine,_California', True,
    '1991 to 2020 normals from the Irvine Ranch table in <a href="%sIrvine,_California">Wikipedia\'s article on Irvine</a>, the table used here for Irvine. The table has no snowfall row' % W)
WCFH = 'https://westcliff.edu/life-at-westcliff/housing'
WCFC = 'https://www.housingservices.com/wcu/wcu-irv/'
WCFPDF = 'https://www.westcliff.edu/wp-content/uploads/2026/10/CHS-Presentation-2026-27-WCAG.pdf'
WCFCAMP = 'https://westcliff.edu/campus/irvine/'
WCFGUIDE = 'https://www.westcliff.edu/wp-content/uploads/2026/07/Westcliff-Universitys-Housing-Resources-2026.pdf'
WCFFEES = ('There is also a $50 application fee, which is not refundable, and a $200 program service fee, '
           'which is refundable up to 30 days before your originally scheduled move-in date.')
WCFP = ('a shared bedroom at $1,235 to $1,715 a month, depending on the category and apartment size, and a private bedroom at $2,425 to $3,095 a month. '
        'CHS shows no billing period next to the prices on its page; the CHS proposal that Westcliff links labels its own prices as per student monthly rates')
NOT_RESP = 'The university is not responsible for housing transactions and encourages you to research thoroughly before committing to any agreement.'
wcf = campus('Irvine', 'California', 'westcliff-university', WCFH, WCFC,
     [('Budget', '$1,385 (2BR)', 'Not listed'), ('Basic', '$1,555 (2BR), $1,235 (3BR)', '$2,425 (3BR)'), ('Moderate', '$1,715 (2BR), $1,395 (3BR)', '$2,775 (2BR)'),
      ('Premium', 'Not listed', '$3,095 (2BR)'), ('Premium Plus', 'Not listed', 'Not listed')],
     WCFP,
     'CHS says its locations are close to campus, shopping and public transit, and its Westcliff proposal says the communities are 0.3 to 11.3 miles from campus, 3.3 miles on average. Neither Westcliff nor CHS says anything about parking.',
     'Neither Westcliff nor CHS says. CHS says its locations are close to campus, shopping and public transit, and its Westcliff proposal says the communities are 0.3 to 11.3 miles from campus, averaging 3.3 miles. Westcliff\'s pages do not mention parking, buses or shuttles for the Irvine campus. Ask about the commute from your apartment before you sign.',
     ['UTI Long Beach', 'UTI Avondale', 'UTI Phoenix', 'Escoffier', 'Tulsa Welding School'], checked='December 1, 2026')
wcf = swap(wcf, 'UTI Irvine', 'Westcliff University')
wcf.update(short='Westcliff University', name='Westcliff University')
wcf['metadesc'] = 'The Westcliff University packing list: what a CHS student apartment near the Irvine campus includes, what to bring, what is not allowed, and what CHS lists for student housing.'
wcf['lede'] = ('Westcliff does not offer on-campus housing, so student housing here is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, '
               'and where Westcliff University students in Irvine live. Westcliff calls Irvine its main campus.')
WCFFACT = {'Housing': ('Housing', 'Furnished shared apartments', 'Run by Collegiate Housing Services, 0.3 to 11.3 miles from campus, per CHS.')}
wcf['facts'] = [WCFFACT.get(f[0], f) for f in wcf['facts']]
wcf['facts'] += [('Lease', '11 months', 'Westcliff and CHS both describe 11-month leases. CHS says the lease can be tailored to your graduation date.'),
                 ('Campus', 'Von Karman Ave, Irvine', '17877 Von Karman Ave, 4th Floor. Westcliff calls Irvine its main campus.'),
                 ('Programs', 'Business, technology, education', "Bachelor's, master's and doctoral degrees and certificates, in three colleges at the Irvine campus.")]
wcf['factnote'] = ('CHS says most apartments include dishwashers and full-size appliances, and that communities typically have on-site laundry. '
                   'The CHS page does not mention internet; the CHS proposal that Westcliff links says Wi-Fi may be added for an additional $120 per unit, split evenly between roommates, so ask before you sign.')
wcf['chslead'] = ('Westcliff University partners with Collegiate Housing Services for student housing near its Irvine campus, open to domestic and international students alike. '
                  'If you are moving to Irvine on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why.')
wcf['why'] = [('One payment covers it', 'CHS says your monthly price includes apartment rent, furnishings and budgeted utilities: electric, gas, water, sewer and trash, up to a monthly allowance. There is no power bill to split and no couch to buy.'),
              ('Your lease is yours alone', 'Every student signs an individual CHS lease, and CHS says the monthly price includes roommate nonpayment protection.'),
              ('The lease fits your program', 'Westcliff and CHS both describe 11-month leases, and CHS says a shorter program can get a lease that matches it.'),
              ('It is close to campus', 'CHS says its Westcliff communities are 0.3 to 11.3 miles from campus, 3.3 miles on average.'),
              ('It is furnished before you get there', 'Living room, dining room and bedroom furniture, with twin beds. You carry in bags, not a mattress.'),
              ('Roommates are matched for you', 'Westcliff says you pick a room and a number of roommates that match your criteria, and CHS coordinates roommates by lifestyle preferences.'),
              ('International students are welcome', 'Westcliff says the service is open to domestic and international students alike, and CHS says international and military applicants are accepted without a credit deposit or guarantor.'),
              ('There is someone to call', 'CHS lists the number below and has Resident Assistants in most markets.')]
wcf['versus'] = ('The other route is finding a place on your own. Westcliff lists other apartments near campus and roommate sites, and says they are unaffiliated with Westcliff. '
                 "If you go that way, Westcliff says to expect a security deposit, typically one or two months' rent, and to watch for housing scams.")
wcf['pricenote'] = ('As listed on December 1, 2026. CHS shows no billing period next to the prices on its page; the CHS proposal that Westcliff links labels its own prices as per student monthly rates. '
                    'Prices depend on the category and on whether the apartment has two or three bedrooms (2BR or 3BR). The CHS page lists one community at $2524 for a 3BR private bedroom in the Basic category, where the others in that category show $2425, '
                    'and it shows "No properties available at this time, please modify your selection" in one community\'s listing, so ask CHS which are open. '
                    'The undated CHS proposal that Westcliff links lists more prices than the CHS page, including a Budget private bedroom at $1,965 and Premium shared bedrooms at $1,925 (2BR) and $1,625 (3BR); go by what CHS quotes when you apply. '
                    'CHS places students by price category, not by a specific apartment community. ' + WCFFEES +
                    ' CHS may ask for a refundable $250 credit deposit from applicants without an acceptable credit history or a qualified guarantor or co-signer, and it lists a two-month lease cancellation fee.')
WCFKNOW = []
for k in wcf['know']:
    if k.startswith('Pets are not allowed'): k = 'Pets are on the CHS do-not-bring list. Neither Westcliff nor the CHS Westcliff page mentions pets, so ask CHS before you plan around one.'
    if k.startswith('Placement goes by'): k = 'CHS bases placement on the date you pay your program service fee and your school start date, so earlier is better.'
    if k.startswith('CHS does not say whether internet'): k = 'Internet is not included in the price. The CHS proposal says Wi-Fi may be added for $120 per unit, split evenly between roommates.'
    WCFKNOW.append(k)
wcf['know'] = (['Westcliff says: "%s" Take lease and payment questions to CHS.' % NOT_RESP] + WCFKNOW +
               ['CHS lists a two-month lease cancellation fee if you end your lease early.'])
for r in wcf['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list.'
wcf['skip'] = [('A pet.', 'On the CHS do-not-bring list.') if x[0] == 'A pet.' else x for x in wcf['skip']]
faq = []
for q, a in wcf['faq']:
    if q.startswith('Where do'):
        a = ('Westcliff does not offer on-campus housing. It partners with Collegiate Housing Services, which offers furnished apartments shared with other Westcliff students, 0.3 to 11.3 miles from campus per CHS, on 11-month leases. '
             'Westcliff also lists other apartments and roommate sites, which it says are unaffiliated with Westcliff.')
    if q.startswith('How much is housing'):
        a = ('On December 1, 2026, the CHS Westcliff page listed a shared bedroom at $1385 to $1715 in a two-bedroom apartment or $1235 to $1395 in a three-bedroom, '
             'and a private bedroom at $2425 to $3095, depending on the category. The CHS proposal that Westcliff links labels its prices as per student monthly rates. '
             'That covers rent, furniture and a utility allowance. ' + WCFFEES)
    if q.startswith('How many roommates'):
        a = ('The CHS FAQ says a two-bedroom holds two to four students and a three-bedroom holds three to six. The CHS Westcliff page also says two-bedrooms are typically shared by three or four students and three and four bedroom apartments by four to six. '
             'Shared bedrooms hold two students. Westcliff says you can pick a room and a number of roommates that match your criteria.')
    if q.startswith('Can you bring a pet'):
        a = "Not to CHS shared housing, where animals are on the do-not-bring list. Westcliff's housing page does not mention pets, so ask CHS before you plan around one."
    faq.append((q, a))
    if q.startswith('How many roommates'):
        faq.append(('Is Westcliff responsible for your housing?', 'No. Westcliff says: "%s" CHS is the housing partner Westcliff names, so take lease and payment questions to CHS.' % NOT_RESP))
        faq.append(('Can international students live in CHS housing?', 'Yes. Westcliff says the service is open to domestic and international students alike, and CHS says international and military applicants are accepted without a credit deposit or guarantor.'))
wcf['faq'] = faq
wcf['trustnote'] = ('Westcliff says on its housing page: "%s" It also says the other apartments it lists are unaffiliated with Westcliff.' % NOT_RESP +
                    " Westcliff's housing page names its partner in three different ways; the company is Collegiate Housing Services."
                    ' CHS shows no billing period next to its Westcliff prices; the CHS proposal that Westcliff links labels its own prices as per student monthly rates, but that proposal shows no date and lists some prices the CHS page does not, so both are described and the CHS page is used for the table.'
                    ' The CHS Westcliff page lists one Basic 3BR private bedroom at $2524 while the others show $2425, and shows "No properties available at this time" in one listing.'
                    ' The same CHS page gives two occupancy ranges, so both are shown.'
                    ' The CHS suggested items page lists toaster ovens under both what to bring and what not to bring.'
                    " Westcliff's pages do not mention parking or public transit for the Irvine campus, so none is described.")
wcf['sources'] = [('Westcliff University: student housing', WCFH),
                  ('Collegiate Housing Services: Westcliff University Irvine housing', WCFC)] + wcf['sources'][2:] + [
                  ('Collegiate Housing Services: student housing proposal for Westcliff (linked by Westcliff as View Services & Pricing)', WCFPDF),
                  ('Westcliff University: Irvine main campus', WCFCAMP),
                  ("Westcliff University: housing resources 2026", WCFGUIDE)]
wcf['swaps'] = [('<span class="track">Trade school</span>', '<span class="track">University</span>'),
                ('<p class="tagline">We search the internet for student housing information so you don\'t have to.</p>',
                 '<p class="tagline">We search the internet for university housing information so you don\'t have to.</p>'),
                ('Most trade school students drive in with everything in one vehicle, so pack it to carry in two or three trips.',
                 'Whether you drive in or fly in, pack so you can carry everything in two or three trips.'),
                ('That is how we know trade school housing,', 'That is how we know student housing,'),
                ('<h2 id="next-h">More trade schools</h2>', '<h2 id="next-h">More schools</h2>'),
                ('Trade school lists we are building next.', 'School lists we are building next.')]
wcf['checked'] = 'December 1, 2026'
wcf['costhead'] = 'What it costs'
ALL.append(wcf)


# LIFT Academy Galveston (Texas), flight school at Scholes International Airport Galveston. Checked December 7, 2026.
# Read on December 7, 2026: LIFT's "Find the Right Housing at LIFT Academy" post (published October 7, 2024, LIFT's newest housing page;
# it names CHS for "Indianapolis, Galveston or Myrtle Beach"), LIFT's "Which Campus Is Right for You?" post (October 18, 2024),
# LIFT's "Galveston Flight School Offers Cutting-Edge Training" post (November 14, 2024), the CHS suggested items and FAQ pages,
# and Wikipedia's climate table for Galveston (Scholes Int'l, 1991 to 2020 normals). Needs 'lift-galveston': 'tx' added to TRADE_STATES.
# The CHS LIFT Academy Galveston shared housing page (housingservices.com/lift-academy/galveston/shared/) showed a 404 page in a browser on
# December 7, 2026, so it is not linked. The CHS "Landing Page LIFT-GAL" page, read live in a browser the same day, is used instead. It names
# neither LIFT nor Galveston in its text, lists no properties or prices, and gives the $50 and $180 fees that campus() writes, so no fee line
# is overridden. Every price is 'Not listed'.
# LIFT's FAQ page on where LIFT is located came back only as a copy retrieved November 28, 2026; it lists "Galveston, TX (Scholes International
# Airport Galveston)". LIFT's locations page renders with JavaScript and could not be read, so no class start dates are shown.
# LIFT's 2023 housing post (prices and WiFi) does not mention Galveston and is not used here.
WEATHER['lift-galveston'] = ('Galveston', "Scholes International Airport", 63.2, 48.9, 91.3, 47.22, 0.1, W + 'Galveston,_Texas', True,
    'Normals for Scholes International Airport, 1991 to 2020, from <a href="%sGalveston,_Texas">Wikipedia\'s climate table for Galveston</a>' % W)
LGH = 'https://flywithlift.com/life-at-lift/find-the-right-housing-at-lift-academy/'
LGL = 'https://www.housingservices.com/landing-page-lift-gal/'
lg = campus('Galveston', 'Texas', 'lift-galveston', LGH, LGL,
     [('Budget', 'Not listed', 'Not listed'), ('Basic', 'Not listed', 'Not listed'), ('Moderate', 'Not listed', 'Not listed'), ('Premium', 'Not listed', 'Not listed'), ('Premium Plus', 'Not listed', 'Not listed')],
     'no prices and no available properties for Galveston',
     'LIFT does not say whether you need a car in Galveston. LIFT says that with its shared housing you will never have to worry about long commutes, and CHS says its locations are close to campus, shopping and public transit. Ask about the commute from your apartment before you move.',
     'LIFT does not say. Its Galveston and housing pages do not mention transit, parking or cars. LIFT says that with its shared housing you will never have to worry about long commutes, and CHS says its locations are close to campus, shopping and public transit. Ask about the commute from your apartment before you sign.',
     ['LIFT Academy Indianapolis', 'UTI Houston', 'TWS Houston', 'UTI Dallas', 'Escoffier Austin', 'Skyborne Airline Academy'], checked='December 7, 2026')
lg['short'] = 'LIFT Academy Galveston'
lg['name'] = 'LIFT Academy Galveston'
lg['metadesc'] = 'The LIFT Academy Galveston packing list: what a CHS student apartment near Scholes International Airport includes, what to bring for the Gulf Coast, what is not allowed, and what CHS lists for student housing.'
lg['lede'] = ('Flight school housing is a furnished apartment, not a dorm. Here is what the apartment already has, what to bring, and where LIFT Academy students in Galveston live. '
              'LIFT trains at Scholes International Airport Galveston, and says the campus lets students fly right along the Gulf of Mexico.')
lg['facts'] = [('Housing', 'Furnished shared apartments', 'Through Collegiate Housing Services, which LIFT names as its housing partner for Galveston.') if f[0] == 'Housing' else f for f in lg['facts']]
lg['facts'] += [('Training at', 'Scholes International Airport', 'LIFT says its Galveston campus opened in December 2023.'),
                ('Program', 'Pilot flight training', 'LIFT describes a defined pathway to a career as a commercial pilot at Republic Airways.')]
lg['factnote'] = ('CHS says most apartments include dishwashers and full-size appliances, and that communities typically have on-site laundry. '
                  'The CHS pages read for this list do not mention internet, so ask before you sign.')
lg['chslead'] = ('LIFT Academy partners with Collegiate Housing Services, and names Galveston as one of the places students can find housing through CHS. '
                 'If you are moving to Galveston on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why.')
WHY = {'One payment covers it': 'Your monthly housing payment covers the apartment, a basic furniture package and utilities up to a generous allowance. LIFT says a monthly utility allowance pays for all utilities up to a cap.',
       'There is someone to call': 'LIFT names CHS as its housing partner, CHS lists the number below, and LIFT says shared housing gives students access to resident assistants and resident life programming.'}
lg['why'] = [(w[0], WHY.get(w[0], w[1])) for w in lg['why']]
lg['versus'] = ('The other route is renting your own place. LIFT calls this referral housing: CHS connects you with local landlords, and you sign a lease directly with the landlord. '
                'LIFT says it is perfect for students with good credit who might be moving families or pets.')
lg['pricenote'] = ('No prices are shown here. On December 7, 2026, the CHS LIFT Galveston page listed no properties and no prices. Check prices and openings with CHS when you apply. '
                   'CHS places students by price category, not by apartment property, and you select your top three categories on the application. '
                   'That page lists a $50 application fee, which is not refundable, and a $180 program service fee, which is refundable up to 30 days before your originally scheduled move-in date.')
KNOW = []
for k in lg['know']:
    if k.startswith('Pets are not allowed'): k = 'Pets are on the CHS do-not-bring list. LIFT says its referral housing, a lease directly with a local landlord, suits students moving with families or pets.'
    if k.startswith('No smoking'): k = 'No smoking or vaping inside any CHS room or shared apartment.'
    if k.startswith('CHS does not say whether internet'): k = 'The CHS pages read for this list do not mention internet. Ask when you apply.'
    KNOW.append(k)
lg['know'] = ['CHS listed no Galveston properties or prices when last read. Ask CHS about openings for your class start before you plan your move.'] + KNOW
for r in lg['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list. LIFT says referral housing suits students moving with pets.'
    if r[2] == 'Smoking and vaping': r[3] = 'Not allowed inside any CHS room or shared apartment.'
lg['skip'] = [('A pet.', 'On the CHS do-not-bring list.') if x[0] == 'A pet.' else x for x in lg['skip']]
faq = []
for q, a in lg['faq']:
    q = q.replace('UTI Galveston', 'LIFT Academy Galveston')
    if q.startswith('Where do'): a = ('LIFT Academy partners with Collegiate Housing Services, and names Galveston as one of the places students can find housing through CHS. '
                                      'Shared housing is a furnished two or three bedroom apartment shared with roommates. Students who would rather rent on their own, or who are moving with family or pets, '
                                      'can use referral housing, where CHS connects them with local landlords.')
    if q.startswith('How much is housing'): a = ('This page shows no prices. On December 7, 2026, the CHS LIFT Galveston page listed no properties and no prices. Check prices and openings with CHS when you apply. '
                                                 'That page lists a $50 application fee, which is not refundable, and a $180 program service fee, which is refundable up to 30 days before your originally scheduled move-in date.')
    if q.startswith('Is the apartment furnished'): a = 'Yes. CHS says apartments typically include living room, dining room and bedroom furniture, twin beds, and a generous utility allowance. You bring linens, cookware, food, clothes and cleaning supplies.'
    if q.startswith('How many roommates'): a = ('LIFT says you share a two or three bedroom apartment with roommates. CHS says two bedroom apartments are typically shared by three or four students and three and four bedroom apartments by four to six, '
                                                'and its FAQ says two to four students in a two bedroom and three to six in a three bedroom. Shared bedrooms hold two students.')
    if q.startswith('Can you bring a pet'): a = 'Not to CHS shared housing, where animals are on the do-not-bring list. LIFT says referral housing, where you lease directly from a local landlord, is perfect for students with good credit who might be moving families or pets.'
    faq.append((q, a))
    if q.startswith('How many roommates'):
        faq.append(('Where does LIFT train in Galveston?', 'LIFT lists its Galveston location at Scholes International Airport Galveston. LIFT says the campus opened in December 2023, lets students fly right along the Gulf of Mexico, '
                                                          'and that students can go from Galveston to downtown Houston in just about an hour.'))
lg['faq'] = faq
lg['trustnote'] = ('LIFT\'s newest housing page, dated October 7, 2024, names Collegiate Housing Services for Galveston. On December 7, 2026, the CHS LIFT Galveston page listed no properties and no prices, so this page shows no prices.'
                   ' The CHS pages give two occupancy ranges, so both are shown.'
                   ' The CHS suggested items page lists toaster ovens under both what to bring and what not to bring.'
                   " LIFT's locations page could not be read, so class start dates are not shown.")
lg['sources'] = [('LIFT Academy: find the right housing at LIFT Academy (October 7, 2024)', LGH),
                 ('Collegiate Housing Services: LIFT Galveston housing', LGL)] + lg['sources'][2:] + [
                 ('LIFT Academy: which campus is right for you', 'https://flywithlift.com/life-at-lift/which-campus-is-right-for-you/'),
                 ('LIFT Academy: Galveston flight school student life', 'https://flywithlift.com/life-at-lift/flight-school-student-life-in-galveston/'),
                 ('LIFT Academy: where is LIFT located', 'https://flywithlift.com/faqs/where-is-lift-located-are-classes-on-site-or-remote/')]
lg['checked'] = 'December 7, 2026'
lg['costhead'] = 'What it costs'
ALL.append(lg)


# Concorde Career Institute, Miramar campus (Florida), a healthcare career school. Checked December 7, 2026. Needs 'concorde-miramar': 'fl' added to TRADE_STATES.
# Read on December 7, 2026: Concorde's Miramar campus page (concorde.edu/campus/miramar-florida; its page title is "Concorde Career Institute Miramar"),
# the Concorde Miramar catalog's General Information, Dress Code (effective 08/02/2022) and Uniforms pages on miramar-catalogs.concorde.edu,
# the CHS suggested items and FAQ pages, and Wikipedia's climate table for Fort Lauderdale (Fort Lauderdale-Hollywood International Airport, 1991 to 2020),
# the same station the uti-miramar block uses. The CHS Concorde Career College Miramar page (housingservices.com/ccc/miramar/) was read live in a browser on
# December 7, 2026: seven communities with shared bedroom prices, the $50 and $150 fees, and no "No properties available" line.
# Concorde's catalog says: "While the school does not offer on-campus housing for its students, living accommodations are available within a convenient
# distance of the school." and "Students must arrange for their own housing." Concorde's campus page and catalog do not mention CHS or any housing partner.
# CHS says it "partnered with Concorde Career College" (CHS's name for the school) and lists 7 communities with shared bedroom prices only. Both sides are shown. Bryan (CHS) confirmed on December 7, 2026
# that CHS houses students at Concorde Miramar.
# CHS gives a $150 program service fee here, not the $180 that campus() writes, so every fee line is overridden. CHS shows no billing period next to the prices.
# The tool and multimeter items are removed. The school section uses only what Concorde's catalog says students wear or furnish. The "Miramar Campus
# Textbook List" link (an outside viewer) was not opened. Concorde posts no class start dates ("frequent start dates - begin when you are ready").
WEATHER['concorde-miramar'] = ('Miramar', 'Fort Lauderdale-Hollywood International Airport', 75.6, 60.9, 90.0, 60.95, None, W + 'Fort_Lauderdale,_Florida', True,
    'Normals for Fort Lauderdale-Hollywood International Airport, the nearest major station to Miramar, from <a href="%sFort_Lauderdale,_Florida">Wikipedia\'s climate table</a>' % W)
CMC = 'https://www.concorde.edu/campus/miramar-florida'
CMG = 'https://miramar-catalogs.concorde.edu/general-information-miramar'
CMD = 'https://miramar-catalogs.concorde.edu/dress-code-miramar'
CMU = 'https://miramar-catalogs.concorde.edu/uniforms-miramar'
CMH = 'https://www.housingservices.com/ccc/miramar/'
CMFEES = ('There is also a $50 application fee, which is not refundable, and a $150 program service fee, '
          'which is refundable up to 30 days before your originally scheduled move-in date.')
CMP = ('a shared bedroom at $1,149 to $1,289, depending on the category, with no billing period shown next to the prices. '
       'No private bedroom price was listed')
cm = campus('Miramar', 'Florida', 'concorde-miramar', CMG, CMH,
     [('Budget', 'Not listed', 'Not listed'), ('Basic', '$1,149', 'Not listed'), ('Moderate', '$1,199', 'Not listed'), ('Premium', '$1,289', 'Not listed'), ('Premium Plus', 'Not listed', 'Not listed')],
     CMP,
     'Concorde does not say whether you need a car. It says on-site parking is available for students and visitors, and its catalog says students park at their own risk. CHS says its locations are close to campus, shopping and public transit. Ask about the commute from your apartment before you move.',
     'Concorde does not say. It says on-site parking is available for students and visitors, and that the campus is minutes from the Ronald Reagan Turnpike and Interstate 75. CHS says its locations are close to campus, shopping and public transit. Ask about the commute from your apartment before you sign.',
     ['UTI Miramar', 'UTI Orlando', 'TWS Jacksonville', 'UTI Mooresville', 'Tulsa Welding School'], checked='December 7, 2026')
cm = swap(cm, 'UTI Miramar', 'Concorde Miramar')
cm['others'] = ['UTI Miramar', 'UTI Orlando', 'TWS Jacksonville', 'UTI Mooresville', 'Tulsa Welding School']
cm['short'] = 'Concorde Miramar'
cm['name'] = 'Concorde Career Institute Miramar'
cm['metadesc'] = 'The Concorde Miramar packing list: what Concorde says about housing, what a CHS student apartment near the Miramar campus includes, what to bring for class and clinicals, what is not allowed, and what CHS lists for student housing.'
cm['lede'] = ('Concorde does not offer on-campus housing, so students who move to Miramar find their own place. Here is what Concorde says, what a furnished CHS student apartment already has, '
              'what to bring for class and clinicals, and what CHS lists for Concorde students.')
CMFACT = {'Housing': ('Housing', 'You arrange your own', 'Concorde has no on-campus housing. CHS lists furnished shared apartments for Concorde Miramar students.'),
          'Already there': ('Already there', 'Furniture and utilities', 'In a CHS apartment: a basic furniture package with twin beds, and a generous utility allowance.')}
cm['facts'] = [CMFACT.get(f[0], f) for f in cm['facts']]
cm['facts'] += [('Programs', 'Healthcare', 'Concorde lists 13 programs for Miramar, from Cardiovascular Sonography to Surgical Technologist.'),
                ('Uniform', 'Required, varies by program', 'Concorde requires the designated school uniform in class and on externship or clinical experience.'),
                ('Class starts', 'Frequent start dates', 'Concorde posts no dates. It says students can begin when they are ready.')]
cm['factnote'] = ('CHS says most apartments include dishwashers and full-size appliances, and that communities typically have on-site laundry. '
                  'The CHS page does not mention internet, so ask before you sign.')
cm['chslead'] = ('Concorde\'s catalog says the school does not offer on-campus housing and that students must arrange for their own housing; Concorde\'s pages do not name a housing partner. '
                 'Collegiate Housing Services says it has partnered with Concorde to offer off-campus housing in Miramar, and lists furnished apartments for Concorde students. '
                 'If you are moving to Miramar on your own, it is the housing we would choose, and we recommend it wholeheartedly. Here is why.')
WHY = {'One payment covers it': 'CHS says your monthly housing payment covers the apartment, a basic furniture package and utilities up to a generous allowance. There is no power bill to split and no couch to buy.',
       'There is someone to call': 'CHS lists the number below, and says the housing payment provides Resident Assistants in most markets.'}
cm['why'] = [(w[0], WHY.get(w[0], w[1])) for w in cm['why']]
cm['versus'] = ('The other route is finding a place on your own, which is what Concorde\'s catalog describes: it says living accommodations are available within a convenient distance of the school. '
                'CHS also runs an independent housing program for students who want to look on their own.')
cm['pricenote'] = ('As listed on the CHS Concorde page on December 7, 2026. CHS shows no billing period next to these prices. '
                   'CHS lists seven apartment communities, all with shared bedroom prices: $1,149 for a three bedroom apartment in the Basic group, $1,199 in the Moderate group '
                   '(three bedroom apartments, plus one two bedroom), and $1,289 for a two bedroom apartment in the Premium group. '
                   'It lists no private bedroom price. '
                   'CHS places students by pricing category, not by apartment property, you select your top three categories on the application, and CHS says categories tend to expire on a quarterly basis. ' + CMFEES)
CMKNOW = []
for k in cm['know']:
    if k.startswith('Pets are not allowed'): k = 'Pets are on the CHS do-not-bring list. The CHS Concorde page does not mention pets, so ask CHS before you plan around one.'
    if k.startswith('Placement goes by'): k = 'CHS bases placement priority on the date of your application and program service fee payment, so earlier is better.'
    if k.startswith('No smoking'): k = 'No smoking or vaping inside any CHS room or shared apartment.'
    if k.startswith('CHS does not say whether internet'): k = 'The CHS page does not mention internet. Ask.'
    CMKNOW.append(k)
cm['know'] = ['Concorde says students must arrange for their own housing. CHS is one way to do that; Concorde itself does not run or name a housing program.'] + CMKNOW
for r in cm['rules']:
    if r[2] == 'Pets': r[3] = 'Animals are on the CHS do-not-bring list.'
    if r[2] == 'Smoking and vaping': r[3] = 'Not allowed inside any CHS room or shared apartment.'
cm['chips'] = ['Air fryer', 'Toaster oven', 'Pets', 'Extension cord', 'Grill']
cm['listnote'] = ('Built from the CHS suggested items list, plus a section from Concorde\'s catalog for class and clinicals. '
                  'For shared things like a vacuum or a TV, see what your roommates bring before you buy.')
school = ('Class and clinicals', [('Uniform or scrubs for your program', 'Concorde says uniforms vary by program, and requires the designated school uniform in class and on externship or clinical experience. Ask your program what to buy.'),
                                  ('Clothing your clinical site requires', 'Concorde says students in programs that require uniforms for clinical rotations provide their own clothing, following the policies of the site where they complete their clinicals.'),
                                  ('Closed-toe, closed-heel shoes, leather or vinyl', 'Concorde\'s dress code says shoes must be leather or vinyl, OSHA compliant, closed-toed and closed heel. Some clinical sites may require white shoes.'),
                                  ('Paper, notebooks, pencils and pens', 'Concorde expects students to furnish these. Textbooks and curriculum materials are provided.')])
lst = []
for gname, items in cm['list']:
    if gname.startswith('Power'): gname = 'Power and school'
    lst.append((gname, items))
lst.insert(2, school)
cm['list'] = lst
cm['skip'] = [('A pet.', 'On the CHS do-not-bring list.') if x[0] == 'A pet.' else x for x in cm['skip']] + [
              ('Textbooks.', 'Concorde says textbooks and curriculum materials are provided. Lost books are yours to buy at cost.'),
              ('Cologne and perfume for class.', 'Concorde\'s dress code says not to wear them.'),
              ('Extra jewelry for class.', 'With the uniform, Concorde allows one pair of small stud earrings, one ring, a watch and a single necklace that does not dangle.')]
faq = []
for q, a in cm['faq']:
    if q.startswith('Where do'):
        faq.append(('Does Concorde Miramar have student housing?', 'No. Concorde\'s catalog says the school does not offer on-campus housing, that living accommodations are available within a convenient distance of the school, '
                                                               'and that students must arrange for their own housing. Concorde\'s pages do not name a housing partner.'))
        a = ('Concorde students arrange their own housing. Collegiate Housing Services says it has partnered with Concorde to offer off-campus housing in Miramar, and lists furnished apartments shared with other students. '
             'Students who want to look on their own can use CHS independent housing.')
    if q.startswith('How much is housing'):
        a = 'On December 7, 2026, the CHS Concorde page listed %s. CHS says the monthly housing payment covers the apartment, a basic furniture package and utilities up to a generous allowance. %s' % (CMP, CMFEES)
    if q.startswith('Is the apartment furnished'): a = 'Yes, in CHS housing. CHS says apartments typically include living room, dining room and bedroom furniture, twin beds, and a generous utility allowance. You bring linens, cookware, food, clothes and cleaning supplies.'
    if q.startswith('How many roommates'):
        a = ('The CHS Concorde page says two bedroom apartments are typically shared by three or four students and three and four bedroom apartments by four to six. '
             'The CHS FAQ says two to four students in a two bedroom and three to six in a three bedroom. Shared bedrooms hold two students, and there are no private bathrooms in any CHS shared apartment.')
    if q.startswith('Can you bring a pet'): a = 'Not to CHS shared housing, where animals are on the do-not-bring list. The CHS Concorde page does not mention pets, so ask CHS before you plan around one.'
    faq.append((q, a))
    if q.startswith('How many roommates'):
        faq.append(('What do you wear to class at Concorde?', 'Concorde requires the designated school uniform in class and on externship or clinical experience, and says uniforms vary by program. '
                                                             'Shoes must be leather or vinyl, OSHA compliant, closed-toed and closed heel, and some clinical sites may require white shoes. The ID badge is part of the uniform.'))
cm['faq'] = faq
cm['trustnote'] = ('Concorde and CHS describe housing differently. Concorde\'s catalog says the school does not offer on-campus housing and that students must arrange for their own housing, and Concorde\'s pages do not mention CHS. '
                   'CHS says it has partnered with Concorde Career College, the name CHS uses for the school, and the editor, who works for CHS, confirms CHS houses Concorde Miramar students. Both are shown.'
                   ' The CHS Concorde page shows no billing period next to its prices and lists no private bedroom price.'
                   ' The CHS page gives two occupancy ranges, so both are shown.'
                   ' The CHS suggested items page lists toaster ovens under both what to bring and what not to bring.')
cm['sources'] = [('Concorde Miramar catalog: general information (student housing)', CMG),
                 ('Collegiate Housing Services: Concorde Career College Miramar housing', CMH),
                 ('Collegiate Housing Services: suggested items to bring', CHSL), ('Collegiate Housing Services: FAQ', 'https://www.housingservices.com/faq/'),
                 ('Concorde Career Institute: Miramar campus', CMC),
                 ('Concorde Miramar catalog: dress code', CMD),
                 ('Concorde Miramar catalog: uniforms', CMU)]
cm['swaps'] = [('<span class="track">Trade school</span>', '<span class="track">Healthcare school</span>'),
               ('Most trade school students drive in with everything in one vehicle, so pack it to carry in two or three trips.',
                'Pack so you can carry everything in two or three trips.'),
               ('That is how we know trade school housing,', 'That is how we know student housing,'),
               ('<h2 id="chs-h">Where Concorde Miramar students live: Collegiate Housing Services</h2>',
                '<h2 id="chs-h">Housing for Concorde Miramar students: Collegiate Housing Services</h2>')]
cm['checked'] = 'December 7, 2026'
cm['costhead'] = 'What it costs'
ALL.append(cm)

TRADE_STATES = {'tws-phoenix': 'az', 'uti-phoenix': 'az', 'infinity-flight-trenton': 'nj', 'ohio-tech': 'oh', 'lift-indy': 'in', 'uti-canton': 'mi', 'uti-lisle': 'il', 'uti-mooresville': 'nc', 'uti-houston': 'tx', 'uti-exton': 'pa', 'uti-avondale': 'az', 'tws-atlanta': 'ga', 'uti-orlando': 'fl', 'uti-miramar': 'fl', 'tws-jacksonville': 'fl', 'tws-tulsa': 'ok', 'uti-dallas': 'tx', 'uti-san-antonio': 'tx', 'tws-houston': 'tx', 'tws-dallas': 'tx', 'escoffier-austin': 'tx', 'escoffier-boulder': 'co', 'uti-long-beach': 'ca', 'westcliff-university': 'ca', 'lift-galveston': 'tx', 'concorde-miramar': 'fl'}
CHECKED0 = CHECKED
for d in ALL:
    CHECKED = d.get('checked', CHECKED0)
    out = outfile(d['slug'], TRADE_STATES[d['slug']])
    page = tpage(d)
    if d.get('costhead'):
        page = page.replace('<summary>What it costs each month</summary>', '<summary>%s</summary>' % d['costhead'])
    open(out, 'w').write(page)
    open(D + '/chk-%s.js' % d['slug'], 'w').write(re.search(r'<script>(.*?)</script>', open(out).read(), re.S).group(1))
    print(out, len(open(out).read()))
