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

# LIFT Academy, Indianapolis and Galveston. Rebuilt December 7, 2026 as neutral pages: Bryan says CHS does not provide housing
# for LIFT schools, so these pages name no housing company and link only to LIFT's own housing page. LIFT's "Find the Right
# Housing at LIFT Academy" post (published October 7, 2024), read live in a browser on December 7, 2026, still names a housing
# partner; the page says so without naming it and tells students to ask LIFT. Everything else comes from LIFT's own pages.
LIH = 'https://flywithlift.com/life-at-lift/find-the-right-housing-at-lift-academy/'
LIC = 'https://flywithlift.com/life-at-lift/which-campus-is-right-for-you/'
LIL = 'https://flywithlift.com/faqs/where-is-lift-located-are-classes-on-site-or-remote/'
WEATHER['lift-indy'] = ('Indianapolis', 'Indianapolis International Airport', 36.1, 20.9, 85.2, 43.63, 25.5, W + 'Indianapolis', True,
    'Normals for Indianapolis International Airport, 1991 to 2020, from <a href="%sIndianapolis">Wikipedia\'s climate table for Indianapolis</a>' % W)
WEATHER['lift-galveston'] = ('Galveston', "Scholes International Airport", 63.2, 48.9, 91.3, 47.22, 0.1, W + 'Galveston,_Texas', True,
    'Normals for Scholes International Airport, 1991 to 2020, from <a href="%sGalveston,_Texas">Wikipedia\'s climate table for Galveston</a>' % W)

def lift(slug, city, st, airport, facts_extra, lede_extra, carnote, faq_extra, sources_extra, others, unread):
    short = 'LIFT Academy %s' % city
    return dict(
        slug=slug, short=short, name=short, partner='LIFT Academy', pshort='LIFT', checked='December 7, 2026', state=st,
        metadesc='The %s packing list: the student housing options LIFT describes, what to bring to a furnished shared apartment, and what LIFT does not say.' % short,
        lede=('Flight school housing is a furnished apartment, not a dorm. Here is what LIFT says about housing for students in %s, and a starting list of what to bring. %s') % (city, lede_extra),
        facts=[('Housing', 'Shared or referral', 'LIFT describes furnished shared apartments, or a lease you sign directly with a local landlord.'),
               ('Shared apartment', 'Two or three bedrooms', 'Shared and private bedrooms, depending on the unit, LIFT says.'),
               ('Included', 'Furniture, utilities to a cap', 'LIFT says shared units come fully furnished, with a monthly utility allowance.'),
               ('Prices', 'Not listed', "LIFT's housing page lists no prices.")] + facts_extra + [
               ('Car', 'LIFT does not say', 'LIFT says shared housing means you never have to worry about long commutes.')],
        factnote="LIFT's housing page does not say what size the beds are, what the kitchen has or whether internet is included. Ask LIFT before you buy.",
        chslead='', why=[], versus='', prices=[], pricenote='', know=[], applyurl=LIH, phone='',
        chips=['Pets'], rules=[], banned=[], bannednote='',
        housing=dict(
            title='Where %s students live' % short,
            lead=("LIFT's housing page says students can find housing in Indianapolis, Galveston or Myrtle Beach while they complete flight training, "
                  'and describes two options: shared housing and referral housing.'),
            includes=['Shared housing: a two or three bedroom apartment shared with roommates, with shared and private bedrooms depending on the unit.',
                      'Fully furnished, so you do not buy furniture, LIFT says.',
                      'A monthly utility allowance that pays for all utilities up to a cap.',
                      'Roommate coordination, resident assistants and resident life programming.',
                      'Different monthly pricing groups to fit your budget.'],
            cost="LIFT's housing page lists no prices. Ask LIFT what housing costs for your class start before you plan your move.",
            other=('Referral housing: you give your budget and the amenities you want, a housing consultant finds prescreened options from local landlords, '
                   'and you sign a lease directly with the landlord. LIFT says it suits students with good credit who might be moving families or pets.'),
            links=[('See LIFT housing', LIH)],
            contact='Ask LIFT who provides housing for your class start.'),
        rulestitle='House rules in LIFT housing',
        rulesnote=("LIFT's housing page publishes no house rules or banned-items list, so this page does not guess. "
                   'Ask LIFT before you bring a pet, a grill, a space heater or anything else you are unsure about.'),
        listnote=("LIFT's pages read for this list do not include a packing list, so this is Pack4College's own starting list for a furnished shared apartment, "
                  'the setup LIFT describes. Check with your roommates before you buy shared things like a vacuum or a TV.'),
        list=[('Bedroom', [('Sheets that fit your bed', 'LIFT does not say what size the beds are. Ask before you buy.'),
                           ('Pillow, blankets and a comforter', 'LIFT says the apartment is furnished, but does not mention linens.')]),
              ('Bathroom', [('Towels', 'Not mentioned by LIFT.'),
                            ('Shower liner and a bathroom rug', 'You and your roommates set up the bathroom.'),
                            ('Toiletries and a hair dryer', 'Nobody supplies them.'),
                            ('First aid kit and medications', 'Bring what you take.')]),
              ('Kitchen', [('Pots, pans, dishes and silverware', 'LIFT does not say what the kitchen has. Ask before you pack a full set.'),
                           ('Food for the first few days', 'You may not have found the grocery store yet.')]),
              ('Cleaning and laundry', [('Laundry basket and detergent', 'LIFT does not say where laundry is. Ask.'),
                                        ('Hangers', 'For the closet in your bedroom.'),
                                        ('Cleaning supplies and a waste basket', 'Not mentioned by LIFT.'),
                                        ('Vacuum (check with roommates)', 'A shared item. One per apartment is enough.')]),
              ('Power and school', [('Power strip', 'Shared apartments rarely have enough outlets.'),
                                    ('Laptop, phone and chargers', 'Ask LIFT what your program requires.')])],
        skip=[('Furniture.', 'LIFT says shared housing units come fully furnished.'),
              ('A pet, until you ask.', 'LIFT does not publish pet rules for shared housing. It says referral housing suits students moving with pets.')],
        faq=[('Where do %s students live?' % short, "LIFT's housing page describes two options. Shared housing is a furnished two or three bedroom apartment shared with roommates. "
                                                    'Referral housing connects students with local landlords, and you sign a lease directly with the landlord. Ask LIFT who provides housing for your class start.'),
             ('How much is housing at %s?' % short, "LIFT's housing page lists no prices. It says shared housing has different monthly pricing groups. Ask LIFT before you plan your move."),
             ('Is the shared apartment furnished?', 'Yes. LIFT says all shared housing units come fully furnished, with a monthly utility allowance that pays for all utilities up to a cap.'),
             ('How many roommates will you have?', 'LIFT says you share a two or three bedroom apartment with roommates, with shared and private bedrooms depending on the unit.'),
             ('Can you bring a pet?', 'LIFT does not publish pet rules for shared housing, so ask first. LIFT says referral housing, a lease directly with a local landlord, suits students with good credit who might be moving families or pets.'),
             ('Do you need a car in %s?' % city, carnote)] + faq_extra,
        trustnote=("LIFT's housing page, published October 7, 2024, names a housing company. Pack4College could not confirm that company houses LIFT students today, "
                   'so this page does not name it. Ask LIFT who provides housing for your class start. ' + unread),
        sources=[('LIFT Academy: which campus is right for you', LIC),
                 ('LIFT Academy: find the right housing at LIFT Academy (October 7, 2024)', LIH),
                 ('LIFT Academy: where is LIFT located', LIL)] + sources_extra,
        others=others)

