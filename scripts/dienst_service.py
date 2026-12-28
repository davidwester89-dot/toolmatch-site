# -*- coding: utf-8 -*-
"""Inhoud /wordpress-onderhoud/ en /en/wordpress-maintenance-services/: het servicecontract voor websites die een ander bouwde.
Dave 29-12-2026 op de kaart: 99 per maand, storing reactie binnen 4 werkuren (ma-vr 9-17), verder 1 werkdag, 1 uur werk per maand. Voorwaarden v24 artikel 15.16:
wijzigt hier een bedrag, tijd of belofte, dan eerst langs Dave en ook in de voorwaarden (NL en EN).
Zoekvolume Ahrefs 29-12-2026: NL 'wordpress onderhoud' >1000 (Easy), 'wordpress onderhoud kosten', '... prijzen', 'wordpress onderhoudscontract', 'wordpress beheer', 'website beheer',
'wat is een service level agreement' >100 (Easy). Op 'servicecontract website' wordt niet gezocht. VS 'wordpress maintenance services' >1000 (Easy), 'wordpress maintenance plans', 'website care plan' >100."""

NL = dict(
 lang='nl', pad='/wordpress-onderhoud/', alt='/en/wordpress-maintenance-services/', auteur='Maarten Schouten', gemaakt='2026-12-29', datum='2026-12-29',
 title='WordPress onderhoud met servicecontract €99 | ToolMatch',
 desc='WordPress onderhoud uitbesteden voor €99 per maand: updates, back-ups en 1 uur werk. Bij een storing reactie binnen 4 werkuren. Elke maand opzegbaar.',
 crumb='WordPress onderhoud', h1='WordPress onderhoud met een servicecontract',
 answer='Heeft iemand anders je website gebouwd en is er niemand die hem bijhoudt? Dan nemen wij het onderhoud over. We doen de updates en back-ups, en ligt je website eruit, dan reageren we binnen 4 werkuren.',
 knop='Laat je website bekijken', knopkort='Laat je site bekijken', knop2=('#kosten', 'Bekijk wat het kost'), pakket='Website (servicecontract)', prijs='99', per=True, stap='service',
 feit=[('€99', 'per maand, excl. btw'), ('4 werkuren', 'reactietijd bij een storing'), ('Per maand', 'opzegbaar')],
 inhoud='''<h2>Wat zit er in het servicecontract?</h2>
<ul><li><strong>Updates.</strong> Van WordPress, je thema en je plug-ins. Daarna kijken we of alles nog werkt.</li><li><strong>Back-ups.</strong> Gaat er iets mis, dan zetten we een eerdere versie terug.</li><li><strong>Controle.</strong> We houden in de gaten of je website bereikbaar is.</li><li><strong>1 uur werk per maand.</strong> Voor een nieuwe tekst, een extra foto of iets dat niet goed staat. Wat je niet gebruikt, schuift niet door.</li></ul>
<h2 id="reactietijd">Hoe snel reageren we?</h2>
<div class="tabel"><table><thead><tr><th>Wat er is</th><th>Reactie</th></tr></thead><tbody>
<tr><td>Je website is niet bereikbaar</td><td>Binnen 4 werkuren</td></tr>
<tr><td>Bezoekers kunnen geen formulier versturen of niet bestellen</td><td>Binnen 4 werkuren</td></tr>
<tr><td>Een vraag of een aanpassing</td><td>Binnen 1 werkdag</td></tr>
</tbody></table></div>
<p>Werkuren zijn maandag tot en met vrijdag van 9.00 tot 17.00 uur, behalve op feestdagen. Meld je zaterdag een storing, dan hoor je op de eerste werkdag vóór 13.00 uur van ons.</p>
<p>Binnen die tijd zijn we ermee bezig. Hoe lang het oplossen duurt, hangt af van de oorzaak. Dat beloven we dus niet vooraf.</p>
<h2>Hoe werkt het?</h2>
<ol class="stappen"><li><strong>Je stuurt je webadres.</strong> Wij bekijken je website gratis.</li><li><strong>Je hoort of we hem kunnen overnemen.</strong> Moet er eerst iets worden hersteld, dan krijg je daar een prijs voor.</li><li><strong>Je geeft ons toegang.</strong> Met een eigen gebruiker, zodat je je wachtwoord niet hoeft te delen.</li><li><strong>Het contract gaat in.</strong> Je betaalt per maand vooruit.</li></ol>''',
 form=dict(kop='Laat je website gratis bekijken', uitleg='Je hoort of wij het onderhoud kunnen overnemen.', veld=('site', 'Website', 'Je website', 'jouwbedrijf.nl'),
           vraag='Wat gaat er nu niet goed?', vraagkop='Speelt nu', vb='Bijv. de bouwer reageert niet meer en er staan 14 updates open',
           dank='Dank je! Je hoort binnen 1 werkdag of wij je website kunnen onderhouden.'),
 na='''<h2 id="kosten">Wat kost WordPress onderhoud?</h2>
<p>Bij ons betaal je €99 per maand exclusief btw. Je hosting, je domeinnaam en betaalde plug-ins blijven op jouw naam staan en betaal je zelf. Is 1 uur niet genoeg, dan krijg je eerst een prijs voor het extra werk.</p>
<p>Een nieuwe website kan goedkoper zijn dan je oude laten onderhouden. Dit is het verschil:</p>
<div class="tabel"><table><thead><tr><th></th><th>Je website houden</th><th>Een website van ons</th></tr></thead><tbody>
<tr><td>Prijs</td><td>€99 per maand</td><td>€49 per maand</td></tr>
<tr><td>Hosting</td><td>Betaal je zelf</td><td>Inbegrepen</td></tr>
<tr><td>Updates en back-ups</td><td>Inbegrepen</td><td>Inbegrepen</td></tr>
<tr><td>Tekst en foto’s aanpassen</td><td>Doen wij, 1 uur per maand</td><td>Doe je zelf, wanneer je wilt</td></tr>
<tr><td>Reactie bij een storing</td><td>Binnen 4 werkuren</td><td>Binnen 1 werkdag</td></tr>
</tbody></table></div>
<p>Heb je een webshop, een ledengedeelte of veel pagina’s, dan is houden vaak verstandiger. Heb je een website van vijf pagina’s, bekijk dan eerst <a href="/website-vernieuwen/">wat vernieuwen inhoudt</a>.</p>
<h2>Waarom heeft WordPress onderhoud nodig?</h2>
<p>Een WordPress-website bestaat uit het systeem zelf, een thema en vaak tien of meer plug-ins. Elk onderdeel komt van een andere maker en krijgt eigen updates. Sla je die over, dan blijven bekende lekken openstaan. Voer je ze allemaal tegelijk uit, dan kan er iets omvallen. Daarom maken we eerst een back-up en kijken we na een update of alles nog werkt.</p>
<h2>Wat is een service level agreement?</h2>
<p>Een service level agreement (SLA) is een afspraak over hoe snel iemand reageert en wat er is inbegrepen. Bij ons is dat dit servicecontract. De reactietijden staan ook in <a href="/algemene-voorwaarden/#artikel-15">onze voorwaarden</a>, zodat je weet waar je op kunt rekenen.</p>
<h2>Voor wie is dit niet geschikt?</h2>
<p>Heb je ook ’s nachts of in het weekend iemand nodig, dan ben je beter af bij een bureau met een storingsdienst. En is je website zo verouderd dat elke update iets kapotmaakt, dan zeggen we dat en raden we een nieuwe aan.</p>''',
 faq=[('Kunnen jullie het onderhoud van een ander bureau overnemen?', 'Meestal wel. We hebben toegang nodig tot WordPress en je hosting. Heb je die gegevens niet, vraag ze dan op bij je huidige bureau. Lukt dat niet, dan helpen we je met wat je moet vragen.'),
      ('Moet mijn website verhuizen?', 'Nee. Hij blijft bij je eigen hosting staan.'),
      ('Onderhouden jullie ook websites die niet in WordPress zijn gemaakt?', 'Vaak wel. Stuur je webadres, dan kijken we of het kan.'),
      ('Kan ik ongebruikte tijd opsparen?', 'Nee. Het uur geldt per maand.'),
      ('Hoe zeg ik op?', 'Met een mail. Dat kan elke maand. Het contract stopt aan het einde van de maand die je hebt betaald.'),
      ('Geldt dit ook voor een webshop?', 'Ja, als we na de gratis controle zeggen dat we hem kunnen overnemen. Kunnen klanten niet bestellen, dan telt dat als storing.'),
      ('Ik heb al een website of tool van ToolMatch. Heb ik dit nodig?', 'Meestal niet. Hosting en onderhoud zitten daar al in. Wil je bij een storing binnen 4 werkuren een reactie en elke maand een uur werk, dan kan het servicecontract erbij.')],
 meer=[('/website-onderhoud/', 'Website onderhoud bij een site van ons'), ('/website-vernieuwen/', 'Website vernieuwen'), ('/website-check/', 'Gratis website check'), ('/website-laten-maken/', 'Website laten maken'), ('/assistent/wordpress/', 'Chatbot voor WordPress'), ('/google-bedrijfsprofiel/', 'Google Bedrijfsprofiel')])

