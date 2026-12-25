#!/usr/bin/env python3
"""Gemaakt werk: Van Langen Art. Maakt de pagina's NL + EN en zet het blok op home en de websitepagina's.
Idempotent. Draaien vanuit de repo-root: python3 scripts/werk_van_langen_art.py"""
import json, re
from pathlib import Path

DATUM = '2026-12-22'
SITE = 'https://toolmatch.nl'
URL = {'nl': '/werk/van-langen-art/', 'en': '/en/work/van-langen-art/'}
BASIS = {'nl': 'website-laten-maken/index.html', 'en': 'en/website-for-small-business/index.html'}

T = {
 'nl': dict(
  titel='Website voor Van Langen Art, door ons gemaakt | ToolMatch',
  desc='Bekijk de website die we maakten voor het schilderspaar Van Langen Art: galerie, te koop met prijzen en maten, exposities en blog. De site staat live.',
  kruim='Van Langen Art', home='/', h1='Website voor Van Langen Art',
  answer='Peter en Lia van Langen schilderen. Hij met olieverf, zij met acryl en pastel. Wij maakten hun website, met een galerie, een verkoopoverzicht, hun exposities en een blog. De site staat live en je kunt hem gewoon openen.',
  knop='Open vanlangenart.nl',
  blokken=[
   ('home', 'Een eigen gezicht', 'Peter en Lia houden van art deco. Daarom kreeg de site donkergroen, goud en strakke lijnen, met een getekend portret van hen samen als logo.', 'Homepage van Van Langen Art met getekend logo in goud op donkergroen'),
   ('galerie', 'Het werk staat voorop', 'De galerie toont de schilderijen in lijstjes, met titel, techniek en maat. Wie een werk aanklikt, ziet het groot.', 'Galerie met schilderijen van Lia en Peter van Langen'),
   ('tekoop', 'Te koop, met alle gegevens erbij', 'Bezoekers zoeken op titel, maker of maat en zien bij de meeste werken meteen de prijs, en ook of iets op een expositie hangt. Vragen gaan via één knop naar hun mail.', 'Overzicht van schilderijen te koop met prijs, techniek en maat'),
  ],
  mobh='Ook goed op je telefoon', mobt='Elk schilderij dat te koop is, heeft een eigen pagina. Die leest prettig op een klein scherm en is makkelijk door te sturen.', moba='Pagina van één schilderij op een telefoon',
  onderh='Wat we blijven doen', ondert='Nieuwe stukken komen erbij en prijzen worden bijgewerkt. We schrijven ook blogs over hun werk, art deco en hun exposities. Peter en Lia hoeven de site niet zelf te onderhouden.',
  eh='Zo’n site voor jouw bedrijf?', et='Maak gratis een voorbeeld met je eigen bedrijfsnaam, of vraag je website bij ons aan.',
  c1=('/website-maken/', 'Maak een voorbeeldwebsite'), c2=('/website-laten-maken/', 'Website laten maken'),
  bk='Door ons gemaakt', bt='Van Langen Art', bp='De website van schilders Peter en Lia van Langen, met galerie, verkoopoverzicht en blog.', bl='Bekijk hoe hij werkt', bh2='Een site die we maakten'),
 'en': dict(
  titel='A website we built for Van Langen Art | ToolMatch',
  desc='See the website we built for painters Peter and Lia van Langen: a gallery, works for sale with prices and sizes, exhibitions and a blog. The site is live.',
  kruim='Van Langen Art', home='/en/', h1='The Van Langen Art website',
  answer='Peter and Lia van Langen are painters. He works in oils, she works in acrylics and pastels. We built their website, with a gallery, a sales overview, their exhibitions and a blog. The site is live, so you can open it and look around. It is in Dutch.',
  knop='Open vanlangenart.nl',
  blokken=[
   ('home', 'A look of its own', 'Peter and Lia love art deco. So the site is dark green and gold with crisp lines, and a line drawing of the two of them as the logo.', 'Van Langen Art homepage with a gold line-drawn logo on dark green'),
   ('galerie', 'The paintings come first', 'The gallery shows each painting in a frame, with its title, technique and size. Click a painting to see it large.', 'Gallery with paintings by Lia and Peter van Langen'),
   ('tekoop', 'For sale, with all the details', 'Visitors search by title, maker or size and see the price of most works straight away, and whether a painting is on show at an exhibition. One button sends a question to their inbox.', 'Overview of paintings for sale with price, technique and size'),
  ],
  mobh='Just as good on a phone', mobt='Every painting for sale has its own page. It reads well on a small screen and is easy to share.', moba='Page for a single painting on a phone',
  onderh='What we keep doing', ondert='New pieces are added and prices are updated. We also write blog posts about their work, art deco and their exhibitions. Peter and Lia don’t have to maintain the site themselves.',
  eh='A site like this for your business?', et='Make a free example with your own business name, or ask us to build your website.',
  c1=('/en/website-builder/', 'Make an example website'), c2=('/en/website-for-small-business/', 'Have a website built'),
  bk='Built by us', bt='Van Langen Art', bp='The website of painters Peter and Lia van Langen, with a gallery, a sales overview and a blog.', bl='See how it works', bh2='A site we built'),
}

