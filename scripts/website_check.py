# -*- coding: utf-8 -*-
"""Gratis websitecheck, NL /website-check/ + EN /en/website-grader/ (25-12-2026).
Zoekvolume Ahrefs keyword generator 25-12: NL 'website check' >100 (Hard), 'website analyse' >100 (Easy),
'mobile friendly website check' >100, 'website checken' >100 (Hard); VS 'website grader' >1000 (Easy),
'free website audit' >1000 (Hard), 'how to do a website audit' >1000 (Easy).
De check zelf: websitecheck.js (site) + scripts/workers/tm-websitecheck.js (check.aitoolmatch.nl).
Draai vanuit de repo-root: python3 scripts/website_check.py"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koopwoord_paginas as kp  # noqa: E402

ISO, DNL, DEN = '2026-12-25', '25 december 2026', '25 December 2026'
JSV = '1'
CSS = '''<style>
.doc.wc>*{max-width:760px;margin-left:auto;margin-right:auto}
.wc-form{background:#fff;border:1px solid var(--line2);border-radius:18px;padding:22px;margin:22px auto 10px;box-shadow:0 30px 60px -34px rgba(0,0,0,.28)}
.wc-form label{display:block;font-weight:600;font-size:16px;color:var(--txt);margin-bottom:8px}
.wc-rij{display:flex;gap:10px}.wc-rij input{flex:1;min-width:0;min-height:52px;font-size:17px}.wc-rij .btn{min-height:52px;white-space:nowrap;background:var(--g);color:var(--g-ink)}
.wc-rij .btn[disabled]{opacity:.6;cursor:progress}
#wc-msg{min-height:24px;margin:10px 0 0;font-size:15px}
#wc-uit{scroll-margin-top:80px;margin-top:18px;margin-bottom:34px}
.wc-kop{display:flex;gap:20px;align-items:center}.wc-kop h2{margin:0 0 6px!important;overflow-wrap:anywhere}.wc-kop h2:focus{outline:none}.wc-kop p{margin:0!important}
.wc-score{flex:0 0 112px;height:112px;border-radius:50%;display:grid;place-content:center;text-align:center;border:8px solid #1d7a3a;background:#fff}
.wc-score b{font:400 36px/1 "Archivo Black",sans-serif;color:var(--txt)}.wc-score span{font-size:12px;color:var(--mut)}
.wc-score.l{border-color:#d98a00}.wc-score.f{border-color:#c62f2f}
.doc .wc-groepen{list-style:none;padding:0;margin:22px 0;display:grid;grid-template-columns:repeat(5,1fr);gap:10px}
.doc .wc-groepen li{margin:0;background:#fff;border:1px solid var(--line2);border-top:4px solid #1d7a3a;border-radius:10px;padding:12px}
.doc .wc-groepen li.l{border-top-color:#d98a00}.doc .wc-groepen li.f{border-top-color:#c62f2f}
.wc-groepen b{display:block;font-size:14px;line-height:1.3;color:var(--txt)}.wc-groepen span{font-size:13px;color:var(--mut)}
.doc .wc-lijst{list-style:none;padding:0;margin:12px 0;display:grid;gap:10px}
.doc .wc-lijst li{margin:0;background:#fff;border:1px solid var(--line2);border-left:4px solid #d98a00;border-radius:10px;padding:14px 16px}
.doc .wc-lijst li.f{border-left-color:#c62f2f}.wc-lijst b{color:var(--txt);overflow-wrap:anywhere}.doc .wc-lijst p{margin:4px 0 0;font-size:15px}
.wc-meer{border-top:1px solid var(--line2);padding:12px 0}.wc-meer summary{cursor:pointer;font-weight:600;min-height:28px}
.doc .wc-goed{list-style:none;padding:0;margin:10px 0}.doc .wc-goed li{margin:4px 0;overflow-wrap:anywhere}.wc-goed li:before{content:"✓";color:#1d7a3a;font-weight:700;margin-right:8px}
.wc-cta{background:#eafbef;border:1px solid #bfe8cb;border-radius:16px;padding:22px;margin-top:20px}.doc .wc-cta h3{margin:0 0 6px}.wc-cta .pcta{margin-top:14px;justify-content:flex-start}
.wc .lpform{position:static;max-width:560px;margin:26px auto}
@media(max-width:700px){.wc .tabel table{min-width:0;font-size:14px}.wc .tabel th,.wc .tabel td{padding-left:4px;padding-right:6px;hyphens:auto}.wc-rij{flex-direction:column}.doc .wc-groepen{grid-template-columns:1fr 1fr}.wc-kop{gap:14px}.wc-score{flex-basis:92px;height:92px;border-width:6px}.wc-score b{font-size:29px}.wc-cta .btn{width:100%}}
</style>'''

NL = dict(
 lang='nl', pad='/website-check/', alt='/en/website-grader/', auteur='Joris Veenstra',
 title='Website check: gratis analyse van je website',
 desc='Doe de gratis website check: zie direct hoe je site scoort op telefoon, snelheid, veiligheid en Google, en wat je als eerste moet aanpakken.',
 crumb='Website check', h1='Gratis website check: zie wat er beter kan',
 answer='Vul je webadres in. Binnen een halve minuut zie je hoe je homepage scoort op telefoon, snelheid, veiligheid en Google. Bij elk punt staat wat je eraan doet. Gratis en zonder e-mailadres.',
 label='Adres van je website', ph='jouwbedrijf.nl', knop='Check mijn website',
 inhoud='''<h2>Wat we controleren</h2>
<p>We openen je homepage zoals een bezoeker dat doet en lopen ruim twintig punten na. Zwaar tellen de punten waar je klanten door verliest, zoals een site die niet op een telefoon past.</p>
<div class="tabel"><table><thead><tr><th>Onderdeel</th><th>Waar we op letten</th><th>Waarom het telt</th></tr></thead><tbody>
<tr><td>Telefoon</td><td>Past de pagina op het scherm, kun je inzoomen, is je nummer aan te tikken</td><td>Wie moet schuiven en zoomen, is snel weg</td></tr>
<tr><td>Snelheid</td><td>Reactietijd van de server, zware foto’s, aantal scripts</td><td>Elke seconde wachten kost bezoekers</td></tr>
<tr><td>Veiligheid</td><td>Https, doorverwijzing, verouderd WordPress, Joomla of jQuery</td><td>Een waarschuwing in de browser schrikt af</td></tr>
<tr><td>Google</td><td>Titel, omschrijving, koppen, sitemap, bedrijfsgegevens</td><td>Zo snapt Google wat je doet en waar</td></tr>
<tr><td>Actueel</td><td>Jaartal onderaan, oude techniek, bezoekcijfers die stilstaan</td><td>Een oude site roept twijfel op</td></tr>
</tbody></table></div>
<h2>Wat is een goede score?</h2>
<ul><li><strong>85 of hoger.</strong> Technisch zit je homepage goed. Werk de losse punten bij en laat hem verder met rust.</li><li><strong>60 tot 85.</strong> De basis klopt. Meestal kan je webbouwer de punten in een paar uur oplossen.</li><li><strong>Onder de 60.</strong> Er speelt iets groots, zoals geen beveiligde verbinding of geen mobiele versie. Vergelijk dan de kosten van repareren met die van een nieuwe site.</li></ul>
<h2>Mobile friendly website check: zo doe je dat nu</h2>
<p>Google had er jarenlang een losse test voor, maar is daar <a href="https://searchengineland.com/google-officially-drops-mobile-usability-report-mobile-friendly-test-tool-and-mobile-friendly-test-api-435377" rel="noopener" target="_blank">mee gestopt</a>. Onze check kijkt of je pagina zich aanpast aan het scherm. Doe daarna zelf de proef op je telefoon:</p>
<ol class="stappen"><li>Open je site op 4G of 5G, dus zonder wifi.</li><li>Lees de eerste alinea. Moet je inzoomen, dan is de tekst te klein.</li><li>Tik op je telefoonnummer. Begint hij te bellen?</li><li>Vul met je duim je eigen contactformulier in en verstuur het.</li></ol>
<h2>Zelf een website analyse doen</h2>
<p>Een automatische check ziet de techniek. Of je site klanten overtuigt, zie je alleen met eigen ogen. Loop deze vijf vragen na:</p>
<ol class="stappen"><li><strong>Is in vijf seconden duidelijk wat je doet?</strong> Laat je homepage kort aan iemand zien die je bedrijf niet kent en vraag wat je verkoopt.</li><li><strong>Staat er waar je werkt?</strong> Klanten zoeken op vak en plaats. Noem je werkgebied bovenaan.</li><li><strong>Kloppen je diensten en prijzen nog?</strong> Haal weg wat je niet meer doet.</li><li><strong>Zijn de foto’s van jou?</strong> Eigen werk overtuigt meer dan gekochte plaatjes.</li><li><strong>Is de volgende stap duidelijk?</strong> Bellen, mailen of een offerte aanvragen: kies er één en zet hem bovenaan.</li></ol>
<h2>Repareren of vernieuwen?</h2>
<p>Een ontbrekende omschrijving of een te zware foto los je zo op. Past je site niet op een telefoon en draait hij op oude software, dan is <a href="/website-vernieuwen/">je website vernieuwen</a> vaak verstandiger. Bij ToolMatch kost dat €49 per maand excl. btw, met hosting en <a href="/website-onderhoud/">onderhoud</a> erbij. Met het <a href="/start-2027/">startaanbod 2027</a> zijn de eerste drie maanden gratis.</p>''',
 formkop='Laat ToolMatch het regelen', formtekst='Stuur je uitslag mee. Binnen 1 werkdag hoor je wat we kunnen doen en wat het kost.',
 faq=[('Is de website check echt gratis?', 'Ja. Je hebt geen account nodig en we vragen niet om je e-mailadres. Alleen als je zelf een aanvraag stuurt, krijgen we je gegevens.'),
      ('Bewaren jullie mijn webadres?', 'Nee. De uitslag blijft 10 minuten in een tijdelijk geheugen en verdwijnt daarna. We houden niet bij welk adres je invult.'),
      ('Controleert de check mijn hele website?', 'Nee, alleen je homepage. Daar komen de meeste bezoekers binnen. Een ander onderdeel van je site kan dus beter of slechter zijn.'),
      ('Kijkt de check ook of mijn site er mooi uitziet?', 'Nee. We zien wel sporen van een oude site, zoals een oud jaartal of verouderde techniek. Of het ontwerp bij je bedrijf past, beoordeel je beter zelf.'),
      ('Kan ik hiermee zien of een webshop betrouwbaar is?', 'Nee, daar is deze check niet voor. De KvK legt uit <a href="https://www.kvk.nl/veilig-zakendoen/geld-kwijt-en-niets-ontvangen-zo-herken-je-een-nepwebshop/" rel="noopener" target="_blank">hoe je een nepwebshop herkent</a>.'),
      ('Waarom lukt de check niet bij mijn website?', 'Sommige websites houden automatische bezoekers tegen. Dan geven we liever geen score dan een verkeerde.'),
      ('Hoe vaak moet ik mijn website controleren?', 'Twee keer per jaar is voor de meeste kleine bedrijven genoeg. Doe het ook na een grote wijziging of een verhuizing naar andere hosting.')],
 meer=[('/website-vernieuwen/', 'Website vernieuwen'), ('/website-onderhoud/', 'Website onderhoud'), ('/website-laten-maken/', 'Website laten maken'), ('/website-laten-maken-zzp/', 'Website voor zzp'),
       ('/website-maken/', 'Gratis voorbeeldwebsite'), ('/google-bedrijfsprofiel/', 'Google Bedrijfsprofiel aanmaken'), ('/start-2027/', 'Start 2027: 3 maanden gratis'), ('/prijzen/', 'Prijzen')])

EN = dict(
 lang='en', pad='/en/website-grader/', alt='/website-check/', auteur='Joris Veenstra',
 title='Free website grader: audit your business website',
 desc='Grade your website for free. See how your homepage scores on mobile, speed, security and Google, and what to fix first. No email needed.',
 crumb='Website grader', h1='Free website grader: see what to fix first',
 answer='Enter your web address. Within half a minute you’ll see how your homepage scores on mobile, speed, security and Google, with a plain-English fix for every point. Free, and we don’t ask for your email.',
 label='Your website address', ph='yourcompany.com', knop='Grade my website',
 inhoud='''<h2>What the website grader checks</h2>
<p>We open your homepage the way a visitor would and go through more than twenty points. Problems that cost you customers weigh the most, such as a site that doesn’t fit a phone screen.</p>
<div class="tabel"><table><thead><tr><th>Area</th><th>What we look at</th><th>Why it matters</th></tr></thead><tbody>
<tr><td>Mobile</td><td>Does the page fit the screen, can people zoom, can they tap your number</td><td>Visitors who have to pinch and scroll leave</td></tr>
<tr><td>Speed</td><td>Server response time, heavy images, number of scripts</td><td>Every second of waiting costs you visitors</td></tr>
<tr><td>Security</td><td>Https, redirects, outdated WordPress, Joomla or jQuery</td><td>A browser warning scares people off</td></tr>
<tr><td>Google</td><td>Title, description, headings, sitemap, business details</td><td>It tells Google what you do and where</td></tr>
<tr><td>Up to date</td><td>Year in the footer, old technology, statistics that stopped</td><td>An old site raises doubts</td></tr>
</tbody></table></div>
<h2>What is a good score?</h2>
<ul><li><strong>85 or higher.</strong> Your homepage is in good technical shape. Fix the loose ends and leave it alone.</li><li><strong>60 to 85.</strong> The basics are right. A web developer can usually fix the rest in a few hours.</li><li><strong>Below 60.</strong> Something big is wrong, such as no secure connection or no mobile version. Compare the cost of repairs with the cost of a new site.</li></ul>
<h2>How to do a website audit yourself</h2>
<p>An automatic check sees the technology. Whether your site convinces customers is something only a person can judge. Ask these five questions:</p>
<ol class="stappen"><li><strong>Is it clear within five seconds what you do?</strong> Show your homepage to someone who doesn’t know your business and ask what you sell.</li><li><strong>Does it say where you work?</strong> Customers search by trade and town. Put your service area near the top.</li><li><strong>Are your services and prices still right?</strong> Remove what you no longer offer.</li><li><strong>Are the photos yours?</strong> Your own work convinces more than stock images.</li><li><strong>Is the next step obvious?</strong> Call, email or request a quote: pick one and put it at the top.</li></ol>
<h2>Check your site on your own phone</h2>
<p>Google used to offer a separate mobile-friendly test, but <a href="https://searchengineland.com/google-officially-drops-mobile-usability-report-mobile-friendly-test-tool-and-mobile-friendly-test-api-435377" rel="noopener" target="_blank">it has retired it</a>. Our grader checks whether your page adapts to the screen. Then try it yourself: switch off wifi, open your site, tap your phone number and send yourself a message through your contact form.</p>
<h2>Repair or redesign?</h2>
<p>A missing description or a heavy photo is a quick fix. If your site doesn’t fit a phone and runs on old software, a <a href="/en/website-redesign/">website redesign</a> is often the better choice. At ToolMatch that costs $49 a month, with hosting and <a href="/en/website-maintenance/">maintenance</a> included. With the <a href="/en/start-2027/">Start 2027 offer</a> the first three months are free.</p>''',
 formkop='Let ToolMatch fix it', formtekst='Send your result along. Within 1 working day you’ll hear what we can do and what it costs.',
 faq=[('Is the website grader really free?', 'Yes. You don’t need an account and we don’t ask for your email address. We only get your details if you send us a request.'),
      ('Do you store my web address?', 'No. The result stays in temporary memory for 10 minutes and then disappears. We don’t keep a record of the address you enter.'),
      ('Does it audit my whole website?', 'No, only your homepage, because that is where most visitors arrive. Other pages can score better or worse.'),
      ('Does it judge the design?', 'No. It does spot signs of an old site, such as an old year or outdated technology. Whether the design suits your business is better judged by you.'),
      ('Why can’t it grade my website?', 'Some websites block automatic visitors. In that case we’d rather give no score than a wrong one.'),
      ('How often should I audit my website?', 'Twice a year is enough for most small businesses. Also do it after a big change or a move to a new host.')],
 meer=[('/en/website-redesign/', 'Website redesign'), ('/en/website-maintenance/', 'Website maintenance'), ('/en/website-for-small-business/', 'Website for small business'), ('/en/website-builder/', 'Website builder'),
       ('/en/google-business-profile-setup/', 'Google Business Profile setup'), ('/en/start-2027/', 'Start 2027: 3 months free'), ('/en/pricing/', 'Pricing')])


def bouw(p):
    nl = p['lang'] == 'nl'
    url, alt = 'https://toolmatch.nl' + p['pad'], 'https://toolmatch.nl' + p['alt']
    h = kp.head(dict(p, datum=ISO), p['lang'], url, alt).replace('"datePublished": "2026-12-20"', '"datePublished": "%s"' % ISO)
    app = {"@type": "WebApplication", "name": "ToolMatch " + ('websitecheck' if nl else 'website grader'), "url": url, "applicationCategory": "BusinessApplication", "operatingSystem": "Web",
           "browserRequirements": "JavaScript", "isAccessibleForFree": True, "inLanguage": p['lang'], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR" if nl else "USD"},
           "publisher": {"@type": "Organization", "name": "ToolMatch", "url": "https://toolmatch.nl/"}}
    assert h.count('"@graph": [') == 1
    h = h.replace('"@graph": [', '"@graph": [' + json.dumps(app, ensure_ascii=False) + ', ').replace('</head>', CSS + '\n</head>')
    tpl = 'offertes-automatiseren-met-ai/index.html' if nl else 'en/automate-quotes-with-ai/index.html'
    t = (lambda a, b: a if nl else b)
    anker = t('aanvragen', 'request')
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>' % x for x in p['faq'])
    meer = ''.join('<li><a href="%s">%s</a></li>' % x for x in p['meer'])
    body = f'''{kp.header_nav(tpl, p['alt'])}<main id="main" class="page">
<article class="doc wc">
  <nav class="crumbs" aria-label="{t('Kruimelpad', 'Breadcrumb')}"><a href="{t('/', '/en/')}">ToolMatch</a> / <span>{p['crumb']}</span></nav>
  <h1>{p['h1']}</h1>
  <p class="answer">{p['answer']}</p>
  <form class="wc-form" id="wc-form" novalidate>
    <label for="wc-url">{p['label']}</label>
    <div class="wc-rij"><input id="wc-url" type="text" inputmode="url" autocomplete="url" autocapitalize="none" spellcheck="false" maxlength="200" placeholder="{p['ph']}"><button class="btn" id="wc-knop" type="submit">{p['knop']}</button></div>
    <p id="wc-msg" role="status" aria-live="polite"></p>
  </form>
  <section id="wc-uit" hidden></section>
{p['inhoud']}
  <form class="formbox lpform" id="form" novalidate>
  <p class="lpkop" id="{anker}">{p['formkop']}</p>
  <p>{p['formtekst']}</p>
  <div class="f"><label for="email">{t('E-mail', 'Email')} *</label><input id="email" name="email" type="email" required autocomplete="email"></div>
  <div class="f"><label for="taak">{t('Je website en wat je wilt', 'Your website and what you need')} *</label><textarea id="taak" name="taak" required rows="5" placeholder="{p['ph']}"></textarea></div>
  <input type="hidden" id="branche" name="branche" value="Anders"><input type="hidden" id="pakket" name="pakket" value="Website (websitecheck)">
  <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
  <div class="f chk"><input id="ok" type="checkbox" required><label for="ok" style="margin:0">{t('Akkoord met de <a href="/privacy.html">privacyverklaring</a>', 'I agree to the <a href="/privacy.html">privacy statement</a>')}</label></div>
  <button class="btn" type="submit">{t('Vraag een voorstel aan', 'Request a proposal')}</button>
  <p class="msg" id="msg" role="status"></p>
  </form>
<h2>{t('Veelgestelde vragen', 'Frequently asked questions')}</h2>
  <div class="faq">{faq}</div>
  <p class="byline">{t('Door', 'By')} {p['auteur']} · {t('bijgewerkt', 'updated')} <time datetime="{ISO}">{t(DNL, DEN)}</time></p>
  <nav class="meer" aria-label="{t('Meer onderwerpen', 'More topics')}"><h2>{t('Meer lezen', 'Read more')}</h2><ul>{meer}</ul></nav>
</article>
</main>'''
    body = body.replace('Vraag je tool aan', 'Vraag je website aan')
    if not nl:
        body, n = re.subn(r'(<a class="btn sm" href=")/en/#request(">)Free demo<', r'\1#request\2Request your website<', body)
        assert n == 1
    foot = kp.footer(tpl)
    assert foot.count('</body>') == 1
    uit = h + body + foot.replace('</body>', f'<script src="/websitecheck.js?v={JSV}" defer></script>\n</body>')
    pad = os.path.join(kp.ROOT, p['pad'].strip('/'), 'index.html')
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    open(pad, 'w', encoding='utf-8').write(uit)
    print(p['pad'], len(p['title']), len(p['desc']))


if __name__ == '__main__':
    bouw(NL); bouw(EN)
