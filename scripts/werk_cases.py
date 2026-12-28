#!/usr/bin/env python3
"""Voorbeeldpagina's (werk/ en en/work/) en de kaarten ernaartoe op home en de websitepagina's.
Vervangt alleen het <article> op de pagina en de blokken tussen <!--werk--> en <!--werk-eigen-->; kop, menu en voettekst blijven staan.
Idempotent. Draaien vanuit de repo-root: python3 scripts/werk_cases.py
Nieuw project: kopieer een bestaande pagina, pas de <head> aan en voeg hieronder een project toe.
Regels: Van Langen Art = 'door ons gemaakt', Goodfellas = communityproject, SimracingMatch = eigen internationaal project; geen van drie 'klant' noemen."""
import re
from pathlib import Path
from apparaten import macbook, iphone
from schil import alles as schil

M = '/media/werk/'
# kleur = bovenkant van de site op de telefoon, loopt door in de statusbalk; licht = lichte site (donkere tekens in de statusbalk); v = versie van vernieuwde beelden; lang = lang beeld dat op de homepage meerolt in de laptop. Stijl: apple.css en pagina.css
P = {
'van-langen-art': dict(adres='vanlangenart.nl', live={'nl': 'https://vanlangenart.nl/', 'en': 'https://vanlangenart.nl/'},
 kleur='#fcfaf6', pc=('van-langen-art-home', '?v=2', False),
  tel=('van-langen-art-tel2-780.webp?v=2', 'van-langen-art-mobiel-780.webp?v=3', 'van-langen-art-tel3-780.webp?v=2'), licht=True, v='?v=2',
 nl=dict(naam='Van Langen Art', label='Door ons gemaakt', h1='Website voor Van Langen Art',
  lead='Peter en Lia van Langen schilderen. Wij maakten hun website, met een galerie, een overzicht van alles wat te koop is, hun exposities en een blog.',
  pcalt='Homepage van Van Langen Art met schilderijen aan een museumwand, in de browser van een laptop',
  rijen=[('van-langen-art-wand', 0, 'Het werk staat voorop', 'De homepage begint als een zaal in een museum, met de schilderijen naast elkaar aan de wand. Wie er een aanklikt, ziet meteen de titel, de maat en de prijs.', 'Vijf schilderijen van Peter en Lia van Langen aan een museumwand, met een bankje ervoor'),
         ('van-langen-art-kamer', 0, 'Eerst zien hoe het hangt', 'Bezoekers hangen een schilderij boven een bank en kiezen de kleur van hun muur. Zo zien ze meteen hoe groot het is en of het bij hun kamer past.', 'Schilderij boven een bank in een kamer met een groene muur'),
         ('van-langen-art-prijzen', 0, 'Te koop, met alle gegevens erbij', 'Bezoekers zoeken op titel, maker of maat en zien bij de meeste werken meteen de prijs. Vragen gaan via één knop naar hun mail.', 'Schilderijen te koop met titel, techniek, maat en prijs')],
  telh='Ook goed op je telefoon', telt='Elk schilderij dat te koop is, heeft een eigen pagina. Die leest prettig op een klein scherm en is makkelijk door te sturen.',
  nah='Wat we blijven doen', nat='Nieuwe stukken komen erbij en prijzen worden bijgewerkt. We schrijven ook blogs over hun werk en hun exposities. Peter en Lia hoeven de site niet zelf te onderhouden.',
  telalt=('Schilderij boven een bank op een telefoon', 'Homepage op een telefoon', 'Pagina van één schilderij op een telefoon'),
  kaart='De website van schilders Peter en Lia van Langen, met galerie, schilderijen te koop en blog.'),
 en=dict(naam='Van Langen Art', label='Built by us', h1='The Van Langen Art website',
  lead='Peter and Lia van Langen are painters. We built their website, with a gallery, a page of paintings for sale, their exhibitions and a blog. The site is in Dutch.',
  pcalt='Van Langen Art homepage with paintings on a museum wall, in a laptop browser',
  rijen=[('van-langen-art-wand', 0, 'The paintings come first', 'The homepage opens like a room in a museum, with the paintings side by side on the wall. Click one and you see its title, size and price.', 'Five paintings by Peter and Lia van Langen on a museum wall, with a bench in front'),
         ('van-langen-art-kamer', 0, 'See how it looks at home', 'Visitors hang a painting above a sofa and pick a wall color. That way they see how big it is and whether it suits their room.', 'Painting above a sofa in a room with a green wall'),
         ('van-langen-art-prijzen', 0, 'For sale, with all the details', 'Visitors search by title, maker or size and see the price of most works straight away. One button sends a question to their inbox.', 'Paintings for sale with title, technique, size and price')],
  telh='Just as good on a phone', telt='Every painting for sale has its own page. It reads well on a small screen and is easy to share.',
  nah='What we keep doing', nat='New pieces are added and prices are updated. We also write blog posts about their work and their exhibitions. Peter and Lia don’t have to maintain the site themselves.',
  telalt=('Painting above a sofa on a phone', 'Homepage on a phone', 'Page for a single painting on a phone'),
  kaart='The website of painters Peter and Lia van Langen, with a gallery, paintings for sale and a blog.')),
'goodfellas': dict(adres='goodfellassimracing.nl', live={'nl': 'https://www.goodfellassimracing.nl/', 'en': 'https://www.goodfellassimracing.nl/en/'},
 kleur='#fff', pc=('goodfellas-home', '?v=2', True), lang=('goodfellas-lang', '', True),
  tel=('goodfellas-tel2{t}-780.webp?v=2', 'goodfellas-mobiel{t}-780.webp?v=2', 'goodfellas-tel3{t}-780.webp?v=2'), licht=True, v='?v=2', google='goodfellas-google',
 nl=dict(naam='Goodfellas Simracing', label='Communityproject', h1='Goodfellas Simracing, een communityproject',
  lead='Goodfellas is een community voor simracers in Nederland en België. We bouwden de site en houden hem elke week bij.',
  pcalt='Homepage van Goodfellas Simracing met een blauwe raceauto, in de browser van een laptop',
  # stand uit Google Search Console, 24-9 t/m 23-12-2026
  gh='Steeds vaker gevonden in Google', gt='Stand uit Google Search Console, van 24 september tot en met 23 december 2026.',
  cijfers=[('53.900', 'keer getoond in Google'), ('819', 'keer aangeklikt'), ('5×', 'zo vaak per dag getoond in december als eind september')],
  galt='Grafiek uit Google Search Console met 819 klikken en 53.900 vertoningen in drie maanden, met een stijgende lijn',
  rijen=[('goodfellas-snel', 1, 'Meteen naar wat je zoekt', 'De rekentools staan direct onder de grote foto op de homepage. Voor beginners zijn er gidsen over wat je nodig hebt en wat het kost.', 'Gidsen voor beginners op de homepage van Goodfellas'),
         ('goodfellas-reken', 1, 'Een rekentool op maat', 'Een simracer schuift met zijn schermmaat en kijkafstand en ziet direct welke instelling hij nodig heeft. Voor jouw bedrijf kan zo’n tool bijvoorbeeld <a href="/prijscalculator-website/">een prijs uitrekenen</a>.', 'Rekentool van Goodfellas met twee schuiven en een uitkomst van 140 graden'),
         ('goodfellas-posters', 1, 'Een shop in dezelfde stijl', 'Bezoekers kiezen een circuit en bestellen een poster, mok of shirt. De shop hoort bij de site en heeft dezelfde kleuren en letters.', 'Shop van Goodfellas met een circuitposter en een teamshirt')],
  telh='Net zo makkelijk op je telefoon', telt='De tools, gidsen en shop werken ook op een klein scherm. De knoppen zijn groot genoeg voor je duim.',
  nah='Elke week bijgewerkt', nat='Er komt elke week nieuws bij. De belangrijkste pagina’s staan ook in het Engels, voor racers uit andere landen.',
  telalt=('Rekentool op een telefoon', 'Homepage van Goodfellas op een telefoon', 'Shop van Goodfellas op een telefoon'),
  kaart='Een website met rekentools, gidsen, nieuws en een shop. In drie maanden 53.900 keer getoond in Google.',
  onder='een communityproject. In drie maanden 53.900 keer getoond in Google.'),
 en=dict(naam='Goodfellas Sim Racing', label='Community project', h1='Goodfellas Sim Racing, a community project',
  lead='Goodfellas is a community for sim racers in the Netherlands and Belgium. We built the site and update it every week.',
  pcalt='Goodfellas Sim Racing homepage with a blue race car, in a laptop browser',
  gh='Found on Google more and more', gt='From Google Search Console, September 24 to December 23, 2026.',
  cijfers=[('53,900', 'times shown on Google'), ('819', 'clicks'), ('5×', 'as many daily views on Google in December as in late September')],
  galt='Google Search Console chart with 819 clicks and 53,900 impressions in three months, trending up',
  rijen=[('goodfellas-snel', 1, 'Straight to what you need', 'The calculators sit right below the big photo on the homepage. Beginners find guides on what they need and what it costs.', 'Guides for beginners on the Goodfellas homepage'),
         ('goodfellas-reken', 1, 'A custom calculator', 'A sim racer slides to their screen size and viewing distance and instantly sees the setting they need. For your business, a tool like this could <a href="/en/price-calculator-for-your-website/">work out a price</a>.', 'Goodfellas calculator with two sliders and a result of 140 degrees'),
         ('goodfellas-posters', 1, 'A shop in the same style', 'Visitors pick a race track and order a poster, mug or shirt. The shop is part of the site and uses the same colors and fonts.', 'Goodfellas shop with a race track poster and a team shirt')],
  telh='Just as easy on a phone', telt='The tools, guides and shop work on a small screen too. The buttons are big enough for your thumb.',
  nah='Updated every week', nat='We add news every week. The main pages are available in Dutch and English, for racers from other countries.',
  telalt=('Calculator on a phone', 'Goodfellas homepage on a phone', 'Goodfellas shop on a phone'),
  kaart='A website with calculators, guides, news and a shop. Shown 53,900 times on Google in three months.',
  onder='a community project. Shown 53,900 times on Google in three months.')),
'simracingmatch': dict(adres='simracingmatch.com', live={'nl': 'https://simracingmatch.com/', 'en': 'https://simracingmatch.com/'},
 kleur='#fff', pc=('simracingmatch-home', '?v=2', False), lang=('simracingmatch-lang', '', False),
  tel=('simracingmatch-tel2-780.webp?v=2', 'simracingmatch-mobiel-780.webp?v=2', 'simracingmatch-tel3-780.webp?v=2'), licht=True, v='?v=2', google='simracingmatch-google',
 nl=dict(naam='SimracingMatch', label='Ons eerste internationale project', h1='SimracingMatch, ons eerste internationale project',
  lead='SimracingMatch helpt simracers van over de hele wereld aan de juiste spullen. We bouwden de site voor onszelf, helemaal in het Engels.',
  pcalt='Homepage van SimracingMatch in de browser van een laptop',
  # stand uit Google Search Console, 19-10 t/m 23-12-2026
  gh='Nog jong en al gevonden in Google', gt='De site staat pas sinds 19 oktober 2026 online. Stand uit Google Search Console tot en met 23 december.',
  cijfers=[('3.700+', 'keer getoond in Google'), ('51', 'keer aangeklikt'), ('200+', 'keer per dag getoond vlak voor kerst')],
  galt='Grafiek uit Google Search Console met 51 klikken en 3.760 vertoningen in de eerste twee maanden, met een stijgende lijn',
  rijen=[('simracingmatch-vraag', 0, 'Vijf vragen, één advies', 'Bezoekers beantwoorden vijf korte vragen en zien welke spullen bij hen passen. Zo’n keuzehulp werkt ook voor een bedrijf met veel producten of diensten.', 'Eerste vraag van de keuzehulp op SimracingMatch'),
         ('simracingmatch-samen', 0, 'Zelf samenstellen', 'Een bezoeker kiest een budget en er staat meteen een complete set klaar. Hij kan elk onderdeel wisselen en ziet het totaalbedrag direct veranderen.', 'Configurator op SimracingMatch met vier budgetten'),
         ('simracingmatch-poster', 0, 'Bestellen vanuit het buitenland', 'Een klant maakt zijn eigen poster van een circuit, met naam en rondetijd erop. De verzending zit in de prijs en betalen kan onder meer met iDEAL, creditcard en PayPal.', 'Poster van Spa-Francorchamps in de shop van SimracingMatch')],
  telh='Ook goed op je telefoon', telt='De keuzehulp, de configurator en de shop werken net zo goed op een klein scherm.',
  nah='Wil jij ook klanten in het buitenland?', nat='We kunnen je website in het Nederlands en het Engels maken. Zet het in je aanvraag, dan nemen we het mee.',
  telalt=('Samengestelde set met totaalbedrag op een telefoon', 'Homepage van SimracingMatch op een telefoon', 'Poster in de shop op een telefoon'),
  kaart='Een Engelstalige website met een keuzehulp, configurator en shop. Online sinds oktober 2026 en al ruim 3.700 keer getoond in Google.',
  onder='ons eerste internationale project. Online sinds oktober 2026 en al ruim 3.700 keer getoond in Google.'),
 en=dict(naam='SimracingMatch', label='Our first international project', h1='SimracingMatch, our first international project',
  lead='SimracingMatch helps sim racers around the world find the right gear. We built the site for ourselves, entirely in English.',
  pcalt='SimracingMatch homepage in a laptop browser',
  gh='Still young, already found on Google', gt='The site only went live on October 19, 2026. From Google Search Console, up to December 23.',
  cijfers=[('3,700+', 'times shown on Google'), ('51', 'clicks'), ('200+', 'times a day just before Christmas')],
  galt='Google Search Console chart with 51 clicks and 3,760 impressions in the first two months, trending up',
  rijen=[('simracingmatch-vraag', 0, 'Five questions, one answer', 'Visitors answer five short questions and see which gear fits them. A finder like this also works for a business with lots of products or services.', 'First question of the product finder on SimracingMatch'),
         ('simracingmatch-samen', 0, 'Build your own set', 'A visitor picks a budget and gets a complete set right away. They can swap any part and see the total change instantly.', 'Configurator on SimracingMatch with four budgets'),
         ('simracingmatch-poster', 0, 'Orders from abroad', 'Customers design their own race track poster, with their name and lap time on it. Shipping is included, and they can pay by card, PayPal, iDEAL and more.', 'Spa-Francorchamps poster in the SimracingMatch shop')],
  telh='Just as good on a phone', telt='The product finder, the configurator and the shop work just as well on a small screen.',
  nah='Do you want customers in other countries too?', nat='We can build your website in English and Dutch. Mention it in your request and we will include it.',
  telalt=('Complete set with total price on a phone', 'SimracingMatch homepage on a phone', 'Poster in the shop on a phone'),
  kaart='An English website with a product finder, configurator and shop. Live since October 2026 and already shown more than 3,700 times on Google.',
  onder='our first international project. Live since October 2026 and already shown more than 3,700 times on Google.')),
}
ALG = {
 'nl': dict(home='/', pad='Kruimelpad', open='Open', c1=('/website-maken/', 'Maak een voorbeeldwebsite'), c2=('/website-laten-maken/', 'Website laten maken'), meer='Bekijk ook', lees='Bekijk hoe hij werkt', veeg='Veeg over de grafiek om alles te zien',
  eh='Zo’n site voor jouw bedrijf?', et='Maak gratis een voorbeeld met je eigen bedrijfsnaam, of vraag je website bij ons aan.'),
 'en': dict(home='/en/', pad='Breadcrumb', open='Open', c1=('/en/website-builder/', 'Make an example website'), c2=('/en/website-for-small-business/', 'Have a website built'), meer='See also', lees='See how it works', veeg='Swipe the chart to see all of it',
  eh='A site like this for your business?', et='Make a free example with your own business name, or ask us to build your website.'),
}

