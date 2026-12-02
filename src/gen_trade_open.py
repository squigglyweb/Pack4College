"""Trade school pages for schools that do NOT use Collegiate Housing Services.

Same look and packing list as gen_trade.py, but neutral: no CHS section, no CHS ad, no founder
disclosure about recommending a housing partner. The housing section describes only what the
school itself says. Where a school publishes no house rules, the page says so instead of guessing.
Run after gen_trade.py.
"""
import os, re, json
D = os.path.dirname(os.path.abspath(__file__))
exec(open(D + '/gen_trade.py').read().split("\nUTI = ")[0])

def neutral(s):
    out = tpage(s).replace('Prices checked', 'Facts checked')
    h = s['housing']
    lis = ''.join('<li>%s</li>' % e(x) for x in h['includes'])
    links = ''.join('<a class="btn" href="%s">%s</a>' % (e(u), e(t)) for t, u in h['links'][:1])
    sec = ('<section class="housing" aria-labelledby="chs-h">\n'
           '    <h2 id="chs-h">%s</h2>\n'
           '    <p class="lead">%s</p>\n'
           '    <ul class="know">%s</ul>\n'
           '    <p class="note"><b>Cost.</b> %s</p>\n'
           '    <p class="note"><b>Other options.</b> %s</p>\n'
           '    <div class="cta">%s<span>%s</span></div>\n'
           '    %s\n'
           '  </section>') % (e(h['title']), e(h['lead']), lis, e(h['cost']), e(h['other']), links, e(h['contact']), srcline(*s['sources'][1]))
    out = re.sub(r'<section class="chs" aria-labelledby="chs-h">.*?</section>', lambda m: sec, out, count=1, flags=re.S)
    out = re.sub(r'\s*<p class="disclosure">.*?</p>', '', out, count=1, flags=re.S)
    out = re.sub(r'<aside class="chsad[^"]*".*?</aside>\s*', '', out, flags=re.S)
    out = re.sub(r'\s*<section aria-labelledby="check-h">.*?</section>', '', out, count=1, flags=re.S)
    out = re.sub(r'\s*<section aria-labelledby="qa-h">.*?</section>', '', out, count=1, flags=re.S)
    rules = ('<section aria-labelledby="banned-h">\n'
             '    <h2 id="banned-h">%s</h2>\n'
             '    <p>%s</p>\n'
             '    <details class="fold"><summary>Things you can leave at home</summary><ul class="plain">%s</ul></details>\n'
             '  </section>') % (e(s['rulestitle']), e(s['rulesnote']), ''.join('<li><b>%s</b> <span>%s</span></li>' % (e(a), e(b)) for a, b in s['skip']))
    out = re.sub(r'<section aria-labelledby="banned-h">.*?</section>', lambda m: rules, out, count=1, flags=re.S)
    out = out.replace('<a href="#check-h">Can I bring it?</a>', '').replace('<a href="#banned-h">Not allowed</a>', '<a href="#banned-h">House rules</a>')
    out = re.sub(r'<p class="checked">.*?</p>', '<p class="checked">Facts checked against %s\'s own pages on %s.</p>' % (e(s['name']), e(s['checked'])), out, count=1, flags=re.S)
    out = re.sub(r'<p class="note">Every fact here comes from .*?</p>',
                 '<p class="note">Every fact here comes from %s\'s own pages, which are linked at the bottom. Where they do not say, this page says so. Pack4College has no business relationship with %s.</p>' % (e(s['name']), e(s['name'])),
                 out, count=1, flags=re.S)
    out = re.sub(r'<footer>\s*<p>.*?</p>', '<footer>\n  <p>Pack4College is not affiliated with or endorsed by %s. Prices, housing and rules change, so confirm with the school before you sign up or buy.</p>' % e(s['name']), out, count=1, flags=re.S)
    # the item checker is gone, so its script must not run
    out = out.replace('cin.addEventListener(', 'if (cin) cin.addEventListener(').replace('\n  check(FIRST, true);', '\n  if (cin) check(FIRST, true);')
    return out

ATPI = 'https://atpflightschool.com/faqs/bring/items_for_acpp.html'
ATPH = 'https://atpflightschool.com/housing/index.html'
ATPU = 'https://atpflightschool.com/faqs/uniform_policy.html'
ATPF = 'https://atpflightschool.com/housing/free-housing-special.html'

