// Filmpjes en beelden van de vier topvoorbeelden voor /website-voorbeelden/. Draaien vanuit de repo-root, met een server op poort 8123 (python3 -m http.server 8123):
//   node scripts/topvoorbeelden_film.cjs [naam] [nl|en]
// Maakt media/voorbeeldsite/top-<naam>-<taal>.mp4 (960x600) en .webp (1280x800). Neemt het scherm op zoals het beweegt, dus draai dit als de computer verder niets doet.
const { chromium } = require("playwright"), fs = require("fs"), { execFileSync } = require("child_process");
const [, , alleen, taal1] = process.argv, UIT = "media/voorbeeldsite/";
const w = ms => new Promise(r => setTimeout(r, ms));
const S = {
  "kamer-en-ketel": ["kamer-en-ketel", async f => { await f.rust(900); for (const [k, ms] of [["warmtepomp", 1500], ["badkamer", 1500], ["airco", 1300], ["meterkast", 1500], ["zonnepanelen", 1500], ["laadpaal", 1500]]) { await f.naar("#" + k, ms, .5); await f.rust(500); } await f.klik("#laadpaal button"); await f.rust(900); }],
  "nagloed": ["nagloed", async f => { await f.rust(2200); await f.naar("#tafel", 1500, 0); await f.rust(300); await f.klik('.tel button[data-d="1"]'); for (const n of [1, 3, 0]) { await f.klik(".plan .t.vrij >> nth=" + n); await f.rust(1300); } }],
  "eb-en-ontbijt": ["ebb-and-breakfast", async f => { await f.rust(1000); await f.naar(".nacht article:nth-of-type(2)", 900, .5); await f.naar(".nacht article:nth-of-type(3)", 1300, .5); await f.rust(400); await f.naar(".nacht article:nth-of-type(4)", 1300, .5); await f.rust(400); await f.naar(".nacht article:nth-of-type(5)", 1300, .5); await f.rust(900); await f.naar(".kal", 1700, .5); await f.dagen(); await f.rust(1200); }],
  "peer-en-kap": ["peer-en-kap", async f => { await f.rust(2000); await f.klik(".alles"); await f.rust(1700); await f.naar(".rek", 1300, .14); await f.klik(".lamp:nth-child(2) .knip"); await f.rust(500); await f.klik(".lamp:nth-child(1) .stalen label:nth-child(2)"); await f.rust(600); await f.klik(".schakel"); await f.rust(1900); }],
};
(async () => {
  const b = await chromium.launch();
  for (const naam in S) for (const taal of ["nl", "en"]) {
    if ((alleen && alleen !== naam) || (taal1 && taal1 !== taal)) continue;
    const c = await b.newContext({ viewport: { width: 1280, height: 800 } }), p = await c.newPage();
    await c.route(u => u.hostname !== "localhost", r => r.abort()); await c.route("**/meet.js", r => r.abort());
    await p.goto("http://localhost:8123" + (taal === "nl" ? "/website-voorbeeld/" + naam : "/en/website-example/" + S[naam][0]) + "/", { waitUntil: "networkidle" });
    await p.addStyleTag({ content: "html{scroll-behavior:auto!important}.tmbalk,.mandje{display:none!important}#muis{position:fixed;z-index:2147483647;left:0;top:0;width:30px;height:38px;pointer-events:none;transition:transform .55s cubic-bezier(.4,0,.2,1);transform:translate(1330px,500px)}#muis.tik svg{transform:scale(.8)}#muis svg{transition:transform .12s;transform-origin:0 0}" });
    await p.evaluate(() => { const m = document.createElement("div"); m.id = "muis"; m.innerHTML = '<svg viewBox="0 0 30 38" width="30" height="38"><path d="M2 2v28l7-6 5 11 6-3-5-11h10z" fill="#111" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/></svg>'; (document.querySelector("dialog[open]") || document.body).appendChild(m); });
    const map = "/tmp/film-" + naam + "-" + taal + "/"; fs.rmSync(map, { recursive: true, force: true }); fs.mkdirSync(map);
    const cdp = await c.newCDPSession(p), L = [];
    cdp.on("Page.screencastFrame", x => { const n = map + String(L.length).padStart(4, "0") + ".jpg"; fs.writeFileSync(n, Buffer.from(x.data, "base64")); L.push([n, x.metadata.timestamp]); cdp.send("Page.screencastFrameAck", { sessionId: x.sessionId }).catch(() => {}); });
    const f = {
      rust: w,
      naar: (sel, ms, punt) => p.evaluate(([sel, ms, punt]) => new Promise(k => { const e = document.querySelector(sel), r = e.getBoundingClientRect(), van = scrollY, tot = van + r.top - (punt === .5 ? (innerHeight - r.height) / 2 : innerHeight * punt), t0 = performance.now(); (function s(t) { const q = Math.min(1, Math.max(0, (t - t0) / ms)), z = q < .5 ? 2 * q * q : 1 - (2 - 2 * q) ** 2 / 2; scrollTo(0, van + (tot - van) * z); q < 1 ? requestAnimationFrame(s) : k(); })(t0); }), [sel, ms, punt]),
      klik: async sel => { const r = await p.locator(sel).first().boundingBox(); await p.evaluate(([x, y]) => { document.getElementById("muis").style.transform = `translate(${x}px,${y}px)`; }, [r.x + r.width / 2, r.y + r.height / 2]); await w(620); await p.evaluate(() => document.getElementById("muis").classList.add("tik")); await w(110); await p.locator(sel).first().click({ force: true }); await p.evaluate(() => document.getElementById("muis").classList.remove("tik")); },
      dagen: async () => { const i = await p.evaluate(() => { const b = [...document.querySelectorAll(".maand")[1].querySelectorAll("button")]; for (let i = 7; i < b.length - 4; i++) if (!b[i].disabled && !b[i + 1].disabled && !b[i + 2].disabled && !b[i + 3].disabled) return i; return 0; }); await f.klik(`.maand:nth-child(2) button >> nth=${i}`); await w(250); await f.klik(`.maand:nth-child(2) button >> nth=${i + 3}`); },
    };
    await cdp.send("Page.startScreencast", { format: "jpeg", quality: 92, maxWidth: 1280, maxHeight: 800, everyNthFrame: 1 });
    await S[naam][1](f); await cdp.send("Page.stopScreencast"); await w(150);
    fs.writeFileSync(map + "lijst.txt", L.map(([n, t], i) => `file '${n}'\nduration ${(i + 1 < L.length ? L[i + 1][1] - t : .3).toFixed(4)}`).join("\n") + `\nfile '${L[L.length - 1][0]}'\n`);
    const uit = UIT + "top-" + naam + "-" + taal;
    execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", map + "lijst.txt", "-vf", "fps=25,scale=960:600:flags=lanczos,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "27", "-movflags", "+faststart", "-an", uit + ".mp4"]);
    const duur = L[L.length - 1][1] - L[0][1]; console.log(naam, taal, L.length + " beelden", duur.toFixed(1) + " s", (L.length / duur).toFixed(0) + " per s", Math.round(fs.statSync(uit + ".mp4").size / 1024) + " kB");
    await c.close();
    // stilstaande beelden: laptop, telefoon en (webshop) het beeld voor delen
    for (const [br, h, schaal, achter] of [[1280, 800, 1, ""], [390, 750, 2, "-mobiel"]].concat(naam === "peer-en-kap" ? [[1200, 630, 1, "og"]] : [])) {
      const c2 = await b.newContext({ viewport: { width: br, height: h }, deviceScaleFactor: schaal }), q = await c2.newPage(), png = map + "stil" + achter + ".png";
      await c2.route(u => u.hostname !== "localhost", r => r.abort());
      await q.goto("http://localhost:8123" + (taal === "nl" ? "/website-voorbeeld/" + naam : "/en/website-example/" + S[naam][0]) + "/", { waitUntil: "networkidle" });
      await q.addStyleTag({ content: ".tmbalk{display:none!important}" }); await w(1900);
      if (naam === "peer-en-kap") { await q.click(".alles"); await w(1500); await q.mouse.move(5, h - 5); }
      await q.screenshot({ path: png }); await c2.close();
      execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", png].concat(achter === "og" ? ["-q:v", "3", UIT + "top-og-" + taal + ".jpg"] : ["-c:v", "libwebp", "-quality", "82", uit + achter + ".webp"]));
    }
  }
  await b.close();
})();
