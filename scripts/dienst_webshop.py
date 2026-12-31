# -*- coding: utf-8 -*-
"""Inhoud /webshop-laten-maken/ en /en/ecommerce-website-design/ (verbetervraag 31-12-2026).
Aanleiding: ShopMatch stuurt mensen die een webshop willen naar ToolMatch, maar hier stond nergens wat ze krijgen, en /website-abonnement/ sprak zichzelf tegen.
Google Trends 30-12-2026 (12 maanden, gemiddeld): NL 'website laten maken' 68, 'website abonnement' 18 (Ahrefs >100), 'webshop laten maken' 6, 'webshop bouwen' 5, 'webshop kosten' 2;
stijgend: 'webshop laten maken met ideal', 'prijs webshop laten maken', 'kosten webshop laten maken'. Wereldwijd 'ecommerce website design' 7, 'ecommerce website cost' 3, 'ecommerce website for small business' 1.
VASTE REGELS: per klant een prijs vooraf, dus nooit een bedrag of levertijd voor de webshop noemen (Dave 29-12-2026). De €49 is voor een gewone website.
Betaalaccount op naam van de klant, geld rechtstreeks naar de klant, geen commissie (Dave 10-12-2026). Aantal producten onbeperkt en ook zakelijke verkoop (Dave 30-12-2026).
Bedragen van anderen bekeken op 30-12-2026: searchlab.nl/kosten/wat-kost-een-webshop-laten-maken, trustoo.nl/kosten/webdesign-kosten, mollie.com/pricing, jouwweb.nl/tarieven, webfx.com (twee prijsgidsen), stripe.com/pricing."""

