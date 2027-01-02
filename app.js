// Demo's met nepgegevens. Geen AI-aanroep: dit laat zien wat de tool doet.
// Per branche meerdere voorbeelden; bij elk bezoek en elke keer dat het blok opnieuw in beeld komt een ander.
const EN = document.documentElement.lang === "en";
const APPS = EN ? {
  installateur: {app: "QuoteMaker", color: "#5be07a"},
  webshop: {app: "CustomerHelp", color: "#a64fe0"},
  makelaar: {app: "ListingWriter", color: "#ff8a1f"},
  administratie: {app: "ReceiptScan", color: "#4aa8ff"},
  salon: {app: "Salon Assistant", color: "#ff5c8a"}
} : {
  installateur: {app: "OfferteMaker", color: "#5be07a"},
  webshop: {app: "KlantHulp", color: "#a64fe0"},
  makelaar: {app: "WoningTekst", color: "#ff8a1f"},
  administratie: {app: "BonScan", color: "#4aa8ff"},
  salon: {app: "Salon Assistent", color: "#ff5c8a"}
};
const DEMOS_EN = {
  installateur: [
    {q: "Miller family, Denver. Replace old furnace with a 3-ton heat pump, 1 day, 2 techs. New smart thermostat.",
     a: "QUOTE 2026-118\nHeat pump 3 ton\n\n• Heat pump unit: $6,450\n• Smart thermostat: $240\n• Installation (2 techs): $1,280\n• Materials: $185\n\nTotal: $8,155\nTax credit: info included\n\n✓ Ready to send"},
    {q: "Bathroom, Baker residence, Austin. Move the shower, new drain, 2 days 1 plumber, client supplies the tiles.",
     a: "QUOTE 2026-121\nBathroom alterations\n\n• Drain + pipework: $780\n• Shower valve: $395\n• Labor (2 days): $1,360\n• Debris removal: $120\n\nTotal: $2,655\nTiles: supplied by client\n\n✓ Ready to send"},
    {q: "Mrs Clarke, Leeds. Boiler 15 years old, replace with a new combi boiler. Flue can stay.",
     a: "QUOTE 2026-124\nBoiler replacement\n\n• Combi boiler: $2,150\n• Installation + commissioning: $690\n• Removal of old boiler: $85\n\nTotal: $2,925\nTip: ask about a heat pump option\n\n✓ Ready to send"}
  ],
  webshop: [
    {q: "Hi, I ordered last week (#10482) but haven't received anything yet?",
     a: "Draft reply:\n\nHi Sarah,\n\nYour order #10482 shipped yesterday with UPS and will be delivered tomorrow between 2 and 5 pm.\n\nTracking: 1Z999AA10123456784\n\nBest, Team Lumo\n\n✓ Order found"},
    {q: "Can I still swap the sneakers in size 9 for a 10? Only worn them indoors once.",
     a: "Draft reply:\n\nHi Mark,\n\nOf course! You can exchange for free within 30 days. Size 10 is in stock and I've reserved a pair for you.\n\nThe return label is in your inbox.\n\nBest, Team Lumo\n\n✓ Exchange policy applied"},
    {q: "My parcel arrived damaged, the vase is broken 😞",
     a: "Draft reply:\n\nHi Priya,\n\nSo sorry to hear that! Could you send us a photo of the damage? We'll ship a new vase free of charge, no need to return anything.\n\nBest, Team Lumo\n\n⚠ Label: damage · high priority"}
  ],
  makelaar: [
    {q: "Townhouse 1985, 1,200 sq ft, 3 bed, 2 bath, solar panels, south-facing yard, new kitchen 2023, quiet street in Portland.",
     a: "Bright, efficient and move-in ready!\n\nOn a quiet street in Portland you'll find this spacious townhouse (1,200 sq ft). Solar panels keep the energy bill low. The modern 2023 kitchen and sunny south-facing yard make it complete…\n\n✓ Long text, teaser and social post"},
    {q: "Top-floor condo, downtown Chicago, 750 sq ft, 2 bed, rooftop terrace, HOA $310, needs some updating.",
     a: "Live above the city, with your own rooftop!\n\nRight in downtown Chicago, this 750 sq ft condo comes with a private rooftop terrace. Two bedrooms and a well-run HOA ($310 p/m): a great chance to make it your own…\n\n✓ Long text, teaser and social post"},
    {q: "Detached 1932, 2,400 sq ft, 5 bed, half-acre lot, garage, edge of town, partly renovated.",
     a: "Character, space and calm on the edge of town\n\nThis detached 1930s home (2,400 sq ft) on a half-acre lot combines original details with modern comfort. Five bedrooms, a garage and the woods within walking distance…\n\n✓ Long text, teaser and social post"}
  ],
  administratie: [
    {q: "📷 receipt_homedepot_0312.jpg",
     a: "Recognized:\nSupplier: Home Depot\nDate: 12/03/2026\nAmount: $84.70\nSales tax: $5.88\n\nSuggested category:\nSupplies & small tools\n\n✓ Ready to book"},
    {q: "📨 Email from client Carter Builders: 'Attached the documents for Q4, the van rental will follow.'",
     a: "Summary:\nClient: Carter Builders\nSubject: Q4 bookkeeping\n\nReceived: 23 receipts, 4 invoices\nStill needed:\n• Invoice van rental Nov.\n• Bank statement December\n\n✓ Reminder ready"},
    {q: "📷 fuel_receipt_shell_2811.pdf",
     a: "Recognized:\nSupplier: Shell\nDate: 11/28/2026\nAmount: $96.40\n\nSuggested category:\nVehicle fuel\nVehicle: Ford Transit\n\n✓ Ready to book"}
  ],
  salon: [
    {q: "Hi! How much is balayage and can I still come in on Saturday?",
     a: "Hi! 👋 I'm the digital assistant of Studio Nora.\n\nBalayage starts at $185 (incl. cut and blow-dry, approx. 3 hours).\n\nSaturday still has slots at 9:30 and 1:00 pm. 👉 Book via the calendar\n\nRather talk to someone? Nora will call you back."},
    {q: "Do you also do gel polish? And how long does it last?",
     a: "Hi! 💅 Yes, gel polish is $45 (approx. 45 min).\n\nIt usually lasts 2 to 3 weeks. Removal is free when you book a new set.\n\nThis week there's still a slot on Thursday at 4:00 pm. 👉 Book via the calendar"},
    {q: "I need to move my appointment tomorrow at 11:00, is that possible?",
     a: "No problem! 😊\n\nYour appointment tomorrow at 11:00 am (women's cut) can move to:\n• Friday 10:00 am\n• Friday 3:30 pm\n• Saturday 12:00 pm\n\nWhich one suits you? I'll change it right away."}
  ]
};
const DEMOS_NL = {
  installateur: [
    {q: "Fam. de Vries, Amersfoort. Hybride warmtepomp 5 kW, cv-ketel blijft. 1 dag, 2 man. Thermostaat vervangen.",
     a: "OFFERTE 2026-118\nHybride warmtepomp 5 kW\n\n• Warmtepomp: €3.480\n• Thermostaat: €210\n• Montage (2 man): €960\n• Materiaal: €145\n\nTotaal incl. btw: €4.795\nISDE: ca. €1.850 terug\n\n✓ Klaar om te versturen"},
    {q: "Badkamer Bakker, Zwolle. Douche verplaatsen, nieuwe afvoer, 2 dagen 1 man, tegels levert klant.",
     a: "OFFERTE 2026-121\nBadkamer aanpassen\n\n• Afvoer + leidingwerk: €640\n• Inbouwthermostaat: €385\n• Arbeid (2 dagen): €1.120\n• Afvoer puin: €95\n\nTotaal incl. btw: €2.240\nTegels: door klant geleverd\n\n✓ Klaar om te versturen"},
    {q: "Mevr. Smit, Tilburg. Cv-ketel 15 jaar oud, vervangen door HR-combi CW4. Rookgasafvoer kan blijven.",
     a: "OFFERTE 2026-124\nVervangen cv-ketel\n\n• HR-combiketel CW4: €1.690\n• Montage + inregelen: €545\n• Afvoer oude ketel: €65\n\nTotaal incl. btw: €2.300\nTip: vraag naar een hybride optie (subsidie mogelijk)\n\n✓ Klaar om te versturen"}
  ],
  webshop: [
    {q: "Hoi, ik heb vorige week besteld (#10482) maar nog niks ontvangen?",
     a: "Conceptantwoord:\n\nHoi Sanne,\n\nJe bestelling #10482 is gisteren verzonden met PostNL en wordt morgen tussen 14:00 en 17:00 bezorgd.\n\nTrack & trace: 3SABCD1234567\n\nGroet, Team Lumo\n\n✓ Bestelling gevonden"},
    {q: "Kan ik de sneakers in maat 43 nog ruilen voor 44? Heb ze 1x binnen gedragen.",
     a: "Conceptantwoord:\n\nHoi Mark,\n\nZeker! Binnen 30 dagen kun je gratis ruilen. Maat 44 is op voorraad, ik heb hem voor je gereserveerd.\n\nHet retourlabel staat in je mail.\n\nGroet, Team Lumo\n\n✓ Ruilbeleid toegepast"},
    {q: "Mijn pakket kwam beschadigd aan, de vaas is gebroken 😞",
     a: "Conceptantwoord:\n\nHoi Fatima,\n\nWat vervelend! Stuur je een foto van de schade? Dan sturen we kosteloos een nieuwe vaas, je hoeft niets terug te sturen.\n\nGroet, Team Lumo\n\n⚠ Label: schade · prioriteit hoog"}
  ],
  makelaar: [
    {q: "Tussenwoning 1985, 112 m², label A, 3 slpk, zonnepanelen, tuin zuid, nieuwe keuken 2023, rustige straat in Houten.",
     a: "Licht, duurzaam en instapklaar!\n\nIn een rustige straat in Houten staat deze ruime tussenwoning (112 m²) met energielabel A. Dankzij de zonnepanelen blijft de energierekening laag. De moderne keuken uit 2023 en de zonnige tuin op het zuiden maken het af…\n\n✓ Ook als teaser en social-post"},
    {q: "Bovenwoning centrum Utrecht, 68 m², 2 slpk, dakterras 20 m², VvE €95, label C, opknapper.",
     a: "Wonen boven de stad, met je eigen dakterras!\n\nMidden in het centrum van Utrecht vind je dit appartement van 68 m² met maar liefst 20 m² dakterras. Met twee slaapkamers en een gezonde VvE (€95 p/m) is dit dé kans om iets moois te maken…\n\n✓ Ook in het Engels"},
    {q: "Vrijstaand 1932, 165 m², 5 slpk, kavel 640 m², garage, rand van Zeist, deels gerenoveerd.",
     a: "Karakter, ruimte en rust aan de rand van Zeist\n\nDeze vrijstaande jaren-30 woning (165 m²) op een kavel van 640 m² combineert authentieke details met moderne comfort. Vijf slaapkamers, een garage en het bos op loopafstand…\n\n✓ Lange tekst, teaser en social-post klaar"}
  ],
  administratie: [
    {q: "📷 bon_gamma_0312.jpg",
     a: "Herkend:\nLeverancier: Gamma\nDatum: 3-12-2026\nBedrag: €84,70\nBtw 21%: €14,70\n\nVoorstel grootboek:\n4500 Klein materiaal\n\n✓ Klaar om te boeken"},
    {q: "📨 Mail klant Jansen Bouw: 'Hierbij de stukken voor Q4, de huur van de bus volgt nog.'",
     a: "Samenvatting:\nKlant: Jansen Bouw\nOnderwerp: aangifte btw Q4\n\nOntvangen: 23 bonnen, 4 facturen\nNog nodig:\n• Factuur huur bus nov.\n• Bankafschrift december\n\n✓ Herinnering klaargezet"},
    {q: "📷 tankbon_shell_2811.pdf",
     a: "Herkend:\nLeverancier: Shell\nDatum: 28-11-2026\nBedrag: €96,40\nBtw 21%: €16,73\n\nVoorstel grootboek:\n4310 Brandstof auto\nKenteken: XK-123-B\n\n✓ Klaar om te boeken"}
  ],
  salon: [
    {q: "Hoi! Wat kost balayage en kan ik zaterdag nog terecht?",
     a: "Hoi! 👋 Ik ben de digitale assistent van Studio Noor.\n\nBalayage kost vanaf €145 (incl. knippen en föhnen, ca. 3 uur).\n\nZaterdag is er nog plek om 9:30 en 13:00. 👉 Boek via de agenda\n\nLiever iemand spreken? Dan belt Noor je terug."},
    {q: "Doen jullie ook gellak? En hoe lang blijft dat zitten?",
     a: "Hoi! 💅 Ja, gellak kost €35 (ca. 45 min).\n\nHet blijft gemiddeld 2 tot 3 weken mooi. Verwijderen bij een nieuwe set is gratis.\n\nDeze week nog plek op donderdag 16:00. 👉 Boek via de agenda"},
    {q: "Ik moet mijn afspraak van morgen 11:00 verzetten, kan dat?",
     a: "Geen probleem! 😊\n\nJe afspraak van morgen 11:00 (knippen dames) kan naar:\n• Vrijdag 10:00\n• Vrijdag 15:30\n• Zaterdag 12:00\n\nWelke past jou? Dan zet ik hem direct om."}
  ]
};

