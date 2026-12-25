"""Startaanbod 2027 (Dave 20-12): blok op home, prijzen en website-maken, NL + EN. Idempotent: opnieuw draaien na generator-runs.
Tekst volgt voorwaarden art. 15.9: eerste 3 maanden gratis vanaf livegang, daarna pakketprijs per maand, maandelijks opzegbaar. Nooit een einddatum noemen."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
ST = ("margin:26px auto;max-width:880px;padding:22px 24px;border-radius:18px;background:#121315;color:#e9efe9;text-align:left")
def blok(nl, href, href2):
    if nl:
        k, h, p, b, b2 = ("Startaanbod 2027", "Bestel nu je website en betaal de eerste 3 maanden niets",
            "Wij maken je site af met je eigen teksten en foto's, met hosting en onderhoud erin. Na drie gratis maanden betaal je €49 per maand, of €79 met AI-assistent en offertetool erbij. Maandelijks opzegbaar, ook in de gratis maanden.",
            "Bestel met startaanbod", "Zo werkt het")
    else:
        k, h, p, b, b2 = ("Start 2027 offer", "Order your website now and pay nothing for the first 3 months",
            "We finish your site with your own copy and photos, with hosting and maintenance included. After three free months you pay $49 a month, or $79 with the AI assistant and quote tool. Cancel any month, including the free months.",
            "Claim the offer", "How it works")
    extra = ' data-wm-pakket="Website afmaken per maand"' if href.startswith("#") else ""
    return (f'<!--s27--><aside class="s27" style="{ST}"><p style="margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#5be07a">{k}</p>'
            f'<p style="margin:0 0 8px;font-family:\'Archivo Black\',sans-serif;font-size:23px;line-height:1.2;color:#fff">{h}</p>'
            f'<p style="margin:0 0 16px;font-size:15.5px;line-height:1.55;color:#e9efe9">{p}</p>'
            f'<p style="margin:0;display:flex;gap:16px;flex-wrap:wrap;align-items:center"><a class="btn" href="{href}"{extra} data-klik="s27-blok" style="background:#5be07a;color:#121315">{b}</a>'
            f'<a href="{href2}" style="color:#5be07a;font-weight:600">{b2} →</a></p></aside><!--/s27-->')
DOEL = [  # pagina, NL?, invoegen vóór dit stuk, knop, tweede link
    ("index.html", True, '<section class="plain" id="prijzen">', "/website-maken/?start=1", "/start-2027/"),
    ("prijzen/index.html", True, "<h2>Kies hoe je begint</h2>", "/website-maken/?start=1", "/start-2027/"),
    ("website-maken/index.html", True, '<h2 id="pakketten">', "#live", "/start-2027/"),
    ("en/index.html", False, '<section class="plain" id="pricing">', "/en/start-2027/#aanmelden", "/en/start-2027/"),
    ("en/pricing/index.html", False, "<h2>Choose how you start</h2>", "/en/start-2027/#aanmelden", "/en/start-2027/"),
    ("en/website-builder/index.html", False, '<h2 id="plans-done">', "/en/start-2027/#aanmelden", "/en/start-2027/"),
]
for f, nl, voor, href, href2 in DOEL:
    p = R / f; t = p.read_text()
    t = re.sub(r"<!--s27-->.*?<!--/s27-->", "", t, flags=re.S)
    assert t.count(voor) == 1, (f, voor)
    t = t.replace(voor, blok(nl, href, href2) + voor)
    p.write_text(t); print("ok", f)
