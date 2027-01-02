// Websitemaker (pc-versie samengevoegd met live 9-12): sjabloon WMSite + UI. Bron pc: site-template.js + maker-ui.js
// Websitemaker sjabloon: bouwt de HTML van de voorbeeldsite. Gedeeld door maker.js (browser) en leads/maak-voorbeelden.mjs (Node).
const WMSite = (() => {
const esc = s => String(s || "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const cssUrl = u => String(u || "").replace(/["'()\\\s]/g, encodeURIComponent);
const B = {
  makelaar: {w: "Makelaar", kop: p => `Uw woning verkopen in ${p}? <em>Wij kennen de buurt</em>`, intro: "Eerlijk advies, een scherpe vraagprijs en korte lijnen, van eerste bezichtiging tot de sleutel.", cta: "Gratis waardebepaling", d: ["Verkopen", "Aankopen", "Verhuur", "Taxaties"], t: {Verkopen: "Een vraagprijs en verkoopplan die passen bij uw woning.", Aankopen: "Wij bieden met u mee en zien wat een ander mist.", Verhuur: "Huurders gezocht, gescreend en goed begeleid.", Taxaties: "Gevalideerde taxatie voor hypotheek of erfenis."}, u: [["Lokaal", "we kennen de buurt"], ["Persoonlijk", "één vast aanspreekpunt"], ["Snel", "binnen één werkdag reactie"]], blok: "Nieuw in de verkoop", items: ["Eengezinswoning", "Appartement", "Vrijstaande woning"]},
  hovenier: {w: "Hovenier", kop: p => `Een tuin om in te leven, <em>aangelegd in ${p}</em>`, intro: "Ontwerp, aanleg en onderhoud uit één hand.", cta: "Plan een tuingesprek", d: ["Tuinontwerp", "Tuinaanleg", "Tuinonderhoud", "Bestrating"], t: {Tuinontwerp: "Een ontwerp dat past bij uw huis en hoe u leeft.", Tuinaanleg: "Van grondwerk tot beplanting, netjes opgeleverd.", Tuinonderhoud: "Het hele jaar een verzorgde tuin.", Bestrating: "Terras, paden en opritten die blijven liggen."}, u: [["Uit één hand", "ontwerp, aanleg, onderhoud"], ["Vakmanschap", "eigen hoveniers"], ["Regio", "en omgeving"]], blok: "Tuinen die we maakten", items: ["Familietuin met terras", "Strakke stadstuin", "Onderhoud het hele jaar"]},
  aannemer: {w: "Aannemer", kop: p => `Verbouwen in ${p}? <em>Eén aanspreekpunt</em>`, intro: "Aanbouw, renovatie of nieuwbouw: vakkundig gebouwd en netjes opgeleverd.", cta: "Vraag een offerte aan", d: ["Aanbouw en uitbouw", "Renovatie", "Nieuwbouw", "Onderhoud"], t: {}, u: [["Eén aanspreekpunt", "van plan tot oplevering"], ["Eigen vakmensen", "geen losse ploegen"], ["Regio", "en omgeving"]], blok: "Recente projecten", items: ["Uitbouw met lichtstraat", "Complete renovatie", "Vrijstaande nieuwbouw"]},
  schilder: {w: "Schilder", kop: p => `Strak schilderwerk in ${p}, <em>binnen en buiten</em>`, intro: "Duurzame verf, nette afwerking en een planning waar u op kunt rekenen.", cta: "Vraag een offerte aan", d: ["Buitenschilderwerk", "Binnenschilderwerk", "Houtrotherstel", "Behangen"], t: {}, u: [["Netjes", "schoon opgeleverd"], ["Planning", "afspraak is afspraak"], ["Regio", "en omgeving"]], blok: "Recent werk", items: ["Kozijnen en deuren", "Woonkamer en hal", "Houtrot hersteld"]},
  installateur: {w: "Installateur", kop: p => `Installatiewerk in ${p}, <em>goed geregeld</em>`, intro: "Verwarming, elektra, water en duurzame energie: advies, installatie en onderhoud.", cta: "Plan een afspraak", d: ["Verwarming", "Elektra", "Sanitair", "Duurzame energie"], t: {}, u: [["Erkend", "vakkundig geïnstalleerd"], ["Service", "ook voor onderhoud"], ["Regio", "en omgeving"]], blok: "Recent werk", items: ["Warmtepomp", "Groepenkast", "Nieuwe badkamer"]},
  groothandel: {w: "Groothandel", kop: p => `Alles voor de vakman, <em>snel geleverd</em>`, intro: "Een breed assortiment, deskundig advies en levering waar u op kunt bouwen.", cta: "Neem contact op", d: ["Assortiment", "Advies", "Levering", "Service"], t: {}, u: [["Assortiment", "breed en op voorraad"], ["Levering", "snel en betrouwbaar"], ["Advies", "van specialisten"]], blok: "Uitgelicht", items: ["Assortiment", "Advies op maat", "Logistiek"]},
  salon: {w: "Salon", kop: p => `Even tijd voor jezelf, <em>in hartje ${p}</em>`, intro: "Persoonlijk advies, een fijne behandeling en online een afspraak maken wanneer het jou uitkomt.", cta: "Maak een afspraak", d: ["Knippen", "Kleuren", "Behandelingen", "Producten"], t: {}, u: [["Persoonlijk", "advies op maat"], ["Online", "afspraak maken"], ["Centraal", "goed bereikbaar"]], blok: "Onze salon", items: ["Kleuradvies", "Behandelruimte", "Onze producten"]},
  garage: {w: "Autobedrijf", kop: p => `Onderhoud en APK in ${p}, <em>eerlijk geprijsd</em>`, intro: "Alle merken, heldere afspraken en je auto snel weer op de weg.", cta: "Plan je onderhoud", d: ["APK", "Onderhoud", "Banden", "Occasions"], t: {}, u: [["Alle merken", "één adres"], ["Helder", "prijs vooraf"], ["Regio", "en omgeving"]], blok: "Occasions", items: ["Compacte hatchback", "Ruime stationwagen", "Zuinige hybride"]},
  horeca: {w: "Horeca", kop: p => `Welkom in ${p}, <em>schuif aan</em>`, intro: "Goed eten, een warme ontvangst en een plek waar je graag terugkomt.", cta: "Reserveer een tafel", d: ["Lunch", "Diner", "Borrel", "Groepen"], t: {}, u: [["Vers", "met de seizoenen"], ["Gastvrij", "voor iedereen"], ["Centraal", "goed bereikbaar"]], blok: "Bij ons", items: ["Het terras", "De keuken", "Groepen"]},
  winkel: {w: "Winkel", kop: p => `Uw winkel in ${p}, <em>met advies erbij</em>`, intro: "Een zorgvuldig gekozen assortiment en eerlijk advies, in de winkel en online.", cta: "Bekijk het assortiment", d: ["Assortiment", "Advies", "Service", "Bestellen"], t: {}, u: [["Advies", "van mensen met kennis"], ["Service", "ook na aankoop"], ["Lokaal", "in de buurt"]], blok: "Uitgelicht", items: ["Nieuw binnen", "Favorieten", "Cadeau-ideeën"]},
  zakelijk: {w: "Zakelijke dienstverlening", kop: p => `Uw partner in ${p}, <em>helder en betrokken</em>`, intro: "Deskundig advies en persoonlijke begeleiding voor ondernemers en organisaties.", cta: "Plan een kennismaking", d: ["Advies", "Begeleiding", "Uitvoering", "Ondersteuning"], t: {}, u: [["Persoonlijk", "vast aanspreekpunt"], ["Deskundig", "ervaren team"], ["Helder", "duidelijke afspraken"]], blok: "Zo werken we", items: ["Kennismaking", "Plan van aanpak", "Uitvoering"]},
  zorg: {w: "Zorg", kop: p => `Zorg dichtbij in ${p}, <em>met aandacht</em>`, intro: "Persoonlijke zorg en begeleiding, met tijd voor de mens.", cta: "Neem contact op", d: ["Behandeling", "Begeleiding", "Advies", "Informatie"], t: {}, u: [["Persoonlijk", "tijd voor u"], ["Deskundig", "geregistreerd"], ["Dichtbij", "goed bereikbaar"]], blok: "Onze praktijk", items: ["Ons team", "De praktijk", "Werkwijze"]},
  webshop: {w: "Webshop", kop: () => `Snel in huis, <em>zorgvuldig gekozen</em>`, intro: "Een assortiment waar we achter staan, snelle verzending en service als er iets is.", cta: "Bekijk de collectie", d: ["Collectie", "Verzending", "Retour", "Service"], t: {}, u: [["Snel", "vandaag besteld, snel in huis"], ["Service", "persoonlijk geholpen"], ["Retour", "zonder gedoe"]], blok: "Populair", items: ["Nieuw binnen", "Bestsellers", "Cadeau-ideeën"]},
  anders: {w: "Bedrijf", kop: (p, n, d) => d ? `${esc(n)}: <em>${esc(d)}${p ? " in " + p : ""}</em>` : `Welkom bij ${esc(n)}${p ? ` <em>in ${p}</em>` : ""}`, intro: "", cta: "Neem contact op", d: ["Advies", "Uitvoering", "Onderhoud", "Service"], t: {}, u: [["Persoonlijk", "vast aanspreekpunt"], ["Betrokken", "korte lijnen"], ["Regio", "en omgeving"]], blok: "Ons werk", items: ["Project één", "Project twee", "Project drie"]}
};
// Engelse versie (/en/demo/): zelfde sjabloon, eigen teksten. Kies met c.taal = "en".
const B_EN = {
  makelaar: {w: "Real estate", kop: p => `Selling your home in ${p}? <em>We know the area</em>`, intro: "Honest advice, a sharp asking price and short lines, from the first viewing to the keys.", cta: "Free valuation", d: ["Selling", "Buying", "Rentals", "Valuations"], t: {}, u: [["Local", "we know the area"], ["Personal", "one point of contact"], ["Fast", "reply within one working day"]], blok: "New on the market", items: ["Family home", "Apartment", "Detached house"]},
  hovenier: {w: "Landscaping", kop: p => `A garden to live in, <em>built in ${p}</em>`, intro: "Design, build and maintenance from one team.", cta: "Plan a garden visit", d: ["Garden design", "Landscaping", "Maintenance", "Paving"], t: {}, u: [["One team", "design, build, maintenance"], ["Craftsmanship", "our own gardeners"], ["Region", "and surroundings"]], blok: "Gardens we made", items: ["Family garden with terrace", "Modern city garden", "Year-round maintenance"]},
  aannemer: {w: "Contractor", kop: p => `Building or remodeling in ${p}? <em>One point of contact</em>`, intro: "Extensions, renovations and new builds: built with skill and delivered clean.", cta: "Request a quote", d: ["Extensions", "Renovation", "New builds", "Maintenance"], t: {}, u: [["One contact", "from plan to handover"], ["Our own crew", "no loose teams"], ["Region", "and surroundings"]], blok: "Recent projects", items: ["Extension with skylight", "Full renovation", "Detached new build"]},
  schilder: {w: "Painter", kop: p => `Clean paintwork in ${p}, <em>inside and out</em>`, intro: "Durable paint, a neat finish and a schedule you can count on.", cta: "Request a quote", d: ["Exterior painting", "Interior painting", "Wood repair", "Wallpapering"], t: {}, u: [["Neat", "delivered clean"], ["On schedule", "a deal is a deal"], ["Region", "and surroundings"]], blok: "Recent work", items: ["Frames and doors", "Living room and hall", "Wood repaired"]},
  installateur: {w: "HVAC and plumbing", kop: p => `Installation work in ${p}, <em>done right</em>`, intro: "Heating, electrical, plumbing and renewable energy: advice, installation and service.", cta: "Book an appointment", d: ["Heating", "Electrical", "Plumbing", "Renewable energy"], t: {}, u: [["Certified", "installed with skill"], ["Service", "maintenance too"], ["Region", "and surroundings"]], blok: "Recent work", items: ["Heat pump", "Electrical panel", "New bathroom"]},
  groothandel: {w: "Wholesale", kop: () => `Everything for the trade, <em>delivered fast</em>`, intro: "A wide range, expert advice and delivery you can build on.", cta: "Get in touch", d: ["Range", "Advice", "Delivery", "Service"], t: {}, u: [["Range", "wide and in stock"], ["Delivery", "fast and reliable"], ["Advice", "from specialists"]], blok: "Featured", items: ["Range", "Tailored advice", "Logistics"]},
  salon: {w: "Salon", kop: p => `Time for yourself, <em>in ${p}</em>`, intro: "Personal advice, a treatment you enjoy and online booking whenever it suits you.", cta: "Book an appointment", d: ["Cuts", "Color", "Treatments", "Products"], t: {}, u: [["Personal", "advice that fits you"], ["Online", "book any time"], ["Central", "easy to reach"]], blok: "Our salon", items: ["Color advice", "Treatment room", "Our products"]},
  garage: {w: "Auto repair", kop: p => `Car service and repair in ${p}, <em>fairly priced</em>`, intro: "All makes, clear agreements and your car back on the road quickly.", cta: "Book your service", d: ["Inspection", "Service", "Tires", "Used cars"], t: {}, u: [["All makes", "one address"], ["Clear", "price up front"], ["Region", "and surroundings"]], blok: "Used cars", items: ["Compact hatchback", "Roomy estate", "Efficient hybrid"]},
  horeca: {w: "Restaurant", kop: p => `Welcome in ${p}, <em>take a seat</em>`, intro: "Good food, a warm welcome and a place you like to come back to.", cta: "Book a table", d: ["Lunch", "Dinner", "Drinks", "Groups"], t: {}, u: [["Fresh", "with the seasons"], ["Hospitable", "for everyone"], ["Central", "easy to reach"]], blok: "At our place", items: ["The terrace", "The kitchen", "Groups"]},
  winkel: {w: "Shop", kop: p => `Your shop in ${p}, <em>with real advice</em>`, intro: "A carefully chosen range and honest advice, in store and online.", cta: "See the range", d: ["Range", "Advice", "Service", "Ordering"], t: {}, u: [["Advice", "from people who know"], ["Service", "after your purchase too"], ["Local", "around the corner"]], blok: "Featured", items: ["New in", "Favorites", "Gift ideas"]},
  zakelijk: {w: "Business services", kop: p => `Your partner in ${p}, <em>clear and involved</em>`, intro: "Expert advice and personal guidance for businesses and organizations.", cta: "Plan a first meeting", d: ["Advice", "Guidance", "Execution", "Support"], t: {}, u: [["Personal", "one point of contact"], ["Expert", "experienced team"], ["Clear", "plain agreements"]], blok: "How we work", items: ["First meeting", "Plan", "Execution"]},
  zorg: {w: "Health care", kop: p => `Care close by in ${p}, <em>with attention</em>`, intro: "Personal care and guidance, with time for people.", cta: "Get in touch", d: ["Treatment", "Guidance", "Advice", "Information"], t: {}, u: [["Personal", "time for you"], ["Expert", "registered"], ["Close by", "easy to reach"]], blok: "Our practice", items: ["Our team", "The practice", "How we work"]},
  webshop: {w: "Online store", kop: () => `At your door fast, <em>chosen with care</em>`, intro: "A range we stand behind, fast shipping and service when something is up.", cta: "See the collection", d: ["Collection", "Shipping", "Returns", "Service"], t: {}, u: [["Fast", "ordered today, soon at your door"], ["Service", "personal help"], ["Returns", "without hassle"]], blok: "Popular", items: ["New in", "Bestsellers", "Gift ideas"]},
  anders: {w: "Business", kop: (p, n, d) => d ? `${esc(n)}: <em>${esc(d)}${p ? " in " + p : ""}</em>` : `Welcome to ${esc(n)}${p ? ` <em>in ${p}</em>` : ""}`, intro: "", cta: "Get in touch", d: ["Advice", "Execution", "Maintenance", "Service"], t: {}, u: [["Personal", "one point of contact"], ["Involved", "short lines"], ["Region", "and surroundings"]], blok: "Our work", items: ["Project one", "Project two", "Project three"]}
};
const S = {
  klassiek: {k: "#13294b", a: "#c8102e", z: "#f4f1ec", ht: "#fff"},
  licht: {k: "#2d6a4f", a: "#d98e2b", z: "#f5f8f3", ht: "#14231a"},
  modern: {k: "#111111", a: "#16a34a", z: "#f4f4f5", ht: "#fff"}
};
// ---- kleurhulpjes ----
const hex2 = h => { h = String(h || "").trim().toLowerCase(); if (/^#[0-9a-f]{3}$/.test(h)) h = "#" + h[1] + h[1] + h[2] + h[2] + h[3] + h[3]; return /^#[0-9a-f]{6}$/.test(h) ? h : ""; };
const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const lum = h => { const c = rgb(h).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
const contrast = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
const mix = (h, m, t) => { const a = rgb(h), b = rgb(m); return "#" + a.map((v, i) => Math.round(v + (b[i] - v) * t).toString(16).padStart(2, "0")).join(""); };
const donkerGenoeg = (h, op = "#ffffff", min = 4.5) => { let c = h, i = 0; while (contrast(c, op) < min && i++ < 12) c = mix(c, "#000000", 0.12); return c; };

// Geen bruikbare accentkleur op de site: kies een knopkleur die bij de merkkleur past (complementair of buurkleur), niet altijd rood
const hsl2hex = (h, s, l) => { const f = n => { const k = (n + h / 30) % 12, a = s * Math.min(l, 1 - l); return Math.round(255 * (l - a * Math.max(-1, Math.min(k - 3, 9 - k, 1)))).toString(16).padStart(2, "0"); }; return "#" + f(0) + f(8) + f(4); };
const tint = h => { const [r, g, b] = rgb(h).map(v => v / 255), mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn; if (!d) return 0; let t = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; t *= 60; return t < 0 ? t + 360 : t; };
function knopBij(merk, k) {
  // Warme oranje knop past bij blauw, groen, paars en grijs; bij rode/oranje/gele merken een petrol knop
  const [r, g, b] = rgb(merk), grijs = Math.max(r, g, b) - Math.min(r, g, b) < 40, h0 = tint(merk);
  const tinten = !grijs && (h0 < 65 || h0 >= 330) ? [192, 205, 175] : [26, 32, 20];
  for (const h of tinten) for (const l of [0.42, 0.38, 0.34, 0.46]) for (const s of [0.85, 0.7]) {
    const c = hsl2hex(h, s, l); if (contrast(c, "#ffffff") >= 3 && contrast(c, k) >= 1.3) return c;
  }
  return "";
}
function site(c) {
  const en = c.taal === "en", T = (nl, eng) => en ? eng : nl, BT = en ? B_EN : B;
  const b = BT[c.branche] || BT.anders, sc = c.scan || {};
  const st = S[c.stijl] || S.klassiek;
  // Merkkleur uit de scan (logo of site) gaat voor; de stijl bepaalt dan alleen de opbouw
  const merk = hex2(c.kleur), acc = hex2(sc.accent);
  const k = merk ? donkerGenoeg(merk) : st.k;
  let a = acc && contrast(acc, "#ffffff") >= 3 ? acc : merk ? (contrast(merk, "#ffffff") >= 3 ? merk : donkerGenoeg(merk, "#ffffff", 3)) : st.a;
  // Knopkleur moet afsteken tegen de merkkleur: zo nodig lichter maken, anders de stijlkleur
  if (contrast(a, k) < 1.8) { let t = a, i = 0; while (contrast(t, k) < 2 && i++ < 10) t = mix(t, "#ffffff", 0.12); a = contrast(t, k) >= 2 && contrast(t, "#ffffff") >= 2.6 ? t : merk ? knopBij(merk, k) || (contrast(st.a, k) >= 1.8 ? st.a : "#c8102e") : (contrast(st.a, k) >= 1.8 ? st.a : "#c8102e"); }
  const z = merk ? mix(merk, "#ffffff", 0.93) : st.z;
  const modern = c.stijl === "modern", licht = c.stijl === "licht";
  const foto = (sc.fotos || [])[0] || "";
  const heroBg = modern ? "linear-gradient(120deg,#0b0b0b,#1c1c1c)" : licht ? `linear-gradient(180deg,${z},#fff)` : foto ? `linear-gradient(110deg,${k}f5,${k}e0 50%,${k}b3)` : `linear-gradient(110deg,${k}f7,${k}d9 50%,${k}80)`;
  const heroDonker = modern ? "#111111" : k;
  const em = licht ? k : [modern && !merk ? "#5be07a" : "", mix(a, "#ffffff", 0.45), merk ? mix(merk, "#ffffff", 0.55) : "", "#ffd27a"].find(x => x && contrast(x, heroDonker) >= 3.2 && Math.max(...rgb(x)) - Math.min(...rgb(x)) > 40) || "#ffd27a";
  const heroTxt = licht ? "#14231a" : "#fff";
  const logoLicht = !!c.logoLicht; // wit/licht logo: kopbalk in merkkleur

  const naamRaw = c.naam || T("Jouw bedrijf", "Your business"), naam = esc(naamRaw), plaats = esc(c.plaats || "");
  // Diensten: uit de scan met eigen teksten, anders uit het veld (zonder verzonnen standaardzin)
  const rijk = (sc.dienstenRijk || []).filter(d => d && d.naam);
  const veld = c.diensten.split(",").map(x => x.trim()).filter(Boolean);
  const dl = (rijk.length && c.dienstenOngewijzigd ? rijk : veld.map(n => ({naam: n, tekst: (rijk.find(r => r.naam.toLowerCase() === n.toLowerCase()) || {}).tekst || b.t[n] || ""}))).slice(0, 6);
  const dien = dl.map(d => `<div class="d"><h3>${esc(d.naam)}</h3>${d.tekst ? `<p>${esc(d.tekst)}</p>` : ""}</div>`).join("");
  const kop = sc.kop && c.kopUitScan ? esc(sc.kop) : b.kop(plaats || T("uw regio", "your area"), naamRaw, dl[0] && dl[0].naam);
  const intro = c.trots || sc.intro || b.intro;
  const cta = sc.cta || b.cta;
  let usps = (sc.usps && sc.usps.length === 3 ? sc.usps.map(u => [u.t, u.s]) : b.u.map(([t, s]) => t === "Regio" || t === "Region" ? [c.plaats || t, s] : [t, s]));
  const fotos = (sc.fotos || []).slice(1, 4);
  const bs = sc.bijschrift || {};
  const items = fotos.length >= 3
    ? fotos.map(f => `<div class="h"><div class="i" style="background-image:url('${cssUrl(f)}')"></div>${bs[f] ? `<b>${esc(bs[f].charAt(0).toUpperCase() + bs[f].slice(1))}</b><span>${plaats || "&nbsp;"}</span>` : ""}</div>`).join("")
    : b.items.map(x => `<div class="h"><div class="i"></div><b>${esc(x)}</b><span>${plaats || "&nbsp;"}</span></div>`).join("");
  // Rijk aanbod (startvoorbeeld): foto, status, prijs en kenmerken per woning
  const aanbod = (sc.aanbod || []).filter(x => x && x.titel);
  const kaart = x => `<div class="h ab" data-aanbod><div class="i" style="background-image:url('${cssUrl(x.foto)}')">${x.status ? `<em>${esc(x.status)}</em>` : ""}</div><b>${esc(x.titel)}</b><span>${esc(x.wijk)}${plaats ? ", " + plaats : ""}</span>${(x.kenm || []).length ? `<small>${x.kenm.map(esc).join(" · ")}</small>` : ""}${x.prijs ? `<strong>${esc(x.prijs)}</strong>` : ""}</div>`;
  const itemsHtml = aanbod.length ? aanbod.slice(0, 9).map(kaart).join("") : items;
  const ww = (sc.werkwijze || []).filter(x => x && x.t);
  const wwHtml = ww.length ? `<section class="sec ww"><div class="w"><h2>Zo werken wij</h2><div class="wl">${ww.map((x, i) => `<div><i>${i + 1}</i><h3>${esc(x.t)}</h3><p>${esc(x.s)}</p></div>`).join("")}</div>${sc.werkFoto ? `<div class="wf" style="background-image:url('${cssUrl(sc.werkFoto)}')"></div>` : ""}</div></section>` : "";
  const rv = (sc.reviews || []).filter(x => x && x.tekst);
  const rvHtml = rv.length ? `<section class="sec z rvs"><div class="w"><h2>Wat klanten zeggen${sc.rating && sc.rating.score ? `<span class="sc">${esc(String(sc.rating.score))} / ${esc(String(sc.rating.max || 10))}</span>` : ""}</h2><div class="rl">${rv.slice(0, 3).map(x => `<figure><blockquote>${esc(x.tekst)}</blockquote><figcaption><b>${esc(x.naam)}</b>${x.wijk ? `<span>${esc(x.wijk)}</span>` : ""}</figcaption></figure>`).join("")}</div></div></section>` : "";
  const tm = (sc.team || []).filter(x => x && x.naam);
  const ini = n => String(n).split(/\s+/).filter(w => /^[A-Z]/.test(w)).map(w => w[0]).slice(0, 2).join("");
  const tmHtml = tm.length ? `<section class="sec tms"><div class="w"><h2>Ons team</h2><div class="tl">${tm.map(x => `<div><i>${esc(ini(x.naam))}</i><b>${esc(x.naam)}</b><span>${esc(x.rol || "")}</span>${x.tekst ? `<p>${esc(x.tekst)}</p>` : ""}</div>`).join("")}</div></div></section>` : "";
  const fq = (sc.faq || []).filter(x => x && x.v && x.a);
  const fqHtml = fq.length ? `<section class="sec fqs"><div class="w"><h2>Veelgestelde vragen</h2><div class="fl">${fq.map(x => `<details><summary>${esc(x.v)}</summary><p>${esc(x.a)}</p></details>`).join("")}</div></div></section>` : "";
  const rijkCss = () => !(aanbod.length || ww.length || rv.length || tm.length || fq.length) ? "" : `
.ab .i{position:relative;height:200px}.ab .i em{position:absolute;left:12px;top:12px;background:#fff;color:${k};font-style:normal;font-size:12px;font-weight:700;padding:4px 10px;border-radius:99px}.ab small{display:block;padding:0 14px;font-size:13px;color:#5a6472}.ab strong{display:block;padding:8px 14px 16px;font-size:16px;color:${k}}.hs .ab{border:1px solid #ececec}.hs:not(.alle) .ab:nth-child(n+4){display:none}
.wl{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}.wl i{display:flex;width:34px;height:34px;border-radius:50%;border:1.5px solid ${a};color:${a};font-style:normal;font-weight:700;align-items:center;justify-content:center;margin-bottom:12px}.wl h3{font-size:17px;color:${k};margin-bottom:6px}.wl p{font-size:14.5px;color:#5a6472}.wf{height:300px;border-radius:16px;background-size:cover;background-position:center;margin-top:36px}
.rvs h2{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap}.rvs .sc{font-family:Inter,sans-serif;font-size:15px;font-weight:600;color:#5a6472}.rl{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.rl figure{background:#fff;border-radius:14px;padding:24px;display:flex;flex-direction:column;justify-content:space-between;gap:18px}.rl blockquote{font-size:15.5px;line-height:1.6;color:#2a3340}.rl figcaption b{display:block;color:${k};font-size:14.5px}.rl figcaption span{font-size:13px;color:#5a6472}
.tl{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}.tl i{display:flex;width:64px;height:64px;border-radius:50%;background:${z};color:${k};font-style:normal;font-family:${kopFam};font-size:20px;align-items:center;justify-content:center;margin-bottom:14px}.tl b{display:block;color:${k}}.tl span{display:block;font-size:13.5px;color:${a};font-weight:600;margin:2px 0 8px}.tl p{font-size:14px;color:#5a6472}
.fl{max-width:760px}.fl details{border-bottom:1px solid #e6e6e6;padding:16px 0}.fl summary{cursor:pointer;font-weight:600;color:${k};font-size:16px;list-style:none;display:flex;justify-content:space-between;gap:16px}.fl summary::-webkit-details-marker{display:none}.fl summary:after{content:"+";font-weight:400;font-size:22px;line-height:1;color:${a}}.fl details[open] summary:after{content:"−"}.fl p{margin-top:10px;color:#4a5462;font-size:15px;max-width:44em}
@media(max-width:900px){.wl,.tl{grid-template-columns:1fr 1fr}.rl{grid-template-columns:1fr}}@media(max-width:640px){.wl,.tl{grid-template-columns:1fr}.wf{height:200px}.ab .i{height:190px}}`;
  const ct = sc.contact || {};
  const adres = !(ct.straat || ct.postcode) ? "" : [ct.straat,[ct.postcode, ct.plaats || c.plaats].filter(Boolean).join(" ")].filter(Boolean).map(esc).join("<br>");
  const contactHtml = (ct.telefoon || ct.email || adres) ? `<section class="sec" id="contact"><div class="w cg"><div><h2>Contact</h2><p class="lead">${T(esc(cta) + "? We horen graag van u.", "Questions or plans? We would love to hear from you.")}</p></div><div class="cb">${adres ? `<p><b>${T("Adres", "Address")}</b><br>${adres}</p>` : ""}${ct.telefoon ? `<p><b>${T("Telefoon", "Phone")}</b><br>${esc(ct.telefoon)}</p>` : ""}${ct.email ? `<p><b>${T("E-mail", "Email")}</b><br>${esc(ct.email)}</p>` : ""}${ct.open ? `<p><b>${T("Openingstijden", "Opening hours")}</b><br>${esc(ct.open)}</p>` : ""}</div></div></section>` : "";
  const over = sc.over ? `<section class="sec${rv.length ? "" : " z"}"><div class="w og"><div><h2>${T("Over", "About")} ${naam}</h2><p class="lead">${esc(sc.over)}</p></div>${(sc.fotos || [])[4] ? `<div class="of" style="background-image:url('${cssUrl(sc.fotos[4])}')"></div>` : ""}</div></section>` : "";
  const soc = Object.keys(sc.social || {}).map(s => `<span>${esc(s.charAt(0).toUpperCase() + s.slice(1))}</span>`).join("");
  // Menu van de eigen site alleen gebruiken als het er netjes uitziet: geen namen (reviews), geen kleine letters, minstens 3 echte items
  const geenMenu = t => { const w = String(t).trim().split(/\s+/); return /^(home|contact|welkom|menu|diensten|over ons|nieuws|blog|reviews?|ervaringen)$/i.test(t.trim()) || /^[a-zà-ÿ]/.test(t.trim()) || (w.length >= 2 && w.length <= 4 && w.every(x => /^[A-Za-zÀ-ÿ'’-]+$/.test(x)) && !/werk|onderhoud|advies|aanleg|ontwerp|installat|verkoop|aankoop|taxat|verhuur|behandel|tuin|keuken|badkamer|reparat|service|zorg|les|huur|kopen|lunch|diner|taart|brood|kleur|knip/i.test(t) && w.slice(1).every(x => /^[A-Z]/.test(x) || /^(van|de|der|den|ter|ten)$/i.test(x))); };
  const eigenMenu = (sc.menu || []).filter(x => !geenMenu(x));
  const menu = (c.taal === "en" ? [...dl.map(d => d.naam), ...(dl.length < 3 ? ["About us"] : [])] : eigenMenu.length >= 3 && c.dienstenOngewijzigd ? eigenMenu : dl.map(d => d.naam)).filter(x => !/^(home|contact|welkom)$/i.test(x)).slice(0, 4);
  // Eigen lettertypen van de site (Google Fonts); niet beschikbaar = valt terug op onze standaard
  // Sier- en handschriftletters (logo-fonts) zijn onleesbaar als kop of lopende tekst: die slaan we over
  const fontOk = f => /^[A-Z][A-Za-z0-9 ]{1,39}$/.test(f || "") && !/script|vibes|pacifico|lobster|satisfy|cursive|hand|brush|allura|parisienne|sacramento|tangerine|kaushan|cookie|yellowtail|marck|caveat|amatic|shadows|dancing|courgette|great|petit|pinyon|alex brush|italianno|rouge|kristi|calligraf|signature|bad script|homemade|indie flower|permanent marker|bangers|creepster|monoton|fascinate/i.test(f);
  const fk = fontOk((sc.fonts || {}).kop) ? sc.fonts.kop : "", ft = fontOk((sc.fonts || {}).tekst) ? sc.fonts.tekst : "";
  const fontLinks = [fk, ft].filter(Boolean).map(f => `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=${encodeURIComponent(f).replace(/%20/g, "+")}:wght@400;600;700;800&display=swap">`).join("");
  const kopFam = fk ? `"${fk}",Arch,sans-serif` : "Arch,sans-serif", tekstFam = ft ? `"${ft}",Inter,sans-serif` : "Inter,sans-serif";
  const kopGewicht = fk ? 800 : 400;
  // Reviewscore die de site zelf publiceert, als eerste sterk punt
  const rt = sc.rating && sc.rating.score ? [`${T(String(sc.rating.score).replace(".", ","), String(sc.rating.score))} / ${sc.rating.max || 5}`, sc.rating.aantal ? T(`uit ${sc.rating.aantal} beoordelingen`, `from ${sc.rating.aantal} reviews`) : T("klantbeoordeling", "customer rating")] : null;
  if (rt) { usps.unshift(rt); usps.splice(3); }
  const logoHtml =c.logo ? `<img src="${esc(c.logo)}" alt="${naam}" referrerpolicy="no-referrer">` : `<b>${naam}</b><span>${esc(b.w)}</span>`;

  return `<!doctype html><html lang="${T("nl", "en")}"><head><meta charset="utf-8">${fontLinks}<style>
@font-face{font-family:Arch;src:url(/fonts/archivo-black.woff2)}@font-face{font-family:Inter;src:url(/fonts/inter-400.woff2);font-weight:400}@font-face{font-family:Inter;src:url(/fonts/inter-600.woff2);font-weight:600 800}
*{box-sizing:border-box;margin:0;padding:0}body{font-family:${tekstFam};color:#1a2230;background:#fff;line-height:1.55}.w{max-width:1040px;margin:0 auto;padding:0 28px}h1,h2,h3{font-family:${kopFam};font-weight:${kopGewicht};line-height:1.12}
.n{background:${logoLicht ? k : "#fff"};${logoLicht ? "" : "border-bottom:1px solid #eee"}}.n .w{display:flex;justify-content:space-between;align-items:center;height:78px;gap:20px}.l{flex:0 0 auto}.l img{height:48px;width:auto;max-width:230px;display:block;object-fit:contain;object-position:left center}.l b{font-family:${kopFam};font-size:21px;color:${logoLicht ? "#fff" : k};font-weight:400;display:block;line-height:1}.l span{font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:${a};font-weight:800}
nav{flex:1 1 auto;min-width:0;justify-content:center;display:flex;gap:22px;font-weight:600;font-size:14.5px;color:${logoLicht ? "#fff" : k};white-space:nowrap;overflow:hidden}.btn{display:inline-block;background:${a};color:#fff;border-radius:8px;padding:12px 18px;font-weight:700;font-size:14.5px;white-space:nowrap}
.hero{position:relative;background:${heroBg};color:${heroTxt};overflow:hidden}${foto && !licht ? `.hero:before{content:"";position:absolute;inset:0;background:url('${cssUrl(foto)}') center/cover;z-index:0}.hero:after{content:"";position:absolute;inset:0;background:${heroBg};z-index:0}` : ""}.hero .w{position:relative;z-index:1;padding:78px 28px 82px}
.k{display:inline-block;border:1px solid rgba(127,127,127,.45);border-radius:99px;padding:5px 12px;font-size:13px;font-weight:600}.hero h1{font-size:44px;max-width:14em;margin:16px 0}.hero h1 em{font-style:normal;color:${em}}.hero p{font-size:17.5px;max-width:33em;opacity:.92}.hero .btn{margin-top:26px}
${licht && foto ? `.hero .w{display:grid;grid-template-columns:1.2fr 1fr;gap:36px;align-items:center}.hf{height:320px;border-radius:18px;background:url('${cssUrl(foto)}') center/cover}` : ".hf{display:none}"}
.z{background:${z}}.st .w{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;padding:26px 28px}.st b{display:block;font-family:${kopFam};font-weight:${kopGewicht};font-size:21px;color:${k}}.st span{font-size:13.5px;color:#5a6472}
.sec{padding:60px 0}.sec h2{font-size:30px;color:${k};margin-bottom:22px}.lead{font-size:16.5px;color:#3a4452;max-width:36em}.ds{display:grid;grid-template-columns:repeat(${dl.length > 4 ? 3 : Math.max(dl.length, 2)},1fr);gap:14px}.d{border:1px solid #e8e8e8;border-top:3px solid ${a};border-radius:12px;padding:20px;background:#fff}.d h3{font-size:17px;color:${k};margin-bottom:6px}.d p{font-size:14px;color:#5a6472}
.hs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;align-items:start}.h{background:#fff;border-radius:14px;overflow:hidden}.h .i{height:${fotos.length >= 3 ? 190 : 130}px;background:linear-gradient(150deg,${z},${k}55) center/cover}.h b{display:block;padding:12px 14px 0;color:${k}}.h span{display:block;padding:0 14px 14px;font-size:13.5px;color:#5a6472}
.og{display:grid;grid-template-columns:1.3fr 1fr;gap:36px;align-items:center}.of{height:260px;border-radius:16px;background-size:cover;background-position:center}
.cg{display:grid;grid-template-columns:1fr 1fr;gap:36px}.cb{display:grid;grid-template-columns:1fr 1fr;gap:18px;font-size:15px}.cb b{color:${k}}
.w.cta{background:${k};color:#fff;border-radius:18px;padding:32px 36px;display:flex;justify-content:space-between;align-items:center;margin:0 auto 56px}.cta h2{font-size:26px;color:#fff;margin:0}
footer{background:#0f141b;color:#c7ccd3;font-size:13.5px}footer .w{display:flex;justify-content:space-between;padding:22px 28px;gap:16px}footer span{margin-left:14px}
${rijkCss()}
@media(max-width:640px){.w{padding:0 18px}nav{display:none}.n .w{height:64px}.n .btn{padding:8px 11px;font-size:12px;line-height:1.25;max-width:48%;text-align:center}.l img{height:38px;max-width:52vw}.l b{font-size:17px}.hero .w{display:block;padding:44px 18px 50px}.hero h1{font-size:31px}.hero p{font-size:16px}.hf{display:none}.st .w{grid-template-columns:1fr;gap:12px;padding:22px 18px}.ds,.hs,.og,.cg,.cb{grid-template-columns:1fr}.sec{padding:40px 0}.sec h2{font-size:24px}.w.cta{flex-direction:column;align-items:flex-start;gap:16px;padding:24px 22px;margin:0 18px 40px}footer .w{flex-direction:column;gap:8px}}
</style></head><body><header class="n"><div class="w"><div class="l">${logoHtml}</div><nav>${menu.map(x => `<a>${esc(x)}</a>`).join("")}<a>Contact</a></nav><a class="btn">${esc(cta)}</a></div></header>
<section class="hero"><div class="w"><div><span class="k">${esc(b === BT.anders ? naamRaw : b.w)}${plaats ? " in " + plaats : ""}</span><h1>${kop}</h1>${intro ? `<p>${esc(intro)}</p>` : ""}<a class="btn">${esc(cta)}</a></div><div class="hf"></div></div></section>
<section class="st z"><div class="w">${usps.map(([t, s]) => `<div><b>${esc(t)}</b><span>${esc(s)}</span></div>`).join("")}</div></section>
${dl.length ? `<section class="sec"><div class="w"><h2>${b === BT.groothandel ? T("Wat we leveren", "What we supply") : T("Wat we voor u doen", "What we do for you")}</h2><div class="ds">${dien}</div></div></section>` : ""}
${aanbod.length ? "" : over}
<section class="sec${over || aanbod.length ? "" : " z"}"><div class="w"><h2>${esc(aanbod.length ? T("Uit ons aanbod", "Our listings") : fotos.length >= 3 ? ((en ? {makelaar: "Our listings", groothandel: "At " + naamRaw, horeca: "At our place", winkel: "From the shop", salon: "In the salon", zorg: "Our practice"} : {makelaar: "Uit ons aanbod", groothandel: "Bij " + naamRaw, horeca: "Bij ons", winkel: "Uit de winkel", salon: "In de salon", zorg: "Onze praktijk"})[c.branche] || T("Uit ons werk", "Our work")) : b.blok)}</h2><div class="hs">${itemsHtml}</div></div></section>
${aanbod.length ? over : ""}${wwHtml}${rvHtml}${tmHtml}${fqHtml}
${contactHtml}
<section class="sec"><div class="w cta"><div><h2>${T("Klaar voor de volgende stap?", "Ready for the next step?")}</h2><p>${ct.telefoon ? T("Bel ", "Call ") + esc(ct.telefoon) + T(" of stuur een bericht.", " or send a message.") : T("Stuur een bericht, we reageren snel.", "Send a message, we reply quickly.")}</p></div><a class="btn" style="background:#fff;color:${k}">${esc(cta)}</a></div></section>
<footer><div class="w"><div>© ${naam}${plaats ? " · " + plaats : ""}</div><div>${soc}</div></div></footer></body></html>`;
}

return {site, B, S, esc, cssUrl, hex2, rgb, lum, contrast, mix};
})();


// Websitemaker v5: bouwt in de browser een voorbeeldsite. Met "Ik heb al een website" lezen we de huidige site
// volledig in (logo, merkkleuren, teksten, diensten, foto's, contactgegevens) en bouwen daar de nieuwe site mee.
// Niets wordt opgeslagen tot iemand bestelt.
(() => {
const $ = id => document.getElementById(id);
const {site, B, S, esc, cssUrl, hex2, rgb, lum, contrast, mix} = WMSite;
// Gedeeld met /demo/: de logo-analyse. Op pagina's zonder het makerformulier stopt de UI hier.
WMSite.bekijkLogo = bekijkLogo;
if (!$("wm-branche")) return;
const EXTRA = [["installateur", "Installateur"], ["groothandel", "Groothandel / leverancier"], ["horeca", "Horeca"], ["winkel", "Winkel"], ["zakelijk", "Zakelijke dienstverlening"], ["zorg", "Zorg / praktijk"]];
const sel = $("wm-branche");
EXTRA.forEach(([v, t]) => { if (!sel.querySelector(`option[value="${v}"]`)) { const o = new Option(t, v); sel.insertBefore(o, sel.querySelector('option[value="anders"]')); } });

// ---- logo bekijken in de browser: hoofdkleur en of het logo licht is (wit logo → donkere kopbalk) ----
function bekijkLogo(src) {
  return new Promise(res => {
    if (!src || !/^data:image\//.test(src)) return res({});
    const img = new Image(); img.onload = () => {
      try {
        const w = 80, h = Math.max(1, Math.round(80 * img.naturalHeight / Math.max(1, img.naturalWidth)));
        const cv = document.createElement("canvas"); cv.width = w; cv.height = Math.min(h, 200);
        const cx = cv.getContext("2d"); cx.drawImage(img, 0, 0, cv.width, cv.height);
        const d = cx.getImageData(0, 0, cv.width, cv.height).data; let n = 0, L = 0; const tel = {};
        for (let i = 0; i < d.length; i += 4) {
          if (d[i + 3] < 128) continue; const r = d[i], g = d[i + 1], b = d[i + 2]; n++; L += (0.299 * r + 0.587 * g + 0.114 * b) / 255;
          const mx = Math.max(r, g, b), mn = Math.min(r, g, b); if (mx - mn < 40 || mx < 30) continue; // grijs/zwart/wit telt niet als merkkleur
          const key = [r, g, b].map(v => Math.round(v / 24) * 24).join(","); tel[key] = (tel[key] || 0) + 1;
        }
        const top = Object.entries(tel).sort((x, y) => y[1] - x[1])[0];
        const kleur = top && top[1] > n * 0.04 ? "#" + top[0].split(",").map(v => Math.min(255, +v).toString(16).padStart(2, "0")).join("") : "";
        // Transparant logo met vooral lichte pixels: dat is een wit logo voor een donkere achtergrond
        const transparant = n < (d.length / 4) * 0.85;
        res({kleur, licht: transparant && n > 0 && L / n > 0.82});
      } catch (e) { res({}); }
    }; img.onerror = () => res({}); img.src = src;
  });
}

// ---- laadscherm over het voorbeeld: stappen + wisselende kaartjes met opties en ervaringen ----
// ERVARINGEN: alleen echte uitspraken van echte klanten (met hun toestemming) invullen. Leeg = we tonen alleen opties en tips.
const ERVARINGEN = [
  // {tekst: "…", naam: "Voornaam", bedrijf: "Bedrijf, Plaats"},
];
const OPTIES = [
  {k: "Website · €49 p/m", t: "Live op je eigen domein", s: "Je site op jouwbedrijf.nl, met een werkend contactformulier en aangemeld bij Google. Maandelijks opzegbaar."},
  {k: "Erbij · €30 p/m", t: "AI-assistent op je site", s: "Beantwoordt vragen van bezoekers met de teksten van je eigen site, ook 's avonds en in het weekend."},
  {k: "Optie · op maat", t: "Koppelingen", s: "Je site praat met je agenda, boekhouding of CRM."},
  {k: "Website · €49 p/m", t: "Zelf aanpassen", s: "Is je site live, dan typ je wat er anders moet of klik je op een tekst of foto. Het staat direct online."},
  {k: "Website · €49 p/m", t: "Wij maken het af", s: "Wij schrijven alle teksten en zetten je foto's en projecten erin. Hosting en onderhoud inbegrepen, dus je oude webhosting kun je opzeggen. Domein en mail houd je. Live in 5 werkdagen."},
];
const STAP_SCAN = ["Je website openen", "Logo zoeken", "Merkkleuren bepalen", "Teksten en diensten lezen", "Foto's en contactgegevens verzamelen", "Je nieuwe site opbouwen"];
const STAP_MAAK = ["Branche en diensten verwerken", "Stijl en kleuren toepassen", "Teksten plaatsen", "Je nieuwe site opbouwen"];
const laadCss = `.wm-laad{position:absolute;inset:0;z-index:5;background:rgba(10,10,10,.96);color:#fff;display:flex;flex-direction:column;justify-content:center;gap:22px;padding:28px 30px;font-size:15px;line-height:1.5;opacity:0;transition:opacity .25s}.wm-laad.on{opacity:1}
.wm-laad h3{font-size:20px;margin:0}.wm-laad ol{list-style:none;margin:0;padding:0;display:grid;gap:7px}.wm-laad li{display:flex;gap:10px;align-items:center;color:#8a8f98;transition:color .2s}.wm-laad li i{width:18px;height:18px;border-radius:50%;border:2px solid #3a3f47;flex:0 0 18px;display:grid;place-items:center;font-style:normal;font-size:11px}
.wm-laad li.bezig{color:#fff}.wm-laad li.bezig i{border-color:#5be07a;border-top-color:transparent;animation:wmdraai .8s linear infinite}.wm-laad li.klaar{color:#c9cdd3}.wm-laad li.klaar i{background:#5be07a;border-color:#5be07a;color:#0a0a0a}.wm-laad li.klaar i:after{content:"✓"}
.wm-laad .bar{height:4px;background:#24272c;border-radius:9px;overflow:hidden}.wm-laad .bar b{display:block;height:100%;width:0;background:#5be07a;transition:width .5s}
.wm-kaart{border:1px solid #2a2e34;border-radius:14px;padding:16px 18px;background:#141619;min-height:112px;transition:opacity .35s}.wm-kaart small{color:#5be07a;font-weight:700;letter-spacing:.04em;text-transform:uppercase;font-size:11.5px}.wm-kaart b{display:block;font-size:16.5px;margin:4px 0 2px}.wm-kaart p{margin:0;color:#b9bec6;font-size:14px}.wm-kaart q{display:block;font-size:15.5px;color:#fff;margin:6px 0}
@media(max-width:640px){.wm-laad{gap:10px;padding:14px 16px;font-size:13px;justify-content:flex-start;overflow:auto}.wm-laad h3{font-size:16px}.wm-laad ol{gap:2px}.wm-laad li:not(.bezig){display:none}.wm-laad li i{width:14px;height:14px;flex-basis:14px}.wm-kaart{min-height:0;padding:10px 12px}.wm-kaart b{font-size:14.5px}.wm-kaart p{font-size:12.5px}}
@keyframes wmdraai{to{transform:rotate(360deg)}}@media(prefers-reduced-motion:reduce){.wm-laad,.wm-kaart,.wm-laad .bar b{transition:none}.wm-laad li.bezig i{animation:none}}`;
let laad = null;
function laadStart(stappen, titel = "We maken je website…") {
  laadStop(true);
  if (!document.getElementById("wm-laad-css")) { const s = document.createElement("style"); s.id = "wm-laad-css"; s.textContent = laadCss; document.head.appendChild(s); }
  const vpEl = document.querySelector(".vp"); if (getComputedStyle(vpEl).position === "static") vpEl.style.position = "relative";
  const el = document.createElement("div"); el.className = "wm-laad"; el.setAttribute("role", "status"); el.setAttribute("aria-live", "polite");
  el.innerHTML = `<h3>${esc(titel)}</h3><div class="bar"><b></b></div><ol>${stappen.map(s => `<li><i></i>${esc(s)}</li>`).join("")}</ol><div class="wm-kaart"></div>`;
  vpEl.appendChild(el); requestAnimationFrame(() => el.classList.add("on"));
  // Kaartjes: opties en (als ze er zijn) echte ervaringen door elkaar
  const kaarten = [];
  OPTIES.forEach((o, i) => { kaarten.push(o); if (ERVARINGEN[i]) kaarten.push(ERVARINGEN[i]); });
  let ki = Math.floor(Math.random() * kaarten.length);
  const kaartEl = el.querySelector(".wm-kaart");
  const toonKaart = () => {
    const c = kaarten[ki++ % kaarten.length]; kaartEl.style.opacity = 0;
    setTimeout(() => { kaartEl.innerHTML = c.tekst ? `<small>Ervaring</small><q>${esc(c.tekst)}</q><p>${esc(c.naam)}${c.bedrijf ? ", " + esc(c.bedrijf) : ""}</p>` : `<small>${esc(c.k)}</small><b>${esc(c.t)}</b><p>${esc(c.s)}</p>`; kaartEl.style.opacity = 1; }, 180);
  };
  toonKaart();
  laad = {el, n: stappen.length, i: -1, kaartTimer: setInterval(toonKaart, 3200), t0: Date.now()};
  laadStap(0);
}
function laadStap(i) {
  if (!laad) return; i = Math.min(i, laad.n - 1); if (i <= laad.i) return; laad.i = i;
  laad.el.querySelectorAll("li").forEach((li, j) => { li.className = j < i ? "klaar" : j === i ? "bezig" : ""; });
  laad.el.querySelector(".bar b").style.width = Math.round((i / laad.n) * 100) + "%";
}
// Laat de stappen vanzelf doorlopen zolang we wachten (de scan meldt geen tussenstappen)
function laadLoop(ms) { if (!laad) return; const l = laad; l.loop = setInterval(() => { if (laad !== l) return clearInterval(l.loop); if (l.i < l.n - 2) laadStap(l.i + 1); }, ms); }
async function laadKlaar(minMs) {
  if (!laad) return; const l = laad; clearInterval(l.loop);
  const rest = Math.max(0, minMs - (Date.now() - l.t0)); if (rest) await new Promise(r => setTimeout(r, rest));
  for (let i = l.i + 1; i < l.n; i++) { laadStap(i); await new Promise(r => setTimeout(r, 260)); }
  l.el.querySelectorAll("li").forEach(li => li.className = "klaar"); l.el.querySelector(".bar b").style.width = "100%";
  await new Promise(r => setTimeout(r, 350)); laadStop();
}
function laadStop(direct) {
  if (!laad) return; const l = laad; laad = null; clearInterval(l.kaartTimer); clearInterval(l.loop);
  if (direct) return l.el.remove(); l.el.classList.remove("on"); setTimeout(() => l.el.remove(), 260);
}

let scan = {}, logoInfo = {};
const DEMO = "https://tool.aitoolmatch.nl/";
const zet = (id, v) => { $(id).value = v || ""; };
const norm = j => {
  if (j.versie >= 2) return j;
  const dn = j.diensten || [], dt = j.dienstteksten || [];
  j.dienstenRijk = dn.map((n, i) => ({naam: n, tekst: dt[i] || ""}));
  j.contact = {telefoon: j.telefoon || "", email: j.email || "", plaats: j.plaats || ""};
  j.usps = (j.kenmerken || []).filter(k => k && k.titel).slice(0, 3).map(k => ({t: k.titel, s: k.sub || ""}));
  if (j.usps.length !== 3) j.usps = [];
  if (j.logoSoort === "icoon") j.logo = "";
  return j;
};
async function leesSite() {
  const u = $("wm-site").value.trim(), st = $("wm-scan-msg"), knop = $("wm-scan");
  if (!/\.[a-z]{2,}/i.test(u)) { st.textContent = "Vul het adres van je website in, bijv. mijnbedrijf.nl"; return; }
  knop.disabled = true; st.className = "smsg"; st.textContent = "We lezen je hele homepage: logo, kleuren, teksten, diensten, foto's en contactgegevens…";
  if (window.ktKlik) ktKlik("websitemaker-scan", "aitoolmatch.nl/website-maken/scan", "");
  $("wm-url").textContent = u.replace(/^https?:\/\//, "").replace(/^www\./, "").split(/[/.]/)[0].toLowerCase().replace(/[^a-z0-9]+/g, "").slice(0, 24);
  laadStart(STAP_SCAN, "We lezen je website en bouwen je nieuwe site…"); laadLoop(1300); document.querySelector(".frame").scrollIntoView({behavior: "smooth", block: "center"});
  try {
    const r = await fetch(DEMO, {method: "POST", credentials: "omit", headers: {"Content-Type": "application/json"}, body: JSON.stringify({modus: "scan", url: u})});
    const j = norm(await r.json()); if (!j.ok) throw new Error(j.fout || r.status);
    scan = j; logoInfo = await bekijkLogo(j.logo); gemaakt();
    // Alles wat de scan vond, komt in de velden; wat hij niet vond, maken we leeg (geen voorbeeldtekst laten staan)
    zet("wm-naam", j.naam); $("wm-branche").value = (B[j.branche] ? j.branche : "anders"); zet("wm-plaats", j.plaats);
    zet("wm-diensten", (j.dienstenRijk && j.dienstenRijk.length ? j.dienstenRijk.map(d => d.naam) : j.diensten || []).join(", "));
    zet("wm-trots", "");
    dienstenUitScan = $("wm-diensten").value; kopUitScan = true;
    const gevonden = [j.logo && "logo", (j.kleur || logoInfo.kleur) && "kleuren", j.dienstenRijk && j.dienstenRijk.length && "diensten", j.fotos && j.fotos.length && "foto's", j.contact && (j.contact.telefoon || j.contact.email) && "contactgegevens"].filter(Boolean);
    const mist = [!j.logo && "logo", !j.plaats && "plaats"].filter(Boolean);
    st.className = "smsg"; st.textContent = `Gelukt. We namen je ${gevonden.length > 1 ? gevonden.slice(0, -1).join(", ") + " en " + gevonden.slice(-1) : gevonden[0] || "teksten"} over in je nieuwe site.` + (mist.length ? ` Niet gevonden: ${mist.join(" en ")}. Vul het hieronder aan.` : " Klopt iets niet, pas het hieronder aan.");
    $("pane-nieuw").hidden = false;
    toon(); await laadKlaar(3800);
  } catch (e) {
    laadStop();
    scan = {}; logoInfo = {}; kopUitScan = false; dienstenUitScan = null;
    const h = u.replace(/^https?:\/\//, "").replace(/^www\./, "").split(/[/.]/)[0];
    zet("wm-naam", h ? h.charAt(0).toUpperCase() + h.slice(1) : ""); zet("wm-plaats", ""); zet("wm-trots", ""); $("wm-branche").value = "anders"; zet("wm-diensten", "");
    st.className = "smsg fout"; st.innerHTML = 'We konden je site nu niet lezen. <a href="#" id="wm-zelf" style="color:#fff;text-decoration:underline">Vul het zelf in</a>, je huidige site nemen we mee als je hem live zet.';
    $("wm-zelf").addEventListener("click", ev => { ev.preventDefault(); $("pane-nieuw").hidden = false; $("wm-naam").focus(); });
    toon();
  } finally { knop.disabled = false; }
}
let kopUitScan = false, dienstenUitScan = null;
document.querySelectorAll(".keuze .tab").forEach(b => b.addEventListener("click", () => {
  const best = b.dataset.tab === "bestaand";
  document.querySelectorAll(".keuze .tab").forEach(x => { const on = x === b; x.classList.toggle("on", on); x.setAttribute("aria-selected", on); });
  $("pane-bestaand").hidden = !best; $("pane-nieuw").hidden = best; $("wm-scan-msg").textContent = "";
  if (!best) { scan = {}; logoInfo = {}; kopUitScan = false; dienstenUitScan = null; toon(); }
  if (best) $("wm-site").focus();
  if (window.ktKlik) ktKlik("websitemaker-tab-" + b.dataset.tab, "aitoolmatch.nl/website-maken/" + b.dataset.tab, "");
}));
$("wm-scan").addEventListener("click", leesSite);
$("wm-site").addEventListener("keydown", e => { if (e.key === "Enter") { e.preventDefault(); leesSite(); } });
// Startvoorbeeld De Linde (de-linde.js): zolang naam, branche en plaats van het voorbeeld blijven staan en er niets is ingelezen
const metVoorbeeld = c => { const v = window.WMDeLinde; if (!v || (scan && scan.ok) || c.naam !== v.naam || c.branche !== v.branche || !/^amersfoort$/i.test(c.plaats)) return c;
  const norm = x => String(x || "").split(",").map(y => y.trim().toLowerCase()).filter(Boolean).join(",");
  return Object.assign(c, {scan: v.data, dienstenOngewijzigd: norm(c.diensten) === norm(v.diensten)}); };
const lees = () => metVoorbeeld({naam: $("wm-naam").value.trim(), branche: $("wm-branche").value, plaats: $("wm-plaats").value.trim(), diensten: $("wm-diensten").value, trots: $("wm-trots").value.trim(), stijl: (document.querySelector("input[name=wm-stijl]:checked") || {}).value || "klassiek",
  logo: scan.logo || "", kleur: hex2(logoInfo.kleur) || hex2(scan.kleur) || "", logoLicht: !!logoInfo.licht, scan, kopUitScan, dienstenOngewijzigd: dienstenUitScan !== null && $("wm-diensten").value === dienstenUitScan, url: $("wm-site").value.trim()});
const toon = () => { const c = lees(); $("wm-frame").srcdoc = site(c); $("wm-url").textContent = (c.naam || "jouwbedrijf").toLowerCase().replace(/[^a-z0-9]+/g, "").slice(0, 24) || "jouwbedrijf"; };
$("wm-branche").addEventListener("change", () => { if (!scan.ok) $("wm-diensten").value = (B[$("wm-branche").value] || B.anders).d.join(", "); toon(); });
["wm-naam", "wm-plaats", "wm-diensten", "wm-trots"].forEach(id => $(id).addEventListener("change", toon));
document.querySelectorAll("input[name=wm-stijl]").forEach(r => r.addEventListener("change", toon));
$("wm-maak").addEventListener("click", async () => {
  const knop = $("wm-maak"); if (knop.disabled) return; knop.disabled = true;
  if (window.ktKlik) ktKlik("websitemaker-maak-" + $("wm-branche").value, "aitoolmatch.nl/website-maken/voorbeeld", lees().stijl);
  document.querySelector(".frame").scrollIntoView({behavior: "smooth", block: "center"});
  laadStart(STAP_MAAK); laadLoop(550); toon();
  try { await laadKlaar(2400); } finally { knop.disabled = false; gemaakt(); const eb = $("wm-eerst"); if (eb) eb.remove(); }
});
// Website bestellen: stuurt de gekozen instellingen mee naar het bestaande aanvraagformulier (Worker /aanvraag)
const f = $("wm-form"), m = $("wm-msg");
// 2-1: lukt versturen niet (storing), dan staat alles wat is ingevuld al in een mail aan ons
function perMail(el, onderwerp, regels, slot) {
  const a = document.createElement("a"); a.textContent = "info@toolmatch.nl"; a.style.color = "inherit";
  a.href = "mailto:info@toolmatch.nl?subject=" + encodeURIComponent(onderwerp) + "&body=" + encodeURIComponent(regels.filter(r => r[1]).map(r => r[0] + ": " + r[1]).join("\n"));
  el.style.color = "#ff8a8a"; el.textContent = "Versturen lukt nu niet. Mail het naar "; el.append(a, ", " + slot);
}
// Bestelstap: kopen opent een eigen bestelpagina in een nieuw tabblad (?bestel=1), met de website uit dit tabblad
const BESTEL = new URLSearchParams(location.search).get("bestel") === "1";
const naarBestel = (pk) => {
  const wd = window.WMWagen ? WMWagen.data() : {}; const wagen = {pakket: /\+ AI \+ telefoon/i.test(pk) ? "aitel" : /\+ AI/i.test(pk) ? "ai" : "afmaken", per: /maand/i.test(pk) ? "maand" : /jaar/i.test(pk) ? "jaar" : wd.per || "maand", addons: wd.addons || []};
  try { localStorage.setItem("atm-overdracht", JSON.stringify({t: Date.now(), v: pakket(lees()), pakket: pk, wagen, dom: ($("wm-fdom") || {}).value || ""})); } catch (e) { try { const v = pakket(lees()); v.logo = ""; localStorage.setItem("atm-overdracht", JSON.stringify({t: Date.now(), v, pakket: pk, wagen})); } catch (x) { return false; } }
  location.href = "/website-maken/?overdracht=1&bestel=1&utm_source=websitemaker";
  return true;
};
// Eerst je eigen website maken, dan pas bestellen (Dave 10-12): zonder gemaakte site geen bestelstap
window.WMGemaakt = false;
const gemaakt = () => { window.WMGemaakt = true; document.body.classList.add("wm-gemaakt"); };
const eerstMaken = () => {
  let b = $("wm-eerst"); if (!b) { b = document.createElement("div"); b.id = "wm-eerst"; b.className = "wm-bekijk"; b.setAttribute("role", "status"); document.querySelector(".wm .chat").prepend(b); }
  b.textContent = "Maak eerst je eigen website: vul je bedrijfsnaam in of plak het adres van je huidige website, en klik op Maak mijn website. Daarna zet je hem live.";
  document.querySelector(".wm").scrollIntoView({behavior: "smooth", block: "start"});
  if (window.ktKlik) ktKlik("websitemaker-eerst-maken", "aitoolmatch.nl/website-maken/eerst-maken", "");
};
document.querySelectorAll("[data-wm-pakket]").forEach(a => a.addEventListener("click", e => { e.preventDefault(); if (!BESTEL && !window.WMGemaakt) { e.stopImmediatePropagation(); eerstMaken(); return; } if (!BESTEL && naarBestel(a.dataset.wmPakket)) { if (window.ktKlik) ktKlik("websitemaker-naar-bestellen", "aitoolmatch.nl/website-maken/bestellen", a.dataset.wmPakket); return; } $("wm-pakket").value = a.dataset.wmPakket; if (window.ktKlik) ktKlik("websitemaker-" + a.dataset.wmPakket.toLowerCase().replace(/[^a-z0-9]+/g, "-"), "aitoolmatch.nl/website-maken/aanvragen", a.closest(".plan") ? "prijzen" : "voorbeeld"); f.scrollIntoView({behavior: "smooth", block: "center"}); const d = $("wm-fdom"), u = $("wm-site").value.trim().replace(/^https?:\/\//, "").replace(/^www\./, "").replace(/\/.*$/, ""); if (d && !d.value && /\.[a-z]{2,}$/i.test(u)) d.value = u; setTimeout(() => $("wm-fnaam").focus({preventScroll: true}), 600); }));
// Factuuradres gaat mee in een vast formaat, zodat de factuur direct bij de bestelbevestiging kan
const fadres = x => { const sch = v => String(v || "").replace(/[|\s]+/g, " ").trim(); const ad = sch(x.adres), pc = sch(x.postcode).toUpperCase(), pl = sch(x.fplaats); return ad && pc && pl ? `Factuuradres: ${ad} | ${pc} | ${pl}` : ""; };
// Betaalknop op de bedankpagina (Dave 11-12): zodra de mail-worker bestelling + factuur heeft gemaakt, direct betalen in hetzelfde tabblad. Lukt het opzoeken niet, dan blijft alleen de knop in de mail.
const betaalKnop = async (dank, ref, bevestigd) => {
  const kop = dank.querySelector("b"), p = dank.querySelector("p");
  const wacht = document.createElement("p"); wacht.className = "wm-dank-wacht"; wacht.textContent = "Je betaallink wordt klaargezet…"; kop.insertAdjacentElement("afterend", wacht);
  await Promise.race([bevestigd, new Promise(r => setTimeout(r, 8000))]);
  for (let i = 0; i < 12; i++) {
    try {
      const j = await (await fetch("https://betalen.aitoolmatch.nl/zoek/" + ref, {credentials: "omit", cache: "no-store"})).json();
      if (j && j.klaar && /^[0-9a-f]{32}$/.test(j.sleutel || "")) {
        wacht.remove();
        if (j.status === "betaald") return;
        const a = document.createElement("a"); a.className = "wm-betaal"; a.href = "https://betalen.aitoolmatch.nl/betaal/" + j.sleutel;
        a.textContent = "Betaal nu € " + String(j.bedrag).replace(".", ",");
        a.addEventListener("click", () => { if (window.ktKlik) ktKlik("bedankt-betaal-nu", "aitoolmatch.nl/website-maken/betalen", j.ordernr || ""); });
        const ver = document.createElement("div"); ver.className = "bm-ver"; ver.setAttribute("aria-label", "Betalen met iDEAL, Visa of Mastercard");
        ver.innerHTML = '<img src="https://www.mollie.com/external/icons/payment-methods/ideal.svg" alt="iDEAL" width="40" height="30" onerror="this.remove()"><img src="/media/betaal-visa.svg" alt="Visa" width="40" height="30"><img src="/media/betaal-mastercard.svg" alt="Mastercard" width="40" height="30">';
        if (p) p.textContent = "Bestelnummer " + (j.ordernr || "") + ". De factuur staat ook in je mail.";
        kop.insertAdjacentElement("afterend", a); a.insertAdjacentElement("afterend", ver);
        if (window.ktKlik) ktKlik("bedankt-betaalknop", "aitoolmatch.nl/website-maken/bedankt", j.ordernr || "");
        return;
      }
    } catch (er) {}
    await new Promise(r => setTimeout(r, 2500));
  }
  wacht.remove();
};
f.addEventListener("submit", async e => {
  e.preventDefault();
  if (!f.checkValidity()) { m.textContent = "Vul je naam, e-mail en factuuradres in en vink de voorwaarden aan."; m.style.color = "#ff8a8a"; return; }
  const c = lees(), x = Object.fromEntries(new FormData(f));
  // eenmalige referentie: daarmee zoekt de bedankpagina straks de betaallink op (Worker atm-betaal /zoek/<ref>)
  const ref = [...crypto.getRandomValues(new Uint8Array(16))].map(b => b.toString(16).padStart(2, "0")).join("");
  const data = {naam: x.naam, bedrijf: c.naam || x.naam, email: x.email, telefoon: x.telefoon || "", branche: (B[c.branche] || B.anders).w, pakket: x.pakket, taak: `Ref ${ref}. Websitemaker: ${x.pakket}. Plaats: ${c.plaats}. Diensten: ${c.diensten}. Trots op: ${c.trots}. Stijl: ${c.stijl}. Huidige site: ${c.url || "-"}${scan.ok ? " (ingelezen: logo " + (scan.logo ? "ja" : "nee") + ", kleur " + (c.kleur || "-") + ", " + (scan.fotos || []).length + " foto's)" : ""}. Domein: ${x.domein || "-"}${window.WMVoorbeeld ? ". Voorbeeldpagina: /voorbeeld/" + window.WMVoorbeeld + "/" : ""}${window.WMWagen ? ". Bestelling: " + WMWagen.tekst() : ""}${x.via ? ". Aangebracht door: " + String(x.via).slice(0, 80) : ""}`, software: fadres(x), website: x.website || "", bestelling: window.WMWagen ? WMWagen.data() : null};
  m.style.color = ""; m.textContent = "Versturen…";
  try {
    const r = await fetch("https://meten.aitoolmatch.nl/aanvraag", {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: JSON.stringify(data)});
    if (!r.ok) throw new Error(r.status);
    if (window.ktKlik) ktKlik("aanvraag-" + x.pakket.toLowerCase().replace(/[^a-z0-9]+/g, "-"), "aitoolmatch.nl/aanvraag-verstuurd", c.branche);
    // Bevestiging per mail direct laten versturen (de mail-worker leest de bestelling zelf uit de database)
    const bevestigd = fetch("https://post.aitoolmatch.nl/bestelling/bevestig", {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: "{}", keepalive: true}).catch(() => {});
    // Weigervinkje: geen nieuws of aanbiedingen (mails over de bestelling zelf blijven komen)
    if (x.geennieuws) fetch("https://post.aitoolmatch.nl/nieuws/af", {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: JSON.stringify({email: x.email}), keepalive: true}).catch(() => {});
    if (window.WMWagen && await WMWagen.naVersturen({naam: x.naam, email: x.email, bedrijf: c.naam || x.naam})) return;
    ccBewaar(true); f.reset(); m.textContent = "";
    // Duidelijke bedankt-melding in plaats van het formulier, zodat de klant weet dat het gelukt is en wat er nu komt
    const dank = document.createElement("div"); dank.className = "wm-dank"; dank.setAttribute("role", "status");
    if (/^Start2027/.test(x.pakket)) dank.innerHTML = `<b>Bedankt, je bestelling is binnen.</b><p>Voor jou geldt het aanbod uit onze mail: de eerste drie maanden na livegang betaal je niets. We mailen je binnen 1 werkdag op <b>${esc(x.email)}</b> over je teksten en foto's.</p><p>Geen mail gezien? Kijk ook in je spammap of mail ons op <a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a>.</p>`; else
    dank.innerHTML = `<b>Bedankt, je bestelling is binnen.</b><p>Je krijgt binnen een paar minuten een mail op <b>${esc(x.email)}</b> met je bestelling, de factuur en de knop om te betalen.</p><p>Geen mail gezien? Kijk ook in je spammap of mail ons op <a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a>.</p>`;
    f.hidden = true; f.insertAdjacentElement("afterend", dank);
    betaalKnop(dank, ref, bevestigd);
    if (document.body.classList.contains("bestelmodus")) { // op de bestelpagina: alleen nog de bedankt-melding, stap 2 afgevinkt
      const w = $("wm-wagen"); if (w) w.style.display = "none";
      document.querySelectorAll(".bm-stap li").forEach((li, i) => { li.classList.toggle("ok", i < 2); li.classList.toggle("on", i === 2); });
      const h = document.querySelector(".bm-kop h1"); if (h) h.textContent = "Bedankt";
      scrollTo({top: 0, behavior: "smooth"});
    } else dank.scrollIntoView({behavior: "smooth", block: "center"});
  } catch (err) { perMail(m, "Bestelling " + x.pakket, [["Pakket", x.pakket], ["Naam", x.naam], ["Bedrijf", c.naam], ["E-mail", x.email], ["Telefoon", x.telefoon], ["Factuur", data.software], ["Domein", x.domein], ["Huidige site", c.url], ["Plaats", c.plaats], ["Diensten", c.diensten], ["Bestelling", window.WMWagen ? WMWagen.tekst() : ""]], "je bestelling staat al klaar."); if (window.ktKlik) ktKlik("formulier-mislukt", "aitoolmatch.nl/formulier-mislukt", "websitemaker"); }
});
const vp = document.querySelector(".vp"), fr = $("wm-frame");
let modus = matchMedia("(max-width: 700px), (pointer: coarse) and (max-width: 900px)").matches ? "mobiel" : "desktop"; // standaard de weergave van het apparaat van de bezoeker
const schaal = () => {
  if (modus === "mobiel") { const h = Math.min(600, Math.max(460, vp.clientWidth * 0.9)), k = (h - 40) / 780; vp.style.height = h + "px"; fr.style.width = "390px"; fr.style.height = "780px"; fr.style.transform = `scale(${k})`; fr.style.left = Math.round((vp.clientWidth - 390 * k) / 2) + "px"; fr.style.top = "20px"; vp.classList.add("mob"); return; }
  const k = vp.clientWidth / 1040; vp.classList.remove("mob"); fr.style.width = "1040px"; fr.style.height = "1200px"; fr.style.left = "0"; fr.style.top = "0"; fr.style.transform = `scale(${k})`; vp.style.height = Math.round(Math.min(600, 1200 * k)) + "px";
};
const zetModus = m => { modus = m; document.querySelectorAll("[data-wm-modus]").forEach(x => { const on = x.dataset.wmModus === m; x.classList.toggle("on", on); x.setAttribute("aria-pressed", on); }); schaal(); const o = $("wm-vol"); if (o) o.classList.toggle("mob", m === "mobiel"); };
document.querySelectorAll("[data-wm-modus]").forEach(x => x.addEventListener("click", e => { e.preventDefault(); e.stopPropagation(); zetModus(x.dataset.wmModus); if (window.ktKlik) ktKlik("websitemaker-" + x.dataset.wmModus, "aitoolmatch.nl/website-maken/weergave", ""); }));
// volledig scherm: klik op het voorbeeld (geen download, geen rechtsklik)
const vol = () => {
  let o = $("wm-vol");
  if (!o) {
    o = document.createElement("div"); o.id = "wm-vol"; o.setAttribute("role", "dialog"); o.setAttribute("aria-label", "Voorbeeld op volledig scherm");
    o.innerHTML = '<div class="vbar"><span>Je voorbeeld</span><div class="seg"><button type="button" data-wm-modus="desktop">Desktop</button><button type="button" data-wm-modus="mobiel">Mobiel</button></div><button type="button" class="vdicht" aria-label="Sluiten">Sluiten ✕</button></div><div class="vwrap"><iframe title="Je voorbeeldwebsite op volledig scherm" sandbox="allow-same-origin"></iframe></div>';
    o.addEventListener("contextmenu", e => e.preventDefault());
    o.querySelector(".vdicht").addEventListener("click", () => { o.hidden = true; document.body.style.overflow = ""; });
    o.querySelectorAll("[data-wm-modus]").forEach(x => x.addEventListener("click", () => zetModus(x.dataset.wmModus)));
    document.body.appendChild(o);
    addEventListener("keydown", e => { if (e.key === "Escape" && !o.hidden) { o.hidden = true; document.body.style.overflow = ""; } });
  }
  const vf = o.querySelector("iframe");
  // volledig scherm = de complete, werkende website (meerdere pagina's, formulier, chatbot en offertetool)
  if (window.WMCompleet) { try { WMCompleet.toon(vf, lees(), WMCompleet.uitLink()); } catch (e) { vf.setAttribute("sandbox", "allow-same-origin"); vf.srcdoc = fr.srcdoc; } } else vf.srcdoc = fr.srcdoc;
  if (window.WMCompleet && !WMCompleet.uitLink().tools) o.querySelector(".vbar span").innerHTML = "Je voorbeeld<small> · chatbot en offertetool zijn extra's</small>";
  o.hidden = false; document.body.style.overflow = "hidden"; zetModus(modus);
  if (window.ktKlik) ktKlik("websitemaker-volledig", "aitoolmatch.nl/website-maken/volledig", modus);
};
vp.addEventListener("click", e => { if (!e.target.closest("a,button")) vol(); });
if ($("wm-volknop")) $("wm-volknop").addEventListener("click", e => { e.preventDefault(); vol(); });
addEventListener("resize", schaal); zetModus(modus);
const T0 = $("wm-trots").value;
$("wm-branche").addEventListener("change", () => { if ($("wm-trots").value === T0) { $("wm-trots").value = ""; toon(); } });
// Eigen logo uploaden: blijft in de browser (gaat alleen mee als je het voorbeeld laat mailen of bestelt)
if ($("wm-logo")) $("wm-logo").addEventListener("change", e => { const fl = e.target.files && e.target.files[0]; if (!fl || fl.size > 2e6 || !/^image\//.test(fl.type)) return; const rd = new FileReader(); rd.onload = async () => { scan.logo = rd.result; logoInfo = await bekijkLogo(rd.result); toon(); }; rd.readAsDataURL(fl); });
const gm = $("wm-gmsg");
// Voorbeeld bewaren (gratis per mail): platte velden (oude opslag) + v2 met alle scanvelden. Logo als data-URI alleen tot ~300 kB.
const pakket = c => {
  const sc = c.scan || {}, dr = (sc.dienstenRijk || []).filter(d => d && d.naam), ct = sc.contact || {};
  const logo = /^data:/.test(c.logo) && c.logo.length > 300000 ? "" : c.logo;
  return {naam: c.naam, branche: c.branche, plaats: c.plaats, diensten: c.diensten, trots: c.trots, stijl: c.stijl, logo, logoSoort: "logo", kleur: c.kleur,
    kop: sc.kop || "", intro: sc.intro || "", cta: sc.cta || "", dt: dr.map(d => d.tekst || ""), kenm: (sc.usps || []).map(u => ({titel: u.t, sub: u.s})), tel: ct.telefoon || "", mail: ct.email || "", url: c.url, fotos: sc.fotos || [],
    logoLicht: c.logoLicht, kopUitScan: c.kopUitScan, dienstenOngewijzigd: c.dienstenOngewijzigd,
    v2: {accent: sc.accent || "", kop: sc.kop || "", intro: sc.intro || "", over: sc.over || "", cta: sc.cta || "", usps: sc.usps || [], dienstenRijk: dr, fotos: sc.fotos || [], bijschrift: sc.bijschrift || {}, contact: ct, social: sc.social || {}, menu: sc.menu || [], fonts: sc.fonts || {}, rating: sc.rating || null}};
};
// Bewaard voorbeeld terugzetten (?bekijk=): nieuwe opslag (v2) of oude platte velden
const herstel = v => {
  const ok = u => typeof u === "string" && /^https:\/\/[^\s"'()<>\\]+$/.test(u), dataLogo = u => typeof u === "string" && /^data:image\/(png|jpeg|webp|gif|svg\+xml)[;,]/.test(u);
  const w = v.v2 || {};
  const dn = String(v.diensten || "").split(",").map(x => x.trim()).filter(Boolean);
  scan = v.v2 ? Object.assign({}, w) : {kop: v.kop || "", intro: v.intro || "", cta: v.cta || "", dienstenRijk: dn.map((n, i) => ({naam: n, tekst: (v.dt || [])[i] || ""})), contact: {telefoon: v.tel || "", email: v.mail || ""}, usps: (v.kenm || []).length === 3 ? v.kenm.map(k => ({t: k.titel, s: k.sub})) : []};
  gemaakt(); scan.ok = true; scan.fotos = (w.fotos || v.fotos || []).filter(ok).slice(0, 6); scan.logo = ok(v.logo) || dataLogo(v.logo) ? v.logo : ""; scan.kleur = hex2(v.kleur);
  logoInfo = {licht: !!v.logoLicht};
  zet("wm-naam", v.naam); $("wm-branche").value = B[v.branche] ? v.branche : "anders"; zet("wm-plaats", v.plaats); zet("wm-diensten", v.diensten); zet("wm-trots", v.trots);
  kopUitScan = v.v2 ? !!v.kopUitScan : !!v.kop; dienstenUitScan = v.v2 && !v.dienstenOngewijzigd ? null : $("wm-diensten").value;
  if (v.url) $("wm-site").value = v.url;
  const st = document.querySelector(`input[name=wm-stijl][value="${v.stijl}"]`); if (st) st.checked = true;
  $("pane-nieuw").hidden = false; toon(); if (!BESTEL) setTimeout(() => { const live = location.hash === "#live" && $("live"); live ? live.scrollIntoView({block: "start"}) : document.querySelector(".frame").scrollIntoView({block: "center"}); }, 300);
};
const melding = (t, fout) => { const b = document.createElement("div"); b.className = "wm-bekijk"; if (fout) b.style.borderColor = "#ff8a8a"; b.textContent = t; document.querySelector(".frame").prepend(b); };
const GV = "https://post.aitoolmatch.nl/gratis";
const bk = new URLSearchParams(location.search).get("bekijk");
if (bk && /^[a-f0-9]{32}$/.test(bk)) fetch(GV + "/" + bk, {credentials: "omit"}).then(r => r.json()).then(j => {
  if (!j.ok) { melding("Dit voorbeeld is verlopen en automatisch gewist. Maak hieronder in een minuut een nieuw voorbeeld.", true); return; }
  herstel(j.voorbeeld); melding("Dit is je voorbeeldwebsite. Hij blijft bewaard tot en met " + new Date(j.verloopt).toLocaleDateString("nl-NL", {day: "numeric", month: "long"}) + ". Wil je hem live? Dan maken wij hem af voor €49 per maand.");
  if (window.ktKlik) ktKlik("websitemaker-bekijk", "aitoolmatch.nl/website-maken/bekijk", "");
  // vanuit de bestelbevestiging: de bestelde website direct op volledig scherm
  const qv = new URLSearchParams(location.search);
  if (qv.get("vol") || qv.get("utm_source") === "mail-bestelling") { vol(); const t = document.querySelector("#wm-vol .vbar span"); if (t) t.textContent = "Je bestelde website" + (j.voorbeeld && j.voorbeeld.naam ? " · " + j.voorbeeld.naam : ""); }
}).catch(() => melding("Je voorbeeld laden lukte nu niet. Probeer het straks nog eens.", true));
// Vanuit de gratis demo (/demo/): de zojuist gemaakte demo staat in sessionStorage van deze browser, zodat bestellen direct kan
if (!bk && new URLSearchParams(location.search).get("demo")) { try { const v = JSON.parse(sessionStorage.getItem("atm-demo") || "null"); if (v && v.naam) { herstel(v); try { const k = JSON.parse(sessionStorage.getItem("atm-demo-contact") || "null") || {}; [["email", k.email], ["domein", k.dom]].forEach(([n, w]) => { const el = f.querySelector(`[name="${n}"]`); if (el && w && !el.value) el.value = String(w).slice(0, 120); }); } catch (e) {} melding("Dit is de website uit je demo. Pas hem hier aan of bestel hem onderaan."); if (window.ktKlik) ktKlik("websitemaker-uit-demo", "aitoolmatch.nl/website-maken/uit-demo", ""); } } catch (e) {} }
// Vanaf een voorbeeldpagina (/voorbeeld/<slug>/): naam, branche en huidige site invullen en meteen naar het bestelformulier
const vbq = new URLSearchParams(location.search), vbSlug = /^[a-z0-9-]{2,80}$/.test(vbq.get("voorbeeld") || "") ? vbq.get("voorbeeld") : "";
if (!bk && vbSlug) {
  const VB = {kapper: "salon", bakker: "winkel", slager: "winkel", bloemist: "winkel", dakdekker: "aannemer", advocaat: "zakelijk", notaris: "zakelijk", recruitment: "zakelijk"};
  const vb = String(vbq.get("b") || ""), br = B[vb] ? vb : VB[vb] || "";
  const vnaam = String(vbq.get("naam") || "").slice(0, 80), vsite = String(vbq.get("site") || "").replace(/[^a-z0-9.-]/gi, "").slice(0, 80);
  if (vnaam) $("wm-naam").value = vnaam;
  if (br) { $("wm-branche").value = br; if (!scan.ok) $("wm-diensten").value = (B[br] || B.anders).d.join(", "); }
  if (vsite) { $("wm-site").value = vsite; const d = $("wm-fdom"); if (d && !d.value) d.value = vsite; }
  toon();
  const box = document.createElement("div"); box.className = "wm-bekijk";
  box.innerHTML = `Je bestelt de website van <a href="/voorbeeld/${vbSlug}/" target="_blank" rel="noopener">je voorbeeldpagina</a>${vnaam ? " voor " + esc(vnaam) : ""}. Wij bouwen hem zoals in dat voorbeeld, met je eigen foto's en teksten. Kies je pakket en vul je gegevens in.`;
  if (!BESTEL) { const live = $("live"); if (live) live.insertAdjacentElement("afterend", box); }
  window.WMVoorbeeld = vbSlug; gemaakt();
  if (window.ktKlik) ktKlik("websitemaker-uit-voorbeeld", "aitoolmatch.nl/website-maken/uit-voorbeeld", br);
  if (!BESTEL) setTimeout(() => { if (live) live.scrollIntoView({behavior: "smooth", block: "start"}); }, 300);
}
// Bestelpagina in een nieuw tabblad: website uit het vorige tabblad overnemen (localStorage, max 2 uur oud)
if (!bk && new URLSearchParams(location.search).get("overdracht")) { try { const o = JSON.parse(localStorage.getItem("atm-overdracht") || "null"); if (o && o.v && Date.now() - o.t < 72e5) { herstel(o.v); if (o.pakket && $("wm-pakket")) $("wm-pakket").value = o.pakket; if (o.wagen) setTimeout(() => { if (window.WMWagen && WMWagen.zet) WMWagen.zet(o.wagen); }, 60); const d = $("wm-fdom"); if (d && o.dom && !d.value) d.value = o.dom; } } catch (e) {} }
// Bewaarde bestelling (link uit de herinneringsmail): ?concept=<sleutel>
const CC = "https://post.aitoolmatch.nl/bestelling/concept/";
const ccSleutel = (() => { const q = new URLSearchParams(location.search).get("concept"); if (/^[0-9a-f]{32}$/.test(q || "")) return q; try { let k = sessionStorage.getItem("atm-concept"); if (!/^[0-9a-f]{32}$/.test(k || "")) { k = [...crypto.getRandomValues(new Uint8Array(16))].map(b => b.toString(16).padStart(2, "0")).join(""); sessionStorage.setItem("atm-concept", k); } return k; } catch (e) { return ""; } })();
const velden = ["naam", "email", "telefoon", "domein", "adres", "postcode", "fplaats"];
if (BESTEL && /^[0-9a-f]{32}$/.test(new URLSearchParams(location.search).get("concept") || "")) {
  fetch(CC + ccSleutel, {credentials: "omit"}).then(r => r.json()).then(j => {
    if (!j || !j.ok || !j.data) return;
    if (j.data.v) herstel(j.data.v);
    if (j.data.wagen) setTimeout(() => { if (window.WMWagen && WMWagen.zet) WMWagen.zet(j.data.wagen); }, 60);
    const fv = j.data.velden || {}; velden.forEach(n => { const el = f.querySelector(`[name="${n}"]`); if (el && fv[n] && !el.value) el.value = fv[n]; });
    if (j.data.voorbeeld && /^[a-z0-9-]{2,80}$/.test(j.data.voorbeeld)) window.WMVoorbeeld = j.data.voorbeeld;
    gemaakt(); setTimeout(() => scrollTo(0, 0), 400);
    if (window.ktKlik) ktKlik("bestellen-terug-uit-mail", "aitoolmatch.nl/website-maken/bestellen-terug", "");
  }).catch(() => {});
}
// Afgehaakt? Zodra er een geldig e-mailadres staat, bewaren we de keuzes (zonder logo) voor één herinnering met een link terug
let ccTimer = 0;
const ccBewaar = (besteld) => {
  if (!BESTEL || !ccSleutel) return;
  const x = Object.fromEntries(new FormData(f)); if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(x.email || "")) return;
  let v = null; try { v = pakket(lees()); if (v && String(v.logo || "").startsWith("data:")) v.logo = ""; } catch (e) {}
  const data = {v, wagen: window.WMWagen ? (({pakket, per, addons}) => ({pakket, per, addons}))(WMWagen.data()) : null, velden: Object.fromEntries(velden.map(n => [n, String(x[n] || "").slice(0, 120)])), voorbeeld: window.WMVoorbeeld || ""};
  const test = /[?&]utm_source=intern\b/.test(location.search) || (() => { try { return localStorage.getItem("atmtest") === "1"; } catch (e) { return false; } })();
  fetch(CC + ccSleutel, {method: "POST", credentials: "omit", keepalive: true, headers: {"Content-Type": "text/plain"}, body: JSON.stringify({email: x.email, naam: x.naam || "", bedrijf: (lees().naam || "").slice(0, 80), data, besteld: besteld ? 1 : 0, test: test ? 1 : 0})}).catch(() => {});
};
if (BESTEL) {
  document.body.classList.add("bestelmodus"); document.title = "Bestellen | ToolMatch";
  const kop = document.createElement("div"); kop.className = "bm-kop";
  kop.innerHTML = '<a class="bm-terug" href="javascript:history.back()">Terug naar je website</a><ol class="bm-stap"><li class="ok"><span>1</span>Je website</li><li class="on"><span>2</span>Bestellen</li><li><span>3</span>Betalen</li></ol><h1>Bestel je website</h1><p class="bm-wie"><span id="bm-naam"></span> <button type="button" class="bm-bekijk" id="bm-bekijk">Bekijk je website</button></p>';
  const doc = document.querySelector(".doc"); doc.prepend(kop);
  // 2-1: het fotoblok (.duo, sinds 28-12) en de knop in de kop horen niet op de bestelpagina: die schoven het formulier omlaag of leidden ervan weg
  document.querySelectorAll(".doc > .duo, header.top .btn.sm").forEach(x => { x.style.display = "none"; });
  $("bm-bekijk").addEventListener("click", () => { if (window.WMVoorbeeld) window.open("/voorbeeld/" + window.WMVoorbeeld + "/", "_blank", "noopener"); else vol(); });
  const zetNaam = () => { const n = $("wm-naam").value.trim(); $("bm-naam").textContent = n ? "Voor " + n + "." : ""; };
  setTimeout(zetNaam, 400); setTimeout(zetNaam, 1500);
  setTimeout(() => scrollTo(0, 0), 350);
  // Bij de knop alleen de betaallogo's, geen tekst (Dave 10-12)
  const knop = f.querySelector("button[type=submit]"); knop.textContent = "Bestellen";
  const ver = document.createElement("div"); ver.className = "bm-ver"; ver.setAttribute("aria-label", "Betalen met iDEAL, Visa of Mastercard");
  ver.innerHTML = '<img src="https://www.mollie.com/external/icons/payment-methods/ideal.svg" alt="iDEAL" width="40" height="30" onerror="this.remove()"><img src="/media/betaal-visa.svg" alt="Visa" width="40" height="30"><img src="/media/betaal-mastercard.svg" alt="Mastercard" width="40" height="30">';
  knop.insertAdjacentElement("afterend", ver);
  const em = $("wm-femail");
  f.addEventListener("input", () => { clearTimeout(ccTimer); ccTimer = setTimeout(() => ccBewaar(false), 1500); });
  em.addEventListener("change", () => ccBewaar(false));
  if (window.ktKlik) ktKlik("bestellen-pagina", "aitoolmatch.nl/website-maken/bestellen", "");
} else {
  // Op de lange pagina geen tweede formulier: één knop naar de bestelpagina
  const live = $("live");
  if (live) {
    const k = document.createElement("p"); k.className = "bm-naar";
    k.innerHTML = '<a class="btn" href="/website-maken/?bestel=1" data-wm-pakket="' + (new URLSearchParams(location.search).has("start") ? "Website afmaken per jaar" : "Website afmaken per maand") + '">Zet je website live</a>'; // ?start=1: startaanbod 2027
    live.nextElementSibling.insertAdjacentElement("afterend", k);
    k.querySelector("a").addEventListener("click", e => { e.preventDefault(); if (!window.WMGemaakt) { eerstMaken(); return; } naarBestel(k.querySelector("a").dataset.wmPakket); });
  }
}
// Gratis: voorbeeld per mail (link 14 dagen geldig)
const gf = $("wm-gform");
if ($("wm-gopen")) $("wm-gopen").addEventListener("click", e => { e.preventDefault(); gf.hidden = false; $("wm-gopen").hidden = true; if (!$("wm-gbedrijf").value) $("wm-gbedrijf").value = $("wm-naam").value.trim(); $("wm-gnaam").focus(); if (window.ktKlik) ktKlik("websitemaker-gratis-open", "aitoolmatch.nl/website-maken/gratis", ""); });
if (gf) gf.addEventListener("submit", async e => {
  e.preventDefault();
  if (!gf.checkValidity()) { gm.style.color = "#ff8a8a"; gm.textContent = "Vul je naam en e-mail in en vink de privacyverklaring aan."; return; }
  const c = pakket(lees());
  const knop = gf.querySelector("button"); knop.disabled = true; gm.style.color = ""; gm.textContent = "Versturen…";
  try {
    const r = await fetch(GV, {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: JSON.stringify({naam: $("wm-gnaam").value.trim(), bedrijf: $("wm-gbedrijf").value.trim(), email: $("wm-gmail").value.trim(), akkoord: $("wm-gok").checked, toestemming: $("wm-gtips").checked, website: $("wm-gweb").value, voorbeeld: c})});
    const j = await r.json().catch(() => ({}));
    if (r.status === 429) throw new Error("Je hebt er net al een paar verstuurd. Probeer het over een uur nog eens.");
    if (!r.ok || !j.ok) throw 0;
    gf.hidden = true; gm.style.color = "#5be07a"; gm.textContent = "Verstuurd! Check je mail (ook de spammap). De link werkt 14 dagen.";
    if (window.ktKlik) ktKlik("aanvraag-gratis-voorbeeld", "aitoolmatch.nl/website-maken/gratis-verstuurd", c.branche);
  } catch (err) {
    knop.disabled = false;
    if (err && /net al een paar/.test(err.message)) { gm.style.color = "#ff8a8a"; gm.textContent = err.message; return; }
    perMail(gm, "Mail mij mijn voorbeeldsite", [["Naam", $("wm-gnaam").value.trim()], ["Bedrijf", $("wm-gbedrijf").value.trim() || c.naam], ["E-mail", $("wm-gmail").value.trim()], ["Huidige site", c.url], ["Branche", (B[c.branche] || B.anders).w], ["Plaats", c.plaats], ["Diensten", c.diensten]], "je bericht staat al klaar.");
  }
});
toon();
// Vanaf de websitecheck (/website-check/): het gecheckte adres meteen inlezen
try { const w = sessionStorage.getItem("atm-lees"); if (w) { sessionStorage.removeItem("atm-lees"); const tb = document.querySelector('.keuze .tab[data-tab="bestaand"]'); if (/^[a-z0-9.-]{4,120}$/.test(w) && tb && !BESTEL) { tb.click(); $("wm-site").value = w; leesSite(); } } } catch (e) {}
// Voor testen zonder netwerk: window.__wmToon(scanResultaat)
window.__wmToon = async j => { j = norm(j); scan = j; logoInfo = await bekijkLogo(j.logo); zet("wm-naam", j.naam); $("wm-branche").value = B[j.branche] ? j.branche : "anders"; zet("wm-plaats", j.plaats); zet("wm-diensten", (j.dienstenRijk || []).map(d => d.naam).join(", ")); zet("wm-trots", ""); dienstenUitScan = $("wm-diensten").value; kopUitScan = true; toon(); return lees(); };
})();

// 12-12 klant werft klant: ?via=<naam> vult het veld "Aangeraden door" alvast in
try { const v = new URLSearchParams(location.search).get("via"); const el = document.getElementById("wm-fvia"); if (v && el) el.value = v.slice(0, 80); } catch (e) {}
