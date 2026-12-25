// Startvoorbeeld van de websitemaker: Makelaardij De Linde (fictief kantoor in Amersfoort).
// Wordt gebruikt zolang de bezoeker naam, branche en plaats van het voorbeeld laat staan en geen eigen site inleest.
(() => {
const F = n => "https://toolmatch.nl/website-maken/de-linde/" + n + ".jpg";
window.WMDeLinde = {
  naam: "Makelaardij De Linde", branche: "makelaar", plaats: "Amersfoort",
  diensten: "Verkopen, Aankopen, Verhuur, Taxaties",
  data: {
    ok: false, voorbeeld: "de-linde",
    intro: "Sinds 1998 verkopen we in Amersfoort grachtenpanden, singelwoningen en gewone gezinshuizen. Rustig, eerlijk en met kennis van elke straat.",
    cta: "Gratis waardebepaling",
    fotos: [F("hero"), F("herenhuis-kortegracht"), F("herenhuis-langegracht"), F("singelwoning-westsingel"), F("over")],
    usps: [{t: "Sinds 1998", s: "makelaar in Amersfoort"}, {t: "23 dagen", s: "gemiddeld tot verkocht"}, {t: "140 woningen", s: "per jaar verkocht"}],
    accent: "#9a7b4f",
    rating: {score: "9,6", max: 10, aantal: 214},
    dienstenRijk: [
      {naam: "Verkopen", tekst: "Een scherpe vraagprijs, mooie presentatie en een makelaar die zelf de bezichtigingen doet.",
        lang: "We beginnen met een kosteloze waardebepaling aan uw keukentafel. Daarna maken we een verkoopplan dat past bij uw woning en bij de markt in uw wijk: vraagprijs, doelgroep en het juiste moment. Een vaste fotograaf maakt foto's bij daglicht, plattegronden in 2D en 3D en een korte film. Wij doen alle bezichtigingen zelf, bellen u na elke bezichtiging en voeren de onderhandelingen tot de koopakte bij de notaris ligt.",
        prijs: "1,25% van de verkoopprijs, incl. btw. Geen opstartkosten, geen verrassingen."},
      {naam: "Aankopen", tekst: "Wij bieden met u mee en zien wat een ander mist, van fundering tot erfpacht.",
        lang: "Een huis kopen in Amersfoort vraagt om snelheid en een koel hoofd. Wij lezen de verkoopdocumentatie, gaan mee naar de bezichtiging en kijken kritisch naar bouwjaar, onderhoud, VvE en erfpacht. U krijgt van ons een onderbouwd biedadvies en wij voeren de onderhandeling. Tot en met de sleuteloverdracht blijft u één vast aanspreekpunt houden.",
        prijs: "Vast bedrag van € 2.950, incl. btw. Pas te betalen als u de woning koopt."},
      {naam: "Verhuur", tekst: "Huurders gezocht, gescreend en goed begeleid, zonder zorgen voor u als verhuurder.",
        lang: "Voor particuliere verhuurders zoeken we passende huurders voor appartementen en woonhuizen in Amersfoort en omgeving. We screenen op inkomen en referenties, stellen een huurovereenkomst op volgens het actuele huurrecht en maken een uitgebreid opnamerapport met foto's. Op verzoek verzorgen we ook het beheer.",
        prijs: "Eén maand kale huur, incl. btw."},
      {naam: "Taxaties", tekst: "Gevalideerde taxatie voor hypotheek, erfenis of scheiding, binnen vijf werkdagen.",
        lang: "Onze register-taxateurs maken taxatierapporten die door alle geldverstrekkers worden geaccepteerd. Voor de aankoop of oversluiting van uw hypotheek, bij een erfenis, scheiding of voor de Belastingdienst. We komen binnen drie werkdagen langs en het rapport ligt meestal binnen vijf werkdagen klaar.",
        prijs: "Vanaf € 695, incl. btw en validatie."}
    ],
    aanbod: [
      {foto: F("herenhuis-kortegracht"), titel: "Statig herenhuis aan de gracht", wijk: "Binnenstad", prijs: "€ 1.295.000 k.k.", kenm: ["248 m²", "8 kamers", "label C"], status: "Nieuw"},
      {foto: F("herenhuis-langegracht"), titel: "Herenhuis uit 1890", wijk: "Binnenstad", prijs: "€ 895.000 k.k.", kenm: ["186 m²", "6 kamers", "label D"], status: ""},
      {foto: F("singelwoning-westsingel"), titel: "Karakteristieke singelwoning", wijk: "Westsingel", prijs: "€ 749.000 k.k.", kenm: ["152 m²", "5 kamers", "label C"], status: "Onder bod"},
      {foto: F("woning-zuidsingel"), titel: "Woning met tuin aan het water", wijk: "Zuidsingel", prijs: "€ 675.000 k.k.", kenm: ["134 m²", "5 kamers", "label B"], status: ""},
      {foto: F("grachtenpand-kortegracht"), titel: "Grachtenpand met twee woonlagen", wijk: "Kortegracht", prijs: "€ 549.000 k.k.", kenm: ["118 m²", "4 kamers", "label C"], status: "Nieuw"},
      {foto: F("bovenwoning-kortegracht"), titel: "Bovenwoning met uitzicht op de gracht", wijk: "Kortegracht", prijs: "€ 1.650 per maand", kenm: ["78 m²", "3 kamers", "label B"], status: "Te huur"}
    ],
    over: "Makelaardij De Linde is een zelfstandig kantoor in de binnenstad van Amersfoort. Met vijf mensen verkopen we zo'n 140 woningen per jaar, van monumentale grachtenpanden tot jaren-dertigwoningen in het Bergkwartier en appartementen in Vathorst. We werken bewust klein: u spreekt van begin tot eind dezelfde makelaar, die uw woning en uw buurt echt kent.",
    overFoto: F("over"),
    werkwijze: [
      {t: "Kennismaken", s: "Een gesprek bij u thuis, zonder kosten. We kijken naar de woning en naar uw plannen."},
      {t: "Waarde en plan", s: "Binnen twee dagen een onderbouwde vraagprijs en een verkoopplan op papier."},
      {t: "Presentatie", s: "Foto's, plattegronden en film, online op Funda en bij onze zoekers."},
      {t: "Tot de sleutel", s: "Bezichtigingen, onderhandeling en notaris. Wij houden u elke stap op de hoogte."}
    ],
    werkFoto: F("werkwijze"),
    team: [
      {naam: "Marieke van der Linde", rol: "Oprichter, register-makelaar", tekst: "Begon het kantoor in 1998 en kent de binnenstad als geen ander."},
      {naam: "Joost Hendriks", rol: "Makelaar, register-taxateur", tekst: "Specialist in monumentale panden en jaren-dertigwoningen."},
      {naam: "Sanne de Graaf", rol: "Aankoopmakelaar", tekst: "Zoekt mee, biedt mee en houdt het hoofd koel bij overbieden."},
      {naam: "Thomas Bakker", rol: "Verhuur en beheer", tekst: "Regelt huurders, contracten en het onderhoud voor verhuurders."}
    ],
    reviews: [
      {tekst: "Marieke dacht vanaf het eerste gesprek met ons mee. Ons huis aan de Westsingel was binnen drie weken verkocht, boven de vraagprijs.", naam: "Familie Visser", wijk: "Westsingel", score: "10"},
      {tekst: "Als starters wisten we niet waar we moesten beginnen. Sanne legde alles rustig uit en bood namens ons. Na de derde bezichtiging was het raak.", naam: "Lotte en Daan", wijk: "Vathorst", score: "9,5"},
      {tekst: "Heldere taxatie voor de erfenis van mijn moeder, snel geregeld en met veel geduld voor al onze vragen.", naam: "Henk Mulder", wijk: "Bergkwartier", score: "9,5"}
    ],
    faq: [
      {v: "Wat kost een waardebepaling?", a: "Niets. De eerste waardebepaling bij u thuis is gratis en vrijblijvend. Een gevalideerde taxatie voor de bank kost vanaf € 695."},
      {v: "Hoe lang duurt het verkopen van een woning in Amersfoort?", a: "Onze woningen zijn gemiddeld binnen 23 dagen verkocht. Tel daar zo'n twee tot drie maanden bij tot de overdracht bij de notaris."},
      {v: "Moet ik betalen als mijn huis niet verkocht wordt?", a: "Nee. Wij werken op basis van no cure, no pay. U betaalt alleen de courtage als de woning verkocht is."},
      {v: "Werken jullie ook buiten Amersfoort?", a: "Ja, ook in Leusden, Hoogland, Soest, Baarn en Nijkerk. Daar kennen we de markt even goed."},
      {v: "Kan ik 's avonds of in het weekend een afspraak maken?", a: "Ja. Bezichtigingen en kennismakingsgesprekken plannen we ook op doordeweekse avonden en op zaterdag."}
    ],
    contact: {straat: "Lindehof 4", postcode: "3811 AA", plaats: "Amersfoort", telefoon: "033 123 45 67", email: "info@makelaardijdelinde.nl", open: "Ma t/m vr 9.00 tot 17.30, za 10.00 tot 14.00"},
    offerte: {menu: "Waardebepaling", kop: "Gratis waardebepaling", tekst: "Vertel kort iets over uw woning. U ziet direct of we genoeg weten, en we bellen u binnen één werkdag voor een afspraak.", knop: "Vraag waardebepaling aan", placeholder: "Bijvoorbeeld: tussenwoning uit 1935 in het Bergkwartier, 120 m², verbouwde keuken, verkopen in het voorjaar"}
  }
};
})();
