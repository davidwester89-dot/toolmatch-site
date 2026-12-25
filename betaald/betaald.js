// Stand van een betaling na terugkomst van Mollie. Vraagt de status op bij Worker atm-betaal.
(() => {
  const q = new URLSearchParams(location.search), o = q.get("o") || "", s = q.get("s") || "", $ = id => document.getElementById(id);
  const EN = document.documentElement.lang === "en";
  const zet = (kop, tekst) => { $("bd-kop").textContent = kop; $("bd-tekst").textContent = tekst; };
  const mail = EN ? " Questions? Email us at info@toolmatch.nl." : " Vragen? Mail ons op info@toolmatch.nl.";
  const fout = EN ? ["This payment link isn't valid", "Please use the button in your email or the link on your invoice."] : ["Deze betaallink klopt niet", "Gebruik de knop uit je bestelmail of de link in je factuur."];
  if (s === "onbekend" || !/^[0-9a-f]{32}$/.test(o)) { zet(fout[0], fout[1] + mail); return; }
  // bedrag in de valuta van de factuur (de AI-assistent kan in dollars), Nederlandse opmaak alleen voor euro op de Nederlandse pagina
  const geld = (b, v) => { const n = Number(b).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); return v === "USD" ? "$" + n : v === "GBP" ? "£" + n : EN ? "€" + n : "€ " + String(b).replace(".", ",").replace(/\B(?=(\d{3})+(?!\d))/g, "."); };
  const opnieuw = () => { $("bd-link").href = EN ? "https://betalen.aitoolmatch.nl/betaal/" + o : "/betalen/?o=" + o; $("bd-opnieuw").hidden = false; };
  let keer = 0;
  const kijk = async () => {
    keer++;
    try {
      const r = await fetch("https://betalen.aitoolmatch.nl/status/" + o, {credentials: "omit", cache: "no-store"}), j = await r.json();
      if (!j.ok) { zet(fout[0], fout[1] + mail); return; }
      const ass = j.product === "assistent", metBtw = j.btw !== false;
      $("bd-nr").textContent = (EN ? "Invoice " : ass ? "Factuur " : "Bestelling ") + j.ordernr; $("bd-bedrag").textContent = geld(j.bedrag, j.valuta) + (metBtw ? (EN ? " incl. VAT" : " incl. btw") : ""); $("bd-kaart").hidden = false;
      $("bd-pdf").href = "https://post.aitoolmatch.nl/bestelling/factuur/" + o; $("bd-factuur").hidden = false;
      if (j.status === "betaald") {
        if (EN) { zet("Thank you, your payment is in", "Your AI assistant keeps working as usual."); $("bd-verder").hidden = false; $("bd-opnieuw").hidden = true; fetch("https://post.aitoolmatch.nl/bestelling/betaald", {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: "{}", keepalive: true}).catch(() => {}); if (window.ktKlik) ktKlik("bestelling-betaald", "aitoolmatch.nl/en/paid/", ""); return; }
        zet("Bedankt, je betaling is binnen", ass ? "Je AI-assistent blijft gewoon voor je werken." : "We gaan voor je aan de slag."); $("bd-verder").hidden = false; $("bd-opnieuw").hidden = true;
        if (ass) $("bd-verder").textContent = "Je krijgt een bevestiging per mail.";
        // 12-12 klant werft klant: eigen deellink (code = ordernummer), allebei een maand gratis
        try {
          const link = "https://toolmatch.nl/?via=" + encodeURIComponent(j.ordernr), tekst = "Ik werk met ToolMatch. Via deze link krijg je je eerste maand gratis: " + link;
          $("bd-deellink").value = link; $("bd-deel").hidden = false;
          $("bd-wa").href = "https://wa.me/?text=" + encodeURIComponent(tekst);
          $("bd-mail").href = "mailto:?subject=" + encodeURIComponent("Een maand gratis bij ToolMatch") + "&body=" + encodeURIComponent(tekst);
          $("bd-kopieer").addEventListener("click", () => { (navigator.clipboard ? navigator.clipboard.writeText(link) : Promise.reject()).catch(() => { $("bd-deellink").select(); document.execCommand("copy"); }); $("bd-kopieer").textContent = "Gekopieerd"; if (window.ktKlik) ktKlik("deellink", "aitoolmatch.nl/betaald/", "kopieer"); });
          [["bd-wa", "whatsapp"], ["bd-mail", "mail"]].forEach(([id, l]) => $(id).addEventListener("click", () => { if (window.ktKlik) ktKlik("deellink", "aitoolmatch.nl/betaald/", l); }));
        } catch (e) {}
        fetch("https://post.aitoolmatch.nl/bestelling/betaald", {method: "POST", credentials: "omit", headers: {"Content-Type": "text/plain"}, body: "{}", keepalive: true}).catch(() => {});
        if (window.ktKlik) ktKlik("bestelling-betaald", "aitoolmatch.nl/betaald/", "");
        return;
      }
      if (s === "incasso" || j.incasso) { zet(EN ? "We'll collect this amount automatically" : "We schrijven dit bedrag automatisch af", (EN ? "No action needed. As soon as it's collected, your payment shows here as received." : "Je hoeft niets te doen. Zodra de afschrijving rond is, staat je betaling hier als ontvangen.") + mail); return; }
      if (s === "later") { zet(EN ? "Online payment isn't open yet" : "Online betalen staat nog niet open", (EN ? "We'll email you the payment link within one working day." : "Voor deze bestelling sturen we je de betaallink per mail, binnen één werkdag.") + mail); return; }
      if (s === "fout") { zet(EN ? "We couldn't open the payment page" : "De betaalpagina openen lukte nu niet", (EN ? "Please try again in a moment with the button below." : "Probeer het zo nog eens met de knop hieronder.") + mail); opnieuw(); return; }
      // net terug van Mollie: de melding kan een paar tellen later komen
      if (keer < 5) { zet(EN ? "Checking your payment" : "Even kijken naar je betaling", EN ? "We're waiting for confirmation from Mollie." : "We wachten op de bevestiging van Mollie."); setTimeout(kijk, 3000); return; }
      zet(EN ? "Your payment isn't complete yet" : "Je betaling is nog niet afgerond", EN ? "Didn't the payment go through? Try again with the button below." : "Lukte het betalen niet? Probeer het opnieuw met de knop hieronder."); opnieuw();
    } catch (e) { zet(EN ? "We couldn't fetch the status" : "De stand ophalen lukte nu niet", (EN ? "Please refresh the page in a minute." : "Vernieuw de pagina over een minuut.") + mail); }
  };
  kijk();
})();
