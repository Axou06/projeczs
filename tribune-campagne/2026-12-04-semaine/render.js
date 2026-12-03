// Rendu PDF + vignette JPEG + aperçus PNG du carrousel
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(dir, 'semaine.html'));
  await page.waitForSelector('body[data-ready="1"]', { timeout: 30000 });
  const sizes = await page.$$eval('.fit', els => els.map(e => e.style.fontSize));
  console.log('title sizes', sizes.join(' '));
  await page.pdf({ path: path.join(dir, 'out', 'tribune-semaine-2026-12-04.pdf'), width: '1080px', height: '1350px', printBackground: true, preferCSSPageSize: true });
  const secs = await page.$$('section.page');
  for (let i = 0; i < secs.length; i++) {
    await secs[i].screenshot({ path: path.join(dir, 'preview', `p${String(i + 1).padStart(2, '0')}.png`) });
  }
  await secs[0].screenshot({ path: path.join(dir, 'out', 'tribune-semaine-2026-12-04-couverture.jpg'), type: 'jpeg', quality: 88 });
  await browser.close();
})();