def url(slug, taal): return ('/werk/' if taal == 'nl' else '/en/work/') + slug + '/'

def pc(slug, taal, sizes, lui='loading="lazy"', alt=None):
    p = P[slug]; naam, v, tweetalig = p['pc']; b = M + naam + ('-en' if tweetalig and taal == 'en' else '')
    return macbook(f'<img src="{b}-1280.webp{v}" srcset="{b}-640.webp{v} 640w, {b}-1280.webp{v} 1280w" sizes="{sizes}" width="1280" height="800" {lui} decoding="async" alt="{alt or p[taal]["pcalt"]}">', p['adres'])

def tel(slug, taal, i, lui='loading="lazy"', alt=None):
    p = P[slug]; f = p['tel'][i].format(t='-en' if taal == 'en' else '')
    return iphone(f'<img src="{M}{f}" width="780" height="1600" {lui} decoding="async" alt="{p[taal]["telalt"][i] if alt is None else alt}">', p["kleur"], p.get("licht", False))

def tekst(slug, taal):
    t = P[slug][taal]
    return f'<span class="wk-tekst"><small>{t["label"]}</small><strong>{t["naam"]}</strong><span>{t["kaart"]}</span><b>{ALG[taal]["lees"]}</b></span>'

def toon(slug, taal):
    """Homepage: laptop met telefoon over de volle breedte, net als Van Langen Art bovenaan. Het lange beeld (1280x1900) rolt mee in de laptop (home.js)."""
    p, t = P[slug], P[slug][taal]; naam, v, tweetalig = p['lang']; b = M + naam + ('-en' if tweetalig and taal == 'en' else '')
    mac = macbook(f'<div class="mac-rol"><img src="{b}-1280.webp{v}" srcset="{b}-640.webp{v} 640w, {b}-1280.webp{v} 1280w" sizes="(max-width:1000px) 92vw, 980px" width="1280" height="1900" loading="lazy" decoding="async" alt="{t["pcalt"]}"></div>', p['adres'])
    return (f'<figure class="toon"><a href="{url(slug, taal)}" class="toon-in">{mac}<div class="toon-tel">{tel(slug, taal, 1)}</div></a>'
            f'<figcaption><b>{t["naam"]}</b>, {t["onder"]} <a href="{url(slug, taal)}">{ALG[taal]["lees"]}</a></figcaption></figure>')

