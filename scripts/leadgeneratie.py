# -*- coding: utf-8 -*-
"""Leadgeneratie per maand (koude B2B-leads op eisen van de klant), NL /leadgeneratie/ + EN /en/lead-generation-for-small-business/.
Dave 27-12-2026 op de kaart: "Leadgeneratie per maand", 149 p/m, 50 gecontroleerde bedrijven met een bericht, maandelijks opzegbaar. Test, meten 5-4-2027.
Zoekvolume Ahrefs 27-12: NL 'leadgeneratie' >1000 (Easy), 'wat is leadgeneratie', 'b2b leadgeneratie', 'leads genereren', 'kwalitatieve leads genereren',
'leads kopen', 'b2b leads' >100 (Easy); VS 'lead generation for small business' >1000 (Easy), 'b2b lead generation services' >1000 (Hard), 'buy b2b leads' >100.
Bewust niet op /prijzen/, niet in het menu en niet in koude mails.
Draai vanuit de repo-root: python3 scripts/leadgeneratie.py"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koopwoord_paginas as kp  # noqa: E402
from social_uitbesteden import CSS  # noqa: E402

ISO, DNL, DEN = '2026-12-27', '27 december 2026', '27 December 2026'

NL = dict(
 lang='nl', pad='/leadgeneratie/', alt='/en/lead-generation-for-small-business/', auteur='Maarten Schouten',
 title='Leadgeneratie voor B2B: 50 leads per maand | ToolMatch',
 desc='Leadgeneratie voor bedrijven: elke maand 50 B2B-leads die aan jouw eisen voldoen, met een bericht erbij. €149 per maand, maandelijks opzegbaar.',
 crumb='Leadgeneratie', h1='Leadgeneratie: elke maand 50 leads die aan jouw eisen voldoen',
 answer='Wij zoeken bedrijven die klant bij je kunnen worden. Jij bepaalt de eisen, zoals branche, regio en grootte. Wij controleren elk bedrijf en schrijven er een bericht bij. Daarna neem jij contact op. Je ziet eerst gratis vijf leads voor jouw bedrijf.',
 inhoud='''<h2>Wat krijg je elke maand?</h2>
<ul><li><strong>50 nieuwe bedrijven.</strong> Je krijgt nooit twee keer hetzelfde bedrijf.</li><li><strong>Een controle op jouw eisen.</strong> Bij elk bedrijf staat waarom het past en waar we dat hebben gezien.</li><li><strong>Een bericht per bedrijf.</strong> Een korte opening die je kunt gebruiken als je belt, schrijft of langsgaat.</li><li><strong>Eén overzicht in Excel.</strong> Met plaats, website, algemeen telefoonnummer en contactadres, als het bedrijf die zelf op zijn site zet.</li></ul>
<p>Het zijn koude leads. De bedrijven passen bij je, maar hebben nog niet om contact gevraagd.</p>
<h2>Welke eisen kun je stellen?</h2>
<div class="tabel"><table><thead><tr><th>Eis</th><th>Voorbeeld</th></tr></thead><tbody>
<tr><td>Branche</td><td>Installatiebedrijven</td></tr>
<tr><td>Regio</td><td>Utrecht en Gelderland</td></tr>
<tr><td>Grootte</td><td>5 tot 50 medewerkers</td></tr>
<tr><td>Wat ze doen</td><td>Plaatsen laadpalen</td></tr>
<tr><td>Hun website</td><td>Heeft geen webshop of is verouderd</td></tr>
<tr><td>Wie je niet wilt</td><td>Bestaande klanten en grote ketens</td></tr>
</tbody></table></div>
<p>Vooral eisen aan wat een bedrijf doet of op zijn website laat zien, vind je niet in een gewoon adressenbestand. Daarvoor bekijken we de site.</p>
<h2>Voorbeeld van een lead</h2>
<p>Stel, je verkoopt werkkleding en zoekt groeiende installatiebedrijven. Dan ziet een lead er zo uit. Dit bedrijf is verzonnen.</p>
<div class="tabel"><table><tbody>
<tr><th scope="row">Bedrijf</th><td>Voorbeeld Installatie B.V., Amersfoort</td></tr>
<tr><th scope="row">Past omdat</th><td>Heeft 18 medewerkers en zoekt drie monteurs</td></tr>
<tr><th scope="row">Gezien op</th><td>De pagina’s Team en Vacatures</td></tr>
<tr><th scope="row">Contact</th><td>Algemeen nummer op de contactpagina</td></tr>
<tr><th scope="row">Bericht</th><td>Ik zag dat jullie drie monteurs zoeken. Wij leveren werkkleding met logo, ook per stuk. Zo kan een nieuwe collega op dag één in bedrijfskleding op pad.</td></tr>
</tbody></table></div>
<h2>Hoe werkt het?</h2>
<ol class="stappen"><li><strong>Je geeft je eisen door.</strong> We kijken of er genoeg bedrijven zijn. Zijn het er te weinig, dan zeggen we dat.</li><li><strong>Je krijgt vijf leads.</strong> Gratis en binnen 48 uur, zodat je ziet of ze kloppen.</li><li><strong>Bevalt het, dan start je.</strong> Je betaalt per maand vooruit via een betaallink.</li><li><strong>Je krijgt je lijst.</strong> De eerste 50 leads staan binnen 5 werkdagen klaar.</li></ol>''',
 na='''<h2>Wat kost leadgeneratie?</h2>
<p>Bij ons betaal je €149 per maand voor 50 leads, dus ongeveer €3 per lead. Een adressenbestand is goedkoper en een bureau doet meer. Zo verhouden ze zich:</p>
<div class="tabel"><table><thead><tr><th>Wat</th><th>Prijs</th><th>Wat je krijgt</th></tr></thead><tbody>
<tr><td>ToolMatch</td><td>€149 per maand</td><td>50 bedrijven, per stuk bekeken, met bericht</td></tr>
<tr><td>Leads kopen als bestand</td><td>€100 per 500</td><td>Een selectie op branche, plaats en grootte</td></tr>
<tr><td>Bureau voor koude acquisitie</td><td>€2.000 tot €10.000 of meer per maand</td><td>Het bureau benadert de bedrijven voor je</td></tr>
</tbody></table></div>
<p>De prijs van het bestand komt van <a href="https://www.link2leads.nl/leads" target="_blank" rel="noopener">Link2Leads</a> en die van een bureau van <a href="https://www.marketingdivisie.nl/blogs/wat-kost-leadgeneratie-uitbesteden" target="_blank" rel="noopener">Marketing Divisie</a>. Alle prijzen zijn exclusief btw.</p>
<h2>Wat is leadgeneratie?</h2>
<p>Leadgeneratie is het vinden van bedrijven of mensen die klant bij je kunnen worden. Een warme lead heeft zelf om contact gevraagd, bijvoorbeeld via je website. Een koude lead past bij je, maar kent je nog niet. Wij leveren koude leads voor bedrijven die aan andere bedrijven verkopen.</p>
<p>Wil je liever dat klanten jou vinden? Begin dan met een <a href="/website-check/">gratis check van je website</a> of een goed <a href="/google-bedrijfsprofiel/">Google Bedrijfsprofiel</a>.</p>
<h2>Mag je koude leads bellen of mailen?</h2>
<p>Een B.V. of N.V. mag je bellen. Voor eenmanszaken, vof’s en maatschappen heb je <a href="https://www.acm.nl/nl/onderwerpen/telecommunicatie/zakelijke-klanten-telecom/telefonische-verkoop/mogen-andere-bedrijven-mij-bellen-om-iets-te-verkopen" target="_blank" rel="noopener">vooraf toestemming nodig</a>. Daarom leveren we alleen B.V.’s en N.V.’s.</p>
<p>Voor e-mail is de wet strenger. Zonder toestemming mag je alleen mailen naar een adres dat het bedrijf <a href="https://lexparaat.nl/wet/tw-11.7" target="_blank" rel="noopener">zelf voor zulke berichten bekend heeft gemaakt</a>. Een algemeen info-adres valt daar niet vanzelf onder. Bellen, een brief sturen of langsgaan is daarom vaak de betere eerste stap.</p>
<h2>Voor wie is dit niet geschikt?</h2>
<p>Verkoop je aan particulieren, dan kunnen we je niet helpen. Ook als je zelf geen tijd hebt om bedrijven te benaderen, heb je weinig aan een lijst. Dan past een bureau beter bij je.</p>''',
 faq=[('Hoe kom je aan kwalitatieve leads?', 'Begin met duidelijke eisen: welke bedrijven leveren je nu het meeste op? Zoek daarna bedrijven die daarop lijken en controleer ze één voor één. Dat laatste kost de meeste tijd, en dat doen wij voor je.'),
      ('Wat als een lead niet aan mijn eisen voldoet?', 'Laat het binnen 14 dagen weten, dan krijg je er een ander bedrijf voor terug.'),
      ('Verkopen jullie dezelfde leads aan anderen?', 'We verkopen jouw lijst niet door. Een bedrijf kan wel ook bij een andere klant passen, bijvoorbeeld als die iets heel anders verkoopt.'),
      ('Hoeveel klanten leveren 50 leads op?', 'Dat kunnen we niet beloven. Het hangt af van je aanbod, je prijs en hoe je de bedrijven benadert.'),
      ('Zit ik aan een contract vast?', 'Nee. Je betaalt per maand en kunt elke maand opzeggen per e-mail. Het stopt aan het einde van de maand die je hebt betaald.'),
      ('Waar komen de gegevens vandaan?', 'Van de websites van de bedrijven zelf en andere openbare bronnen. We leveren bedrijfsgegevens, geen namen of privénummers van medewerkers.'),
      ('Benaderen jullie de bedrijven ook?', 'Nee, dat doe je zelf. Je krijgt per bedrijf een bericht dat je kunt gebruiken of aanpassen.'),
      ('Gebruiken jullie AI?', 'Ja, AI helpt bij het zoeken, controleren en schrijven. Bij elke lead staat waar we de informatie hebben gezien, zodat je het zelf kunt nakijken.')],
 meer=[('/website-check/', 'Gratis website check'), ('/google-bedrijfsprofiel/', 'Google Bedrijfsprofiel'), ('/social-media-uitbesteden/', 'Social media uitbesteden'), ('/website-laten-maken/', 'Website laten maken'), ('/offertes-automatiseren-met-ai/', 'Offertes automatiseren'), ('/telefoonservice-voor-bedrijven/', 'Telefoonservice voor bedrijven')])

EN = dict(
 lang='en', pad='/en/lead-generation-for-small-business/', alt='/leadgeneratie/', auteur='Eva Dijkstra',
 title='Lead generation for small business: 50 leads a month',
 desc='B2B lead generation for small business: 50 companies a month that match your criteria, each with a message. $149 a month, cancel any month.',
 crumb='Lead generation', h1='Lead generation for small business: 50 B2B leads a month',
 answer='We find companies that could become your customers. You set the criteria, such as industry, area and size. We check every company and write a message to go with it. Then you get in touch. First you see five leads for your business, for free.',
 inhoud='''<h2>What do you get every month?</h2>
<ul><li><strong>50 new companies.</strong> You never get the same company twice.</li><li><strong>A check against your criteria.</strong> For each company we note why it fits and where we saw that.</li><li><strong>A message per company.</strong> A short opening you can use when you call, write or visit.</li><li><strong>One Excel overview.</strong> With location, website, main phone number and contact address, if the company lists them on its own site.</li></ul>
<p>These are cold leads. The companies fit your business, but they haven’t asked to be contacted.</p>
<h2>Which criteria can you set?</h2>
<div class="tabel"><table><thead><tr><th>Criterion</th><th>Example</th></tr></thead><tbody>
<tr><td>Industry</td><td>HVAC companies</td></tr>
<tr><td>Area</td><td>Ohio and Indiana</td></tr>
<tr><td>Size</td><td>5 to 50 employees</td></tr>
<tr><td>What they do</td><td>Install EV chargers</td></tr>
<tr><td>Their website</td><td>Has no online store or looks outdated</td></tr>
<tr><td>Who to leave out</td><td>Current customers and large chains</td></tr>
</tbody></table></div>
<p>A standard business list rarely tells you what a company does or shows on its website. That’s why we look at the site itself.</p>
<h2>Sample lead</h2>
<p>Say you sell workwear and you’re looking for growing HVAC companies. This is what a lead looks like. The company is fictional.</p>
<div class="tabel"><table><tbody>
<tr><th scope="row">Company</th><td>Example Heating &amp; Air LLC, Columbus</td></tr>
<tr><th scope="row">Fits because</th><td>Has 18 employees and is hiring three technicians</td></tr>
<tr><th scope="row">Seen on</th><td>The Team and Careers pages</td></tr>
<tr><th scope="row">Contact</th><td>Main number on the contact page</td></tr>
<tr><th scope="row">Message</th><td>I saw you’re hiring three technicians. We supply workwear with your logo, even for a single person. That way a new hire is in uniform on day one.</td></tr>
</tbody></table></div>
<h2>How does it work?</h2>
<ol class="stappen"><li><strong>You send your criteria.</strong> We check whether there are enough companies. If there aren’t, we tell you.</li><li><strong>You get five leads.</strong> Free and within 48 hours, so you can see if they fit.</li><li><strong>If you like them, you start.</strong> You pay monthly in advance through a payment link.</li><li><strong>You get your list.</strong> The first 50 leads are ready within 5 working days.</li></ol>''',
 na='''<h2>How much do lead generation services cost?</h2>
<p>With us you pay $149 a month for 50 leads, or about $3 per lead. An agency does more: it contacts the companies for you.</p>
<div class="tabel"><table><thead><tr><th>Who</th><th>Per month</th><th>What you get</th></tr></thead><tbody>
<tr><td>ToolMatch</td><td>$149</td><td>50 companies, checked one by one, with a message</td></tr>
<tr><td>B2B lead generation agency</td><td>$2,000 to $25,000</td><td>The agency contacts companies for you</td></tr>
</tbody></table></div>
<p>The agency price comes from <a href="https://belkins.io/blog/lead-generation-pricing" target="_blank" rel="noopener">Belkins</a>. Our price excludes tax.</p>
<h2>What is B2B lead generation?</h2>
<p>B2B lead generation means finding companies that could buy from your company. A warm lead has asked to hear from you, for example through your website. A cold lead fits your business but doesn’t know you yet. We deliver cold leads.</p>
<p>Would you rather have customers find you? Start with our <a href="/en/website-grader/">free website grader</a> or a complete <a href="/en/google-business-profile-setup/">Google Business Profile</a>.</p>
<h2>Can you call or email cold leads?</h2>
<p>That depends on the country. In the US, commercial email to businesses has to follow the <a href="https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business" target="_blank" rel="noopener">CAN-SPAM Act</a>: make clear it’s an ad, include your postal address and offer a way to opt out. In many European countries you need permission before you email. Check the rules for your area before you start.</p>
<h2>Who is this not for?</h2>
<p>If you sell to consumers, we can’t help you. A list is also of little use if you have no time to contact companies yourself. In that case an agency is a better fit.</p>''',
 faq=[('What is the best lead generation for a small business?', 'It depends on how you sell. If customers search for what you offer, start with your website and Google profile. If you sell to a specific type of company, a checked list helps you contact the right ones first.'),
      ('What if a lead doesn’t meet my criteria?', 'Let us know within 14 days and we’ll replace it with another company.'),
      ('Do you sell the same leads to others?', 'We don’t resell your list. A company can also fit another customer, for example one that sells something completely different.'),
      ('How many customers will 50 leads bring me?', 'We can’t promise that. It depends on your offer, your price and how you approach the companies.'),
      ('Is there a contract?', 'No. You pay per month and can cancel any month by email. It stops at the end of the month you’ve paid for.'),
      ('Where does the information come from?', 'From the companies’ own websites and other public sources. We deliver company details, not names or private numbers of employees.'),
      ('Do you contact the companies for me?', 'No, you do that yourself. You get a message for each company that you can use or change.'),
      ('Do you use AI?', 'Yes, AI helps with searching, checking and writing. Each lead shows where we saw the information, so you can check it yourself.')],
 meer=[('/en/website-grader/', 'Free website grader'), ('/en/google-business-profile-setup/', 'Google Business Profile setup'), ('/en/social-media-packages/', 'Social media packages'), ('/en/website-for-small-business/', 'Small business website design'), ('/en/automate-quotes-with-ai/', 'Automate quotes'), ('/en/virtual-receptionist/', 'Virtual receptionist')])

# Website en eisen samen in het veld taak; app.js verstuurt het formulier.
JS = '''<script>
(function(){var f=document.getElementById("form"),g=0;if(!f)return;
f.addEventListener("formdata",function(e){var d=e.formData,s=String(d.get("site")||"").trim(),t=String(d.get("taak")||"").trim();d.delete("site");d.set("taak",[s&&"Website: "+s,t&&"Zoekt: "+t].filter(Boolean).join("\\n")||"-")});
f.addEventListener("submit",function(){if(!f.checkValidity()){var x=f.querySelector("input:invalid,textarea:invalid");if(x)x.focus()}});
f.addEventListener("input",function(){if(g)return;g=1;if(window.ktStap)window.ktStap("leads-start")})})();
</script>'''


def formulier(nl):
    t = lambda a, b: a if nl else b
    return f'''<form class="formbox lpform" id="form" novalidate data-dank="{t('Dank je! Je hoort binnen 48 uur van ons, met vijf leads of met de reden waarom het niet past.', 'Thank you! You’ll hear from us within 48 hours, with five leads or the reason why it isn’t a fit.')}">
  <p class="lpkop" id="{t('aanvragen', 'request')}">{t('Zie eerst vijf leads voor jouw bedrijf', 'See five leads for your business first')}</p>
  <p>{t('Gratis, en je zit nergens aan vast.', 'Free, with no obligation.')}</p>
  <div class="su-2"><div class="f"><label for="naam">{t('Naam', 'Name')} *</label><input id="naam" name="naam" required maxlength="110" autocomplete="name"></div>
  <div class="f"><label for="bedrijf">{t('Bedrijf', 'Company')} *</label><input id="bedrijf" name="bedrijf" required maxlength="150" autocomplete="organization"></div>
  <div class="f"><label for="email">{t('E-mail', 'Email')} *</label><input id="email" name="email" type="email" required maxlength="150" autocomplete="email"></div>
  <div class="f"><label for="site">{t('Je website', 'Your website')} *</label><input id="site" name="site" required maxlength="150" inputmode="url" autocapitalize="none" placeholder="{t('jouwbedrijf.nl', 'yourcompany.com')}"></div></div>
  <div class="f"><label for="taak">{t('Welke bedrijven zoek je?', 'Which companies are you looking for?')} *</label><textarea id="taak" name="taak" rows="3" required maxlength="800" placeholder="{t('Bijv. installatiebedrijven in Utrecht met 5 tot 50 medewerkers', 'E.g. HVAC companies in Ohio with 5 to 50 employees')}"></textarea></div>
  <input type="hidden" id="branche" name="branche" value="Anders"><input type="hidden" id="pakket" name="pakket" value="Leadgeneratie">
  <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
  <div class="f chk"><input id="ok" type="checkbox" required><label for="ok" style="margin:0">{t('Akkoord met de <a href="/privacy.html">privacyverklaring</a>', 'I agree to the <a href="/privacy.html">privacy statement</a>')}</label></div>
  <button class="btn" type="submit">{t('Vraag vijf leads aan', 'Request five leads')}</button>
  <p class="msg" id="msg" role="status"></p>
</form>'''


def bouw(p):
    nl = p['lang'] == 'nl'
    t = lambda a, b: a if nl else b
    url, alt = 'https://toolmatch.nl' + p['pad'], 'https://toolmatch.nl' + p['alt']
    h = kp.head(dict(p, datum=ISO), p['lang'], url, alt).replace('"datePublished": "2026-12-20"', '"datePublished": "%s"' % ISO)
    dienst = {"@type": "Service", "name": p['crumb'], "url": url, "description": p['desc'], "areaServed": t('NL', 'Worldwide'),
              "provider": {"@type": "Organization", "name": "ToolMatch", "url": "https://toolmatch.nl/"},
              "offers": {"@type": "Offer", "price": "149", "priceCurrency": t('EUR', 'USD'), "url": url,
                         "priceSpecification": {"@type": "UnitPriceSpecification", "price": "149", "priceCurrency": t('EUR', 'USD'), "unitText": t('maand', 'month'), "valueAddedTaxIncluded": False}}}
    assert h.count('"@graph": [') == 1
    css = CSS.replace('anders lijkt social media 3 maanden gratis', 'anders lijkt leadgeneratie 3 maanden gratis')
    css = css.replace('</style>', '.su .tabel th[scope=row]{width:30%;vertical-align:top}\n</style>')
    h = h.replace('"@graph": [', '"@graph": [' + json.dumps(dienst, ensure_ascii=False) + ', ').replace('</head>', css + '\n</head>')
    tpl = t('offertes-automatiseren-met-ai/index.html', 'en/automate-quotes-with-ai/index.html')
    anker = t('aanvragen', 'request')
    knop = t('Vraag vijf leads aan', 'Request five leads')
    kop, n = re.subn(r'<a class="btn sm" href="[^"]*">[^<]*</a>', '<a class="btn sm" href="#%s">%s</a>' % (anker, knop), kp.header_nav(tpl, p['alt']))
    assert n == 1
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>' % x for x in p['faq'])
    meer = ''.join('<li><a href="%s">%s</a></li>' % x for x in p['meer'])
    body = f'''{kop}<main id="main" class="page">
<article class="doc su">
  <nav class="crumbs" aria-label="{t('Kruimelpad', 'Breadcrumb')}"><a href="{t('/', '/en/')}">ToolMatch</a> / <span>{p['crumb']}</span></nav>
  <h1>{p['h1']}</h1>
  <p class="answer">{p['answer']}</p>
  <div class="pcta"><a class="btn" href="#{anker}">{knop}</a></div>
  <div class="su-feit"><div><b>{t('€149', '$149')}</b><span>{t('per maand, excl. btw', 'per month, excluding tax')}</span></div><div><b>50 leads</b><span>{t('per maand, met bericht', 'per month, with a message')}</span></div><div><b>{t('Per maand', 'Monthly')}</b><span>{t('opzegbaar', 'cancel any month')}</span></div></div>
{p['inhoud']}
{formulier(nl)}
{p['na']}
<h2>{t('Veelgestelde vragen', 'Frequently asked questions')}</h2>
  <div class="faq">{faq}</div>
  <p class="byline">{t('Door', 'By')} {p['auteur']} · {t('bijgewerkt', 'updated')} <time datetime="{ISO}">{t(DNL, DEN)}</time></p>
  <nav class="meer" aria-label="{t('Meer onderwerpen', 'More topics')}"><h2>{t('Meer lezen', 'Read more')}</h2><ul>{meer}</ul></nav>
</article>
</main>'''
    foot = kp.footer(tpl)
    assert foot.count('</body>') == 1
    pad = os.path.join(kp.ROOT, p['pad'].strip('/'), 'index.html')
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    open(pad, 'w', encoding='utf-8').write(h + body + foot.replace('</body>', JS + '\n</body>'))
    print(p['pad'], len(p['title']), len(p['desc']), len(p['answer'].split()))


if __name__ == '__main__':
    bouw(NL); bouw(EN)
