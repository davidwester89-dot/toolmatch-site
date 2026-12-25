// Intake voor koppelingen op maat: de klant geeft door met welke pakketten de website moet samenwerken. Nooit wachtwoorden of sleutels.
(() => {
  const $ = id => document.getElementById(id);
  const sleutel = (new URLSearchParams(location.search).get("o") || "").trim();
  const API = "https://post.aitoolmatch.nl/koppeling/";
  const geen = () => { $("kp-geen").hidden = false; $("kp-blok").hidden = true; };
  if (!/^[0-9a-f]{32}$/.test(sleutel)) return geen();
  let keuzes = {};
  const el = (tag, attrs, ...kids) => { const e = document.createElement(tag); for (const [k, v] of Object.entries(attrs || {})) { if (k === "text") e.textContent = v; else if (v === true) e.setAttribute(k, ""); else if (v !== false && v != null) e.setAttribute(k, v); } e.append(...kids); return e; };
  const meld = (t, soort) => { $("kp-msg").textContent = t; $("kp-msg").className = "cr-msg" + (soort ? " " + soort : ""); };
  const datum = d => new Date(d + "T12:00:00").toLocaleDateString("nl-NL", {day: "numeric", month: "long"});
  const stand = j => {
    $("kp-titel").textContent = (j.bedrijf || "Je bestelling") + (j.ordernr ? " · bestelling " + j.ordernr : "");
    $("kp-sub").textContent = j.ingevuld ? `Ingevuld op ${datum(j.ingevuld)}. Je kunt het hieronder nog aanpassen.` : "Nog niet ingevuld.";
    $("kp-knop").textContent = j.ingevuld ? "Verstuur de aangepaste gegevens" : "Verstuur";
  };
  const bouw = data => {
    const doel = $("kp-keuzes"); doel.textContent = "";
    for (const [k, v] of Object.entries(keuzes)) {
      const eerder = data && data[k], inLijst = eerder && v.pakketten.includes(eerder.pakket);
      const sel = el("select", {id: "kp-" + k, "aria-label": v.naam + ": welk pakket"}, el("option", {value: "", text: "Geen koppeling"}), ...v.pakketten.map(p => el("option", {value: p, text: p})), el("option", {value: "anders", text: "Anders, namelijk"}));
      const anders = el("input", {type: "text", id: "kp-" + k + "-anders", maxlength: "60", placeholder: "Naam van het pakket", "aria-label": v.naam + ": naam van het pakket", hidden: true});
      const wat = el("div", {class: "kp-wat", id: "kp-" + k + "-wat", hidden: true}, el("p", {text: "Wat moet de koppeling doen?"}), ...v.wat.map(w => el("label", {}, el("input", {type: "checkbox", value: w, checked: !!(eerder && (eerder.wat || []).includes(w))}), el("span", {text: w}))));
      const toon = () => { anders.hidden = sel.value !== "anders"; wat.hidden = !sel.value; };
      if (eerder) { sel.value = inLijst ? eerder.pakket : "anders"; if (!inLijst) anders.value = eerder.pakket || ""; }
      sel.addEventListener("change", () => { toon(); if (sel.value === "anders") anders.focus(); }); toon();
      doel.append(el("fieldset", {class: "kp-kaart"}, el("legend", {text: v.naam}), sel, anders, wat));
    }
    $("kp-anders").value = (data && data.anders) || ""; $("kp-opm").value = (data && data.opmerking) || "";
    $("kp-bnaam").value = (data && data.beheerder && data.beheerder.naam) || ""; $("kp-bmail").value = (data && data.beheerder && data.beheerder.email) || "";
  };
  fetch(API + sleutel, {credentials: "omit"}).then(r => r.json()).then(j => { if (!j.ok) return geen(); keuzes = j.keuzes || {}; $("kp-blok").hidden = false; stand(j); bouw(j.data); }).catch(geen);
  $("kp-form").addEventListener("submit", async e => {
    e.preventDefault();
    const d = {anders: $("kp-anders").value.trim(), opmerking: $("kp-opm").value.trim(), beheerder: {naam: $("kp-bnaam").value.trim(), email: $("kp-bmail").value.trim()}, website: $("kp-web").value};
    let aantal = 0;
    for (const k of Object.keys(keuzes)) {
      const sel = $("kp-" + k), a = $("kp-" + k + "-anders"); if (!sel.value) continue;
      if (sel.value === "anders" && a.value.trim().length < 2) { meld("Vul de naam van het pakket in.", "fout"); a.focus(); return; }
      d[k] = {pakket: sel.value === "anders" ? "" : sel.value, anders: sel.value === "anders" ? a.value.trim() : "", wat: [...$("kp-" + k + "-wat").querySelectorAll("input:checked")].map(x => x.value)}; aantal++;
    }
    if (!aantal && d.anders.length < 5) { meld("Kies minstens één pakket of beschrijf wat je wilt koppelen.", "fout"); return; }
    if (d.beheerder.email && !/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(d.beheerder.email)) { meld("Het e-mailadres van de beheerder klopt niet.", "fout"); $("kp-bmail").focus(); return; }
    const knop = $("kp-knop"); knop.disabled = true; meld("Versturen…");
    try {
      const r = await fetch(API + sleutel, {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: JSON.stringify(d)});
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) throw new Error(j.fout || String(r.status));
      if (j.ingevuld) stand({bedrijf: $("kp-titel").textContent.split(" · ")[0], ordernr: ($("kp-titel").textContent.split(" · bestelling ")[1] || ""), ingevuld: j.ingevuld});
      meld("Ontvangen. Je krijgt binnen één werkdag een voorstel met een vaste prijs.", "ok");
      if (window.ktKlik) ktKlik("koppelingen-intake", "aitoolmatch.nl/koppelingen", "verstuurd");
    } catch (err) {
      meld(err.message === "geheim" ? "Het lijkt erop dat er een wachtwoord of sleutel in je tekst staat. Haal die weg en verstuur opnieuw. De toegang regelen we later veilig samen."
        : err.message === "net" ? "Je gegevens van zojuist zijn al binnen. Wil je nog iets aanpassen, probeer het dan over een minuut."
        : err.message === "email" ? "Het e-mailadres van de beheerder klopt niet." : "Versturen lukte niet. Probeer het zo nog eens of mail ons op info@toolmatch.nl.", "fout");
    } finally { knop.disabled = false; }
  });
})();
