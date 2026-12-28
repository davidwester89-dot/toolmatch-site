#!/usr/bin/env python3
"""Maakt per branche een voorbeeldwebsite: /website-voorbeeld/<branche>/ en /en/website-example/<branch>/.
Ze laten op de branchepagina's zien hoe een site van ToolMatch eruitziet en staan op noindex. Geen echte bedrijven:
de naam is altijd "Jouw Bakkerij" en zo verder, er staan geen beoordelingen, adressen of telefoonnummers op.
Teksten staan in scripts/data/voorbeeldsites.json, foto's in media/branche/. Draaien:
    python3 scripts/voorbeeldsites.py
    node scripts/voorbeeldsites_foto.cjs      (schermafbeeldingen voor de laptop en telefoon op de branchepagina's)"""
import html, json
from pathlib import Path

WORTEL = Path(__file__).resolve().parent.parent
SITES = json.loads((WORTEL / "scripts/data/voorbeeldsites.json").read_text(encoding="utf8"))
CSS_V = "2"
WOORD = {
    "nl": dict(html="nl", contact="Contact", over="Over ons", diensten="Wat we doen", meer="Bekijk het aanbod", slot="Stuur een bericht",
               naam="Naam", mail="E-mail", vraag="Waar kunnen we je mee helpen?", stuur="Verstuur", open="Openingstijden en prijzen",
               balk="Voorbeeldsite van ToolMatch.<span> De jouwe krijgt je eigen teksten en foto's.</span>", komt="Zo komt een aanvraag bij jou binnen", maak="Maak je eigen site", titel="voorbeeldwebsite", maaklink="/website-maken/"),
    "en": dict(html="en", contact="Contact", over="About us", diensten="What we do", meer="See what we offer", slot="Send a message",
               naam="Name", mail="Email", vraag="How can we help?", stuur="Send", open="Hours and prices",
               balk="Example site by ToolMatch.<span> Yours gets your own copy and photos.</span>", komt="This is how a request reaches you", maak="Make your own site", titel="example website", maaklink="/en/website-builder/"),
}
FONTS = {"fraunces": ("Fraunces", 600), "dmserif": ("DM Serif Display", 400), "manrope": ("Manrope", 800), "archivo": ("Archivo", 800), "inter": ("Inter", 600)}

e = html.escape

def foto(naam, klas="", eerst=False, alt=""):
    laden = 'fetchpriority="high"' if eerst else 'loading="lazy"'
    if naam.startswith("/"):
        return f'<img src="{naam}" width="800" height="800" alt="{e(alt)}" {laden} decoding="async"{klas and f" class={klas}"}>'
    return (f'<img src="/media/branche/{naam}-800.webp" srcset="/media/branche/{naam}-800.webp 800w, /media/branche/{naam}-1600.webp 1600w" '
            f'sizes="{"100vw" if eerst else "(max-width:760px) 100vw, 560px"}" width="1600" height="900" alt="{e(alt)}" {laden} decoding="async"{klas and f" class={klas}"}>')

def pagina(s, taal):
    t, w = s[taal], WOORD[taal]
    font, gewicht = FONTS[s["font"]]
    f = s["fotos"]
    menu = "".join(f'<a href="#{a}">{e(b)}</a>' for a, b in (("aanbod", t["menu"]), ("over", w["over"]), ("contact", w["contact"])))
    kaarten = "".join(f'<li>{foto(f[i + 1], alt=k)}<h3>{e(k)}</h3><p>{e(p)}</p></li>' for i, (k, p) in enumerate(t["diensten"]))
    lijst = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in t["lijst"])
    stijl = f'--kleur:{s["kleur"]};--donker:{s["donker"]};--licht:{s["licht"]};--opkleur:{s.get("opkleur", "#fff")};--kop:"{font}";--kg:{gewicht}'
    bron = f'?utm_source=voorbeeldsite-{s[taal]["slug"]}'
    return f'''<!DOCTYPE html>
<html lang="{w["html"]}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t["naam"])}: {w["titel"]} | ToolMatch</title>
<meta name="description" content="{e(t["sub"])}">
<meta name="robots" content="noindex,follow">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/website-voorbeeld/site.css?v={CSS_V}">
</head><body class="vorm-{s["vorm"]} f-{s["font"]}" style='{stijl}'>
<header class="k"><a class="naam" href="#top"><i>{e(t["naam"].split()[-1][0])}</i>{e(t["naam"])}</a><nav>{menu}</nav><a class="knop" href="#contact">{e(t["knop"])}</a></header>
<main id="top">
<section class="kop">{foto(f[0], "groot", True, t["kop"])}<div class="kop-t"><h1>{e(t["kop"])}</h1><p>{e(t["sub"])}</p><p class="rij"><a class="knop" href="#contact">{e(t["knop"])}</a>{"" if s["vorm"] == "w" else f'<a class="knop stil" href="#aanbod">{w["meer"]}</a>'}</p></div></section>
<section class="blok" id="aanbod"><h2>{e(t["dkop"])}</h2><ul class="kaarten">{kaarten}</ul></section>
<section class="over" id="over"><div class="over-in">{foto(f[-1], alt=t["okop"])}<div><h2>{e(t["okop"])}</h2><p>{e(t["over"])}</p></div></div></section>
<section class="blok lijst"><h2>{e(t["lkop"])}</h2><dl>{lijst}</dl></section>
<section class="slot" id="contact"><div><h2>{e(t["skop"])}</h2><p>{e(t["slot"])}</p></div><form onsubmit="return false" aria-label="{w["slot"]}"><label>{w["naam"]}<input autocomplete="off"></label><label>{w["mail"]}<input type="email" autocomplete="off"></label><label>{w["vraag"]}<textarea rows="3"></textarea></label><button class="knop" type="button" onclick="this.textContent='{w["komt"]}'">{w["stuur"]}</button></form></section>
</main>
<aside class="tmbalk"><p>{w["balk"]}</p><a href="{w["maaklink"]}{bron}">{w["maak"]}</a></aside>
<script src="/meet.js" defer></script>
</body></html>
'''

def main():
    for s in SITES:
        for taal, map_ in (("nl", "website-voorbeeld"), ("en", "en/website-example")):
            p = WORTEL / map_ / s[taal]["slug"] / "index.html"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(pagina(s, taal), encoding="utf8")
    print("voorbeeldsites:", len(SITES) * 2)

if __name__ == "__main__":
    main()
