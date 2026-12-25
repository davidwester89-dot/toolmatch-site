// EN client portal demo (generated from portal.js by scripts/js_en.py): alles draait in de browser met voorbeelddata. Niets wordt verstuurd of opgeslagen.
(function () {
  const P = document.getElementById("portaal"); if (!P) return;
  const $ = s => P.querySelector(s), esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const nu = () => new Date().toLocaleString("en-US", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
  const fases = [
    { n: "Kick-off", s: "klaar", d: "Dec 2", items: ["Goals and wishes", "Schedule agreed"] },
    { n: "Design", s: "nu", items: ["Homepage design", "Colors and fonts", "Mobile view"] },
    { n: "Build", s: "", items: ["Building pages", "Connecting the form", "Adding copy"] },
    { n: "Testing", s: "", items: ["Testing on mobile and desktop", "Your final check"] },
    { n: "Handover", s: "", items: ["Going live", "Handover and walkthrough"] }
  ];
  const bestanden = { Design: ["homepage-design-v2.pdf", "color-palette.png"], Copy: ["homepage-copy.docx"], Handover: [] };
  const tickets = [{ id: 102, t: "Can the logo be a bit bigger?", soort: "Request", prio: "Normal", st: "Resolved", log: [["You", "Can the logo in the header be a bit bigger?"], ["Team", "Updated in design v2."]] },
    { id: 103, t: "Phone number is wrong", soort: "Bug", prio: "High", st: "In progress", log: [["You", "The footer shows an old number."], ["Team", "Seen, we will fix it today."]] }];
  let volgId = 104;

  // Huisstijl (white-label)
  const zetStijl = () => {
    const naam = $("#wl-naam").value.trim() || "Your business", kl = P.querySelector("[name=wl-kleur]:checked").value;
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
    $("#t-voortgang").innerHTML = `<ol class="fases">${fases.map(f => `<li class="${f.s}"><b>${f.n}</b><span>${f.s === "klaar" ? "Approved " + esc(f.d) : f.s === "nu" ? "In progress" : "Planned"}</span></li>`).join("")}</ol>` +
      (i < 0 ? `<div class="pkaart"><h4>Project delivered 🎉</h4><p>All phases are approved. The handover folder is under Files.</p></div>` :
      `<div class="pkaart"><h4>Phase ${i + 1}: ${fases[i].n}</h4><ul>${fases[i].items.map(x => `<li>${x}</li>`).join("")}</ul>
       <label for="p-fb">Your feedback on this phase</label><textarea id="p-fb" placeholder="E.g. the header could be a bit calmer"></textarea>
       <div class="prij"><button type="button" class="pbtn ghost" id="p-fbknop">Send feedback</button><button type="button" class="pbtn" id="p-ok">Approve phase</button></div><p class="pmsg" id="p-msg" role="status"></p>
       ${fases[i].fb ? `<div class="plog">${fases[i].fb.map(x => `<p><b>${x[0]}</b> ${esc(x[1])}</p>`).join("")}</div>` : ""}</div>`);
    if (i < 0) return;
    $("#p-fbknop").addEventListener("click", () => { const v = $("#p-fb").value.trim(); if (!v) { $("#p-msg").textContent = "Type your feedback first."; return; } (fases[i].fb = fases[i].fb || []).push(["You · " + nu(), v]); tekenFases(); setTimeout(() => { fases[i].fb.push(["Team · " + nu(), "Thanks, we will make the change and prepare a new version."]); if (fases.findIndex(f => f.s === "nu") === i) tekenFases(); }, 2500); });
    $("#p-ok").addEventListener("click", () => { fases[i].s = "klaar"; fases[i].d = nu(); if (fases[i + 1]) fases[i + 1].s = "nu"; if (fases[i].n === "Testing") bestanden.Handover.push("handover-package.zip"); tekenFases(); tekenBestanden(); });
  };

  // Bestanden
  const tekenBestanden = () => {
    $("#t-bestanden").innerHTML = Object.entries(bestanden).map(([m, l]) => `<div class="pmap"><h4>📁 ${m}</h4>${l.length ? `<ul>${l.map(x => `<li>📄 ${esc(x)}</li>`).join("")}</ul>` : `<p>Empty</p>`}</div>`).join("") +
      `<label class="pupload">＋ Add file<input type="file" id="p-file" hidden></label>`;
    $("#p-file").addEventListener("change", e => { const f = e.target.files[0]; if (f) { bestanden.Copy.push(f.name.slice(0, 60)); tekenBestanden(); } });
  };

  // Tickets
  const kolommen = ["New", "In progress", "Resolved"];
  const tekenTickets = () => {
    $("#t-tickets").innerHTML = `<form class="pform" id="p-tform"><div class="prij"><select id="p-soort" aria-label="Type"><option>Question</option><option>Bug</option><option>Request</option></select><select id="p-prio" aria-label="Priority"><option>Normal</option><option>High</option><option>Low</option></select></div>
      <input id="p-onderwerp" placeholder="Subject" maxlength="80" aria-label="Subject"><textarea id="p-tekst" placeholder="What is going on?" maxlength="500" aria-label="Description"></textarea><button class="pbtn" type="submit">Create ticket</button></form>
      <div class="pbord">${kolommen.map(k => `<div class="pkol"><h4>${k}</h4>${tickets.filter(t => t.st === k).map(t => `<details class="pticket"><summary><span class="ps ${t.soort.toLowerCase()}">${t.soort}</span> #${t.id} ${esc(t.t)}${t.prio === "High" ? ' <span class="ph">high</span>' : ""}</summary>${t.log.map(x => `<p><b>${esc(x[0])}</b> ${esc(x[1])}</p>`).join("")}</details>`).join("") || "<p class='pleeg'>No tickets</p>"}</div>`).join("")}</div>`;
    $("#p-tform").addEventListener("submit", e => {
      e.preventDefault(); const o = $("#p-onderwerp").value.trim(); if (!o) { $("#p-onderwerp").focus(); return; }
      const t = { id: volgId++, t: o, soort: $("#p-soort").value, prio: $("#p-prio").value, st: "New", log: [["You · " + nu(), $("#p-tekst").value.trim() || o]] };
      tickets.unshift(t); tekenTickets();
      setTimeout(() => { t.st = "In progress"; t.log.push(["Team · " + nu(), "Received, we are on it. You will hear from us as soon as it is done."]); tekenTickets(); }, 3000);
    });
  };
  zetStijl(); tekenFases(); tekenBestanden(); tekenTickets();
})();
