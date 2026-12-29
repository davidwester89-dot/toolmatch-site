# -*- coding: utf-8 -*-
"""Inhoud /dashboard-laten-maken/ en /en/small-business-dashboard/.
Zoekvolume Ahrefs 29-12-2026: NL 'dashboard laten maken', 'power bi dashboard laten maken', 'marketing dashboard laten maken', 'dashboard op maat laten maken',
'dashboard maken', 'kpi dashboard', 'wat is een kpi dashboard', 'excel dashboard' >100 (Easy); VS 'small business dashboard' en 'business dashboard' >1000 (Easy),
'custom dashboard', 'business dashboard examples', 'business dashboard software' >100.
Prijs Power BI: microsoft.com, elk jaar nakijken. Cijfers in het voorbeeld zijn verzonnen."""

MAAND = {'nl': ['jul', 'aug', 'sep', 'okt', 'nov', 'dec'], 'en': ['Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']}
# naam, omzet per maand nu en vorig jaar (x 100), twee tegels, drie aandachtspunten. De eerste tegel wordt uitgerekend.
VB = {'nl': [
    ('Installateur', [413, 289, 446, 461, 452, 482], [380, 274, 398, 425, 439, 430],
     [('Open offertes', '14', 'samen €61.500', ''), ('Te laat betaald', '€4.180', '3 facturen', 'r')],
     [('Factuur 2026-118 staat 21 dagen open', '€2.350'), ('Offerte badkamer: 9 dagen geen reactie', '€8.900'), ('Planning week 3 is half gevuld', '19 uur vrij')]),
    ('Webshop', [248, 231, 264, 289, 417, 369], [225, 219, 237, 260, 338, 310],
     [('Bestellingen', '412', 'gemiddeld €90', ''), ('Retour', '6%', 'vorige maand 8%', 'g')],
     [('Messing kandelaar is bijna op', 'nog 4'), ('Bestellingen die langer dan 2 dagen wachten', '7'), ('Advertentie kerst leverde 1 bestelling op', '€180 kosten')]),
    ('Restaurant', [581, 614, 520, 498, 512, 624], [560, 602, 531, 509, 526, 649],
     [('Personeelskosten', '31%', 'van de omzet, doel 30%', 'r'), ('Reserveringen', '118', 'dit weekend', '')],
     [('Dinsdag is al vier weken rustig', '19 gasten'), ('Reviews zonder antwoord', '2'), ('Groep van 24 wacht op bevestiging', 'zaterdag')])],
 'en': [
    ('Contractor', [413, 289, 446, 461, 452, 482], [380, 274, 398, 425, 439, 430],
     [('Open quotes', '14', '$61,500 in total', ''), ('Overdue', '$4,180', '3 invoices', 'r')],
     [('Invoice 2026-118 is 21 days overdue', '$2,350'), ('Bathroom quote: no reply for 9 days', '$8,900'), ('Week 3 is only half booked', '19 hours free')]),
    ('Online store', [248, 231, 264, 289, 417, 369], [225, 219, 237, 260, 338, 310],
     [('Orders', '412', '$90 on average', ''), ('Returns', '6%', '8% last month', 'g')],
     [('Brass candle holder is almost sold out', '4 left'), ('Orders waiting longer than 2 days', '7'), ('Holiday ad brought in 1 order', '$180 spent')]),
    ('Restaurant', [581, 614, 520, 498, 512, 624], [560, 602, 531, 509, 526, 649],
     [('Labor cost', '31%', 'of sales, target 30%', 'r'), ('Reservations', '118', 'this weekend', '')],
     [('Tuesdays have been quiet for four weeks', '19 guests'), ('Reviews without a reply', '2'), ('Party of 24 is waiting for confirmation', 'Saturday')])]}


def bedrag(x, nl):
    s = f'{x * 100:,}'
    return '€' + s.replace(',', '.') if nl else '$' + s


