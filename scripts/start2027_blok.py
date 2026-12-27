"""Startaanbod 2027 (Dave 20-12): blok op home, prijzen en website-maken, NL + EN. Idempotent: opnieuw draaien na generator-runs.
Tekst volgt voorwaarden art. 15.9 (v21, Dave 27-12): 3 maanden gratis alleen bij een jaar, dus 15 maanden voor het jaarbedrag. Per maand betaalt de klant vanaf de bestelling. Nooit een einddatum noemen."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
ST = ("margin:26px auto;max-width:880px;padding:22px 24px;border-radius:18px;background:#121315;color:#e9efe9;text-align:left")
def blok(nl, href, href2):
    if nl:
        k, h, p, b, b2 = ("Startaanbod 2027", "Kies je website voor een jaar en krijg 3 maanden gratis",
            "Wij maken je site af met je eigen teksten en foto's, met hosting en onderhoud erin. Voor €490 staat hij de eerste 15 maanden live. Liever per maand? Dan is het €49 en kun je elke maand opzeggen.",
            "Bestel met startaanbod", "Zo werkt het")
    else:
        k, h, p, b, b2 = ("Start 2027 offer", "Pay for your website by the year and get 3 months free",
            "We finish your site with your own copy and photos, with hosting and maintenance included. For $490 it is live for the first 15 months. Prefer to pay monthly? Then it is $49 and you can cancel any month.",
            "Claim the offer", "How it works")
    extra = ' data-wm-pakket="Website afmaken per jaar"' if href.startswith("#") else ""
    return (f'<!--s27--><aside class="s27" style="{ST}"><p style="margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#5be07a">{k}</p>'
            f'<p style="margin:0 0 8px;font-family:\'Archivo Black\',sans-serif;font-size:23px;line-height:1.2;color:#fff">{h}</p>'
            f'<p style="margin:0 0 16px;font-size:15.5px;line-height:1.55;color:#e9efe9">{p}</p>'
            f'<p style="margin:0;display:flex;gap:16px;flex-wrap:wrap;align-items:center"><a class="btn" href="{href}"{extra} data-klik="s27-blok" style="background:#5be07a;color:#121315">{b}</a>'
            f'<a href="{href2}" style="color:#5be07a;font-weight:600">{b2} →</a></p></aside><!--/s27-->')
# Home staat er sinds 27-12-2026 niet meer bij: daar zit het startaanbod in de prijskaart (scripts/prijskaart.py)
DOEL = [  # pagina, NL?, invoegen vóór dit stuk, knop, tweede link
    ("prijzen/index.html", True, "<h2>Wat heb je nodig?</h2>", "/website-maken/?start=1", "/start-2027/"),
    ("website-maken/index.html", True, '<h2 id="pakketten">', "#live", "/start-2027/"),
    ("en/pricing/index.html", False, "<h2>What do you need?</h2>", "/en/start-2027/#aanmelden", "/en/start-2027/"),
    ("en/website-builder/index.html", False, '<h2 id="plans-done">', "/en/start-2027/#aanmelden", "/en/start-2027/"),
]
for f, nl, voor, href, href2 in DOEL:
    p = R / f; t = p.read_text()
    t = re.sub(r"<!--s27-->.*?<!--/s27-->", "", t, flags=re.S)
    assert t.count(voor) == 1, (f, voor)
    t = t.replace(voor, blok(nl, href, href2) + voor)
    p.write_text(t); print("ok", f)
