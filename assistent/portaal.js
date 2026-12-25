/* Portaal AI-assistent (NL + EN), v1 12-12-2026. Inloggen met een link per mail; sessie in localStorage. */
(function () {
  var API = "https://assistent.aitoolmatch.nl/portaal/";
  var EN = document.documentElement.lang === "en";
  var app = document.getElementById("portaal"); if (!app) return;
  var ls = window.localStorage, SK = "atm_portaal";
  var ses = null; try { ses = ls.getItem(SK); } catch (e) {}
  var T = EN ? {
    inTitel: "Log in to your AI assistant", inTekst: "Enter the e-mail address you ordered with. We'll send you a login link.", mail: "E-mail address", stuur: "Send login link", verstuurd: "Check your inbox. If this address belongs to an assistant, you'll have a login link within a minute.",
    bezig: "One moment…", verlopen: "This login link has expired or was already used. Request a new one below.", uit: "Log out", fout: "Something went wrong. Please try again.",
    proef: "Free trial until", actief: "Active", besteld: "Ordered", live: "Live on your website since", nietLive: "Not seen on your website yet", code: "Paste this line just before </body> on every page of your website:", kopieer: "Copy code", gekopieerd: "Copied", bouwer: "Send to my web developer",
    gesprekken: "Conversations this month", beantwoord: "Answered by the assistant", leadsT: "Visitors who left details", open: "Questions it couldn't answer", openLeeg: "None right now. Nice!", antwoordPlh: "Type the answer the assistant should give…", opslaan: "Save as fixed answer", negeer: "Ignore",
    vast: "Fixed answers", vastLeeg: "No fixed answers yet.", vraagPlh: "Question, e.g. Do you deliver on Saturdays?", nieuw: "Add", weg: "Remove", leads: "Latest leads", leadsLeeg: "No leads yet.",
    gesprekkenTitel: "Conversations", laad: "Show conversations", meer: "Show more", geen: "No conversations yet.", groet: "Greeting", groetOpslaan: "Save greeting", opgeslagen: "Saved",
    lees: "Re-read website", leest: "Reading…", gelezen: function (n) { return n + " pages read"; }, paginas: "pages read", hulp: "Installation help",
    sys: [["WordPress", "Install the free plugin \"WPCode\" (Plugins → Add new), go to Code Snippets → Header & Footer, paste the line under Footer and save."], ["Shopify", "Online Store → Themes → ⋯ → Edit code → theme.liquid. Paste the line just above </body> and save."], ["Wix", "Settings → Custom code → Add code. Paste the line, choose All pages and Body - end, then apply."], ["Squarespace", "Settings → Advanced → Code injection → Footer. Paste the line and save."], ["Other", "Paste the line just before </body> in your site's template, or send it to your web developer with the button above."]],
    mailOnderwerp: "Please add our AI assistant to the website", mailTekst: "Hi,\n\nCould you add this line just before </body> on every page of our website?\n\n"
  } : {
    inTitel: "Inloggen bij je AI-assistent", inTekst: "Vul het e-mailadres in waarmee je bestelde. We sturen je een inloglink.", mail: "E-mailadres", stuur: "Stuur inloglink", verstuurd: "Kijk in je mail. Hoort dit adres bij een assistent, dan heb je binnen een minuut een inloglink.",
    bezig: "Even geduld…", verlopen: "Deze inloglink is verlopen of al gebruikt. Vraag hieronder een nieuwe aan.", uit: "Uitloggen", fout: "Er ging iets mis. Probeer het nog eens.",
    proef: "Gratis proefmaand tot", actief: "Actief", besteld: "Besteld", live: "Staat live op je website sinds", nietLive: "Nog niet op je website gezien", code: "Plak deze regel vlak voor </body> op elke pagina van je website:", kopieer: "Kopieer code", gekopieerd: "Gekopieerd", bouwer: "Stuur naar mijn webbouwer",
    gesprekken: "Gesprekken deze maand", beantwoord: "Beantwoord door de assistent", leadsT: "Bezoekers met gegevens", open: "Vragen die hij niet wist", openLeeg: "Op dit moment geen. Mooi zo!", antwoordPlh: "Typ het antwoord dat de assistent moet geven…", opslaan: "Opslaan als vast antwoord", negeer: "Negeren",
    vast: "Vaste antwoorden", vastLeeg: "Nog geen vaste antwoorden.", vraagPlh: "Vraag, bijv. Bezorgen jullie op zaterdag?", nieuw: "Toevoegen", weg: "Verwijderen", leads: "Laatste leads", leadsLeeg: "Nog geen leads.",
    gesprekkenTitel: "Gesprekken", laad: "Toon gesprekken", meer: "Toon meer", geen: "Nog geen gesprekken.", groet: "Begroeting", groetOpslaan: "Begroeting opslaan", opgeslagen: "Opgeslagen",
    lees: "Website opnieuw inlezen", leest: "Bezig met inlezen…", gelezen: function (n) { return n + " pagina's gelezen"; }, paginas: "pagina's gelezen", hulp: "Hulp bij plaatsen",
    sys: [["WordPress", "Installeer de gratis plugin \"WPCode\" (Plugins → Nieuwe plugin), ga naar Code Snippets → Header & Footer, plak de regel bij Footer en sla op."], ["Shopify", "Webwinkel → Thema's → ⋯ → Code bewerken → theme.liquid. Plak de regel vlak boven </body> en sla op."], ["Wix", "Instellingen → Aangepaste code → Code toevoegen. Plak de regel, kies Alle pagina's en Body - einde, en pas toe."], ["JouwWeb", "Instellingen → Geavanceerd → Extra code toevoegen in de body. Plak de regel en sla op."], ["Lightspeed", "Instellingen → Webwinkelinstellingen → Webwinkel­thema → Geavanceerd → Aangepaste code. Plak de regel in de body en sla op."], ["Anders", "Plak de regel vlak voor </body> in het sjabloon van je site, of stuur hem met de knop hierboven naar je webbouwer."]],
    mailOnderwerp: "Graag onze AI-assistent op de website zetten", mailTekst: "Hoi,\n\nKun je deze regel vlak voor </body> op elke pagina van onze website zetten?\n\n"
  };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  var datum = function (iso) { try { return new Date(iso).toLocaleDateString(EN ? "en-GB" : "nl-NL", { day: "numeric", month: "long", year: "numeric" }); } catch (e) { return iso; } };
  var post = function (pad, b) { return fetch(API + pad, { method: "POST", credentials: "omit", headers: { "Content-Type": "application/json" }, body: JSON.stringify(b) }).then(function (r) { return r.json().catch(function () { return { ok: false }; }); }); };

  function inlogScherm(melding) {
    app.innerHTML = '<div class="pt-kaart pt-in"><h1>' + esc(T.inTitel) + '</h1><p>' + esc(T.inTekst) + '</p>' + (melding ? '<p class="pt-let">' + esc(melding) + '</p>' : '') +
      '<form id="pt-in"><input type="email" required autocomplete="email" placeholder="' + esc(T.mail) + '" aria-label="' + esc(T.mail) + '"><button class="btn" type="submit">' + esc(T.stuur) + '</button></form><p class="pt-msg" role="status"></p></div>';
    var f = document.getElementById("pt-in");
    f.onsubmit = function (e) {
      e.preventDefault(); var m = f.querySelector("input").value.trim(); if (!m) return;
      f.querySelector("button").disabled = true; app.querySelector(".pt-msg").textContent = T.bezig;
      post("link", { email: m, taal: EN ? "en" : "nl" }).then(function (r) { app.querySelector(".pt-msg").textContent = r && r.ok ? T.verstuurd : T.fout; f.querySelector("button").disabled = false; });
    };
  }

  function laad() {
    app.innerHTML = '<p class="pt-laad">' + esc(T.bezig) + "</p>";
    post("data", { s: ses }).then(function (r) {
      if (!r || !r.ok) { try { ls.removeItem(SK); } catch (e) {} ses = null; inlogScherm(); return; }
      app.innerHTML = '<div class="pt-top"><span>' + esc(r.email) + '</span><button class="pt-link" id="pt-uit">' + esc(T.uit) + "</button></div>" + r.bots.map(botHtml).join("");
      document.getElementById("pt-uit").onclick = function () { post("uit", { s: ses }); try { ls.removeItem(SK); } catch (e) {} ses = null; inlogScherm(); };
      r.bots.forEach(koppel);
    });
  }

  function code(id) { return '<script src="https://toolmatch.nl/assistent/w.js" data-id="' + id + '" async></' + 'script>'; }

  function botHtml(b) {
    var pct = b.gesprekken ? Math.round(b.beantwoord / b.gesprekken * 100) : 0;
    var status = b.status === "proef" && b.proef_tot ? T.proef + " " + datum(b.proef_tot) : b.status === "besteld" ? T.besteld : T.actief;
    return '<section class="pt-bot" data-bot="' + esc(b.id) + '" style="--k:' + esc(b.kleur || "#1d7a3a") + '">' +
      '<div class="pt-kop"><div><h1>' + esc(b.naam) + '</h1><p>' + esc(b.host) + " · " + esc(b.pakket.charAt(0).toUpperCase() + b.pakket.slice(1)) + " · " + esc(status) + "</p></div></div>" +
      '<div class="pt-kaart pt-live ' + (b.live_op ? "ja" : "nee") + '"><p><strong>' + (b.live_op ? "✓ " + esc(T.live) + " " + esc(datum(b.live_op)) : esc(T.nietLive)) + "</strong></p>" +
      '<p>' + esc(T.code) + '</p><pre class="pt-code">' + esc(code(b.id)) + '</pre><div class="pt-knoppen"><button class="btn sm" data-a="kopieer">' + esc(T.kopieer) + '</button><a class="btn ghost sm" href="mailto:?subject=' + encodeURIComponent(T.mailOnderwerp) + "&body=" + encodeURIComponent(T.mailTekst + code(b.id) + "\n\n" + (EN ? "Thanks!" : "Dank je!")) + '">' + esc(T.bouwer) + "</a></div>" +
      "<details><summary>" + esc(T.hulp) + "</summary>" + T.sys.map(function (x) { return "<p><strong>" + esc(x[0]) + ":</strong> " + esc(x[1]) + "</p>"; }).join("") + "</details></div>" +
      '<div class="pt-tegels"><div><b>' + b.gesprekken + "</b><span>" + esc(T.gesprekken) + " (max " + b.limiet + ")</span></div><div><b>" + pct + "%</b><span>" + esc(T.beantwoord) + "</span></div><div><b>" + b.leadsMaand + "</b><span>" + esc(T.leadsT) + "</span></div><div><b>" + b.paginas + "</b><span>" + esc(T.paginas) + "</span></div></div>" +
      '<div class="pt-kaart"><h2>' + esc(T.open) + "</h2>" + (b.open.length ? b.open.map(function (o) { return '<div class="pt-open" data-id="' + o.id + '"><p class="pt-v">' + esc(o.vraag) + '</p><textarea rows="2" placeholder="' + esc(T.antwoordPlh) + '"></textarea><div class="pt-knoppen"><button class="btn sm" data-a="vast-open">' + esc(T.opslaan) + '</button><button class="pt-link" data-a="negeer">' + esc(T.negeer) + "</button></div></div>"; }).join("") : "<p>" + esc(T.openLeeg) + "</p>") + "</div>" +
      '<div class="pt-kaart"><h2>' + esc(T.vast) + '</h2><div class="pt-vast">' + (b.vast.length ? b.vast.map(function (v) { return '<div class="pt-vrij" data-id="' + v.id + '"><p><strong>' + esc(v.vraag) + "</strong><br>" + esc(v.antwoord) + '</p><button class="pt-link" data-a="vast-weg">' + esc(T.weg) + "</button></div>"; }).join("") : "<p>" + esc(T.vastLeeg) + "</p>") + '</div><form class="pt-nieuw"><input required placeholder="' + esc(T.vraagPlh) + '"><textarea required rows="2" placeholder="' + esc(T.antwoordPlh) + '"></textarea><button class="btn sm" type="submit">' + esc(T.nieuw) + "</button></form></div>" +
      '<div class="pt-kaart"><h2>' + esc(T.leads) + "</h2>" + (b.leads.length ? '<ul class="pt-leads">' + b.leads.map(function (l) { return "<li><strong>" + esc(l.naam || "-") + "</strong> · " + esc(l.contact) + " · " + esc(datum(l.tijd)) + (l.vraag ? "<br><span>" + esc(l.vraag) + "</span>" : "") + "</li>"; }).join("") + "</ul>" : "<p>" + esc(T.leadsLeeg) + "</p>") + "</div>" +
      '<div class="pt-kaart"><h2>' + esc(T.gesprekkenTitel) + '</h2><div class="pt-gesprekken"></div><button class="btn ghost sm" data-a="gesprekken">' + esc(T.laad) + "</button></div>" +
      '<div class="pt-kaart"><h2>' + esc(T.groet) + '</h2><form class="pt-groet"><input maxlength="200" value="' + esc(b.begroeting || "") + '"><button class="btn ghost sm" type="submit">' + esc(T.groetOpslaan) + "</button></form>" +
      '<p class="pt-klein">' + (b.ingelezen_op ? esc(T.gelezen(b.paginas)) + " · " + esc(datum(b.ingelezen_op)) : "") + ' <button class="pt-link" data-a="lees">' + esc(T.lees) + "</button></p></div>" +
      "</section>";
  }

  function koppel(b) {
    var sec = app.querySelector('[data-bot="' + b.id + '"]'); if (!sec) return;
    var van = 0;
    sec.addEventListener("click", function (e) {
      var k = e.target.closest("[data-a]"); if (!k) return;
      var a = k.getAttribute("data-a");
      if (a === "kopieer") { try { navigator.clipboard.writeText(code(b.id)); k.textContent = T.gekopieerd; setTimeout(function () { k.textContent = T.kopieer; }, 1800); } catch (x) {} }
      if (a === "vast-open") { var o = k.closest(".pt-open"), ta = o.querySelector("textarea"); if (ta.value.trim().length < 2) { ta.focus(); return; } k.disabled = true; post("vast", { s: ses, bot: b.id, vraag: o.querySelector(".pt-v").textContent, antwoord: ta.value.trim(), bericht: o.getAttribute("data-id") }).then(function (r) { if (r && r.ok) laad(); else { k.disabled = false; alertje(k, T.fout); } }); }
      if (a === "negeer") { var o2 = k.closest(".pt-open"); post("negeer", { s: ses, bot: b.id, bericht: o2.getAttribute("data-id") }).then(function () { o2.remove(); }); }
      if (a === "vast-weg") { var v = k.closest(".pt-vrij"); post("vast-weg", { s: ses, bot: b.id, id: v.getAttribute("data-id") }).then(function () { v.remove(); }); }
      if (a === "gesprekken") { k.disabled = true; post("gesprekken", { s: ses, bot: b.id, van: van }).then(function (r) { k.disabled = false; var box = sec.querySelector(".pt-gesprekken"); if (!r || !r.ok) return; if (!r.gesprekken.length && !van) box.innerHTML = "<p>" + esc(T.geen) + "</p>"; box.insertAdjacentHTML("beforeend", r.gesprekken.map(function (g) { return '<details class="pt-g"><summary>' + esc(datum(g.begin)) + " · " + (g.berichten / 2) + (EN ? " questions" : " vragen") + (g.lead ? " · lead" : "") + (g.open ? " · " + (EN ? "open" : "open vraag") : "") + "</summary>" + g.m.map(function (m) { return '<p class="pt-m ' + m.r + '">' + esc(m.t) + "</p>"; }).join("") + "</details>"; }).join("")); van += r.gesprekken.length; k.textContent = T.meer; if (r.gesprekken.length < 30) k.hidden = true; }); }
      if (a === "lees") { k.disabled = true; k.textContent = T.leest; var ronde = function (start, n) { post("lees", { s: ses, bot: b.id, start: start ? 1 : 0 }).then(function (r) { if (r && r.ok && !r.klaar && n < 15) ronde(false, n + 1); else { k.textContent = T.opgeslagen; setTimeout(laad, 1200); } }); }; ronde(true, 0); }
    });
    var nf = sec.querySelector(".pt-nieuw");
    nf.onsubmit = function (e) { e.preventDefault(); var q = nf.querySelector("input").value.trim(), an = nf.querySelector("textarea").value.trim(); if (q.length < 4 || an.length < 2) return; nf.querySelector("button").disabled = true; post("vast", { s: ses, bot: b.id, vraag: q, antwoord: an }).then(function (r) { if (r && r.ok) laad(); else { nf.querySelector("button").disabled = false; alertje(nf.querySelector("button"), T.fout); } }); };
    var gf = sec.querySelector(".pt-groet");
    gf.onsubmit = function (e) { e.preventDefault(); post("begroeting", { s: ses, bot: b.id, tekst: gf.querySelector("input").value.trim() }).then(function (r) { alertje(gf.querySelector("button"), r && r.ok ? T.opgeslagen : T.fout); }); };
  }
  function alertje(el, t) { var o = el.textContent; el.textContent = t; setTimeout(function () { el.textContent = o; }, 1800); }

  var m = location.hash.match(/t=([a-f0-9]{40})/);
  if (m) {
    history.replaceState(null, "", location.pathname);
    app.innerHTML = '<p class="pt-laad">' + esc(T.bezig) + "</p>";
    post("in", { t: m[1] }).then(function (r) { if (r && r.ok) { ses = r.s; try { ls.setItem(SK, ses); } catch (e) {} laad(); } else inlogScherm(T.verlopen); });
  } else if (ses) laad(); else inlogScherm();
})();
