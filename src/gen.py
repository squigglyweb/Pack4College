import re, json, html, os
D = os.path.dirname(os.path.abspath(__file__))
CSS = re.search(r'<style>(.*?)</style>', open(D + '/jmu-packing-list.html').read(), re.S).group(1)
e = html.escape

def pick(pid, name, fits, short):
    f = '<span class="fits">Fits %s rules</span>' % e(short) if fits else ''
    return ('<div class="pick"><div class="thumb" aria-hidden="true">Photo</div><div class="pick-body">%s<b>%s</b>'
            '<button type="button" class="shop" id="shop-%s">Shop this pick</button></div></div>') % (f, e(name), pid)

KEEP = ('Christmas', 'Ethernet', 'Command', 'Instant', 'George', 'Blink', 'LED', 'TV', 'UL', '3D', 'Nerf', 'MicroFridge', 'Wi-Fi', 'Ring', 'E-', 'Crock', 'Keurig', 'BBQ', 'DVD', 'AC ', 'A/C', 'RV', 'PC', 'Xbox', 'PlayStation', 'Roku', 'Alexa', 'Bluetooth', 'Scentsy', 'Halloween', 'Greek')
NOART = ('Your', 'Lofting', 'Fish', 'Tape', 'Poster', 'Removable', 'Countertop', 'Cooking', 'Open-', 'Stick', 'Lithium')
WORDS = {'yes': 'Yes', 'no': 'No', 'limits': 'Yes, with limits', 'some': 'Only in some housing', 'grace': 'Only in one hall'}
# ---- question wording (inserted into gen.py) ----
# A label is only asked as "Can you bring ...?" when it is plainly a thing you carry in. Anything else
# (guests, quiet hours, laundry, parking) is asked as "<Label> at <school>: what are the rules?" with no
# Yes/No in front of the answer, because "Can you bring a quiet hours" is not a sentence.
ITEM = re.compile(r"(microwave|fridge|refrigerator|freezer|coffee (maker|pot|machine)s?|keurig|kettle|toaster|air ?fryer|deep fryer|fryer|hot ?plate|grill|griddle|skillet|fry(ing)? pan|"
 r"crock-?pot|slow cooker|instant pot|instapot|pressure cooker|rice cooker|blender|popcorn (popper|maker|machine)|waffle (iron|maker)|panini|sandwich maker|appliances?$|"
 r"candles?|wax (warmer|melt)s?|warmers?$|lamps?$|lanterns?$|string lights|christmas lights|holiday lights|fairy lights|space heaters?|heaters?$|air conditioners?|ac units?|window units?|"
 r"fans?$|humidifiers?|dehumidifiers?|purifiers?|diffusers?|air fresheners?|irons?$|steamers?|vacuums?|tvs?$|televisions?|game consoles?|gaming consoles?|computers?$|laptops?|printers?|"
 r"routers?$|extension cords?|power strips?|surge protectors?|cords?$|adapters?|rugs?$|area rugs?|curtains?$|bed risers?|risers?$|mattress(es)?$|mattress (topper|pad)s?|futons?|couch(es)?|sofas?|"
 r"chairs?$|bean ?bags?|bookcases?|shelves$|mirrors?$|bikes?$|bicycles?|scooters?$|hoverboards?|skateboards?|e-bikes?|mopeds?|motorcycles?|fish$|aquariums?|fish tanks?|"
 r"weapons?$|kni(fe|ves)$|guns?$|firearms?|fireworks$|darts?$|dart ?boards?|weights?$|dumbbells?|barbells?|instruments?$|drums?$|drum sets?|amplifiers?|speakers?$|subwoofers?|stereos?|"
 r"drones?$|waterbeds?|hot tubs?|pools?$|hammocks?|trees?$|plants?$|hookahs?|safes?$|washers?$|dryers?$|dishwashers?|water coolers?|electric blankets?|heated blankets?|heating pads?|"
 r"hair dryers?|straighteners?|curling irons?|sewing machines?|tools?$|generators?|batter(y|ies)$|chargers?$|3d printers?|laminators?|cinder ?blocks?|bricks?$|halogen)", re.I)
NOTITEM = re.compile(r"(^\w+ing\b|guest|visit|quiet|smok|vap|tobacco|alcohol|drug|laundry|parking|internet|curfew|meal|kitchens?$|provided|polic|rules?$|fees?$|storage|service|hours|"
 r"\bin\b|\bfrom\b|\bfor\b|\bwith\b|\buse\b|\bduring\b|\bby\b|limit|size|cable (tv|service)|tv service|inside|outside|indoors?|outdoors?|\bonly\b|allowed|\bnear\b|\bon\b|\bat\b|\bto\b|rental|rent\b|your|own\b|other|extra|large|small appliances with|free|shared|common|community|hall\b|room\b)", re.I)
USEIT = re.compile(r"^(command|3m|adhesive|sticky|mounting|poster|painter|masking|duct|double-sided|removable)?\s*(strips?|hooks?|tape|tack|tacks|putty|nails|screws|thumb ?tacks|push ?pins|stickers|decals|"
 r"contact paper|wallpaper)(\s+(and|or)\s+.*)?$", re.I)
MASS = ('alcohol', 'incense', 'bedding', 'luggage', 'clothing', 'food', 'cookware', 'equipment', 'gear', 'decor', 'lighting', 'putty', 'tack', 'tape', 'paint', 'bleach', 'fish',
        'paraphernalia', 'ammunition', 'gasoline', 'propane', 'fuel', 'charcoal', 'art', 'artwork', 'shelving', 'seating', 'carpet', 'carpeting', 'paper', 'wallpaper', 'furniture', 'halogen')
def phrase(label):
    t = label if label.startswith(KEEP) or (len(label) > 1 and label[1].isupper()) else label[0].lower() + label[1:]
    last = re.split(r'[ -]', label.lower())[-1]
    if not label.startswith(NOART) and not last.endswith('s') and last not in MASS and not re.search(r' and |,', label):
        t = ('an ' if t[0].lower() in 'aeiou' else 'a ') + t
    return t
QOVER = {
 'Nails and thumbtacks': 'Can you use nails or thumbtacks at {s}?', 'Contact paper and wallpaper': 'Can you use contact paper or wallpaper at {s}?',
 'Lofting the bed': 'Can you loft your bed at {s}?', 'Lofting or bunking': 'Can you loft or bunk the beds at {s}?',
 'Bed loft': 'Can you loft your bed at {s}?', 'Loft': 'Can you bring a loft bed to {s}?',
 'Bed lifts and lofts': 'Can you raise or loft your bed at {s}?', 'Your own mattress': 'Can you bring your own mattress to {s}?',
 'Pets': 'Are pets allowed at {s}?', 'Fish': 'Can you keep fish at {s}?', 'Knives': 'Can you have a knife at {s}?',
 'Weapons': 'Are weapons allowed at {s}?', 'Tape': 'Can you use tape on the walls at {s}?',
 'Command strips': 'Can you use Command strips at {s}?', 'Command strips and blue tape': 'Can you use Command strips at {s}?',
 'Command strips and most tapes': 'Can you use Command strips at {s}?', 'Removable Command strips': 'Can you use Command strips at {s}?',
 'Poster putty or Command strips': 'Can you use poster putty or Command strips at {s}?',
 'Poster tape or small tacks': 'Can you use poster tape or tacks at {s}?', 'Thumb tacks': 'Can you use thumbtacks at {s}?',
 'Thumbtacks': 'Can you use thumbtacks at {s}?', 'Nails': 'Can you put nails in the walls at {s}?',
 'Nails and screws': 'Can you put nails or screws in the walls at {s}?', 'Posters': 'Can you hang posters at {s}?',
 'Mirrors and shelves': 'Can you hang a mirror or shelf at {s}?', 'Curtains': 'Can you hang curtains at {s}?',
 'Curtains and tapestries': 'Can you hang curtains or a tapestry at {s}?', 'Tapestry': 'Can you hang a tapestry at {s}?',
 'Recording devices': 'Can you have a Ring camera at {s}?', 'Lamps and bulbs': 'Can you bring a lamp to {s}?',
 'Lithium-ion ride-ons': 'Can you keep an e-scooter or hoverboard at {s}?',
 'Hoverboards and electric ride-ons': 'Can you keep a hoverboard or e-scooter at {s}?',
 'Wall plug-ins': 'Can you use plug-in air fresheners at {s}?', 'Plug-in air fresheners': 'Can you use plug-in air fresheners at {s}?',
 'Baby wipes and flushable wipes': 'Can you use flushable wipes at {s}?', 'Cleaners with bleach': 'Can you use bleach cleaners at {s}?',
 'Duct tape': 'Can you use duct tape at {s}?', 'Double-sided tape': 'Can you use double-sided tape at {s}?',
 'LED light strips with adhesive': 'Can you put up LED strip lights at {s}?', 'LED light strips': 'Can you put up LED strip lights at {s}?',
 'LED strip lights': 'Can you put up LED strip lights at {s}?', 'Self-adhesive LED strip lights': 'Can you put up LED strip lights at {s}?',
 'Flexible LED strip lights': 'Can you put up LED strip lights at {s}?', 'LED strips and hanging lights': 'Can you put up LED strips or hanging lights at {s}?',
 'LED lights': 'Can you put up LED lights at {s}?', 'String lights': 'Can you hang string lights at {s}?',
 'Contact paper, wallpaper and stickers': 'Can you use contact paper or stickers at {s}?',
 'Stickers, contact paper and wallpaper': 'Can you use contact paper or stickers at {s}?',
 'Wall decorations': 'How much of the wall can you decorate at {s}?',
}
def question(label, short):
    """Returns (question, keep the Yes/No in front of the answer?)."""
    if label in QOVER: return QOVER[label].format(s=short), True
    first = re.split(r',| and | or ', label)[0].strip()
    compound = bool(re.search(r',| and ', label))
    if USEIT.match(label) and (label.lower().endswith(('s', 'tape', 'tack', 'putty', 'paper')) ):
        return 'Can you use %s at %s?' % (phrase(label) if not compound else (label if label.startswith(KEEP) else label[0].lower() + label[1:]), short), True
    if ITEM.search(label) and not NOTITEM.search(label) and (not compound or first.lower().endswith('s')):
        return 'Can you bring %s to %s?' % (phrase(label), short), True
    return '%s at %s: what are the rules?' % (label, short), False
def qa_pairs(short, rules):
    out = []
    for r in rules:
        q, yn = question(r[2], short)
        out.append((q, '%s. %s' % (WORDS[r[1]], r[3]) if yn else r[3]))
    return out
def faq_ld(pairs):
    d = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]}
    return '<script type="application/ld+json">' + json.dumps(d).replace('</', '<\\/') + '</script>'

