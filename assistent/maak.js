/* AI-assistent instellen vanaf een URL (productpagina /assistent/ en /en/assistant/), v1 12-12-2026. */
(function () {
  var API = "https://assistent.aitoolmatch.nl", KT = "https://meten.aitoolmatch.nl/";
  var EN = document.documentElement.lang === "en";
  var $ = function (s) { return document.querySelector(s); };
  var ls = window.localStorage, LK = "atm_assistent";
  var test = function () { try { return ls.getItem("atmtest") === "1" || ls.getItem("kt_eigen") === "1" || /utm_source=intern/.test(location.search); } catch (e) { return false; } };
  var stap = function (s, x) { try { if (window.ktStap) window.ktStap("assistent-" + s, x || ""); } catch (e) {} };
  var post = function (pad, b) { return fetch(API + pad, { method: "POST", credentials: "omit", headers: { "Content-Type": "application/json" }, body: JSON.stringify(b) }).then(function (r) { return r.json().catch(function () { return { ok: false }; }); }); };
  var T = EN ? {
    bezig: "Reading your website…", pag: function (n) { return n + (n === 1 ? " page" : " pages") + " read"; }, klaar: "Done! Your assistant is ready.",
    url: "Enter your website address, for example yourbusiness.com.", bereik: "We couldn't reach that website. Check the address and try again.", limiet: "You've tried a few times already. Please try again tomorrow, or contact us.", fout: "Something went wrong. Please try again.",
    best: "Sending…", bestOk: "Thank you! Your order has been received. Check your inbox: you'll find the code for your website there. Your first month is free.", bestOkMaand: "Thank you! Your order has been received. Check your inbox: you'll find the code for your website and the invoice for the first month there.", bestFout: "Please fill in all fields and accept the terms."
  } : {
    bezig: "Je website wordt ingelezen…", pag: function (n) { return n + (n === 1 ? " pagina" : " pagina's") + " gelezen"; }, klaar: "Klaar! Je assistent staat klaar.",
    url: "Vul het adres van je website in, bijvoorbeeld jouwbedrijf.nl.", bereik: "We konden die website niet bereiken. Controleer het adres en probeer het nog eens.", limiet: "Je hebt het vandaag al een paar keer geprobeerd. Probeer het morgen opnieuw, of neem contact met ons op.", fout: "Er ging iets mis. Probeer het nog eens.",
    best: "Versturen…", bestOk: "Dank je! Je bestelling is binnen. Kijk in je mail: daar staat de code voor je website. Je eerste maand is gratis.", bestOkMaand: "Dank je! Je bestelling is binnen. Kijk in je mail: daar staan de code voor je website en de factuur voor de eerste maand.", bestFout: "Vul alle velden in en ga akkoord met de voorwaarden."
  };
  var form = $("#as-form"), inp = $("#as-url"), mail = $("#as-mail"), msg = $("#as-msg"), voort = $("#as-voort"), balk = $("#as-balk"), vtekst = $("#as-vtekst");
  var vb = $("#as-voorbeeld"), frame = $("#as-frame"), adres = $("#as-adres"), geenFrame = $("#as-geenframe");
  if (!form) return;
  var huidig = null; try { huidig = JSON.parse(ls.getItem(LK) || "null"); } catch (e) {}
  var q = new URLSearchParams(location.search);
  if (q.get("url")) inp.value = q.get("url");

  function zet(t, fout) { msg.textContent = t || ""; msg.hidden = !t; msg.className = "as-msg" + (fout ? " fout" : ""); }
  function laadWidget(id) {
    var oud = document.getElementById("atm-assistent"); if (oud) oud.remove();
    var oudS = document.querySelector("script[data-atm-w]"); if (oudS) oudS.remove();
    window.__atmAssistent = 0;
    try { for (var k in sessionStorage) if (k.indexOf("atma_") === 0) sessionStorage.removeItem(k); } catch (e) {}
    var s = document.createElement("script"); s.src = "/assistent/w.js?v=1"; s.async = true; s.setAttribute("data-id", id); s.setAttribute("data-open", "1"); s.setAttribute("data-voorbeeld", "1"); s.setAttribute("data-atm-w", "1");
    document.body.appendChild(s);
  }
  function toon(r) {
    vb.hidden = false;
    adres.textContent = r.host || "";
    if (r.inlijst) { frame.src = r.url; frame.hidden = false; geenFrame.hidden = true; }
    else { frame.hidden = true; geenFrame.hidden = false; }
    laadWidget(r.id);
    document.querySelectorAll("[data-as-naam]").forEach(function (el) { el.textContent = r.naam || r.host; });
    var bf = $("#as-bestel"); if (bf) bf.hidden = false;
    // de website is nu bekend: niet nog een keer laten invullen bij het bestellen
    var sv = document.querySelector("#as-bestel-form input[name=site]"); if (sv) { sv.value = r.url || ""; sv.required = false; sv.hidden = true; }
    vb.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  // Eerste ronde: daarna staat de preview er al. De rest leest door terwijl de bezoeker vragen stelt.
  function lees(r, ronde, eersteKlaar) {
    return post("/lees", { id: r.id, sleutel: r.sleutel }).then(function (x) {
      if (!x || !x.ok) throw new Error("lees");
      var n = x.paginas || 1, tot = Math.max(n + (x.wacht || 0), n);
      balk.style.width = Math.min(96, Math.round(n / Math.min(tot, 50) * 100)) + "%";
      vtekst.textContent = T.pag(n);
      var vs = $("#as-vstand"); if (vs) vs.textContent = x.klaar ? T.pag(n) : T.pag(n) + " · " + (EN ? "still reading…" : "nog bezig…");
      if (ronde === 0 && eersteKlaar) eersteKlaar();
      if (x.klaar || ronde > 14) { if (vs) vs.textContent = T.pag(n); return x; }
      return lees(r, ronde + 1, null);
    });
  }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var u = inp.value.trim();
    if (!/\.[a-z]{2,}/i.test(u)) { zet(T.url, true); inp.focus(); return; }
    zet("");
    var knop = form.querySelector("button[type=submit]"); knop.disabled = true;
    voort.hidden = false; balk.style.width = "6%"; vtekst.textContent = T.bezig;
    stap("url", u.replace(/^https?:\/\//, "").split("/")[0].slice(0, 50));
    post("/maak", { url: u, email: mail ? mail.value.trim() : "", taal: EN ? "en" : "nl", bron: (function () { try { return sessionStorage.getItem("kt_fbron") || ""; } catch (e) { return ""; } })(), test: test() ? 1 : 0 }).then(function (r) {
      if (!r || !r.ok) { var f = r && r.fout; zet(f === "limiet" || f === "druk" ? T.limiet : f === "url" ? T.url : f === "bereik" ? T.bereik : T.fout, true); voort.hidden = true; knop.disabled = false; stap("mislukt", f || "fout"); return; }
      huidig = { id: r.id, sleutel: r.sleutel, host: r.host, naam: r.naam, url: r.url, inlijst: r.inlijst };
      try { ls.setItem(LK, JSON.stringify(huidig)); } catch (e) {}
      return lees(r, 0, function () {
        balk.style.width = "100%"; vtekst.textContent = T.klaar; knop.disabled = false;
        stap("klaar", r.host);
        if (window.gtag) try { gtag("event", "assistent_klaar", { taal: EN ? "en" : "nl" }); } catch (e) {}
        toon(huidig);
      }).then(function () { return post("/klaar", { id: r.id, sleutel: r.sleutel }); }).catch(function () {});
    }).catch(function () { zet(T.fout, true); voort.hidden = true; knop.disabled = false; stap("mislukt", "netwerk"); });
  });
  // Komt van het blok "Probeer de assistent" op een andere pagina (?url=...&start=1): meteen beginnen
  if (q.get("url") && q.get("start") === "1") { stap("blok", (q.get("utm_source") || "").slice(0, 40)); setTimeout(function () { var p = document.getElementById("probeer"); if (p && p.scrollIntoView) p.scrollIntoView({ block: "start" }); if (form.requestSubmit) form.requestSubmit(); else form.dispatchEvent(new Event("submit", { cancelable: true })); }, 250); }
  // Eerder gemaakt in deze browser: meteen weer tonen
  if (huidig && huidig.id && !q.get("url")) { inp.value = huidig.host || ""; var w = $("#as-weer"); if (w) { w.hidden = false; w.querySelector("button").onclick = function () { toon(huidig); w.hidden = true; }; } }

  // Bestellen
  var bf = $("#as-bestel-form"), bmsg = $("#as-bmsg");
  if (bf) {
    var prijs = { basis: [49, 490], plus: [89, 890], pro: [129, 1290] }, prijsGbp = { basis: [39, 390], plus: [69, 690], pro: [99, 990] }, GB = ["GB", "GG", "JE", "IM"];
    var EU = "AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE".split(" ");
    var LANDEN = "AD AE AF AG AI AL AM AO AR AT AU AW AZ BA BB BD BE BF BG BH BI BJ BM BN BO BR BS BT BW BY BZ CA CD CF CG CH CI CL CM CN CO CR CU CV CW CY CZ DE DJ DK DM DO DZ EC EE EG ER ES ET FI FJ FO FR GA GB GD GE GG GH GI GL GM GN GP GQ GR GT GU GW GY HK HN HR HT HU ID IE IL IM IN IQ IR IS IT JE JM JO JP KE KG KH KM KN KR KW KY KZ LA LB LC LI LK LR LS LT LU LV LY MA MC MD ME MG MK ML MM MN MO MQ MR MT MU MV MW MX MY MZ NA NC NE NG NI NL NO NP NZ OM PA PE PF PG PH PK PL PR PS PT PY QA RE RO RS RU RW SA SB SC SD SE SG SI SK SL SM SN SO SR SS ST SV SX SY SZ TC TD TG TH TJ TL TM TN TO TR TT TW TZ UA UG US UY UZ VC VE VG VI VN VU WS XK YE ZA ZM ZW".split(" ");
    var landSel = bf.querySelector("select[name=land]"), btwVeld = bf.querySelector("[data-btw]"), siteVeld = bf.querySelector("input[name=site]");
    if (landSel) {
      var namen = null; try { namen = new Intl.DisplayNames([EN ? "en" : "nl"], { type: "region" }); } catch (e) {}
      var lijst = LANDEN.map(function (c) { return [c, namen ? namen.of(c) : c]; }).sort(function (x, y) { return x[1].localeCompare(y[1], EN ? "en" : "nl"); });
      var gok = "NL"; if (EN) { gok = "US"; try { var rg = (navigator.language || "").split("-")[1]; if (rg && LANDEN.indexOf(rg.toUpperCase()) >= 0) gok = rg.toUpperCase(); } catch (e) {} }
      landSel.innerHTML = lijst.map(function (x) { return '<option value="' + x[0] + '"' + (x[0] === gok ? " selected" : "") + ">" + x[1] + "</option>"; }).join("");
    }
    // site alleen vragen als er in deze browser nog geen assistent is gemaakt
    if (siteVeld) { if (huidig && huidig.id) { siteVeld.hidden = true; siteVeld.required = false; siteVeld.value = huidig.url || ""; } else { siteVeld.hidden = false; siteVeld.required = true; if (q.get("url")) siteVeld.value = q.get("url"); } }
    var som = function () {
      var p = (bf.querySelector("input[name=pakket]:checked") || {}).value || "plus", per = (bf.querySelector("input[name=periode]:checked") || {}).value || "jaar";
      var land = landSel ? landSel.value : "NL", eu = EU.indexOf(land) >= 0;
      if (btwVeld) btwVeld.hidden = !eu || land === "NL";
      var gb = GB.indexOf(land) >= 0, x = (gb ? prijsGbp : prijs)[p], el = $("#as-som");
      var btw = EN ? (land === "NL" || eu ? " excl. VAT" : "") : " excl. btw", m = gb ? "£" : EN && eu ? "€" : "$";
      if (el) el.textContent = EN ? (per === "jaar" ? "First month free, then " + m + x[1].toLocaleString("en-US") + " per year" + btw + "." : m + x[0] + " per month" + btw + ", cancel monthly.") + (eu ? " EU customers pay in euros." : gb ? " UK customers pay in pounds, no VAT charged." : " No VAT for businesses outside the EU.") : (per === "jaar" ? "Eerste maand gratis, daarna € " + x[1] + " per jaar" + btw + "." : "€ " + x[0] + " per maand" + btw + ", maandelijks opzegbaar.");
    };
    bf.addEventListener("change", som); som();
    document.querySelectorAll("[data-kies]").forEach(function (a) { a.addEventListener("click", function () { var r = bf.querySelector("input[name=pakket][value=" + a.getAttribute("data-kies") + "]"); if (r) { r.checked = true; som(); } stap("pakket", a.getAttribute("data-kies")); }); });
    bf.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!bf.checkValidity()) { bmsg.textContent = T.bestFout; bmsg.className = "as-msg fout"; return; }
      var d = Object.fromEntries(new FormData(bf));
      var pk = { basis: "Basis", plus: "Plus", pro: "Premium" }[d.pakket] || "Plus", jaar = d.periode !== "maand", land = d.land || "NL";
      var btwnr = EU.indexOf(land) >= 0 && land !== "NL" ? String(d.btwnr || "").trim() : "", gbp = GB.indexOf(land) >= 0, usd = EN && EU.indexOf(land) < 0 && !gbp;
      bmsg.textContent = T.best; bmsg.className = "as-msg";
      var knop = bf.querySelector("button[type=submit]"); knop.disabled = true;
      // nog geen assistent in deze browser: eerst maken van het opgegeven adres (inlezen gaat daarna vanzelf door)
      var vers = !(huidig && huidig.id);
      var eerst = !vers ? Promise.resolve(huidig) : post("/maak", { url: String(d.site || "").trim(), email: d.email, taal: EN ? "en" : "nl", bron: "bestel", test: test() ? 1 : 0 }).then(function (r) {
        if (!r || !r.ok) { var f = r && r.fout; throw new Error(f === "url" || f === "bereik" ? "site" : "maak"); }
        huidig = { id: r.id, sleutel: r.sleutel, host: r.host, naam: r.naam, url: r.url, inlijst: r.inlijst };
        try { ls.setItem(LK, JSON.stringify(huidig)); } catch (e) {}
        return huidig;
      });
      eerst.then(function (h) {
        var site = h.url || d.site || "";
        var data = { naam: d.naam, bedrijf: d.bedrijf, email: d.email, telefoon: d.telefoon || "", branche: "assistent", pakket: "AI-assistent " + pk + (jaar ? " (jaar, 1e maand gratis)" : " (maand)") + (usd ? " USD" : gbp ? " GBP" : ""),
          taak: (EN ? "[EN] " : "") + "Bestelling AI-assistent " + pk + ", " + (jaar ? "jaarabonnement met proefmaand" : "maandabonnement") + ". Website: " + site + " | Assistent-id: " + h.id + (d.via ? " | Aangebracht door: " + String(d.via).slice(0, 80) : "") + ". Factuur en betaling gaan automatisch.",
          software: "Valuta: " + (usd ? "USD $" : gbp ? "GBP £" : "EUR € ") + (gbp ? prijsGbp : prijs)[d.pakket || "plus"][jaar ? 1 : 0] + (jaar ? "/jaar" : "/maand") + " | Land: " + land + (btwnr ? " | Btw-nummer: " + btwnr : "") + " | Factuuradres: " + [d.straat, d.postcode, d.plaats].map(function (x) { return String(x || "").trim(); }).join(" | ") };
        var p1 = fetch(KT + "aanvraag", { method: "POST", credentials: "omit", headers: { "Content-Type": "text/plain" }, body: JSON.stringify(data) }).catch(function () { return { ok: false }; });
        var p2 = post("/bestel", { id: h.id, sleutel: h.sleutel, pakket: d.pakket, periode: jaar ? "jaar" : "maand", email: d.email, bedrijf: d.bedrijf, naam: d.naam, straat: d.straat, postcode: d.postcode, plaats: d.plaats, land: land, btwnr: btwnr, taal: EN ? "en" : "nl", test: test() ? 1 : 0 });
        return Promise.all([p1, p2]).then(function (rs) {
          if (!rs[1] || !rs[1].ok) throw new Error("bestel");
          bf.innerHTML = '<p class="as-ok">' + (jaar ? T.bestOk : T.bestOkMaand) + "</p>";
          stap("besteld", d.pakket + "-" + (jaar ? "jaar" : "maand") + "-" + land);
          if (window.gtag) try { gtag("event", "generate_lead", { pakket: "assistent-" + d.pakket, periode: jaar ? "jaar" : "maand", taal: EN ? "en" : "nl", land: land }); } catch (e) {}
          // lezen nog niet klaar (besteld zonder eerst te proberen): hier doorlezen, de server maakt het anders zelf af
          if (vers) lees(h, 0, null).then(function () { return post("/klaar", { id: h.id, sleutel: h.sleutel }); }).catch(function () {});
        });
      }).catch(function (err) { bmsg.textContent = err && err.message === "site" ? T.url : T.fout; bmsg.className = "as-msg fout"; knop.disabled = false; stap("bestel-mislukt", err && err.message || ""); });
    });
  }
})();
