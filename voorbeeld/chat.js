/* Assistent "Dave" op toolmatch.nl: voorbeeldpagina's (/voorbeeld/<slug>/, sinds 11-12-2026) en gewone pagina's (12-12), NL en EN (28-12).
   28-12 (Dave): geen vaste vragen meer ("Wat kost dit?" is vaag), maar één open veld. De bezoeker typt, krijgt meteen antwoord en pas daarna
   één knop die bij de vraag hoort. Na sluiten blijft een kleine knop staan. Voorbeeldpagina's in de u-vorm (Dave 11-12), gewone pagina's met je.
   AI: Worker atm-demo, modus "chat". De kennis staat hieronder per onderwerp (KEN); alleen wat bij de vraag past gaat mee, want de invoer is
   begrensd op 2.800 tekens. Prijs of aanbod gewijzigd: hier NL én EN aanpassen.
   Aanvragen: klikteller /aanvraag (D1 aanvraag). Belafspraak (alleen voorbeeldpagina's): meten.aitoolmatch.nl/bel.
   Meting: ktKlik-labels chat-* ; chat-vraag krijgt alleen het onderwerp mee, nooit de tekst. Wordt geladen door bestel.js en app.js. */
(function () {
  if (window.__atmChat) return; window.__atmChat = 1;
  var pad = location.pathname, slug = (pad.match(/^\/voorbeeld\/([a-z0-9-]+)\/?$/) || [])[1];
  // gewone pagina's: niet waar iemand bezig is met maken, bestellen, betalen of inloggen
  var alg = !slug, en = alg && /^\/en(\/|$)/.test(pad);
  if (alg && /^\/(en\/)?(voorbeeld|betalen|betaald|paid|website-maken|mijn-site|my-site|afmelden|koppelingen|correcties|demo|algemene-voorwaarden|terms|verwerkersovereenkomst|data-processing-agreement|privacy|assist[ae]nt\/porta)/.test(pad)) return;
  if (alg) slug = "pagina-" + (pad.replace(/^\/|\/$/g, "").replace(/[^a-z0-9]+/gi, "-").toLowerCase() || "home");
  var w = function (u, je, eng) { return en ? eng : alg ? je : u; }; // tekst per aanspreekvorm en taal
  var API = "https://tool.aitoolmatch.nl/", KT = "https://meten.aitoolmatch.nl/";
  var FOTO = "/brand/mail-portret.png";
  var as = document.getElementById("assistent"), demo = document.querySelector(".demo");
  var naam = (as && !alg && as.getAttribute("data-naam")) || ((demo && demo.textContent.match(/homepage voor (.+?), gemaakt door/)) || [])[1] || "";
  var site = !alg && !!demo; // websitevoorbeeld (anders: voorbeeld van een tool)
  var h1 = document.querySelector("h1"), kop = h1 ? h1.textContent.trim().slice(0, 120) : "";
  var q = new URLSearchParams(location.search), utm = q.get("utm_source") || "";
  var ss = window.sessionStorage, KEY = alg ? "atmchat-alg" : "atmchat-" + slug, KEYH = KEY + (en ? "-en" : "") + "-h";
  var get = function (k) { try { return ss.getItem(k); } catch (e) { return null; } }, put = function (k, v) { try { ss.setItem(k, v); } catch (e) {} };
  var test = utm === "intern" || (function () { try { return localStorage.getItem("atmtest") === "1"; } catch (e) { return false; } })();
  var e = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  // meten: ktKlik (app.js) schrijft klik + stap; websitevoorbeelden hebben geen app.js, dan klik direct + stap via meet.js
  var meet = function (l, x) {
    try {
      if (window.ktKlik) return ktKlik(l, "aitoolmatch.nl" + pad + "chat", x || "");
      fetch(KT, { method: "POST", keepalive: true, credentials: "omit", mode: "no-cors", headers: { "Content-Type": "text/plain" }, body: JSON.stringify({ s: "atm", p: pad, l: l, t: "aitoolmatch.nl" + pad + "chat", b: utm ? "utm-" + utm.toLowerCase().slice(0, 30) : "voorbeeld", d: innerWidth < 768 ? "mobiel" : "desktop", k: x || "", e: test ? 1 : undefined }) }).catch(function () {});
      if (window.ktStap) ktStap(l, x);
    } catch (er) {}
  };
  var SOORT = alg ? "pagina" : site ? "website" : "aitool";

  // ---------- onderwerpen: bepalen welke kennis meegaat en welke knop onder het antwoord komt
  var THEMA = [
    ["service", en ? /service (contract|level)|\bsla\b|response time|outage|\b(is|goes|site) down\b|(maintenance|care) (plan|contract|agreement)|wordpress.*(maint|update)|(maint|update).*wordpress|someone else (built|made)|maintain.*(existing|current|my)|\b(site|website|form|store)\b.{0,25}(\bdown\b|hacked|broken)/i :
      /service-?\s?contract|service level|\bsla\b|reactietijd|\bstoring(en)?\b|onderhoudscontract|wordpress.*(onderhoud|beheer|update)|(onderhoud|beheer|update).*wordpress|(ander|bestaande|huidige)\b.*onderhoud|onderhoud.*(ander|bestaande|huidige)|\b(site|website|webshop|formulier)\b.{0,25}(eruit|\bplat\b|doet het niet|kapot|gehackt|\bdown\b)/i],
    ["dash", /dash-?\s?board|\bkpi|power\s?bi\b/i],
    ["merk", /merk-?(strateg|position|identiteit|verhaal|waarden|belofte)|\bbranding\b|brand (strateg|position|identity|story|voice)|huisstijl laten/i],
    ["aanpas", /aanpass|aan te passen|\bpas(t|sen)?\b.*\baan\b|wijzig|bewerk|zelf .*(verander|bijhoud|beheer|toevoeg)|\bedit|\bupdate|make changes|change (the |my |a |some )?(text|photo|copy|site|website|opening|price)/i],
    ["vindbaar", /chat ?gpt|gemini|perplexity|copilot|\bgeo\b|\baeo\b|llms|vindbaar|ai.?(zoek|vindbaar|search|overview|antwoord)|found (in|on|by)|show up/i],
    ["opzeggen", /opzeg|vastzit|zit ik .*vast|vast aan|(^|[^e])contract|looptijd|stoppen|stop ik|overnemen|cancel|notice|tied|commit|\bleave\b/i],
    ["telefoon", /telefoon(?!nummer op)|gemiste|belminut|voicemail|receptionist|doorschakel|\bphone|\bcalls?\b/i],
    ["assistent", /chatbot|\bbot\b|assistent|\bchat(?! ?gpt)|assistant/i],
    ["social", /social|instagram|facebook|linkedin|tiktok/i],
    ["leads", /\bleads?\b|klanten (vinden|werven|zoeken)|acquisitie|find (new )?(customers|clients)/i],
    ["scan", /ai-?\s?scan|assessment/i],
    ["tool", /\btools?\b|offertes?|koppel|software|automatis|\bcrm\b|boekhoud|exact|moneybird|portaal|rekentool|calculator|op maat|\bquot(e|es|ing)\b|integrat|automat|portal|\bcustom\b|\bconnect|quickbooks|xero\b/i],
    ["site", /website|\bsites?\b|\bboek(en|ing|ingen)\b|boekingssyst|reserver|afreken|\bbookings?\b|reservations?|webshop|webwinkel|domein|hosting|\blogo|foto|teksten|google|gevonden|\bseo\b|wordpress|wix|online|\blive\b|e-?mail (houden|behouden)|onderhoud|domain|photos?|web ?shop|online store|maintenance|\bcopy\b|homepage|pagina|aanlever|hoe werkt|how does it work/i],
    ["privacy", /privacy|\bavg\b|gdpr|gegevens|\bdata\b|veilig|\bsafe|secure/i],
    ["werk", /voorbeelden|al gemaakt|gemaakt voor|andere klanten|referent|portfolio|examples|your work|made for|other clients/i],
    ["wie", /wie (ben|is|zijn|zit|maakt)|waar (zit|zijn|ben|kom)|\bkvk\b|ervaring|review|beoordeling|\bwho\b|where are|based|experience/i]
  ];
  var PRIJS = /kost|prijs|prijzen|tarief|duur|betaal|euro|€|\$|\bbtw\b|korting|goedko|per jaar|per maand|gratis|\bcosts?\b|price|pricing|\bpay\b|cheap|expensive|\bfree\b|\bvat\b|discount/i;
  var BESTEL = /\b(bestel|bestellen|afnemen|aanschaffen|kopen|aanmelden|aanvragen|order|buy|sign up)\b/i;
  var paginaThema = !alg ? (site ? "site" : "tool") :
    /telefoon|antwoordservice|voicemail|phone|answering|receptionist|call-forwarding/.test(pad) ? "telefoon" :
    /assist[ae]nt|chatbot|klantenservice|customer-service|muse/.test(pad) ? "assistent" :
    /social|contentkalender|content-calendar/.test(pad) ? "social" : /lead/.test(pad) ? "leads" : /ai-scan|assessment/.test(pad) ? "scan" :
    /wordpress-(onderhoud|maintenance)/.test(pad) ? "service" : /dashboard/.test(pad) ? "dash" : /merkstrategie|brand-strategy/.test(pad) ? "merk" :
    /ai-|offerte|quote|estimate|portaal|portal|calculator/.test(pad) ? "tool" : "site";
  function themas(t) { return THEMA.filter(function (x) { return x[1].test(t); }).map(function (x) { return x[0]; }); }

  // ---------- kennis (feiten van de site; "de klant" = de bezoeker)
  var STARTOUD = "STARTAANBOD 2027 (geldt voor dit bedrijf, noem dit bij prijsvragen): de eerste drie maanden gratis vanaf de livegang. Twee weken voor het einde vragen we of de klant doorgaat. Alleen na zijn ja betaalt hij daarna €49 per maand, of €79 met AI-assistent, maandelijks opzegbaar. Zonder ja stopt het zonder kosten. Stoppen kan ook tijdens de gratis maanden.";
  var NIEUW = "Aanbod voor deze site: €49 per maand vanaf de bestelling, zonder opstartkosten, maandelijks opzegbaar. Betaalt de klant per jaar (€490), dan krijgt hij 3 maanden gratis en duurt de eerste periode 15 maanden. Alleen als de klant zelf zegt dat hij een mail met een andere prijs kreeg: die prijs geldt, laat hem dat mailen naar info@toolmatch.nl.";
  var KEN = en ? {
    basis: "ToolMatch (toolmatch.nl) is run by Dave, from the Netherlands. Dave builds websites and AI tools for businesses and sole traders worldwide and answers email himself, within 1 working day.\n" +
      "You are the AI assistant on toolmatch.nl. The visitor is on the page: " + kop + ". Answer only what is asked, in 1 to 3 short sentences, starting with the answer itself. Do not list other plans or prices. If the answer is not in this text, reply only: I'm not sure about that.\n" +
      "Prices excl. VAT: website $49 per month, with AI assistant $79, with AI and phone assistant $149. AI assistant on an existing website from $49 per month. Phone assistant alone $99.95 per month. Custom tool from $99 per month. Social media $79 per month. B2B leads $149 per month. AI assessment $149 once. Service contract for a website someone else built $99 per month. Brand strategy $490 once. EU customers pay the same amounts in euros.",
    site: "Website: we write all the copy and use the customer's own logo, photos and projects. Hosting, maintenance, a contact form and submission to Google are included. No setup fee. The customer sees an example for free first; if it isn't right, they pay nothing. Two rounds of changes. Live within 5 working days after we have the logo, photos and information. We put it on the customer's own domain; domain and email stay theirs and email keeps working. The customer only supplies a logo, photos and a few lines about the work; if they already have a site, the web address is enough. Once live, the customer changes text and photos themselves. Compared with building it yourself (Wix, WordPress): we make it and keep it up to date, so it costs no evenings. Copy and photos from an existing site are moved over, also from WordPress; the new site does not run on WordPress. Booking, reservations or ordering on the site is possible but not part of the $49: they tell us what they need and hear the price up front. A Google position cannot be promised. Paying per year is optional: $490, the first time with 3 months free (15 months in total).",
    vindbaar: "Being found in ChatGPT and other AI search engines: every website we build is open to AI search engines, has its text directly in the page, business details as schema.org code, customer questions with answers and is submitted to Google. This is included in the $49 per month. Nobody can promise a spot in ChatGPT or Google, and neither do we. On our own sites it works: Goodfellas was shown 14,500 times in Google's AI answers in three months (through December 26, 2026).",
    aanpas: "Changing the website: the customer changes text and photos themselves at toolmatch.nl/en/my-site/. They sign in with a link sent by email, click a text or photo and change it, or type what should be different. It is online right away and can be undone with one click. Included in the $49 per month. New projects, extra pages or sections are added by us: they send an email, usually done within 1 working day.",
    opzeggen: "Cancelling: website, AI assistant and phone assistant can be cancelled any month. Paid yearly, the plan runs for the year. A cancelled website stays online until the end of the paid period, then goes offline. Domain, email and the customer's own copy and photos stay theirs. Keeping the website is available on request by email (there is no fixed price): a copy for their own hosting, without the assistant and contact form. Only a custom tool runs for at least 12 months.",
    tool: "Custom tool: Start $99 per month, one tool for one task such as quotes, customer emails or copy, live in 5 working days. Pro $249 per month: connected to one of the customer's own systems, live in 10 working days. Ultra from $590 per month: several tasks, 3 to 6 weeks. First a free working demo with the customer's own example, within 48 hours. Nothing upfront: the monthly fee starts when the tool is live, minimum 12 months. AI usage runs through an account in the customer's name, usually $1 to $30 per month. The tool writes drafts, the customer checks them. Whether a specific package can be connected, Dave checks for the demo.",
    assistent: "AI assistant for a website: answers visitors' questions using only what is on the customer's own site and never makes up prices. With a website from ToolMatch it is $30 per month extra ($79 in total), also when added later. On any other website: Basic $49 per month (500 conversations), Plus $89 (1,500), Premium $129 (4,000). Per year $490, $890 or $1,290 with the first month free. The customer enters a web address, tries it for free without an account and puts it live with one line of code, also on WordPress, Shopify and Wix. AI usage is included. Cancel any month.",
    telefoon: "Phone assistant: answers when the customer can't, handles common questions and takes appointment requests, orders and callback requests. A summary by email after every call. It says it is a digital assistant. $99.95 per month or $999.50 per year with 300 call minutes, extra minutes $0.25. The customer keeps their own number and forwards calls. Live in 5 working days, cancel any month. Together with a website and AI assistant it is $149 per month in total.",
    social: "Social media: 8 posts per month for Instagram and Facebook with text, image and a calendar, $79 per month, cancel any month. The customer approves and publishes them. First two posts for free. We don't publish, reply to comments or run ads.",
    leads: "Leads: every month 50 B2B companies that match the customer's requirements, checked one by one, each with an opening message, $149 per month, cancel any month. They are cold leads; the customer makes contact. First five leads for free.",
    service: "Service contract: for a website someone else built, for example in WordPress. $99 per month per website: updates, backups, checking that the site is up and 1 hour of work per month. If the site is down, or visitors can't send a form or place an order: response within 4 working hours (Monday to Friday 9 am to 5 pm Dutch time, not on public holidays). Other questions within 1 working day. We don't promise how long a fix takes. We don't work at night or on weekends: if the site goes down on Saturday, we respond on the next working day before 1 pm Dutch time. Hosting, domain and paid plugins stay with the customer. We look at the website for free first and then say whether we can take it on. Cancel any month. A website or tool from ToolMatch already includes hosting and maintenance, with a response within 1 working day.",
    dash: "Dashboard: the customer's own numbers on one screen, also on a phone, behind a login. From a file the customer updates: $99 per month, live in 5 working days. Collected automatically from one program: $249, 10 working days. Several programs or access per person: from $590, 3 to 6 weeks. Free demo within 48 hours, nothing upfront, minimum 12 months. Whether a program can be connected, we check before the customer pays. We build custom dashboards, not Power BI reports.",
    merk: "Brand strategy: $490 once, paid in advance. A document with audience, position next to competitors, promise, key messages and writing style. Ready within 10 working days after we have the answers to the questionnaire and the payment. Two rounds of changes. Everything in writing, no calls. No logo, no visual identity, no trademark check. The customer may use the document freely afterwards. We don't promise more customers.",
    scan: "AI assessment: a questionnaire and a short report with three tasks AI can speed up, what it saves and what it costs. $149 once, report within 3 working days after payment. If the customer then takes a tool from us, the $149 is deducted.",
    privacy: "Privacy: website and AI assistant data is stored in the EU and a data processing agreement is included. We don't store what is typed in this chat, unless the visitor sends a form.",
    werk: "Our work: vanlangenart.nl (two painters, with a gallery and paintings for sale) and simracingmatch.com (our own international site). 18 example sites to try (restaurant with table choice, B&B with room booking, online store, installer): toolmatch.nl/en/website-examples/.",
    wie: "About us: ToolMatch is Dave, based in the Netherlands, working online for customers worldwide. Dave runs more than ten websites himself. ToolMatch is a trade name of Matchcheck, registered in the Netherlands, KvK 42213411. There are no customer reviews on the site yet. Payment via Mollie."
  } : {
    basis: "ToolMatch (toolmatch.nl) is van Dave, uit Nederland. Dave maakt websites en AI-tools voor bedrijven en zzp'ers en beantwoordt zelf de mail, binnen 1 werkdag.\n" +
      "U bent de AI-assistent van ToolMatch. De bezoeker bekijkt " + (site ? "een voorbeeld van een nieuwe homepage voor " + (naam || "zijn bedrijf") + ", gemaakt met teksten en foto's van de huidige site" : alg ? "de pagina: " + kop : "een voorbeeld van een tool op maat voor " + (naam || "zijn bedrijf") + ": " + kop) + ".\n" +
      "Beantwoord alleen wat gevraagd is, in 1 tot 3 korte zinnen, en begin met het antwoord zelf. Som geen andere pakketten of prijzen op. Staat het antwoord niet in deze tekst, antwoord dan alleen: Dat weet ik niet zeker.\n" +
      "Prijzen excl. btw: website €49 per maand, met AI-assistent €79, met AI- en telefoonassistent €149. AI-assistent op een bestaande website vanaf €49 per maand. Losse telefoonassistent €99,95 per maand. Tool op maat vanaf €99 per maand. Social media €79 per maand. B2B-leads €149 per maand. AI-scan €149 eenmalig. Servicecontract voor een website die een ander bouwde €99 per maand. Merkstrategie €490 eenmalig." +
      (site ? "\n" + (window.__atmOud ? STARTOUD : NIEUW) : ""),
    site: "Website: wij schrijven alle teksten en gebruiken het logo, de foto's en de projecten van de klant. Hosting, onderhoud, een contactformulier en aanmelding bij Google zitten erin. Geen opstartkosten. De klant ziet eerst gratis een voorbeeld; past het niet, dan betaalt hij niets. Twee correctierondes. Live binnen 5 werkdagen nadat we logo, foto's en informatie hebben. De site komt op het eigen domein van de klant; domein en mail blijven van hem en de mail blijft gewoon werken. De oude hosting kan hij opzeggen, dat scheelt vaak €10 tot €30 per maand. De klant levert alleen zijn logo, foto's en een paar zinnen over zijn werk aan; heeft hij al een site, dan is het webadres genoeg. Na de livegang past de klant tekst en foto's zelf aan. Verschil met zelf bouwen (Wix, WordPress): wij maken hem en houden hem bij, dat scheelt avonden werk. Een webdesigner vraagt meestal €500 tot €2.000 eenmalig, plus hosting en onderhoud. Teksten en foto's van een bestaande site zetten we over, ook uit WordPress; de nieuwe site draait niet op WordPress. Kan een klant er boeken, reserveren of bestellen? Ja, maar dat zit niet in de €49: hij vertelt wat hij nodig heeft en hoort vooraf de prijs. Een plek in Google beloven we niet." +
      (site ? "" : " Per jaar €490, de eerste keer met 3 maanden gratis (dus 15 maanden)."),
    vindbaar: "Vindbaar in ChatGPT en andere AI-zoekmachines: elke website die wij maken is open voor AI-zoekmachines, heeft de tekst direct in de pagina, bedrijfsgegevens als schema.org-code, vragen van klanten met antwoord en wordt aangemeld bij Google. Dit zit in de €49 per maand. Een plek in ChatGPT of Google kan niemand beloven, wij ook niet. Op onze eigen sites werkt het: Goodfellas werd in drie maanden 14.500 keer getoond in AI-antwoorden van Google (t/m 26 december 2026).",
    aanpas: "Site aanpassen: de klant verandert tekst en foto's zelf op toolmatch.nl/mijn-site/. Hij logt in met een link in zijn mail, klikt op een tekst of foto en past die aan, of typt wat er anders moet. Het staat meteen online en is met één klik terug te zetten. Dit zit in de €49 per maand. Een nieuw project, extra pagina of blok zetten wij erin: een mail is genoeg, meestal binnen 1 werkdag klaar.",
    opzeggen: "Opzeggen: website, AI-assistent en telefoonassistent zijn elke maand opzegbaar. Betaalt de klant per jaar, dan loopt het dat jaar. Een opgezegde website blijft online tot het einde van de betaalde periode en gaat daarna offline. Domein, mail en eigen teksten en foto's blijven van de klant. De website overnemen kan op aanvraag per mail (er is geen vaste prijs): een kopie voor eigen hosting, zonder werkende assistent en contactformulier. Alleen een tool op maat loopt minimaal 12 maanden.",
    tool: "Tool op maat: Start €99 per maand, één tool voor één taak zoals offertes, klantmails of teksten, live in 5 werkdagen. Pro €249 per maand: gekoppeld aan één eigen systeem van de klant, live in 10 werkdagen. Ultra vanaf €590 per maand: meerdere taken, 3 tot 6 weken. Eerst binnen 48 uur een gratis werkende demo met een eigen voorbeeld van de klant. Geen kosten vooraf: het maandbedrag start als de tool live staat, minimaal 12 maanden. Het AI-gebruik loopt via een account op naam van de klant, meestal €1 tot €30 per maand. De tool maakt concepten, de klant controleert ze. Of een bepaald pakket te koppelen is, bekijkt Dave bij de demo.",
    assistent: "AI-assistent voor een website: beantwoordt vragen van bezoekers met alleen wat op de eigen site van de klant staat en verzint geen prijzen. Bij een website van ToolMatch kost hij €30 per maand extra (samen €79), ook als de klant hem er later bij neemt. Op een andere website: Basis €49 per maand (500 gesprekken), Plus €89 (1.500), Premium €129 (4.000). Per jaar €490, €890 of €1.290, met de eerste maand gratis. De klant vult zijn webadres in, probeert hem gratis zonder account en zet hem live met één regel code, ook op WordPress, Shopify en Wix. Het AI-gebruik zit in de prijs. Elke maand opzegbaar.",
    telefoon: "Telefoonassistent: neemt op als de klant niet kan, beantwoordt vaste vragen en noteert afspraken, bestellingen en terugbelverzoeken. Na elk gesprek een samenvatting per mail. Hij zegt dat hij een digitale assistent is. €99,95 per maand of €999,50 per jaar met 300 belminuten, extra minuut €0,25. De klant houdt zijn eigen nummer en schakelt door. Live in 5 werkdagen, elke maand opzegbaar. Samen met een website en AI-assistent is het totaal €149 per maand.",
    social: "Social media: 8 berichten per maand voor Instagram en Facebook met tekst, beeld en een kalender, €79 per maand, elke maand opzegbaar. De klant keurt ze goed en plaatst ze zelf. Eerst twee berichten gratis. Wij plaatsen niet, beantwoorden geen reacties en doen geen advertenties.",
    leads: "Leads: elke maand 50 zakelijke bedrijven die aan de eisen van de klant voldoen, één voor één gecontroleerd, met een openingsbericht, €149 per maand, elke maand opzegbaar. Het zijn koude leads; de klant neemt zelf contact op. Eerst vijf leads gratis.",
    service: "Servicecontract: voor een website die een ander bouwde, bijvoorbeeld in WordPress. €99 per maand per website: updates, back-ups, controle of de site bereikbaar is en 1 uur werk per maand. Ligt de site eruit, of kunnen bezoekers geen formulier versturen of niet bestellen: reactie binnen 4 werkuren (maandag t/m vrijdag 9 tot 17 uur, niet op feestdagen). Andere vragen binnen 1 werkdag. Hoe lang oplossen duurt, beloven we niet. In het weekend en 's nachts werken we niet: ligt de site op zaterdag eruit, dan volgt de reactie op de eerste werkdag vóór 13.00 uur. Hosting, domein en betaalde plug-ins blijven van de klant. We bekijken de website eerst gratis en zeggen dan of we hem kunnen overnemen. Elke maand opzegbaar. Bij een website of tool van ToolMatch zitten hosting en onderhoud er al in; reactie dan binnen 1 werkdag.",
    dash: "Dashboard: de eigen cijfers van de klant op één scherm, ook op de telefoon, achter een inlog. Uit een bestand dat de klant zelf bijwerkt: €99 per maand, live in 5 werkdagen. Automatisch opgehaald uit één programma: €249, 10 werkdagen. Meer programma's of rechten per persoon: vanaf €590, 3 tot 6 weken. Gratis demo binnen 48 uur, niets vooraf, minimaal 12 maanden. Of een programma te koppelen is, zoeken we uit voordat de klant betaalt. We maken dashboards op maat, geen rapporten in Power BI.",
    merk: "Merkstrategie: eenmalig €490, vooraf te betalen. Een document met doelgroep, positie naast concurrenten, belofte, kernboodschappen en schrijfstijl. Klaar binnen 10 werkdagen nadat we de ingevulde vragenlijst en de betaling hebben. Twee correctierondes. Alles schriftelijk, dus geen gesprek nodig. Geen logo, geen huisstijl en geen controle van het merkenregister. De klant mag het document daarna vrij gebruiken. Meer klanten beloven we niet.",
    scan: "AI-scan: een vragenlijst en een kort rapport met drie taken die slimmer kunnen, wat dat oplevert en wat het kost. €149 eenmalig, rapport binnen 3 werkdagen na betaling. Neemt de klant daarna een tool bij ons, dan gaat de €149 eraf.",
    privacy: "Privacy: gegevens van website en AI-assistent staan in de EU en een verwerkersovereenkomst zit erbij." + (alg ? " Wat in deze chat wordt getypt, bewaren we niet, behalve als de bezoeker een formulier verstuurt." : " Vragen in deze chat bewaren we maximaal 90 dagen."),
    werk: "Ons werk: vanlangenart.nl (twee schilders, met galerie en schilderijen te koop) en simracingmatch.com (onze eigen internationale site). 18 voorbeeldsites om te proberen (restaurant met tafelkeuze, B&B met kamerboeking, webshop, installateur): toolmatch.nl/website-voorbeelden/.",
    wie: "Over ons: ToolMatch is Dave, uit Nederland. We werken online voor bedrijven in heel Nederland en België. Dave houdt zelf ruim tien eigen websites in de lucht. ToolMatch is een handelsnaam van Matchcheck, KvK 42213411. Er staan nog geen klantbeoordelingen op de site. Betalen gaat met iDEAL via Mollie."
  };
  // geld terug: vast antwoord, want hier mag de AI niets beloven
  var GARANTIE = w("Een geld-terug-garantie hebben we niet. " + (site ? (window.__atmOud ? "U ziet het voorbeeld voordat u bestelt, de eerste drie maanden zijn gratis en daarna gaat het alleen door als u ja zegt." : "U ziet het voorbeeld voordat u bestelt en u kunt elke maand opzeggen.") : "U krijgt wel eerst een gratis demo met uw eigen voorbeeld. U betaalt pas als de tool live staat."),
    "Een geld-terug-garantie hebben we niet. Je ziet wel eerst gratis een voorbeeld of demo en betaalt pas als je tevreden bent. Een website kun je daarna elke maand opzeggen.",
    "We don't offer a money-back guarantee. You do see a free example or demo first and only pay once you're happy. After that you can cancel a website any month.");

  // ---------- één knop onder het antwoord, passend bij de vraag
  var KNOP = en ? {
    bestelsite: { t: "Get your website", f: "site" }, site: { t: "See a free example of your site", h: "/en/#voorbeeld" }, aanpas: { t: "Try changing a site yourself", h: "/en/my-site/#demo" }, tool: { t: "Request a free demo", f: "tool" }, vindbaar: { t: "How AI search works", h: "/en/ai-search-optimization/" },
    assistent: { t: "Try it free on your own site", h: "/en/assistant/#probeer" }, telefoon: { t: "How the phone assistant works", h: "/en/phone-assistant/" },
    social: { t: "See sample posts", h: "/en/social-media-packages/" }, leads: { t: "See a sample lead", h: "/en/lead-generation-for-small-business/" }, service: { t: "Have your website checked for free", h: "/en/wordpress-maintenance-services/#request" }, dash: { t: "See a sample dashboard", h: "/en/small-business-dashboard/#example" }, merk: { t: "See a brand strategy example", h: "/en/brand-strategy-services/#example" }, scan: { t: "See the sample report", h: "/en/ai-readiness-assessment/" }, werk: { t: "Try 18 example sites", h: "/en/website-examples/" }
  } : alg ? {
    bestelsite: { t: "Vraag je website aan", f: "site" }, site: { t: "Bekijk gratis een voorbeeld van je site", h: "/#voorbeeld" }, aanpas: { t: "Probeer zelf een site aan te passen", h: "/mijn-site/#proef" }, vindbaar: { t: "Zo word je vindbaar in ChatGPT", h: "/vindbaar-in-chatgpt/" }, tool: { t: "Vraag een gratis demo aan", f: "tool" },
    assistent: { t: "Probeer hem gratis op je eigen site", h: "/assistent/#probeer" }, telefoon: { t: "Zo werkt de telefoonassistent", h: "/telefoonassistent/" },
    social: { t: "Bekijk voorbeeldberichten", h: "/social-media-uitbesteden/" }, leads: { t: "Bekijk een voorbeeld van een lead", h: "/leadgeneratie/" }, service: { t: "Laat je website gratis bekijken", h: "/wordpress-onderhoud/#aanvragen" }, dash: { t: "Bekijk een voorbeelddashboard", h: "/dashboard-laten-maken/#voorbeeld" }, merk: { t: "Bekijk een voorbeeld", h: "/merkstrategie/#voorbeeld" }, scan: { t: "Bekijk het voorbeeldrapport", h: "/ai-scan/" }, werk: { t: "Probeer 18 voorbeeldsites", h: "/website-voorbeelden/" }
  } : site ? { bestelsite: { t: "Ja, zet hem live", f: "ja" } } : { bestelsite: { t: "Vraag een gratis demo aan", f: "tool" }, tool: { t: "Vraag een gratis demo aan", f: "tool" } };
  function knopVoor(t) {
    var ts = themas(t), k = ts.filter(function (x) { return KNOP[x]; }), th = k.indexOf("site") > -1 && k.indexOf("service") < 0 && k.indexOf("merk") < 0 && /website|\bsites?\b/i.test(t) ? "site" : k[0];
    if (!th && (PRIJS.test(t) || BESTEL.test(t)) && ts.indexOf("opzeggen") < 0) th = paginaThema;
    if (ts.indexOf("opzeggen") > -1 && !PRIJS.test(t)) return null;
    if (ts.indexOf("aanpas") > -1 && KNOP.aanpas) th = "aanpas";
    if (!th) return null;
    if ((th === "site" || !alg) && (PRIJS.test(t) || BESTEL.test(t))) th = "bestelsite";
    var b = KNOP[th];
    if (!b || (b.h && b.h.indexOf("#") < 0 && b.h === pad)) return null;
    b.n = th; return b;
  }

  var css = document.createElement("style");
  css.textContent = [
    ".atc{position:fixed;right:24px;bottom:24px;z-index:70;font:15px/1.45 Inter,system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#141614;-webkit-font-smoothing:antialiased;transition:bottom .35s}",
    ".atc *{box-sizing:border-box}",
    ".atc-av{width:44px;height:44px;border-radius:50%;flex:none;display:block;background:#1b2e4f;margin:0}",
    ".atc-who{display:flex;align-items:center;gap:12px}",
    ".atc-who b{display:block;font-weight:600;font-size:15px;letter-spacing:-.01em}",
    ".atc-tag{display:inline-flex;align-items:center;gap:5px;font-size:12.5px;color:#55605a}",
    ".atc-tag i{width:16px;height:14px;border-radius:4px;background:#e6f7ea;color:#1d7a3a;font:600 9.5px/14px Inter,sans-serif;text-align:center;font-style:normal}",
    ".atc-t{position:relative;width:372px;background:rgba(255,255,255,.97);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border:1px solid rgba(0,0,0,.06);border-radius:22px;padding:16px 16px 14px;box-shadow:0 18px 50px rgba(10,20,14,.16),0 2px 8px rgba(10,20,14,.06);opacity:0;transform:translateY(14px) scale(.98);transition:opacity .45s ease,transform .45s cubic-bezier(.2,.8,.2,1);}",
    ".atc-t.op{opacity:1;transform:none}",
    ".atc-t p{margin:12px 0 10px;font-size:15.5px}.atc-t p b{font-weight:600}",
    ".atc-x{position:absolute;top:10px;right:10px;width:30px;height:30px;border:0;border-radius:50%;background:transparent;color:#7a837e;font-size:19px;line-height:30px;cursor:pointer;padding:0}",
    ".atc-x:hover{background:#f0f2f0}",
    ".atc-p{width:380px;height:600px;max-height:calc(100vh - 48px);display:flex;flex-direction:column;background:#fff;border-radius:24px;overflow:hidden;box-shadow:0 24px 70px rgba(10,20,14,.2),0 2px 10px rgba(10,20,14,.06);border:1px solid rgba(0,0,0,.06);animation:atcin .35s cubic-bezier(.2,.8,.2,1)}",
    "@keyframes atcin{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}",
    ".atc-h{padding:16px 18px;border-bottom:1px solid #eef1ee;display:flex;align-items:center;gap:12px;position:relative}",
    ".atc-h .atc-x{top:50%;margin-top:-15px;right:12px}",
    ".atc-m{position:relative;overscroll-behavior:contain;flex:1;overflow:auto;padding:18px 16px 8px;background:#f7f8f6;display:flex;flex-direction:column;gap:10px;scroll-behavior:smooth}",
    ".atc-b{max-width:86%;padding:10px 14px;border-radius:18px;font-size:14.5px;white-space:pre-line;word-wrap:break-word}",
    ".atc-b.bot{background:#fff;border:1px solid #e9ece9;border-top-left-radius:6px;align-self:flex-start}",
    ".atc-b.ik{background:#141614;color:#fff;border-top-right-radius:6px;align-self:flex-end}",
    ".atc-sys{align-self:center;font-size:12.5px;color:#6b746f;background:#eef1ee;border-radius:999px;padding:4px 12px;text-align:center}",
    ".atc-kaart{align-self:flex-start;width:88%;background:#fff;border:1px solid #e9ece9;border-radius:18px;padding:14px;display:flex;flex-direction:column;gap:8px;font-size:14.5px}",
    ".atc-go{display:block;width:100%;text-align:center;background:#141614;color:#fff;text-decoration:none;border:0;border-radius:12px;padding:11px;font:600 15px/1.35 Inter,sans-serif;margin:0;cursor:pointer}.atc-go:hover{color:#fff;text-decoration:none}.atc-licht:hover{color:#141614}",
    ".atc-go:disabled{opacity:.6}",
    ".atc-go.atc-licht{background:#fff;color:#141614;border:1px solid #dfe5e0}",
    ".atc-fm input{width:100%;border:1px solid #dfe5e0;border-radius:10px;padding:9px 11px;font:16px Inter,sans-serif;margin:0 0 7px;color:#141614;background:#fff}",
    ".atc-fm textarea{display:block;width:100%;min-height:76px;border:1px solid #dfe5e0;border-radius:10px;padding:9px 11px;font:16px/1.4 Inter,sans-serif;margin:0 0 7px;color:#141614;background:#fff;resize:vertical}.atc-fm textarea:focus{outline:0;border-color:#1d7a3a}",
    ".atc-stap{align-self:flex-start;max-width:88%}.atc-stap .atc-go{padding:11px 20px}",
    ".atc-fm input:focus{outline:0;border-color:#1d7a3a}",
    ".atc-fm .atc-fout{color:#b3261e;font-size:13px;margin:0 0 6px}",
    ".atc-klein{font-size:12.5px;color:#6b746f}",
    ".atc-dagen{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}",
    ".atc-dagen button{flex:none;width:54px;border:1px solid #e3e8e4;background:#fff;border-radius:12px;padding:6px 0;font:inherit;color:#141614;cursor:pointer;display:flex;flex-direction:column;align-items:center;line-height:1.2}",
    ".atc-dagen button small{font-size:11.5px;color:#6b746f}.atc-dagen button b{font-size:17px;font-weight:600}",
    ".atc-dagen button.on{border-color:#141614;background:#141614;color:#fff}.atc-dagen button.on small{color:#cfd5d1}",
    ".atc-tijden{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}",
    ".atc-tijden button{border:1px solid #e3e8e4;background:#fff;border-radius:10px;padding:8px 0;font:500 14px Inter,sans-serif;color:#141614;cursor:pointer}",
    ".atc-tijden button:hover{border-color:#1d7a3a}.atc-tijden button.on{border-color:#1d7a3a;background:#f3fbf5;color:#1d7a3a;font-weight:600}",
    ".atc-bel-klein{border:0;background:none;padding:2px 0 0;font:13px Inter,sans-serif;color:#55605a;text-decoration:underline;cursor:pointer;align-self:center}",
    ".atc-gekozen{font-weight:600;font-size:14px;margin:4px 0 8px}",
    ".atc-klein a{color:inherit}",
    ".atc-f{padding:10px 12px 12px;border-top:1px solid #eef1ee;background:#fff}",
    ".atc-in{display:flex;align-items:flex-end;gap:8px;margin:0;background:#fff;border:1.5px solid #c9cfcb;border-radius:24px;padding:4px 4px 4px 16px;transition:border-color .2s}.atc-in:focus-within{border-color:#1d7a3a}",
    ".atc-in textarea{flex:1;display:block;height:38px;max-height:112px;margin:0;border:0;border-radius:0;background:transparent;font:16px/22px Inter,system-ui,sans-serif;padding:8px 0;outline:0;resize:none;min-width:0;min-height:0;color:#141614;box-shadow:none;overflow:auto;scrollbar-width:none}.atc-in textarea::placeholder{color:#6b746f;opacity:1}",
    ".atc-in button{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;border:0;background:#141614;color:#fff;cursor:pointer;flex:none;padding:0}.atc-in button svg{width:18px;height:18px;display:block}",
    ".atc-in button:disabled{opacity:.4}",
    ".atc-knop{display:flex;align-items:center;gap:10px;margin:0 0 0 auto;padding:5px 18px 5px 5px;border:1px solid rgba(0,0,0,.08);border-radius:99px;background:#fff;color:#141614;font:600 15px/1.2 Inter,system-ui,sans-serif;cursor:pointer;box-shadow:0 10px 30px rgba(10,20,14,.16),0 1px 4px rgba(10,20,14,.08);animation:atcin .35s cubic-bezier(.2,.8,.2,1)}.atc-knop:hover{border-color:#1d7a3a}",
    ".atc-dot{display:inline-flex;gap:4px;padding:14px 16px}.atc-dot i{width:6px;height:6px;border-radius:50%;background:#aab3ad;animation:atcd 1.2s infinite}.atc-dot i:nth-child(2){animation-delay:.15s}.atc-dot i:nth-child(3){animation-delay:.3s}",
    "@keyframes atcd{0%,60%,100%{opacity:.3}30%{opacity:1}}",
    "@media (max-width:640px){",
    ".atc{right:12px;left:12px;bottom:12px}.atc.klein{left:auto}.atc-knop{position:relative;padding:4px}.atc-knop .atc-av{width:50px;height:50px}.atc-knop span{position:absolute;right:-1px;top:-1px;width:20px;height:20px;border-radius:50%;background:#5be07a;border:2px solid #fff;font-size:0}.atc-knop span:after{content:'?';display:block;font:700 12px/16px Inter,system-ui,sans-serif;color:#06210f;text-align:center}",
    ".atc-t{width:auto;padding:14px}.atc-t p{margin:10px 0}",
    ".atc.klein.mini{display:flex;align-items:center;gap:8px}.atc-mini{display:flex;align-items:center;background:#fff;border:1px solid rgba(0,0,0,.08);border-radius:99px;padding:0 4px 0 0;box-shadow:0 10px 30px rgba(10,20,14,.16),0 1px 4px rgba(10,20,14,.08);animation:atcin .35s cubic-bezier(.2,.8,.2,1)}.atc-mv{border:0;background:none;padding:12px 2px 12px 16px;font:600 14.5px/1.2 Inter,system-ui,sans-serif;color:#141614;cursor:pointer}.atc-mini .atc-x{position:static;width:40px;height:40px;line-height:40px}",
    ".atc.vol{left:0;right:0;bottom:0;top:0}",
    ".atc.vol .atc-p{width:100%;height:100%;max-height:none;border-radius:0;border:0}",
    "}",
    "@media (prefers-reduced-motion:reduce){.atc-t,.atc-p,.atc-knop,.atc-mini{transition:none;animation:none}}"
  ].join("") + (alg ? ".atc-go,.atc-in button{background:#5be07a;color:#06210f}.atc-go:hover{background:#47d069;color:#06210f}" : "");
  document.head.appendChild(css);

  var root = document.createElement("div");
  root.className = "atc";
  var WIE = '<div class="atc-who"><img class="atc-av" src="' + FOTO + '" alt="' + w("Dave van ToolMatch", "Dave van ToolMatch", "Dave from ToolMatch") + '" width="44" height="44">' +
    '<div><b>Dave · ToolMatch</b><span class="atc-tag"><i>AI</i>' + w("Assistent namens Dave", "Assistent namens Dave", "Assistant on behalf of Dave") + '</span></div></div>';
  var SLUIT = '<button class="atc-x" type="button" aria-label="' + w("Sluiten", "Sluiten", "Close") + '">×</button>';
  var VELD = '<form class="atc-in"><textarea rows="1" maxlength="400" placeholder="' + w("Typ uw vraag", "Typ je vraag", "Type your question") + '" aria-label="' + w("Uw vraag", "Je vraag", "Your question") + '" enterkeyhint="send"></textarea>' +
    '<button type="submit" aria-label="' + w("Versturen", "Versturen", "Send") + '"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/></svg></button></form>';
  var OPEN = w(site ? "<b>Heeft u een vraag over dit voorbeeld?</b> U krijgt meteen antwoord." : "<b>Heeft u een vraag?</b> U krijgt meteen antwoord.", "<b>Heb je een vraag?</b> Je krijgt meteen antwoord.", "<b>Got a question?</b> You get an answer straight away.");
  var hist = (function () { try { return JSON.parse(get(KEYH) || "[]"); } catch (er) { return []; } })(), bezig = false, m = null, inp = null, sendBtn = null, bbVerborgen = false, daveLink = false;
  var smal = function () { return innerWidth <= 640; };

  // positie boven de bestelbalk; op de telefoon vult het gesprek precies het zichtbare deel (ook met toetsenbord open)
  var bar = function () { return document.querySelector(".atm-bb.op"); };
  var cons = function () { var c = document.getElementById("consent"); return c && !c.hidden && c.getBoundingClientRect().height > 0 && getComputedStyle(c).display !== "none" ? c : null; };
  var naast = function (c) { return c.getBoundingClientRect().right < innerWidth - 210; }; // kleine knop past naast de cookiemelding
  var plaats = function () {
    var vol = root.classList.contains("vol") && smal(), vv = window.visualViewport;
    document.documentElement.style.overflow = vol ? "hidden" : "";
    root.style.top = vol && vv ? vv.offsetTop + "px" : ""; root.style.height = vol && vv ? vv.height + "px" : "";
    if (vol) { root.style.bottom = vv ? "auto" : ""; return; }
    var off = smal() ? 12 : 24, b = bar(), c = cons(), h = 0;
    if (b) h = b.offsetHeight;
    if (c && !(root.classList.contains("klein") && naast(c))) h = Math.max(h, innerHeight - c.getBoundingClientRect().top);
    root.style.bottom = (h ? h + off : off) + "px";
  };
  setInterval(function () { if (root.parentNode) plaats(); }, 800);
  addEventListener("resize", plaats);
  if (window.visualViewport) { visualViewport.addEventListener("resize", function () { if (root.parentNode) { plaats(); if (m) m.scrollTop = m.scrollHeight; } }); visualViewport.addEventListener("scroll", function () { if (root.parentNode) plaats(); }); }
  function erin() { if (!root.parentNode) document.body.appendChild(root); root.style.display = ""; plaats(); }

  // kleine knop: staat er altijd, ook na sluiten
  function klein() {
    m = inp = sendBtn = null; root.className = "atc klein"; root.removeAttribute("role"); root.removeAttribute("aria-label");
    root.innerHTML = '<button class="atc-knop" type="button"><img class="atc-av" src="' + FOTO + '" alt="" width="44" height="44"><span>' + w("Stel een vraag", "Stel een vraag", "Ask a question") + '</span></button>';
    erin();
  }
  // uitnodiging: verschijnt één keer vanzelf, met het vraagveld er al in
  function teaser() {
    if (get(KEY) === "dicht" || root.classList.contains("vol")) return;
    // telefoon op een voorbeeldpagina: één regel naast de foto, zodat het voorbeeld zichtbaar blijft; tikken opent het gesprek
    if (site && smal()) {
      klein(); root.classList.add("mini");
      root.insertAdjacentHTML("afterbegin", '<div class="atc-mini"><button class="atc-mv" type="button">' + w("Vraag over dit voorbeeld?", "Vraag over dit voorbeeld?", "Question about this example?") + '</button>' + SLUIT + '</div>');
      put(KEY, "dicht"); meet("chat-toon", SOORT);
      return;
    }
    root.className = "atc"; dialoog();
    root.innerHTML = '<div class="atc-t">' + WIE + SLUIT + '<p>' + OPEN + '</p>' + VELD + '</div>';
    erin(); veld(root.querySelector(".atc-in"));
    requestAnimationFrame(function () { requestAnimationFrame(function () { var t = root.querySelector(".atc-t"); if (t) t.classList.add("op"); }); });
    put(KEY, "dicht"); // op een volgende pagina niet nog eens vanzelf
    meet("chat-toon", SOORT);
  }
  function dialoog() { root.setAttribute("role", "dialog"); root.setAttribute("aria-label", w("Stel uw vraag aan de AI-assistent van ToolMatch", "Stel je vraag aan de AI-assistent van ToolMatch", "Ask the ToolMatch AI assistant")); }
  function veld(f) { // meegroeiend veld; Enter verstuurt, Shift+Enter is een nieuwe regel
    var t = f.querySelector("textarea");
    t.addEventListener("input", function () { t.style.height = "38px"; if (t.scrollHeight > 40) t.style.height = Math.min(112, t.scrollHeight) + "px"; });
    t.addEventListener("keydown", function (ev) { if (ev.key === "Enter" && !ev.shiftKey && !ev.isComposing) { ev.preventDefault(); stuur(t); } });
    f.addEventListener("submit", function (ev) { ev.preventDefault(); stuur(t); });
    return t;
  }
  function stuur(t) {
    var v = t.value.trim();
    if (!v) { t.focus(); return; }
    if (!m) { paneel(true); inp.focus({ preventScroll: true }); }
    vraag(v);
  }

  function paneel(metVraag) {
    root.className = "atc vol"; dialoog(); put(KEY, "dicht");
    root.innerHTML = '<div class="atc-p"><div class="atc-h">' + WIE + SLUIT + '</div><div class="atc-m" aria-live="polite"></div><div class="atc-f">' + VELD + '</div></div>';
    erin();
    m = root.querySelector(".atc-m"); inp = veld(root.querySelector(".atc-in")); sendBtn = root.querySelector(".atc-in button");
    zeg("sys", w("U chat met een AI-assistent", "Je chat met een AI-assistent", "You are chatting with an AI assistant"));
    if (hist.length) hist.forEach(function (h) { zeg("ik", h.v); zeg("bot", h.a); });
    else if (!metVraag) zeg("bot", OPEN.replace(/<\/?b>/g, ""));
    var b = bar(); if (b) { b.classList.remove("op"); bbVerborgen = true; }
    plaats(); meet("chat-open", SOORT);
  }

  function zeg(soort, tekst) {
    var el = document.createElement("div");
    el.className = soort === "sys" ? "atc-sys" : "atc-b " + soort;
    el.textContent = tekst; m.appendChild(el); m.scrollTop = m.scrollHeight; return el;
  }
  function blok(html) { var el = document.createElement("div"); el.className = "atc-kaart"; el.innerHTML = html; m.appendChild(el); var v = el.previousSibling; m.scrollTop = Math.max(0, (v && v.className.indexOf("bot") > -1 ? v.offsetTop : el.offsetTop) - 12); return el; }
  function dots() { var el = document.createElement("div"); el.className = "atc-b bot atc-dot"; el.innerHTML = "<i></i><i></i><i></i>"; m.appendChild(el); m.scrollTop = m.scrollHeight; return el; }
  function ruimOp() { [].forEach.call(m.querySelectorAll(".atc-stap,.atc-m>.atc-bel-klein"), function (x) { x.remove(); }); } // hooguit één knop tegelijk in beeld
  function onthoud(v, a) { hist.push({ v: v, a: a }); put(KEYH, JSON.stringify(hist.slice(-6))); }
  function gesprek(n) { return hist.map(function (h) { return "Bezoeker: " + h.v + "\nAssistent: " + h.a; }).join("\n").slice(-n); }

  function terug() { // gesprek dicht, bestelbalk weer zichtbaar
    klein();
    if (bbVerborgen) { bbVerborgen = false; var b = document.querySelector(".atm-bb"); if (b && get("atm-bb-dicht") !== "1") b.classList.add("op"); plaats(); }
  }
  function sluit() { put(KEY, "dicht"); meet("chat-dicht", root.classList.contains("vol") ? "na-open" : "uitnodiging"); terug(); }

  // voorbeeldpagina: "bestellen" opent het Ja-formulier van de balk (zelfde aanbod als in de mail)
  function naarJa() {
    var k = document.querySelector(".atm-bb a.k"), b = document.querySelector(".atm-bb");
    if (!k || !b) return false;
    meet("chat-bestel-ja", "website"); klein(); bbVerborgen = false;
    b.classList.add("op"); document.body.classList.add("atm-bb-pad"); k.click(); return true;
  }
  window.__atmVraagDave = function () { meet("chat-vraag-balk", "website"); paneel(true); mailDave(""); };

  // ---------- formulieren in het gesprek
  var INP = function (n, type, auto, ph, plicht) { return '<input name="' + n + '" type="' + type + '"' + (auto ? ' autocomplete="' + auto + '"' : "") + ' placeholder="' + ph + '" aria-label="' + ph + '"' + (plicht ? " required" : "") + ">"; };
  var NAAM = INP("naam", "text", "name", w("Uw naam", "Je naam", "Your name"), 1), MAIL = INP("email", "email", "email", w("E-mailadres", "E-mailadres", "Email address"), 1);
  var VAL = '<input name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;width:1px" aria-hidden="true">';
  function vak(n, ph) { return '<textarea name="' + n + '" rows="3" maxlength="600" placeholder="' + ph + '" aria-label="' + ph + '"></textarea>'; }
  function rond(velden, knop, doel) {
    return '<form class="atc-fm" novalidate>' + velden + VAL + '<p class="atc-fout" hidden></p><button type="submit" class="atc-go">' + knop + '</button>' +
      '<div class="atc-klein" style="margin-top:8px">' + doel + ' <a href="/privacy.html" target="_blank" rel="noopener">Privacy</a></div></form>';
  }
  function lees(f) { var d = {}; [].forEach.call(f.elements, function (x) { if (x.name) d[x.name] = x.value.trim(); }); return d; }
  var mailOk = function (s) { return /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(s || ""); };
  var voor = function (s) { return s.split(" ")[0]; };
  function verstuur(d, pakket, taak, goed, fout) {
    var g = gesprek(1500);
    fetch(KT + "aanvraag", { method: "POST", credentials: "omit", headers: { "Content-Type": "text/plain" }, body: JSON.stringify({
      naam: d.naam, bedrijf: d.bedrijf || naam || (d.email.split("@")[1] || slug), email: d.email, telefoon: d.telefoon || "", website: d.website, software: "",
      branche: (as && !alg && as.getAttribute("data-b")) || (site || paginaThema === "site" ? "website" : "aitool"), pakket: pakket + " (chat)",
      taak: (test ? "[TEST] " : "") + (en ? "[EN] " : "") + taak + " (via chat op toolmatch.nl" + pad + (utm ? ", bron " + utm.slice(0, 30) : "") + ")" + (g ? "\n\nGesprek:\n" + g : "")
    }) }).then(function (r) { if (!r.ok) throw new Error(r.status); }).then(goed).catch(fout);
  }
  // 2-1: lukt versturen niet (storing), dan staat alles wat is ingevuld al in een mail aan ons
  function perMail(d, taak) {
    return "mailto:info@toolmatch.nl?subject=" + encodeURIComponent(w("Bericht via de chat", "Bericht via de chat", "Message from the chat")) + "&body=" + encodeURIComponent(
      (d.vraag || taak) + "\n\n" + [[w("Naam", "Naam", "Name"), d.naam], [w("Bedrijf", "Bedrijf", "Company"), d.bedrijf || naam], [w("E-mail", "E-mail", "Email"), d.email], [w("Telefoon", "Telefoon", "Phone"), d.telefoon]]
        .filter(function (r) { return r[1]; }).map(function (r) { return r[0] + ": " + r[1]; }).join("\n"));
  }
  function koppelForm(k, soort, goedTekst) {
    var f = k.querySelector("form"), fout = f.querySelector(".atc-fout"), go = f.querySelector(".atc-go"), knop = go.textContent;
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var d = lees(f), mis = !d.naam || !mailOk(d.email) || (soort === "bel" && d.telefoon.replace(/\D/g, "").length < 9) || ("vraag" in d && d.vraag.length < 3) || ("bedrijf" in d && d.bedrijf.length < 2);
      if (mis) { fout.textContent = soort === "bel" ? "Vul uw naam, telefoonnummer en e-mailadres in." : w("Vul alle velden in, met een geldig e-mailadres.", "Vul alle velden in, met een geldig e-mailadres.", "Please fill in every field, with a valid email address."); fout.hidden = false; return; }
      fout.hidden = true; go.disabled = true; go.textContent = w("Versturen...", "Versturen...", "Sending...");
      var wat = { bel: ["Terugbellen", "Terugbelverzoek"], vraag: ["Vraag aan Dave", "Vraag: " + d.vraag], site: ["Website", "Wil een website: " + d.bedrijf], tool: ["Demo tool op maat", "Wil een demo: " + d.vraag] }[soort];
      verstuur(d, wat[0], wat[1], function () {
        meet({ bel: "chat-terugbel", vraag: "chat-mail", site: "chat-aanvraag", tool: "chat-aanvraag" }[soort], soort === "vraag" ? "verstuurd" : soort);
        k.remove(); zeg("bot", goedTekst(d));
      }, function () {
        fout.innerHTML = w("Versturen lukt nu niet. Mail het naar", "Versturen lukt nu niet. Mail het naar", "Sending isn’t working right now. Please email") + ' <a href="' + perMail(d, wat[1]).replace(/&/g, "&amp;").replace(/"/g, "&quot;") + '">info@toolmatch.nl</a>' + w(", het bericht staat al klaar.", ", je bericht staat al klaar.", ". Your message is ready to send."); fout.hidden = false; go.disabled = false; go.textContent = knop; meet("chat-mislukt", soort);
      });
    });
    var n = f.querySelector("input"); if (!smal()) setTimeout(function () { try { n.focus({ preventScroll: true }); } catch (er) {} }, 60);
  }
  // vraag aan Dave per mail (Dave 11-12: bellen heeft niet zijn voorkeur); Dave antwoordt binnen één werkdag
  function mailDave(v, belWens) {
    ruimOp();
    zeg("bot", w("Dave beantwoordt uw vraag zelf, per mail binnen één werkdag." + (belWens ? " Belt u liever? Zet dan uw nummer erbij." : ""), "Dave beantwoordt je vraag zelf, per mail binnen één werkdag." + (belWens ? " Bel je liever? Zet dan je nummer in je vraag." : ""), "Dave answers your question himself, by email within one working day." + (belWens ? " Prefer a call? Add your number to your question." : "")));
    var k = blok(rond(NAAM + MAIL + vak("vraag", w("Uw vraag", "Je vraag", "Your question")), w("Verstuur naar Dave", "Verstuur naar Dave", "Send to Dave"), w("We gebruiken dit en dit gesprek alleen om uw vraag te beantwoorden.", "We gebruiken dit en dit gesprek alleen om je vraag te beantwoorden.", "We only use this and this chat to answer your question.")) +
      (alg ? "" : '<button type="button" class="atc-bel-klein" data-a="bel">Liever bellen? Plan een belafspraak</button>'));
    k.querySelector("[name=vraag]").value = String(v || "").slice(0, 600); meet("chat-mail", "open"); daveLink = true;
    koppelForm(k, "vraag", function (d) { return w("Dank u wel, " + voor(d.naam) + ". Dave mailt u binnen één werkdag op " + d.email + ".", "Dank je, " + voor(d.naam) + ". Dave mailt je binnen één werkdag op " + d.email + ".", "Thank you, " + voor(d.naam) + ". Dave will email you at " + d.email + " within one working day."); });
  }
  function aanvraag(soort) {
    if (soort === "ja") { if (naarJa()) return; return mailDave("Ik wil deze site live."); }
    ruimOp(); meet("chat-bestel-kaart", soort);
    var s = soort === "site";
    zeg("bot", s ? w("", "Goed plan. Vertel kort wat voor bedrijf je hebt. Je ziet eerst gratis een voorbeeld, daarna beslis je.", "Good plan. Tell us briefly what kind of business you have. You see a free example first, then you decide.") :
      w("Welke taak kost u te veel tijd? Binnen 48 uur heeft u een gratis demo met uw eigen voorbeeld.", "Welke taak kost je te veel tijd? Binnen 48 uur heb je een gratis demo met je eigen voorbeeld.", "Which task takes up too much of your time? You get a free demo with your own example within 48 hours."));
    var k = blok(rond(NAAM + MAIL + (s ? INP("bedrijf", "text", "", w("", "Je webadres of je bedrijf", "Your web address or business"), 1) : vak("vraag", w("Bijvoorbeeld: offertes uitwerken na een klantbezoek", "Bijvoorbeeld: offertes uitwerken na een klantbezoek", "For example: writing quotes after a customer visit"))),
      s ? w("", "Vraag je website aan", "Get your website") : w("Vraag een gratis demo aan", "Vraag een gratis demo aan", "Request a free demo"),
      w("We gebruiken dit en dit gesprek alleen voor uw aanvraag.", "We gebruiken dit en dit gesprek alleen voor je aanvraag.", "We only use this and this chat for your request.")));
    koppelForm(k, soort, function (d) { return s ? w("", "Dank je, " + voor(d.naam) + ". Dave mailt je binnen één werkdag op " + d.email + ".", "Thank you, " + voor(d.naam) + ". Dave will email you at " + d.email + " within one working day.") :
      w("Dank u wel, " + voor(d.naam) + ". Binnen 48 uur heeft u uw demo, per mail op " + d.email + ".", "Dank je, " + voor(d.naam) + ". Binnen 48 uur heb je je demo, per mail op " + d.email + ".", "Thank you, " + voor(d.naam) + ". You'll have your demo within 48 hours, by email at " + d.email + "."); });
  }
  // belafspraak: klant kiest zelf dag + tijd (vrije momenten van meten.aitoolmatch.nl/bel), afspraak komt in Daves agenda
  var DAGN = ["zondag", "maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag"], MAANDN = ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"];
  function dagTekst(d, kort) { var x = new Date(d + "T12:00:00Z"), w = DAGN[x.getUTCDay()]; return kort ? w.slice(0, 2) + " " + x.getUTCDate() + " " + MAANDN[x.getUTCMonth()].slice(0, 3) : w + " " + x.getUTCDate() + " " + MAANDN[x.getUTCMonth()]; }
  function bel() {
    var laad = dots();
    fetch(KT + "bel", { credentials: "omit", cache: "no-store" })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (j) {
        laad.remove();
        if (!j || !j.dagen || !j.dagen.length) throw new Error("leeg");
        zeg("bot", "Kies een moment dat u uitkomt. Dave belt u dan zelf, een gesprek duurt zo'n " + (j.stap || 30) + " minuten.");
        meet("chat-belplan", "open");
        planner(j);
      })
      .catch(function () { laad.remove(); terugbelForm(); meet("chat-mislukt", "belplan"); });
  }
  function terugbelForm() {
    zeg("bot", "Dave belt u graag zelf. Laat uw gegevens achter, dan neemt hij binnen één werkdag contact op.");
    var k = blok(formHtml("Bel mij terug", true));
    koppelForm(k, "bel");
  }
  function planner(j, melding) {
    var dag = j.dagen[0], tijd = "";
    var k = blok((melding ? '<div class="atc-fout" style="color:#b3261e;font-size:13px">' + e(melding) + '</div>' : "") +
      '<div class="atc-dagen" role="tablist" aria-label="Kies een dag"></div><div class="atc-tijden" aria-label="Kies een tijd"></div>' +
      '<div class="atc-plan-f" hidden><div class="atc-gekozen"></div>' + formHtml("Afspraak vastleggen", true) + '</div>');
    var dg = k.querySelector(".atc-dagen"), tj = k.querySelector(".atc-tijden"), pf = k.querySelector(".atc-plan-f");
    function toonDagen() {
      dg.innerHTML = j.dagen.map(function (x, i) { var p = dagTekst(x.d, true).split(" "); return '<button type="button" role="tab" data-i="' + i + '" class="' + (x === dag ? "on" : "") + '" aria-selected="' + (x === dag) + '"><small>' + p[0] + '</small><b>' + p[1] + '</b><small>' + p[2] + '</small></button>'; }).join("");
      tj.innerHTML = dag.t.map(function (t) { return '<button type="button" data-t="' + t + '" class="' + (t === tijd ? "on" : "") + '">' + t + '</button>'; }).join("");
    }
    toonDagen();
    dg.addEventListener("click", function (ev) { var b = ev.target.closest("button[data-i]"); if (!b) return; dag = j.dagen[+b.getAttribute("data-i")]; tijd = ""; pf.hidden = true; toonDagen(); });
    tj.addEventListener("click", function (ev) {
      var b = ev.target.closest("button[data-t]"); if (!b) return; tijd = b.getAttribute("data-t"); toonDagen();
      pf.hidden = false; k.querySelector(".atc-gekozen").textContent = "Uw keuze: " + dagTekst(dag.d) + " om " + tijd + " uur";
      var n = pf.querySelector("input[name=naam]"); if (innerWidth > 640 && n && !n.value) try { n.focus({ preventScroll: true }); } catch (er) {}
      m.scrollTop = Math.max(m.scrollTop, k.offsetTop + k.offsetHeight - m.clientHeight + 12);
    });
    var f = pf.querySelector("form"), fout = f.querySelector(".atc-fout"), go = f.querySelector(".atc-go");
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var d = {}; [].forEach.call(f.elements, function (x) { if (x.name) d[x.name] = x.value.trim(); });
      if (!tijd) return;
      if (!d.naam || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email) || d.telefoon.replace(/\D/g, "").length < 9) { fout.textContent = "Vul uw naam, telefoonnummer en e-mailadres in."; fout.hidden = false; return; }
      fout.hidden = true; go.disabled = true; go.textContent = "Vastleggen...";
      var slot = dag.d + "T" + tijd;
      var gesprek = hist.map(function (h) { return "Bezoeker: " + h.v + "\nAssistent: " + h.a; }).join("\n").slice(-1800);
      var body = {
        naam: d.naam, bedrijf: naam || slug, email: d.email, telefoon: d.telefoon, website: d.website, slot: slot,
        branche: (as && as.getAttribute("data-b")) || (site ? "website" : "aitool"),
        taak: (test ? "[TEST] " : "") + "Belafspraak " + dagTekst(dag.d) + " " + tijd + " via chat op toolmatch.nl" + location.pathname + (utm ? " (bron " + utm.slice(0, 30) + ")" : "") + (gesprek ? "\n\nGesprek:\n" + gesprek : "")
      };
      fetch(KT + "bel", { method: "POST", credentials: "omit", headers: { "Content-Type": "text/plain" }, body: JSON.stringify(body) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (x) { x.status = r.status; return x; }); })
        .then(function (x) {
          if (x.status === 409 && x.dagen && x.dagen.length) { k.remove(); meet("chat-belplan", "bezet"); j.dagen = x.dagen; return planner(j, "Dat moment is net door iemand anders gekozen. Kies een ander moment."); }
          if (!x.ok) throw new Error(x.status);
          meet("chat-belafspraak", dag.d === j.dagen[0].d ? "eerste-dag" : "later");
          k.remove();
          zeg("bot", "Staat genoteerd, " + d.naam.split(" ")[0] + ": " + dagTekst(dag.d) + " om " + tijd + " uur belt Dave u op " + d.telefoon + ". Komt het toch niet uit? Mail dan even naar info@toolmatch.nl.");
          var ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//ToolMatch//Belafspraak//NL", "BEGIN:VEVENT", "UID:bel-" + slot.replace(/\D/g, "") + "@toolmatch.nl",
            "DTSTAMP:" + new Date().toISOString().replace(/[-:]/g, "").slice(0, 15) + "Z", "DTSTART;TZID=Europe/Amsterdam:" + slot.replace(/[-:]/g, "") + "00", "DURATION:PT" + (x.duur || 30) + "M",
            "SUMMARY:Belafspraak met Dave (ToolMatch)", "DESCRIPTION:Dave belt u op " + d.telefoon.replace(/[,;\\]/g, " ") + ".", "END:VEVENT", "END:VCALENDAR"].join("\r\n");
          var a = blok('<a class="atc-go atc-licht" download="belafspraak-toolmatch.ics">Zet in mijn agenda</a>').querySelector("a");
          a.href = "data:text/calendar;charset=utf-8," + encodeURIComponent(ics);
          a.addEventListener("click", function () { meet("chat-belplan", "agenda"); });
        })
        .catch(function () { fout.textContent = "Vastleggen lukte niet. Probeer het zo nog eens, of mail naar info@toolmatch.nl."; fout.hidden = false; go.disabled = false; go.textContent = "Opnieuw proberen"; meet("chat-mislukt", "belafspraak"); });
    });
  }
  function formHtml(knop) { // belafspraak (alleen voorbeeldpagina's)
    return rond(NAAM + INP("telefoon", "tel", "tel", "Telefoonnummer", 1) + MAIL, knop, "We gebruiken dit alleen om contact op te nemen.");
  }

  // ---------- vraag en antwoord
  var BEL = /\b(bel|bellen|terugbellen|telefonisch|spreken|call me|speak to|talk to)\b/i, NUMMER = /\b(wat is|hebben jullie|heb je|heeft u|what is|what's|do you have).{0,24}(telefoonnummer|06|phone number)/i;
  function invoer(t) {
    var vorige = hist.length ? hist[hist.length - 1].v : "", ts = themas(t);
    // vervolgvraag: ook het onderwerp van de vorige vraag, bijvoorbeeld "En als jullie ook mijn website maken?"
    if (t.length < 60 && (!ts.length || /^(en|maar|dan|and|but|then|what if|wat als|als)\b/i.test(t))) ts = ts.concat(themas(vorige).filter(function (x) { return ts.indexOf(x) < 0; }));
    if (!ts.length) ts = [paginaThema];
    var vr = "\n\n" + (en ? "Visitor's question: " : "Vraag van de bezoeker: ") + t + (en ? "\n(Write real prices such as $49, never square brackets or fill-in fields. Answer only what is asked, without sales talk.)" : alg ? "\n(De bezoeker gebruikt je en jij. Antwoord met je, jij en jouw, niet met u.)" : "");
    var h = hist.slice(-2).map(function (x) { return (en ? "Visitor: " : "Bezoeker: ") + x.v.slice(0, 140) + (en ? "\nAssistant: " : "\nAssistent: ") + x.a.slice(0, 220); }).join("\n");
    if (h) h = "\n\n" + (en ? "Earlier messages:\n" : "Eerdere berichten:\n") + h;
    // eerst de kennis bij de vraag, dan die van de pagina zelf als er nog plek is, dan het vorige bericht
    if (ts.indexOf(paginaThema) < 0) ts.push(paginaThema);
    var ruimte = 2780 - vr.length, d = KEN.basis;
    ts.forEach(function (x) { if (KEN[x] && d.length + KEN[x].length < ruimte - Math.min(h.length, 260)) d += "\n" + KEN[x]; });
    if (d.length + h.length > ruimte) h = h.slice(0, Math.max(0, ruimte - d.length));
    return (d.slice(0, ruimte) + h + vr);
  }
  // de AI antwoordt meestal in 1 à 2 s, maar soms pas na 20 s: na 5 s vragen we het nog een keer en telt het eerste antwoord
  function haal(body) {
    return new Promise(function (ja, nee) {
      var open = 0, klaar = false, een = function () {
        open++;
        fetch(API, { method: "POST", credentials: "omit", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) }).then(function (r) { return r.json(); })
          .then(function (r) { if (r && (r.ok || r.fout === "limiet" || r.fout === "onderwerp")) { klaar = true; clearTimeout(t2); ja(r); } else throw new Error("fout"); })
          .catch(function (er) { if (!--open && !klaar) { klaar = true; clearTimeout(t2); nee(er); } });
      };
      var t2 = setTimeout(function () { if (!klaar) een(); }, 5000);
      setTimeout(function () { if (!klaar) { klaar = true; nee(new Error("timeout")); } }, 30000);
      een();
    });
  }
  function vraag(t) {
    t = String(t || "").trim().slice(0, 400);
    if (!t || bezig) return;
    inp.value = ""; inp.style.height = "38px"; ruimOp(); zeg("ik", t);
    var ts = themas(t);
    meet("chat-vraag", ts[0] || (BESTEL.test(t) ? "bestellen" : PRIJS.test(t) ? "prijs" : "overig"));
    // wie zegt dat hij wil bestellen, krijgt meteen het formulier
    if (/^(ja|yes|ik wil|ik zou|graag|i want|i'd like)\b/i.test(t) && BESTEL.test(t) && !/\?/.test(t)) {
      var th = ts.filter(function (x) { return KNOP[x] || x === "site"; })[0] || paginaThema;
      onthoud(t, "(formulier getoond)");
      if (!alg) return aanvraag(site ? "ja" : "tool");
      return th === "site" ? aanvraag("site") : th === "tool" ? aanvraag("tool") : mailDave(t);
    }
    if (NUMMER.test(t) || BEL.test(t) && /\b(mij|me|ons|dave|jullie|iemand|you|someone)\b/i.test(t) && ts.indexOf("telefoon") < 0) { onthoud(t, "(formulier getoond)"); return alg ? mailDave(t, true) : bel(); }
    if (/garantie|geld terug|geld-terug|niet goed,? geld|money.?back|refund|guarantee/i.test(t) && !(ts.indexOf("vindbaar") > -1 || /google|\b(plek|positie|spot|rank\w*)\b/i.test(t))) { onthoud(t, GARANTIE); zeg("bot", GARANTIE); return; }
    bezig = true; sendBtn.disabled = true;
    var d = dots(), body = { modus: "chat", invoer: invoer(t), pagina: pad, bron: ("chat-" + utm).slice(0, 60), test: test ? 1 : 0, branche: "chat-popup" };
    if (en) body.taal = "en";
    var tm = setTimeout(function () { if (d.parentNode) { d.className = "atc-b bot"; d.textContent = w("Een moment, ik zoek het op.", "Een moment, ik zoek het op.", "One moment, I'm looking it up."); } }, 6000);
    haal(body)
      .then(function (r) {
        if (d.parentNode) d.remove();
        if (!m) { if (r && r.ok && r.tekst) onthoud(t, schoon(r.tekst, t).tekst); return; } // intussen gesloten: antwoord staat klaar bij heropenen
        if (r && r.ok && r.tekst) {
          if (!/\[(?!(company )?name\]|naam)[^\]]*\]/i.test(r.tekst)) return antwoord(t, String(r.tekst));
          d = dots();
          return haal(body).then(function (r2) { if (d.parentNode) d.remove(); if (m) antwoord(t, String((r2 && r2.ok && r2.tekst) || r.tekst)); }); // invulvelden: nog één keer proberen
        }
        if (r && r.fout === "limiet") { meet("chat-mislukt", "limiet"); return mailDave(t); }
        if (r && r.fout === "onderwerp") return antwoord(t, "");
        throw new Error("fout");
      })
      .catch(function (er) {
        if (d.parentNode) d.remove();
        meet("chat-mislukt", er && er.message === "timeout" ? "timeout" : "netwerk");
        if (m) { zeg("bot", w("Het lukt me nu even niet om te antwoorden.", "Het lukt me nu even niet om te antwoorden.", "I can't answer right now.")); mailDave(t); }
      })
      .then(function () { clearTimeout(tm); bezig = false; if (sendBtn) sendBtn.disabled = false; });
  }

  // antwoord opschonen; weet de AI het niet, dan een eerlijke vaste zin met de weg naar Dave
  var WEETNIET = w("Dat weet ik niet zeker. Dave wel: stuur hem uw vraag, dan heeft u binnen één werkdag antwoord.", "Dat weet ik niet zeker. Dave wel: stuur hem je vraag, dan heb je binnen één werkdag antwoord.", "I'm not sure about that. Send Dave your question and you'll hear back within one working day.");
  var BUITEN = w("Daar kan ik u niet mee helpen. Ik beantwoord vragen over websites en AI-tools van ToolMatch.", "Daar kan ik je niet mee helpen. Ik beantwoord vragen over websites en AI-tools van ToolMatch.", "I can't help with that. I answer questions about websites and AI tools from ToolMatch.");
  function schoon(a, t) {
    var onb = false, buiten = false, rest = String(a).replace(/\*\*/g, "").replace(/(\d[\d.]*(?:,\d\d)?) euro\b/g, "€$1").replace(/\s*\((de bezoeker|antwoord met|write real)[^)]*\)/gi, "").replace(/\[company name\]|\[naam bedrijf\]|\[bedrijf\]/gi, "ToolMatch").replace(/\[name\]|\[naam\]/gi, "Dave").trim().replace(/([.!?])\s+/g, "$1\u0001").split("\u0001").filter(function (z) {
      if (/\[[^\]]*\]/.test(z)) { onb = true; return false; } // invulveld in plaats van een antwoord: nooit tonen
      if (/weet ik (het )?niet( zeker)?|niet (met )?zeker|contact op(nemen)? (via|met)|neem .{0,20}contact op|contact us|(komt|kom) (hier|daar|er)?.{0,40}op terug|persoonlijk op terug|staat niet in|not sure about that|get back to you|contactpagina|contact page/i.test(z)) { onb = true; return false; }
      if (/alleen vragen|only answer questions|only help with questions/i.test(z)) { buiten = true; return false; }
      return !/(heb je|heeft u|hebt u|do you have) (verder )?(nog )?(andere |any )?(other )?(vragen|questions)|laat het (me|ons|gerust) weten|let me know if|(any|have) (further|other|more) questions|for more (details|information)|contact you (personally|with|about|regarding)|(will )?be in touch|contact met ons op/i.test(z);
    }).join(" ").trim();
    if (rest.length >= 40) return { tekst: rest, onbekend: false };
    if (rest.length >= 12 && !onb) return { tekst: rest, onbekend: false };
    return buiten && !onb && !themas(t).length && !PRIJS.test(t) ? { tekst: BUITEN, onbekend: false } : { tekst: WEETNIET, onbekend: true };
  }
  function antwoord(t, a) {
    var s = schoon(a, t), b = s.onbekend ? null : knopVoor(t);
    onthoud(t, s.tekst); zeg("bot", s.tekst);
    var html = "";
    if (s.onbekend) { html = '<button type="button" class="atc-go" data-a="mail">' + w("Stuur uw vraag naar Dave", "Stuur je vraag naar Dave", "Send your question to Dave") + "</button>"; meet("chat-weetniet", themas(t)[0] || "overig"); }
    else if (b) html = b.h ? '<a class="atc-go" href="' + b.h + '" data-n="' + b.n + '">' + b.t + "</a>" : '<button type="button" class="atc-go" data-f="' + b.f + '" data-n="' + b.n + '">' + b.t + "</button>";
    if (html) { var k = document.createElement("div"); k.className = "atc-stap"; k.innerHTML = html; m.appendChild(k); }
    if (!s.onbekend && !daveLink) { daveLink = true; var l = document.createElement("button"); l.type = "button"; l.className = "atc-bel-klein"; l.setAttribute("data-a", "mail"); l.textContent = w("Liever antwoord van Dave zelf?", "Liever antwoord van Dave zelf?", "Rather hear from Dave himself?"); m.appendChild(l); }
    m.scrollTop = m.scrollHeight;
  }

  root.addEventListener("click", function (ev) {
    var t = ev.target, x;
    if (t.closest(".atc-x")) return sluit();
    if (t.closest(".atc-knop,.atc-mv") || (smal() && t.closest(".atc-t"))) { paneel(); inp.focus({ preventScroll: true }); return; }
    if ((x = t.closest("a[data-n]"))) { meet("chat-stap", x.getAttribute("data-n")); if (x.pathname === pad) terug(); return; }
    if ((x = t.closest("button[data-f]"))) { meet("chat-stap", x.getAttribute("data-n")); return aanvraag(x.getAttribute("data-f")); }
    if ((x = t.closest("button[data-a]"))) {
      if (x.getAttribute("data-a") === "bel") { meet("chat-chip", "bel"); return bel(); }
      meet("chat-chip", "mail"); mailDave(hist.length ? hist[hist.length - 1].v : "");
    }
  });
  root.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && !root.classList.contains("klein")) sluit(); });

  window.__atmChatToon = teaser; // testhaak
  // kleine knop meteen; de uitnodiging één keer: 5 s na laden (gewone pagina's 12 s), na de cookiemelding en nooit terwijl iemand een formulier invult
  var start = Date.now();
  var typt = function () { var a = document.activeElement; return !!a && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName) && !root.contains(a); };
  // homepage: het veld voor je websiteadres gaat voor; pas uitnodigen als dat uit beeld is
  var hoofdveld = function () { var f = alg && document.querySelector("form#voorbeeld,form#example,form.hd"), r = f && f.getBoundingClientRect(); return !!r && r.height > 0 && r.bottom > 60 && r.top < innerHeight; };
  var wacht = function () {
    var t = Date.now() - start, c = cons(), vrij = !c || t >= (alg ? 25000 : 15000);
    if (!root.parentNode && (!c || naast(c) || t >= 8000)) klein();
    if (root.parentNode && get(KEY) === "dicht") return;
    if (root.parentNode && vrij && t >= (alg ? 12000 : 5000) && !typt() && !hoofdveld()) return teaser();
    setTimeout(wacht, 500);
  };
  setTimeout(wacht, 1000);
})();
