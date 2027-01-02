// Websitemaker: winkelwagen. Pakket + add-ons + betaalwijze, met totaal. Gaat mee in de bestelling (maker.js leest WMWagen).
// Later: zet CHECKOUT op het Mollie-endpoint van de Worker; die rekent de prijs zelf opnieuw uit op basis van de codes (nooit het bedrag uit de browser vertrouwen).
(() => {
const $ = id => document.getElementById(id);
const doos = $("wm-wagen"); if (!doos) return;
const CHECKOUT = null; // bijv. "https://meten.aitoolmatch.nl/checkout" zodra Mollie actief is
// Prijzen excl. btw. Per jaar in één keer is voordeliger dan per maand.
const PRIJS = {
  afmaken: {naam: "Laat ons het afmaken", jaar: 490, maand: 49},
  // Website + AI-pakketten (Dave 17-12): Website Compleet met AI erin, voordeliger dan los
  ai: {naam: "Website + AI", jaar: 790, maand: 79},
  aitel: {naam: "Website + AI + telefoon", jaar: 1490, maand: 149},
  koppeling: {naam: "Koppelingen", opMaat: true, uitleg: "Met je agenda, boekhouding of CRM. Je hoort de prijs vooraf."}
};
// Website Zelf en de losse extra's daarbij zijn sinds 28-12-2026 weg (Dave: "botst met de €49 per maand"). AI en telefoon zitten in de pakketten.
const ADDONS = ["koppeling"];
const PAKKETTEN = ["afmaken", "ai", "aitel"];
// Pakket uit een bestelnaam ("Website afmaken + AI per maand")
const uitNaam = s => /\+ AI \+ telefoon/i.test(s) ? "aitel" : /\+ AI/i.test(s) ? "ai" : "afmaken";
// Namen op het scherm. De bestelregel (naam) blijft gelijk: mailsync herkent die tekst.
const TOON = {"Laat ons het afmaken": "Website Compleet"};
const st = {pakket: "afmaken", per: "maand", add: new Set()};
// Aanbod (Dave 27-12-2026, voorwaarden art. 15.9): per maand betaalt de klant vanaf de bestelling en kan hij elke maand opzeggen.
// Per jaar krijgt hij bij een websitepakket 3 maanden gratis: het jaarbedrag geldt de eerste keer voor 15 maanden (mailsync rekent die periode ook zo).
const VRIJ = 3;
const vrij = () => st.per === "jaar";
// Wie vóór 28-12-2026 onze mail kreeg, houdt het oude aanbod: 3 maanden gratis, ook per maand. Die links hebben &oud=1.
// De bestelnaam krijgt dan "Start2027 " ervoor: mailsync maakt geen factuur en wij regelen het zoals in de mail stond.
const uq = new URLSearchParams(location.search), OUD = uq.get("oud") === "1" && /^[a-z0-9-]{2,80}$/.test(uq.get("voorbeeld") || "");
const sa = () => OUD && st.per === "maand";
const eur = n => "€" + (Math.round(n * 100) / 100).toLocaleString("nl-NL", {minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2});
const kt = (n, d) => { if (window.ktKlik) ktKlik(n, "aitoolmatch.nl/website-maken/winkelwagen", d || ""); };

const css = document.createElement("style");
css.textContent = `.wagen{background:var(--panel,#fff);border:1px solid var(--line2,#dde3ea);border-radius:18px;padding:22px 22px 18px;margin:18px 0 20px}
.wagen h3{font-size:19px;margin:0 0 12px}.wagen .wk{display:grid;gap:10px;margin-bottom:14px}
.wagen .wk label,.wagen .wa label{display:flex;gap:10px;align-items:flex-start;border:1px solid var(--line2,#dde3ea);border-radius:12px;padding:11px 13px;cursor:pointer;font-size:14.5px;line-height:1.4}
.wagen .wk label:has(input:checked),.wagen .wa label:has(input:checked){border-color:var(--green,#16a34a);box-shadow:0 0 0 1px var(--green,#16a34a)}
.wagen input{width:auto!important;min-height:0;height:auto;flex:0 0 auto;margin:3px 0 0;padding:0;accent-color:var(--green,#16a34a)}.wagen label>span:not(.pr){flex:1 1 auto;text-align:left}.wagen label b{display:block}.wagen small{display:block;color:var(--mut,#4a5568);font-size:13px}.wagen .pr{margin-left:auto;font-weight:700;white-space:nowrap}
.wagen .wper{display:inline-flex;border:1px solid var(--line2,#dde3ea);border-radius:99px;padding:3px;margin:2px 0 14px}.wagen .wper button{border:0;background:none;border-radius:99px;padding:6px 14px;font:inherit;font-size:13.5px;cursor:pointer;color:inherit}
.wagen .wper button.on{background:var(--green,#16a34a);color:var(--g-ink,#000);font-weight:600}.wagen .wa{display:grid;gap:8px;grid-template-columns:minmax(0,1fr)}.wagen .wa label>span:not(.pr){min-width:0}.wagen .wa .pr{flex:none}.wagen h4{font-size:14px;margin:4px 0 8px;color:var(--mut,#4a5568);font-weight:600}
.wagen .wtot{border-top:1px solid var(--line,#eef1f5);margin-top:14px;padding-top:12px;display:grid;gap:4px;font-size:14.5px}.wagen .wtot div{display:flex;justify-content:space-between;gap:12px}
.wagen .wtot .g{font-size:17px;font-weight:700}.wagen .wtot .ib{font-size:15.5px;font-weight:700;border-top:1px solid #eceef1;padding-top:10px;margin-top:6px}.wagen .wtot .lt{color:var(--mut,#4a5568);font-size:13px}.wagen .wtot .s{color:var(--green,#16a34a);font-weight:600;font-size:13.5px;flex-wrap:wrap;align-items:center}.wagen .wnaar{border:1px solid var(--green,#16a34a);background:none;border-radius:99px;padding:4px 12px;font:inherit;font-size:13px;cursor:pointer;color:inherit}.wagen .wn{color:var(--mut,#4a5568);font-size:13px;margin-top:8px}
@media(max-width:640px){.wagen{padding:16px 14px}}`;
document.head.appendChild(css);

doos.innerHTML = `<h3>Je bestelling</h3>
<div class="wk" role="radiogroup" aria-label="Pakket">
 <label><input type="radio" name="wg-pakket" value="afmaken" checked><span><b>Website Compleet</b><small>Wij schrijven de teksten en zetten je foto's erin. Met hosting en onderhoud.</small></span><span class="pr" data-wg-pp="afmaken"></span></label>
 <label><input type="radio" name="wg-pakket" value="ai"><span><b>Website + AI</b><small>Met een AI-assistent die vragen van bezoekers beantwoordt.</small></span><span class="pr" data-wg-pp="ai"></span></label>
 <label><input type="radio" name="wg-pakket" value="aitel"><span><b>Website + AI + telefoon</b><small>Ook met een telefoonassistent, 300 belminuten per maand.</small></span><span class="pr" data-wg-pp="aitel"></span></label>
</div>
<div class="wper" role="radiogroup" aria-label="Betaalwijze"><button type="button" data-wg-per="maand" role="radio">Per maand</button><button type="button" data-wg-per="jaar" role="radio" style="flex-direction:column;line-height:1.25;padding-block:6px">Per jaar <span style="font-size:13px;font-weight:500">3 maanden gratis</span></button></div>
<h4>Erbij als je wilt</h4>
<div class="wa">${ADDONS.map(k => `<label><input type="checkbox" data-wg-add="${k}"><span><b>${PRIJS[k].naam}</b><small>${PRIJS[k].uitleg}</small></span><span class="pr" data-wg-pr="${k}"></span></label>`).join("")}</div>
<div class="wtot" aria-live="polite"></div>
<p class="wn">Prijzen excl. btw. Na het versturen krijg je per mail de bevestiging en de factuur met betaallink. Met je eerste betaling regel je meteen de automatische incasso, daarna hoef je niets meer te doen.</p>`;

const WN = doos.querySelector(".wn").textContent;
const regels = () => {
  const r = [], p = st.per;
  // Eén maandprijs voor afmaken, hosting en onderhoud; maandelijks opzegbaar (Dave 22-12).
  r.push({code: st.pakket + "-" + p, naam: PRIJS[st.pakket].naam, bedrag: PRIJS[st.pakket][p], periode: p});
  ADDONS.forEach(k => { if (!st.add.has(k)) return; r.push(PRIJS[k].opMaat ? {code: k, naam: PRIJS[k].naam, bedrag: 0, periode: "op maat"} : {code: k + "-" + p, naam: PRIJS[k].naam, bedrag: PRIJS[k][p], periode: p}); });
  return r;
};
const data = () => {
  const r = regels(), som = per => r.filter(x => x.periode === per).reduce((a, x) => a + x.bedrag, 0);
  return {pakket: st.pakket, per: st.per, addons: [...st.add], regels: r, eenmalig: som("eenmalig"), terugkerend: som(st.per), valuta: "EUR", btw: "excl"};
};
const pakketNaam = () => (sa() ? "Start2027 " : "") + ({afmaken: "Website afmaken", ai: "Website afmaken + AI", aitel: "Website afmaken + AI + telefoon"}[st.pakket]) + " per " + st.per;
const tekst = () => { const d = data(); return d.regels.map(x => `${x.naam} ${x.periode === "op maat" ? "(op maat)" : x.periode === "inbegrepen" ? "(inbegrepen)" : eur(x.bedrag) + (x.periode === "eenmalig" ? " eenmalig" : " per " + x.periode)}`).join(" + ") + `. Totaal: ${d.eenmalig ? eur(d.eenmalig) + " eenmalig + " : ""}${eur(d.terugkerend)} per ${d.per} excl. btw.${vrij() ? ` ${VRIJ} maanden gratis: eerste periode ${12 + VRIJ} maanden.` : ""}`; };

const teken = () => {
  doos.querySelectorAll("[name=wg-pakket]").forEach(x => { x.checked = x.value === st.pakket; });
  doos.querySelectorAll("[data-wg-per]").forEach(b => { const on = b.dataset.wgPer === st.per; b.classList.toggle("on", on); b.setAttribute("aria-checked", on); });
  doos.querySelectorAll("[data-wg-add]").forEach(x => { x.checked = st.add.has(x.dataset.wgAdd); });
  PAKKETTEN.forEach(k => { doos.querySelector(`[data-wg-pp="${k}"]`).textContent = `${eur(PRIJS[k][st.per])} per ${st.per}`; });
  ADDONS.forEach(k => { doos.querySelector(`[data-wg-pr="${k}"]`).textContent = PRIJS[k].opMaat ? "op maat" : `+ ${eur(PRIJS[k][st.per])} per ${st.per}`; });
  const d = data(), w = $("wm-pakket"); if (w) w.value = pakketNaam();
  const wn = doos.querySelector(".wn"); if (wn) wn.textContent = sa() ? "Prijzen excl. btw. Na het versturen mailen we je binnen 1 werkdag. Je betaalt nu niets: voor jou geldt het aanbod uit onze mail." : WN;
  doos.querySelector(".wtot").innerHTML = d.regels.map(x => `<div><span>${TOON[x.naam] || x.naam}</span><span>${x.periode === "op maat" ? "op maat" : x.periode === "inbegrepen" ? "inbegrepen" : eur(x.bedrag) + (x.periode === "eenmalig" ? " eenmalig" : " / " + x.periode)}</span></div>`).join("")
    + (d.eenmalig ? `<div class="g"><span>Eenmalig</span><span>${eur(d.eenmalig)}</span></div>` : "")
    + `<div class="g"><span>Per ${d.per}</span><span>${eur(d.terugkerend)}</span></div>`
    + (vrij() ? `<div class="s"><span>${VRIJ} maanden gratis: je betaalt ${eur(d.terugkerend)} voor de eerste ${12 + VRIJ} maanden</span></div>` : "")
    + (sa() || vrij() ? "" : `<div class="s"><span>Kies per jaar en krijg ${VRIJ} maanden gratis: ${eur(PRIJS[st.pakket].jaar)} voor de eerste ${12 + VRIJ} maanden.</span><button type="button" class="wnaar" data-wg-jaar="1">Kies per jaar</button></div>`)
    // Vooraf het bedrag dat je echt betaalt (incl. 21% btw) en wat je aangaat: geen verrassingen bij de factuur
    + (sa() ? `<div class="s"><span>De eerste 3 maanden betaal je niets, zoals in onze mail</span></div>` : "")
    + `<div class="ib"><span>Nu te betalen${sa() ? "" : ", incl. 21% btw"}</span><span>${sa() ? "€0" : eur(Math.round((d.eenmalig + d.terugkerend) * 121) / 100)}</span></div>`
    + `<div class="lt"><span>${sa() ? `De eerste 3 maanden na livegang zijn gratis. Ga je daarna door, dan is het ${eur(d.terugkerend)} per maand excl. btw, maandelijks opzegbaar.` : vrij() ? `De eerste keer ${12 + VRIJ} maanden, daarna per jaar verlengd. Opzeggen tot 1 maand voor het einde.` : "Per maand, maandelijks opzegbaar."}${d.regels.some(x => x.periode === "op maat") ? " Koppelingen: prijs op maat, pas na je akkoord." : ""}</span></div>`;
};
// Link vanaf een branchepagina: /website-maken/?pakket=ai, met &per=jaar als daar een jaar gekozen is
{ const u = new URLSearchParams(location.search), q = u.get("pakket"); if (PAKKETTEN.includes(q)) st.pakket = q; if (u.get("per") === "jaar" || (u.has("start") && !PAKKETTEN.includes(q))) st.per = "jaar"; }
const zetPer = p => { if (p !== "jaar" && p !== "maand") return; st.per = p; teken(); };
// Wagen zelf
doos.addEventListener("change", e => {
  const t = e.target;
  if (t.name === "wg-pakket") { st.pakket = t.value; kt("wagen-pakket-" + t.value); }
  if (t.dataset.wgAdd) { t.checked ? st.add.add(t.dataset.wgAdd) : st.add.delete(t.dataset.wgAdd); kt("wagen-" + (t.checked ? "plus-" : "min-") + t.dataset.wgAdd); }
  teken();
});
doos.querySelectorAll("[data-wg-per]").forEach(b => b.addEventListener("click", () => { zetPer(b.dataset.wgPer); kt("wagen-per-" + st.per); }));
doos.addEventListener("click", e => { const j = e.target.closest("[data-wg-jaar]"); if (j) { zetPer("jaar"); kt("wagen-start2027-jaar"); } });
// Pakketknoppen elders op de pagina
document.addEventListener("click", e => {
  const a = e.target.closest("[data-wm-pakket]"); if (a) { const p = a.dataset.wmPakket; st.pakket = uitNaam(p); if (/maand/i.test(p)) st.per = "maand"; else if (/jaar/i.test(p)) st.per = "jaar"; setTimeout(teken, 0); }
});
const f = $("wm-form"); if (f) f.addEventListener("reset", () => setTimeout(teken, 0));
window.WMWagen = {
  data, tekst, pakketNaam,
  // Bestelpagina in nieuw tabblad: keuzes uit het vorige tabblad overnemen
  zet: w => { if (!w) return; if (!PAKKETTEN.includes(w.pakket)) return teken(); st.pakket = w.pakket; if (w.per === "jaar" || w.per === "maand") st.per = w.per; if (Array.isArray(w.addons)) { st.add = new Set(w.addons.filter(k => ADDONS.includes(k))); } teken(); },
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