def voorbeeld(taal):
    nl = taal == 'nl'
    t = lambda a, b: a if nl else b
    tabs, vak = '', ''
    for i, (naam, nu, oud, tegels, punten) in enumerate(VB[taal]):
        hoog = max(nu + oud)
        tabs += f'<button type="button" role="tab" id="db-t{i}" aria-controls="db-p{i}" aria-selected="{"true" if not i else "false"}"{"" if not i else " tabindex=" + chr(34) + "-1" + chr(34)}>{naam}</button>'
        v = round((nu[-1] / oud[-1] - 1) * 100)
        t1 = (t('Omzet december', 'December sales'), bedrag(nu[-1], nl), f'{abs(v)}% {t("meer", "more") if v > 0 else t("minder", "less")} {t("dan vorig jaar", "than last year")}', 'g' if v > 0 else 'r')
        tg = ''.join(f'<div><span>{a}</span><b>{b}</b><small{f" class={chr(34)}{k}{chr(34)}" if k else ""}>{c}</small></div>' for a, b, c, k in [t1] + tegels)
        zin = lambda j: f'{MAAND[taal][j]} {bedrag(nu[j], nl)}, {t("vorig jaar", "last year")} {bedrag(oud[j], nl)}'
        st = ''.join(f'<li tabindex="0" data-z="{zin(j)}" aria-label="{zin(j)}"><i style="height:{round(oud[j] / hoog * 100)}%"></i><i class="n" style="height:{round(nu[j] / hoog * 100)}%"></i><em>{MAAND[taal][j]}</em></li>' for j in range(6))
        pt = ''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a, b in punten)
        vak += f'''
  <div class="db-p" role="tabpanel" id="db-p{i}" aria-labelledby="db-t{i}"{"" if not i else " hidden"}>
    <div class="db-tg">{tg}</div>
    <div class="db-r"><div class="db-k"><p class="db-h">{t("Omzet per maand", "Sales by month")}</p><p class="db-z" aria-hidden="true">{zin(5)}</p><ul class="db-g">{st}</ul><p class="db-l"><i></i>{t("Vorig jaar", "Last year")}<i class="n"></i>{t("Dit jaar", "This year")}</p></div>
    <div class="db-k"><p class="db-h">{t("Hier moet je iets mee", "Needs your attention")}</p><ul class="db-a">{pt}</ul></div></div>
  </div>'''
    return f'''<h2 id="{t("voorbeeld", "example")}">{t("Zo kan jouw dashboard eruitzien", "Business dashboard examples")}</h2>
<p>{t("Kies een bedrijf. Tik op een maand voor het bedrag. De cijfers zijn verzonnen.", "Pick a business. Tap a month to see the amount. The figures are made up.")}</p>
<div class="db" id="dashboard"><div class="db-t" role="tablist" aria-label="{t("Soort bedrijf", "Type of business")}">{tabs}</div>{vak}
</div>'''


