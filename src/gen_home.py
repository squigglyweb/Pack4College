"""Fills the homepage school finder from every built page.

Run it after the school generators. It writes the list of schools, the count line and the link mode into
p4c-homepage.html, between the markers already in that file.

Two modes, set with the P4C_MODE environment variable:
  preview (default)  links only the pages published as Claude preview pages, read from ARTIFACTS.md
  site               links every page by its path on the real site, like nc/duke-packing-list.html
Use `P4C_MODE=site python3 gen_home.py` when building the copy that goes on pack4college.com."""
import os, re, json, html
D = os.path.dirname(os.path.abspath(__file__))
MODE = os.environ.get('P4C_MODE', 'preview')
assert MODE in ('preview', 'site')
ids = {}
for line in open(os.path.join(D, '..', 'ARTIFACTS.md')):
    m = re.match(r'\| (\S+\.html) \| https://claude\.ai/artifact/(\w+) \|', line)
    if m: ids[m.group(1)] = m.group(2)
rows = []
for base, _, files in os.walk(D):
    for f in sorted(files):
        if not f.endswith('-packing-list.html'): continue
        rel = os.path.relpath(os.path.join(base, f), D).replace(os.sep, '/')
        t = open(os.path.join(base, f)).read(20000)
        short = re.search(r'<title>(.*?) (?:Dorm )?Packing List</title>', t)
        name = re.search(r'og:title" content="What to Pack for (.*?):', t)
        if not short: print('skipped, no title:', rel); continue
        short = html.unescape(short.group(1)); name = html.unescape(name.group(1)) if name else ''
        if '/' in rel: state, slug = rel.split('/')[0].upper(), f[:-len('-packing-list.html')]
        else: state, slug = 'VA', '/' + f[:-len('-packing-list.html')]      # JMU sits at the top level
        trade = 1 if 'aria-labelledby="chs-h"' in open(os.path.join(base, f)).read() else 0
        rows.append([short, '' if name == short else name, state, slug, ids.get(rel, ''), trade])
rows.sort(key=lambda r: (r[2], r[0].lower()))
states = sorted(set(r[2] for r in rows))
p = os.path.join(D, 'p4c-homepage.html'); t = open(p).read()
def put(t, a, b, value):
    i = t.index(a) + len(a); j = t.index(b, i)
    return t[:i] + value + t[j:]
t = put(t, '/*FINDER-DATA*/', '/*END-FINDER-DATA*/', json.dumps(rows, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
t = put(t, '/*MODE*/', '/*END-MODE*/', json.dumps(MODE))
n_states = len([s for s in states if s != 'DC'])          # DC is not a state, so count it apart
where = 'all 50 states' if n_states == 50 else '{} states'.format(n_states)
if 'DC' in states: where += ' and DC'
t = put(t, '<!--STAT-->', '<!--/STAT-->', '{:,} schools in {}{}, and growing.'.format(len(rows), where, '' if n_states == 50 else ' so far'))
open(p, 'w').write(t)
print(MODE, len(rows), 'schools,', len(states), 'states,', sum(1 for r in rows if r[4]), 'with a preview link,', sum(1 for r in rows if r[5]), 'trade,', os.path.getsize(p), 'bytes')
