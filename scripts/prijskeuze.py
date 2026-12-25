#!/usr/bin/env python3
"""Prijsoverzicht met keuze vooraf (Dave 13-12-2026): eerst 'chatbot op je website' (AI-assistent) of 'AI-tool op maat',
daarna de pakketten. Vervangt het losse assistent-blok op home en prijspagina. Idempotent via marker.
Draai vanuit repo-root: python3 scripts/prijskeuze.py  (EN-variant: keuze_en() in scripts/en_pages.py)
LET OP (25-12-2026): niet opnieuw draaien. scripts/een_prijs.py heeft de prijsblokken daarna vervangen; een nieuwe run zet de drie pakketten terug."""
import re
M = "<!--prijskeuze-1-->"
CSS = ("<style>.pkeuze{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin:26px 0 8px}"
       ".pkeuze .pk{background:#fff;border:1px solid var(--line2,#dfe5e1);border-radius:18px;padding:24px 22px;display:flex;flex-direction:column}"
       ".pkeuze .pk-kop{font-weight:800;font-size:1.2rem;margin:0 0 6px;color:var(--txt,#121315)}"
       ".pkeuze .pk p{margin:0 0 12px}.pkeuze .pk-prijs{font-size:1.9rem;font-weight:800;line-height:1.1;margin:4px 0 2px;color:var(--txt,#121315)}"
       ".pkeuze .pk-prijs small{font-size:.9rem;font-weight:600;color:var(--mut,#5f6b63)}.pkeuze .pk-sub{font-size:14px;color:var(--mut,#5f6b63)}"
       ".pkeuze form{display:flex;gap:8px;flex-wrap:wrap;margin-top:auto}.pkeuze input{flex:1 1 160px;min-width:0;padding:11px 13px;border:1px solid var(--line2,#cfd8d2);border-radius:10px;font:inherit;background:#fff}"
       ".pkeuze button,.pkeuze a.pk-knop{flex:none;padding:11px 16px;border:0;border-radius:10px;background:var(--g,#5be07a);color:var(--g-ink,#0b1a10);font:inherit;font-weight:700;cursor:pointer;text-decoration:none;text-align:center}"
       ".pkeuze a.pk-knop{margin-top:auto;background:none;border:1.5px solid var(--txt,#121315);color:var(--txt,#121315)}"
       ".pk-tussen{margin:30px 0 0;font-weight:800;font-size:1.15rem;color:var(--txt,#121315)}"
       "@media(max-width:760px){.pkeuze{grid-template-columns:1fr}}</style>")

def keuze(bron, naar_pakketten, open_js=""):
    return (f'{M}\n<div class="pkeuze">{CSS}'
            '<div class="pk"><p class="pk-kop">Nieuwe website met AI erin</p><p>Wij maken je site af met je eigen teksten en foto\'s, met hosting en onderhoud. De AI-assistent en offertetool zitten erin.</p><div class="pk-prijs">€79 <small>per maand</small></div><p class="pk-sub">Alleen de website €49, met telefoonassistent €149</p><a class="pk-knop" href="/website-maken/#pakketten">Bekijk de pakketten</a></div>'
            f'<div class="pk"><p class="pk-kop">Een chatbot op je website</p><p>Beantwoordt vragen van je klanten met wat op je eigen site staat. Je zet hem zelf live, binnen een paar minuten.</p>'
            f'<div class="pk-prijs">€49 <small>per maand</small></div><p class="pk-sub">of €490 per jaar, eerste maand gratis</p>'
            f'<form action="/assistent/#probeer" method="get"><label for="pk-url" style="position:absolute;left:-9999px">Adres van je website</label>'
            f'<input id="pk-url" name="url" inputmode="url" autocomplete="url" placeholder="jouwbedrijf.nl" required>'
            f'<input type="hidden" name="start" value="1"><input type="hidden" name="utm_source" value="keuze-{bron}"><button type="submit">Probeer op mijn site</button></form></div>'
            f'<div class="pk"><p class="pk-kop">Een AI-tool op maat voor je werk</p><p>Voor offertes, mails, teksten of een koppeling met je systemen. Wij bouwen hem met jouw voorbeelden en je ziet eerst een gratis demo.</p>'
            f'<div class="pk-prijs"><small>vanaf</small> €99 <small>per maand</small></div><p class="pk-sub">geen kosten vooraf, zie de pakketten</p>'
            f'<a class="pk-knop" href="{naar_pakketten}"{open_js}>Bekijk de pakketten</a></div></div>\n')

def strip_blok(s):
    return re.sub(r'<!--assistent-blok-1-->\n<section class="asblok".*?</section>\n', '', s, flags=re.S)

def run():
    # home: keuze direct onder de kop van #prijzen, pakketten krijgen een tussenkop
    fn = "index.html"; s = strip_blok(open(fn, encoding="utf8").read())
    if M not in s:
        i = s.index('<section class="plain" id="prijzen">'); k = s.index('<div class="plans">', i)
        s = s[:k] + keuze("home", "#pakketten") + '  <p class="pk-tussen" id="pakketten">AI-tools op maat</p>\n  ' + s[k:]
    open(fn, "w", encoding="utf8").write(s); print("home ok")
    # prijspagina: keuze zichtbaar boven 'Lees meer', pakketten staan in 'Lees meer'
    fn = "wat-kost-een-ai-tool/index.html"; s = strip_blok(open(fn, encoding="utf8").read())
    if M not in s:
        k = s.index('  <details class="lees">')
        s = s[:k] + keuze("prijzen", "#pakketten", ' onclick="var d=document.querySelector(\'details.lees\');if(d)d.open=true"') + s[k:]
        s = s.replace("<h2>Alle prijzen op een rij</h2>", '<h2 id="pakketten">Alle prijzen op een rij</h2>', 1)
    open(fn, "w", encoding="utf8").write(s); print("prijzen ok")

run()