EN = dict(
 lang='en', pad='/en/wordpress-maintenance-services/', alt='/wordpress-onderhoud/', auteur='Maarten Schouten', gemaakt='2026-12-29', datum='2026-12-29',
 title='WordPress maintenance services: $99 a month | ToolMatch',
 desc='WordPress maintenance services for $99 a month: updates, backups and 1 hour of work. If your site goes down, we respond within 4 working hours.',
 crumb='WordPress maintenance', h1='WordPress maintenance services with a clear response time',
 answer='Did someone else build your website, and is nobody looking after it? We’ll take over the maintenance. We handle updates and backups, and if your site goes down, we respond within 4 working hours.',
 knop='Have your website checked', knopkort='Check my website', knop2=('#cost', 'See what it costs'), pakket='Website (servicecontract)', prijs='99', per=True, stap='service',
 feit=[('$99', 'per month, excluding tax'), ('4 working hours', 'response time when it’s down'), ('Monthly', 'cancel any month')],
 inhoud='''<h2>What’s included in the maintenance plan?</h2>
<ul><li><strong>Updates.</strong> For WordPress, your theme and your plugins. Afterwards we check that everything still works.</li><li><strong>Backups.</strong> If something goes wrong, we restore an earlier version.</li><li><strong>Monitoring.</strong> We keep an eye on whether your website is up.</li><li><strong>1 hour of work a month.</strong> For new text, an extra photo or something that looks off. Unused time doesn’t carry over.</li></ul>
<h2 id="response">How fast do we respond?</h2>
<div class="tabel"><table><thead><tr><th>What’s going on</th><th>Response</th></tr></thead><tbody>
<tr><td>Your website is down</td><td>Within 4 working hours</td></tr>
<tr><td>Visitors can’t send a form or place an order</td><td>Within 4 working hours</td></tr>
<tr><td>A question or a change</td><td>Within 1 working day</td></tr>
</tbody></table></div>
<p>Working hours are Monday to Friday, 9 am to 5 pm Dutch time (CET), except on Dutch public holidays. In New York that’s 3 am to 11 am. If you report a problem on Saturday, you’ll hear from us on the next working day before 1 pm Dutch time.</p>
<p>Within that time we’re working on it. How long the fix takes depends on the cause, so we don’t promise that upfront.</p>
<h2>How does it work?</h2>
<ol class="stappen"><li><strong>You send your web address.</strong> We look at your website for free.</li><li><strong>You hear whether we can take it on.</strong> If something needs fixing first, you get a price for that.</li><li><strong>You give us access.</strong> With a separate user, so you don’t have to share your password.</li><li><strong>The plan starts.</strong> You pay monthly in advance.</li></ol>''',
 form=dict(kop='Have your website checked for free', uitleg='You’ll hear whether we can take over the maintenance.', veld=('site', 'Website', 'Your website', 'yourcompany.com'),
           vraag='What isn’t going well right now?', vraagkop='Current issue', vb='E.g. the developer stopped replying and there are 14 updates waiting',
           dank='Thank you! You’ll hear within 1 working day whether we can maintain your website.'),
 na='''<h2 id="cost">How much does WordPress maintenance cost?</h2>
<p>With us you pay $99 a month, excluding tax. Your hosting, domain name and paid plugins stay in your name and you pay for those yourself. If 1 hour isn’t enough, you get a price for the extra work first.</p>
<p>A new website can cost less than maintaining your old one. This is the difference:</p>
<div class="tabel"><table><thead><tr><th></th><th>Keep your website</th><th>A website from us</th></tr></thead><tbody>
<tr><td>Price</td><td>$99 a month</td><td>$49 a month</td></tr>
<tr><td>Hosting</td><td>You pay for it</td><td>Included</td></tr>
<tr><td>Updates and backups</td><td>Included</td><td>Included</td></tr>
<tr><td>Changing text and photos</td><td>We do it, 1 hour a month</td><td>You do it, whenever you like</td></tr>
<tr><td>Response when it’s down</td><td>Within 4 working hours</td><td>Within 1 working day</td></tr>
</tbody></table></div>
<p>If you have an online store, a members area or a lot of pages, keeping your site is often the better choice. If your website has five pages, look at <a href="/en/website-redesign/">what a redesign involves</a> first.</p>
<h2>Why does WordPress need maintenance?</h2>
<p>A WordPress website is made up of the system itself, a theme and often ten or more plugins. Each part comes from a different developer and gets its own updates. Skip them and known security holes stay open. Run them all at once and something may break. That’s why we make a backup first and check after an update that everything still works.</p>
<h2>What is a service level agreement?</h2>
<p>A service level agreement (SLA) says how fast someone responds and what’s included. With us, that’s this plan. The response times are also in <a href="/en/terms/#article-15">our terms</a>, so you know what you can count on.</p>
<h2>Who is this not for?</h2>
<p>If you need someone at night or on weekends, an agency with an emergency line is a better fit. And if your website is so outdated that every update breaks something, we’ll tell you and suggest a new one.</p>''',
 faq=[('Can you take over from another agency?', 'Usually, yes. We need access to WordPress and your hosting. If you don’t have those details, ask your current agency for them. If that doesn’t work out, we’ll help you with what to ask.'),
      ('Does my website have to move?', 'No. It stays with your own hosting company.'),
      ('Do you maintain websites that weren’t built in WordPress?', 'Often we can. Send your web address and we’ll check.'),
      ('Can I save up unused time?', 'No. The hour is per month.'),
      ('How do I cancel?', 'By email, any month. The plan stops at the end of the month you’ve paid for.'),
      ('Does this work for an online store too?', 'Yes, if we tell you after the free check that we can take it on. If customers can’t place an order, that counts as an outage.'),
      ('I already have a website or tool from ToolMatch. Do I need this?', 'Usually not. Hosting and maintenance are already included. If you want a response within 4 working hours when something is down, plus an hour of work every month, you can add this plan.')],
 meer=[('/en/website-maintenance/', 'Maintenance for a website from us'), ('/en/website-redesign/', 'Website redesign'), ('/en/website-grader/', 'Free website grader'), ('/en/website-for-small-business/', 'Small business website design'), ('/en/assistant/wordpress/', 'Chatbot for WordPress'), ('/en/google-business-profile-setup/', 'Google Business Profile setup')])