def atp(slug, city, airport, code, address, complex_, caddr, extra_incl, near, carnote, others, wx):
    page = 'https://atpflightschool.com/locations/%s' % slug
    short = 'ATP %s' % city
    WEATHER['atp-' + slug.split('/')[1].split('-')[0]] = wx
    return dict(
        slug='atp-' + slug.split('/')[1].split('-')[0], short=short, name='ATP Flight School %s' % city, partner='ATP Flight School', pshort='ATP',
        checked='December 2, 2026', state=address.split(', ')[-1][:2],
        metadesc='The ATP Flight School %s packing list: what ATP says to bring for the Airline Career Pilot Program, what ATP housing at %s includes, and what to leave at home.' % (city, complex_),
        lede=('Flight school is not a dorm, and ATP gives you a long list before day one: documents, an iPad, pilot gear and a dress code. '
              'Here is that list, plus what ATP\'s own apartment housing near %s includes.') % airport,
        facts=[('Housing', 'ATP housing', 'Shared furnished apartments at %s, run for Airline Career Pilot Program students.' % complex_),
               ('Roommates', 'Double occupancy', 'ATP describes its housing as shared, double occupancy.'),
               ('Included', 'WiFi and all utilities', 'ATP says phone service is not included.'),
               ('Bed size', 'Twin', 'ATP tells students in its housing to bring linens for a twin mattress.'),
               ('Lease', 'None', 'ATP says there is no lease obligation.'),
               ('Training at', '%s (%s)' % (airport, code), address),
               ('Car', 'You need one', 'ATP lists a vehicle for getting to and from the training center among the things students supply.')],
        factnote=('ATP says housing availability varies by location and class date, and that it confirms housing when you schedule your program and make the non-refundable first payment. '
                  'On December 2, 2026, the %s page said housing was currently available.') % short,
        chslead='', why=[], versus='', prices=[], pricenote='', know=[], applyurl=page, phone='904-595-7950',
        chips=['Headset'], rules=[], banned=[], bannednote='',
        housing=dict(
            title='Where %s students live: ATP housing' % short,
            lead=('ATP offers its own housing to Airline Career Pilot Program students at this training center. On December 2, 2026, its %s page said housing was currently available at %s, %s.') % (city, complex_, caddr),
            includes=['A shared, double-occupancy furnished apartment.', 'WiFi and all utilities. Phone service is not included.',
                      'Business center and recreation facilities, which ATP says every ATP apartment has.', 'No lease obligation.'] + extra_incl,
            cost=("ATP's housing page lists no price. It says Airline Career Pilot Program students can get free housing at select training centers for a limited time, space permitting, "
                  "without naming which centers. Ask Admissions whether it applies to your class date."),
            other='ATP has partnered with FurnishedFinder.com for short-term furnished housing. %s' % near,
            links=[('See ATP housing', ATPH)],
            contact='Or call ATP Admissions at 904-595-7950.'),
        rulestitle='House rules in ATP housing',
        rulesnote=("ATP does not publish house rules or a banned-items list for its apartments, so this page does not guess. "
                   "Ask ATP Admissions before you bring a pet, a grill, a space heater or anything else you are unsure about."),
        listnote=("Taken from ATP's list of what Airline Career Pilot Program students need, checked December 2, 2026. "
                  "Documents, devices, gear and clothes apply wherever you live. The apartment items apply only if you use ATP housing."),
        list=[('Documents', [('Passport or birth certificate', 'An unexpired, valid US passport, or a birth certificate that meets ATP\'s criteria.'),
                             ('FAA first class medical certificate', 'ATP says with no limitations, except for corrective lenses.'),
                             ('Proof of a physical address', 'Not a PO box.'),
                             ('Student pilot certificate', 'On ATP\'s list.'),
                             ('Logbooks and pilot certificates you already have', 'If you are starting with credit for solo or for a private pilot license, bring the logbooks and license that show it.')]),
              ('Devices and apps', [('iPad with WiFi and cellular', 'ATP requires one, running the latest iOS.'),
                                    ('Phone that can text', 'ATP requires a mobile phone with text messaging.'),
                                    ('ForeFlight app', 'ATP says you will need to buy ForeFlight Mobile.'),
                                    ('Jeppesen charts subscription', 'Connected to ForeFlight. ATP says you need it before the instrument stage.'),
                                    ('Laptop (recommended)', 'Recommended, not required, for Zoom ground school.')]),
              ('Pilot gear', [('Headset', 'On ATP\'s list. ATP points students to PilotMall.com.'),
                              ('Kneeboard that holds an iPad', 'On ATP\'s list.'),
                              ('Flashlight with colored lenses', 'ATP names MagLite or Smith & Wesson.'),
                              ('View limiting device', 'On ATP\'s list.'),
                              ('Paper VFR sectional chart', 'ATP says it helps during private pilot training.'),
                              ('Carry-on travel bag', 'On ATP\'s list.'),
                              ('Seat cushion, if you are under 5\'4"', 'ATP lists it for shorter students.')]),
              ('ATP training bundle', [('Your training bundle, checked against the list', 'ATP sends it before class. It includes a manual flight computer, a plotter, a VFR training chart, a Wanaroam flight bag and FAA handbooks.'),
                                       ('ATP hat, solo T-shirt and five polos', 'Also in the bundle, once ATP has your shirt size.')]),
              ('Clothes', [('Chino pants or shorts in khaki, navy or black', 'ATP\'s dress code, worn with a belt. ATP provides the polo shirts.'),
                           ('Closed-toe shoes', 'Clean dress shoes or sneakers. No sandals or flip-flops.'),
                           ('Business casual clothes for checkrides', 'ATP says to ask your instructor for specifics.')]),
              ('Apartment, if you use ATP housing', [('Twin sheets and a pillow', 'ATP says to bring linens for a twin mattress.'),
                                                     ('Towels and bath linens', 'On ATP\'s list for students in ATP housing.'),
                                                     ('Toiletries', 'Not mentioned by ATP, but nobody supplies them.'),
                                                     ('Food for the first few days', 'ATP does not say what the kitchen has. Ask before you pack dishes and pans.')])],
        skip=[('Furniture.', 'ATP housing is furnished.'),
              ('Polo shirts.', 'ATP gives Airline Career Pilot Program students five, in the training bundle.'),
              ('A flight computer, plotter or flight bag.', 'All three come in the ATP training bundle.'),
              ('Twin XL sheets.', 'ATP says to bring linens for a twin mattress.'),
              ('A ball cap for the training center.', 'ATP allows caps only in the aircraft, except its own ATP cap.')],
        faq=[('Where do %s students live?' % short, 'ATP offers its own shared, furnished apartments to Airline Career Pilot Program students at this training center, at %s. Students can also use FurnishedFinder.com, which ATP has partnered with, or nearby hotels.' % complex_),
             ('Is ATP housing free?', 'ATP\'s housing page lists no price. It says Airline Career Pilot Program students can get free housing at select training centers for a limited time, space permitting, but it does not name the centers. Ask ATP Admissions at 904-595-7950.'),
             ('What size sheets do you need?', 'Twin. ATP tells students in its housing to bring linens for a twin mattress.'),
             ('Do you need a car?', carnote),
             ('What does ATP give you before training?', 'A training bundle with training supplements, FAA handbooks, a manual flight computer, a plotter, a VFR training chart, a Wanaroam flight bag, an ATP hat, a solo T-shirt and five polo shirts.'),
             ('What is the dress code at ATP?', 'ATP\'s blue polo, tucked in, with khaki, navy or black chino-style pants or shorts and a belt, and clean closed-toe shoes. ATP says students who do not comply are sent home for the day.'),
             ('Can you bring a pet to ATP housing?', 'ATP does not say. It publishes no house rules for its apartments, so ask Admissions before you plan on it.')],
        trustnote=("ATP's housing page lists no price, and its free housing offer does not say which training centers it covers or when it ends. "
                   "ATP does not publish house rules for its apartments, so this page has no banned-items list."),
        sources=[('ATP Flight School: %s training center' % city, page + '.html'),
                 ('ATP Flight School: housing', ATPH),
                 ('ATP Flight School: items to bring for the Airline Career Pilot Program', ATPI),
                 ('ATP Flight School: uniform policy', ATPU),
                 ('ATP Flight School: free housing special', ATPF)],
        others=others)

