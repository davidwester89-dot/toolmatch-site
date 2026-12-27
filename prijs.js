// Eén prijskaart (Dave 25-12-2026): Website met AI-assistent en telefoonassistent als extra's.
// De telefoonassistent werkt samen met de AI-assistent, dus die gaat automatisch mee aan en uit.
document.querySelectorAll(".ep").forEach(kaart => {
  const [ai, tel] = kaart.querySelectorAll(".ep-x input"), som = kaart.querySelector(".ep-som"), jaar = kaart.querySelector(".ep-jaar"), knop = kaart.querySelector(".btn");
  const keuzes = JSON.parse(knop.dataset.keuzes), cur = kaart.dataset.cur;
  // het bedrag telt door naar de nieuwe prijs
  let nu = 49, loopt = 0;
  const rustig = matchMedia("(prefers-reduced-motion: reduce)").matches;
  // per jaar is het tien keer het maandbedrag (met 3 maanden gratis de eerste keer 15 maanden)
  const zet = n => { som.textContent = cur + n; if (jaar) jaar.textContent = cur + (n * 10).toLocaleString(cur === "$" ? "en-US" : "nl-NL"); };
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
    const i = tel.checked ? 2 : ai.checked ? 1 : 0;
    toon([49, 79, 149][i]);
    const k = keuzes[i];
    if (k.href) knop.href = k.href;
    if (k.pakket) knop.dataset.pakket = k.pakket;
    if (k.wm) knop.dataset.wmPakket = k.wm;
  };
  ai.addEventListener("change", () => { if (!ai.checked) tel.checked = false; teken(); });
  tel.addEventListener("change", () => { if (tel.checked) ai.checked = true; teken(); });
  teken();
  addEventListener("pageshow", teken); // browsers zetten vinkjes terug na "vorige pagina"
});
