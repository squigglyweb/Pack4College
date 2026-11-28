"""One look, day or night: navy page with a few white panels.

Rewrites the color tokens at the top of every page's <style>. The shared styles live in
jmu-packing-list.html, so pages built after this pick the look up on their own; this script
brings already-built pages in line without re-running every generator. Safe to run twice."""
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
MARK = '/* one-look */'
PAPER_SEL = ['section[aria-labelledby="facts-h"]', 'section[aria-labelledby="list-h"]', 'section[aria-labelledby="chart-h"]', 'section[aria-labelledby="cmp-h"]', 'section[aria-labelledby="gear-h"]', 'section.trust', 'section#schools', '.paper']
PAPER = MARK + '''
%s {
  --bg: #ffffff; --surface: #f4f5f1; --ink: #16233b; --muted: #55607a; --rule: #d9dcd6;
  --no: #b3261e; --no-bg: #fbeceb; --ok: #1d6b45; --warn: #8a5a00;
  color-scheme: light; background: var(--bg); color: var(--ink);
  margin-inline: -16px; padding: 24px 16px; border: 0;
}
@media (min-width: 760px) { %s { margin-inline: 0; padding: 28px 26px; border-radius: 4px; } }
''' % (', '.join(PAPER_SEL), ', '.join(PAPER_SEL))
def root(accent):
    return ''':root {
  --bg: #10161f; --surface: #18202c; --ink: #e9ecf1; --muted: #9aa5b6; --rule: #2b3545;
  --band: #0b1018; --band-ink: #f1f3f6; --band-muted: #9aa5b6;
  --%s: #f2b705; --%s-ink: #2b2200; --no: #ff8a80; --no-bg: #3a1b19; --ok: #6fcf97; --warn: #f2c14e;
  --display: "Bebas Neue", "Arial Narrow", Impact, sans-serif;
  --body: Inter, system-ui, -apple-system, "Segoe UI", sans-serif;
  color-scheme: dark;
}
''' % (accent, accent) + PAPER
PAT = re.compile(r':root \{\n  --bg: #f7f7f4;.*?:root\[data-theme="dark"\] \{.*?\n\}\n', re.S)
done = skipped = 0
for base, _, files in os.walk(D):
    for f in files:
        if not f.endswith('.html') or f == 'topbtn.html': continue
        p = os.path.join(base, f); t = open(p).read()
        if MARK in t: skipped += 1; continue
        m = PAT.search(t)
        if not m: print('no token block:', os.path.relpath(p, D)); continue
        accent = 'foam' if '--foam:' in m.group(0) else 'tape'
        open(p, 'w').write(t[:m.start()] + root(accent) + t[m.end():]); done += 1
print('restyled', done, 'already done', skipped)
