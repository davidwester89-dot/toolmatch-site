// Meegestuurde bestanden bij een correctieronde bekijken (link uit de interne mail). De worker geeft de bestanden in stukken terug.
(() => {
  const $ = id => document.getElementById(id);
  const sleutel = (new URLSearchParams(location.search).get("b") || "").trim();
  const API = "https://post.aitoolmatch.nl/correctie/bestanden/";
  const geen = () => { $("cb-geen").hidden = false; $("cb-sub").hidden = true; };
  if (!/^[0-9a-f]{32}$/.test(sleutel)) return geen();
  const maat = b => b < 1048576 ? Math.max(1, Math.round(b / 1024)) + " kB" : (b / 1048576).toFixed(1).replace(".", ",") + " MB";
  const cache = {};
  const haal = async b => {
    if (cache[b.upload]) return cache[b.upload];
    const delen = [];
    for (let d = 0; d < b.delen; d++) {
      $("cb-msg").textContent = `${b.naam} ophalen… ${Math.round(d / b.delen * 100)}%`;
      const j = await fetch(API + sleutel + "/" + b.upload + "/" + d, {credentials: "omit"}).then(r => r.json());
      if (!j.ok) throw new Error("deel");
      const s = atob(j.data), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); delen.push(u);
    }
    $("cb-msg").textContent = "";
    return cache[b.upload] = URL.createObjectURL(new Blob(delen, {type: b.type || "application/octet-stream"}));
  };
  const mis = b => { $("cb-msg").textContent = `${b.naam} ophalen lukte niet. Probeer het nog eens.`; $("cb-msg").className = "cr-msg fout"; };
  fetch(API + sleutel, {credentials: "omit"}).then(r => r.json()).then(j => {
    if (!j.ok || !j.bestanden || !j.bestanden.length) return geen();
    $("cb-kop").textContent = `Bestanden bij correctieronde ${j.ronde}`;
    $("cb-sub").textContent = (j.bedrijf || "Klant") + (j.ordernr ? " · bestelling " + j.ordernr : "") + ` · ${j.bestanden.length} ${j.bestanden.length === 1 ? "bestand" : "bestanden"}`;
    for (const b of j.bestanden) {
      const li = document.createElement("li"), rij = document.createElement("div"), n = document.createElement("b"), m = document.createElement("span"), dl = document.createElement("button");
      rij.className = "cb-rij"; n.textContent = b.naam; m.textContent = maat(b.grootte); dl.type = "button"; dl.className = "btn"; dl.textContent = "Download";
      dl.addEventListener("click", async () => { dl.disabled = true; try { const a = document.createElement("a"); a.href = await haal(b); a.download = b.naam; document.body.append(a); a.click(); a.remove(); } catch (e) { mis(b); } dl.disabled = false; });
      rij.append(n, m);
      if (/^image\/(jpeg|png|webp|gif)$/.test(b.type)) {
        const kijk = document.createElement("button"); kijk.type = "button"; kijk.className = "btn"; kijk.textContent = "Bekijk";
        kijk.addEventListener("click", async () => { kijk.disabled = true; try { const img = document.createElement("img"); img.alt = b.naam; img.src = await haal(b); li.append(img); kijk.remove(); } catch (e) { mis(b); kijk.disabled = false; } });
        rij.append(kijk);
      }
      rij.append(dl); li.append(rij); $("cb-lijst").append(li);
    }
  }).catch(geen);
})();
