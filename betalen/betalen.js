// Stuurt door naar de betaalpagina van Mollie. De betaling zelf maakt Worker atm-betaal aan, met het bedrag van de factuur.
(() => {
  const o = new URLSearchParams(location.search).get("o") || "", $ = id => document.getElementById(id);
  if (!/^[0-9a-f]{32}$/.test(o)) { $("bt-tekst").hidden = true; $("bt-fout").hidden = false; return; }
  const doel = "https://betalen.aitoolmatch.nl/betaal/" + o;
  $("bt-link").href = doel;
  setTimeout(() => { $("bt-hand").hidden = false; }, 2500);
  location.replace(doel);
})();
