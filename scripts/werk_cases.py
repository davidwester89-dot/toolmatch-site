#!/usr/bin/env python3
"""Voorbeeldpagina's (werk/ en en/work/) en de kaarten ernaartoe op home en de websitepagina's.
Vervangt alleen het <article> op de pagina en de blokken tussen <!--werk--> en <!--werk-eigen-->; kop, menu en voettekst blijven staan.
Idempotent. Draaien vanuit de repo-root: python3 scripts/werk_cases.py
Nieuw project: kopieer een bestaande pagina, pas de <head> aan en voeg hieronder een project toe.
Regels: Van Langen Art = 'door ons gemaakt', Goodfellas = communityproject, SimracingMatch = eigen internationaal project; geen van drie 'klant' noemen."""
import re
from pathlib import Path
from apparaten import macbook, iphone, zet_css as zet_apparaten

M = '/media/werk/'
# kleur = achtergrond, vlak = lichtere tint, accent = knop en cijfers, inkt = tekst op de knop
P = {
'van-langen-art': dict(adres='vanlangenart.nl', live={'nl': 'https://vanlangenart.nl/', 'en': 'https://vanlangenart.nl/'},
 kleur='#0a1a17', vlak='#17382f', accent='#d9b566', inkt='#14201c', pc=('van-langen-art-galerie', '?v=2', False),
 tel=('van-langen-art-tel2-780.webp', 'van-langen-art-mobiel-780.webp?v=2', 'van-langen-art-tel3-780.webp'), teltaal=(),
 nl=dict(naam='Van Langen Art', label='Door ons gemaakt', h1='Website voor Van Langen Art',
  lead='Peter en Lia van Langen schilderen. Wij maakten hun website, met een galerie, een verkoopoverzicht, hun exposities en een blog.',
  pcalt='Galerie op de website van Van Langen Art in de browser van een laptop',
  rijen=[('van-langen-art-stijl', 0, 'Een eigen gezicht', 'Peter en Lia houden van art deco. Daarom kreeg de site donkergroen, goud en strakke lijnen, met een getekend portret van hen samen als logo.', 'Getekend portret van Peter en Lia van Langen als logo in goud op donkergroen'),
         ('van-langen-art-wand', 0, 'Het werk staat voorop', 'De galerie toont de schilderijen met titel, techniek en maat. Wie een werk aanklikt, ziet het groot.', 'Drie schilderijen van Peter en Lia van Langen in gouden lijsten'),
         ('van-langen-art-prijzen', 0, 'Te koop, met alle gegevens erbij', 'Bezoekers zoeken op titel, maker of maat en zien bij de meeste werken meteen de prijs. Vragen gaan via één knop naar hun mail.', 'Schilderijen te koop met titel, techniek, maat en prijs')],
  telh='Ook goed op je telefoon', telt='Elk schilderij dat te koop is, heeft een eigen pagina. Die leest prettig op een klein scherm en is makkelijk door te sturen.',
  nah='Wat we blijven doen', nat='Nieuwe stukken komen erbij en prijzen worden bijgewerkt. We schrijven ook blogs over hun werk en hun exposities. Peter en Lia hoeven de site niet zelf te onderhouden.',
  telalt=('Homepage op een telefoon', 'Pagina van één schilderij op een telefoon', 'Schilderijen te koop op een telefoon'),
  kaart='De website van schilders Peter en Lia van Langen, met galerie, verkoopoverzicht en blog.'),
 en=dict(naam='Van Langen Art', label='Built by us', h1='The Van Langen Art website',
  lead='Peter and Lia van Langen are painters. We built their website, with a gallery, a page of paintings for sale, their exhibitions and a blog. The site is in Dutch.',
  pcalt='Gallery on the Van Langen Art website in a laptop browser',
  rijen=[('van-langen-art-stijl', 0, 'A look of its own', 'Peter and Lia love art deco. So the site is dark green and gold with crisp lines, and a line drawing of the two of them as the logo.', 'Line drawing of Peter and Lia van Langen as a gold logo on dark green'),
         ('van-langen-art-wand', 0, 'The paintings come first', 'The gallery shows each painting with its title, technique and size. Click a painting to see it large.', 'Three paintings by Peter and Lia van Langen in gold frames'),
         ('van-langen-art-prijzen', 0, 'For sale, with all the details', 'Visitors search by title, maker or size and see the price of most works straight away. One button sends a question to their inbox.', 'Paintings for sale with title, technique, size and price')],
  telh='Just as good on a phone', telt='Every painting for sale has its own page. It reads well on a small screen and is easy to share.',
  nah='What we keep doing', nat='New pieces are added and prices are updated. We also write blog posts about their work and their exhibitions. Peter and Lia don’t have to maintain the site themselves.',
  telalt=('Homepage on a phone', 'Page for a single painting on a phone', 'Paintings for sale on a phone'),
  kaart='The website of painters Peter and Lia van Langen, with a gallery, paintings for sale and a blog.')),
'goodfellas': dict(adres='goodfellassimracing.nl', live={'nl': 'https://www.goodfellassimracing.nl/', 'en': 'https://www.goodfellassimracing.nl/en/'},
 kleur='#0b0f10', vlak='#2a1a12', accent='#ff6a2b', inkt='#160a04', pc=('goodfellas-home', '', True),
 tel=('goodfellas-tel2{t}-780.webp', 'goodfellas-mobiel{t}-780.webp', 'goodfellas-tel3{t}-780.webp'), google='goodfellas-google',
 nl=dict(naam='Goodfellas Simracing', label='Communityproject', h1='Goodfellas Simracing, een communityproject',
  lead='Goodfellas is een community voor simracers in Nederland en België. We bouwden de site en houden hem elke week bij.',
  pcalt='Homepage van Goodfellas Simracing in de browser van een laptop',
  # stand uit Google Search Console, 24-9 t/m 23-12-2026
  gh='Steeds vaker gevonden in Google', gt='Stand uit Google Search Console, van 24 september tot en met 23 december 2026.',
  cijfers=[('53.900', 'keer getoond in Google'), ('819', 'keer aangeklikt'), ('5×', 'zo vaak per dag getoond in december als eind september')],
  galt='Grafiek uit Google Search Console met 819 klikken en 53.900 vertoningen in drie maanden, met een stijgende lijn',
  rijen=[('goodfellas-snel', 1, 'Meteen naar wat je zoekt', 'De tools staan bovenaan de homepage. Daaronder vinden bezoekers de meest gelezen gidsen en uitleg voor beginners.', 'Snelle links naar de rekentools en gidsen van Goodfellas'),
         ('goodfellas-reken', 1, 'Een rekentool op maat', 'Een simracer vult zijn scherm en kijkafstand in en ziet direct welke instelling hij nodig heeft. Voor jouw bedrijf kan zo’n tool bijvoorbeeld <a href="/prijscalculator-website/">een prijs uitrekenen</a>.', 'Uitkomst van de rekentool op Goodfellas'),
         ('goodfellas-posters', 1, 'Een shop in dezelfde stijl', 'Bezoekers kiezen een circuit en bestellen een poster, mok of shirt. De shop hoort bij de site en heeft dezelfde kleuren en letters.', 'Drie posters van racecircuits uit de shop van Goodfellas')],
  telh='Net zo makkelijk op je telefoon', telt='De tools, gidsen en shop werken ook op een klein scherm. De knoppen zijn groot genoeg voor je duim.',
  nah='Elke week bijgewerkt', nat='Er komt elke week nieuws bij. De belangrijkste pagina’s staan ook in het Engels, voor racers uit andere landen.',
  telalt=('Rekentool op een telefoon', 'Homepage van Goodfellas op een telefoon', 'Shop van Goodfellas op een telefoon'),
  kaart='Een website met rekentools, gidsen, nieuws en een shop. In drie maanden 53.900 keer getoond in Google.'),
 en=dict(naam='Goodfellas Sim Racing', label='Community project', h1='Goodfellas Sim Racing, a community project',
  lead='Goodfellas is a community for sim racers in the Netherlands and Belgium. We built the site and update it every week.',
  pcalt='Goodfellas Sim Racing homepage in a laptop browser',
  gh='Found on Google more and more', gt='From Google Search Console, September 24 to December 23, 2026.',
  cijfers=[('53,900', 'times shown on Google'), ('819', 'clicks'), ('5×', 'as many daily views on Google in December as in late September')],
  galt='Google Search Console chart with 819 clicks and 53,900 impressions in three months, trending up',
  rijen=[('goodfellas-snel', 1, 'Straight to what you need', 'The tools sit at the top of the homepage. Below them, visitors find the most-read guides and help for beginners.', 'Quick links to the Goodfellas tools and guides'),
         ('goodfellas-reken', 1, 'A custom calculator', 'A sim racer enters their screen and viewing distance and instantly sees the setting they need. For your business, a tool like this could <a href="/en/price-calculator-for-your-website/">work out a price</a>.', 'Result of the calculator on Goodfellas'),
         ('goodfellas-posters', 1, 'A shop in the same style', 'Visitors pick a race track and order a poster, mug or shirt. The shop is part of the site and uses the same colors and fonts.', 'Three race track posters from the Goodfellas shop')],
  telh='Just as easy on a phone', telt='The tools, guides and shop work on a small screen too. The buttons are big enough for your thumb.',
  nah='Updated every week', nat='We add news every week. The main pages are available in Dutch and English, for racers from other countries.',
  telalt=('Calculator on a phone', 'Goodfellas homepage on a phone', 'Goodfellas shop on a phone'),
  kaart='A website with calculators, guides, news and a shop. Shown 53,900 times on Google in three months.')),
'simracingmatch': dict(adres='simracingmatch.com', live={'nl': 'https://simracingmatch.com/', 'en': 'https://simracingmatch.com/'},
 kleur='#101118', vlak='#33190a', accent='#ff6a00', inkt='#160a04', pc=('simracingmatch-home', '', False),
 tel=('simracingmatch-tel2-780.webp', 'simracingmatch-mobiel-780.webp', 'simracingmatch-tel3-780.webp'), google='simracingmatch-google',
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
  kaart='Een Engelstalige website met een keuzehulp, configurator en shop. Online sinds oktober 2026 en al ruim 3.700 keer getoond in Google.'),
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
  kaart='An English website with a product finder, configurator and shop. Live since October 2026 and already shown more than 3,700 times on Google.')),
}
ALG = {
 'nl': dict(home='/', pad='Kruimelpad', open='Open', c1=('/website-maken/', 'Maak een voorbeeldwebsite'), c2=('/website-laten-maken/', 'Website laten maken'), meer='Bekijk ook', lees='Bekijk hoe hij werkt', veeg='Veeg over de grafiek om alles te zien',
  eh='Zo’n site voor jouw bedrijf?', et='Maak gratis een voorbeeld met je eigen bedrijfsnaam, of vraag je website bij ons aan.'),
 'en': dict(home='/en/', pad='Breadcrumb', open='Open', c1=('/en/website-builder/', 'Make an example website'), c2=('/en/website-for-small-business/', 'Have a website built'), meer='See also', lees='See how it works', veeg='Swipe the chart to see all of it',
  eh='A site like this for your business?', et='Make a free example with your own business name, or ask us to build your website.'),
}