const DEMOS = EN ? DEMOS_EN : DEMOS_NL;

// Per bezoek een andere startvolgorde (geen opslag van gegevens: alleen een teller in deze browser)
let visit = 0;
try { visit = (parseInt(localStorage.getItem("atm_visit") || "0", 10) + 1) % 1000; localStorage.setItem("atm_visit", String(visit)); } catch (e) { visit = Math.floor(Math.random() * 3); }
const shown = {};
function nextExample(key) {
  const list = DEMOS[key];
  if (!(key in shown)) shown[key] = visit % list.length; else shown[key] = (shown[key] + 1) % list.length;
  return list[shown[key]];
}

const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const timers = new WeakMap();
function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

function frame(screen, key) {
  const d = APPS[key];
  screen.innerHTML = `<div class="app"><i style="background:${d.color}"></i>${d.app}</div>
    <div class="bub in"></div><div class="bub out" hidden></div><div class="meta">${EN ? "Example · made with AI" : "Voorbeeld · gemaakt met AI"}</div>`;
}

async function play(screen, key) {
  const run = (timers.get(screen) || 0) + 1;
  timers.set(screen, run);
  const ex = nextExample(key);
  frame(screen, key);
  const qi = screen.querySelector(".bub.in"), out = screen.querySelector(".bub.out");
  if (reduce) { qi.textContent = ex.q; out.hidden = false; out.textContent = ex.a; return; }
  // vraag verschijnt rustig
  for (let i = 1; i <= ex.q.length; i += 2) {
    if (timers.get(screen) !== run) return;
    qi.textContent = ex.q.slice(0, i); await sleep(28);
  }
  qi.textContent = ex.q;
  await sleep(700);
  out.hidden = false; out.innerHTML = '<span class="cur"></span>';
  await sleep(900); // "AI denkt na"
  for (let i = 1; i <= ex.a.length; i++) {
    if (timers.get(screen) !== run) return;
    out.textContent = ex.a.slice(0, i);
    const c = document.createElement("span"); c.className = "cur"; out.append(c);
    out.scrollTop = out.scrollHeight;
    await sleep(ex.a[i - 1] === "\n" ? 140 : 32);
  }
  out.textContent = ex.a;
}

