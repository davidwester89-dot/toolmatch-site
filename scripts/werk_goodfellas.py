#!/usr/bin/env python3
"""Gemaakt werk: Goodfellas Simracing (eigen project, geen klant). Maakt de pagina's NL + EN en zet het blok op home,
de websitepagina's en de pagina van Van Langen Art. Idempotent.
Draaien vanuit de repo-root, na werk_van_langen_art.py en home_websites.py: python3 scripts/werk_goodfellas.py"""
import json, re
from pathlib import Path

DATUM = '2026-12-25'
SITE = 'https://toolmatch.nl'
URL = {'nl': '/werk/goodfellas/', 'en': '/en/work/goodfellas/'}
VLA = {'nl': '/werk/van-langen-art/', 'en': '/en/work/van-langen-art/'}
LIVE = {'nl': 'https://www.goodfellassimracing.nl/', 'en': 'https://www.goodfellassimracing.nl/en/'}

T = {
 'nl': dict(
  titel='Goodfellas Simracing: website met rekentools en shop | ToolMatch',
  desc='Bekijk Goodfellas Simracing, een eigen project van ons: een website met rekentools, gidsen, nieuws en een shop, in het Nederlands en Engels.',
  kruim='Goodfellas Simracing', home='/', h1='Goodfellas Simracing, ons eigen project',
  answer='Goodfellas is een community voor simracers in Nederland en België. We bouwden de site voor onszelf en houden hem elke week bij. Er staan rekentools, gidsen, nieuws en een shop op. Zo zie je wat er kan als een website meer moet doen dan informatie geven.',
  knop='Open goodfellassimracing.nl',
  blokken=[
   ('home', 'Meteen naar wat je zoekt', 'De tools staan bovenaan de homepage. Daaronder vinden bezoekers de meest gelezen gidsen en uitleg voor beginners.', 'Homepage van Goodfellas Simracing met snelle links naar de rekentools'),
   ('fov', 'Een rekentool op maat', 'Een simracer vult de maat van zijn scherm en de kijkafstand in en ziet direct welke instelling hij nodig heeft. Voor jouw bedrijf kan zo’n tool bijvoorbeeld <a href="/prijscalculator-website/">een prijs uitrekenen</a>.', 'Rekentool op Goodfellas met invoer links en de uitkomst rechts'),
   ('shop', 'Een shop in dezelfde stijl', 'Bezoekers kiezen een circuit en bestellen een poster, mok of shirt. De shop hoort bij de site en heeft dezelfde kleuren en letters.', 'Shop van Goodfellas met posters van racecircuits'),
  ],
  mobh='Net zo makkelijk op je telefoon', mobt='De tools, gidsen en shop werken ook op een klein scherm. Het menu klapt in en de knoppen zijn groot genoeg voor je duim.', moba='Homepage van Goodfellas Simracing op een telefoon',
  onderh='Elke week bijgewerkt', ondert='Er komt elke week nieuws bij. De belangrijkste pagina’s staan ook in het Engels, voor racers uit andere landen.',
  eh='Wat moet jouw website kunnen?', et='Maak gratis een voorbeeld met je eigen bedrijfsnaam, of vraag je website bij ons aan.',
  c1=('/website-maken/', 'Maak een voorbeeldwebsite'), c2=('/website-laten-maken/', 'Website laten maken'),
  bk='Ons eigen project', bt='Goodfellas Simracing', bp='Een website met rekentools, gidsen, nieuws en een shop, in het Nederlands en Engels.', bl='Bekijk hoe hij werkt',
  meer='Bekijk ook', vla='Website voor Van Langen Art', beeld=''),
 'en': dict(
  titel='Goodfellas Sim Racing: website with tools and a shop | ToolMatch',
  desc='See Goodfellas Sim Racing, a project of our own: a website with calculators, guides, news and a shop, in Dutch and English.',
  kruim='Goodfellas Sim Racing', home='/en/', h1='Goodfellas Sim Racing, a project of our own',
  answer='Goodfellas is a community for sim racers in the Netherlands and Belgium. We built the site for ourselves and update it every week. It has calculators, guides, news and a shop. It shows what is possible when a website needs to do more than share information.',
  knop='Open goodfellassimracing.nl',
  blokken=[
   ('home', 'Straight to what you need', 'The tools sit at the top of the homepage. Below them, visitors find the most read guides and help for beginners.', 'Goodfellas Sim Racing homepage with quick links to the tools'),
   ('fov', 'A custom calculator', 'A sim racer enters their screen size and viewing distance and instantly sees the setting they need. For your business, a tool like this could <a href="/en/price-calculator-for-your-website/">work out a price</a>.', 'Calculator on Goodfellas with the inputs on the left and the result on the right'),
   ('shop', 'A shop in the same style', 'Visitors pick a race track and order a poster, mug or shirt. The shop is part of the site and uses the same colors and fonts.', 'Goodfellas shop with race track posters'),
  ],
  mobh='Just as easy on a phone', mobt='The tools, guides and shop work on a small screen too. The menu folds away and the buttons are big enough for your thumb.', moba='Goodfellas Sim Racing homepage on a phone',
  onderh='Updated every week', ondert='We add news every week. The main pages are available in Dutch and English, for racers from other countries.',
  eh='What should your website do?', et='Make a free example with your own business name, or ask us to build your website.',
  c1=('/en/website-builder/', 'Make an example website'), c2=('/en/website-for-small-business/', 'Have a website built'),
  bk='Our own project', bt='Goodfellas Sim Racing', bp='A website with calculators, guides, news and a shop, in Dutch and English.', bl='See how it works',
  meer='See also', vla='Website for Van Langen Art', beeld='-en'),
}

