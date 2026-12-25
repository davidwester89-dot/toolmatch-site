// Afmelden voor nieuws over ToolMatch. De link in de mail bevat alleen de sleutel van de bestelling, geen e-mailadres.
(() => {
  const o = new URLSearchParams(location.search).get("o") || "", $ = id => document.getElementById(id), W = "https://post.aitoolmatch.nl/afmelden/";
  const fout = () => { $("af-tekst").hidden = true; $("af-doe").hidden = true; $("af-fout").hidden = false; };
  const klaar = () => { $("af-kop").textContent = "Je bent afgemeld"; $("af-tekst").textContent = "Je krijgt geen nieuws en aanbiedingen meer van ons. Mails over je bestelling, je facturen en je website blijf je wel krijgen."; $("af-doe").hidden = true; };
  if (!/^[0-9a-f]{32}$/.test(o)) { fout(); return; }
  fetch(W + o, {credentials: "omit", cache: "no-store"}).then(r => r.json()).then(j => { if (!j.ok) fout(); else if (j.af) klaar(); }).catch(() => {});
  $("af-knop").addEventListener("click", async () => {
    const k = $("af-knop"); k.disabled = true; k.textContent = "Bezig…";
    try { const r = await fetch(W + o, {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: "{}"}), j = await r.json(); if (j.ok) klaar(); else fout(); }
    catch (e) { k.disabled = false; k.textContent = "Meld me af"; $("af-tekst").textContent = "Afmelden lukte nu niet. Probeer het zo nog eens, of mail ons op info@toolmatch.nl."; }
  });
})();