const screens = document.querySelectorAll(".screen[data-demo]");
screens.forEach(s => { const k = s.dataset.demo; frame(s, k); s.querySelector(".bub.in").textContent = " "; });

if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      const s = e.target, block = s.closest(".block"), cta = block && block.querySelector(".cta-reveal");
      if (e.isIntersecting) {
        if (!s.dataset.active) { s.dataset.active = "1"; play(s, s.dataset.demo); }
        if (cta) cta.classList.add("on");
      } else {
        delete s.dataset.active; // opnieuw in beeld = volgend voorbeeld
      }
    });
  }, {threshold: 0.6});
  screens.forEach(s => io.observe(s));
} else {
  screens.forEach(s => play(s, s.dataset.demo));
  document.querySelectorAll(".cta-reveal").forEach(c => c.classList.add("on"));
}

// Menu op telefoon en tablet
(function () {
  const k = document.querySelector(".menuknop"), m = document.getElementById("menu"); if (!k || !m) return;
  const zetMenu = open => { m.classList.toggle("open", open); k.setAttribute("aria-expanded", open ? "true" : "false"); };
  k.addEventListener("click", () => zetMenu(!m.classList.contains("open")));
  m.addEventListener("click", e => { if (e.target.closest("a")) zetMenu(false); });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && m.classList.contains("open")) { zetMenu(false); k.focus(); } });
  document.addEventListener("click", e => { if (!e.target.closest("header.top")) zetMenu(false); });
})();

