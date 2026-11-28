import os, re, json, html
D = os.path.dirname(os.path.abspath(__file__))
CSS = re.search(r'<style>(.*?)</style>', open(D + '/jmu-packing-list.html').read(), re.S).group(1)
e = html.escape
A = 'https://claude.ai/artifact/'
HOME = A + 'CYXJ1dUWknL13t4LPhRnh8'
T = ['bed', 'micro', 'fridge', 'fryer', 'raise', 'walls']
S = [
 ('Appalachian State', 'Boone', 'QuJ7DiwDvadrcRGHJoYVhi', [
  ('l', 'Varies by room. Wait for your assignment before buying sheets.'), ('l', 'One per room, 1200 watts max. None extra in MicroFridge rooms.'),
  ('l', 'One small one per room. None extra in MicroFridge rooms.'), ('u', "Not on the school's lists. Appliances over 1200 watts and open-coil appliances are banned."),
  ('l', 'Bed risers in six halls only. Lofts only if the University provides them.'), ('l', "Poster putty or painter's tape. Command strips are banned.")]),
 ('Chowan University', 'Murfreesboro', 'ArYNZg1Lt8vZ37UPdok2cA', [
  ('y', 'Twin XL.'), ('l', '1 cubic foot or less.'), ('l', '4.0 cubic feet or less.'),
  ('u', "Not on the school's list. Deep fryers and appliances with glowing elements are not allowed."), ('u', 'Not stated.'), ('y', 'Mounting tape or sticky putty.')]),
 ('East Carolina', 'Greenville', '7441846wgS5rHWnoqFugKz', [
  ('y', '80 inch mattress, which is the Twin XL length.'), ('n', 'Do not bring one. A microwave is supplied in the room.'),
  ('n', 'Do not bring one. A refrigerator is supplied in the room.'), ('n', 'Prohibited.'),
  ('l', 'UL-listed bed lifts only. Other lofts are prohibited.'), ('l', 'Command strips on concrete or block walls. Poster tape or small tacks on drywall.')]),
 ('Elizabeth City State', 'Elizabeth City', '6anDL8xV97kWkzhigLRRGn', [
  ('u', "Not stated on the school's moving-in page."), ('l', '1000 watts or less.'), ('l', 'Up to 5 cubic feet.'),
  ('u', "Not on the school's list."), ('u', 'Not stated.'), ('l', 'Removable wall tape. No hammers or nails.')]),
 ('NC A&T', 'Greensboro', 'UaHtrFEk9TrnMB5B9ZPUfm', [
  ('y', 'Twin XL, 36 x 80 inches.'), ('n', 'Do not bring one. A MicroFridge is provided.'), ('n', 'Do not bring one. A MicroFridge is provided.'),
  ('n', 'Prohibited.'), ('n', 'Lofts are prohibited.'), ('u', 'Nails, thumbtacks and Command strips are all banned, and no approved method is named.')]),
 ('NC Central', 'Durham', 'UwghgjBA1jFq1RQA8cSrCg', [
  ('y', 'Extra-long twin.'), ('l', '800 watts or less.'), ('l', 'Under 3.5 cubic feet.'),
  ('l', 'Only in the Eagle Landing and Alston Avenue kitchens.'), ('u', 'Not stated.'), ('u', 'Not stated.')]),
 ('NC State', 'Raleigh', 'WDnsJz7a9XnkfdjGyg7bB2', [
  ('y', 'Twin XL. Full-size in Wolf Village and Wolf Ridge.'), ('l', 'Allowed if third-party certified.'), ('u', 'No clear size rule. Ask University Housing.'),
  ('u', "The school's own pages disagree. Ask University Housing."), ('u', 'Not stated.'), ('l', "Removable strips or painter's tape, on no more than 75 percent of a wall.")]),
 ('UNC Chapel Hill', 'Chapel Hill', 'BZMHeQEbatXodQnTakME5x', [
  ('y', 'Twin XL in every furnished hall and apartment.'), ('l', 'Allowed under 1000 watts, plugged straight into the wall.'), ('l', 'One per student, 4.5 cubic feet.'),
  ('y', 'Approved, under 1000 watts.'), ('y', 'Beds are loftable and come with a safety rail.'), ('u', 'Not stated.')]),
 ('UNC Charlotte', 'Charlotte', '2snAeVNFT6PUXniGnPByu7', [
  ('u', "Not stated on the school's packing list."), ('y', 'Allowed.'), ('l', 'Up to 4.5 cubic feet.'),
  ('l', 'Apartment kitchens only.'), ('l', 'Bed risers yes. Loft beds no.'), ('l', 'Small tacks or push pins. The school warns about Command strips.')]),
 ('UNC Greensboro', 'Greensboro', 'VZnkuKsejYsHvup1wkKfoN', [
  ('l', 'Twin XL or full XL, depending on the hall.'), ('l', 'Under 800 watts.'), ('l', '3.5 cubic feet or smaller.'),
  ('n', 'Prohibited.'), ('n', 'Lofts are prohibited.'), ('l', 'Command strips and blue tape in traditional halls. Thumb tacks in suites and apartments.')]),
 ('UNC Pembroke', 'Pembroke', 'QLMa5CTA21nw4MCjJJDnXW', [
  ('y', 'Twin XL, 80 x 36 inches.'), ('l', 'One per room, 1200 watts max.'), ('l', 'One per resident, 4.5 cubic feet.'),
  ('n', 'Prohibited.'), ('u', 'Not stated.'), ('y', 'Poster putty or Command strips.')]),
 ('UNC Wilmington', 'Wilmington', '1gj7fs9AJQEtxcc2ExMb3i', [
  ('l', 'Full or Twin XL, depending on the hall.'), ('u', 'Not stated.'), ('u', 'Not stated.'),
  ('u', "Not on the school's list."), ('n', 'Third-party loft beds are prohibited.'), ('l', 'Command strips or thumbtacks, depending on the hall.')]),
 ('Western Carolina', 'Cullowhee', 'Rr4bdL1fTgBARtWtkyrcT6', [
  ('y', 'Extra-long, all beds.'), ('l', '800 watts or less.'), ('l', 'About 4.5 cubic feet, 5 amps or less.'),
  ('n', 'Prohibited.'), ('y', 'Beds can be lofted or bunked.'), ('l', 'Poster mounting gum. No wall installations.')]),
 ('Winston-Salem State', 'Winston-Salem', 'E4zzoF5SvzEFMCkeX7QD5y', [
  ('y', 'Twin XL. Full-size in Rams Commons.'), ('l', '900 watts max. Not allowed in five halls.'), ('l', '4 cubic feet max. Not allowed in Covington.'),
  ('n', 'Prohibited.'), ('n', 'Bed risers are prohibited.'), ('l', 'Double-sided tape only.')]),
]
data = [{'n': n, 'c': c, 'u': A + u, 'a': {T[i]: list(v) for i, v in enumerate(vals)}} for n, c, u, vals in S]
links = ''.join('<li><a href="%s">%s</a><span class="where">%s</span></li>' % (A + u, e(n), e(c)) for n, c, u, _ in S)
EXTRA = '''
.crumb { font-size: 0.82rem; color: var(--band-muted); margin-top: 1.25rem; }
.topics { display: flex; flex-wrap: wrap; gap: 8px; }
.topics button { font: inherit; font-size: 0.9rem; font-weight: 600; padding: 8px 14px; border: 2px solid var(--ink); background: none; color: var(--ink); cursor: pointer; }
.topics button[aria-pressed="true"] { background: var(--ink); color: var(--bg); }
.tally { font-size: 0.9rem; color: var(--muted); }
.cmp { list-style: none; margin: 0; padding: 0; }
.cmp li { display: grid; grid-template-columns: 1fr auto; gap: 2px 12px; padding: 12px 0; border-bottom: 1px solid var(--rule); align-items: baseline; }
.cmp a { font-weight: 600; }
.cmp .pill { font-size: 0.68rem; font-weight: 700; letter-spacing: 0.07em; text-transform: uppercase; white-space: nowrap; }
.cmp .y { color: var(--ok); } .cmp .n { color: var(--no); } .cmp .l { color: var(--warn); } .cmp .u { color: var(--muted); }
.cmp p { grid-column: 1 / -1; font-size: 0.93rem; color: var(--muted); }
.all { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 0 24px; }
.all li { border-bottom: 1px solid var(--rule); padding: 10px 0; display: flex; flex-direction: column; }
.all a { font-weight: 600; }
.all .where { font-size: 0.85rem; color: var(--muted); }
'''
page = '''<title>Pack4College North Carolina Sample</title>
<meta name="description" content="North Carolina college packing lists, compared. See which NC colleges allow microwaves, air fryers, mini-fridges and Command strips in the dorms, school by school.">
<meta property="og:title" content="North Carolina College Packing Lists: Dorm Rules Compared">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600;700&display=swap">
<style>%(css)s%(extra)s</style>

<header class="hero">
  <div class="wrap">
    <div class="brand"><b>PACK<svg class="h4" viewBox="0 0 120 160" role="img" aria-label="4"><g fill="var(--tape)"><rect x="34" y="128" width="52" height="28" rx="5"/><rect x="22" y="72" width="76" height="66" rx="18"/><rect x="24" y="22" width="16" height="70" rx="8"/><rect x="43" y="8" width="16" height="84" rx="8"/><rect x="62" y="14" width="16" height="78" rx="8"/><rect x="81" y="32" width="16" height="60" rx="8"/><rect x="26" y="98" width="50" height="17" rx="8.5" stroke="var(--band)" stroke-width="4"/></g></svg>COLLEGE</b><a class="sample" href="%(home)s">Find your school</a></div>
    <p class="crumb"><a href="%(home)s">Home</a> / North Carolina</p>
    <h1>North Carolina <em>college packing lists</em></h1>
    <p class="lede">Dorm rules at 14 North Carolina colleges, side by side. The same microwave, air fryer or pack of Command strips gets a different answer on each campus.</p>
    <p class="checked">Facts checked against each school's own housing pages on November 26, 2026.</p>
  </div>
</header>

<div class="wrap">
<main>

  <section aria-labelledby="cmp-h">
    <h2 id="cmp-h">Compare the dorm rules</h2>
    <div class="topics" id="topics" role="group" aria-label="Choose a rule to compare">
      <button type="button" id="t-fryer" data-t="fryer">Air fryer</button>
      <button type="button" id="t-micro" data-t="micro">Microwave</button>
      <button type="button" id="t-fridge" data-t="fridge">Mini-fridge</button>
      <button type="button" id="t-raise" data-t="raise">Raising the bed</button>
      <button type="button" id="t-walls" data-t="walls">Hanging things</button>
      <button type="button" id="t-bed" data-t="bed">Bed size</button>
    </div>
    <h3 id="cmp-q" style="font-size:1.1rem;font-weight:700;letter-spacing:0;text-transform:none;color:var(--ink)"></h3>
    <p class="tally" id="tally" role="status" aria-live="polite"></p>
    <ul class="cmp" id="cmp"></ul>
    <p class="note">"Unclear" means the school's published pages do not say, or contradict each other. It does not mean the item is allowed.</p>
  </section>

  <aside class="adslot" aria-label="Advertising space"><span>Ad space</span><small>Empty in this sample. Reserved so the layout does not shift when ads are added.</small></aside>

  <section aria-labelledby="all-h">
    <h2 id="all-h">Every North Carolina packing list</h2>
    <ul class="all">%(links)s</ul>
    <p class="note">Still to come: UNC Asheville, Fayetteville State, UNC School of the Arts, and more of North Carolina's private colleges.</p>
  </section>

  <section class="trust" aria-labelledby="trust-h">
    <h2 id="trust-h">How this page was checked</h2>
    <dl class="trustgrid">
      <div><dt>Last checked</dt><dd>November 26, 2026</dd></div>
      <div><dt>Next check</dt><dd>By May 2027</dd></div>
      <div><dt>Editor</dt><dd>Bryan Somers</dd></div>
    </dl>
    <p class="note">Each answer comes from that school's own housing pages, which are linked from its packing list. Where a school does not say, or its pages disagree, the answer is marked unclear.</p>
    <button type="button" class="fix" id="fix-btn">Report a correction</button>
  </section>

</main>

<footer>
  <p>Pack4College is independent and is not affiliated with or endorsed by any school listed here. Rules change, so confirm with the school's housing office before you buy.</p>
</footer>
</div>

<script>
(function () {
  var DATA = %(data)s;
  var Q = { fryer: "Which North Carolina colleges allow air fryers?", micro: "Which North Carolina colleges allow a microwave in the dorm?",
            fridge: "What size mini-fridge do North Carolina colleges allow?", raise: "Which North Carolina colleges let you loft or raise the bed?",
            walls: "What can you hang things with in North Carolina dorms?", bed: "What size are dorm beds at North Carolina colleges?" };
  var WORD = { y: "Yes", n: "No", l: "With limits", u: "Unclear" };
  var BED = { y: "Stated", l: "Varies", u: "Unclear" };
  var list = document.getElementById("cmp"), tally = document.getElementById("tally"), q = document.getElementById("cmp-q");
  var btns = Array.prototype.slice.call(document.querySelectorAll("#topics button"));
  function esc(t) { var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
  function show(t) {
    btns.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-t") === t ? "true" : "false"); });
    q.textContent = Q[t];
    var words = t === "bed" ? BED : WORD, c = {}, h = "";
    DATA.forEach(function (s) {
      var a = s.a[t]; c[a[0]] = (c[a[0]] || 0) + 1;
      h += '<li><a href="' + s.u + '">' + esc(s.n) + '</a><span class="pill ' + a[0] + '">' + words[a[0]] + '</span><p>' + esc(a[1]) + '</p></li>';
    });
    list.innerHTML = h;
    tally.textContent = ["y", "l", "n", "u"].filter(function (k) { return c[k]; }).map(function (k) { return words[k] + ": " + c[k]; }).join("  ·  ") + "  ·  " + DATA.length + " schools";
  }
  btns.forEach(function (b) { b.addEventListener("click", function () { show(b.getAttribute("data-t")); }); });
  document.getElementById("fix-btn").addEventListener("click", function () { this.textContent = "Corrections form is not connected in this sample"; });
  show("fryer");
})();
</script>
''' % dict(css=CSS, extra=EXTRA, home=HOME, links=links, data=json.dumps(data))
open(D + '/nc-packing-lists.html', 'w').write(page + open(D + '/topbtn.html').read())
open(D + '/chk-nc.js', 'w').write(re.search(r'<script>(.*?)</script>', page, re.S).group(1))
from collections import Counter
for i, t in enumerate(T):
    print(t, dict(Counter(v[i][0] for _, _, _, v in S)))