W = 'https://en.wikipedia.org/wiki/'
OPEN = [
    atp('north-carolina/charlotte-flight-school-jqf', 'Charlotte', 'Concord Regional Airport', 'JQF', '9101 Aviation Blvd, Concord, NC 28027',
        'Bexley Village at Concord Mills', '312 Hydrangea Circle, Concord',
        ['ATP describes it as a gated community within walking distance of Concord Mills mall.'],
        'ATP\'s Charlotte page also lists nearby hotels near Concord Mills with an ATP rate through extendedstayhotels.com.',
        'Yes. ATP lists a vehicle for getting to and from the training center among the things students supply. Bexley Village is in Concord, and the training center is at Concord Regional Airport.',
        ['ATP Manassas', 'UTI Mooresville'],
        ('Concord', 'Charlotte Douglas Airport, the nearest major station', 52.3, 31.8, 90.3, 43.60, 3.5, NOAA, False)),
    atp('virginia/manassas-flight-school-hef', 'Manassas', 'Manassas Regional Airport', 'HEF', '10660 Skyview Terrace, Manassas, VA 20110',
        'Barrington Park Apartments', '10304 Barrington Park Circle, Manassas',
        ['ATP lists washers and dryers among the apartment features, along with walk-in closets and stainless steel appliances.'],
        'ATP\'s Manassas page also lists nearby hotels, the closest about 2 miles from the training center.',
        'Yes. ATP lists a vehicle for getting to and from the training center among the things students supply. ATP\'s Manassas page also lists car rentals near the airport.',
        ['ATP Charlotte', 'UTI Mooresville'],
        ('Manassas', 'Reagan National Airport in Washington, about 30 miles east, the nearest station in our records', 44.8, 30.1, 89.6, 41.82, 13.7, W + 'Washington,_D.C.', True)),
]

for d in OPEN:
    CHECKED = d['checked']
    out = outfile(d['slug'], d['state'].lower())
    page = neutral(d)
    assert '<aside class="chsad' not in page and 'Collegiate Housing' not in page, (d['slug'], re.findall(r'.{60}Collegiate Housing.{60}', page))
    open(out, 'w').write(page)
    print(out, len(page))
