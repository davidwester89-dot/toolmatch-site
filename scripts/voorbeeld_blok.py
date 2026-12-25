#!/usr/bin/env python3
"""Voorbeeldblok 'van notitie naar resultaat' op branchepagina's + /voorbeeldbibliotheek/ (Dave 18-12-2026).
De uitvoer in scripts/data/demo-uitvoer.json is ECHTE uitvoer van de gratis demo (tool.aitoolmatch.nl) op de
verzonnen voorbeeldinvoer uit demo.js. Niets handmatig herschrijven: nieuwe voorbeelden opnieuw door de demo halen.
Draai vanuit repo-root, na scripts/prijzen_pagina.py (de bibliotheek gebruikt de schil van de prijspagina)."""
import json, re, os, html
UIT = json.load(open("scripts/data/demo-uitvoer.json", encoding="utf8"))
M = "<!--voorbeeldblok-1-->"
# sleutel: (pagina, soort, kop links, kop rechts, invoer, opmerking)
VB = {
 "installateur": ("ai-voor-installateurs", "Offerte", "Installateur", "Fam. Jansen, Arnhem. Hybride warmtepomp 5 kW plaatsen, 1 dag met 2 man. Thermostaat vervangen. Warmtepomp € 3.480, thermostaat € 210, uurtarief € 60.", "De tool rekent de arbeid zelf uit: 2 man, 1 dag, jouw uurtarief."),
 "aannemer": ("ai-voor-aannemers", "Offerte", "Aannemer", "Dhr. de Boer, Breda. Uitbouw achterzijde 3x4 m, fundering, kozijnen met schuifpui, plat dak met bitumen. Doorlooptijd 4 weken. Schuifpui € 4.200.", "Geen prijs opgegeven? Dan verzint de tool er geen en laat hij het veld open."),
 "schoonmaak": ("ai-voor-schoonmaakbedrijven", "Offerte", "Schoonmaakbedrijf", "Kantoor Bakker Advies, 320 m², 2x per week schoonmaken: werkplekken, 2 toiletten en pantry. Per maand 20 uur à € 34 excl. btw. Ramen 1x per maand € 85.", "Uren en tarief worden opgeteld tot een maandbedrag."),
 "webshop": ("ai-voor-webshops", "Antwoord op klantmail", "Webshop", "Hoi, ik heb vorige week een bank besteld (order 10482) maar nog niets gehoord over de levering. Kunnen jullie laten weten wanneer hij komt? Groet, Sanne", "Zonder koppeling belooft de tool geen leverdatum. Met een koppeling zoekt hij de bestelling op."),
 "horeca": ("ai-voor-horeca", "Antwoord op aanvraag", "Restaurant", "Goedemiddag, wij willen op vrijdag 19 december met 24 collega's komen eten voor onze kerstborrel, rond 18:30. Hebben jullie een menu voor groepen en kan er iemand vegetarisch eten? Groet, Linda", "De demo kent je menukaart niet. Je eigen tool wel."),
 "garage": ("ai-voor-autobedrijven", "Advertentietekst", "Autobedrijf", "Volkswagen Golf 1.5 TSI Life, 2021, 48.000 km, benzine, automaat, adaptieve cruise control, Apple CarPlay, parkeersensoren voor en achter, dealeronderhouden, 1e eigenaar.", "Alleen de kenmerken die jij opgeeft, komen in de tekst."),
 "makelaar": ("ai-voor-makelaars", "Woningtekst", "Makelaar", "Tussenwoning 1985, 112 m², energielabel A, 3 slaapkamers, zonnepanelen, tuin op het zuiden, nieuwe keuken 2023, rustige straat in Houten.", "Lange tekst en korte teaser in één keer."),
}
CSS = ("<style>.vbk{margin:26px 0 10px}.vbk-g{display:grid;grid-template-columns:1fr auto 1.25fr;gap:14px;align-items:stretch}"
       ".vbk-in,.vbk-uit{border-radius:18px;padding:18px 18px 16px;text-align:left}"
       ".vbk-in{background:#121315;color:#e9efe9}.vbk-uit{background:#fff;border:1px solid var(--line2,#dfe5e1);box-shadow:0 8px 28px rgba(18,19,21,.07)}"
       ".vbk b.k{display:block;font-size:12px;letter-spacing:.07em;text-transform:uppercase;margin:0 0 10px}.vbk-in b.k{color:#5be07a}.vbk-uit b.k{color:var(--g-txt,#1d7a3a)}"
       ".doc .vbk-in p{margin:0;font-size:15.5px;line-height:1.55;color:#e9efe9}.vbk-in{align-self:center}.vbk-uit pre{margin:0;white-space:pre-wrap;font:inherit;font-size:14.5px;line-height:1.5;color:#2d3748}"
       ".vbk-pijl{align-self:center;width:44px;height:44px;border-radius:50%;background:var(--g,#5be07a);color:#0b1a10;display:grid;place-items:center;font-size:22px;font-weight:800}"
       ".vbk-noot{margin:12px 0 0;font-size:14.5px;color:var(--mut,#5f6b63)}.vbk-noot strong{color:var(--txt,#121315)}"
       ".vbk-cta{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0 0}"
       ".vbk-site{display:flex;gap:8px;flex-wrap:wrap;margin:16px 0 0;padding:14px;background:#f1f6f2;border-radius:14px;align-items:center}.vbk-site label{flex:1 1 100%;font-weight:700;margin:0}.vbk-site input[type=text]{flex:1 1 180px;min-width:0;padding:11px 13px;border:1px solid var(--line2,#cfd8d2);border-radius:10px;font:inherit;background:#fff}.vbk-site button{padding:11px 16px;border:0;border-radius:10px;background:var(--g,#5be07a);color:#0b1a10;font:inherit;font-weight:700;cursor:pointer}"
       "@media(max-width:760px){.vbk-g{grid-template-columns:1fr}.vbk-pijl{justify-self:center;transform:rotate(90deg)}}</style>")