NL = dict(
 lang='nl', pad='/dashboard-laten-maken/', alt='/en/small-business-dashboard/', auteur='Joris Veenstra', gemaakt='2026-12-29', datum='2026-12-29',
 title='Dashboard laten maken voor je bedrijf | ToolMatch',
 desc='Dashboard laten maken met de cijfers die jij elke week opzoekt. Vanaf €99 per maand, niets vooraf. Je ziet eerst gratis een demo met je eigen cijfers.',
 crumb='Dashboard laten maken', h1='Dashboard laten maken: je cijfers op één scherm',
 answer='Op een dashboard zie je in één keer hoe je bedrijf ervoor staat, zonder eerst drie programma’s te openen. Jij kiest de cijfers, wij bouwen het. Je ziet eerst gratis een demo met je eigen cijfers.',
 knop='Vraag een gratis demo aan', knopkort='Vraag een demo aan', knop2=('#voorbeeld', 'Bekijk een voorbeeld'), pakket='Dashboard', prijs='99', per=True, stap='dashboard', scripts=['/dashboard.js?v=1'],
 feit=[('Vanaf €99', 'per maand, excl. btw'), ('Binnen 48 uur', 'een gratis demo'), ('Niets vooraf', 'je betaalt als het live staat')],
 inhoud=voorbeeld('nl') + '''
<h2>Welke cijfers zet je op een dashboard?</h2>
<p>Begin met de vragen die je jezelf elke week stelt. Vijf cijfers zijn genoeg. Zet je er twintig op, dan kijkt na een maand niemand meer.</p>
<div class="tabel"><table><thead><tr><th>Bedrijf</th><th>Cijfers waar je iets mee doet</th></tr></thead><tbody>
<tr><td>Installateur of aannemer</td><td>Open offertes, facturen die te laat zijn, vrije uren in de planning</td></tr>
<tr><td>Webshop</td><td>Omzet per dag, voorraad die opraakt, retouren, kosten per bestelling</td></tr>
<tr><td>Restaurant of café</td><td>Omzet per dag, personeelskosten, reserveringen voor de komende week</td></tr>
<tr><td>Salon of praktijk</td><td>Bezetting per medewerker, afspraken die niet doorgingen, vaste klanten die wegblijven</td></tr>
<tr><td>Bureau of adviseur</td><td>Uren per klant, nog te factureren, opdrachten die aflopen</td></tr>
</tbody></table></div>
<h2>Waar komen de cijfers vandaan?</h2>
<ul><li><strong>Uit een bestand.</strong> Je zet een export uit Excel of Google Sheets erin en het dashboard is bij.</li><li><strong>Uit je boekhouding of webshop.</strong> Dan haalt het dashboard de cijfers zelf op.</li><li><strong>Uit meerdere programma’s tegelijk.</strong> Bijvoorbeeld je kassa, je planning en je boekhouding naast elkaar.</li></ul>
<p>Niet elk programma laat zich koppelen. Dat zoeken we uit voordat je iets betaalt. Kan het niet, dan werkt een export vaak net zo goed.</p>
<h2>Hoe werkt het?</h2>
<ol class="stappen"><li><strong>Je vertelt wat je wilt weten.</strong> Noem de cijfers die je nu steeds opzoekt en waar ze staan.</li><li><strong>Je ziet een demo.</strong> Gratis en binnen 48 uur. Stuur je een voorbeeldbestand mee, dan staan jouw cijfers erin.</li><li><strong>Wij maken het af.</strong> Je geeft door wat anders moet. Twee rondes zitten in de prijs.</li><li><strong>Je dashboard staat live.</strong> Pas dan begin je met betalen.</li></ol>''',
 form=dict(kop='Zie eerst je eigen dashboard', uitleg='Gratis, en je zit nergens aan vast.', veld=('bron', 'Cijfers staan in', 'Waar staan je cijfers nu?', 'Bijv. Excel en Moneybird'),
           vraag='Welke cijfers wil je op één scherm zien?', vraagkop='Wil zien', vb='Bijv. open offertes, omzet per week en facturen die te laat zijn',
           dank='Dank je! Je hoort binnen 48 uur van ons, met je demo of met een vraag over je cijfers.'),
 na='''<h2>Wat kost een dashboard laten maken?</h2>
<p>De prijs hangt af van waar je cijfers vandaan komen. Het bouwen, de hosting en het onderhoud zitten in het maandbedrag.</p>
<div class="tabel"><table><thead><tr><th>Je cijfers komen uit</th><th>Prijs</th><th>Live in</th></tr></thead><tbody>
<tr><td>Een bestand dat je zelf bijwerkt</td><td>€99 per maand</td><td>5 werkdagen</td></tr>
<tr><td>Eén programma, automatisch opgehaald</td><td>€249 per maand</td><td>10 werkdagen</td></tr>
<tr><td>Meerdere programma’s, of collega’s met eigen rechten</td><td>vanaf €590 per maand</td><td>3 tot 6 weken</td></tr>
</tbody></table></div>
<p>Alle prijzen zijn exclusief btw. Je betaalt niets vooraf en zit minimaal 12 maanden aan je dashboard vast. Betaal je per jaar, dan betaal je 10 maanden in plaats van 12.</p>
<h2>Excel, Power BI of een dashboard op maat?</h2>
<ul><li><strong>Een dashboard in Excel</strong> past als je graag zelf met draaitabellen werkt en alleen jij ernaar kijkt. Het kost niets extra.</li><li><strong>Power BI</strong> past als je zelf rapporten wilt bouwen en veel gegevens hebt. Power BI Pro kost <a href="https://www.microsoft.com/nl-nl/power-platform/products/power-bi/pricing" target="_blank" rel="noopener">€12,10 per gebruiker per maand</a>, en je moet het zelf inrichten of dat laten doen.</li><li><strong>Een dashboard op maat</strong> past als je alleen de uitkomst wilt zien, ook op je telefoon, en er geen programma bij wilt leren.</li></ul>
<p>Wij bouwen dashboards op maat en geen rapporten in Power BI.</p>
<h2>Wat is een KPI-dashboard?</h2>
<p>Een KPI is een cijfer waar je op stuurt, met een doel erbij. Bijvoorbeeld: offertes binnen twee dagen de deur uit. Een KPI-dashboard laat zien of je dat doel haalt. Een los getal zegt weinig. Zet er daarom altijd je doel of het cijfer van vorig jaar naast.</p>
<h2>Wanneer heb je geen dashboard nodig?</h2>
<p>Kijk je één keer per maand naar je omzet, dan is het overzicht in je boekhoudprogramma genoeg. En kloppen je cijfers nu niet, dan lost een dashboard dat niet op. Breng dan eerst je administratie op orde.</p>''',
 faq=[('Kan ik mijn dashboard op mijn telefoon bekijken?', 'Ja. Het opent in je browser, op je telefoon, tablet en computer. Je hoeft geen app te installeren.'),
      ('Hoe vaak worden de cijfers bijgewerkt?', 'Werk je met een bestand, dan zodra jij een nieuw bestand erin zet. Bij een koppeling gaat het vanzelf. Hoe vaak dat gebeurt, spreken we vooraf af.'),
      ('Kunnen anderen mijn cijfers zien?', 'Nee. Je dashboard staat achter een eigen inlog en is niet te vinden in Google. Je krijgt een <a href="/verwerkersovereenkomst/">verwerkersovereenkomst</a> waarin staat hoe we met je gegevens omgaan.'),
      ('Kan een collega of mijn boekhouder meekijken?', 'Ja. Moet iedereen iets anders kunnen zien, zoals een vestiging of alleen de planning, dan maken we rechten per persoon. Dat kan vanaf €590 per maand.'),
      ('Kan ik later een cijfer toevoegen?', 'Ja. Kleine aanpassingen zitten in het maandbedrag. Voor een nieuwe koppeling krijg je eerst een prijs.'),
      ('Hoe lang zit ik eraan vast?', 'Minimaal 12 maanden, omdat het bouwen in het maandbedrag zit. Zeg je niet uiterlijk een maand voor het einde op, dan loopt het een jaar door.'),
      ('Maken jullie ook een marketingdashboard?', 'Ja. Dan staan bijvoorbeeld bezoekers, aanvragen en advertentiekosten naast elkaar, zodat je ziet wat een nieuwe klant kost.'),
      ('Zit er AI in mijn dashboard?', 'Alleen als je dat wilt. AI kan bijvoorbeeld elke maandag in drie zinnen opschrijven wat er is veranderd. Dat gebruik betaal je apart, meestal €1 tot €30 per maand.')],
 meer=[('/klantportaal-laten-maken/', 'Klantportaal laten maken'), ('/ai-automatisering-mkb/', 'AI-automatisering voor het mkb'), ('/offertes-automatiseren-met-ai/', 'Offertes automatiseren'), ('/ai-agent-laten-maken/', 'AI-agent laten maken'), ('/prijscalculator-website/', 'Prijscalculator op je website'), ('/wat-kost-een-ai-tool/', 'Wat kost een tool op maat?')])

