// Test van "Mijn site" in de echte Workers-omgeving (miniflare), los van het live systeem. Verstuurt niets.
//   npm i --prefix /tmp/mf miniflare@4
//   MF=/tmp/mf SITE=<map die door maak_bewerkbaar.py is gegaan, slug groenhof-test> node scripts/klantsite/test.mjs
import assert from "node:assert"; import fs from "node:fs"; import path from "node:path"; import { createRequire } from "node:module";
const { Miniflare, Response } = createRequire(path.resolve(process.env.MF || "/tmp/mf", "x.js"))("miniflare");
const hier = path.dirname(new URL(import.meta.url).pathname), SITE = process.env.SITE || "/tmp/gh";
const TYPE = { ".html": "text/html; charset=utf-8", ".json": "application/json", ".jpg": "image/jpeg" };
const bestand = (map) => (req) => { let p = new URL(req.url).pathname; if (p.endsWith("/")) p += "index.html"; const f = path.join(map, p); return fs.existsSync(f) && fs.statSync(f).isFile() ? new Response(fs.readFileSync(f), { headers: { "Content-Type": TYPE[path.extname(f)] || "application/octet-stream", ETag: '"x"' } }) : new Response("404", { status: 404 }); };
export const mails = []; export let aiAntwoord = { t: '{"wijzigingen":[],"antwoord":"ok"}' };
const flags = { modules: true, compatibilityDate: "2026-08-01" };
export const mf = new Miniflare({ workers: [
  { name: "mijnsite", ...flags, script: fs.readFileSync(hier + "/../workers/tm-mijnsite.js", "utf8"), d1Databases: ["DB"],
    serviceBindings: { MAIL: async (r) => { mails.push(await r.json()); return Response.json({ ok: true }); } },
    wrappedBindings: { AI: { scriptName: "nepai" } },
    outboundService: (r) => { const u = new URL(r.url); return u.pathname.endsWith("/_tm.json") ? bestand(SITE)(new Request("https://x/_tm.json")) : new Response("", { status: 404 }); } },
  { name: "nepai", modules: true, script: `export default () => ({ run: async (m, o) => { const l = o.messages[0].content.split("\\n").find((x) => x.includes("030 123 45 67")); return { response: '{"wijzigingen":[{"id":"' + l.split(" ")[0] + '","tekst":"030 765 43 21"},{"id":"bestaatniet","tekst":"x"}],"antwoord":"Nummer aangepast."}' }; } })` },
  // miniflare laat de Origin-kop weg; deze tussenworker zet hem terug
  { name: "voor", ...flags, script: `export default { fetch(r, e) { const h = new Headers(r.headers); h.set("Origin", h.get("x-o") || ""); return e.W.fetch(new Request(r, { headers: h })); } }`, serviceBindings: { W: "mijnsite" } },
  { name: "site", ...flags, script: fs.readFileSync(SITE + "/_worker.js", "utf8"), serviceBindings: { MIJN: "mijnsite", ASSETS: bestand(SITE) } },
] });
const db = await mf.getD1Database("DB", "mijnsite");
for (const q of fs.readFileSync(hier + "/schema.sql", "utf8").split(";").map((x) => x.trim()).filter(Boolean)) await db.prepare(q).run();
const klant = (slug, email, extra = {}) => db.prepare("INSERT INTO site (slug, naam, email, url, basis, goedkeuren, actief) VALUES (?,?,?,?,?,?,?)").bind(slug, slug, email, "https://" + slug + ".nl/", "https://" + slug + ".test", extra.g || 0, extra.a ?? 1).run();
await klant("groenhof-test", "a@a.nl"); await klant("ander-bedrijf", "b@b.nl"); await klant("gestopt", "c@c.nl", { a: 0 }); await klant("keuring", "d@d.nl", { g: 1 });
if (process.argv[2] !== "laatstaan") {
const w = await mf.getWorker("voor"), site = await mf.getWorker("site");
const post = async (r, b, o = "https://toolmatch.nl") => { const x = await w.fetch("https://w/api/" + r, { method: "POST", headers: { "x-o": o, "Content-Type": "application/json" }, body: JSON.stringify(b) }); return { st: x.status, ...(await x.json().catch(() => ({}))) }; };
const login = async (email) => { const n = mails.length; assert.equal((await post("link", { email })).st, 200); assert.equal(mails.length, n + 1); const t = mails.at(-1).tekst.match(/#t=([a-f0-9]{48})/)[1]; const r = await post("in", { t }); assert.equal(r.st, 200); assert.equal((await post("in", { t })).st, 401, "link werkt maar één keer"); return r.s; };
const L = JSON.parse(fs.readFileSync(SITE + "/_tm.json", "utf8")).velden, id = (v) => Object.keys(L).find((i) => L[i].v === v);
const TEL = id("030 123 45 67"), H1 = id("Een tuin om in te leven,"), P = id("Je krijgt vooraf een vaste prijs."), HERO = id("/assets/foto-1.jpg"), IMG = id("/assets/foto-5.jpg"), MAIL = id("info@toolmatch.nl");
const html = async () => (await site.fetch("https://groenhof-test.nl/")).text();

// inloggen
let n = mails.length; assert.equal((await post("link", { email: "onbekend@x.nl" })).st, 200); assert.equal((await post("link", { email: "c@c.nl" })).st, 200); assert.equal(mails.length, n, "onbekend of gestopt: geen mail, wel hetzelfde antwoord");
assert.equal((await post("link", { email: "geenmail" })).st, 422); assert.equal((await post("site", { s: "x" })).st, 401); assert.equal((await post("site", { s: "a".repeat(48) })).st, 401); assert.equal((await post("site", {}, "https://evil.nl")).st, 403);
const a = await login("A@a.nl"), b = await login("b@b.nl"), d = await login("d@d.nl");

// afscherming: b komt nergens bij de site van a
for (const r of ["site", "ai", "foto", "opslaan", "terug"]) assert.equal((await post(r, { s: b, slug: "groenhof-test", vraag: "wijzig alles", items: [{ id: H1, naar: "gehackt" }], w: 1, data: "/9j/" })).st, 403, r);
assert.equal((await post("site", { s: b })).site.slug, "ander-bedrijf");

// tekst aanpassen en meteen online, ook in schema en tel-link; html wordt tekst
const voor = await html(); assert(voor.includes("Een tuin om in te leven"));
let r = await post("opslaan", { s: a, slug: "groenhof-test", items: [{ id: H1, naar: "Nieuw <script>alert(1)</script>\nregel" }, { id: TEL, naar: "06 11 22 33 44" }, { id: P, naar: "" }] });
assert.equal(r.st, 200, JSON.stringify(r)); assert.equal(r.wacht, false);
let h = await html(); assert(h.includes("Nieuw &lt;script&gt;alert(1)&lt;/script&gt;<br>regel")); assert(!h.includes("<script>alert(1)")); assert(h.includes('href="tel:0611223344"')); assert(h.includes('"telephone":"06 11 22 33 44"')); assert(!h.includes("vaste prijs.")); assert(!h.includes("030 123 45 67"));
const res = await site.fetch("https://groenhof-test.nl/", { headers: { "If-None-Match": '"x"' } }); assert.equal(res.status, 200); assert.equal(res.headers.get("etag"), null);
assert((await (await site.fetch("https://groenhof-test.nl/?_tm=1")).text()).includes("Een tuin om in te leven"), "bron blijft het origineel");

// controle op invoer
for (const [items, f] of [[[{ id: "bestaatniet", naar: "x" }], "veld"], [[{ id: "__proto__", naar: "x" }], "veld"], [[{ id: H1, naar: "" }], "nietleeg"], [[{ id: MAIL, naar: "geen mail" }], "mail"], [[{ id: TEL, naar: "bel" }], "tel"], [[{ id: H1, naar: "x".repeat(2001) }], "lang"], [[{ id: IMG, naar: "https://evil.nl/x.jpg" }], "foto"], [[{ id: IMG, naar: "/_tm/foto/" + "a".repeat(32) }], "foto"], [[], "leeg"]]) assert.equal((await post("opslaan", { s: a, slug: "groenhof-test", items })).fout, f, f);

// foto's
assert.equal((await post("foto", { s: a, slug: "groenhof-test", data: btoa("<svg onload=alert(1)>") })).st, 422);
const jpg = fs.readFileSync(SITE + "/assets/foto-2.jpg"); const f = await post("foto", { s: a, slug: "groenhof-test", data: jpg.toString("base64") }); assert.equal(f.st, 200, JSON.stringify(f));
assert.equal((await post("opslaan", { s: a, slug: "groenhof-test", items: [{ id: IMG, naar: f.pad }, { id: HERO, naar: f.pad }] })).st, 200);
h = await html(); assert(h.includes(`src="${f.pad}"`)); assert(!h.includes("/assets/foto-5.jpg\"")); assert(h.includes(`url('${f.pad}')`), "achtergrond in css");
const g = await site.fetch("https://groenhof-test.nl" + f.pad); assert.equal(g.headers.get("content-type"), "image/jpeg"); assert.equal(Buffer.compare(Buffer.from(await g.arrayBuffer()), jpg), 0);
assert.equal((await w.fetch("https://w/foto/ander-bedrijf/" + f.id)).status, 404);
assert.equal((await post("opslaan", { s: b, slug: "ander-bedrijf", items: [{ id: IMG, naar: f.pad }] })).fout, "foto", "foto van een ander kan niet");

// terugzetten door klant: alleen wat nog zo staat
r = await post("site", { s: a, slug: "groenhof-test" }); const eerste = r.historie.at(-1);
await post("opslaan", { s: a, slug: "groenhof-test", items: [{ id: TEL, naar: "06 99 99 99 99" }] });
r = await post("terug", { s: a, slug: "groenhof-test", w: eerste.id }); assert.equal(r.st, 200); h = await html(); assert(h.includes("Een tuin om in te leven,")); assert(h.includes("06 99 99 99 99"), "latere aanpassing blijft"); assert.equal((await post("terug", { s: a, slug: "groenhof-test", w: eerste.id })).st, 409);
assert.equal((await post("terug", { s: b, slug: "ander-bedrijf", w: eerste.id })).st, 409, "andermans aanpassing");

// ToolMatch zet terug met de link uit de mail
await new Promise((x) => setTimeout(x, 200)); const m = mails.filter((x) => x.aan === "info@toolmatch.nl"); let t = m.at(-1).tekst.match(/#akkoord=([a-f0-9]{48})/)[1];
assert.equal((await post("akkoord", { t, doe: "kijk" })).status, "live"); assert.equal((await post("akkoord", { t, doe: "terug" })).status, "teruggezet"); h = await html(); assert(h.includes("06 11 22 33 44") || h.includes("030 123 45 67"));
assert.equal((await post("akkoord", { t: "f".repeat(48), doe: "ja" })).st, 404);

// eerst goedkeuren
r = await post("opslaan", { s: d, slug: "keuring", items: [{ id: H1, naar: "Wacht even" }] }); assert.equal(r.wacht, true); assert.deepEqual(r.live, {});
await new Promise((x) => setTimeout(x, 200)); t = mails.at(-1).tekst.match(/#akkoord=([a-f0-9]{48})/)[1]; assert.equal((await post("akkoord", { t, doe: "kijk" })).status, "wacht"); assert.equal((await post("akkoord", { t, doe: "ja" })).status, "live"); assert.equal(mails.at(-1).aan, "d@d.nl"); n = mails.length;
assert.equal((await post("akkoord", { t, doe: "ja" })).status, "live"); assert.equal(mails.length, n, "tweede klik doet niets");
assert.equal((await post("site", { s: d })).live[H1].t, "Wacht even");

// invoerbalk: onbekende kenmerken vallen weg, niets gaat vanzelf online
r = await post("ai", { s: a, slug: "groenhof-test", vraag: "ander nummer", concept: { [TEL]: "030 123 45 67" } }); assert.equal(r.st, 200, JSON.stringify(r)); assert.deepEqual(r.items, [{ id: TEL, naar: "030 765 43 21" }]); assert(!(await html()).includes("765 43 21"));

// uitloggen
await post("uit", { s: a }); assert.equal((await post("site", { s: a })).st, 401);
console.log("ok,", mails.length, "mails onderschept"); await mf.dispose();
}
