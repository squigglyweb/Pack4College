"""Guide page: what to pack with. Holds the moving-gear picks that used to repeat on every school page."""
import os, re, html
D = os.path.dirname(os.path.abspath(__file__))
exec(open(D + '/gen.py').read().split("\nNO2027")[0])
A = 'https://claude.ai/artifact/'
GEAR = [('Zippered moving bags', 'Big fabric bags with zippers and handles. They fold flat when empty and slide under the bed until move-out. Cardboard has to be broken down and hauled to a dumpster, and some schools ask families to bring as few boxes as possible.', 'Heavy-duty zippered moving bags, set of 4'),
        ('Folding hand truck', 'One cart cuts the trips between the car and the room.', 'Folding hand truck with bungee cords'),
        ('Packing tape and labels', 'Label every bag with a name, the hall and the room number. Some schools also ask for a cell phone number on each box.', 'Packing tape and adhesive labels'),
        ('Small tool kit', 'For raising the bed, tightening furniture and assembling anything that arrives flat.', 'Compact household tool kit')]
gear = ''.join('<li><div><h3>%s</h3><p>%s</p></div>%s</li>' % (e(a), e(b), pick('g%d' % i, c, False, '')) for i, (a, b, c) in enumerate(GEAR))
PAGE = '''<title>Packing Gear Guide</title>
<meta name="description" content="What to pack college move-in with: zippered moving bags, a folding hand truck, tape and labels, and a small tool kit, and why each one makes move-in day shorter.">
<meta property="og:title" content="Bags, Carts and Tape: What to Pack College Move-In With">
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
    <div class="brand"><img class="logo" alt="Pack4College" width="688" height="256" src="data:image/png;base64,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"><a class="sample" href="%(home)s">Find your school</a></div>
    <p class="crumb"><a href="%(home)s">Home</a> / Guides / Pack</p>
    <h1>Bags, carts and tape: <em>what to pack with</em></h1>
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
      <li><b>Plan for move-out.</b> <span>Zippered moving bags fold flat and fit under the bed all year. Boxes get broken down and tossed, so you would need new ones at move-out.</span></li>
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
