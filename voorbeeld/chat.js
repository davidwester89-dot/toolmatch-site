/* Chat-popup op voorbeeldpagina's (/voorbeeld/<slug>/), 11-12-2026.
   Na 5 s een rustige uitnodiging met Daves ronde foto. Antwoorden komen van een AI-assistent namens Dave
   (zo benoemd in kop en eerste regel). Kan vragen beantwoorden, laten bestellen of een belafspraak laten inplannen
   (meten.aitoolmatch.nl/bel: vrije momenten + vastleggen; komt als "Belafspraak" in Daves agenda "Matchcheck planning").
   AI: atm-demo modus "chat" met kennis over ToolMatch als bedrijfsinformatie. Aanvragen: klikteller /aanvraag (D1 aanvraag).
   Meting: ktKlik-labels chat-* (komen via meet.js ook als stap bij de lead). Wordt geladen door bestel.js. */
(function () {
  if (window.__atmChat) return; window.__atmChat = 1;
  var slug = (location.pathname.match(/^\/voorbeeld\/([a-z0-9-]+)\/?$/) || [])[1];
  // 12-12 (Dave): ook op de gewone pagina's (bezoekers via Google/AI-zoekmachines), zonder belafspraak. Geladen door app.js.
  var alg = !slug;
  if (alg && (/^\/(en|voorbeeld|betalen|betaald|website-maken|mijn-site|afmelden|koppelingen|correcties|demo|algemene-voorwaarden|privacy)(\/|\.|$)/.test(location.pathname))) return;
  if (alg) slug = "pagina-" + (location.pathname.replace(/^\/|\/$/g, "").replace(/[^a-z0-9]+/gi, "-").toLowerCase() || "home");
  var API = "https://tool.aitoolmatch.nl/", KT = "https://meten.aitoolmatch.nl/";
  var FOTO = "/brand/mail-portret.png";
  var as = document.getElementById("assistent"), demo = document.querySelector(".demo");
  var naam = (as && as.getAttribute("data-naam")) || ((demo && demo.textContent.match(/homepage voor (.+?), gemaakt door/)) || [])[1] || "";
  var site = !alg && !!demo; // websitevoorbeeld (anders: voorbeeld van een tool)
  var h1 = document.querySelector("h1"), kop = h1 ? h1.textContent.trim().slice(0, 120) : "";
  var q = new URLSearchParams(location.search), utm = q.get("utm_source") || "";
  var ss = window.sessionStorage, KEY = alg ? "atmchat-alg" : "atmchat-" + slug;
  var get = function (k) { try { return ss.getItem(k); } catch (e) { return null; } }, put = function (k, v) { try { ss.setItem(k, v); } catch (e) {} };
  var test = utm === "intern" || (function () { try { return localStorage.getItem("atmtest") === "1"; } catch (e) { return false; } })();
  var e = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  // meten: ktKlik (app.js) schrijft klik + stap; websitevoorbeelden hebben geen app.js, dan klik direct + stap via meet.js
  var meet = function (l, x) {
    try {
      if (window.ktKlik) return ktKlik(l, "aitoolmatch.nl" + location.pathname + "chat", x || "");
      fetch(KT, { method: "POST", keepalive: true, credentials: "omit", mode: "no-cors", headers: { "Content-Type": "text/plain" }, body: JSON.stringify({ s: "atm", p: location.pathname, l: l, t: "aitoolmatch.nl" + location.pathname + "chat", b: utm ? "utm-" + utm.toLowerCase().slice(0, 30) : "voorbeeld", d: innerWidth < 768 ? "mobiel" : "desktop", k: x || "", e: test ? 1 : undefined }) }).catch(function () {});
      if (window.ktStap) ktStap(l, x);
    } catch (er) {}
  };
  var wieNaam = naam || (alg ? "uw bedrijf" : "jullie bedrijf");

  // bestellink zoals de bestelbalk (websitemaker, zelfde tabblad)
  var bestelLink = (function () {
    var br = (as && as.getAttribute("data-b")) || "", ws = "";
    var imgs = document.querySelectorAll("img[src^='https://']");
    for (var i = 0; i < imgs.length; i++) { try { var h = new URL(imgs[i].src).hostname.replace(/^www\./, ""); if (!/toolmatch\.nl$|googleusercontent|gstatic|cloudfront|wp\.com$|unsplash|imgix|cdn\./.test(h)) { ws = h; break; } } catch (er) {} }
    return "/website-maken/?voorbeeld=" + encodeURIComponent(slug) + (naam ? "&naam=" + encodeURIComponent(naam) : "") + (br ? "&b=" + encodeURIComponent(br) : "") + (ws ? "&site=" + encodeURIComponent(ws) : "") +
      "&bestel=1" + (window.__atmOud ? "&oud=1" : "") + "&utm_source=" + encodeURIComponent(utm ? "chat-" + utm.slice(0, 30) : "chat");
  })();

  // kennis voor de AI (bedrijfsinformatie in de invoer van modus chat; kort houden, max. ~1.700 tekens)
  var ALG = "ToolMatch (toolmatch.nl, uit Nederland) maakt websites en tools op maat voor het mkb. De maker heet Dave.\n" +
    "Rol: u bent de AI-assistent namens Dave, in een chat " + (alg ? "op toolmatch.nl, met een bezoeker die rondkijkt" : "op een voorbeeldpagina voor " + wieNaam) + ". Antwoord concreet met de feiten hieronder, ook met prijzen. Staat het antwoord hier niet, zeg dan dat Dave er zelf op terugkomt via de knop Vraag het Dave in deze chat (hij antwoordt per mail). U-vorm, rustig, zonder druk.\n";
  var CTX = site ?
    ALG + "Pagina: een nieuwe homepage voor " + wieNaam + ", gemaakt met teksten en foto's van hun huidige site.\n" +
    (window.__atmOud ? "STARTAANBOD 2027 (geldt voor deze site, noem dit eerst bij prijsvragen): de eerste drie maanden gratis vanaf de livegang. Twee weken voor het einde vragen we of de klant doorgaat; alleen na zijn ja betaalt hij daarna Website Compleet €49 per maand of Website + AI €79 per maand, maandelijks opzegbaar. Zonder ja stopt het zonder kosten. Stoppen kan ook tijdens de gratis maanden. Aanmelden: knop Ja, zet hem live onderaan.\n" :
      "AANBOD (noem dit eerst bij prijsvragen): deze site live voor Website Compleet €49 per maand of Website + AI €79 per maand, vanaf de bestelling, maandelijks opzegbaar. Per jaar (€490 of €790) krijgt de klant er drie maanden gratis bij: de eerste periode duurt 15 maanden en hij betaalt bij de bestelling. Per maand zijn er geen gratis maanden. Aanmelden: knop Ja, zet hem live onderaan.\n") +
    "Prijzen excl. btw: een website kost €49 per maand, dat is de laagste prijs. Kreeg de klant eerder een mail van ons met een andere prijs, dan geldt die: laat hem mailen naar info@toolmatch.nl. Website Compleet (wij maken het af: site live op eigen domein, eigen logo, kleuren en foto's, werkend contactformulier, aangemeld bij Google): €49 per maand of €490 per jaar, " + (window.__atmOud ? "geen kosten vooraf" : "zonder opstartkosten (per maand vanaf de bestelling; per jaar betaalt de klant bij de bestelling en krijgt hij 3 maanden gratis, eerste periode 15 maanden)") + ": wij schrijven alle teksten en zetten foto's en projecten erin, hosting en onderhoud inbegrepen, tekst en foto's past de klant na de livegang zelf aan op toolmatch.nl/mijn-site/ (inloggen met een link in de mail, direct online; iets groters mailt hij) (de klant kan zijn oude webhosting opzeggen, dat scheelt vaak €10 tot €30 per maand; domein en mail houdt hij gewoon bij zijn huidige partij, wij zetten alleen de DNS om), 2 correctierondes, live in 5 werkdagen. Website en AI in één pakket (voordeliger dan los): Website + AI €79 per maand of €790 per jaar (Website Compleet met AI-assistent die vragen van bezoekers beantwoordt en een offerte- of waardebepalingstool), Website + AI + telefoon €149 per maand of €1.490 per jaar (ook de AI-telefoonassistent, 300 belminuten per maand). Ook die pakketten: niets vooraf. Koppelingen op aanvraag.\n" +
    "Alleen een AI-assistent op de huidige site, zonder nieuwe website: vanaf €49 per maand of €490 per jaar (eerste maand gratis), direct zelf proberen op toolmatch.nl/assistent/.\n" +
    "Opzeggen: alle websitepakketten per maand zijn maandelijks opzegbaar. Per jaar loopt een pakket 12 maanden en verlengt daarna per jaar; opzeggen tot 1 maand voor het einde. Overnemen bij opzegging: eenmalig €490, kopie zonder hosting en assistent.\n" +
    "Zekerheid: u ziet het voorbeeld voordat u bestelt en de prijs staat vast.\n" +
    "Bestellen: knop Ik wil bestellen in deze chat, afronden op de bestelpagina in hetzelfde tabblad. Contact: info@toolmatch.nl."
    :
    ALG + (alg ? "Pagina: " + kop + ". Ook nieuwe websites: Website Compleet €49 per maand, hosting inbegrepen, tekst en foto's past de klant zelf aan (uitproberen: toolmatch.nl/mijn-site/#proef); Website + AI €79 per maand; Website + AI + telefoon €149 per maand. Per maand betaalt de klant vanaf de bestelling, zonder opstartkosten en maandelijks opzegbaar. Bij een jaar (€490, €790 of €1.490) krijgt hij 3 maanden gratis: de eerste periode duurt 15 maanden. Een website is per maand opzegbaar en gaat dan offline; overnemen kan voor eenmalig €490 (kopie zonder hosting, assistent en contactformulier); domein en mail blijven van de klant. AI-assistent op eigen site: vanaf €49 p/m (toolmatch.nl/assistent/).\n" : "Pagina: " + kop + ", een voorbeeld van een tool op maat voor " + wieNaam + ".\n") +
    "Pakketten excl. btw: Start €99 per maand (of €990 per jaar): één tool voor één taak, zoals op deze pagina, live in 5 werkdagen. Pro €249 per maand (of €2.490 per jaar): chatbot op de eigen site of koppeling met één eigen systeem (zoals dossier-, boekhoud- of agendapakket), live in 10 werkdagen. Ultra vanaf €590 per maand: meerdere taken, gebruikers, dashboard, 3 tot 6 weken. Of een specifiek systeem te koppelen is, bekijkt Dave bij de demo.\n" +
    "Werkwijze: binnen 48 uur een gratis werkende demo met eigen voorbeelden, zonder verplichting. Daarna een vaste prijs. Geen kosten vooraf: alleen een maandbedrag vanaf de livegang, minimaal 12 maanden. Twee correctierondes inbegrepen.\n" +
    "Privacy: AI-account op naam van de klant, gegevens in de EU, verwerkersovereenkomst. De tool maakt concepten; een mens leest altijd mee.\n" +
    "Bestellen: knop Ik wil bestellen in deze chat (pakket kiezen, demo aanvragen). Contact: info@toolmatch.nl.";
  var GARANTIE = "Een geld-terug-garantie hebben we niet; we staan achter wat we maken. " + (site ?
    (window.__atmOud ? "U loopt wel geen risico vooraf: u ziet het voorbeeld al voordat u bestelt, de eerste drie maanden zijn gratis en daarna gaat het alleen door als u zelf ja zegt." : "U loopt weinig risico: u ziet het voorbeeld al voordat u bestelt en per maand is alles maandelijks opzegbaar.") :
    "U loopt wel geen risico vooraf: eerst een gratis demo met uw eigen voorbeelden, zonder verplichting. U betaalt pas na akkoord, de prijs staat vast en twee correctierondes zijn inbegrepen.");

  var OPEN = alg ? "Benieuwd wat een tool voor uw bedrijf kan doen? Stel gerust een vraag, ik help u verder." : "Wat vindt u van het voorbeeld voor " + wieNaam + "? Stel gerust een vraag, ik help u verder.";
  var VERDER = site ?
    "Zo gaat het verder: u rondt af op de bestelpagina, in dit tabblad. Daarna maken wij de site af en komt de site live op uw eigen domein, met uw logo, foto's en een werkend contactformulier. Iets anders in gedachten? Vraag het gerust." :
    "Zo gaat het verder: u kiest een pakket en vraagt de demo aan. Binnen 48 uur heeft u een werkende demo met uw eigen voorbeelden, gratis en zonder verplichting. Bevalt hij, dan krijgt u één vaste prijs en betaalt u pas bij akkoord.";

  var css = document.createElement("style");
  css.textContent = [
    ".atc{position:fixed;right:24px;bottom:24px;z-index:70;font:15px/1.45 Inter,system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#141614;-webkit-font-smoothing:antialiased;transition:bottom .35s}",
    ".atc *{box-sizing:border-box}",
    ".atc-av{width:44px;height:44px;border-radius:50%;flex:none;display:block;background:#1b2e4f;margin:0}",
    ".atc-who{display:flex;align-items:center;gap:12px}",
    ".atc-who b{display:block;font-weight:600;font-size:15px;letter-spacing:-.01em}",
    ".atc-tag{display:inline-flex;align-items:center;gap:5px;font-size:12.5px;color:#55605a}",
    ".atc-tag i{width:16px;height:14px;border-radius:4px;background:#e6f7ea;color:#1d7a3a;font:600 9.5px/14px Inter,sans-serif;text-align:center;font-style:normal}",
    ".atc-t{position:relative;width:340px;background:rgba(255,255,255,.97);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border:1px solid rgba(0,0,0,.06);border-radius:22px;padding:16px 16px 14px;box-shadow:0 18px 50px rgba(10,20,14,.16),0 2px 8px rgba(10,20,14,.06);opacity:0;transform:translateY(14px) scale(.98);transition:opacity .45s ease,transform .45s cubic-bezier(.2,.8,.2,1);cursor:pointer}",
    ".atc-t.op{opacity:1;transform:none}",
    ".atc-t p{margin:12px 0;font-size:15px}",
    ".atc-x{position:absolute;top:10px;right:10px;width:30px;height:30px;border:0;border-radius:50%;background:transparent;color:#7a837e;font-size:19px;line-height:30px;cursor:pointer;padding:0}",
    ".atc-x:hover{background:#f0f2f0}",
    ".atc-chips{display:flex;flex-wrap:wrap;gap:8px}",
    ".atc-chips button{border:1px solid #dfe5e0;background:#fff;color:#141614;border-radius:999px;padding:7px 13px;font:500 14px/1.2 Inter,sans-serif;cursor:pointer;transition:border-color .2s,background .2s}",
    ".atc-chips button:hover{border-color:#1d7a3a;background:#f3fbf5}",
    ".atc-p{width:380px;height:600px;max-height:calc(100vh - 48px);display:flex;flex-direction:column;background:#fff;border-radius:24px;overflow:hidden;box-shadow:0 24px 70px rgba(10,20,14,.2),0 2px 10px rgba(10,20,14,.06);border:1px solid rgba(0,0,0,.06);animation:atcin .35s cubic-bezier(.2,.8,.2,1)}",
    "@keyframes atcin{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}",
    ".atc-h{padding:16px 18px;border-bottom:1px solid #eef1ee;display:flex;align-items:center;gap:12px;position:relative}",
    ".atc-h .atc-x{top:50%;margin-top:-15px;right:12px}",
    ".atc-m{position:relative;flex:1;overflow:auto;padding:18px 16px 8px;background:#f7f8f6;display:flex;flex-direction:column;gap:10px;scroll-behavior:smooth}",
    ".atc-b{max-width:86%;padding:10px 14px;border-radius:18px;font-size:14.5px;white-space:pre-line;word-wrap:break-word}",
    ".atc-b.bot{background:#fff;border:1px solid #e9ece9;border-top-left-radius:6px;align-self:flex-start}",
    ".atc-b.ik{background:#141614;color:#fff;border-top-right-radius:6px;align-self:flex-end}",
    ".atc-sys{align-self:center;font-size:12.5px;color:#6b746f;background:#eef1ee;border-radius:999px;padding:4px 12px;text-align:center}",
    ".atc-kaart{align-self:flex-start;width:88%;background:#fff;border:1px solid #e9ece9;border-radius:18px;padding:14px;display:flex;flex-direction:column;gap:8px;font-size:14.5px}",
    ".atc-pak{display:flex;justify-content:space-between;align-items:baseline;border:1px solid #e3e8e4;border-radius:12px;padding:10px 12px;background:#fff;text-align:left;font:inherit;color:inherit;width:100%}",
    "button.atc-pak{cursor:pointer}",
    ".atc-pak.on{border-color:#1d7a3a;background:#f3fbf5}",
    ".atc-pak>span{white-space:nowrap;margin-left:10px;font-size:13.5px}.atc-pak b{font-weight:600}.atc-pak small{display:block;font-size:13px;color:#55605a}.atc-pak em{font-style:normal;font-size:11.5px;color:#1d7a3a;font-weight:600;margin-left:6px}",
    ".atc-go{display:block;width:100%;text-align:center;background:#141614;color:#fff;text-decoration:none;border:0;border-radius:12px;padding:11px;font:600 15px Inter,sans-serif;margin-top:4px;cursor:pointer}",
    ".atc-go:disabled{opacity:.6}",
    ".atc-go.atc-licht{background:#fff;color:#141614;border:1px solid #dfe5e0}",
    ".atc-fm input{width:100%;border:1px solid #dfe5e0;border-radius:10px;padding:9px 11px;font:16px Inter,sans-serif;margin:0 0 7px;color:#141614;background:#fff}",
    ".atc-fm input:focus{outline:0;border-color:#1d7a3a}",
    ".atc-fm .atc-fout{color:#b3261e;font-size:13px;margin:0 0 6px}",
    ".atc-klein{font-size:12.5px;color:#6b746f}",
    ".atc-dagen{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}",
    ".atc-dagen button{flex:none;width:54px;border:1px solid #e3e8e4;background:#fff;border-radius:12px;padding:6px 0;font:inherit;color:#141614;cursor:pointer;display:flex;flex-direction:column;align-items:center;line-height:1.2}",
    ".atc-dagen button small{font-size:11.5px;color:#6b746f}.atc-dagen button b{font-size:17px;font-weight:600}",
    ".atc-dagen button.on{border-color:#141614;background:#141614;color:#fff}.atc-dagen button.on small{color:#cfd5d1}",
    ".atc-tijden{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}",
    ".atc-tijden button{border:1px solid #e3e8e4;background:#fff;border-radius:10px;padding:8px 0;font:500 14px Inter,sans-serif;color:#141614;cursor:pointer}",
    ".atc-tijden button:hover{border-color:#1d7a3a}.atc-tijden button.on{border-color:#1d7a3a;background:#f3fbf5;color:#1d7a3a;font-weight:600}",
    ".atc-bel-klein{border:0;background:none;padding:2px 0 0;font:13px Inter,sans-serif;color:#55605a;text-decoration:underline;cursor:pointer;align-self:center}",
    ".atc-gekozen{font-weight:600;font-size:14px;margin:4px 0 8px}",
    ".atc-klein a{color:inherit}",
    ".atc-f{padding:10px 12px 12px;border-top:1px solid #eef1ee;background:#fff}",
    ".atc-f .atc-chips{margin-bottom:10px;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}.atc-f .atc-chips button{white-space:nowrap;flex:none}",
    ".atc-in{display:flex;align-items:center;gap:8px;background:#f3f5f3;border-radius:999px;padding:5px 5px 5px 16px}",
    ".atc-in input{flex:1;border:0;background:transparent;font:16px Inter,sans-serif;outline:0;min-width:0;color:#141614}",
    ".atc-in button{width:36px;height:36px;border-radius:50%;border:0;background:#141614;color:#fff;font-size:17px;cursor:pointer;flex:none}",
    ".atc-in button:disabled{opacity:.4}",
    ".atc-dot{display:inline-flex;gap:4px;padding:14px 16px}.atc-dot i{width:6px;height:6px;border-radius:50%;background:#aab3ad;animation:atcd 1.2s infinite}.atc-dot i:nth-child(2){animation-delay:.15s}.atc-dot i:nth-child(3){animation-delay:.3s}",
    "@keyframes atcd{0%,60%,100%{opacity:.3}30%{opacity:1}}",
    "@media (max-width:640px){",
    ".atc{right:12px;left:12px;bottom:12px}",
    ".atc-t{width:auto;padding:14px 14px 12px}.atc-t p{margin:10px 0;font-size:14.5px}.atc-t .atc-chips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}.atc-t .atc-chips button{white-space:nowrap;flex:none}",
    ".atc.vol{left:0;right:0;bottom:0!important;top:0}",
    ".atc.vol .atc-p{width:100%;height:100%;max-height:none;border-radius:0;border:0}",
    "}",
    "@media (prefers-reduced-motion:reduce){.atc-t,.atc-p{transition:none;animation:none}}"
  ].join("");
  document.head.appendChild(css);

  var root = document.createElement("div");
  root.className = "atc"; root.setAttribute("role", "dialog"); root.setAttribute("aria-label", "Chat met de AI-assistent van Dave");
  var WIE = '<div class="atc-who"><img class="atc-av" src="' + FOTO + '" alt="Dave van ToolMatch" width="44" height="44">' +
    '<div><b>Dave · ToolMatch</b><span class="atc-tag"><i>AI</i>Assistent namens Dave</span></div></div>';
  var hist = [], bezig = false, m = null, inp = null, sendBtn = null, bbVerborgen = false;

  // positie boven de bestelbalk
  var bar = function () { return document.querySelector(".atm-bb.op"); };
  var cons = function () { var c = document.getElementById("consent"); return c && !c.hidden && c.getBoundingClientRect().height > 0 && getComputedStyle(c).display !== "none" ? c : null; };
  var plaats = function () {
    if (root.classList.contains("vol") && innerWidth <= 640) { root.style.bottom = ""; return; }
    var off = innerWidth <= 640 ? 12 : 24, b = bar(), c = cons(), h = 0;
    if (b) h = b.offsetHeight;
    if (c) h = Math.max(h, innerHeight - c.getBoundingClientRect().top);
    root.style.bottom = (h ? h + off : off) + "px";
  };
  setInterval(function () { if (root.parentNode) plaats(); }, 800);
  addEventListener("resize", plaats);

  function teaser() {
    if (get(KEY) === "dicht" || root.parentNode) return;
    root.className = "atc";
    root.innerHTML = '<div class="atc-t" tabindex="0">' + WIE + '<button class="atc-x" type="button" aria-label="Sluiten">×</button>' +
      '<p>' + e(OPEN) + '</p>' +
      '<div class="atc-chips"><button type="button" data-a="prijs">Wat kost dit?</button><button type="button" data-a="verder">Hoe gaat het verder?</button><button type="button" data-a="bestel">Ik wil bestellen</button></div></div>';
    document.body.appendChild(root); plaats();
    requestAnimationFrame(function () { requestAnimationFrame(function () { var t = root.querySelector(".atc-t"); if (t) t.classList.add("op"); }); });
    meet("chat-toon", alg ? "pagina" : site ? "website" : "aitool");
  }

  function paneel() {
    root.className = "atc vol";
    root.innerHTML = '<div class="atc-p"><div class="atc-h">' + WIE + '<button class="atc-x" type="button" aria-label="Sluiten">×</button></div>' +
      '<div class="atc-m" aria-live="polite"></div>' +
      '<div class="atc-f"><div class="atc-chips"><button type="button" data-a="prijs">Wat kost dit?</button><button type="button" data-a="bestel">Ik wil bestellen</button><button type="button" data-a="mail">Vraag het Dave</button></div>' +
      '<form class="atc-in"><input type="text" maxlength="300" placeholder="Typ uw vraag" aria-label="Uw vraag" enterkeyhint="send"><button type="submit" aria-label="Versturen">↑</button></form></div></div>';
    if (!root.parentNode) document.body.appendChild(root);
    m = root.querySelector(".atc-m"); inp = root.querySelector(".atc-in input"); sendBtn = root.querySelector(".atc-in button");
    root.querySelector(".atc-in").addEventListener("submit", function (ev) { ev.preventDefault(); vraag(inp.value); });
    zeg("sys", "U chat met een AI-assistent. Dave leest mee.");
    zeg("bot", OPEN);
    var b = bar(); if (b) { b.classList.remove("op"); bbVerborgen = true; }
    plaats(); meet("chat-open", alg ? "pagina" : site ? "website" : "aitool");
    if (innerWidth > 640) setTimeout(function () { try { inp.focus({ preventScroll: true }); } catch (er) {} }, 350);
  }

  function zeg(soort, tekst) {
    var el = document.createElement("div");
    el.className = soort === "sys" ? "atc-sys" : "atc-b " + soort;
    el.textContent = tekst; m.appendChild(el); m.scrollTop = m.scrollHeight; return el;
  }
  function blok(html) { var el = document.createElement("div"); el.className = "atc-kaart"; el.innerHTML = html; m.appendChild(el); var v = el.previousSibling; m.scrollTop = Math.max(0, (v && v.className.indexOf("bot") > -1 ? v.offsetTop : el.offsetTop) - 12); return el; }
  function dots() { var el = document.createElement("div"); el.className = "atc-b bot atc-dot"; el.innerHTML = "<i></i><i></i><i></i>"; m.appendChild(el); m.scrollTop = m.scrollHeight; return el; }

  function sluit() {
    put(KEY, "dicht"); meet("chat-dicht", root.classList.contains("vol") ? "na-open" : "uitnodiging");
    root.remove();
    if (bbVerborgen) { var b = document.querySelector(".atm-bb"); if (b && get("atm-bb-dicht") !== "1") b.classList.add("op"); }
  }

  // vaste antwoorden (betrouwbaar, geen AI nodig)
  function prijs() {
    // verbetervraag 19-12: op voorbeeldpagina's hetzelfde aanbod als de balk en de mail (Startaanbod 2027), niet de losse webshopprijzen
    if (site && document.querySelector(".atm-bb a.k")) return blok((window.__atmOud ? '<div><b>Start 2027 goed:</b> de eerste drie maanden betaalt u niets. Daarna per maand, excl. btw, maandelijks opzegbaar:</div>' : '<div>Per maand, excl. btw, maandelijks opzegbaar. Per jaar krijgt u er drie maanden gratis bij.</div>') +
      '<div class="atc-pak on"><div><b>Website Compleet</b><small>deze site live, hosting en onderhoud erbij</small></div><span>€49 per maand</span></div>' +
      '<div class="atc-pak"><div><b>Website + AI-assistent</b><small>beantwoordt vragen, ook \'s avonds</small></div><span>€79 per maand</span></div>' +
      '<div class="atc-klein">Uw domein en mail houdt u. Uw oude hosting kunt u opzeggen.</div>' +
      '<button type="button" class="atc-go" data-a="bestel">Ja, zet hem live</button>');
    if (site) return blok('<div>Vaste prijzen, excl. btw.</div>' +
      '<div class="atc-pak on"><div><b>Website Compleet</b><small>alle teksten en foto\'s door ons</small></div><span>€49 per maand, hosting inbegrepen</span></div>' +
      '<div class="atc-pak"><div><b>Website + AI-assistent</b><small>beantwoordt vragen, ook \'s avonds</small></div><span>€79 per maand</span></div>' +
      '<div class="atc-klein">Maandelijks opzegbaar. Per jaar krijgt u er drie maanden gratis bij.</div>' +
      '<button type="button" class="atc-go" data-a="bestel">Ik wil bestellen</button>');
    return blok('<div>Eerst een gratis demo, daarna één vaste prijs. Excl. btw.</div>' +
      '<div class="atc-pak"><div><b>Start</b><small>één tool voor één taak</small></div><span>€99 p/m</span></div>' +
      '<div class="atc-pak on"><div><b>Pro</b><em>Aanbevolen</em><small>chatbot of koppeling</small></div><span>€249 p/m</span></div>' +
      '<div class="atc-pak"><div><b>Ultra</b><small>meerdere taken en koppelingen</small></div><span>vanaf €590 per maand</span></div>' +
      '<div class="atc-klein">Per jaar betalen is voordeliger.</div>' +
      '<button type="button" class="atc-go" data-a="bestel">Ik wil bestellen</button>');
  }
  // verbetervraag 19-12: "Ik wil bestellen" op een voorbeeldpagina opent het Ja-formulier van de balk (startaanbod), niet de betaalde checkout
  function naarJa() {
    var k = document.querySelector(".atm-bb a.k"), b = document.querySelector(".atm-bb");
    if (!k || !b) return false;
    meet("chat-bestel-ja", "website"); root.remove();
    b.classList.add("op"); document.body.classList.add("atm-bb-pad"); k.click(); return true;
  }
  window.__atmVraagDave = function () { meet("chat-vraag-balk", "website"); paneel(); actie("mail"); };
  function bestel(direct) {
    meet("chat-bestel-kaart", site ? "website" : "aitool");
    if (site && direct) { meet("chat-bestel-klik", "website"); location.href = bestelLink; return; }
    if (site) {
      zeg("bot", "Mooi! U rondt af op de bestelpagina, in dit tabblad. Daar kiest u of u per maand of per jaar betaalt.");
      blok('<a class="atc-go" href="' + e(bestelLink) + '" data-a="naar-bestel">Bestellen</a>' );
      return;
    }
    zeg("bot", "Mooi! Kies een pakket. U krijgt eerst binnen 48 uur een gratis demo met uw eigen voorbeelden; u betaalt pas na akkoord.");
    var k = blok('<button type="button" class="atc-pak" data-p="Start"><div><b>Start</b><small>één tool voor één taak</small></div><span>€99 p/m</span></button>' +
      '<button type="button" class="atc-pak on" data-p="Pro"><div><b>Pro</b><em>Aanbevolen</em><small>chatbot of koppeling</small></div><span>€249 p/m</span></button>' +
      '<button type="button" class="atc-pak" data-p="Ultra"><div><b>Ultra</b><small>meerdere taken en koppelingen</small></div><span>vanaf €590 per maand</span></button>' +
      formHtml("Vraag de demo aan"));
    var gekozen = "Pro";
    [].forEach.call(k.querySelectorAll(".atc-pak"), function (b) {
      b.addEventListener("click", function () { gekozen = b.getAttribute("data-p"); [].forEach.call(k.querySelectorAll(".atc-pak"), function (x) { x.classList.toggle("on", x === b); }); });
    });
    koppelForm(k, function () { return { pakket: gekozen, soort: "demo" }; });
  }
  // vraag aan Dave per mail (Dave 11-12: bellen heeft niet zijn voorkeur): naam + e-mail + vraag, Dave antwoordt per mail binnen één werkdag
  function mailDave(v, belWens) {
    zeg("bot", belWens ? "Dave beantwoordt uw vraag graag zelf, per mail binnen één werkdag. Wilt u toch liever bellen, zet dan uw nummer erbij." : "Dave beantwoordt uw vraag graag zelf, per mail binnen één werkdag.");
    var k = blok('<form class="atc-fm" novalidate><input name="naam" autocomplete="name" placeholder="Uw naam" required>' +
      '<input name="email" type="email" autocomplete="email" placeholder="E-mailadres" required>' +
      (belWens ? '<input name="telefoon" type="tel" autocomplete="tel" placeholder="Telefoonnummer (mag leeg)">' : '') +
      '<textarea name="vraag" rows="3" maxlength="600" placeholder="Uw vraag" style="width:100%;border:1px solid #dfe5e0;border-radius:10px;padding:9px 11px;font:16px Inter,sans-serif;margin:0 0 7px;resize:vertical"></textarea>' +
      '<input name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;width:1px" aria-hidden="true">' +
      '<p class="atc-fout" hidden></p><button type="submit" class="atc-go">Verstuur naar Dave</button>' +
      '<div class="atc-klein" style="margin-top:6px">We gebruiken dit alleen om uw vraag te beantwoorden. <a href="/privacy.html">Privacy</a></div></form>' +
      (alg ? '' : '<button type="button" class="atc-bel-klein" data-a="bel">Liever bellen? Plan een belafspraak</button>'));
    meet("chat-mail", "open");
    var f = k.querySelector("form"), fout = f.querySelector(".atc-fout"), go = f.querySelector(".atc-go");
    f.querySelector("[name=vraag]").value = String(v || "").slice(0, 600);
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var d = {}; [].forEach.call(f.elements, function (x) { if (x.name) d[x.name] = x.value.trim(); });
      if (!d.naam || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email) || d.vraag.length < 3) { fout.textContent = "Vul uw naam, e-mailadres en vraag in."; fout.hidden = false; return; }
      fout.hidden = true; go.disabled = true; go.textContent = "Versturen...";
      var gesprek = hist.map(function (h) { return "Bezoeker: " + h.v + "\nAssistent: " + h.a; }).join("\n").slice(-1500);
      var body = {
        naam: d.naam, bedrijf: naam || slug, email: d.email, telefoon: d.telefoon || "", website: d.website,
        branche: (as && as.getAttribute("data-b")) || (site ? "website" : "aitool"), pakket: "Vraag aan Dave (chat)",
        taak: (test ? "[TEST] " : "") + "Vraag via chat op toolmatch.nl" + location.pathname + (utm ? " (bron " + utm.slice(0, 30) + ")" : "") + ": " + d.vraag + (gesprek ? "\n\nGesprek:\n" + gesprek : ""),
        software: ""
      };
      fetch(KT + "aanvraag", { method: "POST", credentials: "omit", headers: { "Content-Type": "text/plain" }, body: JSON.stringify(body) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); })
        .then(function () { meet("chat-mail", "verstuurd"); k.remove(); zeg("bot", "Dank u wel, " + d.naam.split(" ")[0] + ". Dave mailt u binnen één werkdag op " + d.email + "."); })
        .catch(function () { fout.textContent = "Versturen lukte niet. Mail uw vraag gerust naar info@toolmatch.nl."; fout.hidden = false; go.disabled = false; go.textContent = "Opnieuw proberen"; meet("chat-mislukt", "mail"); });
    });
  }
  // belafspraak: klant kiest zelf dag + tijd (vrije momenten van meten.aitoolmatch.nl/bel), afspraak komt in Daves agenda
  var DAGN = ["zondag", "maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag"], MAANDN = ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"];
  function dagTekst(d, kort) { var x = new Date(d + "T12:00:00Z"), w = DAGN[x.getUTCDay()]; return kort ? w.slice(0, 2) + " " + x.getUTCDate() + " " + MAANDN[x.getUTCMonth()].slice(0, 3) : w + " " + x.getUTCDate() + " " + MAANDN[x.getUTCMonth()]; }
  function bel() {
    var laad = dots();
    fetch(KT + "bel", { credentials: "omit", cache: "no-store" })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (j) {
        laad.remove();
        if (!j || !j.dagen || !j.dagen.length) throw new Error("leeg");
        zeg("bot", "Kies een moment dat u uitkomt. Dave belt u dan zelf, een gesprek duurt zo'n " + (j.stap || 30) + " minuten.");
        meet("chat-belplan", "open");
        planner(j);
      })
      .catch(function () { laad.remove(); terugbelForm(); meet("chat-mislukt", "belplan"); });
  }
  function terugbelForm() {
    zeg("bot", "Dave belt u graag zelf. Laat uw gegevens achter, dan neemt hij binnen één werkdag contact op.");
    var k = blok(formHtml("Bel mij terug", true));
    koppelForm(k, function () { return { pakket: "terugbellen", soort: "bel" }; });
  }
  function planner(j, melding) {
    var dag = j.dagen[0], tijd = "";
    var k = blok((melding ? '<div class="atc-fout" style="color:#b3261e;font-size:13px">' + e(melding) + '</div>' : "") +
      '<div class="atc-dagen" role="tablist" aria-label="Kies een dag"></div><div class="atc-tijden" aria-label="Kies een tijd"></div>' +
      '<div class="atc-plan-f" hidden><div class="atc-gekozen"></div>' + formHtml("Afspraak vastleggen", true) + '</div>');
    var dg = k.querySelector(".atc-dagen"), tj = k.querySelector(".atc-tijden"), pf = k.querySelector(".atc-plan-f");
    function toonDagen() {
      dg.innerHTML = j.dagen.map(function (x, i) { var p = dagTekst(x.d, true).split(" "); return '<button type="button" role="tab" data-i="' + i + '" class="' + (x === dag ? "on" : "") + '" aria-selected="' + (x === dag) + '"><small>' + p[0] + '</small><b>' + p[1] + '</b><small>' + p[2] + '</small></button>'; }).join("");
      tj.innerHTML = dag.t.map(function (t) { return '<button type="button" data-t="' + t + '" class="' + (t === tijd ? "on" : "") + '">' + t + '</button>'; }).join("");
    }
    toonDagen();
    dg.addEventListener("click", function (ev) { var b = ev.target.closest("button[data-i]"); if (!b) return; dag = j.dagen[+b.getAttribute("data-i")]; tijd = ""; pf.hidden = true; toonDagen(); });
    tj.addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-t]"); if (!b) return; tijd = b.getAttribute("data-t"); toonDagen();
      pf.hidden = false; k.querySelector(".atc-gekozen").textContent = "Uw keuze: " + dagTekst(dag.d) + " om " + tijd + " uur";
      var n = pf.querySelector("input[name=naam]"); if (innerWidth > 640 && n && !n.value) try { n.focus({ preventScroll: true }); } catch (er) {}
      m.scrollTop = Math.max(m.scrollTop, k.offsetTop + k.offsetHeight - m.clientHeight + 12);
    });
    var f = pf.querySelector("form"), fout = f.querySelector(".atc-fout"), go = f.querySelector(".atc-go");
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var d = {}; [].forEach.call(f.elements, function (x) { if (x.name) d[x.name] = x.value.trim(); });
      if (!tijd) return;
      if (!d.naam || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email) || d.telefoon.replace(/\D/g, "").length < 9) { fout.textContent = "Vul uw naam, telefoonnummer en e-mailadres in."; fout.hidden = false; return; }
      fout.hidden = true; go.disabled = true; go.textContent = "Vastleggen...";
      var slot = dag.d + "T" + tijd;
      var gesprek = hist.map(function (h) { return "Bezoeker: " + h.v + "\nAssistent: " + h.a; }).join("\n").slice(-1800);
      var body = {
        naam: d.naam, bedrijf: naam || slug, email: d.email, telefoon: d.telefoon, website: d.website, slot: slot,
        branche: (as && as.getAttribute("data-b")) || (site ? "website" : "aitool"),
        taak: (test ? "[TEST] " : "") + "Belafspraak " + dagTekst(dag.d) + " " + tijd + " via chat op toolmatch.nl" + location.pathname + (utm ? " (bron " + utm.slice(0, 30) + ")" : "") + (gesprek ? "\n\nGesprek:\n" + gesprek : "")
      };
      fetch(KT + "bel", { method: "POST", credentials: "omit", headers: { "Content-Type": "text/plain" }, body: JSON.stringify(body) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (x) { x.status = r.status; return x; }); })
        .then(function (x) {
          if (x.status === 409 && x.dagen && x.dagen.length) { k.remove(); meet("chat-belplan", "bezet"); j.dagen = x.dagen; return planner(j, "Dat moment is net door iemand anders gekozen. Kies een ander moment."); }
          if (!x.ok) throw new Error(x.status);
          meet("chat-belafspraak", dag.d === j.dagen[0].d ? "eerste-dag" : "later");
          k.remove();
          zeg("bot", "Staat genoteerd, " + d.naam.split(" ")[0] + ": " + dagTekst(dag.d) + " om " + tijd + " uur belt Dave u op " + d.telefoon + ". Komt het toch niet uit? Mail dan even naar info@toolmatch.nl.");
          var ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//ToolMatch//Belafspraak//NL", "BEGIN:VEVENT", "UID:bel-" + slot.replace(/\D/g, "") + "@toolmatch.nl",
            "DTSTAMP:" + new Date().toISOString().replace(/[-:]/g, "").slice(0, 15) + "Z", "DTSTART;TZID=Europe/Amsterdam:" + slot.replace(/[-:]/g, "") + "00", "DURATION:PT" + (x.duur || 30) + "M",
            "SUMMARY:Belafspraak met Dave (ToolMatch)", "DESCRIPTION:Dave belt u op " + d.telefoon.replace(/[,;\\]/g, " ") + ".", "END:VEVENT", "END:VCALENDAR"].join("\r\n");
          var a = blok('<a class="atc-go atc-licht" download="belafspraak-toolmatch.ics">Zet in mijn agenda</a>').querySelector("a");
          a.href = "data:text/calendar;charset=utf-8," + encodeURIComponent(ics);
          a.addEventListener("click", function () { meet("chat-belplan", "agenda"); });
        })
        .catch(function () { fout.textContent = "Vastleggen lukte niet. Probeer het zo nog eens, of mail naar info@toolmatch.nl."; fout.hidden = false; go.disabled = false; go.textContent = "Opnieuw proberen"; meet("chat-mislukt", "belafspraak"); });
    });
  }
  function formHtml(knop, telVerplicht) {
    return '<form class="atc-fm" novalidate><input name="naam" autocomplete="name" placeholder="Uw naam" required>' +
      '<input name="telefoon" type="tel" autocomplete="tel" placeholder="Telefoonnummer' + (telVerplicht ? "" : " (mag leeg)") + '"' + (telVerplicht ? " required" : "") + '>' +
      '<input name="email" type="email" autocomplete="email" placeholder="E-mailadres" required>' +
      '<input name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;width:1px" aria-hidden="true">' +
      '<p class="atc-fout" hidden></p><button type="submit" class="atc-go">' + knop + '</button>' +
      '<div class="atc-klein" style="margin-top:6px">We gebruiken dit alleen om contact op te nemen. <a href="/privacy.html">Privacy</a></div></form>';
  }
  function koppelForm(k, extra) {
    var f = k.querySelector("form"), fout = f.querySelector(".atc-fout"), go = f.querySelector(".atc-go");
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var d = {}; [].forEach.call(f.elements, function (x) { if (x.name) d[x.name] = x.value.trim(); });
      var x = extra();
      if (!d.naam || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email) || (x.soort === "bel" && d.telefoon.replace(/\D/g, "").length < 9)) {
        fout.textContent = x.soort === "bel" ? "Vul uw naam, telefoonnummer en e-mailadres in." : "Vul uw naam en e-mailadres in."; fout.hidden = false; return;
      }
      fout.hidden = true; go.disabled = true; go.textContent = "Versturen...";
      var gesprek = hist.map(function (h) { return "Bezoeker: " + h.v + "\nAssistent: " + h.a; }).join("\n").slice(-1800);
      var body = {
        naam: d.naam, bedrijf: naam || slug, email: d.email, telefoon: d.telefoon, website: d.website,
        branche: (as && as.getAttribute("data-b")) || (site ? "website" : "aitool"),
        pakket: (x.soort === "bel" ? "Terugbellen" : x.pakket) + " (chat)",
        taak: (test ? "[TEST] " : "") + (x.soort === "bel" ? "Terugbelverzoek" : "Demo-aanvraag " + x.pakket) + " via chat op toolmatch.nl" + location.pathname + (utm ? " (bron " + utm.slice(0, 30) + ")" : "") + (gesprek ? "\n\nGesprek:\n" + gesprek : ""),
        software: ""
      };
      fetch(KT + "aanvraag", { method: "POST", credentials: "omit", headers: { "Content-Type": "text/plain" }, body: JSON.stringify(body) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); })
        .then(function () {
          meet(x.soort === "bel" ? "chat-terugbel" : "chat-aanvraag", x.soort === "bel" ? "" : x.pakket.toLowerCase());
          k.remove();
          zeg("bot", x.soort === "bel" ?
            "Dank u wel, " + d.naam.split(" ")[0] + ". Dave belt u binnen één werkdag." :
            "Dank u wel, " + d.naam.split(" ")[0] + ". Uw aanvraag voor " + x.pakket + " is binnen. Binnen 48 uur heeft u uw demo, per mail op " + d.email + ".");
        })
        .catch(function () { fout.textContent = "Versturen lukte niet. Probeer het zo nog eens, of mail naar info@toolmatch.nl."; fout.hidden = false; go.disabled = false; go.textContent = "Opnieuw proberen"; meet("chat-mislukt", "aanvraag"); });
    });
  }

  var BESTEL = /\b(bestel|bestellen|afnemen|aanschaffen|kopen|aanmelden)\b/i;
  var BEL = /\b(bel|bellen|terugbellen|telefonisch)\b/i;
  function vraag(t) {
    t = String(t || "").trim().slice(0, 300);
    if (!t || bezig) return;
    inp.value = ""; zeg("ik", t);
    meet("chat-vraag", String(hist.length + 1));
    if (BESTEL.test(t) && !/\?/.test(t)) { hist.push({ v: t, a: "(bestelkaart getoond)" }); return bestel(); }
    if (BEL.test(t) && /\b(mij|me|ons)\b/i.test(t)) { if (alg) { hist.push({ v: t, a: "(vraag aan Dave getoond)" }); return mailDave(t); } hist.push({ v: t, a: "(belafspraak-planner getoond)" }); return bel(); }
    if (/garantie|geld terug|geld-terug|niet goed,? geld/i.test(t)) { zeg("bot", GARANTIE); hist.push({ v: t, a: GARANTIE }); return; }
    bezig = true; sendBtn.disabled = true;
    var d = dots();
    var h = hist.slice(-2).map(function (x) { return "Bezoeker: " + x.v.slice(0, 160) + "\nAssistent: " + x.a.slice(0, 260); }).join("\n");
    var staart = (h ? "\n\nEerdere berichten:\n" + h : "") + "\n\nVraag van de bezoeker: " + t;
    var invoer = (CTX.slice(0, Math.max(1200, 2750 - staart.length)) + staart).slice(0, 2780);
    var ctl = window.AbortController ? new AbortController() : null, tm = setTimeout(function () { if (ctl) ctl.abort(); }, 30000);
    fetch(API, { method: "POST", credentials: "omit", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ modus: "chat", invoer: invoer, pagina: location.pathname, bron: ("chat-" + utm).slice(0, 60), test: test ? 1 : 0, branche: "chat-popup" }), signal: ctl ? ctl.signal : undefined })
      .then(function (r) { return r.json(); })
      .then(function (r) {
        d.remove();
        if (r && r.ok && r.tekst) { var a = String(r.tekst).replace(/\*\*/g, "").trim(); antwoord(a); hist.push({ v: t, a: a }); return; }
        if (r && r.fout === "limiet") { zeg("bot", "Ik kan even geen nieuwe vragen aannemen. Dave helpt u graag zelf verder."); meet("chat-mislukt", "limiet"); return mailDave(t); }
        throw new Error("fout");
      })
      .catch(function (er) {
        if (d.parentNode) d.remove();
        meet("chat-mislukt", er && er.name === "AbortError" ? "timeout" : "netwerk");
        zeg("bot", "Dat lukt me nu even niet. Dave beantwoordt uw vraag graag zelf.");
        mailDave(t);
      })
      .then(function () { clearTimeout(tm); bezig = false; sendBtn.disabled = false; });
  }

  // AI-antwoord tonen; zinnen die naar een knop verwijzen ("via de knop Bel mij terug") worden een echte knop onder het antwoord
  function antwoord(a) {
    var zinnen = a.match(/[^.!?]+[.!?]*/g) || [a], rest = [], bel = false, best = false;
    zinnen.forEach(function (z) {
      if (/bel mij terug|belafspraak|vraag het dave/i.test(z)) { bel = true; return; }
      if (/knop ik wil bestellen|via de knop ik wil/i.test(z)) { best = true; return; }
      if (/(heeft u|hebt u) (verder )?(nog )?(andere )?vragen/i.test(z)) return;
      rest.push(z.trim());
    });
    var tekst = rest.join(" ").trim();
    if (tekst.length < 40) tekst = bel ? (tekst ? tekst + " " : "") + "Dave komt hier graag zelf op terug." : a;
    zeg("bot", tekst);
    if (bel || best) blok((best ? '<button type="button" class="atc-go" data-a="bestel">Ik wil bestellen</button>' : "") +
      (bel ? '<button type="button" class="atc-go' + (best ? ' atc-licht' : '') + '" data-a="mail">Stel uw vraag aan Dave</button>' : ""));
  }

  function actie(a) {
    if (a === "prijs") { zeg("ik", "Wat kost dit?"); meet("chat-chip", "prijs"); return prijs(); }
    if (a === "verder") { zeg("ik", "Hoe gaat het verder?"); meet("chat-chip", "verder"); zeg("bot", VERDER); return; }
    if (a === "bestel") { if (site && naarJa()) return; if (site) return bestel(true); zeg("ik", "Ik wil bestellen"); return bestel(); }
    if (a === "bel") { if (alg) return actie("mail"); zeg("ik", "Plan een belafspraak"); meet("chat-chip", "bel"); return bel(); }
    if (a === "mail") { zeg("ik", "Vraag het Dave"); meet("chat-chip", "mail"); var lv = hist.length ? hist[hist.length - 1].v : ""; return mailDave(lv); }
  }

  root.addEventListener("click", function (ev) {
    var t = ev.target;
    if (t.closest(".atc-x")) { ev.stopPropagation(); return sluit(); }
    if (t.closest("[data-a='naar-bestel']")) { meet("chat-bestel-klik", "website"); return; }
    var ch = t.closest("button[data-a]");
    if (root.querySelector(".atc-t")) { paneel(); if (ch) actie(ch.getAttribute("data-a")); return; }
    if (ch) actie(ch.getAttribute("data-a"));
  });
  root.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape") return sluit();
    if ((ev.key === "Enter" || ev.key === " ") && ev.target.classList && ev.target.classList.contains("atc-t")) { ev.preventDefault(); paneel(); }
  });

  window.__atmChatToon = teaser; // testhaak
  if (get(KEY) === "dicht") return;
  // 5 s na laden; staat de cookiemelding nog open, dan wachten tot die weg is (max. 15 s, daarna erboven)
  var start = Date.now();
  var wacht = function () {
    var w = Date.now() - start;
    if ((w >= (alg ? 12000 : 5000) && !cons()) || w >= (alg ? 25000 : 15000)) return teaser();
    setTimeout(wacht, 500);
  };
  setTimeout(wacht, alg ? 12000 : 5000);
})();