// Knoppen vullen het formulier alvast in
const zet = (id, v) => { const el = document.getElementById(id); if (el && v && (!el.options || [...el.options].some(o => o.value === v))) el.value = v; };
document.querySelectorAll("[data-branche]").forEach(a => a.addEventListener("click", () => zet("branche", a.dataset.branche)));
document.querySelectorAll("[data-pakket]").forEach(a => a.addEventListener("click", () => zet("pakket", a.dataset.pakket)));
// Vanaf een branchepagina: /#aanvragen?b=Makelaar vult de branche alvast in
try { const q = new URLSearchParams(location.search); zet("branche", q.get("branche")); zet("pakket", q.get("pakket")); const st = (q.get("site") || "").slice(0, 80); if (/^[a-z0-9.-]+\.[a-z]{2,}$/i.test(st)) { zet("software", st); zet("taak", (document.documentElement.lang === "en" ? "I would like the website from the free example of " : "Graag de website uit het gratis voorbeeld van ") + st + "."); } } catch (e) {}

// Cookiebanner + Google Analytics 4 (laadt pas na "Accepteren", Consent Mode v2)
const GA_ID = "G-28P11JNPY1", CKEY = "atm-consent";
const ban = document.getElementById("consent");
let keuze = null;
try { const c = JSON.parse(localStorage.getItem(CKEY)); if (c && Date.now() - c.t < 365 * 864e5) keuze = c.k; } catch (e) {}
let gaGeladen = false;
function laadGA() {
  if (gaGeladen) return; gaGeladen = true;
  gtag("consent", "update", {analytics_storage: "granted"});
  const sc = document.createElement("script"); sc.async = true; sc.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
  document.head.append(sc);
  gtag("js", new Date()); gtag("config", GA_ID, {anonymize_ip: true});
}
function kies(ja) {
  keuze = ja ? "ja" : "nee";
  try { localStorage.setItem(CKEY, JSON.stringify({k: keuze, t: Date.now()})); } catch (e) {}
  if (ja) laadGA(); else if (gaGeladen) gtag("consent", "update", {analytics_storage: "denied"});
  if (ban) ban.hidden = true;
}
if (keuze === "ja") laadGA();
else if (!keuze && ban) {
  const toon = () => { if (!keuze) ban.hidden = false; };
  // Telefoon: pas na echt scrollen (of onderaan een korte pagina), zodat de melding het invulveld en de knop bovenaan niet bedekt
  if (matchMedia("(max-width:700px)").matches) {
    const kijk = () => { if (scrollY > 240 || (scrollY > 0 && innerHeight + scrollY >= document.documentElement.scrollHeight - 40)) { removeEventListener("scroll", kijk); toon(); } };
    addEventListener("scroll", kijk, {passive: true}); kijk();
  } else toon();
}
if (ban) ban.addEventListener("click", e => { const b = e.target.closest("button[data-c]"); if (b) kies(b.dataset.c === "yes"); });
document.querySelectorAll("[data-consent-open]").forEach(a => a.addEventListener("click", e => { e.preventDefault(); if (ban) ban.hidden = false; }));
const track = (n, p) => { if (keuze === "ja") gtag("event", n, p || {}); };

