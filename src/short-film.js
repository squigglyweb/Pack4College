// Films the Clemson test short: 1080x1920, 30 fps. One encoded file per scene, joined with the concat demuxer.
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const D = __dirname;
const b64 = f => fs.readFileSync(path.join(D, 'node_modules/@fontsource', f)).toString('base64');
const FPS = 30;

const ITEMS = [
  ['A microwave', 'Not in residence halls. Clemson rents a MicroFridge instead.'],
  ['Extension cords', 'Prohibited. Pack a power strip.'],
  ['A toaster oven', 'Banned everywhere, even in apartment kitchens.'],
  ['A loft kit', 'Not allowed. The beds raise without one.'],
  ['A Wi-Fi router', 'Prohibited in University Housing.'],
];
const SCENES = [{ kind: 'hook', dur: 2.6 }].concat(ITEMS.map((it, i) => ({ kind: 'item', dur: 2.7, i }))).concat([{ kind: 'end', dur: 6.4 }]);

const HTML = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face { font-family: Bebas; src: url(data:font/woff2;base64,${b64('bebas-neue/files/bebas-neue-latin-400-normal.woff2')}) format('woff2'); }
@font-face { font-family: Inter; font-weight: 400; src: url(data:font/woff2;base64,${b64('inter/files/inter-latin-400-normal.woff2')}) format('woff2'); }
@font-face { font-family: Inter; font-weight: 600; src: url(data:font/woff2;base64,${b64('inter/files/inter-latin-600-normal.woff2')}) format('woff2'); }
@font-face { font-family: Inter; font-weight: 700; src: url(data:font/woff2;base64,${b64('inter/files/inter-latin-700-normal.woff2')}) format('woff2'); }
* { box-sizing: border-box; margin: 0; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #16233b; color: #f7f7f4; font-family: Inter, sans-serif; }
.stage { position: absolute; inset: 0; }
.tape { position: absolute; left: 0; right: 0; top: 0; height: 22px; background: #f2b705; }
.brand { position: absolute; left: 80px; top: 150px; font-family: Bebas; font-size: 62px; letter-spacing: 3px; }
.brand span, .y { color: #f2b705; }
.label { position: absolute; left: 80px; top: 330px; font-weight: 700; font-size: 34px; letter-spacing: 5px; text-transform: uppercase; color: #b4bccb; }
.dots { position: absolute; left: 80px; top: 400px; display: flex; gap: 14px; }
.dots i { width: 150px; height: 12px; background: #2f3d5a; display: block; }
.dots i.on { background: #f2b705; }
.num { position: absolute; left: 70px; top: 470px; font-family: Bebas; font-size: 520px; line-height: 1; color: #f2b705; }
.name { position: absolute; left: 80px; right: 170px; top: 980px; font-family: Bebas; font-size: 170px; line-height: 0.95; letter-spacing: 2px; }
.no { position: absolute; left: 80px; top: 1360px; background: #b3261e; color: #fff; font-weight: 700; font-size: 40px; letter-spacing: 5px; padding: 14px 26px; text-transform: uppercase; }
.why { position: absolute; left: 80px; right: 190px; top: 1490px; font-size: 50px; line-height: 1.3; color: #d5dae4; }
.h1 { position: absolute; left: 80px; right: 120px; top: 520px; font-family: Bebas; line-height: 0.92; }
.h1 .a { font-size: 250px; white-space: nowrap; color: #f2b705; display: block; }
.h1 .b { font-size: 120px; display: block; margin-top: 10px; }
.h1 .c { font-size: 280px; display: block; }
.sub { position: absolute; left: 80px; right: 190px; top: 1290px; font-size: 46px; line-height: 1.3; color: #b4bccb; }
.hand { position: absolute; left: 340px; top: 300px; width: 400px; transform-origin: 50% 100%; }
.slot { display: inline-block; width: 104px; height: 120px; vertical-align: baseline; }
.high { position: absolute; left: 0; right: 0; top: 190px; text-align: center; font-family: Bebas; font-size: 330px; line-height: 1; letter-spacing: 6px; }
.endbrand { position: absolute; left: 0; right: 0; top: 760px; white-space: nowrap; text-align: center; font-family: Bebas; font-size: 150px; letter-spacing: 6px; }
.endline { position: absolute; left: 90px; right: 90px; top: 960px; text-align: center; font-size: 54px; font-weight: 600; line-height: 1.25; }
.url { position: absolute; left: 190px; right: 190px; top: 1140px; text-align: center; background: #f2b705; color: #2b2200; font-weight: 700; font-size: 58px; padding: 26px 0; }
.tag { position: absolute; left: 110px; right: 110px; top: 1330px; text-align: center; font-size: 38px; line-height: 1.35; color: #b4bccb; }
.fine { position: absolute; left: 110px; right: 190px; top: 1480px; font-size: 26px; line-height: 1.35; color: #8490a6; text-align: left; }
</style></head><body><div class="stage" id="s"></div>
<svg width="0" height="0" style="position:absolute"><symbol id="hand" viewBox="0 0 120 160">
<rect x="34" y="128" width="52" height="28" rx="5" fill="#f2b705"/><rect x="22" y="72" width="76" height="66" rx="18" fill="#f2b705"/>
<rect x="24" y="22" width="16" height="70" rx="8" fill="#f2b705"/><rect x="43" y="8" width="16" height="84" rx="8" fill="#f2b705"/>
<rect x="62" y="14" width="16" height="78" rx="8" fill="#f2b705"/><rect x="81" y="32" width="16" height="60" rx="8" fill="#f2b705"/>
<rect x="26" y="98" width="50" height="17" rx="8.5" fill="#f2b705" stroke="#16233b" stroke-width="3"/></symbol></svg>
<script>
const ITEMS = ${JSON.stringify(ITEMS)};
const ease = x => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
const back = x => { x = Math.min(1, Math.max(0, x)); const c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const up = (t, t0, d, px) => { const k = ease((t - t0) / d); return 'opacity:' + k.toFixed(3) + ';transform:translateY(' + ((1 - k) * px).toFixed(1) + 'px)'; };
const hdr = '<div class="tape"></div><div class="brand">PACK<span>4</span>COLLEGE</div>';
window.draw = function (sc, t, dur) {
  const out = Math.max(0, (t - (dur - 0.22)) / 0.22), fade = 'opacity:' + (1 - out * 0.999).toFixed(3);
  let h = '';
  if (sc.kind === 'hook') {
    h = hdr + '<div class="h1"><span class="a" style="' + up(t, 0.05, 0.4, 80) + ';display:block">5 THINGS</span>' +
      '<span class="b" style="' + up(t, 0.35, 0.35, 50) + ';display:block">you can\\u2019t bring to</span>' +
      '<span class="c" style="' + up(t, 0.6, 0.4, 80) + ';display:block">CLEMSON</span></div>' +
      '<div class="sub" style="' + up(t, 1.0, 0.4, 30) + '">In the residence halls, straight from Clemson\\u2019s own housing rules.</div>';
  } else if (sc.kind === 'item') {
    const it = ITEMS[sc.i], k = back((t - 0.02) / 0.4);
    let dots = ''; for (let j = 0; j < 5; j++) dots += '<i class="' + (j <= sc.i ? 'on' : '') + '"></i>';
    const st = ease((t - 0.75) / 0.18);
    h = hdr + '<div class="label">Clemson \\u00b7 leave it home</div><div class="dots">' + dots + '</div>' +
      '<div class="num" style="opacity:' + ease(t / 0.15).toFixed(3) + ';transform:scale(' + (0.6 + 0.4 * k).toFixed(3) + ');transform-origin:20% 60%">' + (sc.i + 1) + '</div>' +
      '<div class="name" style="' + up(t, 0.25, 0.4, 70) + '">' + it[0] + '</div>' +
      '<div class="no" style="opacity:' + st.toFixed(3) + ';transform:rotate(-3deg) scale(' + (1.5 - 0.5 * st).toFixed(3) + ');transform-origin:0 50%">Not allowed</div>' +
      '<div class="why" style="' + up(t, 0.95, 0.4, 30) + '">' + it[1] + '</div>';
  } else {
    // Beat 1: "HIGH 4!" with the big hand and confetti. Beat 2: the hand shrinks into the wordmark where the 4 goes.
    const lerp = (p, q, k) => p + (q - p) * k;
    if (!window.slot) {
      const tmp = document.getElementById('s');
      tmp.innerHTML = '<div class="endbrand">PACK<span class="slot" id="slot"></span>COLLEGE</div>';
      const r = document.getElementById('slot').getBoundingClientRect();
      window.slot = { cx: r.left + r.width / 2, cy: r.top + r.height / 2 };
    }
    const m = ease((t - 1.9) / 0.55);
    const wig = Math.sin(Math.max(0, t - 0.4) * 9) * 8 * Math.max(0, 1 - Math.max(0, t - 0.4) / 1.3);
    const H = lerp(640, 132, m), W = H * 0.75;
    const cx = lerp(540, window.slot.cx - 10, m), cy = lerp(900 + (1 - back(t / 0.45)) * 500, window.slot.cy - 6, m);
    let conf = '';
    for (let i = 0; i < 90; i++) {
      const r1 = (Math.sin(i * 12.9898) * 43758.5453) % 1, r2 = (Math.sin(i * 78.233) * 12543.123) % 1, r3 = (Math.sin(i * 39.425) * 9871.77) % 1;
      const a1 = Math.abs(r1), a2 = Math.abs(r2), a3 = Math.abs(r3);
      const tt = Math.max(0, t - 0.35 - a3 * 0.15);
      if (tt <= 0) continue;
      const ang = -Math.PI / 2 + (a1 - 0.5) * 2.6, sp = 900 + a2 * 900;
      const x = 540 + Math.cos(ang) * sp * tt * 0.9, y = 820 + Math.sin(ang) * sp * tt + 900 * tt * tt;
      const op = Math.max(0, 1 - Math.max(0, t - 1.5) / 0.6);
      const col = ['#f2b705', '#f7f7f4', '#7fb2ff'][i % 3], w2 = 16 + a3 * 18;
      conf += '<i style="position:absolute;left:' + x.toFixed(1) + 'px;top:' + y.toFixed(1) + 'px;width:' + w2.toFixed(0) + 'px;height:' + (w2 * 0.45).toFixed(0) + 'px;background:' + col + ';opacity:' + op.toFixed(3) + ';transform:rotate(' + (tt * (300 + a1 * 500) + i * 40).toFixed(0) + 'deg)"></i>';
    }
    const hi = ease((t - 0.3) / 0.25), hiOut = 1 - ease((t - 1.75) / 0.3);
    h = '<div class="tape"></div>' + conf +
      '<div class="high" style="opacity:' + (hi * hiOut).toFixed(3) + ';transform:scale(' + (0.6 + 0.4 * back((t - 0.3) / 0.35)).toFixed(3) + ') rotate(-4deg)">HIGH <span class="y">4</span>!</div>' +
      '<div class="endbrand" style="opacity:' + ease((t - 2.05) / 0.4).toFixed(3) + '">PACK<span class="slot"></span>COLLEGE</div>' +
      '<svg viewBox="0 0 120 160" style="position:absolute;left:' + (cx - W / 2).toFixed(1) + 'px;top:' + (cy - H / 2).toFixed(1) + 'px;width:' + W.toFixed(1) + 'px;height:' + H.toFixed(1) + 'px;opacity:' + ease(t / 0.2).toFixed(3) + ';transform-origin:50% 100%;transform:rotate(' + ((6 + wig) * (1 - m)).toFixed(2) + 'deg)"><use href="#hand"/></svg>' +
      '<div class="endline" style="' + up(t, 2.6, 0.4, 30) + '">The full Clemson packing list, free.</div>' +
      '<div class="url" style="' + up(t, 2.9, 0.4, 30) + '">pack4college.com</div>' +
      '<div class="tag" style="' + up(t, 3.2, 0.4, 20) + '">We search the internet for student housing information so you don\\u2019t have to.</div>' +
      '<div class="fine" style="' + up(t, 3.5, 0.4, 0) + '">Rules from Clemson Home housing pages, checked November 26, 2026. Not affiliated with or endorsed by Clemson University.</div>';
  }
  const s = document.getElementById('s'); s.innerHTML = h; s.style.cssText = sc.kind === 'end' ? '' : fade;
};
</script></body></html>`;

(async () => {
  const stills = process.argv[2] === 'stills';
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 })).newPage();
  await page.setContent(HTML, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  if (stills) {
    for (const [n, t, k] of [[6, 0.9, 'a'], [6, 1.5, 'b'], [6, 2.2, 'c'], [6, 5.5, 'd']]) {
      await page.evaluate(([sc, t, d]) => window.draw(sc, t, d), [SCENES[n], t, SCENES[n].dur]);
      await page.screenshot({ path: path.join(D, 'still-' + k + '.jpg'), type: 'jpeg', quality: 85 });
    }
    await browser.close(); return;
  }
  const files = [];
  for (let n = 0; n < SCENES.length; n++) {
    if (process.argv[2] === 'scene' && +process.argv[3] !== n) { files.push(path.join(D, 'scene-' + n + '.mp4')); continue; }
    const sc = SCENES[n], frames = Math.round(sc.dur * FPS), tmp = path.join(D, 'tmp-' + n + '.mp4'), fin = path.join(D, 'scene-' + n + '.mp4');
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', String(FPS), tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
    const done = new Promise(r => ff.on('exit', r));
    for (let f = 0; f < frames; f++) {
      await page.evaluate(([sc, t, d]) => window.draw(sc, t, d), [sc, f / FPS, sc.dur]);
      const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    if (await done !== 0) throw new Error('ffmpeg failed on scene ' + n);
    fs.renameSync(tmp, fin); files.push(fin);
  }
  await browser.close();
  fs.writeFileSync(path.join(D, 'list.txt'), files.map(f => "file '" + f + "'").join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(D, 'list.txt'), '-c', 'copy', path.join(D, 'silent.mp4')]);
  console.log('done', files.length);
})();
