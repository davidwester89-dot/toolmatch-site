// Html naar A4-pdf. Gebruik: node scripts/ai_scan_pdf.js <in.html> <uit.pdf> [<in.html> <uit.pdf> ...]
const {chromium} = require('playwright'), path = require('path');
(async () => {
  const b = await chromium.launch(), p = await b.newPage(), a = process.argv.slice(2);
  for (let i = 0; i + 1 < a.length; i += 2) {
    await p.goto('file://' + path.resolve(a[i]), {waitUntil: 'load'});
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({path: a[i + 1], preferCSSPageSize: true, printBackground: true});
  }
  await b.close();
})();