// Anonieme klikteller (zelfde Worker als de matchsites; geen cookies, geen IP, geen ID's)
const KT = "https://meten.aitoolmatch.nl/";
const ktBron = (() => {
  const K = "kt_bron"; let bron = null, op = null;
  try { op = sessionStorage.getItem(K); } catch (e) {}
  try {
    const utm = new URLSearchParams(location.search).get("utm_source");
    if (utm) bron = "utm-" + utm.toLowerCase().replace(/[^a-z0-9.-]/g, "").slice(0, 30);
    else if (!document.referrer) bron = op ? null : "direct";
    else {
      const h = new URL(document.referrer).hostname.replace(/^www\./, "");
      if (h !== location.hostname.replace(/^www\./, "")) {
        const L = [[/(^|\.)gemini\.google\./, "gemini"], [/(^|\.)(chatgpt\.com|chat\.openai\.com)$/, "chatgpt"], [/(^|\.)perplexity\.ai$/, "perplexity"], [/(^|\.)copilot\.microsoft\.com$/, "copilot"], [/(^|\.)claude\.ai$/, "claude"], [/(^|\.)google\./, "google"], [/(^|\.)bing\.com$/, "bing"], [/(^|\.)duckduckgo\.com$/, "duckduckgo"], [/(^|\.)ecosia\.org$/, "ecosia"], [/(^|\.)aitoolmatch\.nl$/, "toolmatch"]];
        bron = h.replace(/[^a-z0-9.-]/g, "").slice(0, 40);
        for (const [re, n] of L) if (re.test(h)) { bron = n; break; }
      }
    }
  } catch (e) {}
  if (bron) { try { sessionStorage.setItem(K, bron); } catch (e) {} return bron; }
  return op || "intern";
})();
function ktKlik(label, doel, pos) {
  try {
    if (!window.ktKlik.__ktm && window.ktWacht !== 0) (window.ktWacht = window.ktWacht || []).push([label, pos]); // meet.js laadt later en haalt deze op
    const w = innerWidth || 1200, grof = matchMedia("(pointer: coarse)").matches;
    const d = w < 768 ? "mobiel" : (grof && w < 1280 ? "tablet" : "desktop");
    fetch(KT, {method: "POST", keepalive: true, credentials: "omit", mode: "no-cors", headers: {"Content-Type": "text/plain"},
      body: JSON.stringify({s: "atm", p: location.pathname, l: label, t: doel, b: ktBron, d, k: pos || ""})}).catch(() => {});
  } catch (e) {}
}
const slug = v => String(v || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
document.addEventListener("click", e => {
  const a = e.target.closest("a[href$='#aanvragen'],a[href$='#request']");
  if (!a) return;
  const label = a.dataset.branche ? "cta-" + slug(a.dataset.branche) : a.dataset.pakket ? "pakket-" + slug(a.dataset.pakket) : "cta-algemeen";
  const pos = a.closest(".block") ? "demo-blok" : a.closest(".plan") ? "prijzen" : a.closest("header") ? "menu" : a.closest(".hero") ? "hero" : a.closest(".page") ? "branchepagina" : "overig";
  ktKlik(label, "aitoolmatch.nl/aanvragen", pos);
  track("cta_click", {cta: label, position: pos});
});

// Aanvraag versturen naar de Worker (opslag in Cloudflare D1)
const form = document.getElementById("form"), msg = document.getElementById("msg");
if (form) form.addEventListener("submit", async e => {
  e.preventDefault();
  if (!form.checkValidity()) { msg.textContent = EN ? "Please fill in the required fields and tick the privacy box." : "Vul de verplichte velden in en vink de privacyverklaring aan."; msg.style.color = "#b3261e"; return; }
  const data = Object.fromEntries(new FormData(form));
  delete data.soort; // alleen de keuzeknoppen op home; het veld pakket telt
  if (!data.bedrijf) data.bedrijf = (String(data.email || "").split("@")[1] || "-").slice(0, 80);
  // verbetervraag 19-12: naam is optioneel op /start-2027/; de Worker wil een naam, dus het deel voor de @
  if (!data.naam) data.naam = (String(data.email || "").split("@")[0] || "-").slice(0, 80);
  if (EN) data.taak = "[EN] " + (data.taak || "");
  if (data.via) { data.taak = (data.taak || "") + " | Aangebracht door: " + String(data.via).slice(0, 80); delete data.via; }
  msg.style.color = ""; msg.textContent = EN ? "Sending…" : "Versturen…";
  try {
    const r = await fetch(KT + "aanvraag", {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: JSON.stringify(data)});
    if (!r.ok) throw new Error(r.status);
    ktKlik("aanvraag-" + slug(data.pakket || "onbekend"), "aitoolmatch.nl/aanvraag-verstuurd", slug(data.branche || "-"));
    track("generate_lead", {branche: data.branche || "", pakket: data.pakket || ""});
    form.reset();
    msg.style.color = getComputedStyle(document.documentElement).getPropertyValue("--c-acc").trim()||"#1d7a3a";
    msg.textContent = form.dataset.dank || (/^Website/.test(data.pakket || "") ? (EN ? "Thank you! You'll hear from us within 1 working day." : "Dank je! Je hoort binnen 1 werkdag van ons.") : 0) || (EN ? "Thank you! You'll hear from us within 48 hours, with your demo." : "Dank je! Je hoort binnen 48 uur van ons, met je demo.");
  } catch (err) {
    msg.style.color = "#b3261e";
    // 2-1: lukt versturen niet (storing), dan staat alles wat is ingevuld al in een mail aan ons
    const regels = [[EN ? "Name" : "Naam", data.naam], [EN ? "Company" : "Bedrijf", data.bedrijf], [EN ? "Email" : "E-mail", data.email], [EN ? "Phone" : "Telefoon", data.telefoon], [EN ? "Industry" : "Branche", data.branche], [EN ? "Plan" : "Pakket", data.pakket]];
    const a = document.createElement("a"); a.textContent = "info@toolmatch.nl"; a.style.color = "inherit";
    a.href = "mailto:info@toolmatch.nl?subject=" + encodeURIComponent(EN ? "Request via toolmatch.nl" : "Aanvraag via toolmatch.nl") + "&body=" + encodeURIComponent(String(data.taak || "").replace(/^\[EN\] /, "") + "\n\n" + regels.filter(r => r[1]).map(r => r[0] + ": " + r[1]).join("\n"));
    msg.textContent = EN ? "Sending isn’t working right now. Please email " : "Versturen lukt nu niet. Mail het naar ";
    msg.append(a, EN ? ". Your request is ready to send." : ", je aanvraag staat al klaar.");
    ktKlik("formulier-mislukt", "aitoolmatch.nl/formulier-mislukt", slug(data.pakket || "-"));
  }
});

/* Huisstijl v2: inschuiven bij scrollen + lichtvlek op kaarten */
(function(){
  if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var els=document.querySelectorAll('.block,.trust .tile');
  var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px'});
  els.forEach(function(e){if(e.getBoundingClientRect().top>innerHeight){e.classList.add('rv');io.observe(e)}});
  document.addEventListener('pointermove',function(e){var t=e.target.closest&&e.target.closest('.tile,.plan,.step');if(!t)return;var r=t.getBoundingClientRect();t.style.setProperty('--mx',(e.clientX-r.left)+'px');t.style.setProperty('--my',(e.clientY-r.top)+'px')},{passive:true});
})();
// CRO 9-12: mailadres-klik meten
document.addEventListener("click", e => { const a = e.target.closest("a[href^='mailto:']"); if (a) ktKlik("mail", "mailto", ""); });
// Funnelmeting per sessie (10-12): /meet.js
(function () { if (window.__ktm || document.querySelector("script[src*='meet.js']")) return; var s = document.createElement("script"); s.src = "/meet.js?v=1"; s.defer = true; document.head.appendChild(s); })();

// 12-12 (Dave): chat-popup "Dave" ook op de gewone pagina's (zonder belafspraak); chat.js bepaalt zelf op welke pagina's niet. ?u= wisselt elk uur.
try { if (!document.querySelector("script[src^='/voorbeeld/chat.js']")) { const sc = document.createElement("script"); sc.src = "/voorbeeld/chat.js?u=" + Math.floor(Date.now() / 36e5); sc.defer = true; document.body.appendChild(sc); } } catch (e) {}

// 12-12 klant werft klant: optioneel veld "Aangeraden door een klant van ons?" in het aanvraagformulier; ?via=<naam> vult het in
try {
  const v = new URLSearchParams(location.search).get("via");
  if (form && !EN && !form.querySelector("[name=via]") && (v || form.querySelector("#software"))) {
    const knop = form.querySelector("button[type=submit], .btn[type=submit]");
    const d = document.createElement("div"); d.className = "f";
    d.innerHTML = '<label for="via">Aangeraden door een klant van ons? Dan is je eerste maand gratis.</label><input id="via" name="via" maxlength="80" placeholder="Naam of bedrijf (mag leeg)">';
    const plek = form.querySelector("#software")?.closest(".f") || form.querySelector("#taak")?.closest(".f");
    if (plek) plek.after(d); else if (knop) knop.before(d);
    if (v) d.querySelector("input").value = v.slice(0, 80);
  }
} catch (e) {}
/* Apple-rust 14-12: branchevoorbeelden als tabbladen, één tegelijk zichtbaar */
(function () {
  var bl = [].slice.call(document.querySelectorAll("main > article.block[id]"));
  if (bl.length < 2) return;
  var ids = bl.map(function (b) { return b.id; });
  var bar = document.createElement("div");
  bar.className = "bt-tabs"; bar.setAttribute("role", "tablist");
  bar.setAttribute("aria-label", document.documentElement.lang === "en" ? "Examples by industry" : "Voorbeelden per branche");
  var btns = bl.map(function (b) {
    var l = b.querySelector(".label"), t = document.createElement("button");
    t.type = "button"; t.setAttribute("role", "tab"); t.setAttribute("aria-controls", b.id);
    t.textContent = l ? l.textContent.trim() : b.id; t.dataset.id = b.id;
    bar.appendChild(t); return t;
  });
  bl[0].parentNode.insertBefore(bar, bl[0]);
  function kies(id) {
    bl.forEach(function (b, i) {
      var on = b.id === id;
      b.classList.toggle("bt-uit", !on);
      btns[i].setAttribute("aria-selected", on ? "true" : "false");
      btns[i].tabIndex = on ? 0 : -1;
      if (on) b.classList.add("in");
    });
  }
  bar.addEventListener("click", function (e) {
    var t = e.target.closest("button"); if (!t) return;
    kies(t.dataset.id);
    try { ktKlik("branchetab", "tab", t.dataset.id); } catch (_) {}
  });
  bar.addEventListener("keydown", function (e) {
    var i = btns.indexOf(document.activeElement); if (i < 0) return;
    var n = e.key === "ArrowRight" ? i + 1 : e.key === "ArrowLeft" ? i - 1 : -9;
    if (n === -9) return; e.preventDefault();
    n = (n + btns.length) % btns.length; kies(ids[n]); btns[n].focus();
  });
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href^='#']"); if (!a) return;
    var id = a.getAttribute("href").slice(1); if (ids.indexOf(id) < 0) return;
    e.preventDefault(); kies(id);
    bar.scrollIntoView({behavior: "smooth", block: "start"});
    if (history.replaceState) history.replaceState(null, "", "#" + id);
  });
  var h = location.hash.slice(1);
  kies(ids.indexOf(h) >= 0 ? h : ids[0]);
  if (ids.indexOf(h) >= 0) setTimeout(function () { bar.scrollIntoView({block: "start"}); }, 60);
})();

