#!/usr/bin/env python3
"""Blok 'Probeer de AI-assistent op je eigen site' op NL dienst-/branchepagina's, home en prijspagina (13-12-2026).
Formulier stuurt naar /assistent/?url=...&start=1 (maak.js start dan meteen). Idempotent via marker.
Draai vanuit repo-root: python3 scripts/assistent_blok.py"""
import json, re, html

M = "<!--assistent-blok-1-->"
CSS = ("<style>.asblok{margin:28px 0;padding:22px 22px 20px;border:1px solid var(--line2,#dfe5e1);border-radius:var(--r,16px);background:var(--panel,#f6f8f6)}"
       ".asblok h2{margin:0 0 6px;font-size:1.25rem;color:var(--txt,#121315)}.asblok p{margin:0 0 12px}.asblok form{display:flex;gap:10px;flex-wrap:wrap}"
       ".asblok input{flex:1 1 220px;min-width:0;padding:12px 14px;border:1px solid var(--line2,#cfd8d2);border-radius:10px;font:inherit;background:#fff}"
       ".asblok button{flex:none;padding:12px 18px;border:0;border-radius:10px;background:var(--g,#5be07a);color:var(--g-ink,#0b1a10);font:inherit;font-weight:700;cursor:pointer}"
       ".asblok .asmini{display:block;font-size:14px;letter-spacing:0;text-transform:none;color:var(--mut,#5f6b63);margin:10px 0 0}</style>")

def blok(slug, onderwerp, kop="Alleen een chatbot op je website?"):
    return (f'{M}\n<section class="asblok" aria-label="Probeer de AI-assistent">{CSS}<h2>{kop}</h2>'
            f'<p>Met de AI-assistent beantwoordt je website zelf vragen van klanten over {onderwerp}, met de informatie die al op je site staat. '
            f'Vul je adres in en probeer hem binnen een minuut, gratis en zonder account.</p>'
            f'<form action="/assistent/#probeer" method="get"><label class="sr" for="asb-url" style="position:absolute;left:-9999px">Adres van je website</label>'
            f'<input id="asb-url" name="url" inputmode="url" autocomplete="url" placeholder="jouwbedrijf.nl" required>'
            f'<input type="hidden" name="start" value="1"><input type="hidden" name="utm_source" value="blok-{slug}">'
            f'<button type="submit">Maak mijn assistent</button></form>'
            f'<p class="asmini">Daarna vanaf €49 per maand, of €490 per jaar met de eerste maand gratis. <a href="/assistent/">Zo werkt de assistent</a></p></section>\n')

P = {
 "ai-voor-kappers-en-salons": "prijzen, behandelingen en afspraken",
 "ai-voor-notarissen": "werkwijze, stukken en kosten",
 "ai-voor-bakkers": "openingstijden, allergenen en taartbestellingen",
 "ai-voor-hoveniers": "tuinontwerp, onderhoud en planning",
 "ai-voor-horeca": "openingstijden, menu en reserveren",
 "ai-voor-webshops": "verzending, retour en levertijd",
 "ai-voor-makelaars": "aanbod, bezichtigingen en je werkwijze",
 "ai-voor-installateurs": "onderhoud, werkgebied en je werkwijze",
 "ai-voor-aannemers": "werkwijze, planning en werkgebied",
 "ai-voor-administratiekantoren": "tarieven, diensten en je werkwijze",
 "ai-voor-autobedrijven": "occasions, onderhoud en openingstijden",
 "ai-voor-schoonmaakbedrijven": "diensten, werkgebied en je werkwijze",
 "ai-voor-transportbedrijven": "diensten, werkgebied en levertijden",
 "ai-chatbot-laten-maken": "prijzen, openingstijden en levertijden",
 "klantenservice-automatiseren-met-ai": "levering, retour en openingstijden",
 "ai-automatisering-mkb": "prijzen, openingstijden en je werkwijze",
 "offertes-automatiseren-met-ai": "je diensten, werkgebied en hoe een offerte aanvragen werkt",  # nachtrun 16-12
 "ai-agent-laten-maken": "prijzen, openingstijden en je werkwijze",  # nachtrun 16-12
}

FAQ_PRIJS = ("Wat kost een AI-chatbot voor mijn website?",
             'Een kant-en-klare <a href="/assistent/">AI-assistent</a> die vragen beantwoordt met de informatie van je eigen website kost vanaf €49 per maand, of €490 per jaar met de eerste maand gratis. Een chatbot op maat met koppelingen aan je systemen valt onder Pro: €249 per maand. Alle prijzen zijn excl. btw.')

def voeg_faq(s, q, a):
    if html.escape(q, quote=False) in s or q in s: return s
    j = s.index('<div class="faq">'); k = s.index("</div>", j)
    s = s[:k] + f"<details><summary>{q}</summary><p>{a}</p></details>" + s[k:]
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    ld = json.loads(m.group(1))
    for node in ld.get("@graph", []):
        if node.get("@type") == "FAQPage":
            node["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}})
    return s[:m.start(1)] + json.dumps(ld, ensure_ascii=False) + s[m.end(1):]

def run():
    for slug, ond in P.items():
        fn = f"{slug}/index.html"; s = open(fn, encoding="utf8").read()
        if M in s: print("al gedaan", slug); continue
        i = s.index('<details class="lees">'); k = s.index("</div></details>", i) + len("</div></details>")
        s = s[:k] + "\n" + blok(slug, ond) + s[k:]
        open(fn, "w", encoding="utf8").write(s); print("bijgewerkt", slug)
    # home en prijspagina: zie scripts/prijskeuze.py (Dave 13-12: één overzicht met keuze vooraf)

run()
