// Renders every .html in a folder to a 2x PNG of the chart block. Usage: node render.js outdir/
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => { const dir = path.resolve(process.argv[2]); const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 800 }, deviceScaleFactor: 2 });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html'))) {
    await p.goto('file://' + path.join(dir, f)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
    await (await p.$('#c')).screenshot({ path: path.join(dir, f.replace('.html', '.png')) }); console.log('rendered', f); }
  await b.close(); })();
