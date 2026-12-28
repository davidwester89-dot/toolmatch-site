// Mijn site: klanten passen zelf tekst en foto's van hun website aan. NL op /mijn-site/, EN op /en/my-site/. Achterkant: scripts/workers/tm-mijnsite.js.
(() => {
const W = "https://tm-mijnsite.matchteller.workers.dev";
const A = document.getElementById("mijnsite"); if (!A) return;
const EN = document.documentElement.lang === "en";
const L = (nl, en) => (EN ? en : nl);
const PROEFBASIS = location.origin + L("/mijn-site/proef", "/en/my-site/demo");
const $ = (s, el) => (el || A).querySelector(s);
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const bewaar = (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch (e) {} };
const lees = (k) => { try { return localStorage.getItem(k); } catch (e) { return null; } };
const FOUT = {
  login: L("Je bent uitgelogd. Vraag een nieuwe link aan.", "You've been logged out. Request a new link."),
  verlopen: L("Deze link is al gebruikt of verlopen. Vraag een nieuwe aan.", "This link has been used or has expired. Request a new one."),
  email: L("Vul een geldig e-mailadres in.", "Enter a valid email address."),
  limiet: L("Dat waren er veel achter elkaar. Probeer het later nog eens.", "That was a lot in a row. Please try again later."),
  proeflimiet: L("De invoerbalk van dit voorbeeld is voor vandaag op. Klikken op tekst en foto's werkt nog wel.", "The request bar in this demo has reached its limit for today. You can still click on text and photos."),
  vraag: L("Schrijf in een paar woorden wat er anders moet.", "Describe the change in a few words."),
  nietleeg: L("Deze tekst kan niet leeg zijn.", "This text can't be empty."),
  mail: L("Vul een geldig e-mailadres in.", "Enter a valid email address."),
  tel: L("Vul een geldig telefoonnummer in.", "Enter a valid phone number."),
  lang: L("Deze tekst is te lang.", "This text is too long."),
  foto: L("Deze foto lukt niet. Kies een jpg of png.", "This photo doesn't work. Choose a jpg or png."),
  vol: L("Je hebt het maximum aantal foto's bereikt. Mail ons, dan maken we ruimte.", "You've reached the maximum number of photos. Email us and we'll make room."),
  veld: L("Je site is intussen bijgewerkt. Laad de pagina opnieuw.", "Your site was updated in the meantime. Please reload the page."),
  terug: L("Deze aanpassing is al teruggezet.", "This change has already been undone."),
  storing: L("Het lukt nu even niet. Probeer het zo nog eens, of mail info@toolmatch.nl.", "That didn't work. Try again in a moment, or email info@toolmatch.nl.")
};
const fout = (e) => FOUT[e && e.fout] || FOUT.storing;
async function vraag(route, b) {
  let r; try { r = await fetch(W + "/api/" + route, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ taal: EN ? "en" : "nl", ...b }) }); } catch (e) { throw { fout: "storing" }; }
  const d = await r.json().catch(() => ({ fout: "storing" }));
  if (!r.ok || !d.ok) throw d;
  return d;
}

// ---------- stand ----------
let S = null;      // { proef, site, sites, live, historie }
let data = null;   // _tm.json: paginas en velden
let concept = {};  // id -> { t, ai }
let pad = "/", keus = null, telefoon = false, frameKlaar = false;
const kSleutel = () => "ms_concept_" + S.site.slug;
const huidig = (id) => { const v = data.velden[id], l = S.live[id]; return l ? l.t : v.v; };
const waarde = (id) => (concept[id] ? concept[id].t : huidig(id));
const zetConcept = (id, t, ai) => { if (t === huidig(id)) delete concept[id]; else concept[id] = { t, ...(ai ? { ai: 1 } : {}) }; if (!S.proef) bewaar(kSleutel(), Object.keys(concept).length ? JSON.stringify(concept) : null); };
const fotoUrl = (t) => { const m = String(t).match(/^\/_tm\/foto\/([a-f0-9]{32})$/); if (m) return W + "/foto/" + S.site.slug + "/" + m[1]; if (/^data:/.test(t)) return t; try { return new URL(t, S.site.basis + pad).href; } catch (e) { return ""; } };
const naamVan = (id) => { const v = data.velden[id]; if (v.s !== "tekst") return v.alt || L("Foto", "Photo"); if (v.r === "tel") return L("Telefoonnummer", "Phone number"); if (v.r === "mail") return L("E-mailadres", "Email address"); if (/^h[1-6]$/.test(v.k)) return L("Kop", "Heading"); if (v.k === "a" || v.k === "button") return L("Knop of link", "Button or link"); return L("Tekst", "Text"); };

