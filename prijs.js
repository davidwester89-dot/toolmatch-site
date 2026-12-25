// Eén prijskaart (Dave 25-12-2026): Website met AI-assistent en telefoonassistent als extra's.
// De telefoonassistent werkt samen met de AI-assistent, dus die gaat automatisch mee aan en uit.
document.querySelectorAll(".ep").forEach(kaart => {
  const [ai, tel] = kaart.querySelectorAll(".ep-x input"), som = kaart.querySelector(".ep-som"), knop = kaart.querySelector(".btn");
  const keuzes = JSON.parse(knop.dataset.keuzes), cur = kaart.dataset.cur;
  const teken = () => {
    const i = tel.checked ? 2 : ai.checked ? 1 : 0;
    som.textContent = cur + [49, 79, 149][i];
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
