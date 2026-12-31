// Gratis demo (/demo/ en /en/demo/): website plakken → nieuwe website (sjabloon van de websitemaker) + tool voor de branche (alleen NL).
// Sinds 28-12-2026 (Dave) staat het resultaat er meteen, zonder e-mail. Bewaren per mail kan daarna, onder het voorbeeld.
// /demo/?u=jouwbedrijf.nl (het invulveld bovenaan de homepage) start vanzelf.
// Scan en AI lopen via Worker atm-demo (niets bewaard). De demo zelf wordt 14 dagen bewaard via de gratis-voorbeeldmodule
// (Worker mailsync, POST /gratis met bron "demo"); de link gaat per mail. ?d=<id> opent een bewaarde demo.
(() => {
const $ = id => document.getElementById(id);
const EN = document.documentElement.lang === "en", T = (nl, en) => EN ? en : nl;
if (typeof WMSite === "undefined" || !$("dm-form")) return;
const {site, B, hex2, bekijkLogo} = WMSite;
const SCAN = "https://tool.aitoolmatch.nl/", GV = "https://post.aitoolmatch.nl/gratis";
const kt = (label, pad, pos) => { if (window.ktKlik) ktKlik(label, "aitoolmatch.nl/demo/" + (pad || ""), pos || ""); };
const okUrl = u => typeof u === "string" && /^https:\/\/[^\s"'()<>\\]+$/.test(u);
const okLogo = u => okUrl(u) || (typeof u === "string" && /^data:image\/(png|jpeg|webp|gif|svg\+xml)[;,]/.test(u));
const kaal = u => String(u || "").trim().replace(/^https?:\/\//i, "").replace(/^www\./i, "").replace(/\/.*$/, "").toLowerCase();
let c = null, bewaardId = "";

// ---- van scan naar site-instellingen, en heen en terug naar de opslag (zelfde vorm als de websitemaker) ----
const uitScan = async (j, url) => {
  const li = await bekijkLogo(j.logo);
  const dn = (j.dienstenRijk && j.dienstenRijk.length ? j.dienstenRijk.map(d => d.naam) : j.diensten || []).join(", ");
  return {naam: j.naam || "", branche: B[j.branche] ? j.branche : "anders", plaats: j.plaats || "", diensten: dn, trots: "", stijl: "klassiek", logo: j.logo || "",
    kleur: hex2(li.kleur) || hex2(j.kleur) || "", logoLicht: !!li.licht, scan: j, kopUitScan: true, dienstenOngewijzigd: true, url, taal: T("", "en")};
};
const pakket = c => {
  const sc = c.scan || {}, dr = (sc.dienstenRijk || []).filter(d => d && d.naam), ct = sc.contact || {};
  const logo = /^data:/.test(c.logo) && c.logo.length > 300000 ? "" : c.logo;
  return {naam: c.naam, branche: c.branche, plaats: c.plaats, diensten: c.diensten, trots: c.trots, stijl: c.stijl, logo, logoSoort: "logo", kleur: c.kleur,
    kop: sc.kop || "", intro: sc.intro || "", cta: sc.cta || "", dt: dr.map(d => d.tekst || ""), kenm: (sc.usps || []).map(u => ({titel: u.t, sub: u.s})), tel: ct.telefoon || "", mail: ct.email || "", url: c.url, fotos: sc.fotos || [],
    logoLicht: c.logoLicht, kopUitScan: c.kopUitScan, dienstenOngewijzigd: c.dienstenOngewijzigd,
    v2: {accent: sc.accent || "", kop: sc.kop || "", intro: sc.intro || "", over: sc.over || "", cta: sc.cta || "", usps: sc.usps || [], dienstenRijk: dr, fotos: sc.fotos || [], bijschrift: sc.bijschrift || {}, contact: ct, social: sc.social || {}, menu: sc.menu || [], fonts: sc.fonts || {}, rating: sc.rating || null}};
};
const uitOpslag = v => {
  const w = v.v2 || {}, dn = String(v.diensten || "").split(",").map(x => x.trim()).filter(Boolean);
  const scan = v.v2 ? Object.assign({}, w) : {kop: v.kop || "", intro: v.intro || "", cta: v.cta || "", dienstenRijk: dn.map((n, i) => ({naam: n, tekst: (v.dt || [])[i] || ""})), contact: {telefoon: v.tel || "", email: v.mail || ""}, usps: []};
  scan.ok = true; scan.fotos = (w.fotos || v.fotos || []).filter(okUrl).slice(0, 6); scan.logo = okLogo(v.logo) ? v.logo : ""; scan.kleur = hex2(v.kleur);
  return {naam: v.naam || "", branche: B[v.branche] ? v.branche : "anders", plaats: v.plaats || "", diensten: v.diensten || "", trots: v.trots || "", stijl: v.stijl || "klassiek", logo: scan.logo,
    kleur: hex2(v.kleur) || "", logoLicht: !!v.logoLicht, scan, kopUitScan: v.v2 ? !!v.kopUitScan : !!v.kop, dienstenOngewijzigd: !!v.dienstenOngewijzigd, url: v.url || "", taal: T("", "en")};
};

// ---- voorbeeld tonen: desktop/mobiel en volledig scherm ----
const vp = $("dm-vp"), fr = $("dm-frame");
let modus = matchMedia("(max-width: 700px), (pointer: coarse) and (max-width: 900px)").matches ? "mobiel" : "desktop";
const schaal = () => {
  if (!vp.clientWidth) return;
  const H = vp.clientHeight;
  if (modus === "mobiel") { const k = Math.min(1, (H - 40) / 780, (vp.clientWidth - 40) / 390); vp.classList.add("mob"); fr.style.width = "390px"; fr.style.height = Math.round((H - 40) / k) + "px"; fr.style.transform = `scale(${k})`; fr.style.left = Math.round((vp.clientWidth - 390 * k) / 2) + "px"; fr.style.top = "20px"; return; }
  const k = vp.clientWidth / 1040; vp.classList.remove("mob"); fr.style.width = "1040px"; fr.style.height = Math.round(H / k) + "px"; fr.style.left = "0"; fr.style.top = "0"; fr.style.transform = `scale(${k})`;
};
const zetModus = m => { modus = m; document.querySelectorAll("[data-dm-modus]").forEach(x => { const on = x.dataset.dmModus === m; x.classList.toggle("on", on); x.setAttribute("aria-pressed", on); }); schaal(); const o = $("dm-vol"); if (o) o.classList.toggle("mob", m === "mobiel"); };
document.querySelectorAll("[data-dm-modus]").forEach(x => x.addEventListener("click", () => { zetModus(x.dataset.dmModus); kt("demo-" + x.dataset.dmModus, "weergave"); }));
const vol = () => {
  let o = $("dm-vol");
  if (!o) {
    o = document.createElement("div"); o.id = "dm-vol"; o.setAttribute("role", "dialog"); o.setAttribute("aria-label", T("Je nieuwe website op volledig scherm", "Your new website, full screen"));
    o.innerHTML = '<div class="vb"><span>' + T("Je nieuwe website", "Your new website") + '</span><div class="dm-seg"><button type="button" data-dm-modus="desktop">Desktop</button><button type="button" data-dm-modus="mobiel">' + T("Mobiel", "Mobile") + '</button></div><button type="button" class="vd">' + T("Sluiten", "Close") + ' ✕</button></div><div class="vw"><iframe title="' + T("Je nieuwe website op volledig scherm", "Your new website, full screen") + '" sandbox="allow-same-origin"></iframe></div>';
    o.addEventListener("contextmenu", e => e.preventDefault());
    const dicht = () => { o.hidden = true; document.body.style.overflow = ""; };
    o.querySelector(".vd").addEventListener("click", dicht);
    o.querySelectorAll("[data-dm-modus]").forEach(x => x.addEventListener("click", () => zetModus(x.dataset.dmModus)));
    document.body.appendChild(o);
    addEventListener("keydown", e => { if (e.key === "Escape" && !o.hidden) dicht(); });
  }
  const vf = o.querySelector("iframe");
  // volledig scherm = de complete, werkende website (meerdere pagina's, formulier, chatbot en offertetool)
  if (window.WMCompleet && c) { try { WMCompleet.toon(vf, c, WMCompleet.uitLink()); } catch (e) { vf.setAttribute("sandbox", "allow-same-origin"); vf.srcdoc = fr.srcdoc; } } else vf.srcdoc = fr.srcdoc;
  if (window.WMCompleet && !WMCompleet.uitLink().tools) o.querySelector(".vb span").innerHTML = "Je nieuwe website<small> · chatbot en offertetool zijn extra's</small>";
  o.hidden = false; document.body.style.overflow = "hidden"; zetModus(modus); kt("demo-volledig", "volledig", modus);
};
$("dm-volknop").addEventListener("click", vol);
addEventListener("resize", schaal);

// ---- laadscherm ----
const STAPPEN = EN ? ["Opening your website", "Finding your logo and brand colors", "Reading your copy and services", "Collecting photos and contact details", "Building your new website"]
  : ["Je website openen", "Logo en merkkleuren bepalen", "Teksten en diensten lezen", "Foto's en contactgegevens verzamelen", "Je nieuwe website opbouwen", "Je tool klaarzetten"];
let laadTimer = 0;
const laadStart = () => {
  const ol = $("dm-stappen"); ol.innerHTML = STAPPEN.map(s => `<li>${s}</li>`).join(""); let i = 0;
  const zet = () => [...ol.children].forEach((li, n) => { li.className = n < i ? "ok" : n === i ? "nu" : ""; });
  zet(); $("dm-laad").hidden = false; clearInterval(laadTimer);
  laadTimer = setInterval(() => { if (i < STAPPEN.length - 2) { i++; zet(); } }, 1500);
  return async () => { clearInterval(laadTimer); for (i = Math.max(i, STAPPEN.length - 2); i <= STAPPEN.length; i++) { zet(); await new Promise(r => setTimeout(r, 450)); } $("dm-laad").hidden = true; };
};

// ---- Tool per branche ----
const eerste = c => (String(c.diensten || "").split(",")[0] || "").trim();
const inPlaats = c => c.plaats ? " in " + c.plaats : "";
const TB = {
  makelaar: {w: "Makelaar", tools: [
    {m: "tekst", t: "Woningtekst", l: "Kenmerken van de woning", vb: c => `Tussenwoning uit 1936, 112 m², 4 slaapkamers, tuin op het zuiden van 14 meter diep, nieuwe keuken uit 2023, energielabel B, rustige straat${inPlaats(c)}, vraagprijs € 425.000 k.k.`},
    {m: "mail", t: "Antwoord op een klantmail", l: "De mail van je klant", vb: () => "Goedemiddag, wij overwegen ons huis te verkopen. Wat kost een waardebepaling en hoe snel kunnen jullie langskomen? Groet, familie De Vries"},
    {m: "social", t: "Posts voor social media", l: "Onderwerp en toon", vb: c => `Onderwerp: nieuw in de verkoop, gezinswoning met tuin op het zuiden${inPlaats(c)}. Toon: warm en zakelijk.`}]},
  salon: {w: "Kapper of salon", tools: [
    {m: "mail", t: "Antwoord op een klantbericht", l: "Het bericht van je klant", vb: () => "Hoi, kan ik zaterdag nog terecht voor knippen en kleuren? En wat kost dat ongeveer? Groetjes, Sanne"},
    {m: "social", t: "Posts voor social media", l: "Onderwerp en toon", vb: c => `Onderwerp: er is deze week nog plek voor ${eerste(c).toLowerCase() || "een behandeling"}. Toon: vrolijk en persoonlijk.`}]},
  bakker: {w: "Bakker", tools: [
    {m: "social", t: "Posts voor social media", l: "Onderwerp en toon", vb: () => "Onderwerp: dit weekend vers desembrood en appeltaart van eigen recept. Toon: warm en ambachtelijk."},
    {m: "mail", t: "Antwoord op een bestelvraag", l: "Het bericht van je klant", vb: () => "Goedemorgen, kan ik voor zaterdag 30 belegde broodjes en een slagroomtaart voor 12 personen bestellen? Ik haal het graag om 10 uur op. Groet, Karin"}]},
  administratie: {w: "Administratie of boekhouding", tools: [
    {m: "mail", t: "Antwoord op een klantmail", l: "De mail van je klant", vb: () => "Hoi, ik heb de bonnen van het vierde kwartaal nog niet aangeleverd. Tot wanneer kan dat nog voor de btw-aangifte, en moeten de bankafschriften er ook bij? Groet, Mark"},
    {m: "offerte", t: "Offerte uit je notities", l: "Je notities", vb: () => "Eenmanszaak De Wit, Zwolle. Jaarrekening en aangifte inkomstenbelasting 2026, 6 uur. Btw-aangifte per kwartaal, 4 keer 1 uur. Uurtarief € 85 excl. btw."}]},
  webshop: {w: "Webshop", tools: [
    {m: "tekst", t: "Productbeschrijving", l: "Kenmerken van het product", vb: () => "Leren schoudertas, cognac, 28 x 20 x 9 cm, volnerfleer, verstelbare riem, binnenvak met rits, past een tablet in, handgemaakt, 2 jaar garantie."},
    {m: "mail", t: "Antwoord voor de klantenservice", l: "De mail van je klant", vb: () => "Hoi, ik heb vorige week een bestelling geplaatst (order 10482) maar nog niets gehoord over de levering. Kunnen jullie laten weten wanneer hij komt? Groet, Sanne"}]},
  horeca: {w: "Horeca", tools: [
    {m: "mail", t: "Antwoord op een reservering", l: "De mail van je gast", vb: () => "Goedemiddag, wij willen op vrijdag 19 december met 24 collega's komen eten, rond 18:30. Hebben jullie een menu voor groepen en kan er iemand vegetarisch eten? Groet, Linda"},
    {m: "social", t: "Posts voor social media", l: "Onderwerp en toon", vb: () => "Onderwerp: nieuwe winterkaart met stoofgerechten, vanaf deze week. Toon: gastvrij en warm."}]},
  vakman: {w: "Vakman of bouw", tools: [
    {m: "offerte", t: "Offerte uit je notities", l: "Je notities", vb: c => `Fam. Jansen${c.plaats ? ", " + c.plaats : ""}. ${eerste(c) || "Werkzaamheden"}: 2 dagen met 2 man, materiaal € 1.240. Uurtarief € 58 excl. btw.`},
    {m: "mail", t: "Antwoord op een klantmail", l: "De mail van je klant", vb: c => `Goedemiddag, wij zoeken iemand voor ${eerste(c).toLowerCase() || "een klus"}. Kunnen jullie langskomen voor een prijsopgave en op welke termijn kan dat? Groet, Peter`}]},
  algemeen: {w: "Ander soort bedrijf", tools: [
    {m: "mail", t: "Antwoord op een klantmail", l: "De mail van je klant", vb: c => `Goedemiddag, ik heb interesse in ${eerste(c).toLowerCase() || "jullie diensten"}. Wat zijn de mogelijkheden en wat kost het ongeveer? Groet, Peter`},
    {m: "offerte", t: "Offerte uit je notities", l: "Je notities", vb: c => `Klant De Boer BV. ${eerste(c) || "Opdracht"}: 8 uur, uurtarief € 75 excl. btw. Start volgende maand.`},
    {m: "social", t: "Posts voor social media", l: "Onderwerp en toon", vb: c => `Onderwerp: ${eerste(c).toLowerCase() || "onze dienstverlening"}, wat we doen en voor wie. Toon: zakelijk en vriendelijk.`}]}
};
const HERKEN = [["makelaar", /makelaar|makelaardij|woning(en)? (verkopen|kopen)|taxatie|aankoopmakelaar/i], ["salon", /kapper|kapsalon|haarsalon|\bsalon\b|schoonheids|nagelstudio|barbier|barber|beauty|knippen/i],
  ["bakker", /bakker|banket|patisserie|\bbrood\b|taarten/i], ["administratie", /administratie|boekhoud|accountan|belasting|fiscaal|fiscale|jaarrekening|salarisadmin/i],
  ["webshop", /webshop|winkelwagen|winkelmand|gratis verzending|retourneren|bestel online|online shop/i], ["horeca", /restaurant|brasserie|eetcaf|lunchroom|bistro|reserveer|menukaart/i],
  ["vakman", /hovenier|tuinaanleg|aannemer|verbouw|schilder|installat|loodgieter|dakdekker|stukadoor|timmer|elektricien|garage|autobedrijf|\bapk\b/i]];
const UIT_SCAN = {makelaar: "makelaar", salon: "salon", horeca: "horeca", webshop: "webshop", hovenier: "vakman", aannemer: "vakman", schilder: "vakman", installateur: "vakman", garage: "vakman"};
const herken = c => {
  const sc = c.scan || {}, bron = [sc.kop, sc.intro].join(" "); // zwakke aanwijzing: alleen kop en intro, niet de lopende tekst
  const sterk = HERKEN.find(([, re]) => re.test(c.naam + " " + c.diensten)); if (sterk) return sterk[0];
  if (UIT_SCAN[c.branche]) return UIT_SCAN[c.branche];
  const zwak = HERKEN.find(([, re]) => re.test(bron)); return zwak ? zwak[0] : "algemeen";
};
const TOOL = !!$("dm-tool-pane"), bSel = $("dm-branche") || document.createElement("select"); bSel.innerHTML = Object.entries(TB).map(([k, v]) => `<option value="${k}">${v.w}</option>`).join("");
let tool = null, aangepast = false, bezig = false;
const zetTool = i => {
  if (!TOOL) return;
  const lijst = TB[bSel.value].tools; tool = lijst[i] || lijst[0];
  $("dm-kies").innerHTML = lijst.map((t, n) => `<button type="button" data-n="${n}" class="${t === tool ? "on" : ""}" aria-pressed="${t === tool}">${t.t}</button>`).join("");
  $("dm-inlabel").textContent = tool.l; $("dm-in").value = tool.vb(c || {diensten: "", plaats: ""}); aangepast = false;
  const u = $("dm-uit"); u.className = "dm-uit leeg"; u.textContent = "Klik op de knop. Binnen een paar seconden staat hier je concept."; $("dm-kopieer").hidden = true;
};
if (TOOL) $("dm-kies").addEventListener("click", e => { const b = e.target.closest("button[data-n]"); if (b) { zetTool(+b.dataset.n); kt("demo-tool-" + tool.m, "tool", bSel.value); } });
if (TOOL) bSel.addEventListener("change", () => { zetTool(0); links(); kt("demo-branche-" + bSel.value, "tool"); });
if (TOOL) $("dm-in").addEventListener("input", () => { aangepast = true; });
const FOUT = {limiet: "Je hebt de gratis tool nu een paar keer gebruikt. Over een uur kan het weer.", onderwerp: "Hier kan de tool niets mee. Beschrijf een klus, een klantvraag of een product van je bedrijf.", invoer: "Typ iets meer, minstens één volledige zin."};
if (TOOL) $("dm-maak").addEventListener("click", async () => {
  if (bezig || !tool) return; const inv = $("dm-in").value.trim(), u = $("dm-uit"), knop = $("dm-maak");
  if (inv.length < 15) { u.className = "dm-uit leeg"; u.textContent = FOUT.invoer; return; }
  bezig = true; knop.disabled = true; knop.textContent = "Bezig…"; u.className = "dm-uit leeg"; u.textContent = "De tool schrijft je concept…"; $("dm-kopieer").hidden = true;
  const naam = (c && c.naam) || "", dn = c ? String(c.diensten || "").slice(0, 160) : "";
  const ctx = !naam ? "" : tool.m === "tekst" ? `Aanbieder: ${naam}${inPlaats(c)}.\n` : `Bedrijf: ${naam}${inPlaats(c)}.${dn ? " Diensten: " + dn + "." : ""}\n`;
  const pre = tool.m === "tekst" ? "Kenmerken: " : tool.m === "offerte" ? "Notities: " : tool.m === "mail" ? "Bericht van de klant: " : "";
  try {
    const r = await fetch(SCAN, {method: "POST", credentials: "omit", headers: {"Content-Type": "application/json"}, body: JSON.stringify({modus: tool.m, invoer: (ctx + pre + inv).slice(0, 1500)})});
    const j = await r.json().catch(() => ({}));
    if (!j.ok) throw new Error(FOUT[j.fout] || "Het is nu druk. Probeer het zo nog eens.");
    let t = String(j.tekst || ""); if (naam) t = t.replace(/\[(naam )?bedrijf(snaam)?\]/gi, naam);
    u.className = "dm-uit"; u.textContent = t; $("dm-kopieer").hidden = false;
    kt("demo-concept-" + tool.m, "tool-klaar", aangepast ? "eigen" : "voorbeeld");
  } catch (e) { u.className = "dm-uit leeg"; u.textContent = e.message || "Het is nu druk. Probeer het zo nog eens."; }
  finally { bezig = false; knop.disabled = false; knop.textContent = "Maak het concept"; }
});
if (TOOL) $("dm-kopieer").addEventListener("click", async () => { try { await navigator.clipboard.writeText($("dm-uit").textContent); $("dm-kopieer").textContent = "Gekopieerd"; setTimeout(() => { $("dm-kopieer").textContent = "Kopieer"; }, 1600); } catch (e) {} });

// ---- tabbladen ----
const CTA = EN ? {
  site: ["Put this website live on your own domain", "We finish it with your own copy and photos, for $49 a month.", "Get this website", "See what is included"],
  winkel: ["Do you sell online? We build your store too", "Tell us how many products you have and you know the price up front. A website without a store is $49 a month.", "Request your store price", "Just this website"]
} : {
  site: ["Zet deze website live op je eigen domein", "Wij maken hem af met je eigen teksten en foto's, voor €49 per maand.", "Bestel deze website", "Pas hem eerst aan"],
  winkel: ["Verkoop je online? Dan maken we ook je webshop", "Vertel hoeveel producten je hebt en je hoort vooraf de prijs. Een website zonder winkel kost €49 per maand.", "Vraag je webshopprijs aan", "Alleen deze website"],
  tool: ["Deze tool met je eigen prijzen, toon en voorbeelden", "Eerst een gratis demo met jouw materiaal, daarna een vaste prijs. Vanaf €99 per maand.", "Vraag je tool op maat aan", "Bekijk de prijzen"]
};
let tab = "site";
// Verkoopt de gescande site online, dan geldt de €49 niet: webshop krijgt vooraf een eigen prijs (Dave 29-12).
const winkel = () => tab === "site" && !!c && bSel.value === "webshop";
const links = () => {
  const basis = bewaardId ? "/website-maken/?bekijk=" + bewaardId : "/website-maken/?demo=1";
  const w = winkel(), v = CTA[w ? "winkel" : tab]; $("dm-ctakop").textContent = v[0]; $("dm-ctasub").textContent = v[1]; $("dm-bestel").textContent = v[2]; $("dm-pasaan").textContent = v[3];
  const enSite = "/en/website-builder/?pakket=Website+per+maand&site=" + encodeURIComponent(kaal(c && c.url)) + "&utm_source=demo#live";
  if (w) { $("dm-bestel").href = T("/webshop-laten-maken/", "/en/ecommerce-website-design/") + "?shop=" + encodeURIComponent(kaal(c.url)) + "&utm_source=demo" + T("#aanvragen", "#request"); $("dm-pasaan").href = EN ? enSite : basis; return; }
  if (EN) { $("dm-bestel").href = enSite; $("dm-pasaan").href = "/en/website-builder/#plans-done"; return; }
  $("dm-bestel").href = tab === "site" ? basis + "&bestel=1&utm_source=demo" : "/?utm_source=demo#aanvragen"; $("dm-pasaan").href = tab === "site" ? basis : "/wat-kost-een-ai-tool/";
};
const zetTab = t => {
  tab = t; document.querySelectorAll("[data-dm-tab]").forEach(x => { const on = x.dataset.dmTab === t; x.classList.toggle("on", on); x.setAttribute("aria-selected", on); });
  $("dm-site-pane").hidden = t !== "site"; if (TOOL) $("dm-tool-pane").hidden = t !== "tool"; links(); if (t === "site") schaal();
};
document.querySelectorAll("[data-dm-tab]").forEach(x => x.addEventListener("click", () => { zetTab(x.dataset.dmTab); kt("demo-tab-" + x.dataset.dmTab, x.dataset.dmTab); }));
$("dm-bestel").addEventListener("click", () => kt(winkel() ? "demo-webshop-prijs" : tab === "site" ? "demo-bestel-website" : "demo-tool-op-maat", "bestel", tab));
$("dm-pasaan").addEventListener("click", () => kt(tab === "site" ? "demo-pas-aan" : "demo-prijzen", "verder", tab));

// ---- demo tonen ----
const info = (html, zwak) => { const p = $("dm-info"); p.innerHTML = html; p.className = "dm-info" + (zwak ? " zwak" : ""); p.hidden = !html; };
const zetAdres = d => { const b = $("dm-url"), i = d.indexOf("."); b.textContent = i > 0 ? d.slice(0, i) : d; b.nextSibling.textContent = i > 0 ? d.slice(i) : ""; };
const toon = () => {
  const sc = c.scan || {};
  fr.srcdoc = site(c);
  zetAdres(kaal(c.url) || ((c.naam || "").toLowerCase().replace(/[^a-z0-9]+/g, "").slice(0, 24) || T("jouwbedrijf", "yourbusiness")) + T(".nl", ".com"));
  $("dm-titel").textContent = c.naam ? T("De nieuwe website van ", "The new website of ") + c.naam : T("Je nieuwe website", "Your new website");
  if (TOOL) $("dm-tintro").innerHTML = "";
  const s = document.createElement("span"); s.textContent = `Deze tool kent ${c.naam || "je bedrijf"}${c.diensten ? " en je diensten" : ""} al. Probeer het voorbeeld of typ een echte klus of klantvraag.`; if (TOOL) $("dm-tintro").appendChild(s);
  bSel.value = herken(c); zetTool(0);
  $("dm-res").hidden = false; zetTab("site"); zetModus(modus);
  const n = (sc.fotos || []).length, nd = String(c.diensten || "").split(",").filter(x => x.trim()).length;
  return {fotos: n, diensten: nd, logo: !!c.logo, sterk: n >= 3 && nd >= 2 && !!c.logo};
};
const bewaarLokaal = () => { try { sessionStorage.setItem("atm-demo", JSON.stringify(pakket(c))); } catch (e) { try { const p = pakket(c); p.logo = ""; sessionStorage.setItem("atm-demo", JSON.stringify(p)); } catch (e2) {} } };

// ---- start: scan en meteen tonen; daarna kun je de link laten mailen ----
const f = $("dm-form"), msg = $("dm-msg"), bw = $("dm-bewaar");
const meld = (html, fout, p = msg) => { p.innerHTML = html; p.className = "dm-msg" + (fout ? " fout" : ""); };
const goedAdres = u => /^[^\s@]+\.[a-z]{2,}(\/.*)?$/i.test(String(u).replace(/^https?:\/\//i, ""));
const contact = w => { let k = {}; try { k = JSON.parse(sessionStorage.getItem("atm-demo-contact") || "null") || {}; if (w) sessionStorage.setItem("atm-demo-contact", JSON.stringify(Object.assign(k, w))); } catch (e) {} return k; };
const klaarMelding = q => {
  const tel = (n, een, meer) => n && `${n} ${n === 1 ? een : meer}`;
  const S2 = c.scan || {}, tl = (S2.contact || {}).telefoon;
  const gevonden = EN ? [q.logo && "your logo", c.kleur && "your colors", tel(q.diensten, "service", "services"), tel(q.fotos, "photo", "photos"), tl && "your contact details"].filter(Boolean)
    : [q.logo && "je logo", c.kleur && "je kleuren", tel(q.diensten, "dienst", "diensten"), tel(q.fotos, "foto", "foto's"), tl && "je contactgegevens"].filter(Boolean);
  const lijst = gevonden.length > 1 ? gevonden.slice(0, -1).join(", ") + T(" en ", " and ") + gevonden.slice(-1) : gevonden[0] || T("je teksten", "your copy");
  if (EN) return info(q.sterk ? `Taken from your site: ${lijst}. We write the rest for you.` : `Taken from your site: ${lijst}. We found ${!q.logo ? "no logo" : q.fotos < 3 ? "few photos" : "few services"} on your homepage. Send them along with your order and we add them.`, !q.sterk);
  info(q.sterk ? `Overgenomen van je site: ${lijst}. Bekijk ook het tabblad <b>Je tool</b>.` : `Overgenomen van je site: ${lijst}. We vonden ${!q.logo ? "geen logo" : q.fotos < 3 ? "weinig foto's" : "weinig diensten"} op je homepage. <a href="/website-maken/?demo=1">Vul het aan in de websitemaker</a> of laat ons de site voor je afmaken.`, !q.sterk);
};
const bewaarOpen = () => { if (bw) { bw.hidden = false; bw.classList.remove("klaar"); meld("", false, $("dm-mmsg")); } };
let loopt = false;
const start = async (u, snel) => {
  if (loopt) return; loopt = true;
  const knop = $("dm-knop"), tekst = knop.textContent;
  knop.disabled = true; knop.textContent = T("Bezig…", "Working…"); meld(""); bewaardId = ""; info(""); if (bw) bw.hidden = true;
  kt("demo-start", "start", snel ? "homepage" : "demopagina");
  $("dm-titel").textContent = T("Je nieuwe website", "Your new website"); zetAdres(kaal(u));
  $("dm-res").hidden = false; zetTab("site"); fr.srcdoc = "<!doctype html><body style='margin:0;background:#fff'></body>"; zetModus(modus);
  const klaar = laadStart(); $("dm-res").scrollIntoView({behavior: snel ? "auto" : "smooth", block: "start"});
  try {
    const r = await fetch(SCAN, {method: "POST", credentials: "omit", headers: {"Content-Type": "application/json"}, body: JSON.stringify({modus: "scan", url: u, taal: T("nl", "en")})});
    const j = await r.json().catch(() => ({}));
    if (!j.ok) throw new Error(j.fout || String(r.status));
    c = await uitScan(j, u); const q = toon(); await klaar(); bewaarLokaal(); contact({dom: kaal(u), taal: T("nl", "en")});
    kt("demo-gemaakt-" + bSel.value, "gemaakt", q.sterk ? "sterk" : "zwak");
    klaarMelding(q); bewaarOpen();
  } catch (err) {
    clearInterval(laadTimer); $("dm-laad").hidden = true; $("dm-res").hidden = true; c = null;
    const waarom = err.message === "limiet" ? T("Je hebt net al een paar voorbeelden gemaakt. Over een uur kan het weer.", "You just made a few examples. You can try again in an hour.") : err.message === "url" ? T("Dit adres herkennen we niet. Controleer het en probeer het opnieuw.", "We do not recognize this address. Please check it and try again.") : T("We konden je website nu niet lezen.", "We could not read your website right now.");
    meld(waarom + T(' Je kunt je site ook zelf opbouwen in de <a href="/website-maken/">websitemaker</a>.', ' You can also <a href="/en/website-builder/#live">tell us about your business</a> and we make the example for you.'), true); kt("demo-mislukt", "mislukt", err.message);
    f.scrollIntoView({behavior: "smooth", block: "center"});
  } finally { loopt = false; knop.disabled = false; knop.textContent = tekst; }
};
f.addEventListener("submit", e => {
  e.preventDefault();
  const u = $("dm-site").value.trim();
  if (!goedAdres(u)) { meld(T("Vul het adres van je website in, bijvoorbeeld jouwbedrijf.nl.", "Enter the address of your website, for example yourbusiness.com."), true); $("dm-site").focus(); return; }
  start(u);
});
// link mailen (voorbeeld 14 dagen bewaard)
if (bw) bw.addEventListener("submit", async e => {
  e.preventDefault(); if (!c) return;
  const mail = $("dm-mail").value.trim(), knop = $("dm-mailknop"), mm = $("dm-mmsg");
  if (!/^[^\s@<>"]+@[^\s@<>"]+\.[a-z]{2,}$/i.test(mail)) { meld("Vul je e-mailadres in, dan mailen we de link.", true, mm); $("dm-mail").focus(); return; }
  if (!$("dm-ok").checked) { meld("Vink aan dat je akkoord bent met de privacyverklaring.", true, mm); $("dm-ok").focus(); return; }
  knop.disabled = true; knop.textContent = "Bezig…"; meld("", false, mm);
  try {
    const rm = await fetch(GV, {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: JSON.stringify({bron: "demo", naam: "", bedrijf: c.naam, email: mail, akkoord: true, toestemming: $("dm-tips").checked, website: $("dm-web").value, voorbeeld: pakket(c)})});
    const jm = await rm.json().catch(() => ({}));
    if (rm.ok && jm.ok) { contact({email: mail}); bw.classList.add("klaar"); meld("De link staat in je mail. Hij werkt 14 dagen.", false, mm); kt("aanvraag-gratis-demo", "gemaild", bSel.value); }
    else meld(rm.status === 429 ? "Mailen lukte niet, omdat je er net al een paar hebt gemaakt. Probeer het over een uur nog eens." : "De link mailen lukte nu niet. Probeer het zo nog eens.", true, mm);
  } catch (e2) { meld("De link mailen lukte nu niet. Probeer het zo nog eens.", true, mm); }
  finally { knop.disabled = false; knop.textContent = "Mail mij de link"; }
});

// ---- binnenkomst: bewaarde demo (?d=) of adres vooraf ingevuld (?u=) ----
const qs = new URLSearchParams(location.search), d = qs.get("d"), uq = qs.get("u");
if (uq && !d) {
  $("dm-site").value = kaal(uq) || uq.slice(0, 200);
  if (/^[a-z0-9.-]+\.[a-z]{2,}$/i.test(kaal(uq))) {
    // terug in de browser of opnieuw laden: het voorbeeld van net staat er meteen weer, zonder nieuwe scan
    const k = contact(); let v = null; try { v = JSON.parse(sessionStorage.getItem("atm-demo") || "null"); } catch (e) {}
    if (v && v.naam && k.dom === kaal(uq) && k.taal === T("nl", "en")) { c = uitOpslag(v); klaarMelding(toon()); bewaarOpen(); $("dm-res").scrollIntoView({block: "start"}); }
    else start(kaal(uq), true);
  } else meld(T("Vul het adres van je website in, bijvoorbeeld jouwbedrijf.nl.", "Enter the address of your website, for example yourbusiness.com."), true);
}
if (d && /^[a-f0-9]{32}$/.test(d)) {
  fetch(GV + "/" + d, {credentials: "omit"}).then(r => r.json()).then(j => {
    if (!j.ok) { meld("Deze demo is verlopen en automatisch gewist. Maak hierboven in 2 minuten een nieuwe.", true); return; }
    bewaardId = d; c = uitOpslag(j.voorbeeld); toon(); f.hidden = true; if (f.nextElementSibling) f.nextElementSibling.hidden = true; if (bw) bw.hidden = true;
    info(`Dit is je demo. Hij blijft bewaard tot en met ${new Date(j.verloopt).toLocaleDateString("nl-NL", {day: "numeric", month: "long"})}. Bekijk ook het tabblad <b>Je tool</b>.`);
    kt("demo-bekijk", "bekijk");
    // vanuit de bestelbevestiging: de bestelde website direct op volledig scherm
    if (qs.get("vol") || qs.get("utm_source") === "mail-bestelling") { vol(); const t = document.querySelector("#dm-vol .vb span"); if (t) t.textContent = "Je bestelde website" + (c && c.naam ? " · " + c.naam : ""); info("Dit is de website uit je bestelling. Bekijk ook het tabblad <b>Je tool</b>."); }
  }).catch(() => meld("Je demo laden lukte nu niet. Probeer het straks nog eens.", true));
}
// Voor testen zonder netwerk: window.__dmToon(scanResultaat, url)
window.__dmToon = async (j, url) => { c = await uitScan(j, url || ""); const q = toon(); bewaarLokaal(); return q; };
})();