def img(naam, alt, sizes, eager=False):
    p = f'/media/werk/van-langen-art-{naam}'
    lui = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{p}-1280.webp" srcset="{p}-640.webp 640w, {p}-1280.webp 1280w" sizes="{sizes}" '
            f'width="1280" height="800" {lui} decoding="async" alt="{alt}">')

def pagina(taal):
    t, u = T[taal], SITE + URL[taal]
    s = Path(BASIS[taal]).read_text()
    zet = lambda pat, nieuw: re.subn(pat, lambda m: nieuw, s, count=1, flags=re.S)
    def r(pat, nieuw):
        nonlocal s
        s, n = zet(pat, nieuw)
        assert n == 1, pat
    ogbeeld = f'{SITE}/media/werk/van-langen-art-home-1280.webp'
    r(r'<title>.*?</title>', f'<title>{t["titel"]}</title>')
    r(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{t["desc"]}">')
    r(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{u}">')
    r(r'(<link rel="alternate" hreflang="[^>]*>\s*)+', ''.join(f'<link rel="alternate" hreflang="{h}" href="{SITE}{URL[l]}">\n' for h, l in (('nl', 'nl'), ('en', 'en'), ('x-default', 'nl'))))
    r(r'<meta property="og:title"[^>]*>', f'<meta property="og:title" content="{t["h1"]}">')
    r(r'<meta property="og:description"[^>]*>', f'<meta property="og:description" content="{t["desc"]}">')
    r(r'<meta property="og:url"[^>]*>', f'<meta property="og:url" content="{u}">')
    r(r'<meta property="og:image"[^>]*>', f'<meta property="og:image" content="{ogbeeld}">')
    org = {'@type': 'Organization', 'name': 'ToolMatch', 'url': SITE + '/'}
    graph = [
        {'@type': 'WebPage', 'name': t['h1'], 'description': t['desc'], 'url': u, 'inLanguage': 'nl-NL' if taal == 'nl' else 'en',
         'datePublished': DATUM, 'dateModified': DATUM, 'publisher': org, 'primaryImageOfPage': ogbeeld,
         'mainEntity': {'@type': 'WebSite', 'name': 'Van Langen Art', 'url': 'https://vanlangenart.nl/', 'creator': org}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'ToolMatch', 'item': SITE + t['home']},
            {'@type': 'ListItem', 'position': 2, 'name': t['kruim'], 'item': u}]}]
    r(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False) + '</script>')
    ander = 'en' if taal == 'nl' else 'nl'
    r(r'(<a class="lang" href=")[^"]*', f'<a class="lang" href="{URL[ander]}')
    s = s.replace('href="#aanvragen"', 'href="/website-laten-maken/#aanvragen"')
    b = [f'<article class="doc werk">\n  <nav class="crumbs" aria-label="{"Kruimelpad" if taal == "nl" else "Breadcrumb"}"><a href="{t["home"]}">ToolMatch</a> / <span>{t["kruim"]}</span></nav>',
         f'  <h1>{t["h1"]}</h1>\n  <p class="answer">{t["answer"]}</p>']
    b.append(f'  <div class="pcta"><a class="btn" href="https://vanlangenart.nl/" target="_blank" rel="noopener">{t["knop"]}</a><a class="btn ghost" href="{t["c1"][0]}">{t["c1"][1]}</a></div>')
    for i, (n, k, p, alt) in enumerate(t['blokken']):
        b.append(f'  <h2>{k}</h2>\n  <p>{p}</p>\n  <figure class="werk-beeld">{img(n, alt, "(max-width:800px) 100vw, 760px", i == 0)}</figure>')
    b.append(f'  <div class="werk-mob"><div><h2>{t["mobh"]}</h2><p>{t["mobt"]}</p><h2>{t["onderh"]}</h2><p>{t["ondert"]}</p></div>'
             f'<img src="/media/werk/van-langen-art-mobiel-780.webp" width="780" height="1600" loading="lazy" decoding="async" alt="{t["moba"]}"></div>')
    b.append(f'  <div class="endcta">\n    <h2>{t["eh"]}</h2>\n    <p>{t["et"]}</p>\n    <div class="pcta"><a class="btn" href="{t["c1"][0]}">{t["c1"][1]}</a><a class="btn ghost" href="{t["c2"][0]}">{t["c2"][1]}</a></div>\n  </div>\n</article>')
    r(r'<article class="doc">.*?</article>', '\n'.join(b))
    doel = Path(URL[taal].strip('/')) / 'index.html'
    doel.parent.mkdir(parents=True, exist_ok=True)
    doel.write_text(s)

