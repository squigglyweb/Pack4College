"""About and Privacy pages for the live site. build_site.py imports PAGES and writes each one."""

ABOUT = '''
<p class="lede">Pack4College is a free, school-by-school guide to what to pack for college and trade school, built from each school's own housing rules.</p>

<h2>Why it exists</h2>
<p>Every school publishes its own list of what to bring and what is banned in the residence halls. It is usually spread across a housing page, a handbook and a move-in guide, and the details differ from school to school. Twin or Twin XL. Microwaves allowed or not. How big a fridge can be.</p>
<p>Pack4College pulls those rules into one page per school, so a family can pack once and pack right.</p>

<h2>How each page is made</h2>
<ul>
  <li>Every fact comes from the school's own published pages, and every page links to its sources.</li>
  <li>Each page shows the date it was checked and when it is due to be checked again.</li>
  <li>Where a school does not say something, the page says so instead of guessing.</li>
  <li>Where a school's own pages disagree, the page shows both versions.</li>
  <li>The packing advice and weather tips are ours, and they are labeled that way.</li>
</ul>
<p>Rules change. Always confirm with the school's housing office before you buy something expensive.</p>

<h2>Who is behind it</h2>
<div class="who">
  <img src="/bryan-somers.jpg" alt="Bryan Somers" width="96" height="96">
  <div>
    <p><b>Bryan Somers</b>, founder and editor.</p>
    <p>Bryan works in student housing as National Marketing Director at Collegiate Housing Services (CHS), which provides housing for trade school students. Some trade school pages on this site recommend CHS housing. Those pages say so at the top, and the CHS ads on them are labeled as ads.</p>
  </div>
</div>

<h2>How the site pays for itself</h2>
<p>Pack4College is free to use. Some pages may carry clearly labeled sponsors or affiliate links in the future. Neither one ever changes what a school's rules say.</p>

<h2>Get in touch</h2>
<ul>
  <li>Found a mistake? Email <a href="mailto:corrections@pack4college.com">corrections@pack4college.com</a> with the school's name.</li>
  <li>School missing? Email <a href="mailto:requests@pack4college.com">requests@pack4college.com</a>.</li>
  <li>Anything else: <a href="mailto:hello@pack4college.com">hello@pack4college.com</a>.</li>
</ul>
<p class="small">Pack4College is independent and is not affiliated with or endorsed by any school.</p>
'''

PRIVACY = '''
<p class="lede">Short version: Pack4College has no accounts, sells nothing about you, and counts visits without cookies.</p>
<p class="small">Last updated December 2, 2026.</p>

<h2>What we collect</h2>
<ul>
  <li><b>Visit counts.</b> We use Cloudflare Web Analytics to see how many people visit and which pages they read. Cloudflare says it does this without cookies and without tracking individual visitors.</li>
  <li><b>Server logs.</b> Our web host keeps standard logs of requests to the site, such as the IP address, browser type and page requested, for security and troubleshooting.</li>
  <li><b>Email you send us.</b> If you email us, we use your address only to reply.</li>
</ul>

<h2>What stays on your device</h2>
<p>When you tick items on a packing checklist, your browser saves the ticks so they are still there when you come back. They stay in your own browser and never reach us. The Clear button, or clearing your browser data, removes them.</p>

<h2>Other companies involved</h2>
<ul>
  <li><b>Fonts.</b> Pages load their fonts from Google Fonts, so your browser contacts Google's servers to get them.</li>
  <li><b>Links to other sites.</b> School pages, stores and other sites we link to have their own privacy policies.</li>
  <li><b>Affiliate links.</b> If we add affiliate links, the store you visit may use cookies to know you came from Pack4College. We will update this page when that happens.</li>
</ul>

<h2>What we never do</h2>
<ul>
  <li>Sell or rent information about you.</li>
  <li>Ask you to create an account.</li>
  <li>Run advertising trackers.</li>
</ul>

<h2>Children</h2>
<p>Pack4College is written for students heading to college or trade school and their families. It is not directed at children under 13, and we do not knowingly collect information from them.</p>

<h2>Questions</h2>
<p>Email <a href="mailto:hello@pack4college.com">hello@pack4college.com</a>.</p>
'''

