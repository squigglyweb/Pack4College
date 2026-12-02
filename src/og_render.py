"""Share images (1200x630) for social cards. build_site.py calls render(items, out_dir).

Each item is (out_rel, kicker, title, line). Images are cached by content in src/.og_cache,
so a rebuild only draws the cards whose words changed."""
import base64, hashlib, json, os, shutil

D = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(D, '.og_cache')
FONT = os.path.join(D, 'fonts', 'bebas-neue-latin-400-normal.woff2')
VERSION = 'v3'

def b64(p):
    return base64.b64encode(open(p, 'rb').read()).decode()

def page_html(hand_png):
    icons = os.path.join(D, 'icons')
    return '''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face { font-family: Bebas; src: url(data:font/woff2;base64,%(font)s) format("woff2"); }
html, body { margin: 0; }
#c { width: 1200px; height: 630px; position: relative; overflow: hidden; background: #16233b;
     font-family: Inter, system-ui, sans-serif; color: #fff; }
#c::after { content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 16px; background: #f2b705; }
.logo { position: absolute; left: 64px; top: 48px; display: flex; height: 92px; }
.logo img { height: 92px; width: auto; display: block; }
.copy { position: absolute; left: 64px; top: 176px; width: 720px; }
.kicker { font: 400 46px/1 Bebas, Impact, sans-serif; color: #f2b705; letter-spacing: 1.5px; }
.name { font: 400 120px/0.92 Bebas, Impact, sans-serif; letter-spacing: .5px; margin-top: 14px; white-space: pre-line; }
.line { font-weight: 600; font-size: 30px; line-height: 1.3; color: #d5dbe5; margin-top: 22px; white-space: nowrap; }
.foot { position: absolute; left: 64px; bottom: 46px; font-size: 24px; color: #9aa5b6; }
.foot b { color: #fff; font-weight: 700; }
.hand { position: absolute; right: 40px; bottom: 16px; height: 520px; width: auto; transform: rotate(8deg); transform-origin: 50%% 100%%; }
</style></head><body><div id="c">
<div class="logo"><img src="data:image/png;base64,%(l)s"><img src="data:image/png;base64,%(h)s"><img src="data:image/png;base64,%(r)s"></div>
<div class="copy"><div class="kicker" id="k"></div><div class="name" id="n"></div><div class="line" id="ln"></div></div>
<div class="foot">Built from each school's own rules &middot; <b>pack4college.com</b></div>
<img class="hand" src="data:image/png;base64,%(hand)s" alt="">
</div><script>
function set(k, n, ln) {
  document.getElementById("k").textContent = k;
  var el = document.getElementById("n"); el.textContent = n;
  document.getElementById("ln").textContent = ln;
  var size = 120;
  el.style.fontSize = size + "px";
  var lines = n.split('\\n').length < 2 ? 2 : n.split('\\n').length;
  while (size > 40 && (el.offsetHeight > lines * size * 0.92 + 4 || el.scrollWidth > el.clientWidth)) { size -= 4; el.style.fontSize = size + "px"; }
  var l = document.getElementById("ln"), ls = 30; l.style.fontSize = '30px';
  while (ls > 20 && l.scrollWidth > l.clientWidth) { ls -= 1; l.style.fontSize = ls + 'px'; }
  return document.fonts.ready.then(function () { return true; });
}
</script></body></html>''' % dict(font=b64(FONT), l=b64(os.path.join(icons, 'logo-l.png')), h=b64(os.path.join(icons, 'logo-hand.png')),
                                   r=b64(os.path.join(icons, 'logo-r.png')), hand=b64(hand_png))

def render(items, out_dir, hand_png):
    os.makedirs(CACHE, exist_ok=True)
    todo = []
    for rel, k, n, ln in items:
        key = hashlib.sha1(json.dumps([VERSION, k, n, ln]).encode()).hexdigest()[:16]
        src = os.path.join(CACHE, key + '.jpg')
        if not os.path.exists(src):
            todo.append((src, k, n, ln))
        os.makedirs(os.path.dirname(os.path.join(out_dir, rel)), exist_ok=True)
    if todo:
        from playwright.sync_api import sync_playwright
        from PIL import Image
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={'width': 1200, 'height': 630}, device_scale_factor=1)
            pg.set_content(page_html(hand_png))
            pg.evaluate('document.fonts.ready')
            for src, k, n, ln in todo:
                pg.evaluate('([k, n, ln]) => set(k, n, ln)', [k, n, ln])
                pg.locator('#c').screenshot(path=src + '.tmp.png')
                Image.open(src + '.tmp.png').convert('RGB').save(src + '.tmp.jpg', quality=66, optimize=True, progressive=True)
                os.remove(src + '.tmp.png')
                os.replace(src + '.tmp.jpg', src)
            b.close()
    for rel, k, n, ln in items:
        key = hashlib.sha1(json.dumps([VERSION, k, n, ln]).encode()).hexdigest()[:16]
        shutil.copy(os.path.join(CACHE, key + '.jpg'), os.path.join(out_dir, rel))
    return len(todo)