NL = dict(
 lang='nl', pad='/webshop-laten-maken/', alt='/en/ecommerce-website-design/', auteur='Eva Dijkstra', gemaakt='2026-12-31', datum='2026-12-31',
 title='Webshop laten maken met iDEAL: prijs vooraf | ToolMatch',
 desc='Webshop laten maken? Wij bouwen hem met iDEAL en regelen hosting en onderhoud. Je hoort de prijs vooraf. Bekijk ook wat een webshop elders kost.',
 crumb='Webshop laten maken', h1='Webshop laten maken: wij bouwen, jij verkoopt',
 answer='Wij bouwen je webshop en regelen daarna de hosting en het onderhoud. Je klanten betalen met iDEAL, via een betaalaccount op jouw naam. Vertel wat je verkoopt en je hoort vooraf wat het kost. Elders betaal je voor de bouw meestal €1.000 tot €15.000.',
 knop='Vraag je prijs aan', knopkort='Vraag je prijs aan', knop2=('/website-voorbeeld/peer-en-kap/', 'Probeer een voorbeeldwebshop'), pakket='Webshop',
 prijs=None, per=False, stap='webshop',
 feit=[('Vooraf', 'weet je de prijs'), ('iDEAL', 'op je eigen rekening'), ('0%', 'commissie over je verkoop')],
 inhoud='''<h2>Wat krijg je?</h2>
<ul><li><strong>Een pagina per product.</strong> Met foto’s, de prijs en een keuze in maat of kleur.</li><li><strong>Een winkelwagen die ook op de telefoon werkt.</strong> Elke bestelling komt compleet in je mail.</li><li><strong>Bezorgen of ophalen.</strong> Met jouw verzendkosten en levertijd.</li><li><strong>Hosting en onderhoud.</strong> Updates, back-ups en een beveiligde verbinding.</li><li><strong>Aanmelding bij Google.</strong> Met je producten in de titels en teksten.</li></ul>
<p>Je mag zoveel producten hebben als je wilt. Verkopen aan bedrijven kan ook.</p>
<h2>Probeer eerst een voorbeeld</h2>
<p>Peer & Kap is een lampenwinkel die we hebben bedacht. Zet een lamp aan, kies een kleur en doe hem in je tas. Jouw webshop krijgt een eigen stijl, met je eigen producten en foto’s. <a href="/website-voorbeeld/peer-en-kap/">Open Peer & Kap</a>.</p>
<p>Wil je een echte winkel zien? In onze eigen shop op SimracingMatch maken mensen een poster van hun favoriete circuit. Ze rekenen af met iDEAL, creditcard of PayPal. <a href="/werk/simracingmatch/">Bekijk hoe die werkt</a>.</p>
<h2 id="kosten">Wat kost een webshop laten maken?</h2>
<div class="tabel"><table><thead><tr><th></th><th>Bouwen</th><th>Daarna</th></tr></thead><tbody>
<tr><td>Zelf bouwen</td><td>€0 tot €500</td><td>€10 tot €100 per maand</td></tr>
<tr><td>Freelancer</td><td>€2.000 tot €8.000</td><td>€50 tot €200 per maand</td></tr>
<tr><td>Webbureau</td><td>€5.000 tot €15.000</td><td>€100 tot €500 per maand</td></tr>
<tr><td>ToolMatch</td><td>Je hoort de prijs vooraf</td><td>Hosting en onderhoud zitten erin</td></tr>
</tbody></table></div>
<p>De bedragen van freelancers en bureaus komen uit het <a href="https://searchlab.nl/kosten/wat-kost-een-webshop-laten-maken" target="_blank" rel="noopener">overzicht van Searchlab</a>. <a href="https://trustoo.nl/kosten/webdesign-kosten/" target="_blank" rel="noopener">Trustoo</a> noemt €1.000 tot €3.000 voor een eenvoudige webshop en €3.000 tot €7.000 voor een uitgebreide.</p>
<h2>Waar hangt jouw prijs van af?</h2>
<p>Tien soorten kaarsen zijn sneller klaar dan driehonderd schoenen in acht maten. Daarom krijg je een prijs voor jouw winkel. Dit willen we ervoor weten:</p>
<ul><li>Hoeveel producten je hebt, en in hoeveel maten of kleuren.</li><li>Of je productteksten en foto’s al klaar zijn.</li><li>Of je webshop gekoppeld moet worden aan je kassa, voorraad of boekhouding.</li><li>Of er al een webshop is die we moeten overzetten.</li></ul>''',
 form=dict(kop='Vraag je prijs aan', uitleg='Binnen 1 werkdag hoor je van ons. Je zit nog nergens aan vast.', veld=('producten', 'Aantal producten', 'Hoeveel producten heb je?', 'Bijv. 40, in 3 kleuren'),
           vraag='Wat verkoop je, en heb je al een website?', vraagkop='Verkoopt', vb='Bijv. handgemaakte tassen. Ik heb al een site: jouwbedrijf.nl',
           dank='Dank je! Je hoort binnen 1 werkdag van ons.'),
 voorvul=('Mijn website is', 'Ik verkoop'),
 na='''<h2>Welke kosten komen er per jaar bij?</h2>
<p>De bouw is niet het enige wat je betaalt. Vraag bij elke offerte wat hiervan al in de prijs zit:</p>
<div class="tabel"><table><thead><tr><th>Waarvoor</th><th>Wat je vaak betaalt</th></tr></thead><tbody>
<tr><td>Domeinnaam</td><td>€10 tot €50 per jaar</td></tr>
<tr><td>Hosting en onderhoud</td><td>€50 tot €500 per maand. Bij ons zit dit erin</td></tr>
<tr><td>Betaling met iDEAL</td><td>€0,32 per bestelling</td></tr>
<tr><td>Betaling met creditcard</td><td>1,8% van het bedrag plus €0,25</td></tr>
</tbody></table></div>
<p>Bij 500 bestellingen met iDEAL betaal je dus €160 per jaar. Dat zijn de <a href="https://www.mollie.com/pricing" target="_blank" rel="noopener">tarieven van Mollie</a>, de betaaldienst die wij zelf ook gebruiken. Een vast bedrag per maand betaal je daar niet.</p>
<h2>Het geld gaat naar jou, niet via ons</h2>
<p>Je betaalaccount staat op jouw naam en Mollie maakt je omzet over naar je eigen bankrekening. Wij rekenen geen commissie over wat je verkoopt.</p>
<p>Ook je domeinnaam, productfoto’s, teksten en klantgegevens zijn van jou. Stop je bij ons, dan gaat de webshop offline. Overnemen kan op aanvraag.</p>
<h2>Wat moet er volgens de wet in je webshop staan?</h2>
<p>Verkoop je aan consumenten, dan horen deze onderdelen erbij. Wij nemen ze mee als we je webshop bouwen:</p>
<ul><li>Je bedrijfsgegevens: naam, adres, e-mail, telefoonnummer, KvK-nummer en btw-nummer.</li><li>Prijzen inclusief btw, met de verzendkosten erbij vóórdat iemand bestelt.</li><li>Uitleg over de 14 dagen bedenktijd, met een herroepingsknop. Die knop is sinds juni 2026 verplicht.</li><li>Een bevestiging per mail na elke bestelling.</li><li>Een privacyverklaring, en toestemming voor cookies die niet strikt nodig zijn.</li></ul>
<p>Maak je iets speciaal voor een klant, of bederft het snel? Dan geldt de bedenktijd meestal niet. Alle regels staan bij het <a href="https://ondernemersplein.overheid.nl/wetten-en-regels/regels-voor-online-verkoop/" target="_blank" rel="noopener">Ondernemersplein</a> en de uitleg over de knop bij de <a href="https://www.kvk.nl/wetten-en-regels/herroepingsknop-verplicht-voor-webshops/" target="_blank" rel="noopener">KVK</a>.</p>
<h2>Zelf bouwen of laten maken?</h2>
<p>Zelf bouwen is goedkoper. Heb je tijd en hooguit tien producten, dan begin je al voor ongeveer €10 per maand. Op <a href="https://shopmatch.nl/vergelijken/" target="_blank" rel="noopener">ShopMatch</a>, ook een site van ons, vergelijk je de bekendste webshopplatforms.</p>
<p>Laat je webshop maken als je je tijd liever in je producten steekt, of als er een koppeling met een ander programma nodig is. Wil je nog niets online verkopen? Dan is een <a href="/website-laten-maken/">gewone website voor €49 per maand</a> genoeg.</p>
<h2>Hoe werkt het?</h2>
<ol class="stappen"><li><strong>Je vraagt je prijs aan.</strong> Binnen 1 werkdag hoor je van ons.</li><li><strong>Je krijgt een voorstel.</strong> Daarin staat wat we bouwen, wat het kost en wanneer het klaar is.</li><li><strong>Je stuurt je producten.</strong> Een lijst in Excel en een map met foto’s is genoeg.</li><li><strong>Je doet een proefbestelling.</strong> Klopt alles, dan gaat je winkel open.</li></ol>''',
 faq=[('Wat kost een webshop laten maken?', 'Een freelancer vraagt meestal €2.000 tot €8.000 en een webbureau €5.000 tot €15.000. Daar komen hosting en onderhoud nog bij. Bij ToolMatch hoor je vooraf wat jouw webshop kost.'),
      ('Zit een webshop in het abonnement van €49 per maand?', 'Nee, die €49 is voor een website zonder winkel. Voor een webshop krijg je vooraf een eigen prijs, omdat er meer werk in zit.'),
      ('Kunnen klanten in mijn webshop met iDEAL betalen?', 'Ja. We koppelen je webshop aan een betaaldienst zoals Mollie, met een account op jouw naam. Creditcard en andere betaalmethoden kun je daar ook aanzetten.'),
      ('Hoelang duurt het voordat mijn webshop klaar is?', 'Dat hangt af van het aantal producten en de koppelingen die je nodig hebt. In je voorstel staat wanneer hij klaar is.'),
      ('Kan ik mijn producten en prijzen zelf aanpassen?', 'Zet in je aanvraag hoe vaak je producten en prijzen veranderen. In het voorstel lees je dan hoe je ze bijhoudt.'),
      ('Kunnen jullie mijn huidige webshop overzetten?', 'Meestal wel. Stuur je webadres mee, dan kijken we of je producten, foto’s en teksten over kunnen.')],
 meer=[('/website-voorbeelden/', 'Website voorbeelden'), ('/website-laten-maken/', 'Website laten maken'), ('/website-abonnement/', 'Website abonnement'), ('/ai-voor-webshops/', 'AI voor webshops'), ('/wordpress-onderhoud/', 'WordPress onderhoud'), ('/prijzen/', 'Prijzen')])