// ---------- inloggen ----------
function inloggen(melding, isFout) {
  document.body.classList.remove("ms-werk");
  A.innerHTML = `<div class="ms-in"><div class="ms-in-t"><h1>${L("Pas je website zelf aan", "Edit your website yourself")}</h1>
<p class="ms-sub">${L("Klik op een tekst of foto, of typ wat er anders moet. Je ziet het meteen, en jij zet het online.", "Click on any text or photo, or type what should change. You see it right away, and you publish it.")}</p>
<form class="ms-mail" novalidate><label class="sr" for="ms-e">${L("E-mailadres", "Email address")}</label><input id="ms-e" type="email" autocomplete="email" placeholder="${L("Je e-mailadres", "Your email address")}" required><button class="btn" type="submit">${L("Stuur mijn inloglink", "Send my login link")}</button></form>
<p class="ms-m${isFout ? " fout" : ""}" role="status">${esc(melding || L("Voor klanten met een website van ToolMatch. Je hebt geen wachtwoord nodig.", "For customers with a ToolMatch website. No password needed."))}</p>
<p><a class="meer" href="#proef">${L("Nog geen klant? Probeer het op een voorbeeldsite", "Not a customer yet? Try it on a demo site")}</a></p></div>
<a class="ms-in-b" href="#proef" aria-label="${L("Probeer het op een voorbeeldsite", "Try it on a demo site")}"><img src="/media/mijn-site/${L("nl", "en")}.webp" width="1600" height="1000" alt="${L("Een ondernemer past de openingstijden op zijn website aan met de invoerbalk", "A business owner changes the opening hours on their website with the request bar")}"></a></div>`;
  $("form").addEventListener("submit", async (e) => {
    e.preventDefault(); const k = $("form button"), m = $(".ms-m"), email = $("#ms-e").value.trim();
    k.disabled = true; m.className = "ms-m";
    try { await vraag("link", { email }); m.textContent = L("Is dit adres bij ons bekend, dan staat de link binnen een minuut in je mail. Kijk ook in je spam.", "If we know this address, the link will be in your inbox within a minute. Check your spam folder too."); $("#ms-e").value = ""; }
    catch (x) { m.textContent = fout(x); m.classList.add("fout"); }
    k.disabled = false;
  });
}