def img(taal, naam, alt, sizes, eager=False):
    p = f'/media/werk/goodfellas-{naam}{T[taal]["beeld"]}'
    lui = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{p}-1280.webp" srcset="{p}-640.webp 640w, {p}-1280.webp 1280w" sizes="{sizes}" '
            f'width="1280" height="800" {lui} decoding="async" alt="{alt}">')

def pagina(taal):
    """Neemt kop, menu en voettekst over van de pagina van Van Langen Art."""
    t, u = T[taal], SITE + URL[taal]
    s = Path(VLA[taal].strip('/') + '/index.html').read_text()
    def r(pat, nieuw):
        nonlocal s
        s, n = re.subn(pat, lambda m: nieuw, s, count=1, flags=re.S)
        assert n == 1, pat
    beeld = f'{SITE}/media/werk/goodfellas-home{t["beeld"]}-1280.webp'
    r(r'<title>.*?</title>', f'<title>{t["titel"]}</title>')
    r(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{t["desc"]}">')
    r(r'<meta property="og:title"[^>]*>', f'<meta property="og:title" content="{t["h1"]}">')
    r(r'<meta property="og:description"[^>]*>', f'<meta property="og:description" content="{t["desc"]}">')
    r(r'<meta property="og:image"[^>]*>', f'<meta property="og:image" content="{beeld}">')
    org = {'@type': 'Organization', 'name': 'ToolMatch', 'url': SITE + '/'}
    graph = [
        {'@type': 'WebPage', 'name': t['h1'], 'description': t['desc'], 'url': u, 'inLanguage': 'nl-NL' if taal == 'nl' else 'en',
         'datePublished': DATUM, 'dateModified': DATUM, 'publisher': org, 'primaryImageOfPage': beeld,
         'mainEntity': {'@type': 'WebSite', 'name': 'Goodfellas Simracing', 'url': LIVE['nl'], 'creator': org}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'ToolMatch', 'item': SITE + t['home']},
            {'@type': 'ListItem', 'position': 2, 'name': t['kruim'], 'item': u}]}]
    r(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False) + '</script>')
    b = [f'<article class="doc werk">\n  <nav class="crumbs" aria-label="{"Kruimelpad" if taal == "nl" else "Breadcrumb"}"><a href="{t["home"]}">ToolMatch</a> / <span>{t["kruim"]}</span></nav>',
         f'  <h1>{t["h1"]}</h1>\n  <p class="answer">{t["answer"]}</p>',
         f'  <div class="pcta"><a class="btn" href="{LIVE[taal]}" target="_blank" rel="noopener">{t["knop"]}</a><a class="btn ghost" href="{t["c1"][0]}">{t["c1"][1]}</a></div>']
    for i, (n, k, p, alt) in enumerate(t['blokken']):
        b.append(f'  <h2>{k}</h2>\n  <p>{p}</p>\n  <figure class="werk-beeld">{img(taal, n, alt, "(max-width:800px) 100vw, 760px", i == 0)}</figure>')
    b.append(f'  <div class="werk-mob"><div><h2>{t["mobh"]}</h2><p>{t["mobt"]}</p><h2>{t["onderh"]}</h2><p>{t["ondert"]}</p></div>'
             f'<img src="/media/werk/goodfellas-mobiel{t["beeld"]}-780.webp" width="780" height="1600" loading="lazy" decoding="async" alt="{t["moba"]}"></div>')
    b.append(f'  <p style="margin-top:26px">{t["meer"]}: <a href="%VLA%">{t["vla"]}</a></p>')
    b.append(f'  <div class="endcta">\n    <h2>{t["eh"]}</h2>\n    <p>{t["et"]}</p>\n    <div class="pcta"><a class="btn" href="{t["c1"][0]}">{t["c1"][1]}</a><a class="btn ghost" href="{t["c2"][0]}">{t["c2"][1]}</a></div>\n  </div>\n</article>')
    r(r'<article class="doc werk">.*?</article>', '\n'.join(b))
    # canonical, hreflang, og:url en taalknop wijzen naar deze pagina; de link 'Voorbeelden' in het menu blijft staan
    kop, rest = s.split('</head>', 1)
    for l in URL:
        kop = kop.replace(SITE + VLA[l], SITE + URL[l])
    ander = 'en' if taal == 'nl' else 'nl'
    rest = rest.replace(f'class="lang" href="{VLA[ander]}"', f'class="lang" href="{URL[ander]}"').replace('%VLA%', VLA[taal])
    doel = Path(URL[taal].strip('/')) / 'index.html'
    doel.parent.mkdir(parents=True, exist_ok=True)
    doel.write_text(kop + '</head>' + rest)