EN = dict(
 lang='en', pad='/en/ecommerce-website-design/', alt='/webshop-laten-maken/', auteur='Eva Dijkstra', gemaakt='2026-12-31', datum='2026-12-31',
 title='Ecommerce website design for small business | ToolMatch',
 desc='Ecommerce website design with the price agreed up front. We build your online store and look after hosting and maintenance. See what it costs elsewhere.',
 crumb='Ecommerce website design', h1='Ecommerce website design: we build it, you sell',
 answer='We build your online store and then look after hosting and maintenance. Customers pay by card through a payment account in your name. Tell us what you sell and you’ll know the price before you commit. Elsewhere, an ecommerce website usually costs $2,000 to $25,000 to build.',
 knop='Request your price', knopkort='Request your price', knop2=('/en/website-example/peer-en-kap/', 'Try an example store'), pakket='Webshop',
 prijs=None, per=False, stap='webshop',
 feit=[('Up front', 'you know the price'), ('Paid out', 'to your own account'), ('0%', 'commission on your sales')],
 inhoud='''<h2>What do you get?</h2>
<ul><li><strong>A page for every product.</strong> With photos, the price and a choice of size or color.</li><li><strong>A cart that works on a phone too.</strong> Every order lands in your inbox in full.</li><li><strong>Delivery or pickup.</strong> With your own shipping costs and delivery times.</li><li><strong>Hosting and maintenance.</strong> Updates, backups and a secure connection.</li><li><strong>Submission to Google.</strong> With your products in the titles and copy.</li></ul>
<p>You can have as many products as you like. Selling to other businesses is possible too.</p>
<h2>Try an example first</h2>
<p>Peer & Kap is a lamp shop we made up. Switch on a lamp, choose a color and add it to your bag. Your store gets its own style, with your own products and photos. <a href="/en/website-example/peer-en-kap/">Open Peer & Kap</a>.</p>
<p>Want to see a real one? In our own shop on SimracingMatch, people make a poster of their favorite race track. They pay by card, PayPal or iDEAL. <a href="/en/work/simracingmatch/">See how it works</a>.</p>
<h2 id="cost">How much does an ecommerce website cost?</h2>
<div class="tabel"><table><thead><tr><th></th><th>To build</th><th>After that</th></tr></thead><tbody>
<tr><td>Build it yourself</td><td>Your own time</td><td>Up to $500 a month for a website builder</td></tr>
<tr><td>Have it built</td><td>$2,000 to $25,000 for 100 to 1,000 products</td><td>Maintenance from about $3,600 a year</td></tr>
<tr><td>ToolMatch</td><td>You know the price up front</td><td>Hosting and maintenance included</td></tr>
</tbody></table></div>
<p>These amounts come from WebFX’s guides to <a href="https://www.webfx.com/industries/retail-ecommerce/ecommerce/web-design/" target="_blank" rel="noopener">ecommerce websites</a> and <a href="https://www.webfx.com/blog/internet/how-much-does-it-cost-to-have-an-online-store/" target="_blank" rel="noopener">online stores</a>.</p>
<h2>What does your price depend on?</h2>
<p>Ten kinds of candles take less work than three hundred shoes in eight sizes. That’s why you get a price for your store. This is what we’d like to know:</p>
<ul><li>How many products you have, and in how many sizes or colors.</li><li>Whether your product descriptions and photos are ready.</li><li>Whether your store needs to connect to your point of sale, inventory or accounting software.</li><li>Whether there’s an existing store we need to move.</li></ul>''',
 form=dict(kop='Request your price', uitleg='You’ll hear from us within 1 working day. There’s no obligation.', veld=('producten', 'Number of products', 'How many products do you have?', 'E.g. 40, in 3 colors'),
           vraag='What do you sell, and do you have a website?', vraagkop='Sells', vb='E.g. handmade bags. I already have a site: yourcompany.com',
           dank='Thank you! You’ll hear from us within 1 working day.'),
 voorvul=('My website is', 'I sell'),
 na='''<h2>What other costs are there each year?</h2>
<p>The build isn’t the only thing you pay for. With every quote, ask which of these are already included:</p>
<div class="tabel"><table><thead><tr><th>What for</th><th>What to expect</th></tr></thead><tbody>
<tr><td>Hosting and maintenance</td><td>Often billed separately. Included with us</td></tr>
<tr><td>Card payments in the US</td><td>2.9% plus $0.30 per order with Stripe</td></tr>
<tr><td>Card payments in Europe</td><td>1.8% plus €0.25 per order with Mollie</td></tr>
</tbody></table></div>
<p>On a $50 order in the US you pay $1.75. Those are the standard rates of <a href="https://stripe.com/pricing" target="_blank" rel="noopener">Stripe</a> for domestic cards and <a href="https://www.mollie.com/pricing" target="_blank" rel="noopener">Mollie</a> for European consumer cards. Neither charges a setup fee.</p>
<h2>The money goes to you, not through us</h2>
<p>The payment account is in your name, and the payment provider pays out to your own bank account. We don’t take a commission on your sales. Which provider suits you depends on the country you’re in, so we look at that together.</p>
<p>Your domain name, product photos, copy and customer data are yours too. If you leave us, the store goes offline. Taking it over is possible on request.</p>
<h2>What should every online store have?</h2>
<ul><li>Your company name, address and contact details, easy to find.</li><li>The full price, including shipping, before someone orders.</li><li>A clear return policy.</li><li>A confirmation by email after every order.</li><li>A privacy policy.</li></ul>
<p>Do you sell to consumers in the European Union? Then most orders come with a 14-day right to cancel, and since June 2026 your store needs a button for it. We build that in.</p>
<h2>Build it yourself or have it built?</h2>
<p>Building it yourself costs less. If you have the time and only a few products, a website builder is a good place to start.</p>
<p>Have your store built if you’d rather spend your time on your products, or if it has to connect to other software. Not ready to sell online yet? Then a <a href="/en/website-for-small-business/">regular website for $49 a month</a> is enough.</p>
<h2>How does it work?</h2>
<ol class="stappen"><li><strong>You request your price.</strong> You’ll hear from us within 1 working day.</li><li><strong>You get a proposal.</strong> It says what we build, what it costs and when it’s ready.</li><li><strong>You send your products.</strong> A spreadsheet and a folder of photos will do.</li><li><strong>You place a test order.</strong> If everything is right, your store opens.</li></ol>''',
 faq=[('How much does an ecommerce website cost for a small business?', 'Having one built usually costs $2,000 to $25,000, depending on the number of products and features. Hosting and maintenance are extra. With ToolMatch you know the price of your store up front.'),
      ('Is an online store included in the $49 plan?', 'No, the $49 is for a website without a store. For an online store you get your own price up front, because there’s more work in it.'),
      ('How do customers pay in my store?', 'We connect your store to a payment provider, with an account in your name. Customers can pay by card, and you can switch on other payment methods there too.'),
      ('How long does it take to build an online store?', 'That depends on the number of products and the connections you need. Your proposal says when it will be ready.'),
      ('Can I change products and prices myself?', 'Tell us in your request how often your products and prices change. The proposal then explains how you keep them up to date.'),
      ('Can you move my existing online store?', 'Usually, yes. Send us your web address and we’ll check whether your products, photos and copy can be moved.'),
      ('Do you work with businesses outside the Netherlands?', 'Yes. We work online and in English, with businesses in the US, the UK, Europe and beyond.')],
 meer=[('/en/website-examples/', 'Website examples'), ('/en/website-for-small-business/', 'Small business website design'), ('/en/pay-monthly-website/', 'Pay monthly website'), ('/en/ai-for-online-stores/', 'AI for online stores'), ('/en/wordpress-maintenance-services/', 'WordPress maintenance'), ('/en/pricing/', 'Pricing')])
