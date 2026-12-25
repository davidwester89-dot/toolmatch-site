// EN social posts demo (generated from social.js by scripts/js_en.py): AI schrijft drie posts, de browser zet ze in de huisstijl. Niets wordt opgeslagen.
(function () {
  const f = document.getElementById("soc"); if (!f) return;
  const API = "https://tool.aitoolmatch.nl/";
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const VB = {
    bakker: ["Northside Bakery", "Bakery", "From Saturday our Christmas stollen with almond paste is back, also in a half size. Order in the shop or by phone.", "Friendly", "#b4441f"],
    schilder: ["Fisher Painting", "Painter", "We still have room in January and February for interior painting. We use low-odor paint, so you can stay at home while we work.", "Professional", "#2b6cb0"],
    salon: ["Studio Lina", "Hair / beauty salon", "Our new stylist Sarah starts on January 1 and specializes in curly hair. You can already book online.", "Enthusiastic", "#c2185b"],
    garage: ["Peters Auto Service", "Garage", "Winter tire change without waiting: book an appointment and your tires will be ready. We can store your summer tires too.", "Professional", "#222222"]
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
    const label = { facebook: "Facebook", instagram: "Instagram", google: "Google Business Profile" }[soort];
    return `<div class="post ${soort}"><div class="ph"><i style="background:${kl}">${ini}</i><div><b>${esc(naam)}</b><span>${label} · just now</span></div></div>${kop}<p>${body.replace(/\n/g, "<br>")}</p></div>`;
  };
  f.addEventListener("submit", async e => {
    e.preventDefault();
    const naam = f.naam.value.trim() || "Your business", ond = ta.value.trim();
    if (ond.length < 15 || ond.split(/\s+/).length < 3) { hint.hidden = false; hint.textContent = "Briefly describe what the post is about, or pick an example above."; ta.focus(); return; }
    hint.hidden = true; knop.disabled = true; knop.textContent = "Working…"; uit.hidden = false; uit.querySelector(".posts").innerHTML = "<p class='laden'>The AI is writing your posts…</p>";
    let msg = "";
    try {
      const r = await fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ modus: "social", invoer: `Business: ${naam} (${f.branche.value}). Topic: ${ond} Tone: ${f.toon.value}.`, website: f.website.value, taal: "en" }) });
      const d = await r.json().catch(() => ({}));
      if (r.ok && d.ok) {
        const b = blokken(d.tekst), kl = kleur();
        const html = ["facebook", "instagram", "google"].filter(k => b[k] && b[k].trim()).map(k => kaart(naam, kl, k, b[k])).join("");
        uit.querySelector(".posts").innerHTML = html || `<div class="post"><p>${esc(d.tekst).replace(/\n/g, "<br>")}</p></div>`;
        if (window.gtag) gtag("event", "social_demo", { branche: f.branche.value });
      } else if (r.status === 422) msg = "This demo only writes posts for businesses. Try a topic from your own business.";
      else if (r.status === 429) msg = "You have used the demo a few times. Want to see more? Request a free custom demo.";
      else msg = "The tool is busy right now. Please try again in a few minutes.";
    } catch (err) { msg = "No connection. Please try again."; }
    if (msg) uit.querySelector(".posts").innerHTML = `<p class="laden">${msg}</p>`;
    knop.disabled = false; knop.textContent = "Create my posts"; uit.scrollIntoView({ behavior: "smooth", block: "nearest" });
  });
  ["copy", "cut", "contextmenu", "selectstart"].forEach(ev => uit.addEventListener(ev, e => { if (e.target.closest(".post")) e.preventDefault(); }));
})();
