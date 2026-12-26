// ToolMatch contentkalender (26-12-2026): mailt de gratis Excel-kalender na het achterlaten van een e-mailadres.
// Draait op kalender.toolmatch.nl. POST / = aanvragen, GET /d/<code> = downloaden (30 dagen geldig).
// Bindingen: DB = D1 klikteller (tabel kalender), MAIL = service mailsync (route assistent.intern/mail, afzender info@toolmatch.nl),
// RL = ratelimit 5 per 60 s, namespace_id 2602. Alle drie meesturen bij opnieuw uitrollen.
const ORIGINS = { "https://toolmatch.nl": 1, "https://www.toolmatch.nl": 1 };
const HIER = "https://kalender.toolmatch.nl", SITE = "https://toolmatch.nl";
const BRON = SITE + "/media/kalender-bestand-7f3kq9/";
const BESTAND = { nl: "contentkalender-2027.xlsx", en: "content-calendar-template-2027.xlsx" };
const PER_IP_DAG = 8, PER_ADRES_DAG = 3, TOTAAL_DAG = 200, DAGEN = 30;
const XLSX = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet";

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const eigen = (e) => /@(toolmatch|aitoolmatch|matchcheck)\.nl$/.test(e);

export function mail(en, url) {
  const t = (a, b) => (en ? b : a), U = "?utm_source=contentkalender&utm_medium=mail";
  const post = SITE + t("/social-media-posts-maken/", "/en/social-media-posts-with-ai/") + U;
  const titel = t("Je contentkalender voor 2027", "Your content calendar for 2027");
  const regels = t(
    ["Leuk dat je met de kalender aan de slag gaat. Met de knop download je het Excel-bestand. Het werkt ook in Google Sheets.", "Begin klein: kies in het tabblad Ideeën vier berichten en zet ze in de kalender. Dan heb je twee weken klaarstaan."],
    ["Great that you’re getting started with the calendar. Use the button to download the Excel file. It works in Google Sheets too.", "Start small: pick four posts from the Ideas tab and put them in the calendar. That gives you two weeks of posts."]);
  const zin = t(["Weet je niet wat je moet schrijven? Met onze ", "gratis postmaker", " maak je in een halve minuut drie berichten."], ["Not sure what to write? Our ", "free post maker", " gives you three posts in half a minute."]);
  const slot = t("De link werkt 30 dagen. Heb je een vraag, antwoord dan op deze mail.", "The link works for 30 days. If you have a question, just reply to this email.");
  const voet = t("Je krijgt deze mail omdat dit adres is ingevuld op toolmatch.nl. We zetten je niet op een mailinglijst.", "You’re getting this email because this address was entered on toolmatch.nl. We don’t add you to a mailing list.");
  const p = (h) => '<p style="margin:0 0 14px;font-size:15px;line-height:1.55;color:#1a1a1a">' + h + "</p>";
  const html = '<!doctype html><html lang="' + t("nl", "en") + '"><body style="margin:0;background:#f6f8fb;padding:24px 12px;font-family:-apple-system,Segoe UI,Inter,Arial,sans-serif"><div style="max-width:560px;margin:0 auto;background:#fff;border-radius:14px;padding:28px 26px;border:1px solid #e6eaf0">'
    + '<p style="margin:0 0 18px"><img src="' + SITE + '/brand/logo-mail-toolmatch.png" alt="ToolMatch" height="28" style="height:28px"></p><h1 style="font-size:20px;margin:0 0 16px;color:#0b1220">' + esc(titel) + "</h1>"
    + p(esc(regels[0])) + '<p style="margin:22px 0"><a href="' + esc(url) + '" style="background:#1d7a3a;color:#fff;text-decoration:none;padding:12px 20px;border-radius:10px;font-weight:600;font-size:15px;display:inline-block">' + t("Download de kalender", "Download the calendar") + "</a></p>"
    + p(esc(regels[1])) + p(esc(zin[0]) + '<a href="' + esc(post) + '" style="color:#1d7a3a">' + zin[1] + "</a>" + esc(zin[2])) + p(esc(slot))
    + '<p style="margin:26px 0 0;font-size:12.5px;line-height:1.5;color:#718096">' + esc(voet) + '<br>ToolMatch · <a href="' + SITE + t("/", "/en/") + '" style="color:#718096">toolmatch.nl</a></p></div></body></html>';
  const tekst = [titel, regels[0], t("Download de kalender: ", "Download the calendar: ") + url, regels[1], zin.join("") + "\n" + post, slot, voet, "ToolMatch, toolmatch.nl"].join("\n\n");
  return { onderwerp: titel, tekst, html };
}

async function hash(s) { const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)); return [...new Uint8Array(d)].slice(0, 12).map((b) => b.toString(16).padStart(2, "0")).join(""); }
async function tel(key, ttl) {
  const c = caches.default, req = new Request(HIER + "/_teller/" + key), r = await c.match(req), n = r ? parseInt(await r.text(), 10) || 0 : 0;
  await c.put(req, new Response(String(n + 1), { headers: { "Cache-Control": "max-age=" + ttl } })); return n + 1;
}