TRUSTNOTE = {
 'ncstate': "NC State's community standards and its what-to-bring page disagree about air fryers. Both versions are shown above.",
 'uncw': 'The only list found was an undated document on a UNCW test site. Treat this page as provisional until it is checked against the live housing site.',
 'wssu': "The school's page still mentions face masks, which suggests parts of it are out of date.",
 'uncp': 'The source guide carries no date.',
 'charlotte': "The school's packing list does not state a mattress size.",
 'ecsu': "The school's page does not state a mattress size, and its move-in dates carry no year.",
 'tamu': "The school's page lists fall move-in dates without a year.",
}
CHECKED = 'November 26, 2026'
def trust(name, note):
    flag = '<p class="flag"><b>Worth knowing</b>%s</p>' % e(note) if note else ''
    return """  <section class="trust" aria-labelledby="trust-h">
    <h2 id="trust-h">How this page was checked</h2>
    <dl class="trustgrid">
      <div><dt>Last checked</dt><dd>%s</dd></div>
      <div><dt>Next check</dt><dd>By May 2027</dd></div>
      <div><dt>Editor</dt><dd>Bryan Somers</dd></div>
    </dl>
    <details class="fold"><summary>How we check</summary>
    <p class="note">Every rule here comes from %s's own housing pages, which are linked at the bottom. Where the school does not say, this page says so. Where the school's pages disagree, both versions are shown. Product picks never change what the rules say.</p>
    </details>
    %s
    <button type="button" class="fix" id="fix-btn">Report a correction</button>
  </section>
""" % (CHECKED, e(name), flag)
def srcline(title, url):
    return '<p class="src">Source: <a href="%s">%s</a>. Checked %s.</p>' % (e(url), e(title), CHECKED)

ROOMCSS = ""
def roomswitch(R):
    if not R: return ''
    btns = ''.join('<button type="button" id="room-%s" data-t="%s" aria-pressed="false">%s</button>' % (k, k, e(l)) for k, l in R['types'])
    return """<section aria-labelledby="room-h">
    <h2 id="room-h">Which housing is it?</h2>
    <div class="switch" id="room-switch" role="group" aria-label="Housing type">%s</div>
    <p class="note" id="room-blurb" role="status"></p>
  </section>
""" % btns
def only(R, kind, key):
    v = R.get(kind, {}).get(key)
    return ' data-only="%s"' % v if v else ''

W = 'https://en.wikipedia.org/wiki/'
NOAA = 'https://www.ncei.noaa.gov/products/land-based-station/us-climate-normals'
# slug: town, station wording, Jan high, Jan low, Jul high, rain in/yr, snow in/yr (None = not in the table), source url, via Wikipedia?
WEATHER = {
 'clemson': ('Clemson', 'the Clemson University station', 53.4, 32.5, 91.0, 52.38, 2.2, W + 'Clemson,_South_Carolina', True),
 'appstate': ('Boone', 'Boone', 41.4, 21.6, 79.0, 59.13, 25.6, W + 'Boone,_North_Carolina', True),
 'charlotte': ('Charlotte', 'Charlotte Douglas Airport', 52.3, 31.8, 90.3, 43.60, 3.5, NOAA, False),
 'uti-mooresville': ('Mooresville', 'Charlotte Douglas Airport, the nearest major station, about 30 miles south', 52.3, 31.8, 90.3, 43.60, 3.5, NOAA, False),
 'tamu': ('College Station', 'Easterwood Airport', 61.7, 41.3, 95.4, 41.75, None, W + 'College_Station,_Texas', True),
 'ncstate': ('Raleigh', 'Raleigh-Durham Airport', 51.9, 31.8, 90.8, 46.07, 5.2, W + 'Raleigh,_North_Carolina', True),
 'unc': ('Chapel Hill', 'Chapel Hill', 50.7, 29.4, 89.5, 48.86, 2.8, W + 'Chapel_Hill,_North_Carolina', True),
 'nccu': ('Durham', 'Raleigh-Durham Airport', 51.9, 31.8, 90.8, 46.07, 5.2, W + 'Durham,_North_Carolina', True),
 'ecu': ('Greenville', 'Greenville', 53.2, 33.0, 90.4, 53.44, 3.3, W + 'Greenville,_North_Carolina', True),
 'uncw': ('Wilmington', 'Wilmington International Airport', 57.2, 36.3, 90.0, 60.15, 0.9, W + 'Wilmington,_North_Carolina', True),
 'uncg': ('Greensboro', 'Piedmont Triad Airport', 49.3, 30.1, 88.5, 43.95, 7.1, W + 'Greensboro,_North_Carolina', True),
 'ncat': ('Greensboro', 'Piedmont Triad Airport', 49.3, 30.1, 88.5, 43.95, 7.1, W + 'Greensboro,_North_Carolina', True),
 'wssu': ('Winston-Salem', 'Smith Reynolds Airport', 48.8, 30.7, 88.0, 43.20, None, W + 'Winston-Salem,_North_Carolina', True),
 'wcu': ('Cullowhee', 'Cullowhee', 48.5, 25.6, 85.3, 54.18, 4.3, W + 'Cullowhee,_North_Carolina', True),
 'uncp': ('Pembroke', 'Lumberton, the nearest station with a full record', 54.4, 33.2, 90.8, 50.83, None, W + 'Lumberton,_North_Carolina', True),
 'ecsu': ('Elizabeth City', 'Elizabeth City', 53.2, 33.6, 88.9, 51.26, 0.2, W + 'Elizabeth_City,_North_Carolina', True),
 'chowan': ('Murfreesboro', 'Murfreesboro', 49.7, 28.7, 87.7, 49.63, 2.6, W + 'Murfreesboro,_North_Carolina', True),
}
def rnd(x): return int(x + 0.5)
def weather(slug):
    if slug not in WEATHER: return ''
    town, station, jh, jl, sh, rain, snow, url, wiki = WEATHER[slug][:9]
    custom = WEATHER[slug][9] if len(WEATHER[slug]) > 9 else None
    tips = []
    if snow is not None and snow >= 10: tips.append('This is real winter. Pack a heavy coat, waterproof boots, gloves and a hat.')
    elif jl <= 34: tips.append('Winter mornings dip to freezing, with little snow. A warm coat and layers will cover it.')
    else: tips.append('Winters are mild. A medium jacket covers most days.')
    if sh >= 88: tips.append('Move-in is hot. Bring a fan and a water bottle.')
    else: tips.append('Summers are mild, and nights cool off early in the fall. Pack a sweatshirt for August.')
    if rain >= 50: tips.append('It rains a lot here, about %d inches a year. Pack a rain jacket and shoes that can get wet.' % rnd(rain))
    elif rain < 15: tips.append('It barely rains here, about %d inches a year. Skip the rain gear and pack for sun: sunscreen, sunglasses and a hat.' % rnd(rain))
    else: tips.append('Pack an umbrella. Rain is spread through the year.')
    if slug in LOCAL: tips.append(LOCAL[slug])
    cells = [('January', '%d° high, %d° low' % (rnd(jh), rnd(jl)), 'Average for the month.'), ('July', '%d° high' % rnd(sh), 'Average for the month.'),
             ('Snow', ('%s inches a year' % ('%g' % snow)) if snow is not None else 'Not in the record', 'Average annual snowfall.' if snow is not None else 'The source table has no snowfall figure.'),
             ('Rain', '%d inches a year' % rnd(rain), 'Average annual precipitation.')]
    facts = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(a), e(b)) for a, b, c in cells)
    src = ('NOAA 1991 to 2020 climate normals for %s, as listed in <a href="%s">Wikipedia\'s climate table</a>' % (e(station), e(url)) if wiki
           else '<a href="%s">NOAA 1991 to 2020 climate normals</a> for %s' % (e(url), e(station)))
    return """<section aria-labelledby="wx-h">
    <h2 id="wx-h">Weather in %s: what to pack for</h2>
    <dl class="facts tight">%s</dl>
    <ul class="plain wx">%s</ul>
    <p class="src">Numbers: %s. The packing advice is ours. Checked November 2026.</p>
  </section>
""" % (e(town), facts, ''.join('<li>%s</li>' % e(t) for t in tips), custom or src)

