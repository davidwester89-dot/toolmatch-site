// node scripts/workers/tm-websitecheck.test.mjs
import assert from "node:assert"; import fs from "node:fs";
const bron = fs.readFileSync(new URL("./tm-websitecheck.js", import.meta.url), "utf8");
const w = await import("data:text/javascript;base64," + Buffer.from(bron + "\nexport { domein, lees, oordeel, check };").toString("base64"));
for (const [i, u] of [["bakkerjansen.nl", "bakkerjansen.nl"], [" https://www.Bakker.nl/pad?x=1 ", "www.bakker.nl"], ["http://u:p@site.nl:8080/x", "site.nl"], ["127.0.0.1", ""], ["localhost", ""], ["2130706433", ""], ["[::1]", ""], ["x.internal", ""], ["post.aitoolmatch.nl", ""], ["aitoolmatch.nl", "aitoolmatch.nl"], ["ftp://a.nl", ""], ["javascript:alert(1)", ""], ["", ""], ["münchen.de", "xn--mnchen-3ya.de"]]) assert.equal(w.domein(i), u, i);
const goed = `<!DOCTYPE html><html><head><title>Bakkerij Jansen in Utrecht | vers brood</title><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Bakkerij Jansen bakt elke dag vers brood in Utrecht. Bestel online en haal het op."><meta property="og:image" content="/a.jpg"><script type="application/ld+json">{"@type":"Bakery"}</script></head><body><h1>Vers</h1><a href="tel:030">bel</a><p>${"woord ".repeat(60)}</p><footer>&copy; 2015 - 2026 Jansen</footer></body></html>`;
const P = { ms: 200, https: true, xrobots: "", sitemap: true, zwaarste: 90000, doorstuur: true, variant: true, variantHost: "www.x.nl" };
let o = w.oordeel(w.lees(goed, "https://x.nl/", 2026), P, 2026); assert.equal(o.score, 100, JSON.stringify(o.punten.filter(p => p.s !== "g")));
const oud = `<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN"><html><head><title>Home</title><meta name="generator" content="WordPress 4.9.8"><script src="/wp-includes/js/jquery/jquery.js?ver=1.12.4"></script><script>ga('create','UA-123456-1')</script></head><body><font>a</font><font>a</font><font>a</font>${"woord ".repeat(60)}<img src="http://x.nl/a.jpg"> Copyright 2014</body></html>`;
o = w.oordeel(w.lees(oud, "http://x.nl/", 2026), { ...P, https: false, doorstuur: null }, 2026);
const s = Object.fromEntries(o.punten.map(p => [p.id, p.s + (p.v ?? "")]));
assert.equal(s.mobiel, "f"); assert.equal(s.cms, "fWordPress 4.9"); assert.equal(s.jquery, "l1.12"); assert.equal(s.statistiek, "f"); assert.equal(s.jaar, "f2014"); assert.equal(s.titel, "fHome"); assert.equal(s.code[0], "f"); assert(o.score < 50, o.score);
console.log("ok", o.score);
if (process.argv[2]) for (const h of process.argv.slice(2)) console.log(JSON.stringify(await w.check(h)));