def kaart(k, kop=True, site=False):
    pag, soort, wie, invoer, opm = VB[k]
    e = html.escape
    s = (f'<div class="vbk-g"><div class="vbk-in"><b class="k">Jouw notitie</b><p>{e(invoer)}</p></div>'
         f'<div class="vbk-pijl" aria-hidden="true">→</div>'
         f'<div class="vbk-uit"><b class="k">{soort}, klaar om te versturen</b><pre>{e(UIT[k])}</pre></div></div>'
         f'<p class="vbk-noot"><strong>{opm}</strong> Echte uitvoer van onze gratis demo, met een verzonnen voorbeeld.</p>')
    if site:
        s += (f'<div class="vbk-cta"><a class="btn" href="/gratis-ai-tool-proberen/?vb={k}">Probeer met je eigen notitie</a><a class="btn ghost" href="/voorbeeldbibliotheek/">Meer voorbeelden</a></div>'
              f'<form class="vbk-site" action="/demo/" method="get"><label for="vbk-u">Of plak je website en zie je nieuwe site met deze tool erin</label>'
              f'<input type="text" id="vbk-u" name="u" inputmode="url" autocomplete="url" placeholder="jouwbedrijf.nl" required><input type="hidden" name="utm_source" value="branche-{k}"><button type="submit">Maak mijn voorbeeld</button></form>')
    return s

def branche():
    for k, (pag, soort, wie, invoer, opm) in VB.items():
        fn = pag + "/index.html"; s = open(fn, encoding="utf8").read()
        if M in s: s = re.sub(re.escape(M) + r".*?<!--/voorbeeldblok-->\n", "", s, flags=re.S)
        anker = '  <div class="lp">'
        if anker not in s: print('overgeslagen (eigen voorbeeld op de pagina)', fn); continue
        blok = f'{M}<section class="vbk">{CSS}<h2 style="margin-top:6px">Van notitie naar {soort.lower()}</h2>{kaart(k, site=True)}</section><!--/voorbeeldblok-->\n'
        s = s.replace(anker, blok + anker, 1)
        open(fn, "w", encoding="utf8").write(s); print("blok", fn)