from urllib.parse import quote_plus
ROOM = {
 'clemson': [('Air conditioning', 'In every building', 'Window and portable units are not allowed.'), ('Laundry', 'Included', 'No change needed. Bring detergent.'),
             ('Hall kitchen', 'Yes', 'Hall kitchens have a microwave.'), ('Mail', 'Not delivered to rooms', 'Packages do not come to rooms or area desks.'),
             ('Breaks', 'Halls close for winter break', 'They stay open for fall break, Thanksgiving and spring break.')],
 'appstate': [('Floors', 'Carpeted in nine halls', 'APH, App Heights, Mountaineer, Doughton, Gardner, LLC, Lovill, Newland and White.')],
 'unc': [('Furniture', 'Bed, desk, chair and dresser', 'Plus a closet or wardrobe and window blinds. The bed lofts.')],
 'ecu': [('Supplied', 'Mattress, fridge and microwave', 'So leave your own fridge and microwave at home.')],
 'wcu': [('Furniture', 'Beds, desks, chairs and drawers', 'Two of each, plus closets. Beds loft or bunk.'), ('Laundry', 'Free', 'Machines are in the halls.')],
 'uncp': [('Furniture', 'Bed, dresser, desk and chair', 'Plus a wardrobe or closet for each resident.'), ('Laundry', 'Free', 'Machines may be used at no cost.')],
 'ncat': [('Furniture', 'Bed, desk and chair', 'Plus a closet, wardrobe or cubby. Dressers vary by hall.')],
 'nccu': [('Kitchens', 'In two halls', 'Eagle Landing and Alston Avenue.')],
 'ecsu': [('Air conditioning', 'Yes', 'Personal units stay home.'), ('Breaks', 'Halls empty for every break', 'Students must leave for Thanksgiving, winter and spring breaks by the posted deadlines.')],
 'chowan': [('Laundry', '$45 a semester included', 'Loaded on the HawksCard. Machines also take HawksBucks or quarters.'), ('Mail', 'Campus box only', 'Items cannot be sent straight to a residence hall.')],
}
OLDROOM = set(ROOM)
ROOM2 = {
 'clemson': [('Cars', 'Not for first-years', 'Starting fall 2026, first-year students living on campus cannot park a car on campus. Exceptions need approval first.')],
 'appstate': [('Cars', 'One lot for first-years', 'Students with under 30 credit hours can buy a State Farm lot permit for $420.'),
              ('Breaks', 'Halls close for winter break', 'The page we found still shows 2022 dates.'),
              ('Mail', 'Pick up at the University Post Office', 'Students pick up everything shipped to campus.')],
 'charlotte': [('Cars', 'Allowed', 'All enrolled students may buy a parking permit.'),
               ('Breaks', 'Halls stay open', 'All residential areas stayed open for Thanksgiving, winter and spring break in 2025-26.'),
               ('Mail', 'Pick up at lower Prospector', 'Smart lockers or the pick-up window. Packages must be under 70 pounds.')],
 'tamu': [('Cars', 'Residents can request a permit', 'Requests from on-campus residents are filled first, but space is limited.'),
          ('Breaks', 'Halls close for winter break', 'Fall 2026 dates are announced during the fall semester.'),
          ('Mail', 'Rent a mailbox', 'Mailboxes are not provided for residence hall residents.')],
 'ncstate': [('Cars', 'By lottery', 'First-year residents can only get a Resident Storage permit, sold by lottery at $240 a semester.'),
             ('Breaks', 'Leave for winter break', 'Residents going home leave within 24 hours of their last exam, and by December 10, 2026.'),
             ('Mail', 'Do not ship ahead', 'Send packages after move-in. Service desks are not open before then.')],
 'unc': [('Cars', 'Not for first-years', 'The parking ordinance bars first-year undergraduates from parking on campus. Hardship exemptions exist.'),
         ('Breaks', 'Halls close for Thanksgiving and winter', 'Ram Village residents may stay. The page still shows 2023 dates.'),
         ('Mail', 'Do not ship ahead', 'UNC says not to send mail or packages before you move in. Pickup is at a Package Center.')],
 'ecu': [('Cars', 'Allowed', 'First-year residents can buy a D lot permit for $314 a year. It is off-site, with a bus to campus.'),
         ('Breaks', 'Halls close for winter break', 'At 10 a.m. on December 10, 2026.'),
         ('Mail', 'Pick up at your neighborhood office', 'West End Dining for West and Central, Ballard East for College Hill.')],
 'uncw': [('Cars', 'Limited', 'Permits are limited and not guaranteed. First-year students register in mid-July.'),
          ('Mail', 'Pick up at Fisher University Union', 'Seahawk Mail does not deliver to residence halls.')],
 'uncg': [('Cars', 'Allowed', 'Freshmen can buy a resident parking permit.'),
          ('Mail', 'Pick up at your postal location', 'Bring the pickup code and a photo ID.')],
 'wcu': [('Cars', 'Allowed', 'The Freshman Resident permit is $428 for the academic year.'),
         ('Breaks', 'Halls empty in December', 'All residence halls must be vacated for the December break.'),
         ('Mail', 'Pick up at the Student Mail Center', 'In A.K. Hinds University Center, weekdays 10:30 to 5.')],
 'uncp': [('Cars', 'Allowed for residents', 'A residential permit is $133 a year. The page has no separate first-year rule.')],
 'ncat': [('Cars', 'Not for first-years', 'First-year students cannot buy a permit or park on campus. Hardship exceptions go through the Dean of Students.')],
 'nccu': [('Cars', 'Permits are limited', 'Sold first come, first served. The policy has no separate first-year rule.'),
          ('Breaks', 'Halls close for winter break', 'Residents leave within 24 hours of their last exam. Halls reopen January 8, 2027.')],
 'wssu': [('Cars', 'Not for freshmen', 'Freshmen are not permitted to have vehicles on campus. There is a hardship form.')],
 'ecsu': [('Cars', 'Allowed', 'A permit is $100 a year. The page has no separate first-year rule.')],
 'chowan': [('Cars', 'Registration included', 'Every student vehicle must be registered, and the decal is included in fees. The handbook has no separate freshman rule.')],
}
for _k, _v in ROOM2.items(): ROOM.setdefault(_k, []).extend(_v)
ROOMSRC = {
 'clemson': [('Clemson first-year parking policy', 'https://www.clemson.edu/campus-life/parking/parking-permits/first-year-policy.html')],
 'appstate': [('App State student parking', 'https://parking.appstate.edu/parking-permits/student-parking-boone-campus'), ('App State closing information', 'https://studentaffairs.appstate.edu/pagesmith/206'), ('App State Post Office', 'https://postoffice.appstate.edu/student-services')],
 'charlotte': [('Charlotte parking FAQs', 'https://pats.charlotte.edu/faqs'), ('Charlotte housing calendars', 'https://housing.charlotte.edu/apply/calendars-and-dates'), ('Charlotte mail for students', 'https://aux.charlotte.edu/mail-package-students/')],
 'tamu': [('Texas A&M resident parking', 'https://transport.tamu.edu/Parking/faqpermit/res.aspx'), ('Texas A&M move out and breaks', 'https://reslife.tamu.edu/moveout/'), ('Texas A&M mail services', 'https://reslife.tamu.edu/mail-shipping-services/')],
 'ncstate': [('NC State student parking', 'https://transportation.ncsu.edu/studentparking/'), ('NC State break housing', 'https://housing.dasa.ncsu.edu/assignments/break-and-transition-housing/'), ('NC State mail and packages', 'https://housing.dasa.ncsu.edu/resident-resources/mail-packages/')],
 'unc': [('UNC first-year parking', 'https://dos.unc.edu/student-support/first-year-parking'), ('UNC break housing', 'https://housing.unc.edu/live/resident-resources/break-housing'), ('UNC mail FAQs', 'https://housing.unc.edu/live/resident-resources/mail-packages/mail-faqs')],
 'ecu': [('ECU student permits', 'https://parking.ecu.edu/ecu-parking/student-permits/'), ('ECU winter break closing', 'https://housing.ecu.edu/?p=25937'), ('ECU student mail', 'https://mailservices.ecu.edu/student-mail-and-packages/')],
 'uncw': [('UNCW parking FAQs', 'https://uncw.edu/seahawk-life/services/parking-transportation/parking/faqs'), ('UNCW student mail', 'https://www.uncw.edu/seahawk-life/services/mail/student')],
 'uncg': [('UNCG parking permits', 'https://parking.uncg.edu/?p=75'), ('UNCG mail and delivery', 'https://hrl.uncg.edu/residents/mail-and-delivery-addresses/')],
 'wcu': [('WCU parking permits and fees', 'https://www.wcu.edu/discover/campus-services-and-operations/parking-and-transportation/registration-permits-and-fees/index.aspx'), ('WCU residential living guidelines', 'https://www.wcu.edu/experience/life-on-campus/residential-living/resources/ResidentialLivingGuidelines2025_2026.pdf')],
 'uncp': [('UNCP parking and transportation', 'https://uncp.edu/campus-life/campus-safety/parking-and-transportation')],
 'ncat': [('NC A&T freshman parking', 'https://ncat.edu/campus-life/student-affairs/departments/dean-of-students/freshmen-parking-permits.php')],
 'nccu': [('NCCU parking policy', 'https://www.nccu.edu/policies/retrieve/191'), ('NCCU winter break closing', 'https://www.nccu.edu/dsa/services/residential-life/winter-break-closing')],
 'wssu': [('WSSU parking', 'https://wssu.edu/about/offices-and-departments/business-and-auxiliary-services/parking-transportation/index.html')],
 'ecsu': [('ECSU parking', 'https://ecsu.edu/police/parking.php')],
}
LOCAL = {'appstate': 'The Blue Ridge Parkway is minutes away. Pack hiking shoes.', 'uncw': 'Wrightsville Beach is a short drive. Pack a swimsuit and a beach towel.',
         'clemson': 'Campus sits on Lake Hartwell. Pack a swimsuit.', 'wcu': 'The Smokies are close. Pack hiking shoes.',
         'uti-mooresville': 'Lake Norman is next door. Pack a swimsuit.',
         'uti-avondale': 'Highs stay at or above 100 degrees from June through August. If you drive, a windshield sunshade earns its keep.'}
def room(slug, short, base):
    if slug not in ROOM: return ''
    facts = ''.join('<div><dt>%s</dt><dd>%s<small>%s</small></dd></div>' % (e(a), e(b), e(c)) for a, b, c in ROOM[slug])
    srcs = ([base] if slug in OLDROOM else []) + ROOMSRC.get(slug, [])
    links = ', '.join('<a href="%s">%s</a>' % (e(u), e(t)) for t, u in srcs)
    return """<section aria-labelledby="room-facts-h">
    <h2 id="room-facts-h">%s rooms, cars and breaks</h2>
    <details class="fold"><summary>Show rooms, cars, mail and breaks</summary>
    <dl class="facts">%s</dl>
    <p class="note">This is what the school's pages say. Where a topic is missing, the pages we read did not cover it.</p>
    <p class="src">Sources: %s. Checked November 26 and 27, 2026.</p>
    </details>
  </section>
""" % (e(short), facts, links)
SPLIT = [  # (case-insensitive pattern, case-sensitive pattern or None, line)
 (r'roommate', None, '%s.'),
 (r'\brent', None, '%s. Decide whether to split the rental.'),
 (r'depends on (the )?(hall|room|unit|complex|building)|\b(most|some|two|three|several) (halls|rooms|suites|housing)|only in|halls? only|suites only|apartments|traditional|by hall|\bplus\b|extra|, or |^only|rooms without|first-years',
  r'[A-Z][a-z]+ Hall\b|\b[Ii]n [A-Z][a-z]+|^Not in [A-Z]|^[A-Z][a-z]+ and [A-Z][a-z]+:', '%s. Check your own hall, then decide who brings it.'),
 (r'not stated|not addressed|not spelled|not named|not on the list|not on its own|no size|size not|limits not|unclear|disagree|differ|check first|ask first|see the handbook|sources?\b|two limits|depends',
  None, '%s. Ask housing before either of you buys one.'),
 (r'do not bring|leave (it|at) home|no personal|^not (allowed|authorized|in )|mostly no|use only what is provided|use the hall|only if provided', None, '%s. Leave it off both lists.'),
 (r'^(provided|included|already|usually provided|shared|built in|full size|kitchen fridge|part of the room|listed with room)|micro-?fridge (provided|in )|^in (the|hall|house|community|common|first-year)|^one (is already|provided)|(kitchens?|lounges|common area|kitchenette) only|^kitchen in',
  None, '%s. Nobody needs to bring one.'),
]
GENERIC = ('Kitchen', 'Kitchens', 'Rental', 'Small', 'Mini', 'Dorm', 'Basic', 'Microfridge', 'MicroFridge', 'Compact', 'Lounges', 'Shared', 'Provided', 'Apartments', 'Suites')
def split_tail(val):
    """One line for the roommate section. 'Provided' must never end in 'decide who brings it'."""
    v = val.rstrip('.')
    for ci, cs, out in SPLIT:
        if (cs and (re.search(cs, v) or (re.match(r'[A-Z][a-z]+ only$', v) and not v.startswith(GENERIC)))) or re.search(ci, v, re.I):
            return out % v
    return '%s. Decide who brings it.' % v
def split(facts):
    rows, seen = [], set()
    for key, word in (('fridge', 'The fridge'), ('microwave', 'The microwave')):
        hit = [f for f in facts if key in f[0].lower()]
        if not hit or hit[0] in seen: continue
        seen.add(hit[0]); val = hit[0][1]
        if 'fridge' in hit[0][0].lower() and 'microwave' in hit[0][0].lower(): word = 'The fridge and microwave'
        tail = split_tail(val)
        rows.append('<li><b>%s.</b> <span>%s</span></li>' % (word, e(tail)))
    rows.append('<li><b>The TV, rug and vacuum.</b> <span>One of each is plenty for a shared room.</span></li>')
    rows.append('<li><b>Cleaning supplies.</b> <span>Split a set instead of buying two.</span></li>')
    return '<details class="fold"><summary>Sort this out with your roommate</summary><ul class="plain">%s</ul></details>' % ''.join(rows)
