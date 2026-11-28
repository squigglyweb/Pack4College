"""Guide page: what to pack with. Holds the moving-gear picks that used to repeat on every school page."""
import os, re, html
D = os.path.dirname(os.path.abspath(__file__))
exec(open(D + '/gen.py').read().split("\nNO2027")[0])
A = 'https://claude.ai/artifact/'
GEAR = [('Zip moving totes', 'Soft bags fold flat and ride home with you. Cardboard boxes have to be broken down and hauled to a dumpster, and Clemson, for one, asks families to use as few boxes as possible.', 'Heavy-duty zip moving totes, set of 4'),
        ('Folding hand truck', 'One cart cuts the trips between the car and the room.', 'Folding hand truck with bungee cords'),
        ('Packing tape and labels', 'Label every bag with a name, the hall and the room number. UNC Charlotte asks for a cell phone number on each box too.', 'Packing tape and adhesive labels'),
        ('Small tool kit', 'For raising the bed, tightening furniture and assembling anything that arrives flat.', 'Compact household tool kit')]
gear = ''.join('<li><div><h3>%s</h3><p>%s</p></div>%s</li>' % (e(a), e(b), pick('g%d' % i, c, False, '')) for i, (a, b, c) in enumerate(GEAR))
PAGE = '''<title>Packing Gear Guide</title>
<meta name="description" content="What to pack college move-in with: zip totes, a folding hand truck, tape and labels, and a small tool kit, and why each one makes move-in day shorter.">
<meta property="og:title" content="Totes, Bins and Tape: What to Pack College Move-In With">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600;700&display=swap">
<style>%(css)s
.crumb { font-size: 0.85rem; color: var(--band-muted); margin-top: 1.5rem; }
.crumb + h1 { margin-top: 0.6rem; }
.links { display: flex; flex-wrap: wrap; gap: 8px; list-style: none; margin: 0; padding: 0; }
.links li { border: 1px solid var(--rule); padding: 7px 12px; font-size: 0.9rem; background: var(--surface); }
.links a { font-weight: 600; }
</style>

<header class="hero">
  <div class="wrap mid">
    <div class="brand"><b>PACK<svg class="h4" viewBox="0 0 120 160" role="img" aria-label="4"><g fill="var(--tape)"><rect x="34" y="128" width="52" height="28" rx="5"/><rect x="22" y="72" width="76" height="66" rx="18"/><rect x="24" y="22" width="16" height="70" rx="8"/><rect x="43" y="8" width="16" height="84" rx="8"/><rect x="62" y="14" width="16" height="78" rx="8"/><rect x="81" y="32" width="16" height="60" rx="8"/><rect x="26" y="98" width="50" height="17" rx="8.5" stroke="var(--band)" stroke-width="4"/></g></svg>COLLEGE</b><a class="sample" href="%(home)s">Find your school</a></div>
    <p class="crumb"><a href="%(home)s">Home</a> / Guides / Pack</p>
    <h1>Totes, bins and tape: <em>what to pack with</em></h1>
    <p class="lede">What you pack with matters as much as what you pack. These four things make move-in day shorter at any school.</p>
    <p class="checked">Product picks and photos are placeholders until the links are connected.</p>
  </div>
</header>

<div class="wrap mid">
<main>
  <p class="disclosure">Some links on this page are affiliate links. If you buy through one, Pack4College may earn a commission at no extra cost to you.</p>

  <section aria-labelledby="gear-h">
    <h2 id="gear-h">The four things we pack with</h2>
    <ul class="gear">%(gear)s</ul>
  </section>

  <section aria-labelledby="tips-h">
    <h2 id="tips-h">Before you load the car</h2>
    <ul class="plain">
      <li><b>Check what your school bans first.</b> <span>No point hauling something that has to go home.</span></li>
      <li><b>Pack by where it goes.</b> <span>One bag for the bed, one for the desk, one for the bathroom.</span></li>
      <li><b>Keep tools and scissors on top.</b> <span>They are the first things you will reach for.</span></li>
      <li><b>Leave room for the ride home.</b> <span>Empty totes fold flat. Empty boxes do not.</span></li>
    </ul>
  </section>

  <section aria-labelledby="read-h">
    <h2 id="read-h">Read next</h2>
    <ul class="links"><li><a href="%(ban)s">What colleges ban most often</a></li><li><a href="%(home)s">Find your school's packing list</a></li></ul>
  </section>
</main>
<footer><p>Pack4College is independent and is not affiliated with or endorsed by any school.</p></footer>
</div>
<script>
Array.prototype.forEach.call(document.querySelectorAll(".shop"), function (b) {
  b.addEventListener("click", function () { b.textContent = "Link not connected yet"; });
});
</script>
''' % dict(css=CSS, gear=gear, home=A + 'CYXJ1dUWknL13t4LPhRnh8', ban=A + '6xz3Jo9vCa8CEjVURNwAPJ')
open(D + '/packing-gear.html', 'w').write(PAGE + TOPBTN)
print('ok')
