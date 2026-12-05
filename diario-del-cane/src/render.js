// Converte src/planner.html in PDF A4 e crea le anteprime PNG per la landing page.
// Uso: node src/render.js
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const root = path.resolve(__dirname, '..');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(__dirname, 'planner.html'));
  await page.evaluate(() => document.fonts.ready);

  await page.pdf({ path: path.join(root, 'diario-del-cane.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });

  // Anteprime: copertina e alcune pagine interne
  await page.setViewportSize({ width: 794, height: 1123 });
  const sections = await page.$$('section.page');
  const previews = { 0: 'copertina', 2: 'identita', 5: 'prevenzione', 9: 'pericoli' };
  for (const [i, name] of Object.entries(previews)) {
    await sections[i].screenshot({ path: path.join(root, 'assets', `anteprima-${name}.png`) });
  }
  console.log(`PDF e ${Object.keys(previews).length} anteprime creati (${sections.length} pagine)`);
  await browser.close();
})();