def go(name):
    return """<section aria-labelledby="go-h">
    <h2 id="go-h">Getting there</h2>
    <p class="note">Hotels near campus fill up for move-in weekend, so book early. On the live site the hotel button becomes a booking link.</p>
    <div class="go">
      <a class="btn" href="https://www.google.com/travel/hotels?q=%s">Find hotels near campus</a>
      <a href="https://www.google.com/maps/search/%s">Find Target and Walmart nearby</a>
    </div>
  </section>
""" % (quote_plus('hotels near ' + name), quote_plus('Target or Walmart near ' + name))

TOPBTN = open(D + '/topbtn.html').read()
ART = 'https://claude.ai/artifact/'
SCHOOL_URLS = {'James Madison': 'V8H2ZJbSSJuGVxpcPnJTZc', 'Clemson': 'P6jhN8eaQTAJMmrMm9E5UG', 'Appalachian State': 'QuJ7DiwDvadrcRGHJoYVhi', 'UNC Charlotte': '2snAeVNFT6PUXniGnPByu7', 'Texas A&M': 'FuS1u3o2kTJUyEiQ3bvFde', 'NC State': 'WDnsJz7a9XnkfdjGyg7bB2', 'UNC Chapel Hill': 'BZMHeQEbatXodQnTakME5x', 'East Carolina': '7441846wgS5rHWnoqFugKz', 'UNC Wilmington': '1gj7fs9AJQEtxcc2ExMb3i', 'UNC Greensboro': 'VZnkuKsejYsHvup1wkKfoN', 'Western Carolina': 'Rr4bdL1fTgBARtWtkyrcT6', 'UNC Pembroke': 'QLMa5CTA21nw4MCjJJDnXW', 'NC A&T': 'UaHtrFEk9TrnMB5B9ZPUfm', 'NC Central': 'UwghgjBA1jFq1RQA8cSrCg', 'Winston-Salem State': 'E4zzoF5SvzEFMCkeX7QD5y', 'Elizabeth City State': '6anDL8xV97kWkzhigLRRGn', 'Chowan': 'ArYNZg1Lt8vZ37UPdok2cA', 'UTI Mooresville': 'TbYrqtHjvysqvWu4B6Zfba'}
STATES = {'clemson': 'sc', 'tamu': 'tx'}
def outfile(slug, state=None):
    st = state or STATES.get(slug, 'nc')
    os.makedirs(D + '/' + st, exist_ok=True)
    return D + '/%s/%s-packing-list.html' % (st, slug)
AD = '''<aside class="adslot" aria-label="Advertising space"><span>Ad space</span><small>Empty in this sample. Reserved so the layout does not shift when ads are added.</small></aside>'''

MONTHS = dict(jan=1, feb=2, mar=3, apr=4, may=5, jun=6, jul=7, aug=8, sep=9, oct=10, nov=11, dec=12)
def stamp(checked, word='Rules'):
    """'November 26, 2026' -> 'Rules checked Nov 2026'."""
    m = re.match(r'([A-Z][a-z]{2})[a-z]* \d+, (\d{4})', checked)
    return '%s checked %s %s' % (word, m.group(1), m.group(2)) if m else '%s checked %s' % (word, checked)