// Startaanbod 2027 (Dave 27-12: 3 maanden gratis alleen bij een jaar): rustige balk bovenaan elke gewone pagina. Geen einddatum, geen urgentie (art. 15.9).
(function () {
  try {
    var p = location.pathname;
    if (/^\/(en\/)?(voorbeeld|betalen|betaald|start-2027|pilot|algemene-voorwaarden|terms|verwerkersovereenkomst|data-processing-agreement|demo|afmelden|correcties|koppelingen|klant|portaal|assistent\/app)/.test(p)) return;
    if (document.querySelector(".s27-balk") || sessionStorage.getItem("s27-weg") || /[?&]bestel=1/.test(location.search)) return;
    var en = document.documentElement.lang === "en";
    var b = document.createElement("div");
    b.className = "s27-balk";
    b.setAttribute("role", "region");
    b.setAttribute("aria-label", en ? "Start 2027 offer" : "Startaanbod 2027");
    var t = document.createElement("span");
    var kort = window.innerWidth < 700;
    t.innerHTML = en
      ? (kort ? '<b>Start 2027 right:</b> 3 months free with a yearly plan. ' : '<b>Start 2027 right:</b> pay for your website by the year and get 3 months free. ')
      : (kort ? '<b>Start 2027 goed:</b> 3 maanden gratis bij een jaar. ' : '<b>Start 2027 goed:</b> kies je website voor een jaar en krijg 3 maanden gratis. ');
    var a = document.createElement("a");
    a.href = en ? "/en/start-2027/" : (p.indexOf("/website-maken/") === 0 ? "#live" : "/website-maken/?start=1");
    if (!en && p.indexOf("/website-maken/") === 0) a.setAttribute("data-wm-pakket", "Website afmaken per jaar");
    a.textContent = en ? (kort ? "See offer" : "See the offer") : (kort ? "Bekijk" : "Bestel met startaanbod");
    a.addEventListener("click", function () { if (window.ktKlik) ktKlik("s27-balk", location.hostname + p, ""); });
    var x = document.createElement("button");
    x.type = "button"; x.textContent = "×"; x.setAttribute("aria-label", en ? "Close" : "Sluiten");
    x.addEventListener("click", function () { b.remove(); try { sessionStorage.setItem("s27-weg", "1"); } catch (e) {} });
    t.appendChild(a); b.appendChild(t); b.appendChild(x);
    var h = document.querySelector("header"); if (h && h.parentNode) h.parentNode.insertBefore(b, h); else document.body.insertBefore(b, document.body.firstChild);
  } catch (e) {}
})();
