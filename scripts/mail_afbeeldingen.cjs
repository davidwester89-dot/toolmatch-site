// Maakt voorbeeld/<slug>/mail-afbeelding.png (896x504) van de echte pagina, met de echte klantfoto's.
// Draait eenmalig in GitHub Actions (workflow mail-afbeeldingen.yml, Dave 31-12 "Ja, deze keer"); wordt daarna weer verwijderd.
const { chromium } = require('playwright');
const fs = require('fs');
const lijst = fs.readFileSync(process.argv[2], 'utf8').split(/\s+/).filter(Boolean);
const VERBERG = '.atc,.atm-bb,#assistent .pop,.hint,.cur,.cur-r{display:none!important}html{scrollbar-width:none}::-webkit-scrollbar{display:none}';
(async () => {
  const b = await chromium.launch();
  const rapport = {};
  async function een(sl) {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 0.7 });
    await ctx.route('**/*', r => {
      const u = r.request().url(), t = r.request().resourceType();
      if (u.startsWith('http://localhost:8123/')) return r.continue();
      if (t === 'image' || t === 'font') return r.continue();
      return r.abort();
    });
    const p = await ctx.newPage();
    try {
      await p.goto(`http://localhost:8123/voorbeeld/${sl}/`, { waitUntil: 'domcontentloaded', timeout: 30000 });
      await p.addStyleTag({ content: VERBERG });
      const hero = await p.waitForFunction(() => { const i = document.querySelector('.hero .beeld img'); return !i || (i.complete && i.naturalWidth > 0); }, null, { timeout: 15000 }).then(() => true).catch(() => false);
      await p.waitForTimeout(4500);
      await p.evaluate(() => {
        document.querySelectorAll('.demo a.atm-ja-boven').forEach(a => a.remove());
        const d = document.querySelector('.demo'); if (d) { const i = d.textContent.indexOf(' Live voor'); if (i > 0) d.textContent = d.textContent.slice(0, i); }
      });
      const logo = await p.evaluate(() => { const i = document.querySelector('header .logo img'); return !i || i.naturalWidth > 0; });
      await p.screenshot({ path: `voorbeeld/${sl}/mail-afbeelding.png` });
      rapport[sl] = { hero, logo };
    } catch (e) { rapport[sl] = { fout: String(e).slice(0, 200) }; }
    await ctx.close();
  }
  const rij = [...lijst];
  await Promise.all(Array.from({ length: 6 }, async () => { while (rij.length) await een(rij.shift()); }));
  fs.writeFileSync('scripts/mailbeeld-rapport.json', JSON.stringify(rapport, null, 1));
  await b.close();
})();
