// Klantsite van ToolMatch: zet de aanpassingen uit "Mijn site" in de pagina. Gemaakt door scripts/klantsite/maak_bewerkbaar.py.
// Bindingen in het Pages-project: MIJN = service tm-mijnsite. Lukt het ophalen niet, dan volgt de laatst bekende stand en anders de gewone pagina.
const SLUG = "__SLUG__";
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

async function stand(env, ctx, oorsprong) {
  const sleutel = new Request(oorsprong + "/_tm/stand/" + SLUG);
  try {
    const r = await env.MIJN.fetch("https://mijn.intern/live/" + SLUG);
    if (!r.ok) throw 0;
    const t = await r.text();
    ctx.waitUntil(caches.default.put(sleutel, new Response(t, { headers: { "Cache-Control": "max-age=604800" } })).catch(() => {}));
    return JSON.parse(t).velden || {};
  } catch (e) {
    try { const c = await caches.default.match(sleutel); return c ? (await c.json()).velden || {} : {}; } catch (e2) { return {}; }
  }
}

export function pasToe(res, velden) {
  const van = new Map(Object.values(velden).map((v) => [v.v, v.t]));
  const diep = (x) => typeof x === "string" ? (van.has(x) ? van.get(x) : x) : Array.isArray(x) ? x.map(diep) : x && typeof x === "object" ? Object.fromEntries(Object.entries(x).map(([k, w]) => [k, diep(w)])) : x;
  const fotos = Object.values(velden).filter((v) => v.s === "achtergrond");
  let ld = "", css = "";
  return new HTMLRewriter()
    .on("[data-tm]", { element(el) {
      const v = velden[el.getAttribute("data-tm")]; if (!v) return;
      if (v.s === "foto") { el.setAttribute("src", v.t); el.removeAttribute("srcset"); el.removeAttribute("sizes"); return; }
      if (v.t === "") { el.remove(); return; }
      el.setInnerContent(esc(v.t).replace(/\n/g, "<br>"), { html: true });
      if (v.r === "tel") el.setAttribute("href", "tel:" + v.t.replace(/[^+\d]/g, ""));
      if (v.r === "mail") el.setAttribute("href", "mailto:" + v.t);
    } })
    .on("[data-tm-bg]", { element(el) {
      const v = velden[el.getAttribute("data-tm-bg")]; if (!v) return;
      el.setAttribute("style", (el.getAttribute("style") || "").split(v.v).join(v.t));
    } })
    .on("style", { text(t) {
      if (!fotos.length) return;
      css += t.text;
      if (!t.lastInTextNode) { t.remove(); return; }
      let uit = css; css = ""; for (const v of fotos) uit = uit.split(v.v).join(v.t);
      t.replace(uit, { html: true });
    } })
    .on('script[type="application/ld+json"]', { text(t) {
      ld += t.text;
      if (!t.lastInTextNode) { t.remove(); return; }
      let uit = ld; ld = "";
      try { uit = JSON.stringify(diep(JSON.parse(uit))).replace(/</g, "\\u003c"); } catch (e) {}
      t.replace(uit, { html: true });
    } })
    .transform(res);
}

export default {
  async fetch(req, env, ctx) {
    const u = new URL(req.url);
    if (u.pathname.startsWith("/_tm/foto/")) return env.MIJN.fetch("https://mijn.intern/foto/" + SLUG + "/" + u.pathname.slice(10));
    const h = new Headers(req.headers); h.delete("If-None-Match"); h.delete("If-Modified-Since");
    const kaal = new Request(req, { headers: h });
    const res = await env.ASSETS.fetch(kaal);
    const bron = u.searchParams.has("_tm") || u.pathname === "/_tm.json";
    if (bron) { const r = new Response(res.body, res); r.headers.set("Access-Control-Allow-Origin", "*"); r.headers.set("X-Robots-Tag", "noindex"); r.headers.set("Cache-Control", "no-store"); return r; }
    if (req.method !== "GET" || !/text\/html/.test(res.headers.get("Content-Type") || "")) return res;
    const velden = await stand(env, ctx, u.origin);
    if (!Object.keys(velden).length) return res;
    const r = new Response(res.body, res); r.headers.delete("ETag"); r.headers.delete("Last-Modified"); r.headers.set("Cache-Control", "no-cache");
    return pasToe(r, velden);
  }
};
