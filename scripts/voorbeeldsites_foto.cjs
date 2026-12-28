// Schermafbeeldingen van de voorbeeldsites (scripts/voorbeeldsites.py) voor de laptop en telefoon op de branchepagina's.
// Draaien vanuit de map van de site: node scripts/voorbeeldsites_foto.cjs [uitvoermap]
// Maakt <uitvoermap>/<branche>-<taal>.png (1280x800) en <branche>-<taal>-mobiel.png (780x1500); webp maken doet scripts/voorbeeldsites_webp.py.
const { chromium } = require("playwright"), http = require("http"), fs = require("fs"), pad = require("path");
const WORTEL = pad.resolve(__dirname, ".."), UIT = process.argv[2] || "/tmp/voorbeeldsites";
const SITES = JSON.parse(fs.readFileSync(pad.join(WORTEL, "scripts/data/voorbeeldsites.json"), "utf8"));
const SOORT = { ".html": "text/html", ".css": "text/css", ".webp": "image/webp", ".woff2": "font/woff2", ".svg": "image/svg+xml", ".js": "text/javascript" };
(async () => {
  fs.mkdirSync(UIT, { recursive: true });
  const server = http.createServer((q, a) => {
    let f = pad.join(WORTEL, decodeURIComponent(q.url.split("?")[0])); if (f.endsWith("/")) f += "index.html";
    if (!f.startsWith(WORTEL) || !fs.existsSync(f)) { a.writeHead(404); return a.end(); }
    a.writeHead(200, { "content-type": SOORT[pad.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(a);
  }).listen(0);
  const basis = "http://127.0.0.1:" + server.address().port, b = await chromium.launch();
  const werk = SITES.flatMap(s => [["nl", "/website-voorbeeld/"], ["en", "/en/website-example/"]].map(([t, m]) => [s.key + "-" + t, m + s[t].slug + "/"]));
  const maak = async (schaal, w, h, achter) => {
    const c = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: schaal, reducedMotion: "reduce" });
    await c.route(u => u.hostname !== "127.0.0.1", r => r.abort()); await c.route("**/meet.js", r => r.abort());
    const p = await c.newPage();
    for (const [naam, url] of werk) {
      await p.goto(basis + url, { waitUntil: "load" });
      await p.addStyleTag({ content: ".tmbalk{display:none!important}" }); await p.evaluate(() => Promise.all([document.fonts.ready, ...[...document.images].slice(0, 4).map(i => i.decode().catch(() => {}))]));
      await p.screenshot({ path: `${UIT}/${naam}${achter}.png` });
    }
    await c.close();
  };
  await Promise.all([maak(1, 1280, 800, ""), maak(2, 390, 750, "-mobiel")]);
  await b.close(); server.close(); console.log("klaar:", werk.length * 2);
})();