def blok(taal, kop='h3'):
    t = T[taal]
    return (f'<!--werk--><a class="werk-blok" href="{URL[taal]}">{img("galerie", t["blokken"][1][3], "(max-width:760px) 100vw, 560px")}'
            f'<div><p class="kicker">{t["bk"]}</p><{kop}>{t["bt"]}</{kop}><p>{t["bp"]}</p><span class="werk-meer">{t["bl"]} →</span></div></a><!--/werk-->\n')

def plaats(pad, inhoud, voor):
    f = Path(pad); s = re.sub(r'<!--werk-->.*?<!--/werk-->\n', '', f.read_text(), flags=re.S)
    assert s.count(voor) == 1, (pad, s.count(voor))
    f.write_text(s.replace(voor, inhoud + voor))

CSS = '''/* Gemaakt werk (Van Langen Art) */
.werk-blok{display:grid;grid-template-columns:1.25fr 1fr;align-items:center;max-width:1120px;margin:22px auto 0;background:var(--panel);border:1px solid var(--line);border-radius:20px;overflow:hidden;text-align:left;text-decoration:none!important;color:var(--txt)}
.werk-blok img{width:100%;height:100%;object-fit:cover;display:block}
.werk-blok>div{padding:28px 32px}.werk-blok .kicker{text-align:left;margin:0 0 8px}.werk-blok h3{font-size:24px;margin:0 0 8px;color:var(--txt)}
.werk-blok p:not(.kicker){color:var(--mut);margin:0 0 14px;font-size:16px;line-height:1.55}.werk-meer{font-weight:600;color:var(--txt)}.werk-blok:hover .werk-meer{text-decoration:underline}
.doc.werk h1{hyphens:manual}.werk-beeld{margin:0}.werk-beeld img{width:100%;height:auto;display:block;border-radius:14px}
.werk-mob{display:grid;grid-template-columns:1fr 260px;gap:36px;align-items:center;margin-top:38px}.werk-mob h2:first-child{margin-top:0}.werk-mob img{width:100%;height:auto;border-radius:26px;display:block}
@media(max-width:760px){.werk-blok{grid-template-columns:1fr}.werk-blok>div{padding:20px}.werk-mob{grid-template-columns:1fr}.werk-mob img{max-width:260px;margin:0 auto}}
'''

if __name__ == '__main__':
    pagina('nl'); pagina('en')
    plaats('index.html', blok('nl'), '  <div class="bw-gal">')
    en = '<!--werk--><section class="plain">\n  <p class="kicker">Our work</p>\n  <h2 class="mid">A website we built</h2>\n' + blok('en').replace('<!--werk-->', '').replace('<!--/werk-->', '') + '</section><!--/werk-->\n'
    plaats('en/index.html', en, '<section class="plain" id="difference">')
    plaats(BASIS['nl'], blok('nl'), '<h2>Zo gaat het</h2>')
    plaats(BASIS['en'], blok('en'), '<h2>How it works</h2>')
    c = Path('style.css'); s = c.read_text()
    if CSS not in s:  # nooit latere regels in style.css weghalen
        c.write_text(s.rstrip('\n') + '\n' + CSS)
    sm = Path('sitemap.xml'); s = sm.read_text()
    if URL['nl'] not in s:
        alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{URL[l]}"/>' for h, l in (('nl', 'nl'), ('en', 'en'), ('x-default', 'nl')))
        s = s.replace('</urlset>', ''.join(f'<url><loc>{SITE}{URL[l]}</loc><lastmod>{DATUM}</lastmod>{alt}</url>\n' for l in ('nl', 'en')) + '</urlset>')
        sm.write_text(s)
