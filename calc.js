// Prijscalculator + online akkoord (demo). Rekent in de browser; de offertetekst komt van de AI-demo-worker. Niets wordt opgeslagen.
(function () {
  const f = document.getElementById("calc"); if (!f) return;
  const API = "https://tool.aitoolmatch.nl/";
  const eur = n => "€ " + n.toLocaleString("nl-NL", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const B = {
    schoonmaak: { naam: "Schoonmaakbedrijf", velden: [
        { id: "m2", l: "Oppervlakte kantoor (m²)", v: 250, min: 20, max: 5000 },
        { id: "keer", l: "Keer per week", v: 2, min: 1, max: 5 },
        { id: "sanitair", l: "Aantal toiletten", v: 2, min: 0, max: 30 },
        { id: "ramen", l: "Ramen meenemen (1x per maand)", type: "check", v: true }],
      tarief: [{ id: "uur", l: "Uurtarief", v: 34 }, { id: "norm", l: "m² per uur", v: 180 }, { id: "ramenp", l: "Ramen per keer", v: 85 }],
      reken: (x, t) => {
        const uurPerKeer = x.m2 / t.norm + x.sanitair * 0.15, uren = Math.round(uurPerKeer * x.keer * 4.33 * 10) / 10;
        const r = [[`Schoonmaak ${x.m2} m², ${x.keer}x per week (${uren.toLocaleString("nl-NL")} uur per maand x ${eur(t.uur)})`, uren * t.uur]];
        if (x.ramen) r.push(["Glasbewassing, 1x per maand", t.ramenp]);
        return { regels: r, per: "per maand" };
      } },
    schilder: { naam: "Schildersbedrijf", velden: [
        { id: "wand", l: "Muren en plafonds (m²)", v: 60, min: 0, max: 2000 },
        { id: "kozijn", l: "Aantal kozijnen buiten", v: 6, min: 0, max: 100 },
        { id: "lagen", l: "Aantal lagen", v: 2, min: 1, max: 3 },
        { id: "rot", l: "Houtrot herstellen", type: "check", v: false }],
      tarief: [{ id: "m2p", l: "Prijs per m² per laag", v: 9.5 }, { id: "kozp", l: "Prijs per kozijn", v: 145 }, { id: "rotp", l: "Houtrot (vast)", v: 220 }],
      reken: (x, t) => {
        const r = [];
        if (x.wand) r.push([`Muren en plafonds ${x.wand} m², ${x.lagen} lagen (${x.wand * x.lagen} m² x ${eur(t.m2p)})`, x.wand * x.lagen * t.m2p]);
        if (x.kozijn) r.push([`Buitenschilderwerk ${x.kozijn} kozijnen (x ${eur(t.kozp)})`, x.kozijn * t.kozp]);
        if (x.rot) r.push(["Houtrot herstellen", t.rotp]);
        return { regels: r, per: "" };
      } },
    hovenier: { naam: "Hovenier", velden: [
        { id: "bestrating", l: "Nieuwe bestrating (m²)", v: 40, min: 0, max: 1000 },
        { id: "gazon", l: "Nieuw gazon (m²)", v: 30, min: 0, max: 2000 },
        { id: "schutting", l: "Schutting (meter)", v: 10, min: 0, max: 200 },
        { id: "afvoer", l: "Oude tuin afvoeren", type: "check", v: true }],
      tarief: [{ id: "bp", l: "Bestrating per m²", v: 65 }, { id: "gp", l: "Graszoden per m²", v: 14 }, { id: "sp", l: "Schutting per meter", v: 95 }, { id: "ap", l: "Afvoer (vast)", v: 350 }],
      reken: (x, t) => {
        const r = [];
        if (x.bestrating) r.push([`Bestrating leggen ${x.bestrating} m² (x ${eur(t.bp)})`, x.bestrating * t.bp]);
        if (x.gazon) r.push([`Gazon aanleggen ${x.gazon} m² (x ${eur(t.gp)})`, x.gazon * t.gp]);
        if (x.schutting) r.push([`Schutting plaatsen ${x.schutting} meter (x ${eur(t.sp)})`, x.schutting * t.sp]);
        if (x.afvoer) r.push(["Oude tuin afvoeren", t.ap]);
        return { regels: r, per: "" };
      } }
  };
  let br = "schoonmaak", laatst = null;
  const vEl = document.getElementById("calc-velden"), tEl = document.getElementById("calc-tarief"), uit = document.getElementById("calc-uit");
  const bouw = () => {
    const b = B[br];
    vEl.innerHTML = b.velden.map(x => x.type === "check"
      ? `<label class="cchk"><input type="checkbox" id="c-${x.id}" ${x.v ? "checked" : ""}> ${x.l}</label>`
      : `<div class="f"><label for="c-${x.id}">${x.l}</label><input type="number" inputmode="numeric" id="c-${x.id}" value="${x.v}" min="${x.min}" max="${x.max}"></div>`).join("");
    tEl.innerHTML = b.tarief.map(x => `<div class="f"><label for="t-${x.id}">${x.l} (€)</label><input type="number" inputmode="decimal" step="0.5" id="t-${x.id}" value="${x.v}" min="0"></div>`).join("");
    reken();
  };
  const lees = () => {
    const b = B[br], x = {}, t = {};
    b.velden.forEach(v => { const el = document.getElementById("c-" + v.id); x[v.id] = v.type === "check" ? el.checked : Math.min(v.max, Math.max(v.min, parseFloat(el.value) || 0)); });
    b.tarief.forEach(v => { t[v.id] = Math.max(0, parseFloat(document.getElementById("t-" + v.id).value) || 0); });
    return { x, t };
  };
  const reken = () => {
    const { x, t } = lees(), r = B[br].reken(x, t);
    const sub = r.regels.reduce((s, a) => s + a[1], 0), btw = sub * 0.21;
    laatst = { ...r, sub, btw, tot: sub + btw };
    uit.innerHTML = `<table class="ctab"><tbody>${r.regels.map(a => `<tr><td>${a[0]}</td><td>${eur(a[1])}</td></tr>`).join("")}
      <tr class="sub"><td>Subtotaal excl. btw</td><td>${eur(sub)}</td></tr><tr><td>Btw 21%</td><td>${eur(btw)}</td></tr>
      <tr class="tot"><td>Totaal incl. btw ${r.per}</td><td>${eur(sub + btw)}</td></tr></tbody></table>`;
  };
  f.querySelectorAll("[data-br]").forEach(b => b.addEventListener("click", () => {
    br = b.dataset.br; f.querySelectorAll("[data-br]").forEach(y => y.setAttribute("aria-pressed", y === b ? "true" : "false"));
    document.getElementById("offerte").hidden = true; bouw();
  }));
  f.addEventListener("input", reken);

  // Offerte maken: AI schrijft de tekst rond de berekende posten
  const off = document.getElementById("offerte"), offTekst = document.getElementById("off-tekst"), knop = document.getElementById("calc-offerte");
  const sjabloon = () => `Beste klant,\n\nHartelijk dank voor je aanvraag. Hieronder vind je onze offerte.\n\n${laatst.regels.map(a => "- " + a[0] + ": " + eur(a[1])).join("\n")}\n\nTotaal excl. btw: ${eur(laatst.sub)}\nTotaal incl. btw: ${eur(laatst.tot)} ${laatst.per}\n\nDeze offerte is 30 dagen geldig. Planning in overleg.\n\nMet vriendelijke groet,\n${B[br].naam} [naam]`;
  knop.addEventListener("click", async () => {
    if (!laatst || !laatst.regels.length) return;
    knop.disabled = true; knop.textContent = "Offerte wordt gemaakt…";
    let tekst = "";
    try {
      const invoer = `${B[br].naam}, offerte voor een klant. Posten: ${laatst.regels.map(a => a[0] + " = " + eur(a[1])).join("; ")}. Totaal ${eur(laatst.sub)} excl. btw, ${eur(laatst.tot)} incl. btw ${laatst.per}. Geldig 30 dagen.`;
      const r = await fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ modus: "offerte", invoer, website: "" }) });
      const d = await r.json().catch(() => ({})); if (r.ok && d.ok) tekst = d.tekst;
    } catch (e) {}
    offTekst.textContent = tekst || sjabloon();
    document.getElementById("off-nr").textContent = "Offerte " + new Date().getFullYear() + "-" + String(100 + Math.floor(Math.random() * 800));
    off.hidden = false; resetAkkoord(); off.scrollIntoView({ behavior: "smooth", block: "start" });
    knop.disabled = false; knop.textContent = "Maak de offerte";
    if (window.gtag) gtag("event", "calc_offerte", { branche: br });
  });

  // Online akkoord met handtekening (demo: niets wordt verstuurd of bewaard)
  const cv = document.getElementById("sig"), ctx = cv.getContext("2d"), ak = document.getElementById("akkoord"), akMsg = document.getElementById("ak-msg"), bewijs = document.getElementById("bewijs");
  let teken = false, getekend = false;
  const schaal = () => { const r = cv.getBoundingClientRect(), d = window.devicePixelRatio || 1; cv.width = r.width * d; cv.height = r.height * d; ctx.scale(d, d); ctx.lineWidth = 2.2; ctx.lineCap = "round"; ctx.strokeStyle = "#111"; };
  const pos = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  cv.addEventListener("pointerdown", e => { teken = true; cv.setPointerCapture(e.pointerId); const [x, y] = pos(e); ctx.beginPath(); ctx.moveTo(x, y); });
  cv.addEventListener("pointermove", e => { if (!teken) return; const [x, y] = pos(e); ctx.lineTo(x, y); ctx.stroke(); getekend = true; });
  ["pointerup", "pointercancel"].forEach(ev => cv.addEventListener(ev, () => { teken = false; }));
  const resetAkkoord = () => { schaal(); ctx.clearRect(0, 0, cv.width, cv.height); getekend = false; bewijs.hidden = true; ak.hidden = false; akMsg.textContent = ""; };
  document.getElementById("sig-wis").addEventListener("click", () => { ctx.clearRect(0, 0, cv.width, cv.height); getekend = false; });
  ak.addEventListener("submit", async e => {
    e.preventDefault();
    const naam = ak.naam.value.trim();
    if (!naam || !ak.ok.checked || !getekend) { akMsg.textContent = "Vul je naam in, zet je handtekening en vink het akkoord aan."; return; }
    const tijd = new Date(), data = offTekst.textContent + "|" + naam + "|" + tijd.toISOString();
    const h = [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(data)))].slice(0, 6).map(b => b.toString(16).padStart(2, "0")).join("").toUpperCase();
    document.getElementById("bw-naam").textContent = naam;
    document.getElementById("bw-tijd").textContent = tijd.toLocaleString("nl-NL", { dateStyle: "long", timeStyle: "short" });
    document.getElementById("bw-code").textContent = h.match(/.{4}/g).join("-");
    document.getElementById("bw-sig").src = cv.toDataURL("image/png");
    ak.hidden = true; bewijs.hidden = false; bewijs.scrollIntoView({ behavior: "smooth", block: "nearest" });
    if (window.gtag) gtag("event", "calc_akkoord", { branche: br });
  });
  ["copy", "cut", "contextmenu", "selectstart"].forEach(ev => offTekst.addEventListener(ev, e => e.preventDefault()));
  bouw();
})();
