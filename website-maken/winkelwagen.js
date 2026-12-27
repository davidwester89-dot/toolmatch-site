// Websitemaker: winkelwagen. Pakket + add-ons + betaalwijze, met totaal. Gaat mee in de Pro-aanvraag (maker.js leest WMWagen).
// Later: zet CHECKOUT op het Mollie-endpoint van de Worker; die rekent de prijs zelf opnieuw uit op basis van de codes (nooit het bedrag uit de browser vertrouwen).
(() => {
const $ = id => document.getElementById(id);
const doos = $("wm-wagen"); if (!doos) return;
const CHECKOUT = null; // bijv. "https://meten.aitoolmatch.nl/checkout" zodra Mollie actief is
// Prijzen excl. btw. Per jaar in één keer is voordeliger dan per maand.
const PRIJS = {
  pro: {naam: "Websitemaker Pro", jaar: 179, maand: 19},
  afmaken: {naam: "Laat ons het afmaken", jaar: 490, maand: 49},
  // Website + AI-pakketten (Dave 17-12): Website Compleet met AI erin, voordeliger dan los
  ai: {naam: "Website + AI", jaar: 790, maand: 79},
  aitel: {naam: "Website + AI + telefoon", jaar: 1490, maand: 149},
  chatbot: {naam: "AI-chatbot", jaar: 279, maand: 29, uitleg: "De AI-assistent met korting bij je website (los €49 p/m). Beantwoordt vragen van bezoekers met de teksten van je eigen site."},
  offerte: {naam: "Offerte- of waardebepalingstool", jaar: 279, maand: 29, uitleg: "Bezoekers krijgen direct een indicatie, jij een warme aanvraag."},
  telefoon: {naam: "AI-telefoonassistent", jaar: 999.5, maand: 99.95, uitleg: "Neemt de telefoon op als jij het niet kunt: beantwoordt vragen en noteert afspraken. 300 belminuten per maand."},
  koppeling: {naam: "Koppelingen", opMaat: true, uitleg: "Met je agenda, boekhouding of CRM. Prijs op maat, we bellen je."}
};
const ADDONS = ["chatbot", "offerte", "telefoon", "koppeling"];
const PAKKETTEN = ["pro", "afmaken", "ai", "aitel"];
// Wat in een pakket zit, staat in de wagen als "inbegrepen" en telt niet los mee
const IN = {ai: ["chatbot", "offerte"], aitel: ["chatbot", "offerte", "telefoon"]};
const inb = k => (IN[st.pakket] || []).includes(k);
// Pakket uit een bestelnaam ("Website afmaken + AI per maand")
const uitNaam = s => /\+ AI \+ telefoon/i.test(s) ? "aitel" : /\+ AI/i.test(s) ? "ai" : /afmaken/i.test(s) ? "afmaken" : "pro";
// Namen op het scherm (Dave 13-12: Website Zelf / Website Compleet). De bestelregel (naam) blijft gelijk: mailsync herkent die tekst.
const TOON = {"Websitemaker Pro": "Website Zelf", "Laat ons het afmaken": "Website Compleet", "AI-chatbot": "AI-assistent (chatbot)"};
const st = {pakket: "pro", per: "jaar", add: new Set()};
// Aanbod (Dave 27-12-2026, voorwaarden art. 15.9): per maand betaalt de klant vanaf de bestelling en kan hij elke maand opzeggen.
// Per jaar krijgt hij bij een websitepakket 3 maanden gratis: het jaarbedrag geldt de eerste keer voor 15 maanden (mailsync rekent die periode ook zo).
const VRIJ = 3;
const vrij = () => st.pakket !== "pro" && st.per === "jaar";
// Wie vóór 28-12-2026 onze mail kreeg, houdt het oude aanbod: 3 maanden gratis, ook per maand. Die links hebben &oud=1.
// De bestelnaam krijgt dan "Start2027 " ervoor: mailsync maakt geen factuur en wij regelen het zoals in de mail stond.
const uq = new URLSearchParams(location.search), OUD = uq.get("oud") === "1" && /^[a-z0-9-]{2,80}$/.test(uq.get("voorbeeld") || "");
const sa = () => OUD && st.pakket !== "pro" && st.per === "maand";
const kiesPakket = p => { st.pakket = p; if (p !== "pro") st.per = "maand"; };
const eur = n => "€" + (Math.round(n * 100) / 100).toLocaleString("nl-NL", {minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2});
const kt = (n, d) => { if (window.ktKlik) ktKlik(n, "aitoolmatch.nl/website-maken/winkelwagen", d || ""); };

const css = document.createElement("style");
css.textContent = `.wagen{background:var(--panel,#fff);border:1px solid var(--line2,#dde3ea);border-radius:18px;padding:22px 22px 18px;margin:18px 0 20px}
.wagen h3{font-size:19px;margin:0 0 12px}.wagen .wk{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px}
.wagen .wk label,.wagen .wa label{display:flex;gap:10px;align-items:flex-start;border:1px solid var(--line2,#dde3ea);border-radius:12px;padding:11px 13px;cursor:pointer;font-size:14.5px;line-height:1.4}
.wagen .wk label:has(input:checked),.wagen .wa label:has(input:checked){border-color:var(--green,#16a34a);box-shadow:0 0 0 1px var(--green,#16a34a)}
.wagen input{width:auto!important;min-height:0;height:auto;flex:0 0 auto;margin:3px 0 0;padding:0;accent-color:var(--green,#16a34a)}.wagen label>span:not(.pr){flex:1 1 auto;text-align:left}.wagen label b{display:block}.wagen small{display:block;color:var(--mut,#4a5568);font-size:13px}.wagen .pr{margin-left:auto;font-weight:700;white-space:nowrap}
.wagen .wper{display:inline-flex;border:1px solid var(--line2,#dde3ea);border-radius:99px;padding:3px;margin:2px 0 14px}.wagen .wper button{border:0;background:none;border-radius:99px;padding:6px 14px;font:inherit;font-size:13.5px;cursor:pointer;color:inherit}
.wagen .wper button.on{background:var(--green,#16a34a);color:var(--g-ink,#000);font-weight:600}.wagen .wa{display:grid;gap:8px;grid-template-columns:minmax(0,1fr)}.wagen .wa label>span:not(.pr){min-width:0}.wagen .wa .pr{flex:none}.wagen h4{font-size:14px;margin:4px 0 8px;color:var(--mut,#4a5568);font-weight:600}
.wagen .wtot{border-top:1px solid var(--line,#eef1f5);margin-top:14px;padding-top:12px;display:grid;gap:4px;font-size:14.5px}.wagen .wtot div{display:flex;justify-content:space-between;gap:12px}
.wagen .wtot .g{font-size:17px;font-weight:700}.wagen .wtot .ib{font-size:15.5px;font-weight:700;border-top:1px solid #eceef1;padding-top:10px;margin-top:6px}.wagen .wtot .lt{color:var(--mut,#4a5568);font-size:13px}.wagen .wtot .s{color:var(--green,#16a34a);font-weight:600;font-size:13.5px;flex-wrap:wrap;align-items:center}.wagen .wnaar{border:1px solid var(--green,#16a34a);background:none;border-radius:99px;padding:4px 12px;font:inherit;font-size:13px;cursor:pointer;color:inherit}.wagen .wn{color:var(--mut,#4a5568);font-size:13px;margin-top:8px}
.addon .wvoeg{margin-top:12px;width:auto;min-height:38px;padding:8px 14px;font-size:14px}.addon .wvoeg.on{background:transparent;color:inherit;border:1px solid var(--green,#16a34a)}
@media(max-width:640px){.wagen{padding:16px 14px}.wagen .wk{grid-template-columns:1fr}}`;
document.head.appendChild(css);

doos.innerHTML = `<h3>Je bestelling</h3>
<div class="wk" role="radiogroup" aria-label="Pakket">
 <label><input type="radio" name="wg-pakket" value="pro" checked><span><b>Website Zelf</b><small>Jouw site live op je eigen domein</small></span></label>
 <label><input type="radio" name="wg-pakket" value="afmaken"><span><b>Website Compleet</b><small>${eur(PRIJS.afmaken.maand)} per maand: wij maken het af, hosting en onderhoud inbegrepen</small></span></label>
 <label><input type="radio" name="wg-pakket" value="ai"><span><b>Website + AI</b><small>${eur(PRIJS.ai.maand)} per maand: Website Compleet met AI-assistent en offertetool</small></span></label>
 <label><input type="radio" name="wg-pakket" value="aitel"><span><b>Website + AI + telefoon</b><small>${eur(PRIJS.aitel.maand)} per maand: ook de AI-telefoonassistent, 300 belminuten</small></span></label>
</div>
<div class="wper" role="radiogroup" aria-label="Betaalwijze"><button type="button" data-wg-per="jaar" role="radio">Per jaar (voordeligst)</button><button type="button" data-wg-per="maand" role="radio">Per maand</button></div>
<h4>Voeg toe aan je site</h4>
<div class="wa">${ADDONS.map(k => `<label><input type="checkbox" data-wg-add="${k}"><span><b>${PRIJS[k].naam}</b><small>${PRIJS[k].uitleg}</small></span><span class="pr" data-wg-pr="${k}"></span></label>`).join("")}</div>
<div class="wtot" aria-live="polite"></div>
<p class="wn">Prijzen excl. btw. Na het versturen krijg je per mail de bevestiging en de factuur met betaallink. Met je eerste betaling regel je meteen de automatische incasso, daarna hoef je niets meer te doen.</p>`;

const WN = doos.querySelector(".wn").textContent;
const regels = () => {
  const r = [], p = st.per;
  // Website Compleet (Dave 17-12): één maandprijs voor afmaken, hosting en onderhoud; maandelijks opzegbaar (Dave 22-12). Tools blijven losse extra's.
  r.push({code: st.pakket + "-" + p, naam: PRIJS[st.pakket].naam, bedrag: PRIJS[st.pakket][p], periode: p});
  ADDONS.forEach(k => { if (!st.add.has(k) || inb(k)) return; r.push(PRIJS[k].opMaat ? {code: k, naam: PRIJS[k].naam, bedrag: 0, periode: "op maat"} : {code: k + "-" + p, naam: PRIJS[k].naam, bedrag: PRIJS[k][p], periode: p}); });
  return r;
};
const data = () => {
  const r = regels(), som = per => r.filter(x => x.periode === per).reduce((a, x) => a + x.bedrag, 0);
  return {pakket: st.pakket, per: st.per, addons: [...st.add], regels: r, eenmalig: som("eenmalig"), terugkerend: som(st.per), valuta: "EUR", btw: "excl"};
};
const pakketNaam = () => (sa() ? "Start2027 " : "") + ({afmaken: "Website afmaken", ai: "Website afmaken + AI", aitel: "Website afmaken + AI + telefoon"}[st.pakket] || "Websitemaker Pro") + " per " + st.per;
// Goedkoper als pakket: kies dat dan zelf (nooit duurder maken zonder dat de klant het kiest)
const slim = () => {
  const c = st.add.has("chatbot"), o = st.add.has("offerte"), t = st.add.has("telefoon");
  if (st.pakket === "afmaken" && c && o) st.pakket = "ai";
  if (t && (st.pakket === "ai" || (st.pakket === "afmaken" && (c || o)))) st.pakket = "aitel";
  (IN[st.pakket] || []).forEach(k => st.add.delete(k));
};
const tip = () => {
  if (st.pakket !== "afmaken") return "";
  const c = st.add.has("chatbot"), o = st.add.has("offerte"), t = st.add.has("telefoon");
  if (t) return `<div class="s"><span>Voor ${eur(PRIJS.aitel[st.per] - PRIJS.afmaken[st.per] - PRIJS.telefoon[st.per])} meer zitten de AI-assistent en offertetool er ook in.</span><button type="button" class="wnaar" data-wg-naar="aitel">Kies Website + AI + telefoon</button></div>`;
  if (c || o) return `<div class="s"><span>Voor ${eur(PRIJS.ai[st.per] - PRIJS.afmaken[st.per] - PRIJS[c ? "chatbot" : "offerte"][st.per])} meer krijg je beide tools.</span><button type="button" class="wnaar" data-wg-naar="ai">Kies Website + AI</button></div>`;
  return "";
};
const tekst = () => { const d = data(); return d.regels.map(x => `${x.naam} ${x.periode === "op maat" ? "(op maat)" : x.periode === "inbegrepen" ? "(inbegrepen)" : eur(x.bedrag) + (x.periode === "eenmalig" ? " eenmalig" : " per " + x.periode)}`).join(" + ") + `. Totaal: ${d.eenmalig ? eur(d.eenmalig) + " eenmalig + " : ""}${eur(d.terugkerend)} per ${d.per} excl. btw.${vrij() ? ` ${VRIJ} maanden gratis: eerste periode ${12 + VRIJ} maanden.` : ""}`; };

const teken = () => {
  doos.querySelectorAll("[name=wg-pakket]").forEach(x => { x.checked = x.value === st.pakket; });
  doos.querySelectorAll("[data-wg-per]").forEach(b => { const on = b.dataset.wgPer === st.per; b.classList.toggle("on", on); b.setAttribute("aria-checked", on); });
  doos.querySelectorAll("[data-wg-add]").forEach(x => { const i = inb(x.dataset.wgAdd); x.checked = i || st.add.has(x.dataset.wgAdd); x.disabled = i; });
  ADDONS.forEach(k => { doos.querySelector(`[data-wg-pr="${k}"]`).textContent = inb(k) ? "inbegrepen" : PRIJS[k].opMaat ? "op maat" : `+ ${eur(PRIJS[k][st.per])} per ${st.per}`; });
  document.querySelectorAll(".addon .wvoeg").forEach(b => { const on = st.add.has(b.dataset.wgAdd) || inb(b.dataset.wgAdd); b.classList.toggle("on", on); b.textContent = on ? "✓ In je bestelling" : "+ Voeg toe aan bestelling"; b.setAttribute("aria-pressed", on); });
  const d = data(), w = $("wm-pakket"); if (w) w.value = pakketNaam();
  const wn = doos.querySelector(".wn"); if (wn) wn.textContent = sa() ? "Prijzen excl. btw. Na het versturen mailen we je binnen 1 werkdag. Je betaalt nu niets: voor jou geldt het aanbod uit onze mail." : WN;
  // Besparing met jaarbetaling ten opzichte van 12 x maandprijs
  const jr = d.regels.filter(x => /-(jaar|maand)$/.test(x.code)).map(x => x.code.replace(/-(jaar|maand)$/, ""));
  const spaar = jr.reduce((a, k) => a + (PRIJS[k].maand * 12 - PRIJS[k].jaar), 0);
  doos.querySelector(".wtot").innerHTML = d.regels.map(x => `<div><span>${TOON[x.naam] || x.naam}</span><span>${x.periode === "op maat" ? "op maat" : x.periode === "inbegrepen" ? "inbegrepen" : eur(x.bedrag) + (x.periode === "eenmalig" ? " eenmalig" : " / " + x.periode)}</span></div>`).join("")
    + (d.eenmalig ? `<div class="g"><span>Eenmalig</span><span>${eur(d.eenmalig)}</span></div>` : "")
    + `<div class="g"><span>Per ${d.per}</span><span>${eur(d.terugkerend)}</span></div>`
    + (vrij() ? `<div class="s"><span>${VRIJ} maanden gratis: je betaalt ${eur(d.terugkerend)} voor de eerste ${12 + VRIJ} maanden</span></div>` : "")
    + tip()
    + (sa() || vrij() ? "" : st.per === "jaar" ? `<div class="s"><span>Je bespaart ${eur(spaar)} per jaar ten opzichte van per maand</span></div>` : st.pakket !== "pro" ? `<div class="s"><span>Kies per jaar en krijg ${VRIJ} maanden gratis: ${eur(jr.reduce((a, k) => a + PRIJS[k].jaar, 0))} voor de eerste ${12 + VRIJ} maanden.</span><button type="button" class="wnaar" data-wg-jaar="1">Kies per jaar</button></div>` : `<div class="s"><span>Per jaar betalen scheelt ${eur(spaar)}</span></div>`)
    // Vooraf het bedrag dat je echt betaalt (incl. 21% btw) en wat je aangaat: geen verrassingen bij de factuur
    + (sa() ? `<div class="s"><span>De eerste 3 maanden betaal je niets, zoals in onze mail</span></div>` : "")
    + `<div class="ib"><span>Nu te betalen${sa() ? "" : ", incl. 21% btw"}</span><span>${sa() ? "€0" : eur(Math.round((d.eenmalig + d.terugkerend) * 121) / 100)}</span></div>`
    + `<div class="lt"><span>${sa() ? `De eerste 3 maanden na livegang zijn gratis. Ga je daarna door, dan is het ${eur(d.terugkerend)} per maand excl. btw, maandelijks opzegbaar.` : vrij() ? `De eerste keer ${12 + VRIJ} maanden, daarna per jaar verlengd. Opzeggen tot 1 maand voor het einde.` : st.per === "jaar" ? "12 maanden, daarna per jaar verlengd. Opzeggen tot 1 maand voor het einde." : "Per maand, maandelijks opzegbaar."}${d.regels.some(x => x.periode === "op maat") ? " Koppelingen: prijs op maat, pas na je akkoord." : ""}</span></div>`;
};
// Link vanaf een branchepagina: /website-maken/?pakket=ai
{ const u = new URLSearchParams(location.search), q = u.get("pakket"); if (PAKKETTEN.includes(q)) kiesPakket(q); else if (u.has("start")) { kiesPakket("afmaken"); st.per = "jaar"; } else if (u.has("voorbeeld")) kiesPakket("afmaken"); } // vanaf een voorbeeldpagina: wij maken hem af
const zetPer = p => { if (p !== "jaar" && p !== "maand") return; st.per = p; teken(); };
// Wagen zelf
doos.addEventListener("change", e => {
  const t = e.target;
  if (t.name === "wg-pakket") { kiesPakket(t.value); kt("wagen-pakket-" + t.value); }
  if (t.dataset.wgAdd) { t.checked ? st.add.add(t.dataset.wgAdd) : st.add.delete(t.dataset.wgAdd); kt("wagen-" + (t.checked ? "plus-" : "min-") + t.dataset.wgAdd); }
  slim(); teken();
});
doos.querySelectorAll("[data-wg-per]").forEach(b => b.addEventListener("click", () => { zetPer(b.dataset.wgPer); kt("wagen-per-" + st.per); }));
doos.addEventListener("click", e => { const j = e.target.closest("[data-wg-jaar]"); if (j) { zetPer("jaar"); kt("wagen-start2027-jaar"); return; } const b = e.target.closest("[data-wg-naar]"); if (!b) return; st.pakket = b.dataset.wgNaar; slim(); teken(); kt("wagen-tip-" + st.pakket); });
// Knoppen op de add-onkaarten: direct in de bestelling
const sleutel = h => /chatbot/i.test(h) ? "chatbot" : /offerte|waardebepaling/i.test(h) ? "offerte" : /telefoon/i.test(h) ? "telefoon" : /koppeling/i.test(h) ? "koppeling" : "";
document.querySelectorAll(".addons .addon").forEach(a => {
  const k = sleutel((a.querySelector("h3") || {}).textContent || ""); if (!k) return;
  const b = document.createElement("button"); b.type = "button"; b.className = "btn wvoeg"; b.dataset.wgAdd = k;
  b.addEventListener("click", () => { if (inb(k)) return; const aan = !st.add.has(k); aan ? st.add.add(k) : st.add.delete(k); slim(); teken(); kt("wagen-" + (aan ? "plus-" : "min-") + k, "kaart"); });
  a.appendChild(b);
});
// Pakketknoppen elders op de pagina (Pro per jaar/maand, afmaken) en de jaar/maand-schakelaar bij de prijzen
document.addEventListener("click", e => {
  const a = e.target.closest("[data-wm-pakket]"); if (a) { const p = a.dataset.wmPakket; kiesPakket(uitNaam(p)); if (/maand/i.test(p)) st.per = "maand"; else if (/jaar/i.test(p)) st.per = "jaar"; slim(); setTimeout(teken, 0); }
  const t = e.target.closest(".ptog [data-per]"); if (t) zetPer(t.dataset.per);
});
const f = $("wm-form"); if (f) f.addEventListener("reset", () => setTimeout(teken, 0));
window.WMWagen = {
  data, tekst, pakketNaam,
  // Bestelpagina in nieuw tabblad: keuzes uit het vorige tabblad overnemen
  zet: w => { if (!w) return; if (PAKKETTEN.includes(w.pakket)) st.pakket = w.pakket; if (w.per === "jaar" || w.per === "maand") st.per = w.per; if (Array.isArray(w.addons)) { st.add = new Set(w.addons.filter(k => ADDONS.includes(k))); } teken(); },
  // Na een geslaagde aanvraag: zodra CHECKOUT gezet is, door naar de betaalpagina (de Worker maakt de Mollie-betaling aan)
  naVersturen: async klant => {
    if (!CHECKOUT) return false;
    const d = data();
    const r = await fetch(CHECKOUT, {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: JSON.stringify({pakket: d.pakket, per: d.per, addons: d.addons, klant})});
    const j = await r.json(); if (j && /^https:\/\/www\.mollie\.com\//.test(j.url || "")) { location.href = j.url; return true; }
    return false;
  }
};
teken();
})();
