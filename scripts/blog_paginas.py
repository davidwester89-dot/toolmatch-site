# -*- coding: utf-8 -*-
"""Blogartikelen ToolMatch (NL + EN), onderwerp gekozen op zoekvolume (regel Dave 21-12-2026).
21-12: 'google bedrijfsprofiel' >1000/mnd NL (aanmaken, optimaliseren >100);
'google business profile setup' >100/mnd VS (Ahrefs keyword generator).
Hergebruikt de opmaak van scripts/koopwoord_paginas.py. Draai vanuit de repo-root:
python3 scripts/blog_paginas.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koopwoord_paginas as kp  # noqa: E402
from koopwoord_inhoud import MEER_NL, MEER_EN, meer  # noqa: E402

DATUM = ('2026-12-21', '21 december 2026', '21 December 2026')
BLOGS = []

BLOGS.append(dict(
 lang='nl', pad='/google-bedrijfsprofiel/', alt='/en/google-business-profile-setup/', auteur='Eva Dijkstra',
 title='Google Bedrijfsprofiel aanmaken en optimaliseren (gratis)',
 desc='Google Bedrijfsprofiel aanmaken en optimaliseren in 7 stappen: verifiëren, categorie, foto\u2019s, reviews en een website die klanten overtuigt. Gratis.',
 crumb='Google Bedrijfsprofiel',
 h1='Google Bedrijfsprofiel aanmaken en optimaliseren in 7 stappen',
 answer='Een Google Bedrijfsprofiel is gratis en zorgt dat je bedrijf in Google Maps en in de zoekresultaten verschijnt als iemand zoekt op jouw vak in de buurt. Je maakt het aan op business.google.com, verifieert dat het bedrijf van jou is en vult daarna categorie, werkgebied, openingstijden, foto\u2019s en je website in. Hoe completer je profiel, hoe vaker klanten je vinden en bellen.',
 voordelen=[('check', 'Gratis', 'Een Google Bedrijfsprofiel kost niets.'), ('phone', 'Klanten bellen direct', 'Met de belknop in Google Maps.'), ('euro', 'Website erbij', 'Vanaf €49 per maand, eerste 3 maanden gratis.')],
 toplink='<a href="/website-laten-maken/">Nog geen goede website om aan je profiel te koppelen? Bekijk Website laten maken →</a>',
 formkop='Vraag je website aan', formvraag='Wat voor bedrijf heb je en waar zit je?',
 formplaceholder='Bijv. loodgieter in Zaandam, nog geen website', pakket='Website', formknop='Vraag mijn website aan',
 inhoud='''<h2>Wat is een Google Bedrijfsprofiel?</h2>
<p>Een Google Bedrijfsprofiel (vroeger Google Mijn Bedrijf) is de kaart met je bedrijfsnaam, adres, telefoonnummer, openingstijden, foto\u2019s en reviews die rechts in Google of bovenaan in Google Maps verschijnt. Het is gratis en je beheert het zelf.</p>
<p>Zoekt iemand op \u201cloodgieter in de buurt\u201d of \u201caannemer Hoorn\u201d, dan toont Google eerst een kaart met drie bedrijven. Daar wil je tussen staan.</p>
<h2>Google Bedrijfsprofiel aanmaken: 7 stappen</h2>
<ol class="stappen">
<li><strong>Ga naar business.google.com.</strong> Log in met een Google-account dat je zakelijk gebruikt, niet je privéaccount.</li>
<li><strong>Vul je bedrijfsnaam in.</strong> Precies zoals op je gevel en bij de KvK. Geen extra zoekwoorden in de naam: dat is tegen de regels van Google.</li>
<li><strong>Kies je hoofdcategorie.</strong> Zo specifiek mogelijk, bijvoorbeeld \u201cLoodgieter\u201d in plaats van \u201cBouwbedrijf\u201d. Voeg daarna een paar extra categorieën toe.</li>
<li><strong>Adres of werkgebied.</strong> Ontvang je geen klanten op je adres, zoals veel installateurs en aannemers? Verberg dan je adres en geef een werkgebied op met plaatsen of regio\u2019s.</li>
<li><strong>Telefoon en website.</strong> Vul het nummer in waarop je echt opneemt, en de link naar je website.</li>
<li><strong>Verifieer je bedrijf.</strong> Google laat je kiezen uit een of meer methoden: een code per telefoon of sms, per e-mail, een videogesprek, een video-opname of een briefkaart met code. Welke je krijgt, bepaalt Google.</li>
<li><strong>Maak je profiel compleet.</strong> Openingstijden, diensten, een korte beschrijving en minstens tien eigen foto\u2019s van je werk.</li>
</ol>
<h2>Hoe lang duurt de verificatie?</h2>
<p>Volgens <a href="https://support.google.com/business/answer/7107242?hl=nl" rel="noopener" target="_blank">Google Bedrijfsprofiel Help</a> duurt de controle na je verificatie meestal tot 5 werkdagen. Een briefkaart komt meestal binnen 14 dagen aan en de code is 30 dagen geldig. Pas in die tijd je naam, adres en categorie niet aan, want dan duurt het langer.</p>
<h2>Google Bedrijfsprofiel optimaliseren: wat helpt het meest?</h2>
<div class="tabel"><table><thead><tr><th>Onderdeel</th><th>Wat je doet</th><th>Waarom</th></tr></thead><tbody>
<tr><td>Categorie</td><td>Specifieke hoofdcategorie, plus extra categorieën</td><td>Bepaalt bij welke zoekopdrachten je verschijnt</td></tr>
<tr><td>Werkgebied</td><td>De plaatsen waar je echt werkt</td><td>Klanten in de buurt zien je eerder</td></tr>
<tr><td>Foto\u2019s</td><td>Eigen foto\u2019s van projecten, team en bus</td><td>Echte foto\u2019s wekken meer vertrouwen dan stockfoto\u2019s</td></tr>
<tr><td>Reviews</td><td>Vraag na elke klus om een review en reageer op elke review</td><td>Klanten vergelijken op sterren en reacties</td></tr>
<tr><td>Website</td><td>Een snelle site met je diensten en plaatsen</td><td>Google en klanten checken je site voordat ze bellen</td></tr>
<tr><td>Bereikbaarheid</td><td>Neem op als iemand via de belknop belt</td><td>Een gemiste oproep is vaak een gemiste klus</td></tr>
</tbody></table></div>
<h2>Hoe krijg je meer Google-reviews?</h2>
<p>Vraag het direct na een geslaagde klus, als de klant nog tevreden is. Stuur de reviewlink uit je profiel mee in je factuurmail of WhatsApp. Reageer op elke review, ook op een kritische: nieuwe klanten lezen je reactie mee. Reviews kopen of beloningen geven mag niet volgens de regels van Google.</p>
<h2>Waarom je profiel een goede website nodig heeft</h2>
<p>Je profiel brengt mensen naar je website of laat ze direct bellen. Is je site traag, verouderd of niet goed op mobiel, dan haken ze daar alsnog af. Met <a href="/website-laten-maken/">Website laten maken</a> regelen wij een complete site voor €49 per maand, met teksten, hosting en onderhoud, en met het <a href="/start-2027/">startaanbod 2027</a> betaal je de eerste drie maanden niets.</p>
<p>Mis je vaak telefoontjes omdat je op de bouw staat? Een <a href="/telefoonassistent/">AI-telefoonassistent</a> neemt op met je bedrijfsnaam en zet naam, nummer en vraag voor je klaar.</p>''',
 faq=[('Is een Google Bedrijfsprofiel gratis?', 'Ja. Een Google Bedrijfsprofiel aanmaken en beheren is gratis. Je betaalt alleen als je zelf kiest voor advertenties.'),
      ('Kan ik een Google Bedrijfsprofiel maken zonder adres?', 'Ja. Ontvang je geen klanten op je adres, dan verberg je het adres en geef je een werkgebied op. Dat is gebruikelijk voor installateurs, aannemers en schoonmaakbedrijven.'),
      ('Hoe lang duurt het voordat mijn profiel zichtbaar is?', 'Na de verificatie duurt de controle volgens Google meestal tot 5 werkdagen. Een briefkaart met code komt meestal binnen 14 dagen.'),
      ('Heb ik een website nodig voor een Google Bedrijfsprofiel?', 'Het kan zonder, maar met een goede website ziet een klant meer van je werk en belt hij eerder. Bij ons kost een complete website €49 per maand.'),
      ('Kan ik mijn Google Bedrijfsprofiel verwijderen?', 'Ja. In je profiel kies je bij de instellingen voor verwijderen. Ben je alleen tijdelijk dicht, markeer het bedrijf dan liever als tijdelijk gesloten.')],
 endkop='Gevonden worden en ook gekozen worden', endtekst='Vraag je website aan. Binnen 1 werkdag hoor je hoe we het aanpakken, en de eerste drie maanden betaal je niets.',
 endknoppen='<a class="btn" href="#aanvragen">Vraag je website aan</a><a class="btn ghost" href="/prijzen/">Bekijk alle prijzen</a>',
 meer=meer(MEER_NL, '')))

BLOGS.append(dict(
 lang='en', pad='/en/google-business-profile-setup/', alt='/google-bedrijfsprofiel/', auteur='Eva Dijkstra',
 title='Google Business Profile setup: step-by-step guide',
 desc='Google Business Profile setup in 7 steps: create, verify and optimize your profile, get more reviews and link a website that turns searches into calls.',
 crumb='Google Business Profile setup',
 h1='Google Business Profile setup: a step-by-step guide',
 answer='A Google Business Profile is free and puts your business on Google Maps and in local search results when people look for your trade nearby. You create it at business.google.com, verify that you own the business, then add your category, service area, hours, photos and website. The more complete your profile, the more often customers find you and call.',
 voordelen=[('check', 'Free', 'A Google Business Profile costs nothing.'), ('phone', 'Customers call directly', 'With the call button in Google Maps.'), ('euro', 'Add a website', 'From $49 a month, first 3 months free.')],
 topknoppen='<a class="btn" href="/en/website-for-small-business/">Get a website for your profile</a><a class="btn ghost" href="/en/start-2027/">Start 2027: 3 months free</a>',
 inhoud='''<h2>What is a Google Business Profile?</h2>
<p>A Google Business Profile (formerly Google My Business) is the panel with your business name, address, phone number, hours, photos and reviews that shows up in Google Search and Google Maps. It is free and you manage it yourself.</p>
<p>When someone searches \u201cplumber near me\u201d, Google first shows a map with three businesses. That is where you want to be.</p>
<h2>Google Business Profile setup in 7 steps</h2>
<ol class="stappen">
<li><strong>Go to business.google.com.</strong> Sign in with a Google account you use for work, not your personal one.</li>
<li><strong>Enter your business name.</strong> Exactly as it appears on your signage and registration. No extra keywords in the name: that breaks Google\u2019s rules.</li>
<li><strong>Pick your primary category.</strong> As specific as possible, such as \u201cPlumber\u201d rather than \u201cContractor\u201d. Then add a few secondary categories.</li>
<li><strong>Address or service area.</strong> Don\u2019t serve customers at your address, like most contractors? Hide the address and set a service area with cities or regions.</li>
<li><strong>Phone and website.</strong> Use the number you actually answer and a link to your website.</li>
<li><strong>Verify your business.</strong> Google offers one or more methods: a code by phone or text, email, a live video call, a video recording or a postcard. Google decides which ones you get.</li>
<li><strong>Complete your profile.</strong> Hours, services, a short description and at least ten real photos of your work.</li>
</ol>
<h2>How long does verification take?</h2>
<p>According to <a href="https://support.google.com/business/answer/7107242?hl=en" rel="noopener" target="_blank">Google Business Profile Help</a>, the review after verification usually takes up to 5 business days. Most postcards arrive within 14 days and the code expires after 30 days. Don\u2019t change your name, address or category in that time, or it takes longer.</p>
<h2>How to optimize your Google Business Profile</h2>
<div class="tabel"><table><thead><tr><th>Part</th><th>What to do</th><th>Why</th></tr></thead><tbody>
<tr><td>Category</td><td>Specific primary category plus secondary ones</td><td>Decides which searches you show up for</td></tr>
<tr><td>Service area</td><td>The places you really work</td><td>Nearby customers see you sooner</td></tr>
<tr><td>Photos</td><td>Your own photos of jobs, team and van</td><td>Real photos build more trust than stock images</td></tr>
<tr><td>Reviews</td><td>Ask after every job and reply to every review</td><td>Customers compare stars and replies</td></tr>
<tr><td>Website</td><td>A fast site with your services and areas</td><td>Google and customers check your site before calling</td></tr>
<tr><td>Answering calls</td><td>Pick up when people use the call button</td><td>A missed call is often a missed job</td></tr>
</tbody></table></div>
<h2>How do you get more Google reviews?</h2>
<p>Ask right after a job well done, while the customer is still happy. Send the review link from your profile with your invoice email or text. Reply to every review, critical ones too: new customers read your replies. Buying reviews or offering rewards for them is against Google\u2019s rules.</p>
<h2>Why your profile needs a good website</h2>
<p>Your profile sends people to your website or lets them call straight away. If your site is slow, outdated or hard to use on a phone, they still drop off. With our <a href="/en/website-for-small-business/">small business website</a> we handle a complete site for $49 a month, including copy, hosting and maintenance, and with <a href="/en/start-2027/">Start 2027</a> the first three months are free.</p>
<p>Missing calls because you are on a job? An <a href="/en/phone-assistant/">AI phone assistant</a> answers with your business name and passes on name, number and question.</p>''',
 faq=[('Is a Google Business Profile free?', 'Yes. Creating and managing a Google Business Profile is free. You only pay if you choose to run ads.'),
      ('Can I set up a Google Business Profile without an address?', 'Yes. If you don\u2019t serve customers at your address, hide it and set a service area instead. That is common for contractors, plumbers and cleaning companies.'),
      ('How long until my profile shows up?', 'According to Google, the review after verification usually takes up to 5 business days. A postcard with a code usually arrives within 14 days.'),
      ('Do I need a website for a Google Business Profile?', 'You can do without, but with a good website customers see more of your work and call sooner. Our complete website costs $49 a month.'),
      ('Is there a Google Business Profile setup service?', 'Many agencies offer it, but the setup itself is free and takes about an hour with the steps above. We build the website your profile links to.')],
 endkop='Get found and get chosen', endtekst='Get a website that turns profile visits into calls. The first three months are free with Start 2027.',
 endknoppen='<a class="btn" href="/en/start-2027/">Start 2027: 3 months free</a><a class="btn ghost" href="/en/pricing/">See all prices</a>',
 meer=meer(MEER_EN, '')))


# 22-12: nieuws Consumentenbond over Muse (verzoek Dave). Google-suggesties NL 22-12: 'muse whatsapp uitzetten',
# 'verwijderen', 'gevaarlijk', 'wat is dat'; EN: 'muse whatsapp remove'. Volume nog niet meetbaar (Muse is in NL sinds 7-12).
DATUM_MUSE = ('2026-12-22', '22 december 2026', '22 December 2026')
CB = 'https://www.consumentenbond.nl/nieuws/2026/consumentenbond-raadt-gebruik-ai-agent-muse-af'
WA = 'https://faq.whatsapp.com/1516007700293140'
META_EN = 'https://about.fb.com/news/2026/11/muse-is-rolling-out-to-more-people-around-the-world-muse-does-the-work-you-stay-in-control/'


def bron(url, tekst):
    return '<a href="%s" rel="noopener" target="_blank">%s</a>' % (url, tekst)


def probeer(lang, kop, tekst):
    """Zelfde blok als scripts/assistent_blok.py en try_box() in en_pages.py: adres invullen, assistent start direct."""
    nl = lang == 'nl'
    css = open(os.path.join(kp.ROOT, 'klantenservice-automatiseren-met-ai/index.html'), encoding='utf-8').read()
    css = css[css.index('<style>.asblok'):]
    css = css[:css.index('</style>') + 8]
    pad = '/assistent/' if nl else '/en/assistant/'
    mini = ('Daarna vanaf €49 per maand, of €490 per jaar met de eerste maand gratis. <a href="/assistent/">Zo werkt de assistent</a>' if nl else
            'Then from $49 per month, or $490 per year with the first month free. <a href="/en/assistant/">How the assistant works</a>')
    return f"""<section class="asblok" aria-label="{'Probeer de AI-assistent' if nl else 'Try the AI assistant'}">{css}<h2>{kop}</h2><p>{tekst}</p><form action="{pad}#probeer" method="get"><label for="asb-url" style="position:absolute;left:-9999px">{'Adres van je website' if nl else 'Your website address'}</label><input id="asb-url" name="url" inputmode="url" autocomplete="url" placeholder="{'jouwbedrijf.nl' if nl else 'yourbusiness.com'}" required><input type="hidden" name="start" value="1"><input type="hidden" name="utm_source" value="{'blok-muse-whatsapp' if nl else 'blok-en-muse-whatsapp'}"><button type="submit">{'Maak mijn assistent' if nl else 'Build my assistant'}</button></form><p class="asmini">{mini}</p></section>"""


BLOGS.append(dict(
 lang='nl', pad='/muse-whatsapp/', alt='/en/muse-whatsapp/', auteur='Joris Veenstra', datums=DATUM_MUSE,
 title='Muse in WhatsApp: risico’s, uitzetten en het alternatief',
 desc='De Consumentenbond raadt Muse af, de AI-assistent van Meta in WhatsApp. Lees wat de risico’s zijn, hoe je Muse loskoppelt en hoe het anders kan.',
 crumb='Muse in WhatsApp',
 h1='Muse in WhatsApp: wat zijn de risico’s en hoe kan het anders?',
 answer='Muse is de AI-assistent van Meta die sinds 7 december 2026 ook in WhatsApp zit. Hij kan zelfstandig reizen boeken, mails beantwoorden en bestellingen plaatsen. De Consumentenbond raadt het gebruik voorlopig af, vanwege je privacy en het risico op ongewenste kosten. Wij bouwen AI-assistenten die minder mogen: ze beantwoorden vragen, maar kopen niets en lezen je mailbox niet.',
 voordelen=[('shield', 'Leest geen mailbox', 'Alleen de openbare pagina’s van je eigen website.'), ('euro', 'Kan niets kopen', 'Geen toegang tot je geld of betaalgegevens.'), ('check', 'Gokt niet', 'Weet hij het niet, dan zegt hij dat.')],
 toplink='<a href="/assistent/">Zelf zien hoe onze assistent antwoordt? Probeer hem gratis op je eigen site →</a>',
 formkop='Vraag gratis een demo aan', formvraag='Wat is het adres van je website?',
 formplaceholder='Bijv. jouwbedrijf.nl', pakket='AI-assistent', formknop='Vraag gratis demo aan',
 inhoud=f"""<h2>Wat is Muse in WhatsApp?</h2>
