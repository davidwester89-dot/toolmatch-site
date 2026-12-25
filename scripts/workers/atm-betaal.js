// atm-betaal: betaallink voor webbestellingen van ToolMatch via Mollie.
// Geen sleutels in de code: secret MOLLIE_KEY. D1-binding DB (klikteller), tabel bestelling (aangemaakt door de mail-worker bij de bestelbevestiging).
// GET  /betaal/<sleutel>   maakt een Mollie-betaling voor het factuurbedrag en stuurt de klant door naar de betaalpagina
// GET  /status/<sleutel>   status voor toolmatch.nl/betaald/
// GET  /zoek/<ref>         bedankpagina: betaallink (sleutel) opzoeken met de referentie uit het bestelformulier
// POST /mollie/webhook     Mollie meldt een statuswijziging; we halen de betaling zelf op bij Mollie en zetten de bestelling op betaald
// Stornering (chargeback): Mollie roept dezelfde webhook aan. De bestelling gaat dan weer op open; de mail-worker meldt het en stuurt de klant een nieuwe betaallink.
// Automatische incasso: bij een abonnement legt de eerste betaling een machtiging vast (alleen als Mollie dat voor iDEAL toelaat, dus zodra SEPA-incasso aanstaat).
// Een verlenging (rij met soort 'verlenging', gemaakt door de mail-worker) schrijven we op de vervaldag automatisch af. Mislukt dat, dan volgt dezelfde weg als bij een stornering.
// GET  /incasso/stand      kan een eerste betaling nu een machtiging vastleggen?
// POST /incasso/ronde      hetzelfde als de cron (elk uur): incasso's starten en lopende incasso's nakijken
// AI-assistent (12-12): bestelling.valuta (EUR of USD) en taal (nl of en). Dollars alleen met methodes die Mollie in dollars aanbiedt (creditcard), zonder machtiging; Engelse klanten komen terug op /en/paid/.
// GET  /methodes?valuta=USD welke betaalmethodes Mollie nu aanbiedt voor die valuta (controle)
const SITE = "https://toolmatch.nl", ZELF = "https://atm-betaal.matchteller.workers.dev";
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store", "access-control-allow-origin": SITE } });
const naar = (u) => new Response(null, { status: 302, headers: { location: u, "cache-control": "no-store", "referrer-policy": "no-referrer" } });
const bedrag = (c) => (c / 100).toFixed(2);
const munt = (b) => (b && ["USD", "GBP"].includes(b.valuta) ? b.valuta : "EUR");
// Live-sleutel staat als secret MOLLIE_KEY_LIVE (Dave 12-12); MOLLIE_KEY blijft als terugval.
const sleutelEnv = (env) => (env.MOLLIE_KEY_LIVE ? { ...env, MOLLIE_KEY: env.MOLLIE_KEY_LIVE } : env);