def bibliotheek():
    s = open("prijzen/index.html", encoding="utf8").read()
    B = "https://toolmatch.nl"; url = B + "/voorbeeldbibliotheek/"
    title = "Voorbeeldbibliotheek: uitvoer van de AI-tool | ToolMatch"
    desc = "Bekijk echte uitvoer van de AI-tool: offertes voor installateur en aannemer, klantmails en woningteksten. Elke keer met de notitie waar het mee begon."
    for pat, val in ((r"<title>.*?</title>", f"<title>{title}</title>"), (r'(<meta name="description" content=")[^"]*', r"\g<1>" + desc),
                     (r'(<link rel="canonical" href=")[^"]*', r"\g<1>" + url), (r'(<meta property="og:url" content=")[^"]*', r"\g<1>" + url),
                     (r'(<meta property="og:title" content=")[^"]*', r"\g<1>Voorbeeldbibliotheek ToolMatch"), (r'(<meta property="og:description" content=")[^"]*', r"\g<1>" + desc),
                     (r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', "")):
        s = re.sub(pat, val, s, count=0 if "alternate" in pat else 1)
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "CollectionPage", "name": title, "url": url, "description": desc, "inLanguage": "nl-NL"},
          {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "ToolMatch", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": "Voorbeeldbibliotheek", "item": url}]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>", s, count=1, flags=re.S)
    s = re.sub(r'(<a class="lang" href=")[^"]*', r"\g<1>/en/try-ai-free/", s, count=1)
    nav = " · ".join(f'<a href="#{k}">{VB[k][2]}</a>' for k in VB)
    delen = "".join(f'<section class="vbk" id="{k}"><h2>{VB[k][2]}: {VB[k][1].lower()}</h2>{kaart(k)}<p style="margin:10px 0 0"><a href="/gratis-ai-tool-proberen/?vb={k}">Probeer dit voorbeeld zelf →</a> · <a href="/{VB[k][0]}/">AI voor deze branche →</a></p></section>' for k in VB)
    art = (f'<article class="doc">\n  <nav class="crumbs"><a href="/">ToolMatch</a> / <span>Voorbeeldbibliotheek</span></nav>\n'
           f'  <div class="pr-hero"><h1>Voorbeeldbibliotheek</h1><p class="answer">Zo ziet het eruit. Links de notitie of mail waar het mee begint, rechts wat de tool ervan maakt. Alles hieronder is echte uitvoer van onze gratis demo, met verzonnen namen en bedragen.</p>'
           f'<div class="pr-cta"><a class="btn" href="/gratis-ai-tool-proberen/">Probeer met je eigen notitie</a><a class="btn ghost" href="/#aanvragen">Vraag een demo aan</a></div><p>{nav}</p></div>\n'
           f'  {CSS}{delen}\n'
           f'  <div class="endcta"><h2>Dit met je eigen prijslijst en toon?</h2><p>Je eigen tool kent je prijzen, je klanten en je manier van schrijven. Binnen 48 uur zie je een demo met jouw voorbeeld.</p><div class="pcta"><a class="btn" href="/#aanvragen">Vraag een demo aan</a><a class="btn ghost" href="/prijzen/">Bekijk de prijzen</a></div></div>\n</article>')
    s = re.sub(r'<article class="doc">.*?</article>', lambda m: art, s, count=1, flags=re.S)
    os.makedirs("voorbeeldbibliotheek", exist_ok=True)
    open("voorbeeldbibliotheek/index.html", "w", encoding="utf8").write(s); print("ok /voorbeeldbibliotheek/")

if __name__ == "__main__":
    branche(); bibliotheek()