def url(slug, taal): return ('/werk/' if taal == 'nl' else '/en/work/') + slug + '/'
def stijl(p): return f'--kb:{p["kleur"]};--kv:{p["vlak"]};--ka:{p["accent"]};--ki:{p["inkt"]}'

def pc(slug, taal, sizes, lui='loading="lazy"', alt=None):
    p = P[slug]; naam, v, tweetalig = p['pc']; b = M + naam + ('-en' if tweetalig and taal == 'en' else '')
    return macbook(f'<img src="{b}-1280.webp{v}" srcset="{b}-640.webp{v} 640w, {b}-1280.webp{v} 1280w" sizes="{sizes}" width="1280" height="800" {lui} decoding="async" alt="{alt or p[taal]["pcalt"]}">', p['adres'])

def tel(slug, taal, i, lui='loading="lazy"', alt=None):
    p = P[slug]; f = p['tel'][i].format(t='-en' if taal == 'en' else '')
    return iphone(f'<img src="{M}{f}" width="780" height="1600" {lui} decoding="async" alt="{p[taal]["telalt"][i] if alt is None else alt}">', p['kleur'])

def kaart(slug, taal):
    p, t = P[slug], P[slug][taal]
    return (f'<a class="wk" href="{url(slug, taal)}" style="{stijl(p)}"><figure class="wk-vlak">{pc(slug, taal, "(max-width:760px) 88vw, 500px")}</figure>'
            f'<span class="wk-tekst"><small>{t["label"]}</small><strong>{t["naam"]}</strong><span>{t["kaart"]}</span><b>{ALG[taal]["lees"]} →</b></span></a>')