<p>Muse is een AI-agent: een assistent die niet alleen antwoord geeft, maar ook dingen voor je doet. Hij bezoekt websites, vult formulieren in, boekt een vakantie of vraagt geld terug. Dat gaat door terwijl de app dicht is. Om dat te kunnen, vraagt hij toegang tot bijvoorbeeld je mail en je agenda.</p>
<h2>Waarom waarschuwt de Consumentenbond voor Muse?</h2>
<p>De {bron(CB, 'Consumentenbond')} noemt vier bezwaren:</p>
<ul>
<li><strong>Muse kan misleid worden.</strong> Kwaadwillenden kunnen via een website of een mail proberen de assistent te sturen, bijvoorbeeld om iets te bestellen.</li>
<li><strong>Muse kan fouten maken.</strong> Denk aan een verkeerde vlucht die wordt omgeboekt. Volgens de Consumentenbond legt Meta de aansprakelijkheid voor fouten grotendeels bij anderen.</li>
<li><strong>Muse ziet ook gegevens van anderen.</strong> In je mailbox staan berichten van familie, collega’s en klanten. Zij hebben daar geen toestemming voor gegeven.</li>
<li><strong>Onduidelijk is wie hij dient.</strong> Het is niet te zien waarom Muse een bepaald product aanraadt, en Meta werkt aan manieren om bedrijven te laten betalen voor aankopen via Muse.</li>
</ul>
<h2>Wat zegt Meta zelf?</h2>
<p>{bron(META_EN, 'Meta')} schrijft dat Muse voor elke aankoop eerst om akkoord vraagt, en dat je per app kiest wat hij mag, zoals mail alleen lezen. Gesprekken gaan volgens Meta niet naar de advertentiesystemen. Of je gesprekken helpen om de AI van Meta te trainen, stel je zelf in. Die instelling staat aan als je begint.</p>
<h2>Hoe koppel je Muse los van WhatsApp?</h2>
<ol class="stappen">
<li><strong>Open de chat met Muse.</strong> Doe dit op je telefoon, want in WhatsApp Web kan het niet. De chat kan de naam hebben die je je assistent zelf gaf.</li>
<li><strong>Tik op de foto van de assistent.</strong></li>
<li><strong>Kies voor loskoppelen en bevestig.</strong> Daarna kun je de chat verwijderen.</li>
<li><strong>Wis je gegevens.</strong> Dat gaat apart, in de Muse-app: Instellingen, gegevensbeheer, Muse resetten. Dit kun je niet terugdraaien.</li>
</ol>
<p>Het icoon van Muse kun je voorlopig niet weghalen. De actuele stappen staan in het {bron(WA, 'Helpcentrum van WhatsApp')}.</p>
<h2>Heb je een bedrijf? Koppel je zakelijke mail niet zomaar</h2>
<p>In je zakelijke mailbox staan namen, adressen, offertes en soms gevoelige informatie van klanten. Koppel je die aan een persoonlijke assistent, dan deel je ook hun gegevens. Als ondernemer ben jij daar volgens de AVG verantwoordelijk voor. Spreek daarom met je team af welke AI-tools zijn toegestaan, en dat de zakelijke mail en agenda er niet zonder overleg aan gekoppeld worden.</p>
<h2>Waarom doet ToolMatch het anders?</h2>
<p>Muse is een persoonlijke assistent die zoveel mogelijk voor je regelt. Onze assistent staat op de website van een bedrijf en heeft één taak: vragen van klanten beantwoorden. Daar is weinig toegang voor nodig, dus krijgt hij die ook niet. Een verwerkersovereenkomst zit bij elk pakket.</p>
<div class="tabel"><table><thead><tr><th></th><th>Muse van Meta</th><th>AI-assistent van ToolMatch</th></tr></thead><tbody>
<tr><td>Voor wie</td><td>Jou persoonlijk</td><td>De klanten op je website</td></tr>
<tr><td>Wat hij leest</td><td>Wat je koppelt, zoals mail en agenda</td><td>De openbare pagina’s van je eigen site</td></tr>
<tr><td>Kopen of boeken</td><td>Ja, na jouw akkoord</td><td>Nee, dat kan hij niet</td></tr>
<tr><td>AI trainen met gesprekken</td><td>Staat aan, kun je uitzetten</td><td>Nee</td></tr>
<tr><td>Bewaren</td><td>Op servers van Meta, tot je het wist</td><td>In de EU, na 12 maanden automatisch gewist</td></tr>
</tbody></table></div>
<h3>Bedragen worden gecontroleerd voordat je klant ze ziet</h3>
<p>Ook onze assistent gebruikt een taalmodel, en taalmodellen maken fouten. Daarom vergelijken we elk bedrag, elke tijd en elk telefoonnummer in een antwoord met de tekst van je site. Staat het daar niet, dan gaat het antwoord niet de deur uit. De bezoeker kan dan zijn gegevens achterlaten en jij krijgt een mail.</p>
<h3>Wil je meer automatiseren? Dan houd jij de knop</h3>
<p>Voor offertes en klantmails maken we ook tools die wel met je mailbox werken. Die zetten een concept klaar. Jij leest het en verstuurt het zelf. Lees hoe dat gaat bij <a href="/klantenservice-automatiseren-met-ai/">klantenservice automatiseren met AI</a>.</p>
{probeer('nl', 'Probeer het op je eigen website', 'Vul je adres in en stel de vragen die je klanten ook stellen. Binnen een minuut zie je wat de assistent antwoordt, gratis en zonder account.')}""",
 faq=[('Is Muse in WhatsApp gevaarlijk?', 'Muse is geen virus, maar er zitten wel risico’s aan. De Consumentenbond raadt het gebruik voorlopig af, omdat Muse fouten kan maken, misleid kan worden en veel persoonlijke gegevens kan inzien als je je mail koppelt.'),
      ('Kan Muse al mijn WhatsApp-gesprekken lezen?', 'Nee, niet vanzelf. In WhatsApp ziet Muse het gesprek dat je met hem voert. Je andere chats ziet hij alleen als je die zelf met hem deelt.'),
      ('Kan ik Muse uit WhatsApp verwijderen?', 'Je kunt Muse loskoppelen en de chat verwijderen. Het icoon blijft voorlopig staan. Je gegevens wis je apart in de Muse-app.'),
      ('Kan Muse zonder toestemming iets kopen?', 'Volgens Meta vraagt Muse voor elke aankoop eerst om akkoord. De Consumentenbond waarschuwt dat hij daarbij vaak te weinig uitlegt waar je precies toestemming voor geeft. Lees dus goed wat je goedkeurt.'),
      ('Werkt de assistent van ToolMatch ook in WhatsApp?', 'De AI-assistent staat op je website, niet in WhatsApp. Gebruik je WhatsApp Business, dan kunnen we in het Pro-pakket conceptantwoorden klaarzetten die jij zelf verstuurt.'),
      ('Wat kost een AI-assistent voor mijn website?', 'Vanaf €49 per maand of €490 per jaar, exclusief btw. Bij een jaarabonnement is de eerste maand gratis. Uitproberen kan zonder account.')],
 endkop='Een assistent die doet wat hij moet doen, en niet meer', endtekst='Probeer hem gratis op je eigen website. Je ziet binnen een minuut wat je klanten te lezen krijgen.',
 endknoppen='<a class="btn" href="/assistent/">Maak mijn assistent</a><a class="btn ghost" href="/prijzen/">Bekijk alle prijzen</a>',
 meer=[('/assistent/', 'AI-assistent voor je website'), ('/ai-chatbot-laten-maken/', 'Chatbot laten maken'), ('/klantenservice-automatiseren-met-ai/', 'Klantenservice automatiseren'),
       ('/ai-agent-laten-maken/', 'AI-agent laten maken'), ('/ai-automatisering-mkb/', 'AI-automatisering mkb'), ('/telefoonassistent/', 'Telefoonassistent'),
       ('/start-2027/', 'Start 2027: 3 maanden gratis'), ('/google-bedrijfsprofiel/', 'Google Bedrijfsprofiel aanmaken'), ('/prijzen/', 'Prijzen')]))

BLOGS.append(dict(
 lang='en', pad='/en/muse-whatsapp/', alt='/muse-whatsapp/', auteur='Joris Veenstra', datums=DATUM_MUSE,
 title='Muse on WhatsApp: risks and how to remove it',
 desc='A Dutch consumer watchdog advises against Muse, Meta’s AI agent on WhatsApp. See the risks, how to disconnect it and what a safer assistant looks like.',
 crumb='Muse on WhatsApp',
 h1='Muse on WhatsApp: what are the risks, and what is the alternative?',
 answer='Muse is Meta’s AI agent, and it also works inside WhatsApp. It can book trips, answer emails and place orders for you. The Dutch consumer association Consumentenbond advises against using it for now, because of privacy and the risk of unwanted costs. We build AI assistants that are allowed to do less: they answer questions, but buy nothing and never read your inbox.',
 voordelen=[('shield', 'No inbox access', 'It only reads the public pages of your own website.'), ('euro', 'Can’t buy anything', 'No access to your money or payment details.'), ('check', 'Doesn’t guess', 'If it doesn’t know, it says so.')],
 topknoppen='<a class="btn" href="/en/assistant/">Try the assistant on your site</a><a class="btn ghost" href="/en/pricing/">See pricing</a>',
 inhoud=f"""<h2>What is Muse on WhatsApp?</h2>
