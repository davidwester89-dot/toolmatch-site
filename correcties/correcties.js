// Correctierondes doorgeven: één gebundelde lijst per ronde, met bestanden erbij. De teller staat bij de mail-worker (per opdracht, sleutel uit de opleveringsmail).
(() => {
  const $ = id => document.getElementById(id);
  const sleutel = (new URLSearchParams(location.search).get("o") || "").trim();
  const API = "https://post.aitoolmatch.nl/correctie/";
  const SOORT = /\.(jpe?g|png|webp|gif|heic|pdf|docx?|xlsx?|txt)$/i, MAX = 5 * 1024 * 1024, STUK = 300000, AANTAL = 5;
  const datum = d => new Date(d + "T12:00:00").toLocaleDateString("nl-NL", {day: "numeric", month: "long"});
  const geen = () => { $("cr-geen").hidden = false; $("cr-blok").hidden = true; };
  if (!/^[0-9a-f]{32}$/.test(sleutel)) return geen();
  let stand = null, bestanden = [];
  const teken = () => {
    const n = stand.inbegrepen, g = stand.gebruikt, over = Math.max(0, n - g);
    $("cr-titel").textContent = (stand.bedrijf || "Je opdracht") + (stand.ordernr ? " · bestelling " + stand.ordernr : "");
    $("cr-sub").textContent = over > 0 ? `${Math.min(g, n)} van ${n} correctierondes gebruikt, nog ${over} over.` : `De ${n} correctierondes uit je pakket zijn gebruikt.`;
    $("cr-balk").innerHTML = Array.from({length: n}, (_, i) => `<i${i < g ? ' class="vol"' : ""}></i>`).join("");
    $("cr-eerder").innerHTML = stand.rondes.map(r => `<li>Ronde ${r.ronde} ontvangen op ${datum(r.datum)}${r.status === "meerwerk" ? " (meerwerk)" : ""}</li>`).join("");
    $("cr-knop").textContent = over > 0 ? `Verstuur correctieronde ${g + 1} van ${n}` : "Vraag een offerte aan";
    $("cr-noot").textContent = over > 0 ? (over === 1 ? "Dit is je laatste correctieronde binnen je pakket. Zet er dus alles in." : "Na het versturen telt dit als één correctieronde.") : "Je kunt je wijzigingen gewoon insturen. Je krijgt dan eerst een offerte met een vast bedrag; we beginnen pas na je akkoord.";
  };
  const meld = (t, soort) => { $("cr-msg").textContent = t; $("cr-msg").className = "cr-msg" + (soort ? " " + soort : ""); };
  fetch(API + sleutel, {credentials: "omit"}).then(r => r.json()).then(j => { if (!j.ok) return geen(); stand = j; $("cr-blok").hidden = false; teken(); }).catch(geen);

  // Bestanden: lijst tonen, grote foto's verkleinen, daarna in stukken naar de worker
  const hex = n => [...crypto.getRandomValues(new Uint8Array(n))].map(x => x.toString(16).padStart(2, "0")).join("");
  const maat = b => b < 1048576 ? Math.max(1, Math.round(b / 1024)) + " kB" : (b / 1048576).toFixed(1).replace(".", ",") + " MB";
  const tekenLijst = () => {
    const ul = $("cr-lijst"); ul.textContent = "";
    bestanden.forEach(b => {
      const li = document.createElement("li"), n = document.createElement("b"), m = document.createElement("span"), x = document.createElement("button");
      n.textContent = b.naam; m.textContent = maat(b.blob.size); x.type = "button"; x.textContent = "×"; x.setAttribute("aria-label", "Verwijder " + b.naam);
      x.addEventListener("click", () => { bestanden = bestanden.filter(y => y !== b); tekenLijst(); });
      li.append(n, m, x); ul.append(li);
    });
  };
  const klein = async f => {
    if (f.type !== "image/jpeg" || f.size < 1500000 || !window.createImageBitmap) return {blob: f, naam: f.name};
    try {
      const bmp = await createImageBitmap(f), s = Math.min(1, 2400 / Math.max(bmp.width, bmp.height)), c = document.createElement("canvas");
      c.width = Math.round(bmp.width * s); c.height = Math.round(bmp.height * s); c.getContext("2d").drawImage(bmp, 0, 0, c.width, c.height);
      const blob = await new Promise(r => c.toBlob(r, "image/jpeg", .85));
      if (blob && blob.size < f.size) return {blob, naam: f.name};
    } catch (e) {}
    return {blob: f, naam: f.name};
  };
  $("cr-file").addEventListener("change", async e => {
    const nieuw = [...e.target.files]; e.target.value = ""; const fout = [];
    for (const f of nieuw) {
      if (bestanden.length >= AANTAL) { fout.push(`Je kunt maximaal ${AANTAL} bestanden meesturen.`); break; }
      if (!SOORT.test(f.name)) { fout.push(`${f.name}: dit soort bestand kan niet mee. Stuur een foto, pdf, Word- of Excel-bestand.`); continue; }
      const k = await klein(f);
      if (k.blob.size > MAX) { fout.push(`${f.name} is groter dan 5 MB.`); continue; }
      if (!k.blob.size) continue;
      bestanden.push({id: hex(8), naam: k.naam, blob: k.blob, klaar: false});
    }
    tekenLijst(); meld(fout.join(" "), fout.length ? "fout" : "");
  });
  const upload = async (b, i, n) => {
    if (b.klaar) return;
    const buf = new Uint8Array(await b.blob.arrayBuffer()), delen = Math.ceil(buf.length / STUK);
    for (let d = 0; d < delen; d++) {
      meld(`Bestand ${i + 1} van ${n} uploaden… ${Math.round(d / delen * 100)}%`);
      const stuk = buf.subarray(d * STUK, (d + 1) * STUK); let s = "";
      for (let k = 0; k < stuk.length; k += 0x8000) s += String.fromCharCode.apply(null, stuk.subarray(k, k + 0x8000));
      const r = await fetch(API + sleutel + "/bestand", {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: JSON.stringify({upload: b.id, naam: b.naam, grootte: buf.length, deel: d, delen, data: btoa(s)})});
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) { const err = new Error("bestand"); err.naam = b.naam; throw err; }
    }
    b.klaar = true;
  };

  $("cr-form").addEventListener("submit", async e => {
    e.preventDefault();
    const tekst = $("cr-tekst").value.trim(), knop = $("cr-knop");
    if (tekst.length < 10) { meld("Schrijf je wijzigingen in de lijst hierboven.", "fout"); $("cr-tekst").focus(); return; }
    knop.disabled = true; $("cr-file").disabled = true;
    try {
      for (let i = 0; i < bestanden.length; i++) await upload(bestanden[i], i, bestanden.length);
      meld("Versturen…");
      const r = await fetch(API + sleutel, {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: JSON.stringify({tekst, bestanden: bestanden.map(b => b.id), website: $("cr-web").value})});
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) throw new Error(j.fout || String(r.status));
      stand = j; teken(); $("cr-tekst").value = ""; bestanden = []; tekenLijst();
      const erbij = j.bestanden ? ` met ${j.bestanden} ${j.bestanden === 1 ? "bestand" : "bestanden"}` : "";
      meld(j.status === "meerwerk" ? `Ontvangen${erbij}. Je krijgt binnen één werkdag een offerte. We beginnen pas na je akkoord.` : `Ontvangen als correctieronde ${j.ronde} van ${j.inbegrepen}${erbij}. Je krijgt een bevestiging per mail.`, "ok");
      if (window.ktKlik) ktKlik("correctieronde-" + (j.status === "meerwerk" ? "meerwerk" : j.ronde), "aitoolmatch.nl/correcties", "verstuurd");
    } catch (err) {
      meld(err.message === "bestand" ? `Het uploaden van ${err.naam} lukte niet. Probeer het nog eens, of haal het bestand weg en mail het naar info@toolmatch.nl.`
        : err.message === "net" ? "Je lijst van zojuist is al binnen. Nog iets vergeten? Wacht twee minuten, dan kun je het insturen als volgende ronde." : err.message === "lang" ? "Je lijst is te lang. Kort hem in tot 6000 tekens of mail de rest." : "Versturen lukte niet. Probeer het zo nog eens of mail je lijst naar info@toolmatch.nl.", "fout");
    } finally { knop.disabled = false; $("cr-file").disabled = false; }
  });
})();