def breed(slug, taal):
    return f'<a class="wk breed" href="{url(slug, taal)}"><figure class="wk-vlak">{pc(slug, taal, "(max-width:820px) 88vw, 600px")}</figure>{tekst(slug, taal)}</a>'

def artikel(slug, taal):
    p, t, a = P[slug], P[slug][taal], ALG[taal]
    groot = pc(slug, taal, '(max-width:1100px) 92vw, 900px', 'fetchpriority="high"')
    o = ['<article class="doc werk case">',
         f'<section class="c-kop"><div class="c-in">\n  <nav class="crumbs" aria-label="{a["pad"]}"><a href="{a["home"]}">ToolMatch</a> / <span>{t["naam"]}</span></nav>',
         f'  <h1>{t["h1"]}</h1>\n  <p class="c-lead">{t["lead"]}</p>',
         f'  <div class="pcta"><a class="btn" href="{p["live"][taal]}" target="_blank" rel="noopener">{a["open"]} {p["adres"]}</a><a class="btn ghost" href="{a["c1"][0]}">{a["c1"][1]}</a></div>',
         f'  <div class="c-toneel">{groot}<div class="c-voor">{tel(slug, taal, 1, "", "")}</div></div>\n</div></section>']
    if 'google' in p:
        g = M + p['google'] + ('-en' if taal == 'en' else '')
        o.append(f'<section class="c-google"><div class="c-in">\n  <h2>{t["gh"]}</h2>\n  <p>{t["gt"]}</p>\n  <dl>' + ''.join(f'<div><dt>{w}</dt><dd>{x}</dd></div>' for w, x in t['cijfers']) + '</dl>\n'
                 f'  <div class="c-graf" tabindex="0" role="group" aria-label="{a["veeg"]}"><img src="{g}-1568.webp" srcset="{g}-784.webp 784w, {g}-1568.webp 1568w" sizes="(max-width:760px) 700px, 1060px" width="1568" height="412" loading="lazy" decoding="async" alt="{t["galt"]}"></div>\n</div></section>')
    o.append('<section class="c-rijen"><div class="c-in">')
    v = p.get('v', '')
    for b, tweetalig, k, x, alt in t['rijen']:
        b = M + b + ('-en' if tweetalig and taal == 'en' else '')
        o.append(f'  <div class="c-rij"><div><h2>{k}</h2><p>{x}</p></div><figure><img src="{b}-1200.webp{v}" srcset="{b}-720.webp{v} 720w, {b}-1200.webp{v} 1200w" sizes="(max-width:800px) 92vw, 620px" width="1200" height="720" loading="lazy" decoding="async" alt="{alt}"></figure></div>')
    o.append('</div></section>')
    o.append(f'<section class="c-tel"><div class="c-in"><div class="c-trio">{tel(slug, taal, 0)}{tel(slug, taal, 1)}{tel(slug, taal, 2)}</div>'
             f'<div class="c-teltekst"><div><h2>{t["telh"]}</h2><p>{t["telt"]}</p></div><div><h2>{t["nah"]}</h2><p>{t["nat"]}</p></div></div></div></section>')
    o.append(f'<section class="c-slot"><div class="c-in"><h2>{a["eh"]}</h2><p>{a["et"]}</p><div class="pcta"><a class="btn" href="{a["c1"][0]}">{a["c1"][1]}</a><a class="btn ghost" href="{a["c2"][0]}">{a["c2"][1]}</a></div>'
             f'<h2 class="c-meer">{a["meer"]}</h2>' + ''.join(breed(x, taal) for x in P if x != slug) + '</div></section>\n</article>')
    return '\n'.join(o)

def vervang(pad, patroon, nieuw):
    f = Path(pad); s, n = re.subn(patroon, lambda m: nieuw, f.read_text(), flags=re.S); assert n == 1, (pad, patroon, n); f.write_text(s)

if __name__ == '__main__':
    for slug in P:
        for taal in ALG:
            vervang(url(slug, taal).strip('/') + '/index.html', r'<article class="doc werk.*?</article>', artikel(slug, taal))
    for taal, home, dienst in (('nl', 'index.html', 'website-laten-maken/index.html'), ('en', 'en/index.html', 'en/website-for-small-business/index.html')):
        for pad, vorm in ((home, toon), (dienst, breed)):
            vervang(pad, r'<!--werk-eigen-->.*?<!--/werk-eigen-->', '<!--werk-eigen-->' + ''.join(vorm(x, taal) for x in ('goodfellas', 'simracingmatch')) + '<!--/werk-eigen-->')
        vervang(dienst, r'<!--werk-->.*?<!--/werk-->', '<!--werk-->' + breed('van-langen-art', taal) + '<!--/werk-->')
    schil()
