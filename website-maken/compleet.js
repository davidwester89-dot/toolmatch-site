// Compleet voorbeeld: de website uit de websitemaker als werkende site met meerdere pagina's, klikbaar menu,
// contactformulier en (als extra) een chatbot en offertetool die het bedrijf al kennen.
// Draait in een afgeschermd frame (alleen scripts); vragen aan de AI lopen via deze pagina naar Worker atm-demo. Niets wordt bewaard.
window.WMCompleet = (() => {
if (typeof WMSite === "undefined") return null;
const API = "https://tool.aitoolmatch.nl/";
const esc = WMSite.esc;
let actief = null, laatst = 0;
const kort = (s, n) => { s = String(s || "").replace(/\s+/g, " ").trim(); return s.length > n ? s.slice(0, n - 1).replace(/\s+\S*$/, "") + "…" : s; };

const CSS = (k, a, z) => `
[hidden]{display:none!important}[data-ga]{cursor:pointer}.btn{cursor:pointer;border:0;font-family:inherit}
.l{cursor:pointer}nav a{padding:6px 0;border-bottom:2px solid transparent}nav a.on{border-bottom-color:${a}}nav a:focus-visible,.btn:focus-visible,[data-ga]:focus-visible{outline:2px solid ${a};outline-offset:3px}
.n{position:sticky;top:0;z-index:30}.mb{display:none}
.ph{background:${k};color:#fff}.ph .w{padding:46px 28px}.ph h1{font-size:36px}.ph p{opacity:.92;margin-top:10px;max-width:36em;font-size:16.5px}
.d[data-ga]{transition:transform .15s,box-shadow .15s}.d[data-ga]:hover{transform:translateY(-2px);box-shadow:0 8px 22px rgba(0,0,0,.08)}.d .meer{display:block;margin-top:10px;font-size:13.5px;font-weight:700;color:${k}}
.dl{display:grid;gap:14px}.dr p.pr{margin-top:10px;font-weight:600;color:${k};font-size:14.5px}.dr{display:grid;grid-template-columns:1fr auto;gap:22px;align-items:center;border:1px solid #e8e8e8;border-left:4px solid ${a};border-radius:12px;padding:22px 24px;background:#fff;scroll-margin-top:96px}.dr h2{font-size:21px;color:${k};margin:0 0 6px}.dr p{color:#5a6472;font-size:15px;max-width:40em}
.cg2{display:grid;grid-template-columns:1fr 1.15fr;gap:40px;align-items:start}.cg2 .cb{grid-template-columns:1fr}
.fm{display:grid;gap:12px}.fm label{font-weight:600;font-size:14px;color:${k};display:grid;gap:5px}.fm input,.fm textarea{font:inherit;font-size:15px;font-weight:400;color:#1a2230;padding:11px 12px;border:1px solid #d5d9df;border-radius:8px;width:100%;background:#fff}.fm textarea{min-height:130px;resize:vertical}.fm input:focus,.fm textarea:focus{outline:2px solid ${a};outline-offset:1px}.fm .btn{justify-self:start}.fm .btn[disabled]{opacity:.6;cursor:default}
.uit{background:${z};border-radius:12px;padding:18px 20px;font-size:15px;white-space:pre-wrap}.fout{color:#b42318;font-size:14px;font-weight:600}
.vb{border:1px dashed #b9c0c9;border-radius:10px;padding:10px 13px;font-size:13.5px;color:#5a6472}.vb b{color:#1a2230}
.cb-k{position:fixed;right:20px;bottom:20px;z-index:50;display:flex;align-items:center;gap:9px;background:${a};color:#fff;border:0;border-radius:99px;padding:13px 18px;font:700 14.5px inherit;font-family:inherit;cursor:pointer;box-shadow:0 8px 24px rgba(0,0,0,.25)}.cb-k svg{width:20px;height:20px;flex:none}
.cb-p{position:fixed;right:20px;bottom:20px;z-index:51;width:360px;max-width:calc(100vw - 24px);height:500px;max-height:calc(100vh - 32px);background:#fff;border-radius:16px;box-shadow:0 14px 44px rgba(0,0,0,.3);display:flex;flex-direction:column;overflow:hidden}
.cb-h{background:${k};color:#fff;padding:14px 16px;display:flex;align-items:center;gap:10px}.cb-h div{flex:1;min-width:0}.cb-h b{display:block;font-size:15px}.cb-h span{font-size:12.5px;opacity:.85;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.cb-x{background:none;border:0;color:#fff;font-size:18px;cursor:pointer;padding:4px 6px}
.cb-m{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:9px;background:#f6f7f9}.cb-b{max-width:86%;padding:10px 13px;border-radius:14px;font-size:14.5px;line-height:1.45;white-space:pre-wrap;overflow-wrap:anywhere}.cb-b.a{background:#fff;border:1px solid #e6e8ec;align-self:flex-start;border-bottom-left-radius:4px}.cb-b.v{background:${k};color:#fff;align-self:flex-end;border-bottom-right-radius:4px}.cb-b.t{color:#7a8492;font-style:italic}
.cb-s{display:flex;flex-wrap:wrap;gap:6px;padding:8px 12px 0;background:#f6f7f9}.cb-s button{background:#fff;border:1px solid ${k};color:${k};border-radius:99px;padding:6px 11px;font:600 12.5px inherit;font-family:inherit;cursor:pointer}
.cb-i{display:flex;gap:8px;padding:10px 12px 12px;background:#f6f7f9}.cb-i input{flex:1;min-width:0;font:inherit;font-size:14.5px;padding:10px 12px;border:1px solid #d5d9df;border-radius:99px}.cb-i button{background:${a};color:#fff;border:0;border-radius:99px;padding:0 15px;font:700 14px inherit;font-family:inherit;cursor:pointer}.cb-i button[disabled]{opacity:.55;cursor:default}
@media(max-width:640px){.n .w{gap:10px}.l img{max-width:60vw}.n .btn{display:none}.mb{display:block;flex:none;background:none;border:1px solid rgba(127,127,127,.45);border-radius:8px;width:40px;height:38px;font-size:19px;line-height:1;color:inherit;cursor:pointer}
nav{position:absolute;left:0;right:0;top:64px;background:#fff;color:${k};flex-direction:column;gap:0;padding:6px 18px 12px;box-shadow:0 12px 22px rgba(0,0,0,.14);white-space:normal}.n.open nav{display:flex}nav a{padding:12px 0;border-bottom:1px solid #eee;font-size:16px}nav a.on{border-bottom-color:${a}}
.ph .w{padding:30px 18px}.ph h1{font-size:27px}.dr{grid-template-columns:1fr;gap:14px;padding:18px}.cg2{grid-template-columns:1fr;gap:24px}.cb-k{right:14px;bottom:14px;padding:12px 15px}.cb-p{right:12px;bottom:12px;height:calc(100vh - 24px)}}`;

// Script dat in het frame draait. Formulieren werken via knoppen (een afgeschermd frame verstuurt geen formulieren).
const FRAME = () => {
  var D = window.__D, nr = 0, wacht = {}, hist = [], bezig = false;
  var $ = function (s) { return document.querySelector(s); }, $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  function ga(p, dienst) {
    $$("[data-p]").forEach(function (x) { x.hidden = x.getAttribute("data-p").split(" ").indexOf(p) < 0; });
    $$("nav a").forEach(function (x) { x.classList.toggle("on", x.getAttribute("data-ga") === p); });
    $(".n").classList.remove("open"); window.scrollTo(0, 0);
    if (dienst) {
      if (p === "offerte" && $("#of-t") && !$("#of-t").value) $("#of-t").value = "Ik wil graag een offerte voor " + dienst.charAt(0).toLowerCase() + dienst.slice(1) + ". ";
      if (p === "diensten") { var r = $$(".dr").filter(function (x) { return x.getAttribute("data-naam") === dienst; })[0]; if (r) r.scrollIntoView({block: "start"}); }
    }
  }
  function ai(soort, tekst, cb) {
    var id = ++nr; wacht[id] = cb; parent.postMessage({wm: "ai", id: id, soort: soort, tekst: tekst, hist: hist.slice(-4)}, "*");
    setTimeout(function () { if (wacht[id]) { delete wacht[id]; cb({ok: false}); } }, 40000);
  }
  window.addEventListener("message", function (e) {
    if (e.source !== parent) return; var m = e.data; if (!m || m.wm !== "ai-antw" || !wacht[m.id]) return;
    var cb = wacht[m.id]; delete wacht[m.id]; cb(m);
  });
  var FOUT = {limiet: "De assistent is nu vaak gebruikt. Probeer het over een uur opnieuw.", onderwerp: "Daar kan ik u niet mee helpen. Stel gerust een vraag over " + D.naam + "."};
  function bel(t, soort) { var b = document.createElement("div"); b.className = "cb-b " + soort; b.textContent = t; var m = $(".cb-m"); m.appendChild(b); m.scrollTop = m.scrollHeight; return b; }
  function vraag(t) {
    t = String(t || "").trim().slice(0, 300); if (!t || bezig) return;
    bezig = true; $(".cb-i button").disabled = true; $(".cb-s").hidden = true; $(".cb-i input").value = "";
    bel(t, "v"); var w = bel("Even kijken…", "a t");
    ai("chat", t, function (r) {
      w.className = "cb-b a"; w.textContent = r.ok ? r.tekst : (FOUT[r.fout] || "Dat lukte nu niet. Probeer het zo nog eens.");
      if (r.ok) hist.push({v: t, a: r.tekst});
      $(".cb-m").scrollTop = $(".cb-m").scrollHeight; bezig = false; $(".cb-i button").disabled = false;
    });
  }
  document.addEventListener("click", function (e) {
    var t = e.target.closest ? e.target : e.target.parentNode, x;
    if ((x = t.closest(".mb"))) { $(".n").classList.toggle("open"); return; }
    if ((x = t.closest("[data-ga]"))) { e.preventDefault(); ga(x.getAttribute("data-ga"), x.getAttribute("data-dienst")); return; }
    if (t.closest(".cb-k")) { $(".cb-p").hidden = false; $(".cb-k").hidden = true; $(".cb-i input").focus(); return; }
    if (t.closest(".cb-x")) { $(".cb-p").hidden = true; $(".cb-k").hidden = false; return; }
    if ((x = t.closest(".cb-s button"))) { vraag(x.textContent); return; }
    if (t.closest(".cb-i button")) { vraag($(".cb-i input").value); return; }
    if (t.closest("#ct-k")) {
      var f = $("#ct-f"), u = $("#ct-u");
      if ($("#ct-t").value.trim().length < 5) { u.hidden = false; u.className = "fout"; u.textContent = "Typ eerst uw bericht."; return; }
      f.hidden = true; u.hidden = false; u.className = "uit"; u.textContent = "Bedankt voor uw bericht" + ($("#ct-n").value.trim() ? ", " + $("#ct-n").value.trim() : "") + ". We nemen zo snel mogelijk contact met u op."; $("#ct-v").hidden = false; return;
    }
    if (t.closest("#of-k")) {
      var k = $("#of-k"), o = $("#of-u"), tx = $("#of-t").value.trim();
      if (tx.length < 15) { o.hidden = false; o.className = "fout"; o.textContent = "Beschrijf in een of twee zinnen wat u nodig heeft."; return; }
      if (k.disabled) return; var lbl = k.textContent; k.disabled = true; k.textContent = "Bezig…"; o.hidden = false; o.className = "uit"; o.textContent = "Uw aanvraag wordt bekeken…";
      ai("aanvraag", tx.slice(0, 1200), function (r) {
        k.disabled = false; k.textContent = lbl;
        if (!r.ok) { o.className = "fout"; o.textContent = r.fout === "onderwerp" ? "Beschrijf kort wat u nodig heeft van " + D.naam + "." : (FOUT[r.fout] || "Dat lukte nu niet. Probeer het zo nog eens."); return; }
        o.className = "uit"; o.textContent = r.tekst; $("#of-v").hidden = false;
      });
    }
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Enter") return; var t = e.target;
    if (t.matches && t.matches(".cb-i input")) { e.preventDefault(); vraag(t.value); }
    else if (t.closest && t.closest("[data-ga]") && t.tagName !== "BUTTON") { e.preventDefault(); t.closest("[data-ga]").click(); }
  });
  document.addEventListener("contextmenu", function (e) { e.preventDefault(); });
  if ($(".cb-m")) bel("Goedendag! Ik ben de digitale assistent van " + D.naam + ". Waarmee kan ik u helpen?", "a");
  ga("home");
};

function html(c, opt) {
  opt = opt || {}; const tools = opt.tools || ["chatbot", "offerte"], chat = tools.includes("chatbot"), off = tools.includes("offerte");
  const sc = c.scan || {}, naam = c.naam || "Jouw bedrijf";
  const doc = new DOMParser().parseFromString(WMSite.site(c), "text/html"), body = doc.body;
  const css = doc.querySelector("style").textContent;
  const pak = re => (css.match(re) || [])[1];
  const a = pak(/\.btn\{display:inline-block;background:(#[0-9a-f]{6})/i) || "#c8102e", k = pak(/\.sec h2\{font-size:30px;color:(#[0-9a-f]{6})/i) || "#13294b", z = pak(/\.z\{background:(#[0-9a-f]{6})/i) || "#f4f1ec";
  const q = s => doc.querySelector(s), sectie = s => { const x = q(s); return x ? x.closest("section") : null; };
  const el = (h) => { const t = doc.createElement("template"); t.innerHTML = h.trim(); return t.content.firstElementChild; };
  const hero = q("section.hero"), st = q("section.st"), dienSec = sectie(".ds"), overSec = sectie(".og"), werkSec = sectie(".hs"), contactSec = doc.getElementById("contact"), ctaSec = sectie(".w.cta"), footer = q("footer"), kopbalk = q("header.n");
  const txt = x => x ? x.textContent.replace(/\s+/g, " ").trim() : "";
  const diensten = [...doc.querySelectorAll(".ds .d")].map(d => ({naam: txt(d.querySelector("h3")), tekst: txt(d.querySelector("p"))})).filter(d => d.naam);
  const intro = txt(hero.querySelector("p")), over = overSec ? txt(overSec.querySelector(".lead")) : "", ctaTekst = txt(hero.querySelector(".btn")) || "Neem contact op";
  const usps = st ? [...st.querySelectorAll(".w > div")].map(d => txt(d.querySelector("b")) + " (" + txt(d.querySelector("span")) + ")") : [];
  const ct = sc.contact || {};
  const doel = off ? "offerte" : "contact";
  // Rijk voorbeeld (startvoorbeeld De Linde): aanbod, werkwijze, reviews, team en FAQ krijgen een eigen plek
  const aanbod = (sc.aanbod || []).filter(x => x && x.titel), rijk = (sc.dienstenRijk || []);
  const wwSec = q("section.ww"), rvSec = q("section.rvs"), tmSec = q("section.tms"), fqSec = q("section.fqs");
  const rijkSite = !!(aanbod.length || wwSec || rvSec || tmSec || fqSec);
  const of = Object.assign({menu: "Offerte", kop: "Offerte aanvragen", tekst: "Beschrijf wat u nodig heeft. U ziet direct of uw aanvraag compleet is.", knop: "Vraag offerte aan", placeholder: "Bijvoorbeeld: wat, waar, hoeveel en wanneer"}, sc.offerte || {});
  const kopBanner = (p, h, t) => el(`<section class="ph" data-p="${p}"><div class="w"><h1>${esc(h)}</h1>${t ? `<p>${esc(t)}</p>` : ""}</div></section>`);

  // Menu en knoppen
  const nav = kopbalk.querySelector("nav");
  nav.innerHTML = [["home", "Home"], aanbod.length ? ["aanbod", "Aanbod"] : null, diensten.length ? ["diensten", "Diensten"] : null, ["over", "Over ons"], off ? ["offerte", of.menu] : null, ["contact", "Contact"]].filter(Boolean).map(([p, t]) => `<a data-ga="${p}" role="link" tabindex="0">${t}</a>`).join("");
  kopbalk.querySelector(".l").setAttribute("data-ga", "home");
  kopbalk.querySelector(".w").appendChild(el(`<button type="button" class="mb" aria-label="Menu">☰</button>`));
  doc.querySelectorAll("a.btn").forEach(b => { b.setAttribute("data-ga", doel); b.setAttribute("role", "link"); b.setAttribute("tabindex", "0"); });

  // Home
  hero.setAttribute("data-p", "home"); if (st) st.setAttribute("data-p", "home over");
  if (dienSec) { dienSec.setAttribute("data-p", "home"); dienSec.querySelectorAll(".d").forEach((d, i) => { if (!diensten[i]) return; d.setAttribute("data-ga", "diensten"); d.setAttribute("data-dienst", diensten[i].naam); d.setAttribute("role", "link"); d.setAttribute("tabindex", "0"); d.appendChild(el(`<span class="meer">Meer over ${esc(diensten[i].naam.charAt(0).toLowerCase() + diensten[i].naam.slice(1))} →</span>`)); }); }
  if (werkSec) werkSec.setAttribute("data-p", "home");
  ctaSec.setAttribute("data-p", "home diensten over");

  // Diensten
  let bD = null, lD = null, bO = null, tO = null, bC = null, bF = null, sF = null;
  if (diensten.length) {
    const kopD = dienSec ? txt(dienSec.querySelector("h2")) : "Wat we voor u doen";
    const lijst = el(`<section class="sec" data-p="diensten"><div class="w"><div class="dl">${diensten.map(d => `<div class="dr" data-naam="${esc(d.naam)}"><div><h2>${esc(d.naam)}</h2>${(r => r && r.lang ? `<p>${esc(r.lang)}</p>${r.prijs ? `<p class="pr">${esc(r.prijs)}</p>` : ""}` : "")(rijk.find(r => r && r.naam === d.naam)) || `<p>${esc(d.tekst || "Meer weten over " + d.naam.charAt(0).toLowerCase() + d.naam.slice(1) + "? Stel uw vraag, we denken graag met u mee.")}</p>`}</div><a class="btn" data-ga="${doel}" data-dienst="${esc(d.naam)}" role="link" tabindex="0">${off ? of.kop : "Stel uw vraag"}</a></div>`).join("")}</div></div></section>`);
    bD = kopBanner("diensten", "Diensten", kopD); lD = lijst;
    body.insertBefore(bD, ctaSec); body.insertBefore(lijst, ctaSec);
  }

  // Over ons: eigen tekst van het bedrijf (over-tekst of intro), nooit verzonnen
  const fotoOver = (sc.fotos || [])[4] || (sc.fotos || [])[1] || "";
  const overTekst = over || intro;
  if (overSec) overSec.remove();
  bO = kopBanner("over", "Over " + naam, c.plaats ? (WMSite.B[c.branche] || WMSite.B.anders).w + " in " + c.plaats : "");
  body.insertBefore(bO, st || ctaSec);
  if (overTekst) body.insertBefore(tO = el(`<section class="sec" data-p="over"><div class="w og"><div><p class="lead">${esc(overTekst)}</p></div>${fotoOver ? `<div class="of" style="background-image:url('${WMSite.cssUrl(fotoOver)}')"></div>` : ""}</div></section>`), st || ctaSec);
  if (st) { body.insertBefore(st, ctaSec); body.insertBefore(hero, body.children[1]); }

  // Contact: gegevens van het bedrijf plus een formulier
  const gegevens = contactSec ? contactSec.querySelector(".cb") : null; if (contactSec) contactSec.remove();
  const contact = el(`<section class="sec" data-p="contact"><div class="w cg2"><div class="links"></div><div><div class="fm" id="ct-f"><label>Naam<input id="ct-n" type="text" maxlength="80" autocomplete="off"></label><label>E-mail of telefoon<input id="ct-e" type="text" maxlength="120" autocomplete="off"></label><label>Uw bericht<textarea id="ct-t" maxlength="1500"></textarea></label><a class="btn" id="ct-k" role="button" tabindex="0">Verstuur bericht</a></div><div id="ct-u" hidden></div><p class="vb" id="ct-v" hidden style="margin-top:12px"><b>Voorbeeld.</b> Er is niets verstuurd. Op je echte website komt dit bericht in je mailbox.</p></div></div></section>`);
  const links = contact.querySelector(".links");
  if (gegevens) links.appendChild(gegevens); else links.appendChild(el(`<p class="lead">Stuur een bericht, we reageren snel.</p>`));
  bC = kopBanner("contact", "Contact", ctaTekst + "? We horen graag van u.");
  body.insertBefore(bC, footer); body.insertBefore(contact, footer);

  // Offertetool (extra)
  if (off) {
    body.insertBefore(bF = kopBanner("offerte", of.kop, of.tekst), footer);
    body.insertBefore(sF = el(`<section class="sec" data-p="offerte"><div class="w cg2"><div><div class="fm"><label>Naam<input id="of-n" type="text" maxlength="80" autocomplete="off"></label><label>E-mail<input id="of-e" type="text" maxlength="120" autocomplete="off"></label><label>Wat heeft u nodig<textarea id="of-t" maxlength="1200" placeholder="${esc(of.placeholder)}"></textarea></label><a class="btn" id="of-k" role="button" tabindex="0">${esc(of.knop)}</a></div></div><div><div id="of-u" hidden></div><p class="vb" id="of-v" hidden style="margin-top:12px"><b>Voorbeeld.</b> Er is niets verstuurd. Op je echte website komt deze aanvraag, met de samenvatting erbij, in je mailbox.</p></div></div></section>`), footer);
  }

  // Rijke site: eigen paginavolgorde (elke pagina toont alleen zijn eigen secties, in deze volgorde)
  let bA = null, sA = null;
  if (rijkSite) {
    if (werkSec && aanbod.length) {
      sA = werkSec.cloneNode(true); sA.setAttribute("data-p", "aanbod"); sA.querySelector(".hs").classList.add("alle"); const h = sA.querySelector("h2"); if (h) h.remove();
      bA = kopBanner("aanbod", "Ons aanbod", "Woningen te koop en te huur in " + (c.plaats || "de regio") + ".");
      werkSec.querySelector(".w").appendChild(el(`<p style="margin-top:22px"><a data-ga="aanbod" role="link" tabindex="0" style="font-weight:700;color:${k};cursor:pointer">Bekijk al ons aanbod →</a></p>`));
    }
    if (st) st.setAttribute("data-p", "home");
    if (tmSec) tmSec.setAttribute("data-p", "over");
    if (wwSec) wwSec.setAttribute("data-p", "home over");
    if (rvSec) rvSec.setAttribute("data-p", "home over");
    if (fqSec) fqSec.setAttribute("data-p", "home diensten");
    ctaSec.setAttribute("data-p", "home diensten over aanbod");
    [hero, st, dienSec, werkSec, bA, sA, bD, lD, bO, tO, tmSec, wwSec, rvSec, fqSec, ctaSec, bC, contact, bF, sF].filter(Boolean).forEach(x => body.insertBefore(x, footer));
  }

  // Chatbot (extra)
  if (chat) {
    const tips = rijkSite && aanbod.length ? ["Wat kost verkopen via jullie?", "Welke woningen staan te koop?", "Hoe vraag ik een waardebepaling aan?"] : ["Wat doen jullie precies?", diensten[0] ? "Vertel meer over " + diensten[0].naam.charAt(0).toLowerCase() + diensten[0].naam.slice(1) : "", "Hoe neem ik contact op?"].filter(Boolean);
    body.appendChild(el(`<button type="button" class="cb-k" aria-label="Chat openen"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>Stel uw vraag</button>`));
    body.appendChild(el(`<div class="cb-p" role="dialog" aria-label="Chat met ${esc(naam)}" hidden><div class="cb-h"><div><b>Stel uw vraag</b><span>${esc(naam)}</span></div><button type="button" class="cb-x" aria-label="Chat sluiten">✕</button></div><div class="cb-m" aria-live="polite"></div><div class="cb-s">${tips.map(t => `<button type="button">${esc(t)}</button>`).join("")}</div><div class="cb-i"><input type="text" maxlength="300" placeholder="Typ uw vraag…" aria-label="Uw vraag"><button type="button">Verstuur</button></div></div>`));
  }

  doc.querySelector("style").textContent = css + CSS(k, a, z);
  const s = doc.createElement("script");
  s.textContent = "window.__D=" + JSON.stringify({naam}).replace(/</g, "\\u003c") + ";(" + FRAME.toString() + ")();";
  body.appendChild(s);

  // Wat de assistent over het bedrijf weet: alleen wat op de site zelf staat
  const b = WMSite.B[c.branche] || WMSite.B.anders;
  const ctx = [
    `Bedrijf: ${naam}${b.w !== "Bedrijf" ? " (" + b.w.toLowerCase() + ")" : ""}${c.plaats ? " in " + c.plaats : ""}.`,
    overTekst ? "Over het bedrijf: " + kort(over || intro, rijkSite ? 330 : 500) : "",
    over && intro ? "Kort: " + kort(intro, 220) : "",
    diensten.length ? "Diensten: " + kort(diensten.map(d => d.naam + (d.tekst ? " (" + kort(d.tekst, 130) + ")" : "")).join("; "), 900) : "",
    usps.length ? "Sterke punten: " + kort(usps.join("; "), 260) : "",
    (ct.telefoon || ct.email || ct.straat) ? "Contact: " + [ct.telefoon && "telefoon " + ct.telefoon, ct.email && "e-mail " + ct.email, ct.straat && "adres " + [ct.straat, ct.postcode, ct.plaats || c.plaats].filter(Boolean).join(" ")].filter(Boolean).join(", ") + "." : "",
    rijk.some(r => r && r.prijs) ? "Tarieven: " + kort(rijk.filter(r => r && r.prijs).map(r => r.naam + ": " + r.prijs).join(" "), 380) : "",
    aanbod.length ? "Aanbod: " + kort(aanbod.map(x => x.titel + " (" + x.wijk + ", " + x.prijs + (x.kenm && x.kenm[0] ? ", " + x.kenm[0] : "") + (x.status ? ", " + x.status.toLowerCase() : "") + ")").join("; "), 520) : "",
    (sc.team || []).length ? "Team: " + kort(sc.team.map(t => t.naam + " (" + t.rol + ")").join(", "), 240) : "",
    (sc.faq || []).length ? "Veelgestelde vragen: " + kort(sc.faq.map(f => f.v + " " + f.a).join(" "), 480) : "",
    ct.open ? "Openingstijden: " + ct.open + "." : "",
    "Op de website staan de pagina's " + (aanbod.length ? "Aanbod, " : "") + "Diensten, Over ons en Contact" + (off ? " en een pagina " + of.kop : "") + "."
  ].filter(Boolean).join("\n");
  return {html: "<!doctype html>" + doc.documentElement.outerHTML, ctx, naam};
}

function toon(frame, c, opt) {
  const r = html(c, opt);
  frame.setAttribute("sandbox", "allow-scripts");
  frame.srcdoc = r.html;
  actief = {frame, ctx: r.ctx};
  return r;
}

addEventListener("message", async e => {
  if (!actief || !actief.frame.contentWindow || e.source !== actief.frame.contentWindow) return;
  const m = e.data; if (!m || m.wm !== "ai" || typeof m.id !== "number") return;
  const soort = m.soort === "aanvraag" ? "aanvraag" : "chat", tekst = String(m.tekst || "").trim().slice(0, soort === "chat" ? 300 : 1200);
  const terug = o => e.source.postMessage(Object.assign({wm: "ai-antw", id: m.id}, o), "*");
  if (tekst.length < 2) return terug({ok: false, fout: "invoer"});
  const nu = Date.now(); if (nu - laatst < 1200) return terug({ok: false, fout: "druk"}); laatst = nu;
  const hist = soort === "chat" && Array.isArray(m.hist) ? m.hist.slice(-3).map(h => "Bezoeker: " + kort(h && h.v, 200) + "\nAssistent: " + kort(h && h.a, 320)).join("\n") : "";
  // De vraag zelf gaat altijd mee: bij een lange bedrijfsbeschrijving wordt die ingekort, niet de vraag
  const staart = (hist ? "\n\nEerdere berichten:\n" + hist : "") + "\n\n" + (soort === "chat" ? "Vraag van de bezoeker: " : "Aanvraag van de bezoeker: ") + tekst;
  const invoer = (actief.ctx.slice(0, Math.max(500, 2700 - staart.length)) + staart).slice(0, 2700);
  try {
    const r = await fetch(API, {method: "POST", credentials: "omit", headers: {"Content-Type": "application/json"}, body: JSON.stringify({modus: soort, invoer})});
    const j = await r.json().catch(() => ({}));
    if (window.ktKlik) ktKlik("voorbeeld-" + (soort === "chat" ? "chatbot" : "offertetool"), "aitoolmatch.nl" + location.pathname + "compleet", j.ok ? "ok" : String(j.fout || "fout"));
    terug(j.ok ? {ok: true, tekst: String(j.tekst || "")} : {ok: false, fout: String(j.fout || "druk")});
  } catch (err) { terug({ok: false, fout: "druk"}); }
});

// tools uit de link (?tools=chatbot,offerte): aanwezig = precies die; afwezig = beide als voorproef
const uitLink = () => { const p = new URLSearchParams(location.search); return p.has("tools") ? {tools: p.get("tools").split(",").map(x => x.trim()).filter(x => x === "chatbot" || x === "offerte")} : {}; };
return {html, toon, uitLink};
})();
