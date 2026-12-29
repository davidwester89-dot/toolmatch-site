// Eén prijskaart (Dave 25-12-2026): Website met AI-assistent en telefoonassistent als extra's.
// De telefoonassistent werkt samen met de AI-assistent, dus die gaat automatisch mee aan en uit.
// Per maand of per jaar kies je op de kaart zelf (Dave 29-12-2026). De knop en het formulier nemen die keuze over.
document.querySelectorAll(".ep").forEach(kaart => {
  const EN = document.documentElement.lang === "en", T = (nl, en) => EN ? en : nl;
  const [ai, tel] = kaart.querySelectorAll(".ep-x input"), plus = kaart.querySelectorAll(".ep-x>strong"), [pm, pj] = kaart.querySelectorAll(".ep-per input");
  const prijs = kaart.querySelector(".ep-prijs"), som = kaart.querySelector(".ep-som"), somkop = som.previousElementSibling, opzeg = kaart.querySelector(".ep-op"), knop = kaart.querySelector(".btn");
  const maandkeuze = JSON.parse(knop.dataset.keuzes), jaarkeuze = JSON.parse(knop.dataset.jaar), cur = kaart.dataset.cur;
  const geld = n => cur + n.toLocaleString(EN ? "en-US" : "nl-NL");
  const nr = () => tel.checked ? 2 : ai.checked ? 1 : 0;
  // per jaar is het tien keer het maandbedrag; de eerste keer is dat voor 15 maanden
  const bedrag = () => [49, 79, 149][nr()] * (pj.checked ? 10 : 1);
  if (!kaart.id) kaart.id = "prijskaart";

  // het bedrag telt door naar de nieuwe prijs
  let nu = 49, loopt = 0;
  const rustig = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const zet = n => { som.textContent = geld(n); };
  const toon = naar => {
    const van = nu, start = performance.now(), beurt = ++loopt;
    if (rustig || van === naar) { nu = naar; zet(naar); return; }
    const stap = t => {
      if (beurt !== loopt) return;
      const p = Math.min(1, Math.max(0, (t - start) / 420));
      nu = Math.round(van + (naar - van) * (1 - Math.pow(1 - p, 3))); zet(nu);
      if (p < 1) requestAnimationFrame(stap);
    };
    requestAnimationFrame(stap);
  };
  const teken = () => {
    const jaar = pj.checked, k = (jaar ? jaarkeuze : maandkeuze)[nr()];
    prijs.firstChild.nodeValue = geld(jaar ? 490 : 49);
    prijs.querySelector("span").textContent = jaar ? T("per jaar excl. btw", "per year excl. VAT") : T("per maand excl. btw", "per month excl. VAT");
    opzeg.textContent = jaar ? T("Eerste keer 15 maanden, daarna per jaar", "First term 15 months, then yearly") : T("Maandelijks opzegbaar", "Cancel any month");
    somkop.textContent = jaar ? T("Totaal voor 15 maanden", "Total for 15 months") : T("Totaal per maand", "Total per month");
    plus.forEach((p, i) => { p.textContent = "+ " + geld([30, 70][i] * (jaar ? 10 : 1)); });
    knop.textContent = jaar ? T("Kies deze website per jaar", "Choose the yearly plan") : T("Kies deze website", "Choose this website");
    toon(bedrag());
    if (k.href) knop.href = k.href;
    if (k.pakket) knop.dataset.pakket = k.pakket;
    // op /website-maken/ staan nog twee losse bestelknoppen: die bestellen wat hier gekozen is
    if (k.wm) document.querySelectorAll("[data-wm-pakket]").forEach(a => { if (!a.closest(".s27,.s27-balk")) a.dataset.wmPakket = k.wm; });
  };
  // Staat het formulier op dezelfde pagina, dan neemt het de keuze meteen over en zegt het bovenaan wat je koos
  const form = document.getElementById("form"), veld = form && maandkeuze[0].pakket && form.elements.pakket, regel = document.createElement("p");
  regel.className = "ep-keus"; regel.hidden = true;
  if (veld && veld.type === "hidden") form.prepend(regel);
  const neem = () => {
    if (!veld) return;
    const web = form.querySelector("input[name=soort][value=web]");
    if (web && !web.checked) { web.checked = true; web.dispatchEvent(new Event("change", {bubbles: true})); }
    veld.value = knop.dataset.pakket;
    const naam = [T("Website", "Website"), T("Website met AI-assistent", "Website with AI assistant"), T("Website met AI-assistent en telefoonassistent", "Website with AI assistant and phone assistant")][nr()];
    const b = document.createElement("b"), a = document.createElement("a"), wat = document.createElement("span");
    b.textContent = naam; a.href = "#" + kaart.id; a.textContent = T("Wijzig", "Change");
    wat.append(b, pj.checked ? T(`${geld(bedrag())} per jaar excl. btw, de eerste keer voor 15 maanden`, `${geld(bedrag())} per year excl. VAT, first term 15 months`) : T(`${geld(bedrag())} per maand excl. btw`, `${geld(bedrag())} per month excl. VAT`));
    regel.replaceChildren(wat, a); regel.hidden = false;
  };
  knop.addEventListener("click", neem);
  if (veld) {
    const weg = () => { regel.hidden = true; };
    form.addEventListener("change", e => { if (e.target.name === "soort") weg(); });
    form.addEventListener("reset", weg);
    document.addEventListener("click", e => { const a = e.target.closest("[data-pakket],[data-branche]"); if (a && a !== knop) weg(); });
  }

  const meet = l => { if (window.ktKlik) ktKlik(l, location.hostname + location.pathname, "prijzen"); };
  ai.addEventListener("change", () => { if (!ai.checked) tel.checked = false; teken(); neem(); });
  tel.addEventListener("change", () => { if (tel.checked) ai.checked = true; teken(); neem(); });
  [pm, pj].forEach(x => x.addEventListener("change", () => { teken(); neem(); meet("kaart-per-" + x.value); }));

  // Keuze uit het adres (?per=jaar, ?start=1 van het startaanbod, ?pakket=ai) en links op de pagina zelf
  const q = new URLSearchParams(location.search);
  if (q.get("per") === "jaar" || q.has("start")) pj.checked = true;
  if (/^ai(tel)?$/.test(q.get("pakket") || "")) { ai.checked = true; tel.checked = q.get("pakket") === "aitel"; }
  document.querySelectorAll("a[data-per]").forEach(a => a.addEventListener("click", () => { (a.dataset.per === "jaar" ? pj : pm).checked = true; teken(); neem(); }));
  teken(); if (pj.checked) neem();
  addEventListener("DOMContentLoaded", teken); // knoppen die maker.js er nog bij zet
  addEventListener("pageshow", teken); // browsers zetten vinkjes terug na "vorige pagina"
});