def chip(facts, checked, word='Rules'):
    """The corner of the header. A countdown when the school has posted a move-in date with a year,
    counted in the browser to the first move-in day; once that day passes it falls back to the freshness
    stamp. With no date posted it is the freshness stamp from the start. Never guesses a date."""
    quiet = '<span class="sample quiet">%s</span>' % e(stamp(checked, word))
    for f in facts:
        if f[0] != 'Move-in': continue
        m = re.search(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? (\d{1,2})\b[^,;]{0,14}, (20\d\d)\b', f[1])
        if not m: break
        iso = '%s-%02d-%02d' % (m.group(3), MONTHS[m.group(1).lower()], int(m.group(2)))
        return '<span class="sample" data-movein="%s" data-stamp="%s" title="Counting to the first move-in day the school lists">Move-in %s %d, %s</span>' % (
            iso, e(stamp(checked, word)), m.group(1), int(m.group(2)), m.group(3))
    return quiet
def tidy(page):
    """Last pass over a finished page. Names that end in s take a bare apostrophe (Dallas' own pages, not Dallas's)."""
    page = re.sub(r"\b([A-Z][A-Za-z.&-]*s)'s\b", r"\1'", page)
    return page.replace("campuses's", "campuses'")
def page(s):
    short = s['short']
    R = s.get('rooms', {})
    n = 0
    groups = ''
    lst = [(g, list(items)) for g, items in s['list']]
    for g, it in s.get('extra', []):
        tgt = [x for x in lst if x[0] == g] or [x for x in lst if 'tech' in x[0].lower()] or [lst[-1]]
        tgt[0][1].append(it)
    for gname, items in lst:
        lis = ''
        for it in items:
            n += 1
            name, why = it[0], it[1]
            p = pick('l%d' % n, it[2], it[3] if len(it) > 3 else True, short) if len(it) > 2 else ''
            lk = s.get('links', {}).get(name)
            more = ' <a href="%s">%s</a>' % (e(lk[1]), e(lk[0])) if lk else ''
            lis += ('<li%s><label><input type="checkbox" id="i-%d"><div><b>%s</b><span>%s%s</span></div></label>%s</li>\n'
                    % (only(R, 'only', name), n, e(name), e(why), more, p))
        groups += ('<details class="group"%s><summary><h3>%s</h3><span class="gc"></span></summary><ul class="items">\n%s</ul></details>\n'
                   % ('', e(gname), lis))
        if gname == s['list'][min(1, len(s['list']) - 1)][0]:
            groups += AD + '\n'
    facts = ''.join('<div><dt>%s</dt><dd>%s<small>%s</small></dd></div>' % (e(a), e(b), e(c)) for a, b, c in s['facts'])
    if len(s['facts']) > 4:
        fl = ['<div><dt>%s</dt><dd>%s<small>%s</small></dd></div>' % (e(a), e(b), e(c)) for a, b, c in s['facts']]
        facts = ''.join(fl[:4]) + '</dl><details class="fold"><summary>Show all %d quick facts</summary><dl class="facts">%s</dl></details><dl hidden>' % (len(fl), ''.join(fl[4:]))
    bl = ['<li%s>%s</li>' % (only(R, 'banned', b), e(b)) for b in s['banned']]
    banned = ''.join(bl[:6]) + ('</ul><details class="fold"><summary>Show all %d</summary><ul class="banned">%s</ul></details><ul hidden>' % (len(bl), ''.join(bl[6:])) if len(bl) > 8 else ''.join(bl[6:]))
    exc = ''
    if s.get('exception'):
        exc = '<div class="except"><h3>%s</h3><p>%s</p></div>' % (e(s['exception'][0]), e(s['exception'][1]))
    chips = ''.join('<button type="button" id="chip-%d" data-q="%s">%s</button>' % (i, e(c.lower()), e(c)) for i, c in enumerate(s['chips']))
    skip = ''.join('<li%s><b>%s</b> <span>%s</span></li>' % (only(R, 'skip', a), e(a), e(b)) for a, b in s['skip'])
    faq = ''.join('<details id="faq-%d"><summary>%s</summary><p>%s</p></details>' % (i, e(q), e(a)) for i, (q, a) in enumerate(s['faq']))
    srcs = ''.join('<li><a href="%s">%s</a></li>' % (e(u), e(t)) for t, u in s['sources'])
    others = ''.join('<li class="on"><a href="%s%s">%s</a></li>' % (ART, SCHOOL_URLS[o], e(o)) if o in SCHOOL_URLS else '<li>%s</li>' % e(o) for o in s['others'])
    gear = [('Zip moving totes', 'Soft bags fold flat and ride home with you. Cardboard boxes have to be broken down and hauled out.', 'Heavy-duty zip moving totes, set of 4', False),
            ('Folding hand truck', 'One cart cuts the trips between the car and the room.', 'Folding hand truck with bungee cords', False),
            ('Packing tape and labels', s['tape_note'], 'Packing tape and adhesive labels', False),
            ('Small tool kit', 'For furniture and bed adjustments on move-in day.', 'Compact household tool kit', False)]
    gearhtml = ''.join('<li><div><h3>%s</h3><p>%s</p></div>%s</li>' % (e(a), e(b), pick('g%d' % i, c, f, short)) for i, (a, b, c, f) in enumerate(gear))
    first = s['chips'][0].lower()
    qa = qa_pairs(short, s['rules'])
    qahtml = ''.join('<details id="qa-%d"><summary>%s</summary><p>%s</p></details>' % (i, e(q), e(a)) for i, (q, a) in enumerate(qa))
    ld = faq_ld(list(s['faq']) + qa)
    return tidy('''<title>Pack4College %(short)s Sample</title>
<meta name="description" content="%(theshort)s dorm packing list: bed size, what to bring and what is banned in %(name)s residence halls, checked against the school's own housing rules.">
<meta property="og:title" content="What to Pack for %(name)s: Dorm Packing List and Banned Items">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;500;600;700&display=swap">
<style>%(css)s</style>

<header class="hero">
  <div class="wrap wide">
    <div class="brand"><b>PACK<svg class="h4" viewBox="0 0 120 160" role="img" aria-label="4"><g fill="var(--tape)"><rect x="34" y="128" width="52" height="28" rx="5"/><rect x="22" y="72" width="76" height="66" rx="18"/><rect x="24" y="22" width="16" height="70" rx="8"/><rect x="43" y="8" width="16" height="84" rx="8"/><rect x="62" y="14" width="16" height="78" rx="8"/><rect x="81" y="32" width="16" height="60" rx="8"/><rect x="26" y="98" width="50" height="17" rx="8.5" stroke="var(--band)" stroke-width="4"/></g></svg>COLLEGE</b>%(chip)s</div>
    <h1>What to pack for <em>%(name)s</em></h1>
    <p class="lede">%(theshort)s dorm packing list, built from the school's own housing rules. What to bring, what is banned in the residence halls, and what you can leave at home.</p>
    <p class="checked">Facts checked against %(srcname)s on %(checked)s. Product picks and photos are placeholders until the links are connected.</p>
  </div>
</header>

<div class="wrap wide">
<nav class="jump" aria-label="On this page"><a href="#facts-h">Quick facts</a>%(wxlink)s<a href="#check-h">Can I bring it?</a><a href="#banned-h">Not allowed</a><a href="#list-h">Packing list</a><a href="#faq-h">Questions</a></nav>
<main>

  <p class="disclosure">Some links on this page are affiliate links. If you buy through one, Pack4College may earn a commission at no extra cost to you. Every pick is checked against %(short)s housing rules first.</p>

  %(switch)s
  <section aria-labelledby="facts-h">
    <h2 id="facts-h">%(short)s dorm quick facts</h2>
    <dl class="facts">%(facts)s</dl>
    <p class="note">%(factnote)s</p>
    %(srcl)s
  </section>

  %(weather)s
  %(room)s
  <aside class="sponsor" aria-label="Page sponsor">
    <span class="tagline">%(short)s page sponsor</span>
    <p><b>This spot is open.</b> One local business per school page, shown to families packing for %(short)s.</p>
    <button type="button" id="sponsor-btn">Sponsor this page</button>
  </aside>

  <section aria-labelledby="check-h">
    <h2 id="check-h">Can I bring it to %(short)s?</h2>
    <div class="checker">
      <input type="search" id="check-input" placeholder="Type an item, like %(first)s" aria-label="Item to check" autocomplete="off">
      <div class="chips" id="check-chips">%(chips)s</div>
      <div class="verdict" id="check-out" role="status" aria-live="polite"></div>
    </div>
    <p class="note">Answers come only from %(short)s's published lists. If an item is not here, that does not mean it is allowed.</p>
  </section>

  <section aria-labelledby="banned-h">
    <h2 id="banned-h">%(bannedtitle)s</h2>
    <ul class="banned">%(banned)s</ul>
    %(exc)s
    <p class="note">%(bannednote)s</p>
    <details class="fold"><summary>Things you can leave at home</summary><ul class="plain">%(skip)s</ul></details>
    %(srcl)s
  </section>

  <section aria-labelledby="list-h">
    <h2 id="list-h">What to bring to %(short)s</h2>
    <div class="progress">
      <output id="count" for="list">0 of 0 packed</output>
      <div class="bar" aria-hidden="true"><i id="fill"></i></div>
      <button type="button" id="reset">Clear</button>
    </div>
    <p class="note taphint">Tap a section to open it.</p>
    <div id="list" style="display:flex;flex-direction:column;gap:1.75rem">
%(groups)s
    </div>
    <p class="note"><b>Moving tip.</b> %(tape)s <a href="https://claude.ai/artifact/X5Mioka6CJbfCvmGE2bUcW"><b>See what to pack it with</b></a>.</p>
    %(split)s
  </section>

  %(go)s
  <section class="signup" aria-labelledby="signup-h">
    <h2 id="signup-h">Get the printable %(short)s checklist</h2>
    <p>One page, sized for the fridge door. On the live site this form adds a parent to the email list.</p>
    <p class="by">Checklist sponsor line: open. One business name prints at the bottom of every %(short)s checklist.</p>
    <form id="signup-form" novalidate>
      <input type="email" id="signup-email" placeholder="you@example.com" aria-label="Email address" autocomplete="email">
      <button type="submit" id="signup-btn">Send it</button>
    </form>
    <div role="status" id="signup-status"></div>
  </section>

  <section aria-labelledby="faq-h">
    <h2 id="faq-h">%(short)s move-in questions</h2>
    <div>%(faq)s</div>
  </section>

  %(ad)s

  <section aria-labelledby="qa-h">
    <h2 id="qa-h">%(short)s dorm rules, item by item</h2>
    <p class="note">One direct answer per item, taken from the school's published lists.</p>
    <details class="fold"><summary>Show all %(qan)d answers</summary><div>%(qahtml)s</div></details>
  </section>

%(trust)s
  <section aria-labelledby="next-h">
    <h2 id="next-h">More schools</h2>
    <p class="note">Other schools we have checked.</p>
    <ul class="next">%(others)s</ul>
  </section>

</main>

<footer>
  <p>Pack4College is independent and is not affiliated with or endorsed by %(name)s. Rules change, so confirm with the school's housing office before you buy.</p>
  <p>Sources:</p>
  <ul>%(srcs)s</ul>
</footer>
</div>

<script>
(function () {
  var KEY = "p4c-%(slug)s-packed";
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
      p.style.left = (Math.random() * 100) + "%%"; p.style.background = cols[i %% 3];
      p.style.animationDelay = (Math.random() * 0.5) + "s"; p.style.transform = "rotate(" + (Math.random() * 360) + "deg)";
      box.appendChild(p);
    }
    document.body.appendChild(box);
    setTimeout(function () { if (box.parentNode) box.parentNode.removeChild(box); }, 3000);
  }
  function render() {
    var live = boxes.filter(function (b) { return !b.closest("li").hidden; });
    var n = live.filter(function (b) { return b.checked; }).length;
    count.textContent = n + " of " + live.length + " packed";
    if (live.length && n === live.length) count.textContent = "High four! All " + n + " packed";
    fill.style.width = (live.length ? (n / live.length) * 100 : 0) + "%%";
    Array.prototype.forEach.call(document.querySelectorAll(".group"), function (gp) {
      var gb = Array.prototype.filter.call(gp.querySelectorAll("input"), function (b) { return !b.closest("li").hidden; });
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
  var RULES = %(rules)s;
  var ROOMS = %(roomsjs)s, TYPE = null;
  var SHORT = %(shortjs)s, FIRST = %(firstjs)s;
  var WORD = { yes: "Yes", no: "No", limits: "Yes, with limits", some: "Some housing only" };
  var CLS = { yes: "yes", no: "no", limits: "limits", some: "limits" };
  var cin = document.getElementById("check-input"), cout = document.getElementById("check-out");
  function esc(t) { var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
  function check(q, example) {
    q = (q || "").toLowerCase().trim();
    if (!q) return;
    var hit = null;
    for (var x = 0; x < RULES.length && !hit; x++) { if (RULES[x][0].indexOf(q) !== -1) hit = RULES[x]; }
    for (var i = 0; i < RULES.length && !hit; i++) {
      for (var j = 0; j < RULES[i][0].length; j++) {
        var k = RULES[i][0][j];
        if (q.indexOf(k) !== -1 || (q.length > 2 && k.indexOf(q) === 0)) { hit = RULES[i]; break; }
      }
    }
    if (hit) {
      var st = hit[1], note = hit[3];
      if (TYPE && hit[4] && hit[4][TYPE]) { st = hit[4][TYPE][0]; note = hit[4][TYPE][1]; }
      cout.innerHTML = '<span class="tag">' + (example ? "Example: " : "") + esc(hit[2]) + '</span><strong class="' + CLS[st] + '">' + WORD[st] + '</strong><p>' + esc(note) + '</p>';
    } else {
      cout.innerHTML = '<span class="tag">' + esc(q) + '</span><strong class="unknown">Not on the ' + esc(SHORT) + ' list</strong><p>The school\\'s list is not complete. Ask the housing office before you buy it.</p>';
    }
  }
  cin.addEventListener("input", function () { if (cin.value.trim()) check(cin.value, false); else check(FIRST, true); });
  Array.prototype.forEach.call(document.querySelectorAll("#check-chips button"), function (b) {
    b.addEventListener("click", function () { cin.value = b.getAttribute("data-q"); check(cin.value, false); });
  });
  document.getElementById("sponsor-btn").addEventListener("click", function () { this.textContent = "Sample only. Checkout is not connected yet"; });
  document.getElementById("fix-btn").addEventListener("click", function () { this.textContent = "Corrections form is not connected in this sample"; });
  if (window.matchMedia && window.matchMedia("(min-width: 1040px)").matches) {
    Array.prototype.forEach.call(document.querySelectorAll("details.group, details.fold"), function (d) { d.open = true; });
  }
  function recheck() { if (cin.value.trim()) check(cin.value, false); else check(FIRST, true); }
  function setType(t) {
    TYPE = t;
    Array.prototype.forEach.call(document.querySelectorAll("[data-only]"), function (el) { el.hidden = el.getAttribute("data-only").split(" ").indexOf(t) === -1; });
    Array.prototype.forEach.call(document.querySelectorAll(".group"), function (gp) { gp.hidden = !gp.querySelector("li:not([hidden])"); });
    Array.prototype.forEach.call(document.querySelectorAll("#room-switch button"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-t") === t ? "true" : "false"); });
    document.getElementById("room-blurb").textContent = ROOMS.blurbs[t];
    try { localStorage.setItem(KEY + "-room", t); } catch (e) {}
    render(); recheck();
  }
  if (ROOMS) {
    var start = ROOMS.first;
    try { var sv = localStorage.getItem(KEY + "-room"); if (sv && ROOMS.blurbs[sv]) start = sv; } catch (e) {}
    Array.prototype.forEach.call(document.querySelectorAll("#room-switch button"), function (b) {
      b.addEventListener("click", function () { setType(b.getAttribute("data-t")); });
    });
    setType(start);
  } else { check(FIRST, true); render(); }
})();
</script>
%(topbtn)s
%(ld)s
''' % dict(chip=chip(s['facts'], CHECKED), checked=CHECKED, theshort=e(short if short.startswith('The ') else 'The ' + short), short=e(short), name=e(s['name']), css=CSS + ROOMCSS, srcname=e(s['srcname']), facts=facts, factnote=e(s['factnote']),
           first=e(first), chips=chips, bannedtitle=e(s['bannedtitle']), banned=banned, exc=exc, bannednote=e(s['bannednote']),
           groups=groups, gear=gearhtml, skip=skip, faq=faq, others=others, srcs=srcs, slug=s['slug'],
           rules=json.dumps([r + [R['rules'][r[2]]] if r[2] in R.get('rules', {}) else r for r in s['rules']]), switch=roomswitch(R),
           roomsjs=json.dumps(dict(first=R['types'][0][0], blurbs=R['blurbs']) if R else None), qahtml=qahtml, qan=len(qa), topbtn=TOPBTN, room=room(s['slug'], short, s['sources'][0 if s['slug'] == 'appstate' else -1]), split=split(s['facts']), go=go(s['name']), weather=weather(s['slug']), wxlink='<a href="#wx-h">Weather</a>' if s['slug'] in WEATHER else '', tape=e(s['tape_note']), ld=ld, ad=AD, srcl=srcline(*s['sources'][0]), trust=trust(s['name'], TRUSTNOTE.get(s['slug'], '')), shortjs=json.dumps(short), firstjs=json.dumps(first)))

NO2027 = ('Move-in', '2027 dates not posted', 'Check back in spring.')
S = []

S.append(dict(slug='clemson', short='Clemson', name='Clemson University', srcname='Clemson Home pages',
  facts=[('Bed size', 'Twin XL', 'Full-size in Douthit Hills West, Buildings A to D'),
         ('Microwave', 'Not in residence halls', 'Allowed only in apartment kitchens. MicroFridge rental is offered.'),
         ('Mini-fridge', 'Up to 3.6 cubic feet', 'Anything larger is prohibited.'),
         ('Hanging things', 'Push pins or white tack', 'No screws or nails. Clemson reports drywall damage from Command strips.'),
         ('Laundry and printing', 'Both included', 'No laundry change needed, and each student gets a printing quota.'),
         NO2027],
  factnote='Beds are modular and can be raised without a kit. Outside loft kits are not allowed.',
  bannedtitle='Not allowed in University Housing',
  banned=['Microwaves in residence halls', 'Rice cookers, toaster ovens and hot plates', 'Extension cords', 'Air conditioners and space heaters',
          'Candles, wax warmers and incense', 'Halogen lamps', 'Refrigerators over 3.6 cubic feet', 'LED strip lights stuck on with adhesive',
          'Screws and nails in walls', 'Ceiling parachute canopies', 'Hoverboards', 'Grills', 'Fog, smoke and haze machines',
          'Wireless routers', 'Outside loft kits', 'Pets other than fish (10 gallon tank max)', 'Weapons, explosives and fireworks'],
  exception=('Different in apartments', 'Apartment kitchens may have microwaves, toasters (not toaster ovens), George Foreman grills, panini presses, slow cookers, blenders and coffee makers.'),
  bannednote='Curtains must be fire resistant. Clemson asks residents not to flush wipes, even ones labeled flushable.',
  chips=['Microwave', 'Mini fridge', 'Command strips', 'Loft kit', 'Printer'],
  rules=[[['microwave'], 'some', 'Microwave', 'Prohibited in residence halls. Allowed only in apartment kitchens. Clemson offers MicroFridge rental.'],
         [['toaster oven', 'rice cooker', 'hot plate'], 'no', 'Toaster oven, rice cooker or hot plate', 'Prohibited in all University Housing.'],
         [['toaster'], 'some', 'Toaster', 'Allowed in apartment kitchens only. Toaster ovens are prohibited everywhere.'],
         [['fridge', 'refrigerator'], 'limits', 'Mini-fridge', 'Allowed up to 3.6 cubic feet.'],
         [['command', 'hook'], 'limits', 'Command strips', 'Not banned, but Clemson reports drywall damage and recommends other hooks. In cinder block halls they may be the best option.'],
         [['loft'], 'no', 'Loft kit', 'Outside loft kits are not allowed. Beds are modular and can be raised without one.'],
         [['printer'], 'yes', 'Printer', 'Allowed, but Clemson says it is not needed. Students get a printing quota each semester.'],
         [['extension cord'], 'no', 'Extension cord', 'Prohibited. Bring a power strip.'],
         [['led', 'strip light'], 'limits', 'LED strip lights', 'Only if plugged directly into a wall outlet and not stuck on with adhesive strips.'],
         [['candle', 'wax', 'incense'], 'no', 'Candles, wax warmers and incense', 'Prohibited in all University Housing.'],
         [['heater', 'air condition'], 'no', 'Space heater or air conditioner', 'Prohibited in all University Housing.'],
         [['router'], 'no', 'Wireless router', 'Prohibited in University Housing.'],
         [['hoverboard'], 'no', 'Hoverboard', 'Prohibited in all University Housing.'],
         [['fish', 'aquarium'], 'limits', 'Fish', 'The only pet allowed. The tank cannot be larger than 10 gallons.'],
         [['pet', 'dog', 'cat'], 'no', 'Pets', 'Only fish are allowed. For an emotional support animal, contact Student Accessibility Services.'],
         [['curtain'], 'limits', 'Curtains', 'Allowed if fire resistant. Clemson recommends a tension rod.'],
         [['tv', 'television'], 'yes', 'TV', 'On the bring list. Clemson suggests a laptop, tablet or mini-projector to save space.'],
         [['nail', 'screw'], 'no', 'Nails and screws', 'No drilling or nailing. Use push pins or white sticky tack.']],
  list=[('Sleep', [('Twin XL sheets, two sets', 'Twin XL everywhere except Douthit Hills West, which needs full-size bedding.', 'Twin XL sheet set'),
                   ('Mattress cover or topper', 'On the Clemson bring list. Match the size to your hall.', 'Twin XL mattress topper'),
                   ('Pillows and blankets', 'Bedding is not provided.')]),
        ('Power and tech', [('Power strip', 'Extension cords are prohibited, so this is the only way to add outlets.', 'Surge-protected power strip'),
                            ('Laptop', 'Clemson recommends laptops by major. The newest list we found covers 2024-2025, so check with an advisor before buying.'),
                            ('Flashlight and batteries', 'On the Clemson bring list.')]),
        ('Bath and laundry', [('Shower flip-flops', 'For shared bathrooms.'),
                              ('Towels and toiletries', 'Bath, hand and washcloth.'),
                              ('Laundry basket, HE detergent and softener', 'Machines are high efficiency. Laundry is included, so skip the quarters.'),
                              ('Shower curtain and toilet paper (suites and apartments)', 'Residents with their own bathroom supply and clean it themselves.')]),
        ('Room', [('Push pins or white sticky tack', 'What Clemson says to hang posters with.', 'Push pins and white mounting tack'),
                  ('Storage bins or crates', 'Clemson suggests crates for storage.'),
                  ('Broom and dustpan or small vacuum', 'On the Clemson bring list.'),
                  ('Bowl, plate, flatware and a can opener', 'On the Clemson bring list.'),
                  ('Trash can', 'On the Clemson bring list.'),
                  ('Hangers', 'On the Clemson bring list.'),
                  ('Folding chair or inflatable seating', 'Clemson suggests these over a futon.'),
                  ('Umbrella, raincoat and boots', 'On the Clemson bring list.'),
                  ('First aid kit and medicine', 'On the Clemson bring list.'),
                  ('Reusable water bottle', 'On the Clemson bring list.')]),
        ('Kitchen', [('A kitchen appliance or two', 'Apartment kitchens may have a microwave, toaster, slow cooker, blender, coffee maker, panini press or George Foreman grill.'),
                     ('Skip the toaster oven', 'Toasters are fine in an apartment kitchen. Toaster ovens are prohibited everywhere.')])],
  links={'Laptop': ("See Clemson's recommended laptops", 'https://hdkb.clemson.edu/phpkb/article.php?id=1534')},
  rooms=dict(types=[('hall', 'Residence hall'), ('suite', 'Suite'), ('apartment', 'Apartment')],
    blurbs={'hall': 'Showing a residence hall room with a shared hall bathroom.',
            'suite': 'Showing a suite. You have your own bathroom, so you supply it and clean it. Appliance rules stay the same as a residence hall, because only apartment kitchens get the exceptions.',
            'apartment': 'Showing an apartment. The kitchen opens up microwaves, toasters and a few other appliances, and you supply and clean your own bathroom.'},
    only={'Shower curtain and toilet paper (suites and apartments)': 'suite apartment', 'Shower flip-flops': 'hall',
          'A kitchen appliance or two': 'apartment', 'Skip the toaster oven': 'apartment'},
    banned={'Microwaves in residence halls': 'hall suite'},
    skip={'A microwave.': 'hall suite'},
    rules={'Microwave': {'hall': ['no', 'Prohibited in residence halls. Clemson offers MicroFridge rental.'],
                         'suite': ['no', 'Allowed only in apartment kitchens. Clemson offers MicroFridge rental.'],
                         'apartment': ['yes', 'Allowed in apartment kitchens.']},
           'Toaster': {'hall': ['no', 'Allowed in apartment kitchens only.'], 'suite': ['no', 'Allowed in apartment kitchens only.'],
                       'apartment': ['yes', 'Allowed in apartment kitchens. Toaster ovens are still prohibited.']}}),
  tape_note='Label every bag with name, hall and room number. Clemson asks families to use as few boxes as possible.',
  skip=[('A microwave.', 'Prohibited in residence halls. Rent the MicroFridge if you want one.'),
        ('A printer.', 'Clemson gives each student a printing quota.'),
        ('Quarters for laundry.', 'Laundry is included.'),
        ('A loft kit.', 'Not allowed, and the beds raise without one.'),
        ('A futon.', 'Clemson suggests folding or inflatable seating to save space.'),
        ('A big refrigerator.', 'The limit is 3.6 cubic feet.')],
  faq=[('Which beds are not Twin XL?', 'Douthit Hills West, Buildings A, B, C and D, has full-size beds. Everywhere else is Twin XL.'),
       ('What can I hang things with?', 'Push pins or white sticky tack. No screws or nails. Clemson has seen drywall damage from Command strips and suggests over-the-door, magnetic or suction hooks, though in cinder block halls Command strips may be the best option.'),
       ('Who cleans the bathroom?', 'Custodial staff clean common bathrooms. If your room, suite or apartment has its own sink, bathroom or kitchenette, you clean it.'),
       ('Can my student have a pet?', 'Fish only, in a tank of 10 gallons or less. For an emotional support animal, contact Student Accessibility Services.')],
  sources=[('Clemson Home: packing list', 'https://www.clemson.edu/housing-dining/residential-resources/packing-list.html'),
           ('Clemson Home: housing policies', 'https://www.clemson.edu/housing-dining/residential-resources/policies-1.html')],
  others=['James Madison', 'Appalachian State', 'UNC Charlotte', 'Texas A&M']))

S.append(dict(slug='appstate', short='App State', name='Appalachian State University', srcname='App State University Housing pages',
  facts=[('Sheets', 'Wait for your room', 'The school says to choose the size after you get your assignment.'),
         ('Microwave', 'One per room', '1200 watts or 10 amps max. None extra in a MicroFridge room.'),
         ('Mini-fridge', 'One per room', 'None extra in a MicroFridge room or in Appalachian Heights.'),
         ('Power strip', 'One, UL approved', 'No more than 6 sockets. Extension cords are banned.'),
         ('Hanging things', 'Poster putty or painter\'s tape', 'Command strips are on the banned list.'),
         NO2027],
  factnote='Rooms in APH, App Heights, Mountaineer, Doughton, Gardner, LLC, Lovill, Newland and White are already carpeted, so skip the rug there.',
  bannedtitle='Banned in the residence halls',
  banned=['Command strips, duct tape, double-sided tape and clear tape', 'Extension cords and multi-plug adapters', 'Any appliance over 1200 watts or 10 amps',
          'Toasters, toaster ovens, hot plates and coffee pots with open coils', 'Deep fryers and electric grills', 'Electric blankets',
          'Electric and kerosene heaters', 'Air conditioners and ceiling fans', 'Candles and incense, even as decoration', 'Halogen lamps and lava lamps',
          'Multi-bulb lamps with plastic shades', 'Wireless routers', 'Lofts, unless the University provides them', 'Personal mattresses and waterbeds',
          'Cinder blocks', 'Nails and screws in walls', 'Power tools', 'Mopeds, motorbikes and scooters', 'Pets, except fish in a tank of 10 gallons or less',
          'Knives and other weapons, with narrow exceptions'],
  exception=('Bed risers: six halls only', 'Bed risers are banned except in Cannon, Cone, Frank, Mountaineer, East and Summit.'),
  bannednote='The knife rule has exceptions for food preparation tools and personal shaving razors.',
  chips=['Command strips', 'Bed risers', 'Coffee pot', 'Electric blanket', 'Microwave'],
  rules=[[['command', 'duct tape', 'scotch', 'double-sided', 'masking'], 'no', 'Command strips and most tapes', 'On the banned list as adhesives that may damage walls. The bring list names poster putty and painter\'s tape.'],
         [['riser'], 'some', 'Bed risers', 'Allowed only in Cannon, Cone, Frank, Mountaineer, East and Summit.'],
         [['coffee'], 'no', 'Coffee pot', 'Coffee pots are listed with open-coil appliances on the banned list. Ask University Housing about a pod machine before buying.'],
         [['electric blanket'], 'no', 'Electric blanket', 'On the banned list.'],
         [['microwave'], 'limits', 'Microwave', 'One per room, 1200 watts or 10 amps max. Not allowed in rooms that have a MicroFridge, or in Appalachian Heights.'],
         [['fridge', 'refrigerator'], 'limits', 'Small refrigerator', 'One per room. Not allowed in rooms that have a MicroFridge, or in Appalachian Heights.'],
         [['toaster', 'hot plate', 'fryer', 'grill'], 'no', 'Open-coil cooking appliances', 'Toasters, toaster ovens, hot plates, deep fryers and electric grills are banned.'],
         [['extension cord', 'adapter'], 'no', 'Extension cords and multi-plug adapters', 'Banned. One UL-approved power strip with up to 6 sockets is allowed.'],
         [['power strip', 'surge'], 'limits', 'Power strip', 'One, UL approved, with no more than 6 sockets.'],
         [['loft'], 'no', 'Loft', 'Not allowed unless provided by the University.'],
         [['heater'], 'no', 'Heater', 'Electric and kerosene heaters are banned.'],
         [['candle', 'incense'], 'no', 'Candles and incense', 'Banned, including for decoration.'],
         [['lava', 'halogen'], 'no', 'Lava or halogen lamp', 'Banned.'],
         [['router'], 'no', 'Wireless router', 'Banned.'],
         [['fan'], 'yes', 'Free-standing fan', 'On the bring list. Ceiling fans are banned.'],
         [['rug', 'carpet'], 'yes', 'Rug', 'On the bring list. Several halls are already carpeted.'],
         [['fish', 'aquarium'], 'limits', 'Fish', 'The only pet allowed, in a tank of 10 gallons or less.'],
         [['pet', 'dog', 'cat'], 'no', 'Pets', 'Banned, except fish.'],
         [['bike', 'bicycle'], 'yes', 'Bicycle', 'On the bring list, with a U-lock.'],
         [['tv', 'television'], 'yes', 'TV', 'A digital cable-ready TV is on the bring list.'],
         [['mattress'], 'no', 'Your own mattress', 'Personal mattresses are banned.']],
  list=[('Sleep', [('Sheets, after you get your room', 'Sizes vary, so the school says to wait for your assignment.'),
                   ('Mattress pad', 'On the App State bring list. Match it to your assigned bed.'),
                   ('Pillows, blankets and comforter', 'Electric blankets are banned, so pack warm regular ones.')]),
        ('Power and tech', [('One UL-approved power strip, 6 sockets or fewer', 'The only way to add outlets. Extension cords and multi-plug adapters are banned.', 'UL-listed 6-outlet power strip'),
                            ('Computer and Ethernet cable', 'On the App State bring list.'),
                            ('Desk lamp', 'Not halogen, and no multi-bulb lamps with plastic shades.', 'Single-bulb LED desk lamp'),
                            ('Flashlight', 'On the App State bring list.')]),
        ('Bath and laundry', [('Shower flip-flops and shower caddy', 'For shared bathrooms.', 'Mesh shower caddy'),
                              ('Towels, washcloths and toiletries', 'On the App State bring list.'),
                              ('Laundry basket, detergent and dryer sheets', 'On the App State bring list.')]),
        ('Room', [('Poster putty and painter\'s tape', 'What the bring list names for walls. Command strips are banned.', 'Poster putty and painter\'s tape'),
                  ('Free-standing fan', 'On the bring list. Air conditioners are banned.', 'Free-standing fan'),
                  ('Rug, if your hall is not carpeted', 'Check the carpeted halls list under Quick facts first.'),
                  ('Storage containers', 'On the App State bring list.'),
                  ('Hangers and a trash can', 'On the App State bring list.'),
                  ('Mop, broom and cleaning supplies', 'On the App State bring list.'),
                  ('Umbrella, rain coat and boots', 'All three are on the school\'s own list.'),
                  ('Bicycle with a U-lock (optional)', 'On the App State bring list.'),
                  ('Prescriptions and health insurance information', 'Filled and up to date, including glasses and contacts.')])],
  tape_note='Duct tape and most household tapes are banned on walls and doors, so keep packing tape for the boxes only.',
  skip=[('Command strips.', 'Banned as an adhesive that may damage walls.'),
        ('A coffee pot or toaster.', 'Both are on the open-coil banned list.'),
        ('An electric blanket.', 'Banned.'),
        ('Bed risers, unless you are in one of six halls.', 'Cannon, Cone, Frank, Mountaineer, East and Summit only.'),
        ('A second microwave or fridge.', 'One of each per room, and none extra in a MicroFridge room.'),
        ('Your own mattress.', 'Personal mattresses are banned.')],
  faq=[('Which sheets should we buy?', 'Wait. App State tells students to choose a sheet size after they receive a room assignment.'),
       ('Can we bring a microwave and fridge?', 'One of each per room, each under 1200 watts or 10 amps. If the room has a MicroFridge, neither is allowed. Appalachian Heights apartments have a full kitchen, so no extras there.'),
       ('How do we hang posters?', 'The bring list names poster putty and painter\'s tape. Command strips, duct tape, double-sided tape, nails and screws are banned.'),
       ('Can my student smoke or vape in the hall?', 'No. App State is a smoke-free campus, and electronic cigarettes are on the banned list.')],
  sources=[('App State University Housing: what to bring', 'https://housing.appstate.edu/pagesmith/12'),
           ('App State University Housing: what not to bring', 'https://housing.appstate.edu/pagesmith/13')],
  others=['James Madison', 'Clemson', 'UNC Charlotte', 'Texas A&M']))

S.append(dict(slug='charlotte', short='UNC Charlotte', name='UNC Charlotte', srcname='the UNC Charlotte Housing packing list',
  facts=[('Bed size', 'Check your hall', 'The school\'s packing list does not give a mattress size.'),
         ('Microwave', 'Allowed', 'On the school\'s small appliance list.'),
         ('Mini-fridge', 'Up to 4.5 cubic feet', 'Fridge or MicroFridge combination unit.'),
         ('Power strip', 'Needs a switch or fuse', 'Multi-plug cords and outlets without a fuse are prohibited.'),
         ('Hanging things', 'Small tacks or push pins', 'The school warns that Command strips can damage walls.'),
         NO2027],
  factnote='Bed risers are on the bring list. Loft beds are prohibited.',
  bannedtitle='Prohibited in all residential areas',
  banned=['Air fryers, deep fryers, rice cookers and popcorn machines', 'Hot plates and open-coil burners', 'Space heaters', 'Candles with wicks and incense',
          'Halogen lamps and bulbs', 'Loft beds', 'Personal wireless routers and antennas', 'LED light strips with adhesive', 'Ceiling tapestries',
          'Multi-plug extension cords and outlets without a fuse', 'Devices that are not UL approved', 'Hoverboards, e-scooters and other lithium-ion ride-ons',
          'Recording devices such as Ring cameras', '3D printers and laminators', 'Extra door locks', 'Live Christmas trees', 'Aquariums over 10 gallons',
          'Pets other than fish, outside approved cases', 'Weapons, as defined by University Policy 702'],
  exception=('Allowed only in apartment kitchens', 'Air fryers, regular toasters, toaster ovens, George Foreman grills, Instant Pots, rice cookers, electric woks and griddles, and stovetop kettles.'),
  bannednote='Pet-friendly housing, approved emotional support animals and service animals are the exceptions to the pet rule.',
  chips=['Air fryer', 'Bed risers', 'Loft bed', 'Ring camera', 'Electric kettle'],
  rules=[[['air fryer', 'airfryer'], 'some', 'Air fryer', 'Prohibited in residential areas. Permitted only in apartment kitchens.'],
         [['riser'], 'yes', 'Bed risers', 'On the school\'s bring list.'],
         [['loft'], 'no', 'Loft bed', 'Prohibited in all residential areas.'],
         [['ring', 'camera', 'recording'], 'no', 'Recording devices', 'Recording devices such as Ring cameras are prohibited.'],
         [['electric kettle', 'electric tea'], 'yes', 'Electric tea kettle', 'On the small appliance list. Stovetop kettles are for apartment kitchens only.'],
         [['kettle'], 'some', 'Stovetop kettle', 'Apartment kitchens only. An electric tea kettle is allowed in rooms.'],
         [['toaster', 'instant pot', 'rice cooker', 'pressure cooker', 'george foreman', 'grill', 'griddle', 'wok'], 'some', 'Countertop cooking appliances', 'Permitted only in apartment kitchens.'],
         [['microwave'], 'yes', 'Microwave', 'On the small appliance list.'],
         [['fridge', 'refrigerator'], 'limits', 'Mini-fridge', 'Allowed up to 4.5 cubic feet, including a MicroFridge combination unit.'],
         [['power strip', 'surge'], 'limits', 'Power strip', 'Must have an on/off switch or a built-in fuse or circuit breaker.'],
         [['extension cord'], 'limits', 'Extension cord', 'Multi-plug extension cords without a fuse are prohibited.'],
         [['coffee'], 'yes', 'Coffee maker', 'On the small appliance list.'],
         [['iron'], 'limits', 'Iron', 'Allowed with automatic shutoff.'],
         [['led', 'strip light'], 'no', 'LED light strips with adhesive', 'Prohibited.'],
         [['tapestry', 'tapestries'], 'limits', 'Tapestry', 'Ceiling tapestries are prohibited.'],
         [['command'], 'limits', 'Command strips', 'Not prohibited, but the school warns they damage walls when removed improperly and suggests tacks or push pins.'],
         [['hoverboard', 'scooter', 'e-bike', 'ebike'], 'no', 'Lithium-ion ride-ons', 'Hoverboards, scooters and similar devices may not be kept in a room, unless approved through the Office of Disability.'],
         [['3d printer', 'laminator'], 'no', '3D printers and laminators', 'Prohibited.'],
         [['router'], 'no', 'Wireless router', 'Personal routers are prohibited.'],
         [['heater'], 'no', 'Space heater', 'Prohibited.'],
         [['candle', 'incense'], 'no', 'Candles and incense', 'Candles with wicks, incense and open flames are prohibited.'],
         [['knife', 'knives'], 'limits', 'Knives', 'Kitchen knives for food preparation are permitted. A pocket or utility knife of 3 inches or less is allowed. Bowie knives, daggers and switchblades are prohibited.'],
         [['fish', 'aquarium'], 'limits', 'Fish', 'Allowed in a tank of 10 gallons or less.'],
         [['pet', 'dog', 'cat'], 'some', 'Pets', 'Only in pet-friendly housing, or as an approved ESA or service animal.'],
         [['printer'], 'limits', 'Printer', 'A regular printer is on the bring list. 3D printers are prohibited.'],
         [['fan'], 'yes', 'Fan', 'An oscillating or box fan is on the bring list.']],
  list=[('Sleep', [('Pillow, sheets and blankets', 'Confirm your hall\'s mattress size before buying sheets. The school\'s list does not state one.'),
                   ('Bed risers', 'On the bring list. Loft beds are prohibited, so risers are how you gain storage.', 'Adjustable bed risers')]),
        ('Power and tech', [('Power strip with an on/off switch or fuse', 'The school requires a switch or a built-in fuse or circuit breaker.', 'Power strip with switch and circuit breaker'),
                            ('Ethernet cable (RJ-45)', 'On the bring list. Personal routers are prohibited.'),
                            ('Coaxial cable, if bringing a TV', 'The list calls for a CATV-grade coaxial jumper.'),
                            ('Desk lamp', 'Not halogen.', 'LED desk lamp'),
                            ('Portable phone charger', 'On the bring list.')]),
        ('Small appliances', [('Mini-fridge, 4.5 cubic feet or less', 'The one stated appliance limit.', 'Compact refrigerator, 4.5 cubic feet or less'),
                              ('Microwave', 'On the small appliance list.'),
                              ('Coffee maker or electric tea kettle', 'Both are on the list. Stovetop kettles are not for rooms.'),
                              ('Iron with automatic shutoff', 'Only with auto shutoff. A steamer is also listed.')]),
        ('Bath and laundry', [('Towels and toiletries', 'On the bring list.'),
                              ('Toilet paper (suites and apartments)', 'On the bring list for those room types.'),
                              ('Laundry basket and detergent', 'On the bring list.')]),
        ('Room', [('Small tacks or push pins', 'What the school suggests for decor.', 'Push pins and small tacks'),
                  ('Oscillating or box fan', 'On the bring list.', 'Oscillating fan'),
                  ('Lockable container for valuables', 'On the bring list.', 'Small lockable storage box', False),
                  ('Cleaning supplies and trash bags', 'Disinfectant, broom, mop or vacuum.'),
                  ('Hangers', 'On the bring list.'),
                  ('First aid kit and labeled prescriptions', 'Thermometer, bandages and the basics.'),
                  ('Bicycle and lock (optional)', 'On the bring list.'),
                  ('Umbrella', 'On the bring list.')])],
  tape_note='Label each box with name, building, room number and cell phone number, which is what the school asks for on move-in day.',
  skip=[('An air fryer.', 'Prohibited outside apartment kitchens.'),
        ('A loft bed.', 'Prohibited. Bring risers.'),
        ('Stick-on LED strip lights.', 'Prohibited when they use adhesive.'),
        ('A Ring camera or video doorbell.', 'Recording devices are prohibited.'),
        ('A hoverboard or e-scooter.', 'Lithium-ion ride-ons cannot be kept in a room.'),
        ('A Wi-Fi router.', 'Personal routers are prohibited.')],
  links={'Bicycle and lock (optional)': ('See bike racks and lockers on campus', 'https://pats.charlotte.edu/?p=805')},
  faq=[('Can my student raise the bed?', 'With bed risers, yes. They are on the school\'s bring list. Loft beds are prohibited.'),
       ('Is an air fryer allowed?', 'Only in apartment kitchens. In other residential areas, air fryers, deep fryers and rice cookers are prohibited.'),
       ('Are pets allowed?', 'Fish in a tank of 10 gallons or less. Other pets only in pet-friendly housing, or as an approved emotional support or service animal.'),
       ('What about a pocket knife?', 'A pocket or utility knife of 3 inches or less from handle to tip is permitted, along with kitchen knives for food preparation.')],
  sources=[('UNC Charlotte Housing and Residence Life: packing list and prohibited items', 'https://housing.charlotte.edu/campus-living/about-your-room/packing-list')],
  others=['James Madison', 'Clemson', 'Appalachian State', 'Texas A&M']))

S.append(dict(slug='tamu', short='Texas A&M', name='Texas A&M University', srcname='the Texas A&M Residence Life move-in page',
  facts=[('Hall mattress', '36 x 77 inches', 'Longer than a standard twin, shorter than a Twin XL. Apartments are 54 x 75.'),
         ('Microwave', '700 watts max', 'Check the wattage before you buy.'),
         ('Mini-fridge', '4.4 cubic feet max', 'A fridge and microwave combo can be rented.'),
         ('Coffee maker', '2 to 4 cups', 'Larger machines are over the limit.'),
         ('Power strip', 'Needs a circuit breaker', 'Extension cords and plain power strips are prohibited.'),
         ('Move-in', '2027 dates not posted', 'The last fall move-in listed ran August 18 to 23.')],
  factnote='The Corps of Cadets halls follow a much stricter list than the one on this page.',
  bannedtitle='Not allowed in the residence halls',
  banned=['Toasters and toaster ovens', 'Hot plates, electric skillets, griddles and grills', 'Pressure cookers and induction cookers', 'Sandwich makers',
          'Hot oil popcorn poppers', 'Camping stoves', 'Candles', 'Halogen lamps', 'Space heaters',
          'Extension cords and power strips without circuit breakers', 'Wireless routers not issued by the university', 'Nails for wall hangings',
          'Power tools', 'Road signs', 'Fireworks and explosives', 'Weapons, apart from what Texas law permits'],
  exception=('Corps of Cadets halls are stricter', 'No microwaves, refrigerators, coffee makers, floor rugs, mattress pads, posters or gaming consoles. Cadets bring two sets of white twin sheets.'),
  bannednote='Pets are covered by a separate university policy. Apartments have their own list, which also bans air conditioning units.',
  chips=['Microwave', 'Toaster', 'Coffee maker', 'Instant Pot', 'Mini fridge'],
  rules=[[['microwave'], 'limits', 'Microwave', 'Allowed up to 700 watts. Not allowed in Corps of Cadets halls.'],
         [['toaster'], 'no', 'Toaster or toaster oven', 'Prohibited in residence halls.'],
         [['coffee', 'keurig'], 'limits', 'Coffee maker', 'Allowed at 2 to 4 cups. Not allowed in Corps of Cadets halls.'],
         [['instant pot', 'pressure cooker'], 'no', 'Pressure cooker', 'Prohibited in residence halls.'],
         [['fridge', 'refrigerator'], 'limits', 'Refrigerator', 'Allowed up to 4.4 cubic feet. Not allowed in Corps of Cadets halls.'],
         [['crock', 'slow cooker'], 'yes', 'Crock pot', 'On the allowed list.'],
         [['rice cooker'], 'yes', 'Rice cooker', 'On the allowed list.'],
         [['hot plate', 'skillet', 'griddle', 'grill', 'sandwich maker', 'induction'], 'no', 'Countertop cooking appliances', 'Hot plates, electric skillets, griddles, grills, sandwich makers and induction cookers are prohibited.'],
         [['extension cord'], 'no', 'Extension cord', 'Prohibited. Use a power strip with a built-in circuit breaker.'],
         [['power strip', 'surge'], 'limits', 'Power strip', 'Must have a built-in circuit breaker.'],
         [['riser'], 'limits', 'Bed risers', 'Risers with outlets must be UL approved and have a built-in circuit breaker.'],
         [['router'], 'no', 'Wireless router', 'Only university-issued routers are allowed.'],
         [['candle'], 'no', 'Candles', 'Prohibited.'],
         [['heater'], 'no', 'Space heater', 'Prohibited.'],
         [['halogen'], 'no', 'Halogen lamp', 'Prohibited.'],
         [['nail'], 'no', 'Nails', 'Nails for wall hangings are prohibited.'],
         [['iron'], 'yes', 'Iron', 'An iron and small ironing board are on the bring list.'],
         [['road sign'], 'no', 'Road signs', 'Prohibited.']],
  list=[('Sleep', [('Sheets that fit a 36 x 77 inch mattress', 'A standard twin is 75 inches long and a Twin XL is 80, so check the fit before buying.'),
                   ('Pillows, pillowcases and a blanket or comforter', 'On the Texas A&M bring list.'),
                   ('Bed risers (optional)', 'If they have outlets, they must be UL approved with a built-in circuit breaker.', 'Bed risers without outlets')]),
        ('Power and tech', [('Power strip with a built-in circuit breaker', 'Extension cords and plain power strips are prohibited.', 'UL-listed power strip with circuit breaker'),
                            ('Ethernet cable, 10 to 15 feet', 'The length the school lists. Personal routers are not allowed.')]),
        ('Small appliances', [('Microwave, 700 watts or less', 'The limit is lower than most full-size microwaves.', 'Compact 700-watt microwave'),
                              ('Mini-fridge, 4.4 cubic feet or less', 'Or rent the fridge and microwave combo through Residence Life.', 'Compact refrigerator, 4.4 cubic feet or less'),
                              ('Coffee maker, 2 to 4 cups', 'Larger machines are over the limit.', 'Small coffee maker, 4 cups or less'),
                              ('Crock pot or rice cooker (optional)', 'Both are on the allowed list.')]),
        ('Bath and laundry', [('Bath towels, hand towels and washcloths', 'On the Texas A&M bring list.'),
                              ('Bathrobe', 'On the Texas A&M bring list.'),
                              ('Iron and small ironing board', 'On the Texas A&M bring list.')]),
        ('Room', [('Extra hangers', 'The school says students collect a lot of free T-shirts.'),
                  ('Removable wall hooks or putty', 'Nails for wall hangings are prohibited.')])],
  tape_note='Label every bag with name, hall and room number.',
  skip=[('A toaster.', 'Prohibited in residence halls.'),
        ('A microwave over 700 watts.', 'Check the label. Many are over the limit.'),
        ('An Instant Pot or other pressure cooker.', 'Prohibited.'),
        ('A Wi-Fi router.', 'Only university-issued routers are allowed.'),
        ('A full-size coffee maker.', 'The limit is 2 to 4 cups.'),
        ('Nails.', 'Not allowed for wall hangings.')],
  links={'Mini-fridge, 4.4 cubic feet or less': ("See Texas A&M's fridge and microwave rules", 'https://reslife.tamu.edu/rules/micro-fridge/')},
  faq=[('What sheets fit the bed?', 'Residence hall mattresses are 36 x 77 inches. That is between a standard twin and a Twin XL, so check the fitted sheet\'s dimensions. Apartment mattresses are 54 x 75 inches.'),
       ('Is this list right for the Corps of Cadets?', 'No. Corps halls prohibit microwaves, refrigerators, coffee makers, rugs, mattress pads, posters and gaming consoles, and cadets bring two sets of white twin sheets. Use the Corps checklist from Residence Life.'),
       ('When is move-in?', 'Fall 2027 dates are not posted yet. The most recent fall move-in on the school\'s page ran Tuesday, August 18 through Sunday, August 23.'),
       ('Can we rent a fridge and microwave?', 'Yes. Residence Life offers a refrigerator and microwave combo as an add-on, along with linen packages and personal safes.')],
  sources=[('Texas A&M Residence Life: move-in', 'https://reslife.tamu.edu/movein')],
  others=['James Madison', 'Clemson', 'Appalachian State', 'UNC Charlotte']))

for s in S:
    out = outfile(s['slug'])
    open(out, 'w').write(page(s))
    js = re.search(r'<script>(.*?)</script>', open(out).read(), re.S).group(1)
    open(D + '/chk-%s.js' % s['slug'], 'w').write(js)
    print(out)