EN = dict(
 lang='en', pad='/en/small-business-dashboard/', alt='/dashboard-laten-maken/', auteur='Joris Veenstra', gemaakt='2026-12-29', datum='2026-12-29',
 title='Small business dashboard, built for you | ToolMatch',
 desc='A small business dashboard with the numbers you look up every week. From $99 a month, nothing upfront. See a free demo with your own numbers first.',
 crumb='Business dashboard', h1='Small business dashboard: your numbers on one screen',
 answer='A business dashboard shows how you’re doing at a glance, without opening three programs first. You pick the numbers, we build it. First you see a free demo with your own numbers.',
 knop='Request a free demo', knopkort='Request a demo', knop2=('#example', 'See an example'), pakket='Dashboard', prijs='99', per=True, stap='dashboard', scripts=['/dashboard.js?v=1'],
 feit=[('From $99', 'per month, excluding tax'), ('Within 48 hours', 'a free demo'), ('Nothing upfront', 'you pay once it’s live')],
 inhoud=voorbeeld('en') + '''
<h2>What should be on a small business dashboard?</h2>
<p>Start with the questions you ask yourself every week. Five numbers are enough. Put twenty on there and nobody looks at it after a month.</p>
<div class="tabel"><table><thead><tr><th>Business</th><th>Numbers you can act on</th></tr></thead><tbody>
<tr><td>Contractor or HVAC company</td><td>Open quotes, overdue invoices, free hours in the schedule</td></tr>
<tr><td>Online store</td><td>Sales per day, stock running low, returns, cost per order</td></tr>
<tr><td>Restaurant or café</td><td>Sales per day, labor cost, reservations for the coming week</td></tr>
<tr><td>Salon or practice</td><td>Bookings per employee, no-shows, regulars who stopped coming</td></tr>
<tr><td>Agency or consultant</td><td>Hours per client, work not yet invoiced, projects about to end</td></tr>
</tbody></table></div>
<h2>Where do the numbers come from?</h2>
<ul><li><strong>From a file.</strong> You upload an export from Excel or Google Sheets and the dashboard is up to date.</li><li><strong>From your accounting software or online store.</strong> The dashboard then collects the numbers itself.</li><li><strong>From several programs at once.</strong> For example your register, your schedule and your accounting side by side.</li></ul>
<p>Not every program can be connected. We find that out before you pay anything. If it can’t, an export often works just as well.</p>
<h2>How does it work?</h2>
<ol class="stappen"><li><strong>You tell us what you want to know.</strong> Name the numbers you keep looking up and where they are now.</li><li><strong>You see a demo.</strong> Free and within 48 hours. Send a sample file and it shows your own numbers.</li><li><strong>We finish it.</strong> You tell us what should change. Two rounds are included.</li><li><strong>Your dashboard goes live.</strong> Only then do you start paying.</li></ol>''',
 form=dict(kop='See your own dashboard first', uitleg='Free, with no obligation.', veld=('bron', 'Numbers are in', 'Where are your numbers now?', 'E.g. Excel and QuickBooks'),
           vraag='Which numbers do you want to see on one screen?', vraagkop='Wants to see', vb='E.g. open quotes, sales per week and overdue invoices',
           dank='Thank you! You’ll hear from us within 48 hours, with your demo or a question about your numbers.'),
 na='''<h2>How much does a custom dashboard cost?</h2>
<p>The price depends on where your numbers come from. Building, hosting and maintenance are included in the monthly fee.</p>
<div class="tabel"><table><thead><tr><th>Your numbers come from</th><th>Price</th><th>Live in</th></tr></thead><tbody>
<tr><td>A file you update yourself</td><td>$99 a month</td><td>5 working days</td></tr>
<tr><td>One program, collected automatically</td><td>$249 a month</td><td>10 working days</td></tr>
<tr><td>Several programs, or colleagues with their own access</td><td>from $590 a month</td><td>3 to 6 weeks</td></tr>
</tbody></table></div>
<p>All prices exclude tax. You pay nothing upfront and the minimum term is 12 months. Pay per year and you pay for 10 months instead of 12.</p>
<h2>Excel, business dashboard software or custom?</h2>
<ul><li><strong>A dashboard in Excel</strong> fits if you like working with pivot tables and you’re the only one looking at it. It costs nothing extra.</li><li><strong>Dashboard software such as Power BI</strong> fits if you want to build reports yourself and have a lot of data. You pay per user and set it up yourself, or have someone do it.</li><li><strong>A custom dashboard</strong> fits if you only want to see the result, on your phone too, without learning another program.</li></ul>
<p>We build custom dashboards, not Power BI reports.</p>
<h2>What is a KPI dashboard?</h2>
<p>A KPI is a number you steer by, with a target. For example: quotes go out within two days. A KPI dashboard shows whether you hit that target. A number on its own says little, so always put your target or last year’s figure next to it.</p>
<h2>When don’t you need a dashboard?</h2>
<p>If you check your sales once a month, the overview in your accounting software is enough. And if your numbers aren’t right today, a dashboard won’t fix that. Sort out your records first.</p>''',
 faq=[('Can I open my dashboard on my phone?', 'Yes. It opens in your browser, on your phone, tablet and computer. There’s no app to install.'),
      ('How often are the numbers updated?', 'If you work with a file, as soon as you upload a new one. With a connection it happens by itself. We agree upfront how often.'),
      ('Can other people see my numbers?', 'No. Your dashboard is behind its own login and can’t be found in Google. You get a <a href="/en/data-processing-agreement/">data processing agreement</a> that says how we handle your data.'),
      ('Can a colleague or my accountant look at it too?', 'Yes. If everyone needs to see something different, such as one location or only the schedule, we set up access per person. That’s possible from $590 a month.'),
      ('Can I add a number later?', 'Yes. Small changes are included in the monthly fee. For a new connection you get a price first.'),
      ('How long is the contract?', 'At least 12 months, because building it is included in the monthly fee. If you don’t cancel at least a month before the end, it continues for another year.'),
      ('Do you also build marketing dashboards?', 'Yes. You can see visitors, requests and ad costs side by side, so you know what a new customer costs.'),
      ('Is there AI in my dashboard?', 'Only if you want it. AI can write three sentences every Monday about what changed, for example. You pay for that use separately, usually $1 to $30 a month.')],
 meer=[('/en/client-portal/', 'Client portal'), ('/en/ai-automation-for-small-business/', 'AI automation for small business'), ('/en/automate-quotes-with-ai/', 'Automate quotes'), ('/en/ai-agent-for-business/', 'AI agent for business'), ('/en/price-calculator-for-your-website/', 'Price calculator for your website'), ('/en/ai-tool-pricing/', 'What does a custom tool cost?')])
