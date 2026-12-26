/* Bestelbalk op voorbeeldpagina's: wie het voorbeeld mooi vindt, kan het direct bestellen.
   Leest naam en branche uit #assistent (of uit de demo-regel bovenaan) en stuurt door naar het bestelformulier van de websitemaker. */
(function () {
  if (window.__atmBestel) return; window.__atmBestel = 1;
  var as = document.getElementById("assistent"), d = document.querySelector(".demo");
  var naam = (as && as.getAttribute("data-naam")) || ((d && d.textContent.match(/homepage voor (.+?), gemaakt door/)) || [])[1] || "";
  var br = (as && as.getAttribute("data-b")) || "";
  var slug = (location.pathname.match(/^\/voorbeeld\/([a-z0-9-]+)\/?/) || [])[1] || "";
  if (!slug) return;
  // chat-popup "Dave" (AI-assistent) op elke voorbeeldpagina; ?u= wisselt elk uur, zodat een nieuwe chat.js binnen een uur live is (site cachet 4 uur)
  if (!document.querySelector("script[src^='/voorbeeld/chat.js']")) { var sc0 = document.createElement("script"); sc0.src = "/voorbeeld/chat.js?u=" + Math.floor(Date.now() / 36e5); sc0.defer = true; document.body.appendChild(sc0); }
  // huidige website van het bedrijf: host van de eerste foto die niet van ons komt
  var site = "";
  var imgs = document.querySelectorAll("img[src^='https://']");
  for (var i = 0; i < imgs.length; i++) { try { var h = new URL(imgs[i].src).hostname.replace(/^www\./, ""); if (!/toolmatch\.nl$|googleusercontent|gstatic|cloudfront|wp\.com$|unsplash|imgix|cdn\./.test(h)) { site = h; break; } } catch (e) {} }
  var q = "voorbeeld=" + encodeURIComponent(slug) + (naam ? "&naam=" + encodeURIComponent(naam) : "") + (br ? "&b=" + encodeURIComponent(br) : "") + (site ? "&site=" + encodeURIComponent(site) : "");
  var u = new URLSearchParams(location.search).get("utm_source") || "";
  var link = "/website-maken/?" + q + "&bestel=1&utm_source=" + encodeURIComponent(u ? "voorbeeld-" + u.slice(0, 30) : "voorbeeld");
  var link2 = "/assistent/?url=" + encodeURIComponent(site) + "&utm_source=" + encodeURIComponent(u ? "voorbeeld-" + u.slice(0, 30) : "voorbeeld") + "&utm_medium=deur2#probeer";
  var kl = function (l) { try { var t = /[?&]utm_source=intern\b/.test(location.search) || localStorage.getItem("atmtest") === "1"; fetch("https://meten.aitoolmatch.nl/", { method: "POST", keepalive: true, credentials: "omit", mode: "no-cors", headers: { "Content-Type": "text/plain" }, body: JSON.stringify({ s: t ? "atm-t" : "atm", p: location.pathname, l: l, t: "aitoolmatch.nl/website-maken/voorbeeld-bestel", b: "bestelbalk", d: innerWidth < 768 ? "mobiel" : "desktop" }) }).catch(function () {}); } catch (e) {} };
  var css = document.createElement("style");
  css.textContent = ".atm-bb{position:fixed;left:0;right:0;bottom:0;z-index:60;background:#0f1411;color:#eef3ef;font:14.5px/1.4 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;box-shadow:0 -6px 24px rgba(0,0,0,.22);transform:translateY(110%);transition:transform .35s;max-height:100vh;max-height:100dvh;overflow-y:auto}" +
    ".atm-bb.op{transform:none}.atm-bb .w{max-width:1100px;margin:0 auto;padding:12px 20px;display:flex;align-items:center;gap:16px}.atm-bb p{margin:0;flex:1;min-width:0}.atm-bb b{color:#fff}" +
    ".atm-bb a.k{flex:none;text-transform:none;letter-spacing:0;font-size:15px;background:#5be07a;color:#0b1a10;font-weight:800;border-radius:10px;padding:11px 18px;text-decoration:none;white-space:nowrap}.atm-bb a.k:hover{background:#7aeb93}" +
    ".atm-bb a.k2{flex:none;color:#cfe9d6;font-size:13.5px;text-decoration:underline;white-space:nowrap}.atm-bb a.k2:hover{color:#fff}" +
    ".atm-bb a.k3{flex:none;color:#cfe9d6;font-size:13.5px;text-decoration:underline;white-space:nowrap}.atm-bb a.k3:hover{color:#fff}" +
    ".atm-bb button{flex:none;background:none;border:0;color:#9fb0a5;font-size:20px;line-height:1;cursor:pointer;padding:4px 6px}" +
    "body.atm-bb-pad{padding-bottom:76px}" +
    ".atm-ja .w{padding-top:0;flex-wrap:wrap}.atm-ja input{flex:1 1 180px;min-width:0;border:1px solid #3a463e;background:#1a221d;color:#fff;border-radius:9px;padding:10px 12px;font:inherit}" +
    ".atm-ja .go{flex:none;background:#5be07a;color:#0b1a10;font-weight:800;border:0;border-radius:10px;padding:11px 18px;font:inherit;font-weight:800;cursor:pointer}.atm-ja small{color:#9fb0a5;font-size:12.5px}.atm-ja small a{color:#cfe9d6}" +
    ".atm-ja ol{list-style:none;counter-reset:s;margin:0;padding:0;flex:1 1 100%;display:flex;gap:8px 22px;font-size:13.5px}.atm-ja li{flex:1;counter-increment:s;padding-left:26px;position:relative}.atm-ja li:before{content:counter(s);position:absolute;left:0;top:0;width:19px;height:19px;border-radius:50%;background:#5be07a;color:#0b1a10;font-weight:800;font-size:12px;line-height:19px;text-align:center}" +
    "@media(max-width:480px){header .btn,.nav .btn,header a.btn{white-space:normal;text-align:center;line-height:1.2;max-width:46vw;padding:9px 12px;font-size:13px}header .wrap,.nav .wrap{gap:10px}header .logo,.nav .logo{min-width:0}.feit{min-width:0}.feit b{overflow-wrap:anywhere}}" +
    "@media(max-width:820px){.atm-bb a.k2{display:none}}" +
    ".atm-bb a.k3 .km,.atm-bb i.dm{display:none}.atm-bb i{font-style:normal}" +
    "@media(max-width:640px){.atm-bb a.k3{font-size:13px}.atm-bb a.k3 .lg{display:none}.atm-bb a.k3 .km{display:inline}.atm-bb i.d{display:none}.atm-bb i.dm{display:inline}.atm-bb>.w{flex-wrap:wrap;row-gap:8px}.atm-bb>.w>p{flex:1 1 100%}.atm-bb>.w>a.k{margin-right:auto}.atm-bb .w{padding:10px 12px;gap:10px}.atm-bb p{font-size:13px}.atm-bb p span{display:none}.atm-bb a.k{padding:10px 13px;font-size:14px}body.atm-bb-pad{padding-bottom:120px}.atm-ja ol{flex-direction:column;gap:5px;font-size:13px}}";
  document.head.appendChild(css);
  var bar = document.createElement("div"); bar.className = "atm-bb"; bar.setAttribute("role", "region"); bar.setAttribute("aria-label", "Start 2027 goed: deze website drie maanden gratis");
  var e = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  // Dave 18-12 Startaanbod 2027 (vervangt "Gratis 30 dagen live"): zelfde aanbod als in de koude mails; klik-id voorbeeld-ja-30-dagen blijft voor de meting
  bar.innerHTML = '<div class="w"><p><b>Start 2027 goed: de eerste drie maanden betaalt ' + e(naam || "jullie bedrijf") + ' niets voor deze site.</b><i class="d"> Daarna vragen we of jullie doorgaan voor €49 per maand met hosting erbij; zonder jullie ja stopt het. Met AI-assistent erbij €79. Domein en mail houden jullie.</i><i class="dm"> Daarna alleen door na jullie ja.</i><span> <a href="/start-2027/" style="color:#cfe9d6">Hoe het werkt</a></span></p>' +
    '<a class="k" href="#ja">Ja, zet hem live</a>' + '<a class="k3" href="mailto:info@toolmatch.nl?subject=' + encodeURIComponent("Vraag over het voorbeeld voor " + (naam || slug)) + '"><span class="lg">Vraag het Dave</span><span class="km">Vraag</span></a>' + (site ? '<a class="k2" href="' + link2 + '">Alleen de assistent op de huidige site</a>' : '') + '<button type="button" aria-label="Balk sluiten">×</button></div>' +
    '<form class="atm-ja" hidden novalidate><div class="w"><input name="email" type="email" inputmode="email" autocomplete="email" placeholder="Je e-mailadres" aria-label="Je e-mailadres" required>' +
    '<input name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;width:1px" aria-hidden="true"><button type="submit" class="go">Zet hem gratis live</button></div>' +
    // verbetervraag 26-12: tijd, moeite en vastzitten zijn de grootste twijfels; daarom wat er na 'ja' gebeurt
    '<div class="w"><ol><li>Binnen één werkdag mail ik je. Heb je andere teksten of foto\'s, dan stuur je die terug.</li><li>Binnen 5 werkdagen nadat ik alles heb, staat je site live. Tot die tijd blijft je huidige site gewoon staan.</li><li>Je domein blijft op jouw naam en je mail blijft werken zoals nu.</li><li>Na drie maanden vraag ik of je doorgaat. Zeg je geen ja, dan stopt het en betaal je niets.</li></ol></div>' +
    '<div class="w"><small class="uit">Geen betaalgegevens nodig. Liever mailen: <a href="mailto:info@toolmatch.nl?subject=' + encodeURIComponent("Ja, zet de site van " + (naam || slug) + " live") + '">info@toolmatch.nl</a></small></div></form>';
  document.body.appendChild(bar); document.body.classList.add("atm-bb-pad");
  var fm = bar.querySelector("form.atm-ja"), uit = fm.querySelector(".uit"), go = fm.querySelector(".go");
  bar.querySelector("a.k").addEventListener("click", function (ev) { ev.preventDefault(); kl("voorbeeld-ja-30-dagen"); fm.hidden = false; this.style.display = "none"; var ct = document.querySelector(".atc:not(.vol)"); if (ct) ct.style.display = "none"; fm.elements.email.focus(); });
  fm.addEventListener("submit", function (ev) {
    ev.preventDefault();
    // alleen e-mail (nacht 17-12: 2 van 2 'Ja'-klikkers op mobiel haakten af bij naam + e-mail); naam = bedrijf, die kennen we al
    var d = { naam: naam || slug, email: fm.elements.email.value.trim(), website: fm.elements.website.value };
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email)) { uit.textContent = "Vul je e-mailadres in."; return; }
    var t = /[?&]utm_source=intern\b/.test(location.search) || localStorage.getItem("atmtest") === "1";
    go.disabled = true; go.textContent = "Versturen...";
    fetch("https://meten.aitoolmatch.nl/aanvraag", { method: "POST", credentials: "omit", headers: { "Content-Type": "text/plain" }, body: JSON.stringify({
      naam: d.naam, bedrijf: naam || slug, email: d.email, telefoon: "", website: d.website, branche: br || "website",
      pakket: "Start2027 Website Compleet", software: "",
      taak: (t ? "[TEST] " : "") + "Ja: Start 2027 goed, site live, eerste 3 maanden gratis (daarna alleen door na hun ja: €49 p/m Website Compleet, maandelijks opzegbaar; voorwaarden v18). Voorbeeld toolmatch.nl" + location.pathname + (site ? " (huidige site " + site + ")" : "") + (u ? " (bron " + u.slice(0, 30) + ")" : "")
    }) })
      .then(function (r) { if (!r.ok) throw new Error(r.status); })
      .then(function () { kl("voorbeeld-ja-verstuurd"); fm.innerHTML = '<div class="w"><p><b>Dank je.</b> Binnen één werkdag mail ik je op ' + e(d.email) + '. Je site staat live binnen 5 werkdagen nadat ik alles heb.</p></div>'; })
      .catch(function () { go.disabled = false; go.textContent = "Opnieuw proberen"; uit.innerHTML = 'Versturen lukte niet. Mail even naar <a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a>.'; kl("voorbeeld-ja-mislukt"); });
  });
  // verbetervraag 19-12: twijfelaars kunnen Dave een vraag stellen (chatvenster; zonder chat valt de link terug op info@)
  bar.querySelector("a.k3").addEventListener("click", function (ev) { kl("voorbeeld-vraag"); if (typeof window.__atmVraagDave === "function") { ev.preventDefault(); window.__atmVraagDave(); } });
  var k2 = bar.querySelector("a.k2"); if (k2) k2.addEventListener("click", function () { kl("voorbeeld-assistent"); });
  bar.querySelector("button").addEventListener("click", function () { bar.classList.remove("op"); document.body.classList.remove("atm-bb-pad"); try { sessionStorage.setItem("atm-bb-dicht", "1"); } catch (x) {} });
  // verbetervraag 26-12: 9 van 25 bezoekers (12-25 dec) scrolden niet tot 35% en zagen het aanbod nooit; daarom ook een rustige link in de regel bovenaan
  if (d && !d.querySelector("a.atm-ja-boven")) {
    var jb = document.createElement("a"); jb.className = "atm-ja-boven"; jb.href = "#ja"; jb.textContent = "Ja, zet hem live";
    jb.style.cssText = "color:inherit;text-decoration:underline;font-weight:700;white-space:nowrap";
    d.appendChild(document.createTextNode(" De eerste drie maanden betalen jullie niets. ")); d.appendChild(jb);
    jb.addEventListener("click", function (ev) { ev.preventDefault(); kl("voorbeeld-ja-boven"); bar.classList.add("op"); document.body.classList.add("atm-bb-pad"); var k = bar.querySelector("a.k"); if (k && k.style.display !== "none") k.click(); else fm.elements.email.focus(); });
  }
  var dicht = false; try { dicht = sessionStorage.getItem("atm-bb-dicht") === "1"; } catch (x) {}
  if (dicht) { document.body.classList.remove("atm-bb-pad"); return; }
  // pas tonen als iemand een flink stuk heeft gekeken, zodat het voorbeeld eerst rustig in beeld is
  var toon = function () { if (!bar.classList.contains("op")) { bar.classList.add("op"); } window.removeEventListener("scroll", sc); };
  var sc = function () { if (scrollY > Math.max(600, (document.body.scrollHeight - innerHeight) * 0.35)) toon(); };
  window.addEventListener("scroll", sc, { passive: true });
  // na 25 s ook tonen voor wie rustig bovenaan blijft lezen
  setTimeout(toon, 25000);
})();