PAGES = [('about.html', 'About Pack4College', 'About Pack4College',
          'Who makes Pack4College, how each school packing list is built from the school\'s own housing rules, and how to reach us.', ABOUT),
         ('privacy.html', 'Privacy | Pack4College', 'Privacy',
          'What Pack4College collects, what stays on your device, and what we never do.', PRIVACY)]

def doc(title, h1, desc, body, icons, beacon, footlinks, logo, canon):
    return '''<!doctype html>
<html lang="en">
<meta charset="utf-8">
%s<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="canonical" href="%s">
<title>%s</title>
<meta name="description" content="%s">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;600;700&display=swap">
<style>
body { margin: 0; background: #10161f; color: #e9ecf1; font: 17px/1.6 Inter, system-ui, sans-serif; }
header { max-width: 46rem; margin: 0 auto; padding: 18px max(16px, env(safe-area-inset-left, 0px)) 0; }
header img { height: 56px; width: auto; display: block; }
main { max-width: 46rem; margin: 24px auto 0; background: #ffffff; color: #16233b; padding: 28px max(16px, env(safe-area-inset-left, 0px)) 36px; }
@media (min-width: 760px) { main { padding: 40px 48px 48px; } }
h1 { font: 400 clamp(2.4rem, 8vw, 3.4rem)/1 "Bebas Neue", Impact, sans-serif; margin: 0 0 14px; letter-spacing: .5px; }
h2 { font: 400 1.8rem/1.1 "Bebas Neue", Impact, sans-serif; margin: 2rem 0 .5rem; letter-spacing: .5px; }
p, li { max-width: 40rem; }
.lede { font-size: 1.15rem; }
.small { font-size: .9rem; color: #55607a; }
ul { padding-left: 1.2rem; }
li { margin: .35rem 0; }
a { color: #16233b; }
.who { display: flex; gap: 18px; align-items: flex-start; flex-wrap: wrap; }
.who img { width: 96px; height: 96px; border-radius: 50%%; flex: none; }
.who div { flex: 1 1 18rem; min-width: 0; }
.who p { margin: 0 0 .6rem; }
footer { max-width: 46rem; margin: 0 auto; padding: 24px max(16px, env(safe-area-inset-left, 0px)) 48px; font-size: .9rem; color: #b9c0cc; }
.footlinks { display: flex; flex-wrap: wrap; gap: 6px 18px; margin: 0; }
.footlinks a { color: inherit; }
</style>
<header><a href="/" aria-label="Pack4College home"><img src="%s" alt="Pack4College"></a></header>
<main>
<h1>%s</h1>
%s
</main>
<footer>%s</footer>
%s
''' % (icons, canon, title, desc, logo, h1, body, footlinks, beacon)


def with_google_analytics(body):
    """The Privacy page once build_site.py adds the Google tag (GA_ID set)."""
    swaps = [
        ('Last updated December 2, 2026.', 'Last updated December 2026.'),
        ('and counts visits without cookies.</p>',
         'and counts visits with Cloudflare Web Analytics and Google Analytics.</p>'),
        ('Cloudflare says it does this without cookies and without tracking individual visitors.</li>',
         'Cloudflare says it does this without cookies and without tracking individual visitors.</li>\n'
         '  <li><b>Google Analytics.</b> We also use Google Analytics to count visits and see how people find and use the site. '
         'It sets cookies in your browser to tell new visits from returning ones. Google signals and ad personalization are turned off. '
         'Google explains how it uses this data at <a href="https://policies.google.com/technologies/partner-sites">policies.google.com</a>, '
         'and its <a href="https://tools.google.com/dlpage/gaoptout">opt-out browser add-on</a> stops it.</li>'),
    ]
    for old, new in swaps:
        assert old in body, old
        body = body.replace(old, new, 1)
    return body
