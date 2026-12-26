#!/usr/bin/env python3
"""Gemaakt werk: eigen projecten Goodfellas Simracing en SimracingMatch (geen klanten). Maakt per project de pagina's NL + EN
en zet het blok met beide projecten op home, de websitepagina's en de pagina van Van Langen Art. Idempotent.
Draaien vanuit de repo-root, na werk_van_langen_art.py en home_websites.py: python3 scripts/werk_eigen_projecten.py"""
import json, re
from pathlib import Path
from apparaten import macbook, iphone, zet_css

DATUM = '2026-12-25'
SITE = 'https://toolmatch.nl'
VLA = {'nl': '/werk/van-langen-art/', 'en': '/en/work/van-langen-art/'}
PROJECT = {
'goodfellas': {'live': {'nl': 'https://www.goodfellassimracing.nl/', 'en': 'https://www.goodfellassimracing.nl/en/'}, 'naam': 'Goodfellas Simracing', 'adres': 'goodfellassimracing.nl', 'kleur': '#0b0f10',
 'nl': dict(
  titel='Goodfellas Simracing: website met rekentools en shop | ToolMatch',
  desc='Bekijk Goodfellas Simracing, een communityproject: een website met rekentools, gidsen, nieuws en een shop, in het Nederlands en Engels.',
  kruim='Goodfellas Simracing', h1='Goodfellas Simracing, een communityproject',
  answer='Goodfellas is een community voor simracers in Nederland en België. We bouwden de site en houden hem elke week bij. Er staan rekentools, gidsen, nieuws en een shop op. Zo zie je wat er kan als een website meer moet doen dan informatie geven.',
  knop='Open goodfellassimracing.nl',
  # stand uit Google Search Console, 24-9 t/m 23-12-2026
  google=('Steeds vaker gevonden in Google', 'Tussen 24 september en 23 december 2026 stond de site 53.900 keer in de zoekresultaten en werd er 819 keer op geklikt. In december werd hij per dag ongeveer vijf keer zo vaak getoond als eind september.', 'Grafiek uit Google Search Console met 819 klikken en 53.900 vertoningen in drie maanden, met een stijgende lijn'),
  blokken=[
   ('home', 'Meteen naar wat je zoekt', 'De tools staan bovenaan de homepage. Daaronder vinden bezoekers de meest gelezen gidsen en uitleg voor beginners.', 'Homepage van Goodfellas Simracing met snelle links naar de rekentools'),
   ('fov', 'Een rekentool op maat', 'Een simracer vult de maat van zijn scherm en de kijkafstand in en ziet direct welke instelling hij nodig heeft. Voor jouw bedrijf kan zo’n tool bijvoorbeeld <a href="/prijscalculator-website/">een prijs uitrekenen</a>.', 'Rekentool op Goodfellas met invoer links en de uitkomst rechts'),
   ('shop', 'Een shop in dezelfde stijl', 'Bezoekers kiezen een circuit en bestellen een poster, mok of shirt. De shop hoort bij de site en heeft dezelfde kleuren en letters.', 'Shop van Goodfellas met posters van racecircuits'),
  ],
  mobh='Net zo makkelijk op je telefoon', mobt='De tools, gidsen en shop werken ook op een klein scherm. Het menu klapt in en de knoppen zijn groot genoeg voor je duim.', moba='Homepage van Goodfellas Simracing op een telefoon',
  onderh='Elke week bijgewerkt', ondert='Er komt elke week nieuws bij. De belangrijkste pagina’s staan ook in het Engels, voor racers uit andere landen.',
  bk='Communityproject', bt='Goodfellas Simracing', bp='Een website met rekentools, gidsen, nieuws en een shop. In drie maanden 53.900 keer getoond in Google.', bl='Bekijk hoe hij werkt', beeld=''),
 'en': dict(
  titel='Goodfellas Sim Racing: website with tools and a shop | ToolMatch',
  desc='See Goodfellas Sim Racing, a community project: a website with calculators, guides, news and a shop, in Dutch and English.',
  kruim='Goodfellas Sim Racing', h1='Goodfellas Sim Racing, a community project',
  answer='Goodfellas is a community for sim racers in the Netherlands and Belgium. We built the site and update it every week. It has calculators, guides, news and a shop. It shows what is possible when a website needs to do more than share information.',
  knop='Open goodfellassimracing.nl',
  google=('Found on Google more and more', 'Between September 24 and December 23, 2026, the site appeared in search results 53,900 times and got 819 clicks. In December it was shown about five times as often per day as in late September.', 'Google Search Console chart with 819 clicks and 53,900 impressions in three months, trending up'),
  blokken=[
   ('home', 'Straight to what you need', 'The tools sit at the top of the homepage. Below them, visitors find the most-read guides and help for beginners.', 'Goodfellas Sim Racing homepage with quick links to the tools'),
   ('fov', 'A custom calculator', 'A sim racer enters their screen size and viewing distance and instantly sees the setting they need. For your business, a tool like this could <a href="/en/price-calculator-for-your-website/">work out a price</a>.', 'Calculator on Goodfellas with the inputs on the left and the result on the right'),
   ('shop', 'A shop in the same style', 'Visitors pick a race track and order a poster, mug or shirt. The shop is part of the site and uses the same colors and fonts.', 'Goodfellas shop with race track posters'),
  ],
  mobh='Just as easy on a phone', mobt='The tools, guides and shop work on a small screen too. The menu folds away and the buttons are big enough for your thumb.', moba='Goodfellas Sim Racing homepage on a phone',
  onderh='Updated every week', ondert='We add news every week. The main pages are available in Dutch and English, for racers from other countries.',
  bk='Community project', bt='Goodfellas Sim Racing', bp='A website with calculators, guides, news and a shop. Shown 53,900 times on Google in three months.', bl='See how it works', beeld='-en'),
},
'simracingmatch': {'live': {'nl': 'https://simracingmatch.com/', 'en': 'https://simracingmatch.com/'}, 'naam': 'SimracingMatch', 'adres': 'simracingmatch.com', 'kleur': '#12131a',
 'nl': dict(
  titel='SimracingMatch: website met keuzehulp en shop | ToolMatch',
  desc='Bekijk SimracingMatch, ons eerste internationale project: een Engelstalige website met een keuzehulp, een configurator en een shop.',
  kruim='SimracingMatch', h1='SimracingMatch, ons eerste internationale project',
  answer='SimracingMatch helpt simracers van over de hele wereld aan de juiste spullen. We bouwden de site voor onszelf, helemaal in het Engels. Bezoekers vinden er een keuzehulp, een configurator, gidsen en een shop. Zo zie je hoe een website voor klanten in het buitenland eruit kan zien.',
  knop='Open simracingmatch.com',
  # stand uit Google Search Console, 19-10 t/m 23-12-2026
  google=('Nog jong en al gevonden in Google', 'De site staat pas sinds 19 oktober 2026 online. In de eerste twee maanden stond hij al ruim 3.700 keer in de zoekresultaten en werd er 51 keer op geklikt. Vlak voor kerst werd hij meer dan 200 keer per dag getoond.', 'Grafiek uit Google Search Console met 51 klikken en 3.760 vertoningen in de eerste twee maanden, met een stijgende lijn'),
  blokken=[
   ('home', 'Vijf vragen, één advies', 'Bezoekers beantwoorden vijf korte vragen over hun budget en ruimte. Daarna zien ze welke spullen bij hen passen. Zo’n keuzehulp werkt ook voor een bedrijf met veel producten of diensten.', 'Engelstalige homepage van SimracingMatch met de keuzehulp'),
   ('rig', 'Zelf samenstellen', 'In de configurator kiest een bezoeker een budget en staat er meteen een complete set klaar. Hij kan elk onderdeel wisselen en ziet het totaalbedrag direct veranderen.', 'Configurator op SimracingMatch met gekozen onderdelen en een totaalprijs'),
   ('shop', 'Bestellen vanuit het buitenland', 'In de shop maakt een klant zijn eigen poster van een circuit, met naam en rondetijd erop. De verzending zit in de prijs en betalen kan onder meer met iDEAL, creditcard en PayPal.', 'Productpagina in de shop van SimracingMatch met een poster van Spa-Francorchamps'),
  ],
  mobh='Ook goed op je telefoon', mobt='De keuzehulp, de configurator en de shop werken net zo goed op een klein scherm.', moba='Homepage van SimracingMatch op een telefoon',
  onderh='Wil jij ook klanten in het buitenland?', ondert='We kunnen je website in het Nederlands en het Engels maken. Zet het in je aanvraag, dan nemen we het mee.',
  bk='Ons eerste internationale project', bt='SimracingMatch', bp='Een Engelstalige website met een keuzehulp, configurator en shop. Online sinds oktober 2026 en al ruim 3.700 keer getoond in Google.', bl='Bekijk hoe hij werkt', beeld=''),
 'en': dict(
  titel='SimracingMatch: site with product finder and shop | ToolMatch',
  desc='See SimracingMatch, our first international project: an English website with a product finder, a configurator and a shop.',
  kruim='SimracingMatch', h1='SimracingMatch, our first international project',
  answer='SimracingMatch helps sim racers around the world find the right gear. We built the site for ourselves, entirely in English. It has a product finder, a configurator, guides and a shop. It shows what a website for customers in other countries can look like.',
  knop='Open simracingmatch.com',
  google=('Still young, already found on Google', 'The site only went live on October 19, 2026. In its first two months it appeared in search results more than 3,700 times and got 51 clicks. Just before Christmas it was shown more than 200 times a day.', 'Google Search Console chart with 51 clicks and 3,760 impressions in the first two months, trending up'),
  blokken=[
   ('home', 'Five questions, one answer', 'Visitors answer five short questions about their budget and space. Then they see which gear fits them. A finder like this also works for a business with lots of products or services.', 'SimracingMatch homepage with the product finder'),
   ('rig', 'Build your own set', 'In the configurator, a visitor picks a budget and gets a complete set right away. They can swap any part and see the total change instantly.', 'Configurator on SimracingMatch with selected parts and a total price'),
   ('shop', 'Orders from abroad', 'In the shop, customers design their own race track poster, with their name and lap time on it. Shipping is included in the price, and they can pay by card, PayPal, iDEAL and more.', 'Product page in the SimracingMatch shop with a Spa-Francorchamps poster'),
  ],
  mobh='Just as good on a phone', mobt='The product finder, the configurator and the shop work just as well on a small screen.', moba='SimracingMatch homepage on a phone',
  onderh='Do you want customers in other countries too?', ondert='We can build your website in English and Dutch. Mention it in your request and we will include it.',
  bk='Our first international project', bt='SimracingMatch', bp='An English website with a product finder, configurator and shop. Live since October 2026 and already shown more than 3,700 times on Google.', bl='See how it works', beeld=''),
},
}