// ---------- werkruimte ----------
async function open(nieuw) {
  S = nieuw; pad = "/"; keus = null; concept = {};
  A.innerHTML = `<p class="ms-laad" role="status">${L("Je site wordt geladen", "Loading your site")}</p>`;
  try { data = await (await fetch(S.site.basis + "/_tm.json?_tm=1", { cache: "no-store" })).json(); } catch (e) { A.innerHTML = `<p class="ms-laad" role="alert">${FOUT.storing}</p>`; return; }
  if (!S.proef) { try { const c = JSON.parse(lees(kSleutel()) || "{}"); for (const id in c) if (data.velden[id] && typeof c[id].t === "string") concept[id] = c[id]; } catch (e) {} }
  document.body.classList.add("ms-werk");
  const vb = !S.proef ? L(["Schrijf de tekst over ons korter", "Maak de kop persoonlijker", "Ons telefoonnummer is veranderd"], ["Make the about us text shorter", "Make the headline more personal", "Our phone number has changed"]) : L(["Zaterdag open van 9 tot 14 uur", "Schrijf de tekst over ons korter", "Zet in de kop dat we ook bezorgen"], ["Open on Saturday from 9 to 2", "Make the about us text shorter", "Say in the headline that we deliver too"]);
  A.innerHTML = `<h1 class="sr">${L("Mijn site", "My site")}: ${esc(S.site.naam)}</h1>
<div class="ms-kop"><div class="ms-wie">${S.sites && S.sites.length > 1 ? `<label class="sr" for="ms-s">Site</label><select id="ms-s">${S.sites.map((x) => `<option value="${esc(x.slug)}"${x.slug === S.site.slug ? " selected" : ""}>${esc(x.naam)}</option>`).join("")}</select>` : `<b>${esc(S.site.naam)}</b>`}<span>${S.proef ? L("Voorbeeldsite, probeer maar uit", "Demo site, try anything") : esc(S.site.url.replace(/^https?:\/\/|\/$/g, ""))}</span></div>
<div class="ms-kn">${S.proef ? `<a class="btn sm" href="${L("/website-laten-maken/", "/en/website-for-small-business/")}">${L("Zo'n website voor mij", "Get a site like this")}</a>` : `<a class="btn ghost sm" href="${esc(S.site.url)}" target="_blank" rel="noopener">${L("Bekijk je site", "View your site")}</a><button class="ms-uit" type="button">${L("Uitloggen", "Log out")}</button>`}</div></div>
<form class="ms-ai" novalidate><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.1 6.1a2 2 0 0 0 1.3 1.3l6.1 2.1-6.1 2.1a2 2 0 0 0-1.3 1.3L12 21.5l-2.1-6.1a2 2 0 0 0-1.3-1.3L2.5 12l6.1-2.1a2 2 0 0 0 1.3-1.3z" fill="currentColor"/></svg><label class="sr" for="ms-q">${L("Wat wil je aanpassen?", "What would you like to change?")}</label><input id="ms-q" type="text" maxlength="400" autocomplete="off" enterkeyhint="go" placeholder="${L("Wat wil je aanpassen?", "What would you like to change?")}"><button class="btn" type="submit">${L("Pas aan", "Change it")}</button></form>
<div class="ms-vb">${vb.map((x) => `<button type="button">${esc(x)}</button>`).join("")}</div>
<p class="ms-zeg" role="status" hidden></p>
<div class="ms-vlak"><section class="ms-site" aria-label="${L("Voorbeeld van je site", "Preview of your site")}"><div class="ms-balk"><i></i><i></i><i></i>${data.paginas.length > 1 ? `<label class="sr" for="ms-p">${L("Pagina", "Page")}</label><select id="ms-p">${data.paginas.map((p) => `<option value="${esc(p.p)}">${esc(p.t || L("Homepage", "Home page"))}</option>`).join("")}</select>` : `<span>${esc(S.proef ? L("jouwbakkerij.nl", "yourbakery.com") : S.site.url.replace(/^https?:\/\/|\/$/g, ""))}</span>`}<div class="ms-maat" role="group" aria-label="${L("Weergave", "View")}"><button type="button" aria-pressed="true">${L("Computer", "Desktop")}</button><button type="button" aria-pressed="false">${L("Telefoon", "Phone")}</button></div></div><div class="ms-doek"><iframe title="${L("Je website", "Your website")}" sandbox="allow-scripts"></iframe></div></section>
<aside class="ms-zij"><div class="ms-veld"></div><div class="ms-lijst"></div><div class="ms-hist"></div></aside></div>
<div class="ms-onder" hidden><b></b><button class="btn" type="button"></button></div>`;
  const kies = $("#ms-s"); if (kies) kies.addEventListener("change", () => start(kies.value));
  const uit = $(".ms-uit"); if (uit) uit.addEventListener("click", async () => { const s = lees("ms_s"); bewaar("ms_s", null); vraag("uit", { s }).catch(() => {}); inloggen(L("Je bent uitgelogd.", "You're logged out.")); });
  const p = $("#ms-p"); if (p) p.addEventListener("change", () => { pad = p.value; keus = null; laad(); teken(); });
  const [comp, tel] = A.querySelectorAll(".ms-maat button");
  const maat = (t) => { telefoon = t; comp.setAttribute("aria-pressed", String(!t)); tel.setAttribute("aria-pressed", String(t)); schaal(); };
  comp.addEventListener("click", () => maat(false)); tel.addEventListener("click", () => maat(true));
  $(".ms-ai").addEventListener("submit", (e) => { e.preventDefault(); invoer($("#ms-q").value.trim()); });
  $(".ms-vb").addEventListener("click", (e) => { if (e.target.tagName === "BUTTON" && !$(".ms-ai").classList.contains("bezig")) { $("#ms-q").value = e.target.textContent; invoer(e.target.textContent); } });
  $(".ms-onder button").addEventListener("click", online);
  maat(innerWidth < 760); laad(); teken();
}

// Het voorbeeld op ware breedte (1280 of 390), verkleind tot het past.
function schaal() {
  const d = $(".ms-doek"), f = d && $("iframe", d); if (!f) return;
  const b = d.clientWidth, w = telefoon ? 390 : Math.max(1180, b), k = Math.min(1, b / w), h = d.clientHeight;
  d.classList.toggle("tel", telefoon);
  f.style.width = w + "px"; f.style.height = Math.ceil(h / k) + "px"; f.style.transform = k < 1 ? "scale(" + k + ")" : ""; f.style.marginLeft = telefoon && k === 1 ? Math.round((b - w) / 2) + "px" : "0";
}
addEventListener("resize", () => { if (S) schaal(); });

