// ToolMatch websitecheck v1 (26-12-2026): leest alleen de homepage van een opgegeven domein en geeft per punt goed/letop/fout terug.
// Draait op check.aitoolmatch.nl. Slaat niets op: alleen tellers (gehasht IP, verlopen vanzelf) en de uitslag 10 minuten in cache.
// Binding: RL = ratelimit, 10 per 60 s (simple), namespace_id 2601.
// De teksten bij de punten staan in /websitecheck.js op de site. Test: node scripts/workers/tm-websitecheck.test.mjs
const ORIGINS = { "https://toolmatch.nl": 1, "https://www.toolmatch.nl": 1 };
const UA = "Mozilla/5.0 (compatible; ToolMatch-websitecheck/1.0; +https://toolmatch.nl/website-check/)";
const PER_UUR = 15, TOTAAL_DAG = 1000, CACHE_SEC = 600, MAX_BYTES = 1000000;

// ---------- adres: alleen een gewone domeinnaam. Pad, poort en inlog vallen weg, zodat dit geen open proxy is.
function domein(invoer) {
  let u; const s = String(invoer || "").trim().slice(0, 200);
  try { u = new URL(/^[a-z][a-z0-9+.-]*:\/\//i.test(s) ? s : "https://" + s); } catch (e) { return ""; }
  return /^https?:$/.test(u.protocol) && magHost(u.hostname) ? u.hostname.toLowerCase().replace(/\.$/, "") : "";
}
function magHost(h) {
  h = String(h || "").toLowerCase().replace(/\.$/, "");
  if (h.length > 120 || !/^([a-z0-9_]([a-z0-9_-]*[a-z0-9])?\.)+([a-z]{2,}|xn--[a-z0-9-]+)$/.test(h)) return false; // ook geen IP-adressen
  if (/\.(local|internal|localhost|test|example|invalid|home|lan|arpa|onion)$/.test(h)) return false;
  if (/\.workers\.dev$/.test(h) || (/(^|\.)aitoolmatch\.nl$/.test(h) && !/^(www\.)?aitoolmatch\.nl$/.test(h))) return false; // niet onze eigen workers
  return true;
}

// ---------- ophalen
async function haal(url, opt = {}) {
  const ctl = new AbortController(), tm = setTimeout(() => ctl.abort(), opt.ms || 8000), t0 = Date.now();
  try {
    const r = await fetch(url, { method: opt.method || "GET", redirect: "manual", signal: ctl.signal, headers: { "User-Agent": UA, "Accept": opt.accept || "text/html,application/xhtml+xml", "Accept-Language": "nl-NL,nl;q=0.9,en;q=0.7" } });
    const ms = Date.now() - t0;
    let tekst = "";
    if (opt.lees && r.ok && r.body) tekst = await leesTekst(r, opt.max || MAX_BYTES);
    else if (r.body) r.body.cancel().catch(() => {});
    return { status: r.status, headers: r.headers, ms, tekst, url };
  } catch (e) { return { status: 0, traag: ctl.signal.aborted, url }; } finally { clearTimeout(tm); }
}
async function leesTekst(r, max) {
  const rd = r.body.getReader(), delen = []; let n = 0;
  while (n < max) { const { done, value } = await rd.read(); if (done) break; delen.push(value); n += value.length; }
  if (n >= max) rd.cancel().catch(() => {});
  const buf = new Uint8Array(n); let o = 0; for (const d of delen) { buf.set(d, o); o += d.length; }
  let cs = ((r.headers.get("Content-Type") || "").match(/charset=["']?([\w-]+)/i) || [])[1];
  if (!cs) cs = (new TextDecoder("latin1").decode(buf.subarray(0, 3000)).match(/<meta[^>]{0,200}charset=["']?([\w-]+)/i) || [])[1];
  try { return new TextDecoder(cs || "utf-8").decode(buf); } catch (e) { return new TextDecoder().decode(buf); }
}
async function volg(start) {
  let url = start;
  for (let i = 0; i < 6; i++) {
    const r = await haal(url, { lees: true, ms: 10000 });
    const loc = r.status >= 300 && r.status < 400 && r.headers.get("Location");
    if (!loc) return r;
    let n; try { n = new URL(loc, url); } catch (e) { return { status: 0, url }; }
    if (!/^https?:$/.test(n.protocol) || !magHost(n.hostname) || (n.port && n.port !== "443" && n.port !== "80")) return { status: 0, url };
    url = n.toString();
  }
  return { status: 0, url };
}
const leeft = r => r.status > 0 && r.status < 520;

// ---------- HTML uitlezen
const ENT = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " ", ndash: "–", mdash: "—", copy: "©", euro: "€", eacute: "é", euml: "ë", iuml: "ï", ouml: "ö", uuml: "ü", egrave: "è", rsquo: "’", lsquo: "‘", raquo: "»", bull: "•" };
const decode = s => String(s || "").replace(/&(#x[0-9a-f]{1,6}|#\d{1,7}|[a-z]{2,8});/gi, (m, e) => {
  if (e[0] !== "#") return ENT[e.toLowerCase()] || m;
  const c = /^#x/i.test(e) ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10); return c > 31 && c < 0x110000 ? String.fromCodePoint(c) : " ";
});
const strip = s => decode(String(s || "").replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim();
const attr = (tag, naam) => { const m = tag.match(new RegExp("\\s" + naam + "\\s*=\\s*(?:\"([^\"]*)\"|'([^']*)'|([^\\s>]+))", "i")); return m ? decode(m[1] ?? m[2] ?? m[3] ?? "").trim() : null; };
const tags = (html, naam) => html.match(new RegExp("<" + naam + "\\b[^>]*>", "gi")) || [];

function lees(ruw, basis, jaarNu) {
  const html = ruw.replace(/<!--[\s\S]*?-->/g, " ");
  const kaal = html.replace(/<(script|style|noscript|template)\b[\s\S]*?<\/\1\s*>/gi, " ");
  const metas = tags(html, "meta");
  const meta = n => { for (const m of metas) if ((attr(m, "name") || attr(m, "property") || "").toLowerCase() === n) return attr(m, "content") || ""; return null; };
  const tekst = strip(kaal);
  const scripts = tags(html, "script").map(s => attr(s, "src")).filter(Boolean);
  const imgs = tags(kaal, "img");
  const x = { woorden: tekst ? tekst.split(" ").length : 0 };
  x.leeg = x.woorden < 40 && scripts.length > 0; // site die pas in de browser wordt opgebouwd: tekstpunten kunnen we dan niet zien
  x.viewport = meta("viewport");
  x.tel = /href\s*=\s*["']?\s*tel:/i.test(html);
  x.title = strip((html.match(/<title\b[^>]*>([\s\S]{0,1000}?)<\/title/i) || [])[1]);
  x.desc = meta("description");
  x.h1 = (kaal.match(/<h1\b/gi) || []).length;
  x.robots = [meta("robots"), meta("googlebot")].filter(Boolean).join(",");
  x.og = !!meta("og:image");
  x.imgs = imgs.length;
  x.zonderAlt = imgs.filter(i => attr(i, "alt") === null && !/\salt(\s|>|\/)/i.test(i)).length;
  x.schema = /(LocalBusiness|Organization|ProfessionalService|HomeAndConstructionBusiness|Store|Restaurant|Contractor|Plumber|Electrician|Dentist|HairSalon|BeautySalon|AutoRepair|Bakery|RealEstateAgent|LegalService|Attorney|AccountingService|MedicalBusiness|Corporation|FoodEstablishment|LodgingBusiness|HealthAndBeautyBusiness|AutomotiveBusiness|GeneralContractor|HousePainter|RoofingContractor|HVACBusiness|Physiotherapy)["'\s]/.test((html.match(/<script\b[^>]*ld\+json[^>]*>[\s\S]*?<\/script/gi) || []).join(" ") + (html.match(/itemtype=["'][^"']+["']/gi) || []).join(" "));
  x.scripts = scripts.length;
  x.mixed = /^https:/i.test(basis) ? [...tags(html, "img"), ...tags(html, "script"), ...tags(html, "iframe"), ...tags(html, "link").filter(l => /stylesheet/i.test(attr(l, "rel") || ""))].filter(t => /^http:\/\//i.test(attr(t, /^<link/i.test(t) ? "href" : "src") || "")).length : 0;
  // techniek
  const gen = metas.filter(m => (attr(m, "name") || "").toLowerCase() === "generator").map(m => attr(m, "content") || "").join(" | ");
  let m, oud = "";
  if ((m = gen.match(/WordPress (\d+)(\.\d+)?/i)) && +m[1] < 6) oud = "WordPress " + m[1] + (m[2] || "");
  else if ((m = gen.match(/Joomla!? ?(\d)/i)) && +m[1] < 4) oud = "Joomla " + m[1];
  else if (/Joomla! - Open Source/i.test(gen) && /\/media\/(jui|system\/js\/mootools)/i.test(html)) oud = "Joomla 3";
  else if ((m = gen.match(/Drupal (\d+)/i)) && +m[1] < 10) oud = "Drupal " + m[1];
  else if ((m = gen.match(/FrontPage|Dreamweaver|iWeb|Web Studio|WebSite X5 (?:Evolution|Home) \d|Microsoft Word/i))) oud = m[0];
  x.cms = oud;
  const jq = scripts.map(s => (s.match(/jquery[\/.-]v?(\d+)\.(\d+)(?:\.\d+)?(?:[\/.-]|$)/i) || (/\/jquery(\.min)?\.js/i.test(s) && s.match(/[?&]ver?=(\d+)\.(\d+)/i)))).filter(Boolean).map(a => [+a[1], +a[2]]);
  x.jquery = jq.length ? jq.sort((a, b) => a[0] - b[0] || a[1] - b[1])[0].join(".") : "";
  const ot = [];
  if (/<frameset\b/i.test(html)) ot.push("frames");
  if (/\.swf\b/i.test(html)) ot.push("Flash");
  if (/<(marquee|blink)\b/i.test(kaal)) ot.push("marquee");
  if ((kaal.match(/<font\b/gi) || []).length > 2) ot.push("font");
  if ((kaal.match(/<table\b/gi) || []).length >= 4 && !/<(main|section|article|header|footer|nav)\b/i.test(kaal)) ot.push("tabellen");
  if (!/^\s*<!doctype html\s*(>|system)/i.test(ruw.replace(/^\uFEFF/, "")) ) ot.push("doctype");
  x.oudeCode = ot;
  x.ua = /["']UA-\d{4,}-\d+["']/.test(html) && !/["'](G|GTM)-[A-Z0-9]{5,}["']/.test(html);
  const jaren = [];
  for (const a of tekst.matchAll(/(?:©|\(c\)|copyright)([^©]{0,60})/gi)) for (const j of a[1].matchAll(/\b(19|20)\d\d\b/g)) if (+j[0] <= jaarNu + 1) jaren.push(+j[0]);
  x.jaar = jaren.length ? Math.max(...jaren) : 0;
  // eerste afbeeldingen om te wegen
  const srcs = [];
  for (const i of imgs) { const s = attr(i, "data-src") || attr(i, "data-lazy-src") || attr(i, "src") || ""; if (!s || /^data:/i.test(s) || /\.svg(\?|$)/i.test(s)) continue; try { const u = new URL(s, basis); if (/^https?:$/.test(u.protocol) && !u.port && magHost(u.hostname) && !srcs.includes(u.toString())) srcs.push(u.toString()); } catch (e) {} if (srcs.length >= 8) break; }
  x.srcs = srcs;
  return x;
}

// ---------- oordeel per punt: g(oed), l(et op), f(out); punten zonder uitslag laten we weg. v = waarde voor de tekst.
function oordeel(x, p, jaarNu) {
  const r = [], zet = (id, groep, w, s, v) => { if (s) r.push({ id, groep, w, s, v: v === undefined ? null : v }); };
  const vp = x.viewport;
  zet("mobiel", "telefoon", 5, vp === null || !vp ? "f" : /width\s*=\s*device-width/i.test(vp) ? "g" : "f");
  if (vp) zet("zoom", "telefoon", 1, /user-scalable\s*=\s*(no|0)\b|maximum-scale\s*=\s*1(\.0*)?\s*(,|;|$)/i.test(vp) ? "l" : "g");
  if (!x.leeg) zet("bellen", "telefoon", 2, x.tel ? "g" : "l");

  zet("reactie", "snelheid", 3, p.ms > 1800 ? "f" : p.ms > 800 ? "l" : "g", Math.round(p.ms));
  if (p.zwaarste) zet("beeld", "snelheid", 3, p.zwaarste > 1000000 ? "f" : p.zwaarste > 400000 ? "l" : "g", Math.round(p.zwaarste / 1000));
  zet("scripts", "snelheid", 2, x.scripts > 40 ? "f" : x.scripts > 20 ? "l" : "g", x.scripts);

  zet("https", "veiligheid", 5, p.https ? "g" : "f");
  if (p.https && p.doorstuur !== null) zet("doorstuur", "veiligheid", 2, p.doorstuur ? "g" : "l");
  if (p.https) zet("mixed", "veiligheid", 1, x.mixed ? "l" : "g", x.mixed);
  zet("cms", "veiligheid", 3, x.cms ? "f" : "g", x.cms || null);
  if (x.jquery) zet("jquery", "veiligheid", 2, +x.jquery.split(".")[0] < 3 ? "l" : "g", x.jquery);
  if (p.variant !== null) zet("www", "veiligheid", 2, p.variant ? "g" : "f", p.variantHost);

  const dicht = /(^|[,\s])(noindex|none)\b/i.test(x.robots + "," + (p.xrobots || ""));
  zet("noindex", "google", 5, dicht ? "f" : "g");
  const tl = x.title.length, kaal = /^(home|homepage|welkom|welcome|index|untitled|new page|startpagina|home ?page)?\s*[-|]?\s*$/i.test(x.title);
  zet("titel", "google", 3, kaal ? "f" : tl < 15 || tl > 70 ? "l" : "g", x.title.slice(0, 120));
  zet("omschrijving", "google", 2, !x.desc ? "f" : x.desc.length < 50 || x.desc.length > 200 ? "l" : "g", x.desc ? x.desc.length : 0);
  if (!x.leeg) {
    zet("h1", "google", 1, x.h1 ? "g" : "l");
    if (x.imgs > 2) zet("alt", "google", 1, x.zonderAlt / x.imgs > 0.3 ? "l" : "g", x.zonderAlt);
  }
  zet("schema", "google", 1, x.schema ? "g" : "l");
  if (p.sitemap !== null) zet("sitemap", "google", 1, p.sitemap ? "g" : "l");

  if (x.jaar) zet("jaar", "actueel", 2, jaarNu - x.jaar >= 3 ? "f" : jaarNu - x.jaar === 2 ? "l" : "g", x.jaar);
  const zwaar = x.oudeCode.filter(o => o === "frames" || o === "Flash" || o === "marquee");
  zet("code", "actueel", 3, zwaar.length || x.oudeCode.length > 1 ? "f" : x.oudeCode.length ? "l" : "g", x.oudeCode.join(","));
  if (x.ua) zet("statistiek", "actueel", 1, "f");
  zet("delen", "actueel", 1, x.og ? "g" : "l");
  // aftrek vanaf 100: een fout kost 5x het gewicht, een aandachtspunt 2x. Geijkt op 14 echte mkb-sites (25-12-2026).
  let score = Math.max(5, 100 - r.reduce((a, c) => a + c.w * (c.s === "f" ? 5 : c.s === "l" ? 2 : 0), 0));
  // één ernstig gebrek betekent altijd een onvoldoende
  if (r.some(c => c.s === "f" && c.w === 5)) score = Math.min(score, 55);
  return { score, punten: r };
}

async function check(host) {
  const jaarNu = new Date().getUTCFullYear();
  let r = await volg("https://" + host + "/"), certFout = false;
  if (!r.status || r.status >= 520) {
    certFout = r.status === 525 || r.status === 526;
    const h = await volg("http://" + host + "/");
    if (h.status > 0 && h.status < 520) r = h;
    else if (!host.startsWith("www.") && host.split(".").length === 2) { const w = await volg("https://www." + host + "/"); if (w.status > 0 && w.status < 520) r = w; }
  }
  if (!r.status || r.status >= 520 || r.status === 404 || r.status === 410) return { ok: false, fout: r.traag ? "traag" : "bereik", code: r.status };
  if (r.status !== 200) return { ok: false, fout: "geblokkeerd" };
  if (!/html/i.test(r.headers.get("Content-Type") || "html") || r.tekst.length < 50) return { ok: false, fout: "bereik" };
  if (r.tekst.length < 60000 && /<title>\s*(Just a moment|Attention Required|Een moment geduld|Access denied|Security check)/i.test(r.tekst)) return { ok: false, fout: "geblokkeerd" };
  const eind = new URL(r.url), x = lees(r.tekst, r.url, jaarNu), eh = eind.hostname, naakt = eh.replace(/^www\./, "");
  const ander = eh.startsWith("www.") ? naakt : naakt.split(".").length === 2 ? "www." + naakt : "";
  const https = eind.protocol === "https:";
  // traag bij de eerste meting: nog één keer meten en de snelste nemen, zodat een toevallige piek niet meetelt
  if (r.ms > 800) { const n = await haal(r.url, { ms: 6000 }); if (n.status === 200) r.ms = Math.min(r.ms, n.ms); }
  const [viaHttp, variant, robots, ...beelden] = await Promise.all([
    https ? haal("http://" + eh + "/", { ms: 6000 }) : null,
    ander && magHost(ander) ? haal("https://" + ander + "/", { ms: 6000 }) : null,
    haal(eind.origin + "/robots.txt", { ms: 5000, lees: true, max: 50000, accept: "text/plain" }),
    ...x.srcs.map(s => haal(s, { ms: 5000, method: "HEAD", accept: "image/*" })),
  ]);
  let sitemap = robots.status === 200 && /^\s*sitemap\s*:/im.test(robots.tekst) ? true : null;
  if (sitemap === null) { const s = await haal(eind.origin + "/sitemap.xml", { ms: 5000 }); if (s.status) sitemap = s.status === 200 || (s.status >= 300 && s.status < 400 && /sitemap|\.xml/i.test(s.headers.get("Location") || "")); }
  const maten = beelden.map(b => b.status === 200 && /^image\//i.test(b.headers.get("Content-Type") || "") ? +b.headers.get("Content-Length") || 0 : 0);
  const p = {
    ms: r.ms, https: https && !certFout, xrobots: r.headers.get("X-Robots-Tag") || "", sitemap, zwaarste: Math.max(0, ...maten),
    doorstuur: !viaHttp || !leeft(viaHttp) ? null : viaHttp.status >= 300 && viaHttp.status < 400 ? /^https:/i.test(viaHttp.headers.get("Location") || "") : viaHttp.status === 200 ? false : null,
    variant: !variant || variant.traag ? null : leeft(variant), variantHost: ander,
  };
  const o = oordeel(x, p, jaarNu);
  return { ok: true, host: eh, leeg: x.leeg, ...o };
}

// ---------- tellers (zelfde aanpak als atm-demo)
async function hash(s) { const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)); return [...new Uint8Array(d)].slice(0, 12).map(b => b.toString(16).padStart(2, "0")).join(""); }
async function tel(key, ttl) {
  const c = caches.default, req = new Request("https://check.aitoolmatch.nl/_teller/" + key), r = await c.match(req), n = r ? parseInt(await r.text(), 10) || 0 : 0;
  await c.put(req, new Response(String(n + 1), { headers: { "Cache-Control": "max-age=" + ttl } })); return n + 1;
}

export default {
  async fetch(req, env, ctx) {
    const o = req.headers.get("Origin") || "";
    if (!ORIGINS[o]) return new Response(null, { status: 403 });
    const cors = { "Access-Control-Allow-Origin": o, "Access-Control-Allow-Methods": "POST", "Access-Control-Allow-Headers": "Content-Type", "Vary": "Origin" };
    const json = (b, st) => new Response(JSON.stringify(b), { status: st || 200, headers: { ...cors, "Content-Type": "application/json", "Cache-Control": "no-store" } });
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
    if (req.method !== "POST") return json({ ok: false }, 405);
    const raw = await req.text(); if (raw.length > 1000) return json({ ok: false, fout: "url" }, 413);
    let b; try { b = JSON.parse(raw); } catch (e) { return json({ ok: false, fout: "url" }, 400); }
    const host = domein(b && b.url); if (!host) return json({ ok: false, fout: "url" }, 400);
    // harde rem per minuut (binding RL, telt ook gelijktijdige verzoeken); de cachetellers hieronder begrenzen per uur en per dag
    const ip = req.headers.get("CF-Connecting-IP") || "x";
    if (env.RL && !(await env.RL.limit({ key: ip })).success) return json({ ok: false, fout: "limiet" }, 429);
    const nu = new Date().toISOString();
    if (await tel("u/" + nu.slice(0, 13) + "/" + await hash(ip + "|tm-check-2026"), 3600) > PER_UUR) return json({ ok: false, fout: "limiet" }, 429);
    const sleutel = new Request("https://check.aitoolmatch.nl/_uitslag2/" + host), eerder = await caches.default.match(sleutel);
    if (eerder) return json(await eerder.json());
    if (await tel("d/" + nu.slice(0, 10), 86400) > TOTAAL_DAG) return json({ ok: false, fout: "druk" }, 503);
    let uit; try { uit = await check(host); } catch (e) { uit = { ok: false, fout: "bereik" }; }
    if (uit.ok) ctx.waitUntil(caches.default.put(sleutel, new Response(JSON.stringify(uit), { headers: { "Content-Type": "application/json", "Cache-Control": "max-age=" + CACHE_SEC } })));
    return json(uit, uit.ok ? 200 : 422);
  }
};