OPEN += [
    lift('lift-indy', 'Indianapolis', 'IN', 'Indianapolis International Airport',
         [('Training at', 'Indianapolis International Airport', "LIFT's headquarters. LIFT says it was founded there in 2018."),
          ('Program', 'Pilot flight training', 'LIFT describes a defined career pathway. The airport is the base of operation for Republic Airways.')],
         'LIFT is headquartered at Indianapolis International Airport, and winters there bring real snow, about 25 inches a year.',
         'LIFT does not say. Its housing and campus pages do not mention transit, parking or cars in Indianapolis. LIFT says housing options are only minutes away from the airport. Ask about the commute before you sign.',
         [],
         [('LIFT Academy: housing options at LIFT Academy (2023)', 'https://flywithlift.com/life-at-lift/housing-options-at-lift-academy/')],
         ['Skyborne Airline Academy', 'UTI Lisle', 'UTI Canton', 'UTI Mooresville', 'Tulsa Welding School', 'Escoffier'],
         "LIFT's Indianapolis location page could not be read, so programs and class start dates are not shown."),
    lift('lift-galveston', 'Galveston', 'TX', 'Scholes International Airport',
         [('Training at', 'Scholes International Airport', 'LIFT says its Galveston campus opened in December 2023.'),
          ('Program', 'Pilot flight training', 'LIFT describes a defined pathway to a career as a commercial pilot at Republic Airways.')],
         'LIFT trains at Scholes International Airport Galveston, and says the campus lets students fly right along the Gulf of Mexico.',
         'LIFT does not say. Its Galveston and housing pages do not mention transit, parking or cars. LIFT says that with its shared housing you will never have to worry about long commutes. Ask about the commute before you sign.',
         [('Where does LIFT train in Galveston?', 'LIFT lists its Galveston location at Scholes International Airport Galveston. LIFT says the campus opened in December 2023, lets students fly right along the Gulf of Mexico, '
                                                  'and that students can go from Galveston to downtown Houston in just about an hour.')],
         [('LIFT Academy: Galveston flight school student life', 'https://flywithlift.com/life-at-lift/flight-school-student-life-in-galveston/')],
         ['LIFT Academy Indianapolis', 'UTI Houston', 'TWS Houston', 'UTI Dallas', 'Escoffier Austin', 'Skyborne Airline Academy'],
         "LIFT's locations page could not be read, so class start dates are not shown."),
]

for d in OPEN:
    CHECKED = d['checked']
    out = outfile(d['slug'], d['state'].lower())
    page = neutral(d)
    if d['slug'].startswith('lift-'):   # the packing list is Pack4College's own, so no LIFT page is cited as its source
        page = page.replace('\n    ' + srcline(*d['sources'][2]), '', 1)
    assert '<aside class="chsad' not in page and 'Collegiate Housing' not in page and 'housingservices' not in page and 'CHS' not in re.sub(r'<style>.*?</style>', '', page, flags=re.S), (d['slug'], re.findall(r'.{60}Collegiate Housing.{60}', page))
    open(out, 'w').write(page)
    print(out, len(page))