# teksten die op elke projectpagina gelijk zijn
ALG = {
 'nl': dict(home='/', eh='Wat moet jouw website kunnen?', et='Maak gratis een voorbeeld met je eigen bedrijfsnaam, of vraag je website bij ons aan.',
  c1=('/website-maken/', 'Maak een voorbeeldwebsite'), c2=('/website-laten-maken/', 'Website laten maken'), meer='Bekijk ook', vla='Van Langen Art'),
 'en': dict(home='/en/', eh='What should your website do?', et='Make a free example with your own business name, or ask us to build your website.',
  c1=('/en/website-builder/', 'Make an example website'), c2=('/en/website-for-small-business/', 'Have a website built'), meer='See also', vla='Van Langen Art'),
}
for p in PROJECT.values():
    for taal in ALG:
        p[taal].update(ALG[taal])

def url(slug, taal):
    return ('/werk/' if taal == 'nl' else '/en/work/') + slug + '/'

def img(slug, taal, naam, alt, sizes, eager=False):
    p = f'/media/werk/{slug}-{naam}{PROJECT[slug][taal]["beeld"]}'
    lui = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{p}-1280.webp" srcset="{p}-640.webp 640w, {p}-1280.webp 1280w" sizes="{sizes}" '
            f'width="1280" height="800" {lui} decoding="async" alt="{alt}">')

