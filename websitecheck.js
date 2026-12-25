// Websitecheck (NL + EN): stuurt het adres naar de worker tm-websitecheck en toont de uitslag. Teksten per punt staan hier.
(function () {
  "use strict";
  const EN = document.documentElement.lang === "en", API = "https://check.aitoolmatch.nl/";
  const f = document.getElementById("wc-form"), inp = document.getElementById("wc-url"), knop = document.getElementById("wc-knop"), msg = document.getElementById("wc-msg"), uit = document.getElementById("wc-uit");
  if (!f) return;
  const meet = (l, k) => { try { if (window.ktKlik) window.ktKlik(l, "aitoolmatch.nl/website-check/", k || ""); } catch (e) {} }; // nooit het ingevulde adres meesturen
  const getal = n => Number(n).toLocaleString(EN ? "en-US" : "nl-NL");
  const sec = ms => (ms / 1000).toLocaleString(EN ? "en-US" : "nl-NL", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  const mb = kb => kb >= 1000 ? (kb / 1000).toLocaleString(EN ? "en-US" : "nl-NL", { maximumFractionDigits: 1 }) + " MB" : getal(kb) + " kB";
  const CODE = EN ? { frames: "frames", Flash: "Flash", marquee: "scrolling text", font: "font tags", tabellen: "a layout built from tables", doctype: "an old HTML version" }
    : { frames: "frames", Flash: "Flash", marquee: "lichtkranttekst", font: "font-tags", tabellen: "een opmaak met tabellen", doctype: "een oude HTML-versie" };
  const codes = v => String(v || "").split(",").map(c => CODE[c]).filter(Boolean).join(", ");

  const GROEP = EN ? { telefoon: "On a phone", snelheid: "Speed", veiligheid: "Security", google: "Google", actueel: "Up to date" }
    : { telefoon: "Op de telefoon", snelheid: "Snelheid", veiligheid: "Veiligheid", google: "Google", actueel: "Actueel" };
  // per punt: [titel als het goed is, titel als het beter kan, uitleg + wat te doen]
  const T = EN ? {
    mobiel: ["Fits a phone screen", "Your site doesn't adapt to phones", () => "The setting that fits a page to a phone screen is missing or wrong. Visitors see a shrunken desktop page and have to zoom. This usually calls for a new design, not a quick fix."],
    zoom: ["Visitors can zoom in", "Zooming is blocked", () => "Your site stops people from enlarging text on their phone. Ask your web developer to remove that restriction."],
    bellen: ["Tap to call works", "We found no tap-to-call number", () => "On your homepage we found no phone number visitors can tap. If customers call you, turn the number into a link."],
    reactie: [v => "Server responds in " + sec(v) + " seconds", v => "Server takes " + sec(v) + " seconds to respond", () => "Google calls up to 0.8 seconds good. Slow hosting or a heavy system behind the site is the usual cause. Better hosting or caching helps."],
    beeld: [v => "Images are light (largest " + mb(v) + ")", v => "Your heaviest image is " + mb(v), () => "Large photos make a page slow on mobile data. Resize them and save them as WebP. Below 300 kB is fine for almost any photo."],
    scripts: [v => "Few scripts (" + v + ")", v => "Your homepage loads " + v + " scripts", () => "Every script costs time, especially on older phones. Remove plugins and trackers you no longer use."],
    https: ["Secure connection (https)", "No secure connection", () => "Your homepage does not open over a valid https connection, so browsers can warn visitors. Most hosts provide a free certificate. Ask yours to turn it on."],
    doorstuur: ["http redirects to https", "The insecure address still works", () => "Visitors who use the old http address are not sent to the secure version. Your host can set up that redirect."],
    mixed: ["Everything loads securely", v => v + (v === 1 ? " item loads" : " items load") + " without encryption", () => "Some images or scripts still use an http address. Browsers may block them. Change those links to https."],
    cms: ["No outdated system found", v => "Your site runs on " + v, () => "This is an old version of your website system. Old versions no longer get every security fix. Have it updated, and make a backup first."],
    jquery: [v => "jQuery " + v + " is recent enough", v => "Outdated jQuery " + v, () => "This piece of code is from an old series that no longer gets updates. It often comes with an old theme or plugin."],
    www: ["Works with and without www", v => v + " doesn't open", () => "People who type this version of your address may get an error. Your domain provider can fix this."],
    noindex: ["Google may show your site", "Your homepage tells Google to stay away", () => "There is a noindex setting on your homepage. If you want to be found, have it removed today."],
    titel: ["Clear page title", v => v ? "Page title can be better: “" + v + "”" : "Your homepage has no title", () => "This is the blue line in Google. Name what you do, where you work and your company name, in about 15 to 60 characters."],
    omschrijving: ["Good description for Google", v => v ? "Your description is " + v + " characters" : "No description for Google", () => "Google often shows this text below your title. Write one or two sentences of about 150 characters that make someone click."],
    h1: ["Main heading found", "No main heading (H1)", () => "Give your homepage one main heading that says what you do. It helps visitors and Google."],
    alt: ["Images have a description", v => v + " images have no description", () => "Blind visitors and Google can't see what's in the photo. Add a short alt text."],
    schema: ["Business details readable for Google", "Business details not marked up", () => "With structured data you tell Google your name, address and opening hours in a fixed format. That is a small technical addition."],
    sitemap: ["Sitemap found", "No sitemap found", () => "A sitemap lists your pages for Google. Most website systems can create one automatically."],
    jaar: [v => "Year in the footer is recent (" + v + ")", v => "Your footer says " + v, () => "An old year makes visitors wonder if you're still in business. Change it, and check whether prices and services are still correct."],
    code: ["Built with modern code", v => "Old technology: " + codes(v), () => "Your site uses techniques from years ago. It may still work, but every change gets harder."],
    statistiek: ["", "Your visitor statistics have stopped", () => "Your site still uses the old Google Analytics, which Google shut down. We found no new version. Install Google Analytics 4 or another tool."],
    delen: ["Shows an image when shared", "No image when shared", () => "Share your link on WhatsApp or Facebook and no chosen image appears. Set a share image."]
  } : {
    mobiel: ["Past op een telefoonscherm", "Je site past zich niet aan op de telefoon", () => "De instelling die een pagina passend maakt op een telefoon ontbreekt of klopt niet. Bezoekers zien een verkleinde computerpagina en moeten inzoomen. Meestal heb je dan een nieuw ontwerp nodig."],
    zoom: ["Bezoekers kunnen inzoomen", "Inzoomen staat uit", () => "Op de telefoon kunnen mensen je tekst niet groter maken. Laat je webbouwer die blokkade weghalen."],
    bellen: ["Je nummer is aan te tikken", "Geen nummer gevonden om aan te tikken", () => "Op je homepage vonden we geen telefoonnummer dat meteen belt als je erop tikt. Bellen klanten je vaak, maak er dan een link van."],
    reactie: [v => "Server antwoordt in " + sec(v) + " seconde", v => "Server heeft " + sec(v) + " seconden nodig", () => "Google noemt tot 0,8 seconde goed. Trage hosting of een zwaar systeem achter de site is vaak de oorzaak. Betere hosting of caching helpt."],
    beeld: [v => "Foto’s zijn licht genoeg (grootste " + mb(v) + ")", v => "Je zwaarste foto is " + mb(v), () => "Grote foto’s maken een pagina traag op mobiel internet. Verklein ze en sla ze op als WebP. Onder de 300 kB is voor bijna elke foto genoeg."],
    scripts: [v => "Weinig scripts (" + v + ")", v => "Je homepage laadt " + v + " scripts", () => "Elk script kost tijd, zeker op een oudere telefoon. Haal plugins en meetcodes weg die je niet meer gebruikt."],
    https: ["Beveiligde verbinding (https)", "Geen beveiligde verbinding", () => "Je homepage opent niet via een geldige https-verbinding. Browsers kunnen bezoekers daarvoor waarschuwen. Bij de meeste hostingpartijen is een certificaat gratis. Vraag of ze het aanzetten."],
    doorstuur: ["http stuurt door naar https", "Het onveilige adres werkt nog", () => "Wie het oude http-adres gebruikt, komt niet vanzelf op de beveiligde versie. Je hostingpartij kan die doorverwijzing instellen."],
    mixed: ["Alles laadt beveiligd", v => v + (v === 1 ? " onderdeel laadt" : " onderdelen laden") + " onbeveiligd", () => "Een deel van je foto’s of scripts gebruikt nog een http-adres. Browsers kunnen die blokkeren. Zet de links om naar https."],
    cms: ["Geen verouderd systeem gevonden", v => "Je site draait op " + v, () => "Dat is een oude versie van je websitesysteem. Oude versies krijgen niet meer alle beveiligingsupdates. Laat hem bijwerken en maak eerst een back-up."],
    jquery: [v => "jQuery " + v + " is recent genoeg", v => "Verouderde jQuery " + v, () => "Dit stukje code komt uit een oude reeks die geen updates meer krijgt. Het hoort vaak bij een oud thema of een oude plugin."],
    www: ["Werkt met en zonder www", v => v + " opent niet", () => "Wie je adres op deze manier typt, kan een foutmelding krijgen. Je domeinpartij kan dit oplossen."],
    noindex: ["Google mag je site tonen", "Je homepage houdt Google buiten de deur", () => "Er staat een noindex-instelling op je homepage. Wil je gevonden worden, laat die dan vandaag nog weghalen."],
    titel: ["Duidelijke paginatitel", v => v ? "Paginatitel kan beter: “" + v + "”" : "Je homepage heeft geen titel", () => "Dit is de blauwe regel in Google. Noem wat je doet, waar je werkt en je bedrijfsnaam, in ongeveer 15 tot 60 tekens."],
    omschrijving: ["Goede omschrijving voor Google", v => v ? "Je omschrijving telt " + v + " tekens" : "Geen omschrijving voor Google", () => "Google toont deze tekst vaak onder je titel. Schrijf één of twee zinnen van ongeveer 150 tekens die uitnodigen om te klikken."],
    h1: ["Hoofdkop gevonden", "Geen hoofdkop (H1)", () => "Geef je homepage één hoofdkop die zegt wat je doet. Dat helpt bezoekers en Google."],
    alt: ["Foto’s hebben een omschrijving", v => v + " foto’s zonder omschrijving", () => "Blinde bezoekers en Google weten niet wat er op de foto staat. Zet er een korte alt-tekst bij."],
    schema: ["Bedrijfsgegevens leesbaar voor Google", "Bedrijfsgegevens niet gemarkeerd", () => "Met structured data geef je Google je naam, adres en openingstijden in een vaste vorm. Dat is een kleine technische toevoeging."],
    sitemap: ["Sitemap gevonden", "Geen sitemap gevonden", () => "Een sitemap is een lijst van je pagina’s voor Google. De meeste websitesystemen maken hem automatisch."],
    jaar: [v => "Jaartal onderaan is recent (" + v + ")", v => "Onderaan je site staat " + v, () => "Bij een oud jaartal vragen bezoekers zich af of je nog bestaat. Pas het aan en kijk meteen of je prijzen en diensten nog kloppen."],
    code: ["Gebouwd met moderne code", v => "Oude techniek: " + codes(v), () => "Je site gebruikt technieken van jaren geleden. Hij werkt misschien nog, maar elke wijziging wordt lastiger."],
    statistiek: ["", "Je bezoekcijfers staan stil", () => "Je site gebruikt nog de oude Google Analytics, en die heeft Google uitgezet. Een nieuwe versie vonden we niet. Installeer Google Analytics 4 of een ander meetprogramma."],
    delen: ["Toont een foto bij delen", "Geen foto bij delen", () => "Deel je je link via WhatsApp of Facebook, dan is er geen gekozen foto ingesteld. Stel er een in."]
  };
  const FOUT = EN ? {
    url: "Enter the address of a website, for example mycompany.com.", bereik: "We couldn’t open this website. Is the address right? Then the site may be blocking automatic checks.", traag: "This website took more than 10 seconds to respond, so we stopped. That is a problem in itself: visitors won't wait that long.",
    geblokkeerd: "This website blocks automatic checks, so we can't give a fair result. That says nothing about its quality.", limiet: "You've done a lot of checks in a short time. Try again in an hour.", druk: "It's very busy right now. Try again tomorrow."
  } : {
    url: "Vul het adres van een website in, bijvoorbeeld jouwbedrijf.nl.", bereik: "We konden deze website niet openen. Klopt het adres? Dan houdt de site automatische controles misschien tegen.", traag: "Deze website gaf na 10 seconden nog geen antwoord, dus zijn we gestopt. Dat is op zich al een probleem: zo lang wacht een bezoeker niet.",
    geblokkeerd: "Deze website houdt automatische controles tegen, dus een eerlijke uitslag lukt niet. Over de kwaliteit zegt dat niets.", limiet: "Je hebt veel checks gedaan in korte tijd. Probeer het over een uur opnieuw.", druk: "Het is nu erg druk. Probeer het morgen opnieuw."
  };
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x !== undefined) n.textContent = x; return n; };
  const titel = p => { const t = T[p.id][p.s === "g" ? 0 : 1]; return typeof t === "function" ? t(p.v) : t; };

  function toon(j) {
    const pt = j.punten.filter(p => T[p.id]), beter = pt.filter(p => p.s !== "g").sort((a, b) => (a.s === b.s ? b.w - a.w : a.s === "f" ? -1 : 1)), goed = pt.filter(p => p.s === "g");
    const ernstig = beter.some(p => p.s === "f" && p.w === 5), kl = j.score >= 85 ? "g" : j.score >= 60 ? "l" : "f";
    uit.textContent = "";
    const kop = el("div", "wc-kop"), sc = el("div", "wc-score " + kl); sc.append(el("b", "", String(j.score)), el("span", "", EN ? "out of 100" : "van de 100"));
    const kt = el("div"); const h = el("h2", "", EN ? "Result for " + j.host : "Uitslag voor " + j.host); h.tabIndex = -1;
    kt.append(h, el("p", "", kl === "g" ? (EN ? "Your homepage is in good technical shape." : "Je homepage zit technisch goed in elkaar.") : kl === "l" ? (EN ? "The basics are there, but you're leaving something on the table." : "De basis is er, maar er valt winst te halen.") : (EN ? "Your homepage has problems that visitors or Google will notice." : "Je homepage heeft problemen waar bezoekers of Google last van hebben.")));
    kop.append(sc, kt); uit.append(kop);

    const gr = el("ul", "wc-groepen");
    for (const g in GROEP) { const l = pt.filter(p => p.groep === g); if (!l.length) continue; const n = l.filter(p => p.s === "g").length, li = el("li", l.some(p => p.s === "f") ? "f" : n < l.length ? "l" : "g"); li.append(el("b", "", GROEP[g]), el("span", "", EN ? n + " of " + l.length + " good" : n + " van " + l.length + " goed")); gr.append(li); }
    uit.append(gr);
    if (j.leeg) uit.append(el("p", "", EN ? "Your page is only built once it's in the browser. We skipped the checks that need the text." : "Je pagina wordt pas in de browser opgebouwd. De punten waarvoor we de tekst nodig hebben, sloegen we over."));

    if (beter.length) {
      uit.append(el("h3", "", EN ? "Fix this first" : "Pak dit eerst aan"));
      const maak = l => { const ul = el("ul", "wc-lijst"); l.forEach(p => { const li = el("li", p.s); li.append(el("b", "", titel(p)), el("p", "", T[p.id][2]())); ul.append(li); }); return ul; };
      uit.append(maak(beter.slice(0, 5)));
      if (beter.length > 5) { const d = el("details", "wc-meer"); d.append(el("summary", "", EN ? "Show " + (beter.length - 5) + " more" : "Nog " + (beter.length - 5) + " verbeterpunten"), maak(beter.slice(5))); uit.append(d); }
    }
    if (goed.length) { const d = el("details", "wc-meer"), ul = el("ul", "wc-goed"); goed.forEach(p => ul.append(el("li", "", titel(p)))); d.append(el("summary", "", EN ? goed.length + " things are already good" : goed.length + " punten zijn al goed"), ul); uit.append(d); }

    const c = el("div", "wc-cta"), nieuw = kl !== "g";
    c.append(el("h3", "", nieuw ? (EN ? "Rather have it all fixed at once?" : "Zie hoe je nieuwe homepage eruit kan zien") : (EN ? "No new website needed" : "Een nieuwe website heb je niet nodig")));
    c.append(el("p", "", nieuw ? (EN ? "We'll build you a new website that gets these points right. $49 a month, first 3 months free, cancel any month." : "We halen je logo, teksten en foto’s van je huidige site en zetten ze meteen in een nieuw ontwerp. Gratis, zonder account.")
      : (EN ? "Fix the points above and you're set. Want us to look after your site? Tell us what you need." : "Werk de punten hierboven bij en je bent klaar. Wil je dat wij het bijhouden? Vertel wat je nodig hebt.")));
    const kn = el("div", "pcta"), a = el("a", "btn", nieuw ? (EN ? "Request my new website" : "Laat mijn nieuwe homepage zien") : (EN ? "Ask a question" : "Stel een vraag"));
    a.href = nieuw && !EN ? "/website-maken/" : EN ? "#request" : "#aanvragen";
    a.addEventListener("click", () => { if (nieuw && !EN) try { sessionStorage.setItem("atm-lees", j.host); } catch (e) {} meet("websitecheck-nieuw", kl); });
    kn.append(a);
    if (nieuw && !EN) { const b = el("a", "btn ghost", "Laat ToolMatch het regelen"); b.href = "#aanvragen"; kn.append(b); }
    const kop2 = el("button", "btn ghost", EN ? "Copy result" : "Uitslag kopiëren"); kop2.type = "button";
    kop2.addEventListener("click", async () => {
      const t = [(EN ? "Website check " : "Websitecheck ") + j.host + ": " + j.score + "/100", ""].concat(beter.map(p => "- " + titel(p) + ". " + T[p.id][2]()), ["", (EN ? "Checked with " : "Gecontroleerd met ") + location.origin + location.pathname]).join("\n");
      try { await navigator.clipboard.writeText(t); kop2.textContent = EN ? "Copied" : "Gekopieerd"; setTimeout(() => { kop2.textContent = EN ? "Copy result" : "Uitslag kopiëren"; }, 2000); meet("websitecheck-kopie", kl); } catch (e) {}
    });
    kn.append(kop2); c.append(kn); uit.append(c);
    uit.hidden = false; h.focus({ preventScroll: true }); uit.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });

    const taak = document.getElementById("taak");
    if (taak) taak.value = j.host + "\n" + (EN ? "Website check: " : "Websitecheck: ") + j.score + "/100" + (beter.length ? "\n" + beter.slice(0, 5).map(p => "- " + titel(p)).join("\n") : "");
    meet("websitecheck-klaar", kl + (ernstig ? "-ernstig" : ""));
  }

  let bezig = false;
  f.addEventListener("submit", async e => {
    e.preventDefault(); if (bezig) return;
    const u = inp.value.trim(); if (!/[^\s.]\.[^\s.]{2,}/.test(u)) { msg.textContent = FOUT.url; inp.focus(); return; }
    bezig = true; knop.disabled = true; uit.hidden = true; meet("websitecheck-start");
    const S = EN ? ["Opening your homepage…", "Checking phone, speed and security…", "Checking Google and dates…"] : ["We openen je homepage…", "We bekijken telefoon, snelheid en veiligheid…", "We bekijken Google en jaartallen…"];
    let i = 0; msg.textContent = S[0]; const tm = setInterval(() => { if (++i < S.length) msg.textContent = S[i]; }, 1800);
    let j; try { const r = await fetch(API, { method: "POST", credentials: "omit", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ url: u }) }); j = await r.json(); } catch (err) { j = { ok: false, fout: "druk0" }; }
    clearInterval(tm); bezig = false; knop.disabled = false;
    if (!j.ok) { msg.textContent = FOUT[j.fout] || (EN ? "The check didn't work just now. Try again in a moment." : "De check lukte even niet. Probeer het zo nog eens."); meet("websitecheck-fout", j.fout); return; }
    msg.textContent = ""; toon(j);
  });
})();