def artikel(slug, taal):
    p, t, a = P[slug], P[slug][taal], ALG[taal]
    groot = pc(slug, taal, '(max-width:1100px) 92vw, 900px', 'fetchpriority="high"')
    o = [f'<article class="doc werk case" style="{stijl(p)}">',
         f'<section class="c-kop"><div class="c-in">\n  <nav class="crumbs" aria-label="{a["pad"]}"><a href="{a["home"]}">ToolMatch</a> / <span>{t["naam"]}</span></nav>',
         f'  <h1>{t["h1"]}</h1>\n  <p class="c-lead">{t["lead"]}</p>',
         f'  <div class="pcta"><a class="btn" href="{p["live"][taal]}" target="_blank" rel="noopener">{a["open"]} {p["adres"]}</a><a class="btn ghost" href="{a["c1"][0]}">{a["c1"][1]}</a></div>',
         f'  <div class="c-toneel">{groot}<div class="c-voor">{tel(slug, taal, 1, "", "")}</div></div>\n</div></section>']
    if 'google' in p:
        g = M + p['google'] + ('-en' if taal == 'en' else '')
        o.append(f'<section class="c-google"><div class="c-in">\n  <h2>{t["gh"]}</h2>\n  <p>{t["gt"]}</p>\n  <dl>' + ''.join(f'<div><dt>{w}</dt><dd>{x}</dd></div>' for w, x in t['cijfers']) + '</dl>\n'
                 f'  <div class="c-graf" tabindex="0" role="group" aria-label="{a["veeg"]}"><img src="{g}-1568.webp" srcset="{g}-784.webp 784w, {g}-1568.webp 1568w" sizes="(max-width:760px) 700px, 1060px" width="1568" height="412" loading="lazy" decoding="async" alt="{t["galt"]}"></div>\n</div></section>')
    o.append('<section class="c-rijen"><div class="c-in">')
    for b, tweetalig, k, x, alt in t['rijen']:
        b = M + b + ('-en' if tweetalig and taal == 'en' else '')
        o.append(f'  <div class="c-rij"><div><h2>{k}</h2><p>{x}</p></div><figure><img src="{b}-1200.webp" srcset="{b}-720.webp 720w, {b}-1200.webp 1200w" sizes="(max-width:800px) 92vw, 620px" width="1200" height="720" loading="lazy" decoding="async" alt="{alt}"></figure></div>')
    o.append('</div></section>')
    o.append(f'<section class="c-tel"><div class="c-in"><div class="c-trio">{tel(slug, taal, 0)}{tel(slug, taal, 1)}{tel(slug, taal, 2)}</div>'
             f'<div class="c-teltekst"><div><h2>{t["telh"]}</h2><p>{t["telt"]}</p></div><div><h2>{t["nah"]}</h2><p>{t["nat"]}</p></div></div></div></section>')
    o.append(f'<section class="c-slot"><div class="c-in"><h2>{a["eh"]}</h2><p>{a["et"]}</p><div class="pcta"><a class="btn" href="{a["c1"][0]}">{a["c1"][1]}</a><a class="btn ghost" href="{a["c2"][0]}">{a["c2"][1]}</a></div>'
             f'<h2 class="c-meer">{a["meer"]}</h2><div class="wk-rij">' + ''.join(kaart(x, taal) for x in P if x != slug) + '</div></div></section>\n</article>')
    return '\n'.join(o)