def pagina(slug, taal):
    """Neemt kop, menu en voettekst over van de pagina van Van Langen Art."""
    t, u = PROJECT[slug][taal], SITE + url(slug, taal)
    s = Path(VLA[taal].strip('/') + '/index.html').read_text()
    def r(pat, nieuw):
        nonlocal s
        s, n = re.subn(pat, lambda m: nieuw, s, count=1, flags=re.S)
        assert n == 1, pat
    beeld = f'{SITE}/media/werk/{slug}-home{t["beeld"]}-1280.webp'
    r(r'<title>.*?</title>', f'<title>{t["titel"]}</title>')
    r(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{t["desc"]}">')
    r(r'<meta property="og:title"[^>]*>', f'<meta property="og:title" content="{t["h1"]}">')
    r(r'<meta property="og:description"[^>]*>', f'<meta property="og:description" content="{t["desc"]}">')
    r(r'<meta property="og:image"[^>]*>', f'<meta property="og:image" content="{beeld}">')
    org = {'@type': 'Organization', 'name': 'ToolMatch', 'url': SITE + '/'}
    graph = [
        {'@type': 'WebPage', 'name': t['h1'], 'description': t['desc'], 'url': u, 'inLanguage': 'nl-NL' if taal == 'nl' else 'en',
         'datePublished': DATUM, 'dateModified': DATUM, 'publisher': org, 'primaryImageOfPage': beeld,
         'mainEntity': {'@type': 'WebSite', 'name': PROJECT[slug]['naam'], 'url': PROJECT[slug]['live']['nl'], 'creator': org}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'ToolMatch', 'item': SITE + t['home']},
            {'@type': 'ListItem', 'position': 2, 'name': t['kruim'], 'item': u}]}]
    r(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False) + '</script>')
    b = [f'<article class="doc werk">\n  <nav class="crumbs" aria-label="{"Kruimelpad" if taal == "nl" else "Breadcrumb"}"><a href="{t["home"]}">ToolMatch</a> / <span>{t["kruim"]}</span></nav>',
         f'  <h1>{t["h1"]}</h1>\n  <p class="answer">{t["answer"]}</p>',
         f'  <div class="pcta"><a class="btn" href="{PROJECT[slug]["live"][taal]}" target="_blank" rel="noopener">{t["knop"]}</a><a class="btn ghost" href="{t["c1"][0]}">{t["c1"][1]}</a></div>']
    if 'google' in t:
        k, p, alt = t['google']; g = f'/media/werk/{slug}-google{"-en" if taal == "en" else ""}'
        b.append(f'  <h2>{k}</h2>\n  <p>{p}</p>\n  <figure class="werk-beeld"><img src="{g}-1568.webp" srcset="{g}-784.webp 784w, {g}-1568.webp 1568w" sizes="(max-width:800px) 200vw, 760px" '
                 f'width="1568" height="412" fetchpriority="high" decoding="async" alt="{alt}"></figure>')
    for i, (n, k, p, alt) in enumerate(t['blokken']):
        b.append(f'  <h2>{k}</h2>\n  <p>{p}</p>\n  {macbook(img(slug, taal, n, alt, "(max-width:800px) 90vw, 680px", i == 0 and "google" not in t), PROJECT[slug]["adres"])}')
    b.append(f'  <div class="werk-mob"><div><h2>{t["mobh"]}</h2><p>{t["mobt"]}</p><h2>{t["onderh"]}</h2><p>{t["ondert"]}</p></div>'
             + iphone(f'<img src="/media/werk/{slug}-mobiel{t["beeld"]}-780.webp" width="780" height="1600" loading="lazy" decoding="async" alt="{t["moba"]}">', PROJECT[slug]['kleur']) + '</div>')
    b.append(f'  <p style="margin-top:26px">{t["meer"]}: <a href="%VLA%">{t["vla"]}</a>' + ''.join(f' · <a href="{url(x, taal)}">{PROJECT[x][taal]["bt"]}</a>' for x in PROJECT if x != slug) + '</p>')
    b.append(f'  <div class="endcta">\n    <h2>{t["eh"]}</h2>\n    <p>{t["et"]}</p>\n    <div class="pcta"><a class="btn" href="{t["c1"][0]}">{t["c1"][1]}</a><a class="btn ghost" href="{t["c2"][0]}">{t["c2"][1]}</a></div>\n  </div>\n</article>')
    r(r'<article class="doc werk">.*?</article>', '\n'.join(b))
    # canonical, hreflang, og:url en taalknop wijzen naar deze pagina; de link 'Voorbeelden' in het menu blijft staan
    kop, rest = s.split('</head>', 1)
    for l in VLA:
        kop = kop.replace(SITE + VLA[l], SITE + url(slug, l))
    ander = 'en' if taal == 'nl' else 'nl'
    rest = rest.replace(f'class="lang" href="{VLA[ander]}"', f'class="lang" href="{url(slug, ander)}"').replace('%VLA%', VLA[taal])
    doel = Path(url(slug, taal).strip('/')) / 'index.html'
    doel.parent.mkdir(parents=True, exist_ok=True)
    doel.write_text(kop + '</head>' + rest)