// Dit draait in het voorbeeld zelf: afgesloten van onze pagina, zonder de scripts van de klantsite.
const INFRAME = (velden, zeg) => {
  const oud = new Map(), css = [...document.querySelectorAll("style:not([data-ms])")].map((s) => [s, s.textContent]);
  const els = [...document.querySelectorAll("[data-tm]")], bgs = [...document.querySelectorAll("[data-tm-bg]")];
  els.forEach((e) => oud.set(e, { h: e.innerHTML, s: e.getAttribute("src"), z: e.getAttribute("srcset"), d: e.style.display })); bgs.forEach((e) => oud.set(e, { st: e.getAttribute("style") }));
  let anders = {};
  const zet = (st) => {
    anders = st;
    els.forEach((e) => {
      const id = e.dataset.tm, v = velden[id], o = oud.get(e), t = st[id]; if (!v) return;
      if (v.s === "foto") { if (t == null) { e.src = o.s; o.z && e.setAttribute("srcset", o.z); } else { e.removeAttribute("srcset"); e.src = t; } return; }
      if (t == null) { e.innerHTML = o.h; e.style.display = o.d; } else { e.style.display = t === "" ? "none" : o.d; e.textContent = ""; t.split("\n").forEach((x, i) => { i && e.appendChild(document.createElement("br")); e.appendChild(document.createTextNode(x)); }); }
    });
    bgs.forEach((e) => { const id = e.dataset.tmBg, v = velden[id]; if (v) e.setAttribute("style", st[id] == null ? oud.get(e).st : oud.get(e).st.split(v.v).join(st[id])); });
    css.forEach(([s, t]) => { let n = t; for (const id in st) if (velden[id].s === "achtergrond") n = n.split(velden[id].v).join(st[id]); if (s.textContent !== n) s.textContent = n; });
  };
  const achter = (e) => { for (let n = e; n && n !== document.documentElement; n = n.parentElement) { const b = getComputedStyle(n).backgroundImage; if (b && b.includes("url(")) for (const id in velden) if (velden[id].s === "achtergrond" && (b.includes(velden[id].v) || (anders[id] && b.includes(anders[id])))) return { id, el: n }; } return null; };
  const raak = (e) => { const d = e.closest && e.closest("[data-tm]"); if (d && velden[d.dataset.tm]) return { id: d.dataset.tm, el: d }; for (const x of document.elementsFromPoint(muis.x, muis.y)) if (x.tagName === "IMG" && x.dataset.tm && velden[x.dataset.tm]) return { id: x.dataset.tm, el: x }; return achter(e); };
  const muis = { x: 0, y: 0 }; let op = null;
  const rol = (el) => { const r = el.getBoundingClientRect(); scrollTo({ top: Math.max(0, scrollY + r.top - Math.max(20, (innerHeight - r.height) / 2)), behavior: "smooth" }); }; // geen scrollIntoView: dat verschuift ook onze eigen pagina
  const wis = (k) => document.querySelectorAll("." + k).forEach((x) => x.classList.remove(k));
  document.addEventListener("mousemove", (e) => { muis.x = e.clientX; muis.y = e.clientY; const r = raak(e.target), el = r && r.el; if (el !== op) { wis("ms-op"); op = el; el && el.classList.add("ms-op"); } });
  document.addEventListener("mouseleave", () => { wis("ms-op"); op = null; });
  document.addEventListener("click", (e) => {
    const sum = e.target.closest && e.target.closest("summary"); if (!sum) e.preventDefault(); e.stopPropagation(); muis.x = e.clientX; muis.y = e.clientY;
    const r = raak(e.target); if (r) { zeg({ kies: r.id }); return; }
    const a = e.target.closest && e.target.closest("a[href]"); if (a) { const h = a.getAttribute("href"); if (h[0] === "#") { const d = h.length > 1 && document.getElementById(h.slice(1)); d && rol(d); } else zeg({ ga: h }); }
  }, true);
  document.addEventListener("submit", (e) => e.preventDefault(), true);
  addEventListener("message", (e) => {
    if (e.source !== parent) return; const m = e.data || {};
    if (m.stand) zet(m.stand);
    if ("kies" in m) { wis("ms-kies"); if (m.kies) { const el = document.querySelector(`[data-tm="${m.kies}"],[data-tm-bg="${m.kies}"]`); if (el) { el.classList.add("ms-kies"); const dt = el.closest("details"); if (dt) dt.open = true; if (m.scrol) rol(el); } } }
  });
  zeg({ klaar: 1 });
};
async function laad() {
  frameKlaar = false; const f = $("iframe"), p = pad;
  let h; try { const r = await fetch(S.site.basis + p + "?_tm=1", { cache: "no-store" }); if (!r.ok) throw 0; h = await r.text(); } catch (e) { zeg(FOUT.storing, 1); return; }
  if (p !== pad || !$("iframe")) return;
  const d = new DOMParser().parseFromString(h, "text/html");
  d.querySelectorAll("script,base,meta[http-equiv]").forEach((x) => x.remove());
  const b = d.createElement("base"); b.href = S.site.basis + p; d.head.prepend(b);
  const st = d.createElement("style"); st.dataset.ms = "1";
  st.textContent = "[data-tm],[data-tm-bg]{cursor:pointer}.ms-op{outline:2px solid #2fa85a!important;outline-offset:3px!important}.ms-kies{outline:3px solid #2fa85a!important;outline-offset:3px!important}"; d.head.append(st);
  const s = d.createElement("script"); s.textContent = `(${INFRAME})(${JSON.stringify(data.velden).replace(/</g, "\\u003c")},m=>parent.postMessage(m,"*"))`; d.body.append(s);
  f.srcdoc = "<!doctype html>" + d.documentElement.outerHTML;
}
addEventListener("message", (e) => {
  const f = A.querySelector("iframe"); if (!f || e.source !== f.contentWindow || !S) return; const m = e.data || {};
  if (m.klaar) { frameKlaar = true; naarFrame(); }
  if (m.kies && data.velden[m.kies]) kiesVeld(m.kies);
  if (typeof m.ga === "string") { try { const u = new URL(m.ga, S.site.basis + pad), b = new URL(S.site.basis), q = u.pathname.slice(b.pathname.replace(/\/$/, "").length) || "/"; if (data.paginas.some((x) => x.p === q) && q !== pad) { pad = q; keus = null; const p = $("#ms-p"); if (p) p.value = q; laad(); teken(); } } catch (x) {} }
});
function naarFrame(extra) {
  const f = $("iframe"); if (!f || !frameKlaar) return;
  const st = {}; for (const id of new Set([...Object.keys(S.live), ...Object.keys(concept)])) { const v = data.velden[id]; if (!v) continue; const t = waarde(id); if (t !== v.v) st[id] = v.s === "tekst" ? t : fotoUrl(t); }
  f.contentWindow.postMessage({ stand: st, kies: keus, ...extra }, "*");
}
const zeg = (t, f) => { const z = $(".ms-zeg"); if (!z) return; z.hidden = !t; z.textContent = t || ""; z.classList.toggle("fout", !!f); };