CSS = '''/* Voorbeeldpagina's: cases in de kleuren van het project */
.doc.case{max-width:none;padding:0}.case .c-in{max-width:1120px;margin:0 auto;padding:0 20px}body:has(.case){background-image:none}
.case .c-kop{background:radial-gradient(900px 620px at 72% 62%,var(--kv),transparent 72%),var(--kb);padding:30px 0 0;margin-bottom:clamp(60px,9vw,120px)}
.case .crumbs,.case .crumbs a{color:rgba(255,255,255,.66)}
.case .c-kop h1{color:#fff;font-size:clamp(34px,6.4vw,68px);line-height:1.02;max-width:15em;margin:26px 0 18px;hyphens:manual;text-wrap:balance}
body .case .c-lead{color:rgba(255,255,255,.84);font-size:clamp(17px,1.9vw,21px);line-height:1.5;max-width:36em;margin:0}
.case .pcta{margin:28px 0 0}.case .c-kop .btn,.case .c-slot .btn{min-height:50px;padding:13px 22px;font-size:16px}
.case .c-kop .btn:not(.ghost){background:var(--ka);color:var(--ki);box-shadow:none}.case .c-kop .btn.ghost{background:transparent;color:#fff;border-color:rgba(255,255,255,.36)}
.c-toneel{position:relative;max-width:940px;margin:clamp(40px,6vw,72px) auto 0;transform:translateY(clamp(36px,5vw,64px));margin-top:clamp(4px,2vw,20px)}
.c-toneel .mac{margin:0}.c-voor{position:absolute;right:-1%;bottom:-4%;width:22%}.c-voor .iph{max-width:none}
.case h2{font:400 clamp(25px,3.4vw,38px)/1.1 "Archivo Black",Impact,"Arial Black",sans-serif;letter-spacing:-.02em;margin:0 0 12px;hyphens:manual;text-wrap:balance}
body .case p{font-size:17px;line-height:1.6;margin:0}
.c-google{padding-bottom:clamp(20px,4vw,50px)}.c-google dl{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin:30px 0 26px}
.c-google dt{font:400 clamp(38px,6.6vw,76px)/1 "Archivo Black",Impact,"Arial Black",sans-serif;letter-spacing:-.035em;color:var(--txt)}
.c-google dd{margin:8px 0 0;font-size:16px;line-height:1.4;color:var(--mut);max-width:17em}
.c-graf{background:#fff;border-radius:18px;padding:18px;overflow-x:auto;box-shadow:0 24px 60px -34px rgba(10,20,30,.45)}.c-graf img{display:block;width:100%;min-width:700px;height:auto}
.c-rijen{padding:clamp(44px,7vw,90px) 0}.c-rij{display:grid;grid-template-columns:1fr 1.35fr;gap:clamp(28px,5vw,72px);align-items:center}.c-rij+.c-rij{margin-top:clamp(48px,7vw,100px)}
.c-rij:nth-child(even){grid-template-columns:1.35fr 1fr}.c-rij:nth-child(even)>div{order:2}
.c-rij figure{margin:0;border-radius:20px;overflow:hidden;background:var(--kb);box-shadow:0 34px 70px -40px rgba(10,20,30,.7)}.c-rij img{display:block;width:100%;height:auto}
.c-tel{background:radial-gradient(760px 520px at 50% 34%,var(--kv),transparent 74%),var(--kb);padding:clamp(56px,8vw,100px) 0;overflow:hidden}
.c-trio{display:flex;justify-content:center;align-items:center}.c-trio .iph{flex:0 0 250px;margin:0}.c-trio .iph:nth-child(2){flex-basis:290px;max-width:290px;z-index:2;margin:0 -10px}
.c-trio .iph:nth-child(1){transform:rotate(-5deg)}.c-trio .iph:nth-child(3){transform:rotate(5deg)}
.c-teltekst{display:grid;grid-template-columns:1fr 1fr;gap:28px 64px;margin-top:clamp(48px,6vw,76px)}.case .c-tel h2{color:#fff;font-size:clamp(22px,2.6vw,29px)}body .case .c-tel p{color:rgba(255,255,255,.8)}
.c-slot{padding:clamp(56px,8vw,100px) 0}.case .c-meer{margin-top:clamp(56px,8vw,96px);font-size:clamp(22px,2.6vw,29px)}
@media(max-width:760px){.c-voor{width:27%;right:-1%;bottom:-9%}.c-google dl{grid-template-columns:1fr 1fr;gap:24px 18px}.c-google dl div:first-child{grid-column:1/-1}.c-google dl div:first-child dt{font-size:60px}
.c-graf{margin-right:-20px;border-radius:18px 0 0 18px;padding:14px}.c-rij,.c-rij:nth-child(even){grid-template-columns:1fr;gap:20px}.c-rij:nth-child(even)>div{order:0}.c-rij figure{border-radius:16px}
.c-trio .iph{flex-basis:200px}.c-trio .iph:nth-child(2){flex-basis:236px;margin:0 -34px}.c-teltekst{grid-template-columns:1fr}}
/* kaarten naar de voorbeelden */
.wk-rij{display:grid;grid-template-columns:1fr 1fr;gap:18px;max-width:1120px;margin:22px auto 0}
.wk{display:flex;flex-direction:column;border-radius:22px;overflow:hidden;text-align:left;text-decoration:none!important;background:radial-gradient(460px 330px at 50% 200px,var(--kv),transparent 78%),var(--kb);color:#fff!important}
.wk-vlak{margin:0;padding:34px 26px 26px}.wk-vlak .mac{margin:0}
.wk-tekst{display:flex;flex-direction:column;align-items:flex-start;gap:8px;padding:4px 28px 30px;color:rgba(255,255,255,.8);font-size:16px;line-height:1.5}
.wk-tekst small{font-size:14px;color:var(--ka)}.wk .wk-tekst strong{font:400 25px/1.1 "Archivo Black",Impact,"Arial Black",sans-serif;letter-spacing:-.02em;color:#fff}.wk .wk-tekst b{margin-top:6px;font-weight:600;color:#fff}.wk:hover b{text-decoration:underline}
.wk.breed{display:grid;background:radial-gradient(560px 380px at 30% 60%,var(--kv),transparent 78%),var(--kb);grid-template-columns:1.35fr 1fr;align-items:center;max-width:1120px;margin:22px auto 0}.wk.breed .wk-tekst{padding:28px 34px 28px 10px}
@media(max-width:760px){.wk-rij,.wk.breed{grid-template-columns:1fr}.wk-vlak{padding:26px 18px 22px}.wk-tekst,.wk.breed .wk-tekst{padding:2px 22px 26px}}
/* einde voorbeeldpagina's */
'''

