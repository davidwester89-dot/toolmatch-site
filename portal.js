// Klantportaal-demo: alles draait in de browser met voorbeelddata. Niets wordt verstuurd of opgeslagen.
(function () {
  const P = document.getElementById("portaal"); if (!P) return;
  const $ = s => P.querySelector(s), esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const nu = () => new Date().toLocaleString("nl-NL", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
  const fases = [
    { n: "Kennismaking", s: "klaar", d: "2 dec", items: ["Wensen en doelen", "Planning afgesproken"] },
    { n: "Ontwerp", s: "nu", items: ["Homepage-ontwerp", "Kleuren en lettertype", "Mobiele weergave"] },
    { n: "Bouw", s: "", items: ["Pagina's bouwen", "Formulier koppelen", "Teksten plaatsen"] },
    { n: "Testen", s: "", items: ["Testen op mobiel en desktop", "Jouw laatste check"] },
    { n: "Oplevering", s: "", items: ["Live zetten", "Overdracht en uitleg"] }
  ];
  const bestanden = { Ontwerp: ["homepage-ontwerp-v2.pdf", "kleurenpalet.png"], Teksten: ["teksten-homepage.docx"], Overdracht: [] };
  const tickets = [{ id: 102, t: "Kan het logo iets groter?", soort: "Wens", prio: "Normaal", st: "Opgelost", log: [["Jij", "Kan het logo in de kop iets groter?"], ["Team", "Is aangepast in ontwerp v2."]] },
    { id: 103, t: "Telefoonnummer klopt niet", soort: "Bug", prio: "Hoog", st: "In behandeling", log: [["Jij", "In de footer staat een oud nummer."], ["Team", "Gezien, we passen het vandaag aan."]] }];
  let volgId = 104;

  // Huisstijl (white-label)
  const zetStijl = () => {
    const naam = $("#wl-naam").value.trim() || "Jouw bedrijf", kl = P.querySelector("[name=wl-kleur]:checked").value;
    P.style.setProperty("--pk", kl); $("#p-naam").textContent = naam; $("#p-logo").textContent = naam.trim()[0].toUpperCase();
  };
  $("#wl-naam").addEventListener("input", zetStijl); P.querySelectorAll("[name=wl-kleur]").forEach(r => r.addEventListener("change", zetStijl));

  // Tabs
  P.querySelectorAll("[data-tab]").forEach(b => b.addEventListener("click", () => {
    P.querySelectorAll("[data-tab]").forEach(x => x.setAttribute("aria-selected", x === b ? "true" : "false"));
    P.querySelectorAll(".ptab").forEach(x => { x.hidden = x.id !== "t-" + b.dataset.tab; });
  }));

  // Voortgang
  const tekenFases = () => {
    const i = fases.findIndex(f => f.s === "nu");
    $("#t-voortgang").innerHTML = `<ol class="fases">${fases.map(f => `<li class="${f.s}"><b>${f.n}</b><span>${f.s === "klaar" ? "Goedgekeurd " + esc(f.d) : f.s === "nu" ? "Nu bezig" : "Gepland"}</span></li>`).join("")}</ol>` +
      (i < 0 ? `<div class="pkaart"><h4>Project opgeleverd 🎉</h4><p>Alle fases zijn goedgekeurd. De overdrachtsmap staat bij Bestanden.</p></div>` :
      `<div class="pkaart"><h4>Fase ${i + 1}: ${fases[i].n}</h4><ul>${fases[i].items.map(x => `<li>${x}</li>`).join("")}</ul>
       <label for="p-fb">Je feedback op deze fase</label><textarea id="p-fb" placeholder="Bijv. de kop mag iets rustiger"></textarea>
       <div class="prij"><button type="button" class="pbtn ghost" id="p-fbknop">Feedback sturen</button><button type="button" class="pbtn" id="p-ok">Fase goedkeuren</button></div><p class="pmsg" id="p-msg" role="status"></p>
       ${fases[i].fb ? `<div class="plog">${fases[i].fb.map(x => `<p><b>${x[0]}</b> ${esc(x[1])}</p>`).join("")}</div>` : ""}</div>`);
    if (i < 0) return;
    $("#p-fbknop").addEventListener("click", () => { const v = $("#p-fb").value.trim(); if (!v) { $("#p-msg").textContent = "Typ eerst je feedback."; return; } (fases[i].fb = fases[i].fb || []).push(["Jij · " + nu(), v]); tekenFases(); setTimeout(() => { fases[i].fb.push(["Team · " + nu(), "Dank je, we passen het aan en zetten een nieuwe versie klaar."]); if (fases.findIndex(f => f.s === "nu") === i) tekenFases(); }, 2500); });
    $("#p-ok").addEventListener("click", () => { fases[i].s = "klaar"; fases[i].d = nu(); if (fases[i + 1]) fases[i + 1].s = "nu"; if (fases[i].n === "Testen") bestanden.Overdracht.push("overdrachtspakket.zip"); tekenFases(); tekenBestanden(); });
  };

  // Bestanden
  const tekenBestanden = () => {
    $("#t-bestanden").innerHTML = Object.entries(bestanden).map(([m, l]) => `<div class="pmap"><h4>📁 ${m}</h4>${l.length ? `<ul>${l.map(x => `<li>📄 ${esc(x)}</li>`).join("")}</ul>` : `<p>Nog leeg</p>`}</div>`).join("") +
      `<label class="pupload">＋ Bestand toevoegen<input type="file" id="p-file" hidden></label>`;
    $("#p-file").addEventListener("change", e => { const f = e.target.files[0]; if (f) { bestanden.Teksten.push(f.name.slice(0, 60)); tekenBestanden(); } });
  };

  // Tickets
  const kolommen = ["Nieuw", "In behandeling", "Opgelost"];
  const tekenTickets = () => {
    $("#t-tickets").innerHTML = `<form class="pform" id="p-tform"><div class="prij"><select id="p-soort" aria-label="Soort"><option>Vraag</option><option>Bug</option><option>Wens</option></select><select id="p-prio" aria-label="Prioriteit"><option>Normaal</option><option>Hoog</option><option>Laag</option></select></div>
      <input id="p-onderwerp" placeholder="Onderwerp" maxlength="80" aria-label="Onderwerp"><textarea id="p-tekst" placeholder="Wat is er aan de hand?" maxlength="500" aria-label="Omschrijving"></textarea><button class="pbtn" type="submit">Ticket aanmaken</button></form>
      <div class="pbord">${kolommen.map(k => `<div class="pkol"><h4>${k}</h4>${tickets.filter(t => t.st === k).map(t => `<details class="pticket"><summary><span class="ps ${t.soort.toLowerCase()}">${t.soort}</span> #${t.id} ${esc(t.t)}${t.prio === "Hoog" ? ' <span class="ph">hoog</span>' : ""}</summary>${t.log.map(x => `<p><b>${esc(x[0])}</b> ${esc(x[1])}</p>`).join("")}</details>`).join("") || "<p class='pleeg'>Geen tickets</p>"}</div>`).join("")}</div>`;
    $("#p-tform").addEventListener("submit", e => {
      e.preventDefault(); const o = $("#p-onderwerp").value.trim(); if (!o) { $("#p-onderwerp").focus(); return; }
      const t = { id: volgId++, t: o, soort: $("#p-soort").value, prio: $("#p-prio").value, st: "Nieuw", log: [["Jij · " + nu(), $("#p-tekst").value.trim() || o]] };
      tickets.unshift(t); tekenTickets();
      setTimeout(() => { t.st = "In behandeling"; t.log.push(["Team · " + nu(), "Ontvangen, we pakken dit op. Je krijgt bericht zodra het klaar is."]); tekenTickets(); }, 3000);
    });
  };
  zetStijl(); tekenFases(); tekenBestanden(); tekenTickets();
})();
