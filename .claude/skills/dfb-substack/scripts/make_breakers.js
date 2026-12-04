// Make DFB section breaker images for Substack posts (it's critical.-style breakers, DFB look).
// Usage: node make_breakers.js sections.json OUT_DIR [--style dark|light|both]
// sections.json: [{"label": "Part 1", "title": "Chanel was", "italic": "there first", "image": "optional/path.jpg"}, ...]
// "image" (optional, a licensed picture or a chart) fills the right 45% of the card.
// Charts with black or transparent parts: use the light style, or they vanish on black.
// "fit": "contain" for charts (whole chart shown with a margin), default "cover" for photos.
// Writes breaker-1.png, breaker-2.png ... (1456 x 560, Substack full width) to OUT_DIR.
// With --style both: breaker-1-dark.png and breaker-1-light.png. Refuses em and en dashes.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const FONTS = path.join(__dirname, '..', 'assets', 'fonts');
const f = n => pathToFileURL(path.join(FONTS, n)).href;
const PINK = '#D6447A';
const STYLES = {
  dark: { bg: '#111111', fg: '#FFFFFF', foot: '#BDBDBD' },
  light: { bg: '#F7F6F4', fg: '#222222', foot: '#6B6B6B' },
};
const esc = s => String(s || '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const html = (s, st) => `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:DMS;src:url('${f('DMSerifDisplay-normal-400-latin.woff2')}') format('woff2');}
@font-face{font-family:DMS;font-style:italic;src:url('${f('DMSerifDisplay-italic-400-latin.woff2')}') format('woff2');}
@font-face{font-family:Q;src:url('${f('Questrial.ttf')}');}
html,body{margin:0;width:1456px;height:560px;background:${st.bg};}
.card{position:relative;width:1456px;height:560px;box-sizing:border-box;padding:96px 120px;display:flex;flex-direction:column;justify-content:center;}
.bar{position:absolute;top:0;left:0;right:0;height:14px;background:${PINK};}
.label{font-family:Q;font-size:26px;letter-spacing:6px;text-transform:uppercase;color:${PINK};margin-bottom:28px;}
.t{font-family:DMS;font-size:92px;line-height:1.02;color:${st.fg};}
.it{font-family:DMS;font-style:italic;font-size:76px;line-height:1.08;color:${PINK};margin-top:10px;}
.pic{position:absolute;top:14px;right:0;bottom:0;width:45%;background-size:cover;background-position:center;}
.card.withpic{padding-right:calc(45% + 60px);}
.foot{position:absolute;bottom:44px;left:120px;font-family:Q;font-size:20px;letter-spacing:4px;text-transform:uppercase;color:${st.foot};}
</style></head><body><div class="card${s.image ? ' withpic' : ''}"><div class="bar"></div>${s.image ? `<div class="pic" style="background-image:url('${pathToFileURL(path.resolve(s.image)).href}');${s.fit === 'contain' ? 'background-size:contain;background-repeat:no-repeat;background-origin:content-box;padding:40px 60px 40px 0;box-sizing:border-box;' : ''}"></div>` : ''}
<div class="label">${esc(s.label)}</div><div class="t">${esc(s.title)}</div>${s.italic ? `<div class="it">${esc(s.italic)}</div>` : ''}
<div class="foot">The Data Fashion Brief</div></div></body></html>`;
(async () => {
  const [, , inFile, outDir] = process.argv;
  const si = process.argv.indexOf('--style'); const style = si > 0 ? process.argv[si + 1] : 'dark';
  const secs = JSON.parse(fs.readFileSync(inFile, 'utf8'));
  for (const s of secs) for (const k of ['label', 'title', 'italic'])
    if (/[–—]/.test(s[k] || '')) { console.error(`Dash in ${k}: ${s[k]}. No em or en dashes.`); process.exit(1); }
  fs.mkdirSync(outDir, { recursive: true });
  const names = style === 'both' ? Object.keys(STYLES) : [style];
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1456, height: 560 }, deviceScaleFactor: 1 });
  for (const [i, s] of secs.entries()) for (const n of names) {
    const tmp = path.join(outDir, '.breaker.html'); fs.writeFileSync(tmp, html(s, STYLES[n]));
    await pg.goto(pathToFileURL(path.resolve(tmp)).href); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(200);
    const out = path.join(outDir, names.length === 1 ? `breaker-${i + 1}.png` : `breaker-${i + 1}-${n}.png`);
    await pg.screenshot({ path: out }); console.log(out);
  }
  try { fs.unlinkSync(path.join(outDir, '.breaker.html')); } catch (e) {}
  await b.close();
})();