def vervang(pad, patroon, nieuw):
    f = Path(pad); s, n = re.subn(patroon, lambda m: nieuw, f.read_text(), flags=re.S); assert n == 1, (pad, patroon, n); f.write_text(s)

if __name__ == '__main__':
    for slug in P:
        for taal in ALG:
            vervang(url(slug, taal).strip('/') + '/index.html', r'<article class="doc werk.*?</article>', artikel(slug, taal))
    for taal, paden in (('nl', ('index.html', 'website-laten-maken/index.html')), ('en', ('en/index.html', 'en/website-for-small-business/index.html'))):
        eigen = '<!--werk-eigen--><div class="wk-rij">' + kaart('goodfellas', taal) + kaart('simracingmatch', taal) + '</div><!--/werk-eigen-->'
        for pad in paden:
            vervang(pad, r'<!--werk-eigen-->.*?<!--/werk-eigen-->', eigen)
        vervang(paden[1], r'<!--werk-->.*?<!--/werk-->', '<!--werk-->' + kaart('van-langen-art', taal).replace('class="wk"', 'class="wk breed"') + '<!--/werk-->')
    zet_apparaten()
    c = Path('style.css'); s = c.read_text()
    for blok in (r'/\* Gemaakt werk \(Van Langen Art\) \*/\n.*?@media\(max-width:760px\)\{\.werk-blok[^\n]*\n', r'/\* Eigen projecten:.*?/\* einde eigen projecten \*/\n', r"/\* Voorbeeldpagina's:.*?/\* einde voorbeeldpagina's \*/\n"):
        s = re.sub(blok, '', s, flags=re.S)
    c.write_text(s.rstrip('\n') + '\n' + CSS)