def blok(taal):
    kaarten = ''
    for slug, p in PROJECT.items():
        t = p[taal]
        kaarten += (f'<a class="werk-blok" href="{url(slug, taal)}">{img(slug, taal, "home", t["blokken"][0][3], "(max-width:760px) 100vw, 550px")}'
                    f'<div><p class="kicker">{t["bk"]}</p><h3>{t["bt"]}</h3><p>{t["bp"]}</p><span class="werk-meer">{t["bl"]} →</span></div></a>')
    return f'<!--werk-eigen--><div class="werk-twee">{kaarten}</div><!--/werk-eigen-->\n'

def schoon(s):
    return re.sub(r'<!--werk-eigen-->.*?<!--/werk-eigen-->\n', '', s, flags=re.S)

CSS = '''/* Eigen projecten: twee kaarten naast elkaar */
.werk-twee{display:grid;grid-template-columns:1fr 1fr;gap:16px;max-width:1120px;margin:22px auto 0}
.werk-twee .werk-blok{display:flex;flex-direction:column;align-items:stretch;margin:0;max-width:none}.werk-twee .werk-blok img{height:auto;aspect-ratio:8/5}.werk-twee .werk-blok>div{padding:24px 26px}
@media(max-width:760px){.werk-twee{grid-template-columns:1fr}.werk-twee .werk-blok>div{padding:20px}}
/* einde eigen projecten */
'''

