/* ToolMatch – AI-assistent voor je website (widget v1).
   Plaatsen: <script src="https://toolmatch.nl/assistent/w.js" data-id="JOUWCODE" async></script>
   Alles zit in een eigen shadow-root, zodat de stijl van de site er niet aan komt en andersom. */
(function () {
  var me = document.currentScript || document.querySelector('script[src*="/assistent/w.js"]');
  if (!me || window.__atmAssistent) return;
  window.__atmAssistent = 1;
  var ID = (me.getAttribute("data-id") || "").toLowerCase(), API = me.getAttribute("data-api") || "https://assistent.aitoolmatch.nl";
  var OPEN = me.getAttribute("data-open") === "1", VB = me.getAttribute("data-voorbeeld") === "1";
  if (!/^[a-f0-9]{10}$/.test(ID)) return;
  var ss = window.sessionStorage, K = "atma_" + ID;
  var get = function (k) { try { return JSON.parse(ss.getItem(K + k)); } catch (e) { return null; } };
  var put = function (k, v) { try { ss.setItem(K + k, JSON.stringify(v)); } catch (e) {} };
  var gid = get("g"); if (!gid) { gid = ""; for (var i = 0; i < 16; i++) gid += "0123456789abcdef"[Math.floor(Math.random() * 16)]; put("g", gid); }
  var post = function (pad, body) { return fetch(API + pad, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body), credentials: "omit" }).then(function (r) { return r.json(); }); };

  fetch(API + "/c/" + ID, { credentials: "omit" }).then(function (r) { return r.json(); }).then(function (c) { if (c && c.ok) bouw(c); }).catch(function () {});

  function licht(hex) { var r = parseInt(hex.slice(1, 3), 16), g = parseInt(hex.slice(3, 5), 16), b = parseInt(hex.slice(5, 7), 16); return (0.299 * r + 0.587 * g + 0.114 * b) > 165; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function linkify(s) { return esc(s).replace(/(https?:\/\/[^\s<]+[^\s<.,;:!?)])/g, '<a href="$1" target="_blank" rel="noopener">$1</a>').replace(/\n/g, "<br>"); }

  function bouw(c) {
    var en = c.taal === "en", u = c.vorm === "u";
    var T = en ? { titel: "AI assistant", ai: "You're chatting with an AI assistant. It only uses information from this website.", plh: "Type your question…", stuur: "Send", open: "Ask a question", sluit: "Close", denk: "Thinking…", lead: "Leave your details and we'll get back to you.", naam: "Name", contact: "E-mail or phone", ok: "Thanks! We'll be in touch soon.", verzend: "Send", fout: "Something went wrong. Please try again in a moment.", bron: "From:", merk: "AI assistant by ToolMatch" }
      : { titel: "AI-assistent", ai: u ? "U chat met een AI-assistent. Die gebruikt alleen informatie van deze website." : "Je chat met een AI-assistent. Die gebruikt alleen informatie van deze website.", plh: u ? "Stel uw vraag…" : "Stel je vraag…", stuur: "Versturen", open: "Stel een vraag", sluit: "Sluiten", denk: "Even kijken…", lead: u ? "Laat uw gegevens achter, dan nemen we contact met u op." : "Laat je gegevens achter, dan nemen we contact met je op.", naam: "Naam", contact: "E-mail of telefoon", ok: u ? "Dank u! We nemen snel contact met u op." : "Dank je! We nemen snel contact met je op.", verzend: "Versturen", fout: "Er ging iets mis. Probeer het zo nog eens.", bron: "Uit:", merk: "AI-assistent van ToolMatch" };
    var kl = /^#[0-9a-f]{6}$/i.test(c.kleur) ? c.kleur : "#1d7a3a", op = licht(kl) ? "#111" : "#fff";
    var host = document.createElement("div"); host.id = "atm-assistent"; host.style.cssText = "position:fixed;z-index:2147483000;bottom:0;right:0;width:0;height:0";
    document.body.appendChild(host);
    var root = host.attachShadow ? host.attachShadow({ mode: "open" }) : host;
    root.innerHTML = '<style>' +
      ':host{all:initial}*{box-sizing:border-box;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,Helvetica,Arial,sans-serif}' +
      '.knop{position:fixed;right:20px;bottom:20px;height:56px;min-width:56px;border-radius:28px;border:0;background:' + kl + ';color:' + op + ';display:flex;align-items:center;gap:8px;padding:0 18px 0 16px;cursor:pointer;box-shadow:0 8px 24px rgba(0,0,0,.18),0 2px 6px rgba(0,0,0,.12);font-size:15px;font-weight:600;transition:transform .2s ease,box-shadow .2s ease}' +
      '.knop:hover{transform:translateY(-2px);box-shadow:0 12px 28px rgba(0,0,0,.22)}.knop svg{width:24px;height:24px;flex:none}.knop:focus-visible,button:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid ' + kl + ';outline-offset:2px}' +
      '.paneel{position:fixed;right:20px;bottom:88px;width:380px;max-width:calc(100vw - 24px);height:600px;max-height:calc(100vh - 110px);background:#fff;border-radius:18px;box-shadow:0 24px 60px rgba(0,0,0,.22),0 4px 12px rgba(0,0,0,.08);display:flex;flex-direction:column;overflow:hidden;opacity:0;transform:translateY(12px) scale(.98);pointer-events:none;transition:opacity .22s ease,transform .22s ease;color:#1a1a1a}' +
      '.paneel.open{opacity:1;transform:none;pointer-events:auto}' +
      '.kop{background:' + kl + ';color:' + op + ';padding:14px 14px 14px 16px;display:flex;align-items:center;gap:12px}.kop .logo{width:38px;height:38px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;overflow:hidden;flex:none}.kop .logo img{max-width:30px;max-height:30px;object-fit:contain}' +
      '.kop b{display:block;font-size:15px;line-height:1.2}.kop small{display:block;font-size:12px;opacity:.85;margin-top:2px}.kop .x{margin-left:auto;background:transparent;border:0;color:inherit;cursor:pointer;width:34px;height:34px;border-radius:50%;font-size:22px;line-height:1}.kop .x:hover{background:rgba(255,255,255,.15)}' +
      '.ai{font-size:11.5px;color:#666;background:#f6f6f4;padding:7px 14px;border-bottom:1px solid #eee;line-height:1.35}' +
      '.lijst{flex:1;overflow-y:auto;padding:16px 14px 8px;display:flex;flex-direction:column;gap:10px;background:#fafaf9;scroll-behavior:smooth}' +
      '.m{max-width:86%;padding:10px 13px;border-radius:16px;font-size:14.5px;line-height:1.45;word-wrap:break-word;white-space:normal;animation:in .2s ease}.m.a{background:#fff;border:1px solid #ececec;border-bottom-left-radius:5px;align-self:flex-start}.m.v{background:' + kl + ';color:' + op + ';border-bottom-right-radius:5px;align-self:flex-end}.m a{color:inherit;text-decoration:underline}' +
      '.bron{font-size:11.5px;color:#777;margin-top:6px}.bron a{color:#555}' +
      '@keyframes in{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}' +
      '.denk span{display:inline-block;width:6px;height:6px;border-radius:50%;background:#bbb;margin-right:4px;animation:d 1.2s infinite}.denk span:nth-child(2){animation-delay:.15s}.denk span:nth-child(3){animation-delay:.3s}@keyframes d{0%,60%,100%{opacity:.3}30%{opacity:1}}' +
      '.chips{display:flex;flex-wrap:wrap;gap:6px;padding:0 14px 10px;background:#fafaf9}.chip{border:1px solid ' + kl + ';color:#1a1a1a;background:#fff;border-radius:16px;padding:6px 11px;font-size:13px;cursor:pointer;text-align:left}.chip:hover{background:#f3f3f1}' +
      '.invoer{display:flex;gap:8px;padding:10px;border-top:1px solid #eee;background:#fff}.invoer textarea{flex:1;resize:none;border:1px solid #ddd;border-radius:12px;padding:10px 12px;font-size:15px;max-height:110px;min-height:42px;line-height:1.35;color:#1a1a1a;background:#fff}' +
      '.invoer button{border:0;background:' + kl + ';color:' + op + ';border-radius:12px;width:44px;cursor:pointer;flex:none;display:flex;align-items:center;justify-content:center}.invoer button:disabled{opacity:.5;cursor:default}.invoer svg{width:20px;height:20px}' +
      '.lead{background:#fff;border:1px solid #ececec;border-radius:14px;padding:12px;align-self:stretch;font-size:13.5px}.lead input{display:block;width:100%;border:1px solid #ddd;border-radius:10px;padding:9px 11px;font-size:14.5px;margin-top:7px;color:#1a1a1a;background:#fff}.lead button{margin-top:9px;width:100%;border:0;border-radius:10px;padding:10px;background:' + kl + ';color:' + op + ';font-weight:600;font-size:14px;cursor:pointer}' +
      '.merk{text-align:center;font-size:11px;padding:0 0 8px;background:#fff}.merk a{color:#999;text-decoration:none}.merk a:hover{color:#555}' +
      '@media (max-width:520px){.paneel{right:0;bottom:0;width:100vw;max-width:100vw;height:100%;max-height:100%;border-radius:0}.knop{right:16px;bottom:16px}.knop .t{display:none}.knop{padding:0 16px}}' +
      '@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}' +
      '</style>' +
      '<button class="knop" aria-haspopup="dialog" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg><span class="t">' + esc(T.open) + '</span></button>' +
      '<div class="paneel" role="dialog" aria-label="' + esc(T.titel + " " + c.naam) + '">' +
      '<div class="kop"><div class="logo">' + (c.logo ? '<img alt="" src="' + esc(c.logo) + '">' : '') + '</div><div><b>' + esc(c.naam) + '</b><small>' + esc(T.titel) + '</small></div><button class="x" aria-label="' + esc(T.sluit) + '">×</button></div>' +
      '<div class="ai">' + esc(T.ai) + '</div>' +
      '<div class="lijst" aria-live="polite"></div><div class="chips"></div>' +
      '<form class="invoer"><textarea rows="1" maxlength="500" aria-label="' + esc(T.plh) + '" placeholder="' + esc(T.plh) + '"></textarea><button type="submit" aria-label="' + esc(T.stuur) + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button></form>' +
      (c.merk ? '<div class="merk"><a href="https://toolmatch.nl/' + (en ? "en/assistant/" : "assistent/") + '?utm_source=widget&utm_medium=' + encodeURIComponent(location.hostname) + '" target="_blank" rel="noopener">' + esc(T.merk) + '</a></div>' : '') +
      '</div>';
    var $ = function (s) { return root.querySelector(s); };
    var knop = $(".knop"), paneel = $(".paneel"), lijst = $(".lijst"), chips = $(".chips"), form = $(".invoer"), ta = $("textarea"), stuurKnop = $(".invoer button");
    var logoImg = $(".kop img"); if (logoImg) logoImg.onerror = function () { logoImg.remove(); };
    var hist = get("h") || [], bezig = false, leadGetoond = get("l");

    function bericht(rol, tekst, bronnen, bewaar) {
      var d = document.createElement("div"); d.className = "m " + rol; d.innerHTML = linkify(tekst);
      if (bronnen && bronnen.length) { var b = document.createElement("div"); b.className = "bron"; b.innerHTML = esc(T.bron) + " " + bronnen.slice(0, 2).map(function (x) { return '<a href="' + esc(x.url) + '" target="_blank" rel="noopener">' + esc((x.titel || x.url).split(/\s[|\-–—]\s/)[0].slice(0, 40)) + "</a>"; }).join(", "); d.appendChild(b); }
      lijst.appendChild(d); lijst.scrollTop = lijst.scrollHeight;
      if (bewaar !== false) { hist.push({ r: rol, t: tekst, b: bronnen || [] }); put("h", hist.slice(-30)); }
    }
    function leadForm(vraag) {
      if (leadGetoond === "ok") return;
      var f = document.createElement("form"); f.className = "lead";
      f.innerHTML = esc(T.lead) + '<input name="n" autocomplete="name" placeholder="' + esc(T.naam) + '"><input name="c" required autocomplete="email" placeholder="' + esc(T.contact) + '"><button type="submit">' + esc(T.verzend) + "</button>";
      f.onsubmit = function (e) {
        e.preventDefault(); var c2 = f.c.value.trim(); if (c2.length < 6) { f.c.focus(); return; }
        f.querySelector("button").disabled = true;
        post("/lead", { b: ID, g: gid, naam: f.n.value.trim(), contact: c2, vraag: vraag }).then(function (r) { if (r && r.ok) { f.outerHTML = '<div class="m a">' + esc(T.ok) + "</div>"; leadGetoond = "ok"; put("l", "ok"); } else { f.querySelector("button").disabled = false; } }).catch(function () { f.querySelector("button").disabled = false; });
      };
      lijst.appendChild(f); lijst.scrollTop = lijst.scrollHeight;
    }
    function toonChips() { chips.innerHTML = ""; if (hist.some(function (h) { return h.r === "v"; })) return; (c.chips || []).forEach(function (q) { var b = document.createElement("button"); b.className = "chip"; b.type = "button"; b.textContent = q; b.onclick = function () { vraag(q); }; chips.appendChild(b); }); }
    function vraag(q) {
      q = String(q || "").trim(); if (!q || bezig) return;
      bezig = true; stuurKnop.disabled = true; chips.innerHTML = "";
      bericht("v", q);
      var w = document.createElement("div"); w.className = "m a denk"; w.setAttribute("aria-label", T.denk); w.innerHTML = "<span></span><span></span><span></span>"; lijst.appendChild(w); lijst.scrollTop = lijst.scrollHeight;
      post("/vraag", { b: ID, g: gid, v: q, p: location.pathname }).then(function (r) {
        w.remove();
        if (!r || !r.ok) { bericht("a", T.fout, null, false); return; }
        bericht("a", r.a, r.bronnen);
        if (r.lead) leadForm(q);
        meet("vraag", r.lead ? "onbekend" : "ok");
      }).catch(function () { w.remove(); bericht("a", T.fout, null, false); })
        .then(function () { bezig = false; stuurKnop.disabled = false; if (window.matchMedia("(pointer:fine)").matches) ta.focus(); });
    }
    function meet(st, x) { try { if (VB && window.ktStap) window.ktStap("assistent-" + st, x || ""); } catch (e) {} }
    function open(ja) {
      paneel.classList.toggle("open", ja); knop.setAttribute("aria-expanded", ja ? "true" : "false"); put("o", ja ? 1 : 0);
      if (ja) { if (!lijst.children.length) { if (!hist.length) bericht("a", c.begroeting || T.open, null, false); hist.forEach(function (h) { bericht(h.r, h.t, h.b, false); }); toonChips(); } setTimeout(function () { if (window.matchMedia("(pointer:fine)").matches) ta.focus(); }, 60); meet("open"); }
    }
    knop.onclick = function () { open(!paneel.classList.contains("open")); };
    $(".x").onclick = function () { open(false); knop.focus(); };
    root.addEventListener("keydown", function (e) { if (e.key === "Escape" && paneel.classList.contains("open")) { open(false); knop.focus(); } });
    form.onsubmit = function (e) { e.preventDefault(); var q = ta.value; ta.value = ""; ta.style.height = ""; vraag(q); };
    ta.addEventListener("keydown", function (e) { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); form.onsubmit(e); } });
    ta.addEventListener("input", function () { ta.style.height = "auto"; ta.style.height = Math.min(ta.scrollHeight, 110) + "px"; });
    window.atmAssistent = { open: function () { open(true); }, vraag: function (q) { open(true); vraag(q); } };
    if (OPEN || get("o") === 1) open(true);
  }
})();
