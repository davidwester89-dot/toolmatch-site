// Social-posts-demo: AI schrijft drie posts, de browser zet ze in de huisstijl. Niets wordt opgeslagen.
(function () {
  const f = document.getElementById("soc"); if (!f) return;
  const API = "https://tool.aitoolmatch.nl/";
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const VB = {
    bakker: ["Bakkerij De Korenschoof", "Bakkerij", "Vanaf zaterdag weer kerststol met amandelspijs, ook in een halve maat. Bestellen kan in de winkel of telefonisch.", "Vriendelijk", "#b4441f"],
    schilder: ["Schildersbedrijf Visser", "Schilder", "We hebben nog plek in januari en februari voor binnenschilderwerk. Wij werken met reukarme verf, dus je kunt gewoon thuis blijven.", "Zakelijk", "#2b6cb0"],
    salon: ["Studio Lina", "Kapper / salon", "Nieuwe collega Sanne begint op 1 januari en is gespecialiseerd in krullen. Online boeken kan nu al.", "Enthousiast", "#c2185b"],
    garage: ["Autobedrijf Peters", "Garage", "Winterbanden wisselen zonder wachttijd: maak een afspraak, dan staan je banden klaar. Opslag van je zomerbanden kan bij ons.", "Zakelijk", "#222222"]
  };
  const ta = f.onderwerp, uit = document.getElementById("soc-uit"), knop = f.querySelector("button[type=submit]"), hint = document.getElementById("soc-hint");
  const kleur = () => (f.querySelector("[name=kleur]:checked") || {}).value || "#2b6cb0";
  f.querySelectorAll("[data-vb]").forEach(b => b.addEventListener("click", () => {
    const v = VB[b.dataset.vb]; f.naam.value = v[0]; f.branche.value = v[1]; ta.value = v[2]; f.toon.value = v[3];
    const r = f.querySelector(`[name=kleur][value="${v[4]}"]`); if (r) r.checked = true;
  }));
  const blokken = t => {
    const out = {}, re = /(?:\[|^)(Facebook|Instagram|Google)\b[^\]\n:]*(?:\]|:)/gim;
    const delen = t.split(re);
    for (let i = 1; i < delen.length; i += 2) { const k = delen[i].toLowerCase(); if (!out[k]) out[k] = (delen[i + 1] || "").trim(); }
    return out;
  };
  const kaart = (naam, kl, soort, tekst) => {
    const ini = esc(naam.trim()[0] || "B").toUpperCase(), body = esc(tekst.trim()).replace(/(#[\wÀ-ÿ]+)/g, '<span class="tag">$1</span>');
    const kop = soort === "instagram" ? `<div class="igbeeld" style="background:${kl}"><span>${esc((ta.value.split(/[.!?]/)[0] || "").slice(0, 70))}</span><i>${esc(naam)}</i></div>` : "";
    const label = { facebook: "Facebook", instagram: "Instagram", google: "Google Bedrijfsprofiel" }[soort];
    return `<div class="post ${soort}"><div class="ph"><i style="background:${kl}">${ini}</i><div><b>${esc(naam)}</b><span>${label} · zojuist</span></div></div>${kop}<p>${body.replace(/\n/g, "<br>")}</p></div>`;
  };
  f.addEventListener("submit", async e => {
    e.preventDefault();
    const naam = f.naam.value.trim() || "Jouw bedrijf", ond = ta.value.trim();
    if (ond.length < 15 || ond.split(/\s+/).length < 3) { hint.hidden = false; hint.textContent = "Beschrijf kort waar de post over gaat, of kies een voorbeeld hierboven."; ta.focus(); return; }
    hint.hidden = true; knop.disabled = true; knop.textContent = "Bezig…"; uit.hidden = false; uit.querySelector(".posts").innerHTML = "<p class='laden'>De AI schrijft je posts…</p>";
    let msg = "";
    try {
      const r = await fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ modus: "social", invoer: `Bedrijf: ${naam} (${f.branche.value}). Onderwerp: ${ond} Toon: ${f.toon.value}.`, website: f.website.value }) });
      const d = await r.json().catch(() => ({}));
      if (r.ok && d.ok) {
        const b = blokken(d.tekst), kl = kleur();
        const html = ["facebook", "instagram", "google"].filter(k => b[k] && b[k].trim()).map(k => kaart(naam, kl, k, b[k])).join("");
        uit.querySelector(".posts").innerHTML = html || `<div class="post"><p>${esc(d.tekst).replace(/\n/g, "<br>")}</p></div>`;
        if (window.gtag) gtag("event", "social_demo", { branche: f.branche.value });
      } else if (r.status === 422) msg = "Deze demo schrijft alleen posts voor bedrijven. Probeer een onderwerp uit je eigen zaak.";
      else if (r.status === 429) msg = "Je hebt de demo een paar keer gebruikt. Wil je meer zien? Vraag dan een gratis demo op maat aan.";
      else msg = "De tool is even druk. Probeer het over een paar minuten opnieuw.";
    } catch (err) { msg = "Geen verbinding. Probeer het opnieuw."; }
    if (msg) uit.querySelector(".posts").innerHTML = `<p class="laden">${msg}</p>`;
    knop.disabled = false; knop.textContent = "Maak mijn posts"; uit.scrollIntoView({ behavior: "smooth", block: "nearest" });
  });
  ["copy", "cut", "contextmenu", "selectstart"].forEach(ev => uit.addEventListener(ev, e => { if (e.target.closest(".post")) e.preventDefault(); }));
})();