def blok(taal):
    t = T[taal]
    return (f'<!--werk-gf--><a class="werk-blok" href="{URL[taal]}">{img(taal, "home", t["blokken"][0][3], "(max-width:760px) 100vw, 560px")}'
            f'<div><p class="kicker">{t["bk"]}</p><h3>{t["bt"]}</h3><p>{t["bp"]}</p><span class="werk-meer">{t["bl"]} →</span></div></a><!--/werk-gf-->\n')

def schoon(s):
    return re.sub(r'<!--werk-gf-->.*?<!--/werk-gf-->\n', '', s, flags=re.S)

def plaats(pad, inhoud, voor):
    f = Path(pad); s = schoon(f.read_text())
    assert s.count(voor) == 1, (pad, voor, s.count(voor))
    f.write_text(s.replace(voor, inhoud + voor))

if __name__ == '__main__':
    for taal in URL:
        f = Path(VLA[taal].strip('/') + '/index.html')
        f.write_text(schoon(f.read_text()))
        pagina(taal)
        plaats(f, blok(taal), '  <div class="endcta">')
    plaats('website-laten-maken/index.html', blok('nl'), '<h2>Zo gaat het</h2>')
    plaats('en/website-for-small-business/index.html', blok('en'), '<h2>How it works</h2>')
    # home: onder het onderdeel over websites
    for pad, taal, volgende in (('index.html', 'nl', 'voorbeeld'), ('en/index.html', 'en', 'how-it-works')):
        plaats(pad, blok(taal), f'</section>\n\n<section class="plain" id="{volgende}">')
    sm = Path('sitemap.xml'); s = sm.read_text()
    if URL['nl'] not in s:
        alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{URL[l]}"/>' for h, l in (('nl', 'nl'), ('en', 'en'), ('x-default', 'nl')))
        s = s.replace('</urlset>', ''.join(f'<url><loc>{SITE}{URL[l]}</loc><lastmod>{DATUM}</lastmod>{alt}</url>\n' for l in ('nl', 'en')) + '</urlset>')
        sm.write_text(s)