def plaats(pad, inhoud, voor):
    f = Path(pad); s = schoon(f.read_text())
    assert s.count(voor) == 1, (pad, voor, s.count(voor))
    f.write_text(s.replace(voor, inhoud + voor))

if __name__ == '__main__':
    for taal, pad in VLA.items():
        f = Path(pad.strip('/') + '/index.html')
        f.write_text(schoon(f.read_text()))
        for slug in PROJECT:
            pagina(slug, taal)
        plaats(f, blok(taal), '  <div class="endcta">')
    plaats('website-laten-maken/index.html', blok('nl'), '<h2>Zo gaat het</h2>')
    plaats('en/website-for-small-business/index.html', blok('en'), '<h2>How it works</h2>')
    # home: onder het onderdeel over websites
    for pad, taal, volgende in (('index.html', 'nl', 'voorbeeld'), ('en/index.html', 'en', 'how-it-works')):
        plaats(pad, blok(taal), f'</section>\n\n<section class="plain" id="{volgende}">')
    zet_css()
    c = Path('style.css')
    zonder = re.sub(r'/\* Eigen projecten:.*?/\* einde eigen projecten \*/\n', '', c.read_text(), flags=re.S)
    c.write_text(zonder.rstrip('\n') + '\n' + CSS)
    sm = Path('sitemap.xml'); s = sm.read_text()
    for slug in PROJECT:
        if url(slug, 'nl') not in s:
            alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{url(slug, l)}"/>' for h, l in (('nl', 'nl'), ('en', 'en'), ('x-default', 'nl')))
            s = s.replace('</urlset>', ''.join(f'<url><loc>{SITE}{url(slug, l)}</loc><lastmod>{DATUM}</lastmod>{alt}</url>\n' for l in VLA) + '</urlset>')
    sm.write_text(s)