// ---------- zijkant ----------
function kiesVeld(id, scrol) { keus = id; const v = data.velden[id]; if (!v.p.includes(pad)) { pad = v.p[0]; const p = $("#ms-p"); if (p) p.value = pad; laad(); } else naarFrame({ scrol: !!scrol }); teken(true); }
function teken(focus) { tekenVeld(focus); tekenLijst(); tekenHist(); }
function tekenVeld(focus) {
  const el = $(".ms-veld"), open = !!keus; el.classList.toggle("open", open);
  if (!open) { el.innerHTML = `<h2>${L("Klik op je site", "Click on your site")}</h2><p>${L("Kies een tekst of foto in het voorbeeld en pas hem hier aan. Of typ hierboven in je eigen woorden wat er anders moet.", "Pick any text or photo in the preview and change it here. Or type above, in your own words, what should change.")}</p>`; return; }
  const id = keus, v = data.velden[id], t = waarde(id);
  const kop = `<div class="ms-vk"><h2>${esc(naamVan(id))}</h2><button class="ms-x" type="button" aria-label="${L("Sluiten", "Close")}"></button></div>`;
  if (v.s === "tekst") {
    const kort = !!v.r || (t.length < 60 && !t.includes("\n") && v.k !== "p" && v.k !== "li" && v.k !== "dd");
    el.innerHTML = kop + `<label class="sr" for="ms-t">${esc(naamVan(id))}</label>` + (kort ? `<input id="ms-t" type="${v.r === "tel" ? "tel" : v.r === "mail" ? "email" : "text"}" maxlength="300">` : `<textarea id="ms-t" maxlength="2000" rows="${Math.min(9, Math.max(3, Math.ceil(t.length / 34)))}"></textarea>`)
      + (v.r === "mail" ? `<p class="ms-hint">${L("Dit is het adres op je site. Aanvragen via het formulier blijven op je vaste adres binnenkomen.", "This is the address shown on your site. Form requests keep going to your usual inbox.")}</p>` : v.p.length > 1 ? `<p class="ms-hint">${L("Deze tekst staat op", "This text is on")} ${v.p.length} ${L("pagina's en verandert overal mee.", "pages and changes everywhere.")}</p>` : "")
      + `<div class="ms-rij"><button class="btn sm klaar" type="button">${L("Klaar", "Done")}</button>${concept[id] ? `<button class="ms-link weg" type="button">${L("Maak ongedaan", "Undo")}</button>` : ""}</div>`;
    const i = $("#ms-t"); i.value = t;
    i.addEventListener("input", () => { zetConcept(id, i.value.replace(/\r\n?/g, "\n")); naarFrame(); tekenLijst(); });
    if (focus && innerWidth > 899) { i.focus(); }
  } else {
    el.innerHTML = kop + `<img class="ms-mini" alt="" src="${esc(fotoUrl(t))}"><div class="ms-rij"><label class="btn sm">${L("Kies een andere foto", "Choose another photo")}<input class="sr" type="file" accept="image/*"></label>${concept[id] ? `<button class="ms-link weg" type="button">${L("Maak ongedaan", "Undo")}</button>` : ""}</div><p class="ms-hint" role="status">${L("Gebruik een foto die van jou is of die je mag gebruiken.", "Use a photo you own or are allowed to use.")}</p>`;
    $("input[type=file]", el).addEventListener("change", (e) => e.target.files[0] && foto(id, e.target.files[0]));
  }
  $(".ms-x", el).addEventListener("click", sluit); const k = $(".klaar", el); if (k) k.addEventListener("click", sluit);
  const w = $(".weg", el); if (w) w.addEventListener("click", () => { delete concept[id]; zetConcept(id, huidig(id)); naarFrame(); teken(); });
}
function sluit() { keus = null; naarFrame(); teken(); }
const kort = (t) => (t.length > 150 ? t.slice(0, 150).trimEnd() + "…" : t);
const wasNu = (s, van, naar) => s === "tekst" ? `<del>${esc(kort(van))}</del><ins>${naar === "" ? "<em>" + L("Weggehaald", "Removed") + "</em>" : esc(kort(naar))}</ins>` : `<span class="ms-duo"><img alt="${L("Oude foto", "Old photo")}" src="${esc(fotoUrl(van))}"><img alt="${L("Nieuwe foto", "New photo")}" src="${esc(fotoUrl(naar))}"></span>`;
function tekenLijst() {
  const ids = Object.keys(concept), n = ids.length, el = $(".ms-lijst"), on = $(".ms-onder"), knop = S.site.goedkeuren ? L("Verstuur ter goedkeuring", "Send for approval") : L("Zet online", "Publish");
  const tel = n + " " + (n === 1 ? L("aanpassing", "change") : L("aanpassingen", "changes"));
  on.hidden = !n; $("b", on).textContent = tel; $("button", on).textContent = knop;
  if (!n) { el.innerHTML = ""; return; }
  el.innerHTML = `<h2>${tel} ${L("klaar", "ready")}</h2><ul>${ids.map((id) => `<li><button type="button" class="ms-item" data-id="${id}"><b>${esc(naamVan(id))}</b>${wasNu(data.velden[id].s, huidig(id), concept[id].t)}</button><button type="button" class="ms-x" data-weg="${id}" aria-label="${L("Haal deze aanpassing weg", "Remove this change")}"></button></li>`).join("")}</ul><button class="btn ms-on" type="button">${knop}</button>`;
  $("ul", el).addEventListener("click", (e) => { const w = e.target.closest("[data-weg]"), i = e.target.closest("[data-id]"); if (w) { delete concept[w.dataset.weg]; zetConcept(w.dataset.weg, huidig(w.dataset.weg)); naarFrame(); teken(); } else if (i) kiesVeld(i.dataset.id, true); });
  $(".ms-on", el).addEventListener("click", online);
}
const ST = { live: L("Online", "Live"), wacht: L("Wacht op goedkeuring", "Waiting for approval"), afgewezen: L("Niet geplaatst", "Not published"), teruggezet: L("Teruggezet", "Undone") };
const wanneer = (t) => new Date(t).toLocaleString(EN ? "en-US" : "nl-NL", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
function tekenHist() {
  const el = $(".ms-hist"), h = S.historie || []; if (!h.length) { el.innerHTML = ""; return; }
  el.innerHTML = `<h2>${L("Eerder aangepast", "Earlier changes")}</h2><ul>${h.map((w) => `<li><div><b>${esc(wanneer(w.tijd))}</b><span class="st ${w.status}">${ST[w.status] || ""}</span></div><p>${esc(kort(w.items.map((x) => x.s === "tekst" ? x.naar || L("tekst weggehaald", "text removed") : L("nieuwe foto", "new photo")).join(" · ")))}</p>${w.status === "live" || w.status === "wacht" ? `<button type="button" class="ms-link" data-w="${w.id}">${w.status === "wacht" ? L("Trek in", "Withdraw") : L("Zet terug", "Undo")}</button>` : ""}</li>`).join("")}</ul>`;
  $("ul", el).addEventListener("click", async (e) => {
    const k = e.target.closest("[data-w]"); if (!k) return; k.disabled = true;
    try {
      if (S.proef) { const w = S.historie.find((x) => String(x.id) === k.dataset.w); w.status = "teruggezet"; w.items.forEach((x) => { if (huidig(x.id) === x.naar) x.van === data.velden[x.id].v ? delete S.live[x.id] : (S.live[x.id] = { t: x.van }); }); }
      else { const d = await vraag("terug", { s: lees("ms_s"), slug: S.site.slug, w: +k.dataset.w }); S.live = d.live; S.historie = d.historie; }
      for (const id in concept) if (concept[id].t === huidig(id)) delete concept[id];
      naarFrame(); teken(); zeg(L("Teruggezet.", "Undone."));
    } catch (x) { k.disabled = false; mis(x); }
  });
}
const mis = (x) => { if (x && x.fout === "login") { bewaar("ms_s", null); inloggen(FOUT.login, 1); } else zeg(fout(x), 1); };

// ---------- doen ----------
async function invoer(q) {
  if (q.length < 3) { zeg(FOUT.vraag, 1); $("#ms-q").focus(); return; }
  const f = $(".ms-ai"), k = $("button", f); if (f.classList.contains("bezig")) return;
  f.classList.add("bezig"); k.disabled = true; zeg(L("Even kijken wat er moet veranderen", "Working out what needs to change"));
  const c = {}; for (const id in concept) if (data.velden[id].s === "tekst") c[id] = concept[id].t;
  try {
    const d = await vraag("ai", S.proef ? { proef: 1, vraag: q, concept: c } : { s: lees("ms_s"), slug: S.site.slug, vraag: q, pad, concept: c });
    d.items.forEach((x) => zetConcept(x.id, x.naar, 1));
    if (d.items.length) { $("#ms-q").value = ""; keus = null; const e = d.items[0].id, v = data.velden[e]; if (!v.p.includes(pad)) { pad = v.p[0]; const p = $("#ms-p"); if (p) p.value = pad; laad(); } naarFrame(); teken(); if (frameKlaar) $("iframe").contentWindow.postMessage({ kies: e, scrol: true }, "*"); }
    zeg((d.antwoord || (d.items.length ? L("Klaar.", "Done.") : L("Ik weet niet zeker wat je bedoelt. Kun je het anders zeggen?", "I'm not sure what you mean. Could you say it differently?"))) + (d.items.length ? " " + L("Kijk of het klopt en zet het dan online.", "Check it, then publish.") : ""));
  } catch (x) { mis(x); }
  f.classList.remove("bezig"); k.disabled = false;
}
async function verklein(file) {
  let bm; try { bm = await createImageBitmap(file, { imageOrientation: "from-image" }); } catch (e) { throw { fout: "foto" }; }
  const png = file.type === "image/png"; let max = 1600;
  for (let i = 0; i < 6; i++) {
    const k = Math.min(1, max / Math.max(bm.width, bm.height)), c = document.createElement("canvas"); c.width = Math.max(1, Math.round(bm.width * k)); c.height = Math.max(1, Math.round(bm.height * k));
    const x = c.getContext("2d"); const alsPng = png && i < 1; if (!alsPng) { x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height); } x.drawImage(bm, 0, 0, c.width, c.height);
    const u = c.toDataURL(alsPng ? "image/png" : "image/jpeg", .82); if (u.length < 1150000) return u; if (i) max = Math.round(max * .8);
  }
  throw { fout: "foto" };
}
async function foto(id, file) {
  const h = $(".ms-veld .ms-hint"); h.textContent = L("Foto wordt klaargezet", "Preparing your photo"); h.classList.remove("fout");
  try {
    const u = await verklein(file); let t = u;
    if (!S.proef) t = (await vraag("foto", { s: lees("ms_s"), slug: S.site.slug, data: u.slice(u.indexOf(",") + 1) })).pad;
    zetConcept(id, t); naarFrame(); if (keus === id) teken(); else tekenLijst();
  } catch (x) { if (x && x.fout === "login") return mis(x); const e = $(".ms-veld .ms-hint"); if (e) { e.textContent = fout(x); e.classList.add("fout"); } }
}
async function online() {
  const ids = Object.keys(concept); if (!ids.length) return;
  const kn = [...A.querySelectorAll(".ms-on,.ms-onder .btn")]; kn.forEach((k) => (k.disabled = true));
  try {
    let wacht = false;
    if (S.proef) {
      const items = ids.map((id) => ({ id, s: data.velden[id].s, van: huidig(id), naar: concept[id].t }));
      items.forEach((x) => (S.live[x.id] = { t: x.naar })); S.historie = [{ id: Date.now(), tijd: new Date().toISOString(), status: "live", items }, ...S.historie];
    } else {
      const d = await vraag("opslaan", { s: lees("ms_s"), slug: S.site.slug, items: ids.map((id) => ({ id, naar: concept[id].t })) });
      S.live = d.live; S.historie = d.historie; wacht = d.wacht;
    }
    concept = {}; keus = null; if (!S.proef) bewaar(kSleutel(), null); naarFrame(); teken(); gelukt(wacht);
  } catch (x) { kn.forEach((k) => (k.disabled = false)); if (x && x.fout === "leeg") { concept = {}; bewaar(kSleutel(), null); start(S.site.slug); } else { if (x && x.id && data.velden[x.id]) kiesVeld(x.id, true); mis(x); } }
}
function gelukt(wacht) {
  zeg("");
  const d = document.createElement("dialog"); d.className = "ms-ok";
  d.innerHTML = `<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="24" fill="#5be07a"/><path d="M14.5 24.5l6.5 6.5 13-14" fill="none" stroke="#06210f" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg><h2>${wacht ? L("Verstuurd", "Sent") : L("Je aanpassing staat online", "Your change is live")}</h2><p>${S.proef ? L("Op je eigen site zien bezoekers dit nu meteen. Dit was een voorbeeldsite, dus er is niets bewaard.", "On your own site, visitors would see this right away. This was a demo, so nothing has been saved.") : wacht ? L("We kijken er even naar. Je krijgt een mail zodra het online staat.", "We'll take a quick look. You'll get an email when it's live.") : L("Toch niet goed? Onder \"Eerder aangepast\" zet je het zo weer terug.", "Changed your mind? You can undo it under \"Earlier changes\".")}</p><div>${S.proef ? `<a class="btn" href="${L("/website-laten-maken/", "/en/website-for-small-business/")}">${L("Bekijk de website voor €49 per maand", "See the website for $49 a month")}</a>` : wacht ? "" : `<a class="btn" target="_blank" rel="noopener" href="${esc(S.site.url)}">${L("Bekijk je site", "View your site")}</a>`}<button class="ms-link" type="button">${L("Verder aanpassen", "Keep editing")}</button></div>`;
  A.append(d); d.addEventListener("close", () => d.remove()); $("button", d).addEventListener("click", () => d.close()); d.addEventListener("click", (e) => e.target === d && d.close()); d.showModal();
}

