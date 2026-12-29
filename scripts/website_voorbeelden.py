#!/usr/bin/env python3
"""Overzicht van alle voorbeeldsites: /website-voorbeelden/ en /en/website-examples/ (29-12-2026).
Vier topvoorbeelden (scripts/topvoorbeelden.py) met een filmpje, 14 voorbeelden per branche (scripts/voorbeeldsites.py) en het eigen werk.
Zoekvolume Ahrefs 29-12-2026: NL 'website voorbeelden' en 'webshop voorbeeld' >100 (Easy), 'mooie/goede website voorbeelden' <100;
VS 'ecommerce website examples' >1000 (Easy), 'website examples' >1000 (Medium), 'business/small business website examples' >100.
Filmpjes en stilstaande beelden: media/voorbeeldsite/top-<naam>-<taal>.mp4 en .webp (scripts/topvoorbeelden_film.cjs).
Draai vanuit de repo-root: python3 scripts/website_voorbeelden.py, python3 scripts/oplossingen.py"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koopwoord_paginas as kp  # noqa: E402

GEMAAKT, DATUM = '2026-12-29', '2026-12-29'
BRANCHE = [('kapper', 'Kapper', 'Hair salon'), ('horeca', 'Restaurant', 'Restaurant'), ('installateur', 'Installateur', 'HVAC and plumbing'), ('aannemer', 'Aannemer', 'Contractor'), ('hovenier', 'Hovenier', 'Landscaper'),
           ('auto', 'Autobedrijf', 'Auto repair shop'), ('makelaar', 'Makelaar', 'Real estate agent'), ('advocaat', 'Advocaat', 'Law firm'), ('notaris', 'Notaris', 'Notary office'), ('administratie', 'Administratiekantoor', 'Accounting firm'),
           ('fysio', 'Fysiotherapeut', 'Physiotherapy'), ('schoon', 'Schoonmaakbedrijf', 'Cleaning company'), ('transport', 'Transportbedrijf', 'Transport company'), ('webshop', 'Webshop', 'Online store')]
WERK = [('van-langen-art', 'Van Langen Art', 'van-langen-art-home-640', 'van-langen-art-home-640'), ('goodfellas', 'Goodfellas Simracing', 'goodfellas-home-640', 'goodfellas-home-en-640'), ('simracingmatch', 'SimracingMatch', 'simracingmatch-home-640', 'simracingmatch-home-640')]
# map, EN-map, achtergrond, tekstkleur, knopkleur, knoptekst
TOP = [('kamer-en-ketel', 'kamer-en-ketel', '#dfe8f3', '#12142b', '#12142b', '#fff'), ('nagloed', 'nagloed', '#5b1216', '#ffe6d6', '#eeb999', '#2a0809'),
       ('eb-en-ontbijt', 'ebb-and-breakfast', '#0e2f2d', '#eaf2f0', '#e6b04a', '#0e2f2d'), ('peer-en-kap', 'peer-en-kap', '#dcd3fa', '#1c1638', '#1c1638', '#fff')]

NL = dict(lang='nl', pad='/website-voorbeelden/', alt='/en/website-examples/', auteur='Joris Veenstra', datum=DATUM,
 title='Website voorbeelden: probeer 18 sites zelf uit | ToolMatch',
 desc='Website voorbeelden om zelf uit te proberen: kies een tafel, boek een kamer, vul een winkelwagen of bekijk jouw branche. Zo’n site kan ook voor jou.',
 h1='Website voorbeelden die je zelf kunt proberen', crumb='Website voorbeelden',
 answer='Hier staan vier complete voorbeeldsites met een eigen stijl en iets wat echt werkt. Kies een tafel, boek een kamer, vul een winkelwagen of loop door een huis. Daaronder vind je 14 voorbeelden per branche en drie sites die nu al draaien. Alles is gemaakt door ToolMatch, en we maken er graag een voor jouw bedrijf.',
 knop=('/website-maken/', 'Zie jouw eigen voorbeeld'), knop2=('#branches', 'Kies je branche'), open='Open de site',
 top=[('Installateur: klanten lopen door het huis', 'Bezoekers scrollen door een opengewerkt huis, van de warmtepomp buiten tot de panelen op het dak. Ze tikken aan wat ze nodig hebben en sturen het in één keer op. Jij weet meteen waar de aanvraag over gaat.', 'Kamer & Ketel'),
      ('Restaurant: gasten kiezen zelf hun tafel', 'Op de plattegrond zien gasten welke tafels vrij zijn. Tikken ze er een aan, dan gaat daar de kaars branden. De reservering komt binnen met naam, tijd en tafelnummer.', 'Nagloed'),
      ('Bed and breakfast: kijken, kiezen en boeken', 'De site begint om drie uur ’s middags en eindigt met ontbijt op bed. Daarna kiest de gast een kamer en vrije nachten, en boekt rechtstreeks bij jou. Dan betaal je geen commissie aan een boekingssite.', 'Eb & Ontbijt'),
      ('Webshop voorbeeld: eerst aanzetten, dan bestellen', 'Elke lamp kun je aan en uit zetten, in drie kleuren bekijken en in je tas doen. Met één knop gaat het licht in de hele winkel uit. De bestelling komt compleet binnen, met aantallen en het totaalbedrag.', 'Peer & Kap')],
 bkop='Mooie website voorbeelden per branche', btekst='Bekijk hoe een site voor jouw vak eruitziet. In het echt krijgt hij jouw naam, teksten, kleuren en foto’s.',
 goedkop='Goede website voorbeelden: waar let je op?', goed=[('Je snapt hem in vijf seconden', 'Op de eerste blik zie je wat het bedrijf doet en wat je er kunt doen. Bij de installateur is dat één huis met zes dingen die je kunt laten plaatsen.'),
  ('Je kunt meteen iets doen', 'Een bezoeker die een tafel kiest of een datum aantikt, is al halverwege. Dat werkt beter dan een contactformulier onderaan de pagina.'),
  ('Hij werkt met één duim', 'De meeste mensen kijken op hun telefoon. Pak de jouwe er eens bij en probeer een kamer te boeken bij Eb & Ontbijt.'),
  ('Hij lijkt op niemand anders', 'Een restaurant mag gloeien en een lampenwinkel mag knallen. Daarom hebben deze vier sites elk een eigen letter, kleur en manier van bewegen.')],
 wkop='Websites die nu al draaien', wtekst='Deze sites hebben we gemaakt en kun je gewoon bezoeken. Per site lees je wat we deden.',
 pkop='Wat kost zo’n website?', ptekst='Een website van ToolMatch kost €49 per maand, met teksten, hosting en onderhoud erbij. Je kunt elke maand opzeggen. Wil je ook dat bezoekers er een tafel, een kamer of een product kunnen kiezen en bestellen? Vertel wat je nodig hebt, dan hoor je vooraf wat het kost. Prijzen excl. btw.',
 pknop=[('/website-laten-maken/#aanvragen', 'Vraag je website aan'), ('/prijzen/', 'Bekijk de prijzen')],
 faq=[('Kan ik zo’n voorbeeld voor mijn eigen bedrijf krijgen?', 'Ja. We nemen het idee over, maar niet het uiterlijk. Je krijgt een eigen stijl, eigen teksten en foto’s, en de onderdelen die bij jouw werk passen.'),
      ('Bestaan de bedrijven in de vier voorbeelden echt?', 'Nee. Kamer & Ketel, Nagloed, Eb & Ontbijt en Peer & Kap hebben we bedacht om te laten zien wat er kan. Van Langen Art, Goodfellas en SimracingMatch zijn echte sites die je nu kunt bezoeken.'),
      ('Kan ik eerst zien hoe mijn eigen website wordt?', 'Ja, gratis. Vul je huidige website in bij <a href="/website-maken/">website maken met gratis voorbeeld</a> en je ziet binnen 2 minuten een eerste versie met je eigen teksten.'),
      ('Kunnen klanten ook echt boeken of betalen op mijn site?', 'Ja. Een reservering of boeking komt in je mail of agenda. Voor een webshop koppelen we een betaaldienst zoals Mollie, zodat klanten met iDEAL kunnen betalen. Wat dat voor jouw site kost, hoor je vooraf.'),
      ('Kan ik de tekst en foto’s later zelf aanpassen?', 'Ja. Je klikt op een tekst of foto, past hem aan en het staat meteen online. Je kunt het <a href="/mijn-site/#proef">hier uitproberen</a>.')],
 endkop='Hoe ziet die van jou eruit?', endtekst='Vul je huidige website in en zie binnen 2 minuten een eerste versie. Dat is gratis en je zit nergens aan vast.', endknoppen=[('/website-maken/', 'Zie jouw eigen voorbeeld'), ('/website-laten-maken/', 'Wij maken hem voor je')],
 meer=[('/website-laten-maken/', 'Website laten maken'), ('/website-vernieuwen/', 'Website vernieuwen'), ('/website-laten-maken-zzp/', 'Website laten maken voor zzp'), ('/prijscalculator-website/', 'Prijscalculator op je website'), ('/prijzen/', 'Prijzen')])

EN = dict(lang='en', pad='/en/website-examples/', alt='/website-voorbeelden/', auteur='Joris Veenstra', datum=DATUM,
 title='Business website examples: try 18 sites | ToolMatch',
 desc='Business website examples you can try yourself: choose a table, book a room, fill a shopping bag or see your own industry. We can build one for you too.',
 h1='Business website examples you can try yourself', crumb='Website examples',
 answer='Here are four complete example sites, each with its own style and something that really works. Choose a table, book a room, fill a shopping bag or walk through a house. Below you’ll find 14 examples by industry and three sites that are live today. ToolMatch made all of them, and we’d love to make one for your business.',
 knop=('/en/website-builder/', 'See your own example'), knop2=('#industries', 'Choose your industry'), open='Open the site',
 top=[('HVAC and plumbing: customers walk through the house', 'Visitors scroll through a cutaway house, from the heat pump outside to the panels on the roof. They tap what they need and send it all at once. You know right away what the request is about.', 'Kamer & Ketel'),
      ('Restaurant: guests choose their own table', 'The floor plan shows guests which tables are free. Tap one and its candle lights up. The booking comes in with a name, a time and a table number.', 'Nagloed'),
      ('Bed and breakfast: look, choose and book', 'The site opens at three in the afternoon and ends with breakfast in bed. Then the guest picks a room and free nights, and books directly with you. That means no commission to a booking site.', 'Ebb & Breakfast'),
      ('Ecommerce website example: switch it on, then order', 'Every lamp can be switched on and off, viewed in three colors and added to the bag. One button turns off the lights in the whole shop. The order comes in complete, with quantities and the total.', 'Peer & Kap')],
 bkop='Small business website examples by industry', btekst='See what a site for your line of work looks like. The real one gets your name, copy, colors and photos.',
 goedkop='What makes a good website example?', goed=[('You get it in five seconds', 'One look tells you what the business does and what you can do there. For the HVAC company that is one house with six things you can have installed.'),
  ('You can do something right away', 'A visitor who picks a table or taps a date is already halfway there. That beats a contact form at the bottom of the page.'),
  ('It works with one thumb', 'Most people look on their phone. Grab yours and try booking a room at Ebb & Breakfast.'),
  ('It looks like nobody else', 'A restaurant may glow and a lamp shop may shout. That’s why each of these four sites has its own typeface, color and way of moving.')],
 wkop='Websites that are live today', wtekst='We made these sites and you can visit them right now. Each page tells you what we did.',
 pkop='What does a website like this cost?', ptekst='A ToolMatch website costs $49 a month, with copy, hosting and maintenance included. You can cancel any month. Do you also want visitors to choose and order a table, a room or a product? Tell us what you need and you’ll know the price up front. Prices exclude tax.',
 pknop=[('/en/website-builder/', 'See your own example'), ('/en/pricing/', 'See pricing')],
 faq=[('Can I get one of these examples for my own business?', 'Yes. We reuse the idea, not the look. You get your own style, your own copy and photos, and the parts that suit your work.'),
      ('Are the businesses in the four examples real?', 'No. We made up Kamer & Ketel, Nagloed, Ebb & Breakfast and Peer & Kap to show what is possible. Van Langen Art, Goodfellas and SimracingMatch are real sites you can visit today.'),
      ('Can I see what my own website would look like first?', 'Yes, for free. Enter your current website in our <a href="/en/website-builder/">website builder with a free example</a> and you’ll see a first version with your own copy within 2 minutes.'),
      ('Can customers really book or pay on my site?', 'Yes. A reservation or booking lands in your inbox or calendar. For an online store we connect a payment provider, so customers can pay by card. You’ll know what that costs for your site up front.'),
      ('Can I change the text and photos myself later?', 'Yes. Click a text or photo, change it and it’s live right away. You can <a href="/en/my-site/#demo">try it here</a>.')],
 endkop='What will yours look like?', endtekst='Enter your current website and see a first version within 2 minutes. It’s free and there’s no obligation.', endknoppen=[('/en/website-builder/', 'See your own example'), ('/en/website-for-small-business/', 'We build it for you')],
 meer=[('/en/website-for-small-business/', 'Small business website design'), ('/en/website-redesign/', 'Website redesign'), ('/en/contractor-website-design/', 'Contractor website design'), ('/en/price-calculator-for-your-website/', 'Price calculator for your website'), ('/en/pricing/', 'Pricing')])

e = kp.html.escape


def bouw(p):
    nl = p['lang'] == 'nl'
    t = lambda a, b: a if nl else b
    slug = {s['key']: s[p['lang']]['slug'] for s in json.loads(kp.lees('scripts/data/voorbeeldsites.json'))}
    url, alt = 'https://toolmatch.nl' + p['pad'], 'https://toolmatch.nl' + p['alt']
    basis = t('/website-voorbeeld/', '/en/website-example/')
    h = kp.head(p, p['lang'], url, alt).replace('"datePublished": "2026-12-20"', f'"datePublished": "{GEMAAKT}"').replace('https://toolmatch.nl/og.jpg', f'https://toolmatch.nl/media/voorbeeldsite/top-og-{p["lang"]}.jpg')
    lijst = {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x[0], "url": f'https://toolmatch.nl{basis}{TOP[i][0 if nl else 1]}/'} for i, x in enumerate(p['top'])]}
    assert h.count('"@graph": [') == 1
    h = h.replace('"@graph": [', '"@graph": [' + json.dumps(lijst, ensure_ascii=False) + ', ')
    tpl = t('offertes-automatiseren-met-ai/index.html', 'en/automate-quotes-with-ai/index.html')
    kop, n = re.subn(r'<a class="btn sm" href="[^"]*">[^<]*</a>', f'<a class="btn sm" href="{p["knop"][0]}">{p["knop"][1]}</a>', kp.header_nav(tpl, p['alt']))
    assert n == 1
    top = ''
    for i, ((m, me, k, ink, kn, kt), (kop2, tekst, naam)) in enumerate(zip(TOP, p['top'])):
        u, b = f'{basis}{m if nl else me}/', f'/media/voorbeeldsite/top-{m}-{p["lang"]}'
        laden = 'fetchpriority="high"' if not i else 'loading="lazy"'
        top += f'''<section class="vbs" style="--k:{k};--i:{ink};--kn:{kn};--kt:{kt}"><div class="vbs-t"><h2>{e(kop2)}</h2><p>{e(tekst)}</p><p><a class="btn" href="{u}">{t("Open", "Open")} {e(naam)}</a></p></div>
<a class="vbs-b" href="{u}" tabindex="-1" aria-hidden="true"><img src="{b}.webp" width="1280" height="800" alt="" {laden} decoding="async"><video data-src="{b}.mp4" muted loop playsinline preload="none"></video></a></section>
'''
    tegel = lambda href, img, w, hh, naam: f'<a href="{href}"><img src="{img}" width="{w}" height="{hh}" alt="" loading="lazy" decoding="async"><b>{e(naam)}</b></a>'
    br = ''.join(tegel(f'{basis}{slug[k]}/', f'/media/voorbeeldsite/{k}-{p["lang"]}.webp', 1280, 800, t(a, b)) for k, a, b in BRANCHE)
    wk = ''.join(tegel(t(f'/werk/{m}/', f'/en/work/{m}/'), f'/media/werk/{t(a, b)}.webp', 640, 400, naam) for m, naam, a, b in WERK)
    knoppen = lambda l: ''.join(f'<a class="btn{" ghost" if i else ""}" href="{u}">{x}</a>' for i, (u, x) in enumerate(l))
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in p['faq'])
    goed = ''.join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in p['goed'])
    j, mnd, d = p['datum'].split('-')
    body = f'''{kop}<main id="main" class="page">
<article class="doc vb">
  <nav class="crumbs" aria-label="{t('Kruimelpad', 'Breadcrumb')}"><a href="{t('/', '/en/')}">ToolMatch</a> / <span>{p['crumb']}</span></nav>
  <h1>{p['h1']}</h1>
  <p class="answer">{p['answer']}</p>
  <div class="pcta">{knoppen([p['knop'], p['knop2']])}</div>
{top}<h2 id="{t('branches', 'industries')}">{p['bkop']}</h2>
<p>{p['btekst']}</p>
<div class="vbs-r">{br}</div>
<h2>{p['goedkop']}</h2>
<ul class="vbs-g">{goed}</ul>
<h2>{p['wkop']}</h2>
<p>{p['wtekst']}</p>
<div class="vbs-r">{wk}</div>
<h2 id="{t('kosten', 'cost')}">{p['pkop']}</h2>
<p>{p['ptekst']}</p>
<div class="pcta">{knoppen(p['pknop'])}</div>
<h2>{t('Veelgestelde vragen', 'Frequently asked questions')}</h2>
  <div class="faq">{faq}</div>
  <p class="byline">{t('Door', 'By')} {p['auteur']} · {t('bijgewerkt', 'updated')} <time datetime="{p['datum']}">{int(d)} {t('december', 'December')} {j}</time></p>
  <div class="endcta"><h2>{p['endkop']}</h2><p>{p['endtekst']}</p><div class="pcta">{knoppen(p['endknoppen'])}</div></div>
  <nav class="meer" aria-label="{t('Meer onderwerpen', 'More topics')}"><h2>{t('Meer lezen', 'Read more')}</h2><ul>{''.join(f'<li><a href="{u}">{x}</a></li>' for u, x in p['meer'])}</ul></nav>
</article>
</main>'''
    # filmpjes laden pas als ze in beeld komen, en niet bij 'minder beweging' of databesparing
    js = '''<script>
(function(){var v=[].slice.call(document.querySelectorAll(".vbs video"));if(!("IntersectionObserver" in window)||matchMedia("(prefers-reduced-motion:reduce)").matches||(navigator.connection&&navigator.connection.saveData))return;
var o=new IntersectionObserver(function(l){l.forEach(function(x){var e=x.target;if(x.isIntersecting){if(!e.src){e.src=e.dataset.src;e.onplaying=function(){e.classList.add("aan")}}var p=e.play();if(p)p.catch(function(){})}else e.pause()})},{threshold:.35});v.forEach(function(e){o.observe(e)})})();
</script>'''
    foot = kp.footer(tpl)
    assert foot.count('</body>') == 1
    pad = os.path.join(kp.ROOT, p['pad'].strip('/'), 'index.html')
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    open(pad, 'w', encoding='utf-8').write(h + body + foot.replace('</body>', js + '\n</body>'))
    print(p['pad'], 'titel', len(p['title']), 'omschrijving', len(p['desc']), 'antwoord', len(p['answer'].split()))


if __name__ == '__main__':
    bouw(NL); bouw(EN)
    import subprocess  # zonder deze stap staan de twee pagina's in de oude vormgeving
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'oplossingen.py')], check=True)
