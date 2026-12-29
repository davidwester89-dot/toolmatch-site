/* Funnelmeting ToolMatch (10-12-2026).
   Per bezoek (tabblad) een willekeurige sessiecode in sessionStorage; geen cookies, geen IP, geen naam.
   Komt iemand binnen via een voorbeeldpagina die we voor zijn bedrijf maakten (/voorbeeld/<slug>/),
   dan hoort de slug bij de stappen in dit tabblad. Eigen bezoeken: open eenmalig ?eigen=1 (uit: ?eigen=0). */
(function () {
  if (window.__ktm) return; window.__ktm = 1;
  var KT = "https://meten.aitoolmatch.nl/stap";
  var q = new URLSearchParams(location.search), ss = window.sessionStorage, ls = window.localStorage;
  var get = function (st, k) { try { return st.getItem(k); } catch (e) { return null; } };
  var put = function (st, k, v) { try { if (v === null) st.removeItem(k); else st.setItem(k, v); } catch (e) {} };
  if (q.get("eigen") === "1") { put(ls, "kt_eigen", "1"); put(ls, "atmtest", "1"); }
  if (q.get("eigen") === "0") { put(ls, "kt_eigen", null); put(ls, "atmtest", null); }
  var utm = (q.get("utm_source") || "").toLowerCase().replace(/[^a-z0-9.-]/g, "").slice(0, 30);
  var eigen = get(ls, "kt_eigen") === "1" || get(ls, "atmtest") === "1" || utm === "intern";
  var sid = get(ss, "kt_sid");
  if (!sid) { sid = ""; for (var i = 0; i < 12; i++) sid += "0123456789abcdef"[Math.floor(Math.random() * 16)]; put(ss, "kt_sid", sid); }
  var bron = utm ? "utm-" + utm : null;
  if (!bron) { try { var h = document.referrer ? new URL(document.referrer).hostname.replace(/^www\./, "") : ""; if (h && h !== location.hostname.replace(/^www\./, "")) bron = h.slice(0, 40); else if (!h && !get(ss, "kt_fbron")) bron = "direct"; } catch (e) {} }
  if (bron) put(ss, "kt_fbron", bron); else bron = get(ss, "kt_fbron") || "intern";
  var m = location.pathname.match(/^\/voorbeeld\/([a-z0-9-]{2,80})\//);
  if (m) put(ss, "kt_lead", m[1]);
  var lead = get(ss, "kt_lead");
  var gv = q.get("d") || q.get("bekijk");
  if (gv && /^[a-z0-9]{8,64}$/i.test(gv)) { gv = "gv-" + gv.slice(0, 32); if (!lead) { lead = gv; put(ss, "kt_lead", lead); } } else gv = null;
  // Klik op een betaalde advertentie: campagne, groep en zoekwoord uit het adres, één keer per bezoek vastgelegd.
  // De sessiecode koppelt dit aan voorbeeld, aanvraag en bestelling in hetzelfde tabblad. De klikcode van Google (gclid) slaan we niet op.
  var adv = "";
  if (/^(cpc|ppc|paid)$/i.test(q.get("utm_medium") || "")) {
    var net = function (k, n) { return (q.get(k) || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, n) || "-"; };
    adv = [net("utm_campaign", 30), net("utm_content", 25), net("utm_term", 50), net("mt", 3)].join("/");
    if (get(ss, "kt_adv") === adv) adv = ""; else put(ss, "kt_adv", adv);
  }
  var w = innerWidth || 1200, dev = w < 768 ? "mobiel" : (matchMedia("(pointer: coarse)").matches && w < 1280 ? "tablet" : "desktop");
  var maxSc = 0, sec = 0, t0 = document.visibilityState === "visible" ? Date.now() : 0, gelezen = false;
  var tijd = function () { return Math.round(sec + (t0 ? (Date.now() - t0) / 1000 : 0)); };
  var stuur = function (st, x, metLees) {
    try {
      var b = { s: "atm", i: sid, lead: lead || "", st: st, p: location.pathname, b: bron, d: dev, x: x || (st === "bekeken" ? gv : "") || "" };
      if (metLees) { b.sc = maxSc; b.sec = tijd(); }
      if (eigen) b.e = 1;
      if (navigator.webdriver) b.w = 1;
      fetch(KT, { method: "POST", keepalive: true, credentials: "omit", mode: "no-cors", headers: { "Content-Type": "text/plain" }, body: JSON.stringify(b) }).catch(function () {});
    } catch (e) {}
  };
  window.ktStap = stuur;
  var meetScroll = function () {
    var d = document.documentElement, hgt = Math.max(d.scrollHeight - innerHeight, 1);
    var p = Math.min(100, Math.round((scrollY || d.scrollTop) / hgt * 100));
    if (d.scrollHeight <= innerHeight * 1.05) p = 100;
    if (p > maxSc) maxSc = p;
    if (!gelezen && (maxSc >= 50 || tijd() >= 30)) { gelezen = true; stuur("gelezen", "", true); }
  };
  addEventListener("scroll", meetScroll, { passive: true });
  setInterval(function () { if (t0) meetScroll(); }, 5000);
  var weg = false;
  var verlaat = function () { if (weg) return; weg = true; meetScroll(); stuur("leest", "", true); };
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") { if (t0) { sec += (Date.now() - t0) / 1000; t0 = 0; } verlaat(); }
    else { t0 = Date.now(); weg = false; }
  });
  addEventListener("pagehide", verlaat);
  window.ktStap = function (st, x) { stuur(String(st || "").slice(0, 50), String(x || "").slice(0, 60), true); };
  stuur("bekeken");
  if (adv) stuur("advertentie", adv);
  setTimeout(meetScroll, 1500);
  document.addEventListener("click", function (e) {
    var el = e.target.closest && e.target.closest("a,button");
    if (!el) return;
    if (el.closest("#assistent")) {
      if (el.classList.contains("as-go")) return stuur("assistent-probeer", "", true);
      if (el.dataset.m) return stuur("assistent-tab", el.dataset.m);
    }
    var href = el.getAttribute("href") || "";
    if (!href || href.charAt(0) === "#") return;
    var st = "klik", x = "";
    if (/^tel:/i.test(href)) st = "bel";
    else if (/^mailto:/i.test(href)) st = "mail";
    else if (/wa\.me|whatsapp/i.test(href)) st = "whatsapp";
    else {
      try {
        var u = new URL(href, location.href);
        x = (u.hostname.replace(/^www\./, "") === "toolmatch.nl" ? "" : u.hostname) + u.pathname;
        if (/^\/demo\//.test(u.pathname)) st = "naar-demo";
        else if (/^\/website-maken\//.test(u.pathname)) st = "naar-websitemaker";
        else if (/^\/(contact|en\/contact)\//.test(u.pathname)) st = "naar-contact";
        else if (/^\/gratis-ai-tool-proberen\//.test(u.pathname)) st = "naar-ai-demo";
        else if (/^\/betalen\//.test(u.pathname)) st = "naar-betalen";
      } catch (er) {}
    }
    stuur(st, x.slice(0, 120), true);
  }, true);
  // Alle bestaande klikteller-labels (websitemaker-*, wagen-*, aanvraag-*, bestelling-betaald, ...) ook als stap
  var hang = function () {
    var org = window.ktKlik;
    if (typeof org !== "function" || org.__ktm) return;
    var nieuw = function (label, doel, pos) { org(label, doel, pos); stuur(String(label || "").slice(0, 50), String(pos || "").slice(0, 60)); };
    nieuw.__ktm = 1; window.ktKlik = nieuw;
    // klikken van vóór dit script (een voorbeeld dat vanzelf start, de bestelpagina) alsnog als stap
    var w8 = window.ktWacht || []; window.ktWacht = 0;
    w8.forEach(function (k) { stuur(String(k[0] || "").slice(0, 50), String(k[1] || "").slice(0, 60)); });
  };
  hang(); setTimeout(hang, 0); addEventListener("DOMContentLoaded", hang);
  // Voorbeeldpagina's tonen foto's van de site van de klant zelf. Haalt die een foto weg, dan geen kapot plaatje:
  // logo wordt de naam, een projecttegel verdwijnt, een andere foto verdwijnt.
  if (m) {
    var kapot = function (img) {
      if (img.__weg) return; img.__weg = 1;
      if (img.classList.contains("eigenlogo")) {
        var t = document.createElement("span"); t.className = "name"; t.textContent = img.alt; img.replaceWith(t); return;
      }
      var tegel = img.closest(".proj");
      if (tegel && tegel.parentNode.querySelectorAll(".proj").length > 1) tegel.remove(); else (img.closest(".heroimg") || img).remove();
    };
    addEventListener("error", function (e) { if (e.target && e.target.tagName === "IMG") kapot(e.target); }, true);
    [].forEach.call(document.images, function (i) { if (i.getAttribute("src") && i.complete && !i.naturalWidth && !/\.svg/i.test(i.src)) kapot(i); });
  }
})();