// ---------- goedkeuren (alleen ToolMatch, met de link uit de mail) ----------
async function goedkeuren(t, doe) {
  document.body.classList.remove("ms-werk");
  let d; try { d = await vraag("akkoord", { t, doe: doe || "kijk" }); } catch (x) { A.innerHTML = `<div class="ms-ak"><h1>Dit lukt niet</h1><p>${x.fout === "link" ? "Deze link klopt niet meer." : esc(fout(x))}</p></div>`; return; }
  S = { site: d.site, live: {} }; pad = "/";
  const kop = { wacht: "Zet je dit online?", live: "Dit staat online", afgewezen: "Afgewezen", teruggezet: "Teruggezet" }[d.status];
  A.innerHTML = `<div class="ms-ak"><p class="ms-ak-s">${esc(d.site.naam)} · ${esc(wanneer(d.tijd))}</p><h1>${kop}</h1>${d.status === "afgewezen" || d.status === "wacht" ? "" : `<p><a href="${esc(d.site.url)}" target="_blank" rel="noopener">Bekijk de site</a></p>`}<ul>${d.items.map((x) => `<li>${wasNu(x.s, x.van, x.naar)}</li>`).join("")}</ul><div class="ms-rij">${d.status === "wacht" ? `<button class="btn" data-d="ja">Zet online</button><button class="btn ghost" data-d="nee">Wijs af</button>` : d.status === "live" ? `<button class="btn ghost" data-d="terug">Zet terug</button>` : ""}</div></div>`;
  A.querySelectorAll("[data-d]").forEach((k) => k.addEventListener("click", () => { A.querySelectorAll("[data-d]").forEach((x) => (x.disabled = true)); goedkeuren(t, k.dataset.d); }));
}

// ---------- start ----------
async function start(slug) {
  const s = lees("ms_s"); if (!s) return inloggen();
  try { await open(await vraag("site", { s, slug })); } catch (x) { if (x.fout === "login") { bewaar("ms_s", null); inloggen(FOUT.login, 1); } else inloggen(fout(x), 1); }
}
async function route() {
  const h = location.hash, m = h.match(/^#(t|akkoord)=([a-f0-9]{48})$/);
  if (m) history.replaceState(null, "", location.pathname + location.search);
  if (m && m[1] === "akkoord") return goedkeuren(m[2]);
  if (m) { try { bewaar("ms_s", (await vraag("in", { t: m[2] })).s); } catch (x) { return inloggen(fout(x), 1); } return start(); }
  if (h === "#proef" || h === "#demo") { scrollTo(0, 0); return open({ proef: true, live: {}, historie: [], site: { slug: "proef", naam: L("Jouw Bakkerij", "Your Bakery"), url: PROEFBASIS + "/", basis: PROEFBASIS } }); }
  start();
}
addEventListener("hashchange", route);
route();
})();