<p>Muse is an AI agent: an assistant that doesn’t just answer, but also does things for you. It visits websites, fills in forms, books a vacation or chases a refund, even while the app is closed. To do that, it asks for access to things like your email and calendar. It has been available across the EU since December 7, 2026, after launching earlier in the US and the UK.</p>
<h2>Why does a consumer watchdog warn against Muse?</h2>
<p>The {bron(CB, 'Consumentenbond')} (in Dutch) raises four concerns:</p>
<ul>
<li><strong>Muse can be tricked.</strong> Attackers can try to steer the agent through a website or an email, for example to place an order.</li>
<li><strong>Muse can make mistakes.</strong> Think of the wrong flight being rebooked. According to the Consumentenbond, Meta’s terms largely shift liability for errors away from Meta.</li>
<li><strong>Muse also sees other people’s data.</strong> Your inbox holds messages from family, coworkers and customers. They never agreed to that.</li>
<li><strong>It’s unclear whose side it is on.</strong> You can’t see why Muse recommends a product, and Meta is working on ways for businesses to pay for purchases made through Muse.</li>
</ul>
<h2>What does Meta say?</h2>
<p>{bron(META_EN, 'Meta')} says Muse always asks for approval before a purchase, and that you choose what it may do in each app, such as read-only email. According to Meta, conversations are not shared with its ad systems. You decide whether your conversations help train Meta’s AI. That setting is on when you start.</p>
<h2>How do you disconnect Muse from WhatsApp?</h2>
<ol class="stappen">
<li><strong>Open the chat with Muse.</strong> Use your phone, because it doesn’t work in WhatsApp Web. The chat may carry the name you gave your agent.</li>
<li><strong>Tap the agent’s picture.</strong></li>
<li><strong>Tap Disconnect and confirm.</strong> After that you can delete the chat.</li>
<li><strong>Erase your data.</strong> This is a separate step in the Muse app: Settings, Data controls, Reset Muse. You can’t undo it.</li>
</ol>
<p>For now, the Muse icon itself can’t be removed. You’ll find the current steps in the {bron(WA, 'WhatsApp Help Center')}.</p>
<h2>Running a business? Think twice before connecting your work email</h2>
<p>Your work inbox holds names, addresses, quotes and sometimes sensitive details about customers. Connect it to a personal assistant and you share their data too. Under privacy laws such as the GDPR, that is your responsibility. Agree with your team which AI tools are allowed, and that nobody connects work email or calendars without checking first.</p>
<h2>What does ToolMatch do differently?</h2>
<p>Muse is a personal assistant that takes on as much as possible for you. Our assistant sits on a business website and has one job: answering customers’ questions. That takes very little access, so it gets very little. A data processing agreement comes with every plan.</p>
<div class="tabel"><table><thead><tr><th></th><th>Meta’s Muse</th><th>ToolMatch assistant</th></tr></thead><tbody>
<tr><td>Who it’s for</td><td>You personally</td><td>The customers on your website</td></tr>
<tr><td>What it reads</td><td>Whatever you connect, such as email and calendar</td><td>The public pages of your own site</td></tr>
<tr><td>Buying or booking</td><td>Yes, after your approval</td><td>No, it can’t</td></tr>
<tr><td>Conversations used to train AI</td><td>On by default, you can turn it off</td><td>No</td></tr>
<tr><td>Storage</td><td>On Meta’s servers, until you erase it</td><td>In the EU, deleted automatically after 12 months</td></tr>
</tbody></table></div>
<h3>Amounts are checked before your customer sees them</h3>
<p>Our assistant uses a language model too, and language models make mistakes. That’s why we compare every amount, time and phone number in an answer with the text on your site. If it isn’t there, the answer doesn’t go out. The visitor can leave their details instead, and you get an email.</p>
<h3>Want to automate more? You keep the final say</h3>
<p>For quotes and customer emails we also build tools that do work with your inbox. They prepare a draft. You read it and send it yourself. See how to <a href="/en/automate-customer-service-with-ai/">automate customer service with AI</a>.</p>
{probeer('en', 'Try it on your own website', 'Enter your address and ask what your customers ask. Within a minute you’ll see how the assistant answers, free and without an account.')}""",
 faq=[('Is Muse on WhatsApp safe?', 'Muse isn’t a virus, but it does carry risks. The Dutch Consumentenbond advises against using it for now, because it can make mistakes, can be tricked and can see a lot of personal data once you connect your email.'),
      ('Can Muse read all my WhatsApp chats?', 'Not by default. In WhatsApp, Muse sees the conversation you have with it. It only sees other chats if you share them yourself.'),
      ('Can I remove Muse from WhatsApp?', 'You can disconnect Muse and delete the chat. The icon stays for now. You erase your data separately in the Muse app.'),
      ('Can Muse buy things without permission?', 'According to Meta, Muse asks for approval before every purchase. The Consumentenbond warns that it often explains too little about what you are approving, so read carefully before you agree.'),
      ('Does the ToolMatch assistant work in WhatsApp?', 'The AI assistant lives on your website, not in WhatsApp. If you use WhatsApp Business, our Pro plan can prepare draft replies that you send yourself.'),
      ('What does an AI assistant for my website cost?', 'From $49 per month or $490 per year, excluding sales tax. With a yearly plan the first month is free. You can try it without an account.')],
 endkop='An assistant that does its job, and nothing more', endtekst='Try it for free on your own website. Within a minute you’ll see what your customers would read.',
 endknoppen='<a class="btn" href="/en/assistant/">Build my assistant</a><a class="btn ghost" href="/en/pricing/">See all prices</a>',
 meer=[('/en/assistant/', 'AI assistant for your website'), ('/en/ai-chatbot-for-business/', 'AI chatbot'), ('/en/automate-customer-service-with-ai/', 'Customer service with AI'),
       ('/en/ai-agent-for-business/', 'AI agent'), ('/en/ai-automation-for-small-business/', 'AI automation'), ('/en/phone-assistant/', 'Phone assistant'),
       ('/en/start-2027/', 'Start 2027: 3 months free'), ('/en/google-business-profile-setup/', 'Google Business Profile setup'), ('/en/pricing/', 'Pricing')]))


if __name__ == '__main__':
    # Zonder argument: alles. Met deel van het pad (bijv. muse) alleen die pagina's.
    filt = sys.argv[1] if len(sys.argv) > 1 else ''
    for p in BLOGS:
        if filt not in p['pad']:
            continue
        pad = kp.pagina(p, p['lang'])
        f = os.path.join(kp.ROOT, pad.strip('/'), 'index.html')
        t = open(f, encoding='utf-8').read()
        d = p.get('datums', DATUM)
        t = t.replace('2026-12-20', d[0]).replace('20 december 2026', d[1]).replace('20 December 2026', d[2])
        open(f, 'w', encoding='utf-8').write(t)
        print(pad, len(p['title']), len(p['desc']))