async function mollie(env, pad, body, eenmalig) {
  const r = await fetch("https://api.mollie.com/v2/" + pad, { method: body ? "POST" : "GET", headers: { authorization: "Bearer " + env.MOLLIE_KEY, ...(body ? { "content-type": "application/json" } : {}), ...(eenmalig ? { "idempotency-key": eenmalig } : {}) }, body: body ? JSON.stringify(body) : undefined });
  const j = await r.json().catch(() => ({}));
  return { ok: r.ok, status: r.status, j };
}
// Is een betaalde betaling teruggeboekt? Geeft het bedrag (centen) en de reden, of null. Een teruggedraaide stornering telt niet.
async function teruggeboekt(env, p) {
  const r = await mollie(env, "payments/" + p.id + "/chargebacks");
  if (!r.ok) throw new Error("mollie " + r.status);
  const l = ((r.j && r.j._embedded && r.j._embedded.chargebacks) || []).filter((c) => c && !c.reversedAt);
  if (!l.length) return null;
  const reden = l[0].reason && typeof l[0].reason === "object" ? (l[0].reason.description || l[0].reason.code) : l[0].reason;
  return { bedrag: Math.round(l.reduce((t, c) => t + Number((c.amount && c.amount.value) || 0), 0) * 100), reden: String(reden || "").replace(/[\u0000-\u001f]/g, " ").slice(0, 120) };
}
// Verwerkt de stand van één Mollie-betaling. Het bedrag en de sleutel moeten kloppen met de bestelling. Geeft de stand van de bestelling terug (of false).
async function verwerk(env, p) {
  const sleutel = p && p.metadata && String(p.metadata.sleutel || "");
  if (!/^[0-9a-f]{32}$/.test(sleutel) || !/^tr_[A-Za-z0-9]+$/.test(String(p.id || ""))) return false;
  const b = await env.DB.prepare(`SELECT incl, status, mollie_id, storno_id, incasso_id, incasso_status, valuta FROM bestelling WHERE sleutel = ?1`).bind(sleutel).first();
  if (!b || !p.amount || p.amount.currency !== munt(b) || p.amount.value !== bedrag(b.incl)) return false;
  if (p.status === "paid") {
    const cb = await teruggeboekt(env, p);
    if (cb) {
      // alleen de betaling waarmee de bestelling betaald is, en elke stornering één keer
      if (b.status === "betaald" && b.mollie_id === p.id && b.storno_id !== p.id) {
        const nu = new Date().toISOString();
        await env.DB.prepare(`UPDATE bestelling SET status = 'open', mollie_status = 'chargeback', storno_op = ?2, storno_bedrag = ?3, storno_reden = ?4, storno_id = ?5, storno_gemeld = NULL, maan = 0, maan_op = NULL, maan_basis = ?2, gemeld = NULL WHERE sleutel = ?1 AND status = 'betaald' AND mollie_id = ?5`).bind(sleutel, nu, cb.bedrag || b.incl, cb.reden, p.id).run();
        return "open";
      }
      return b.status === "betaald" ? "betaald" : "open";
    }
    if (b.status !== "betaald") await env.DB.prepare(`UPDATE bestelling SET status = 'betaald', betaald_op = ?2, mollie_id = ?3, mollie_status = 'paid', incasso_status = CASE WHEN incasso_id = ?3 THEN 'betaald' ELSE incasso_status END WHERE sleutel = ?1 AND status <> 'betaald'`).bind(sleutel, p.paidAt || new Date().toISOString(), p.id).run();
    // betaalmethode onthouden voor de factuur ("Betaald op ..., via iDEAL")
    if (p.method) await env.DB.prepare(`UPDATE bestelling SET mollie_methode = ?2 WHERE sleutel = ?1 AND mollie_id = ?3 AND mollie_methode IS NULL`).bind(sleutel, String(p.method).slice(0, 20), p.id).run();
    // eerste betaling van een abonnement: de machtiging onthouden voor de verlenging
    if (p.sequenceType === "first" && /^mdt_[A-Za-z0-9]+$/.test(String(p.mandateId || "")) && /^cst_[A-Za-z0-9]+$/.test(String(p.customerId || ""))) await env.DB.prepare(`UPDATE bestelling SET mandaat = ?2, mollie_klant = ?3 WHERE sleutel = ?1`).bind(sleutel, p.mandateId, p.customerId).run();
    return "betaald";
  }
  // een automatische incasso die mislukt: zelfde weg als een stornering (melding, betaallink aan de klant, daarna de herinneringen)
  if (b.status !== "betaald" && b.incasso_id === p.id && b.incasso_status === "gestart" && ["failed", "canceled", "expired"].includes(p.status)) {
    const d = p.details || {};
    await mislukt(env, sleutel, d.bankReason || d.failureMessage || d.failureReason || "Incasso mislukt", p.id, String(p.status));
    return "open";
  }
  if (b.status !== "betaald") await env.DB.prepare(`UPDATE bestelling SET mollie_status = ?2 WHERE sleutel = ?1 AND status <> 'betaald'`).bind(sleutel, String(p.status || "").slice(0, 20)).run();
  return b.status === "betaald" ? "betaald" : "open";
}
const vandaag = () => new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Amsterdam" });
async function mislukt(env, sleutel, reden, id, stand) {
  const nu = new Date().toISOString();
  await env.DB.prepare(`UPDATE bestelling SET incasso_status = 'mislukt', mollie_status = ?6, storno_op = ?2, storno_bedrag = incl, storno_reden = ?3, storno_id = ?4, storno_gemeld = NULL, maan = 0, maan_op = NULL, maan_basis = ?2 WHERE sleutel = ?1 AND status = 'open' AND incasso_status IN ('bezig', 'gestart') AND COALESCE(incasso_id, '') = ?5`)
    .bind(sleutel, nu, String(reden || "").replace(/[\u0000-\u001f]/g, " ").slice(0, 120), id || null, id || "", String(stand || "mislukt").slice(0, 20)).run();
}
// Kan een eerste betaling met iDEAL nu een machtiging vastleggen? Mollie geeft iDEAL hier alleen terug als SEPA-incasso aanstaat.
async function eerstKan(env) {
  const r = await mollie(env, "methods?sequenceType=first");
  if (!r.ok) return null;
  const ids = ((r.j && r.j._embedded && r.j._embedded.methods) || []).map((m) => String(m.id));
  return { kan: ids.includes("ideal"), ids };
}
// Start de automatische incasso voor één verlenging. Elke verlenging hooguit één keer.
async function incasso(env, sleutel) {
  const b = await env.DB.prepare(`SELECT ordernr, incl, status, test, soort, verval, mollie_id, mollie_klant, incasso_status, valuta FROM bestelling WHERE sleutel = ?1`).bind(sleutel).first();
  if (!b || munt(b) !== "EUR" || b.status !== "open" || b.soort !== "verlenging" || !/^cst_[A-Za-z0-9]+$/.test(String(b.mollie_klant || "")) || b.incasso_status) return "nee";
  if (env.MOLLIE_KEY.startsWith("test_") && !b.test) return "nee";
  if (!b.verval || String(b.verval).slice(0, 10) > vandaag()) return "vroeg";
  // is de klant net zelf aan het betalen via de betaallink, dan wachten we een ronde
  if (b.mollie_id) { const l = await mollie(env, "payments/" + b.mollie_id); if (l.ok && ["open", "pending", "authorized"].includes(l.j.status) && Date.now() - new Date(l.j.createdAt).getTime() < 36e5) return "wacht"; if (l.ok && (await verwerk(env, l.j)) === "betaald") return "betaald"; }
  const nu = new Date().toISOString();
  const c = await env.DB.prepare(`UPDATE bestelling SET incasso_status = 'bezig', incasso_op = ?2 WHERE sleutel = ?1 AND status = 'open' AND incasso_status IS NULL`).bind(sleutel, nu).run();
  if (!c.meta || c.meta.changes !== 1) return "nee";
  const m = await mollie(env, "customers/" + b.mollie_klant + "/mandates?limit=50");
  if (!m.ok && m.status !== 404 && m.status !== 410) { await env.DB.prepare(`UPDATE bestelling SET incasso_status = NULL, incasso_op = NULL WHERE sleutel = ?1 AND incasso_status = 'bezig'`).bind(sleutel).run(); return "later"; }
  const md = ((m.j && m.j._embedded && m.j._embedded.mandates) || []).find((x) => x && x.status === "valid" && /^mdt_[A-Za-z0-9]+$/.test(String(x.id)));
  if (!md) { await mislukt(env, sleutel, "Geen geldige machtiging", null, "geen machtiging"); return "geen machtiging"; }
  const p = await mollie(env, "payments", { amount: { currency: "EUR", value: bedrag(b.incl) }, description: `ToolMatch ${b.ordernr}`, customerId: b.mollie_klant, mandateId: md.id, sequenceType: "recurring", webhookUrl: `${ZELF}/mollie/webhook`, metadata: { sleutel, ordernr: b.ordernr } }, "incasso-" + sleutel);
  if (!p.ok || !/^tr_[A-Za-z0-9]+$/.test(String(p.j.id || ""))) {
    if (p.status >= 500 || !p.status) { await env.DB.prepare(`UPDATE bestelling SET incasso_status = NULL, incasso_op = NULL WHERE sleutel = ?1 AND incasso_status = 'bezig'`).bind(sleutel).run(); return "later"; }
    await mislukt(env, sleutel, (p.j && p.j.detail) || "Incasso geweigerd", null, "geweigerd"); return "geweigerd";
  }
  await env.DB.prepare(`UPDATE bestelling SET incasso_status = 'gestart', incasso_id = ?2, mollie_id = ?2, mollie_status = ?3 WHERE sleutel = ?1 AND incasso_status = 'bezig'`).bind(sleutel, p.j.id, String(p.j.status || "").slice(0, 20)).run();
  await verwerk(env, p.j);
  return "gestart";
}
// Elk uur: incasso's van vandaag starten, lopende incasso's nakijken (voor als een melding van Mollie is gemist) en vastgelopen pogingen afmelden.
async function ronde(env) {
  const uit = { gestart: 0, nagekeken: 0, vast: 0 };
  try { const e = await eerstKan(env); if (e) { uit.incasso = e.kan ? "aan" : "uit"; await env.DB.prepare(`INSERT INTO instelling (sleutel, waarde) VALUES ('incasso', ?1) ON CONFLICT(sleutel) DO UPDATE SET waarde = excluded.waarde`).bind(uit.incasso).run(); } } catch (e) {}
  const toe = (await env.DB.prepare(`SELECT sleutel FROM bestelling WHERE status = 'open' AND soort = 'verlenging' AND mollie_klant IS NOT NULL AND mandaat IS NOT NULL AND incasso_status IS NULL AND verval IS NOT NULL AND substr(verval, 1, 10) <= ?1 AND ordernr NOT LIKE 'ATM-TEST%' ORDER BY verval LIMIT 5`).bind(vandaag()).all()).results || [];
  for (const r of toe) { try { if ((await incasso(env, r.sleutel)) === "gestart") uit.gestart++; } catch (e) {} }
  const oud = new Date(Date.now() - 20 * 36e5).toISOString();
  const loop = (await env.DB.prepare(`SELECT sleutel, incasso_id FROM bestelling WHERE status = 'open' AND incasso_status = 'gestart' AND incasso_id IS NOT NULL AND incasso_op < ?1 ORDER BY incasso_op LIMIT 5`).bind(oud).all()).results || [];
  for (const r of loop) { try { const l = await mollie(env, "payments/" + r.incasso_id); if (l.ok) { await verwerk(env, l.j); uit.nagekeken++; } } catch (e) {} }
  const vast = (await env.DB.prepare(`SELECT sleutel FROM bestelling WHERE status = 'open' AND incasso_status = 'bezig' AND incasso_id IS NULL AND incasso_op < ?1 LIMIT 5`).bind(new Date(Date.now() - 2 * 36e5).toISOString()).all()).results || [];
  for (const r of vast) { try { await mislukt(env, r.sleutel, "Incasso niet gestart", null, "niet gestart"); uit.vast++; } catch (e) {} }
  return uit;
}
export default {
  async scheduled(ev, env, ctx) { env = sleutelEnv(env); if (env.MOLLIE_KEY && env.DB) ctx.waitUntil(ronde(env).catch(() => {})); },
  async fetch(req, env) {
    // de site staat sinds 25-12-2026 op toolmatch.nl; beide domeinen mogen de betaalstatus lezen
    const r = await antwoord(req, env), o = req.headers.get("Origin") || "";
    if (!/^https:\/\/(www\.)?(ai)?toolmatch\.nl$/.test(o)) return r;
    const k = new Response(r.body, r); k.headers.set("access-control-allow-origin", o); k.headers.append("vary", "Origin"); return k;
  }
};
async function antwoord(req, env) {
    env = sleutelEnv(env);
    const u = new URL(req.url);
    if (!env.MOLLIE_KEY || !env.DB) return json({ ok: false, fout: "nog niet actief" }, 503);
    if (u.pathname === "/mollie/webhook") {
      // Mollie stuurt alleen een id; de stand halen we zelf op, dus een vervalste melding kan niets op betaald zetten
      if (req.method !== "POST") return new Response("", { status: 405 });
      // lukt het ophalen of verwerken niet, dan een fout teruggeven: Mollie probeert het dan later opnieuw
      try {
        const id = String(new URLSearchParams(await req.text()).get("id") || "");
        if (/^tr_[A-Za-z0-9]{6,40}$/.test(id)) { const r = await mollie(env, "payments/" + id); if (r.ok) await verwerk(env, r.j); else if (r.status !== 404) return new Response("", { status: 503 }); }
      } catch (e) { return new Response("", { status: 503 }); }
      return new Response("", { status: 200 });
    }
    if (u.pathname === "/methodes" && req.method === "GET") { const v = ["USD", "GBP"].includes(u.searchParams.get("valuta")) ? u.searchParams.get("valuta") : "EUR"; const r = await mollie(env, `methods?amount[currency]=${v}&amount[value]=49.00`).catch(() => null); return json({ ok: !!(r && r.ok), valuta: v, methodes: ((r && r.j && r.j._embedded && r.j._embedded.methods) || []).map((m) => String(m.id)) }); }
    if (u.pathname === "/incasso/stand" && req.method === "GET") { const e = await eerstKan(env).catch(() => null); return json({ ok: !!e, incasso: e ? (e.kan ? "aan" : "uit") : "onbekend", eerste_betaling: e ? e.ids : [] }); }
    if (u.pathname === "/incasso/ronde" && req.method === "POST") { try { return json({ ok: true, ...(await ronde(env)) }); } catch (e) { return json({ ok: false }, 500); } }
    // bedankpagina na bestellen: met de eenmalige referentie uit het bestelformulier (taak begint met "Ref <32 hex>.") de betaallink opzoeken, alleen de laatste 2 uur
    const z = u.pathname.match(/^\/zoek\/([0-9a-f]{32})$/);
    if (z && req.method === "GET") { let r = null; try { r = await env.DB.prepare(`SELECT b.sleutel, b.ordernr, b.incl, b.status FROM aanvraag a JOIN bestelling b ON b.aanvraag_id = a.id WHERE a.taak LIKE ?1 AND a.tijd >= ?2 ORDER BY a.id DESC LIMIT 1`).bind("Ref " + z[1] + ".%", new Date(Date.now() - 2 * 36e5).toISOString()).first(); } catch (e) {} return json(r ? { ok: true, klaar: true, sleutel: r.sleutel, ordernr: r.ordernr, bedrag: bedrag(r.incl), status: r.status === "betaald" ? "betaald" : "open" } : { ok: true, klaar: false }); }
    const m = u.pathname.match(/^\/(betaal|status)\/([0-9a-f]{32})$/);
    if (!m || req.method !== "GET") return json({ ok: false, fout: "onbekend" }, 404);
    const sleutel = m[2], test = env.MOLLIE_KEY.startsWith("test_");
    let b = null; try { b = await env.DB.prepare(`SELECT ordernr, incl, btw, status, test, mollie_id, pogingen, email, bedrijf, naam, soort, periode_tot, mollie_klant, incasso_status, valuta, taal, product FROM bestelling WHERE sleutel = ?1`).bind(sleutel).first(); } catch (e) {}
    if (m[1] === "status") {
      if (!b) return json({ ok: false, fout: "onbekend" }, 404);
      // nog open: de laatste betaling kort navragen, voor als de klant sneller terug is dan de melding van Mollie
      if (b.status !== "betaald" && b.mollie_id) { try { const r = await mollie(env, "payments/" + b.mollie_id); if (r.ok && (await verwerk(env, r.j)) === "betaald") b.status = "betaald"; } catch (e) {} }
      return json({ ok: true, ordernr: b.ordernr, bedrag: bedrag(b.incl), valuta: munt(b), taal: b.taal === "en" ? "en" : "nl", product: b.product || "website", btw: !!b.btw, status: b.status === "betaald" ? "betaald" : "open", ...(b.status !== "betaald" && ["bezig", "gestart"].includes(b.incasso_status) ? { incasso: true } : {}) });
    }
    if (!b) return naar(`${SITE}/betaald/?s=onbekend`);
    const en = b.taal === "en", terug = en ? `${SITE}/en/paid/?o=${sleutel}` : `${SITE}/betaald/?o=${sleutel}`;
    if (b.status === "betaald") return naar(terug);
    // met een testsleutel van Mollie kunnen alleen onze eigen testbestellingen betalen
    if (test && !b.test) return naar(terug + "&s=later");
    if ((b.pogingen || 0) >= 30) return naar(terug + "&s=later");
    // loopt de automatische incasso al, dan niet ook nog zelf laten betalen
    if (["bezig", "gestart"].includes(b.incasso_status)) return naar(terug + "&s=incasso");
    const basis = { amount: { currency: munt(b), value: bedrag(b.incl) }, description: `ToolMatch ${b.ordernr}`, redirectUrl: terug, webhookUrl: `${ZELF}/mollie/webhook`, locale: en ? (munt(b) === "GBP" ? "en_GB" : "en_US") : "nl_NL", metadata: { sleutel, ordernr: b.ordernr } };
    let r = null;
    // abonnement: de eerste betaling legt de machtiging vast, als Mollie dat nu met iDEAL toelaat. Anders een gewone betaling, zodat iDEAL altijd te kiezen blijft.
    if ((b.periode_tot || b.soort === "verlenging") && munt(b) === "EUR") {
      try {
        const e = await eerstKan(env);
        if (e && e.kan) {
          let klant = /^cst_[A-Za-z0-9]+$/.test(String(b.mollie_klant || "")) ? b.mollie_klant : "";
          if (!klant) { const k = await mollie(env, "customers", { name: String(b.bedrijf || b.naam || "Klant").slice(0, 100), email: b.email, metadata: { sleutel } }); if (k.ok && /^cst_[A-Za-z0-9]+$/.test(String(k.j.id || ""))) { klant = k.j.id; await env.DB.prepare(`UPDATE bestelling SET mollie_klant = ?2 WHERE sleutel = ?1`).bind(sleutel, klant).run(); } }
          if (klant) { r = await mollie(env, "payments", { ...basis, description: `ToolMatch ${b.ordernr}, vervolg via automatische incasso`, customerId: klant, sequenceType: "first" }); if (!r.ok) r = null; }
        }
      } catch (e) { r = null; }
    }
    if (!r) r = await mollie(env, "payments", basis);
    const link = r.ok && r.j && r.j._links && r.j._links.checkout && r.j._links.checkout.href;
    if (!link || !/^https:\/\/[a-z0-9.-]*mollie\.com\//.test(link)) return naar(terug + "&s=fout");
    await env.DB.prepare(`UPDATE bestelling SET mollie_id = ?2, mollie_status = ?3, pogingen = COALESCE(pogingen, 0) + 1 WHERE sleutel = ?1 AND status <> 'betaald'`).bind(sleutel, r.j.id, String(r.j.status || "open").slice(0, 20)).run();
    return naar(link);
}
