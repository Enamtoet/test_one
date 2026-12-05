// Crea i PDF finali e le anteprime.  Uso: python3 src/build_workbook.py && node src/render.js
// Output: ancora-insieme-ebook.pdf, i-giorni-d-argento-quaderno.pdf, assets/*.png
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const path = require('path');

const root = path.resolve(__dirname, '..');
const out = (f) => path.join(root, f);
const tmp = path.join(__dirname, '.build');
require('fs').mkdirSync(tmp, { recursive: true });
const footer = `<div style="width:100%;font-family:Inter,sans-serif;font-size:7.5px;color:#8b8f97;display:flex;justify-content:space-between;padding:0 19mm">
  <span>Ancora Insieme</span><span class="pageNumber"></span></div>`;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 643, height: 907 } });

  // --- Copertina scelta (COVER=a|b|c, predefinita a = tramonto) + alternative in assets/
  const cover = process.env.COVER || 'a';
  const hi = await browser.newPage({ viewport: { width: 643, height: 907 }, deviceScaleFactor: 2 });
  await hi.goto('file://' + path.join(__dirname, 'covers.html'));
  await hi.evaluate(() => document.fonts.ready);
  require('fs').mkdirSync(out('assets/copertine-alternative'), { recursive: true });
  for (const id of ['a', 'b', 'c'])
    await (await hi.$('#' + id)).screenshot({ path: out(`assets/copertine-alternative/copertina-${id}.png`) });
  await (await hi.$('#' + cover)).screenshot({ path: out('assets/copertina-ebook.png') });
  await hi.addStyleTag({ content: `@page{size:170mm 240mm;margin:0} body{background:none} .cv{margin:0} .cv:not(#${cover}){display:none}` });
  await hi.pdf({ path: path.join(tmp, 'cover.pdf'), preferCSSPageSize: true, printBackground: true });
  await hi.close();

  // --- Ebook: corpo con numeri di pagina
  await page.goto('file://' + path.join(__dirname, 'ebook.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.addStyleTag({ content: 'body > .chapter:first-of-type{break-before:auto}' });
  await page.pdf({ path: path.join(tmp, 'body.pdf'), preferCSSPageSize: true, printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: footer });

  // --- Quaderno
  await page.goto('file://' + path.join(__dirname, 'workbook.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: out('i-giorni-d-argento-quaderno.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  await page.setViewportSize({ width: 794, height: 1123 });
  const secs = await page.$$('section.page');
  const shots = { 0: 'quaderno-copertina', 2: 'quaderno-qualita-vita', 3: 'quaderno-calendario', 8: 'quaderno-desideri' };
  for (const [i, n] of Object.entries(shots)) await secs[i].screenshot({ path: out(`assets/${n}.png`) });
  await browser.close();

  execFileSync('python3', [path.join(__dirname, 'merge.py'), path.join(tmp, 'cover.pdf'), path.join(tmp, 'body.pdf'), out('ancora-insieme-ebook.pdf')], { stdio: 'inherit' });
})();