async function download(env, ctx, code) {
  const tekst = (s, st) => new Response(s, { status: st, headers: { "Content-Type": "text/plain; charset=utf-8", "X-Robots-Tag": "noindex", "Cache-Control": "no-store" } });
  const r = await env.DB.prepare("SELECT id, taal FROM kalender WHERE code = ?1 AND tijd > ?2").bind(code, new Date(Date.now() - DAGEN * 864e5).toISOString()).first();
  if (!r) return tekst("Deze link is verlopen. Vraag de kalender opnieuw aan op toolmatch.nl/contentkalender/\n\nThis link has expired. Request the calendar again at toolmatch.nl/en/content-calendar-template/", 404);
  const naam = BESTAND[r.taal] || BESTAND.nl, f = await fetch(BRON + naam);
  if (!f.ok) return tekst("Het downloaden lukt nu even niet. Probeer het later nog eens.\n\nThe download isn’t working right now. Please try again later.", 502);
  ctx.waitUntil(env.DB.prepare("UPDATE kalender SET gedownload = COALESCE(gedownload, 0) + 1 WHERE id = ?1").bind(r.id).run().catch(() => {}));
  return new Response(f.body, { headers: { "Content-Type": XLSX, "Content-Disposition": 'attachment; filename="' + naam + '"', "X-Robots-Tag": "noindex", "Cache-Control": "no-store" } });
}

export default {
  async fetch(req, env, ctx) {
    const u = new URL(req.url), d = u.pathname.match(/^\/d\/([a-f0-9]{32})$/);
    if (d && (req.method === "GET" || req.method === "HEAD")) return download(env, ctx, d[1]);
    const o = req.headers.get("Origin") || "";
    if (!ORIGINS[o]) return req.method === "GET" ? Response.redirect(SITE + "/contentkalender/", 302) : new Response(null, { status: 403 });
    const cors = { "Access-Control-Allow-Origin": o, "Access-Control-Allow-Methods": "POST", "Access-Control-Allow-Headers": "Content-Type", "Vary": "Origin" };
    const json = (b, st) => new Response(JSON.stringify(b), { status: st || 200, headers: { ...cors, "Content-Type": "application/json", "Cache-Control": "no-store" } });
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
    if (req.method !== "POST") return json({ ok: false }, 405);
    const raw = await req.text(); if (raw.length > 1000) return json({ ok: false, fout: "email" }, 413);
    let b; try { b = JSON.parse(raw) || {}; } catch (e) { return json({ ok: false, fout: "email" }, 400); }
    if (b.website) return json({ ok: true }); // honeypot
    const email = String(b.email || "").trim().toLowerCase(), en = b.taal === "en", mag = b.mag === true;
    if (email.length > 150 || !/^[^\s@<>,;"]+@[^\s@<>,;"]+\.[a-z]{2,}$/.test(email)) return json({ ok: false, fout: "email" }, 422);
    const ip = req.headers.get("CF-Connecting-IP") || "x", nu = new Date(), dag = new Date(nu - 864e5).toISOString();
    if (env.RL && !(await env.RL.limit({ key: ip })).success) return json({ ok: false, fout: "limiet" }, 429);
    if (await tel(nu.toISOString().slice(0, 10) + "/" + await hash(ip + "|tm-kalender-2026"), 86400) > PER_IP_DAG) return json({ ok: false, fout: "limiet" }, 429);
    try {
      const n = await env.DB.prepare("SELECT COUNT(*) AS alle, SUM(email = ?2) AS zelf FROM kalender WHERE tijd > ?1").bind(dag, email).first();
      if ((n.zelf || 0) >= PER_ADRES_DAG) return json({ ok: false, fout: "limiet" }, 429);
      if (n.alle >= TOTAAL_DAG) return json({ ok: false, fout: "druk" }, 503);
      const code = [...crypto.getRandomValues(new Uint8Array(16))].map((x) => x.toString(16).padStart(2, "0")).join("");
      await env.DB.prepare("INSERT INTO kalender (tijd, email, taal, mag, code, gedownload) VALUES (?1, ?2, ?3, ?4, ?5, 0)").bind(nu.toISOString(), email, en ? "en" : "nl", mag ? 1 : 0, code).run();
      const m = mail(en, HIER + "/d/" + code);
      const r = await env.MAIL.fetch("https://assistent.intern/mail", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ aan: email, vanNaam: "ToolMatch", ...m }) });
      const uit = await r.json().catch(() => ({}));
      if (!uit.ok) {
        await env.DB.prepare("UPDATE kalender SET fout = ?2 WHERE code = ?1").bind(code, String(uit.fout || r.status).slice(0, 200)).run();
        return json({ ok: false, fout: "mail" }, 502);
      }
      ctx.waitUntil((async () => {
        // Alleen wie het vinkje zet, komt als aanvraag binnen. De rest wissen we na 30 dagen.
        if (mag && !eigen(email)) await env.DB.prepare("INSERT INTO aanvraag (tijd, site, naam, bedrijf, email, pakket, taak, land) VALUES (?1, 'atm', ?2, ?3, ?2, 'Contentkalender', ?4, ?5)")
          .bind(nu.toISOString(), email, email.split("@")[1], (en ? "[EN] " : "") + "Kreeg de gratis contentkalender en vinkte aan: jullie mogen me mailen over hulp bij social media.", (req.cf && req.cf.country) || "").run();
        await env.DB.prepare("DELETE FROM kalender WHERE tijd < ?1").bind(new Date(nu - DAGEN * 864e5).toISOString()).run();
      })().catch(() => {}));
      return json({ ok: true });
    } catch (e) { return json({ ok: false, fout: "druk" }, 503); }
  }
};
