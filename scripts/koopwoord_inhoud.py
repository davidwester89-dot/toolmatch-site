# -*- coding: utf-8 -*-
"""Inhoud koopwoord-pagina's (20-12-2026). Zoekwoorden uit zoekdata Ahrefs NL."""

MEER_NL = [('/website-laten-maken/', 'Website laten maken'), ('/website-onderhoud/', 'Website onderhoud'),
           ('/telefoonservice-voor-bedrijven/', 'Telefoonservice'), ('/offerte-maken-bouw/', 'Offerte maken bouw'),
           ('/start-2027/', 'Start 2027: 3 maanden gratis'), ('/prijzen/', 'Prijzen'),
           ('/ai-voor-installateurs/', 'Installateurs'), ('/ai-voor-aannemers/', 'Aannemers'),
           ('/telefoonassistent/', 'Telefoonassistent'), ('/assistent/', 'AI-assistent voor je website'),
           ('/website-maken/', 'Gratis voorbeeldwebsite'),
           ('/google-bedrijfsprofiel/', 'Google Bedrijfsprofiel aanmaken')]
MEER_EN = [('/en/website-for-small-business/', 'Website for your business'), ('/en/website-maintenance/', 'Website maintenance'),
           ('/en/answering-service-for-small-business/', 'Answering service'), ('/en/construction-quote/', 'Construction quotes'),
           ('/en/start-2027/', 'Start 2027: 3 months free'), ('/en/pricing/', 'Pricing'),
           ('/en/ai-for-hvac-and-plumbing/', 'HVAC and plumbing'), ('/en/ai-for-contractors/', 'Contractors'),
           ('/en/phone-assistant/', 'Phone assistant'), ('/en/website-builder/', 'Free example website'),
           ('/en/google-business-profile-setup/', 'Google Business Profile setup')]


def meer(lijst, eigen):
    return [m for m in lijst if m[0] != eigen]


PAGINAS = []

# ---------------------------------------------------------------- 1 website laten maken
PAGINAS.append(dict(
 # Sinds 26-12-2026 met de hand bijgehouden in de HTML (kostenvergelijking, één prijs): niet opnieuw genereren.
 lang='nl', pad='/website-laten-maken/', alt='/en/website-for-small-business/', auteur='Eva Dijkstra',
 title='Website laten maken vanaf €49 per maand | ToolMatch',
 desc='Website laten maken voor €49 per maand, met teksten, hosting en onderhoud. Vergelijk de kosten met een webdesigner. Maandelijks opzegbaar.',
 crumb='Website laten maken',
 h1='Website laten maken: vaste prijs per maand, alles geregeld',
 answer='Een website laten maken kost bij ToolMatch €49 per maand, zonder opstartkosten. Wij schrijven de teksten, zetten je eigen foto’s en projecten erin en regelen hosting en onderhoud. Binnen 5 werkdagen nadat we alles hebben, staat je site live, op je eigen domein. Kies je voor een jaar, dan krijg je 3 maanden gratis.',
 voordelen=[('euro', 'Geen opstartkosten', '€49 per maand, hosting en onderhoud inbegrepen.'),
            ('clock', 'Live in 5 werkdagen', 'Wij schrijven mee, jij levert foto’s aan.'),
            ('check', 'Maandelijks opzegbaar', 'Bij een jaar krijg je 3 maanden gratis.')],
 toplink='<a href="/website-maken/">Eerst zien hoe hij eruitziet? Maak gratis een voorbeeldwebsite →</a>',
 formkop='Vraag je website aan', formvraag='Wat voor bedrijf heb je en waar zit je?',
 formplaceholder='Bijv. installatiebedrijf in Hoorn, nu een oude WordPress-site', pakket='Website', formknop='Vraag mijn website aan',
 inhoud='''<h2>Wat kost een website laten maken?</h2>
<p>Bij een webbureau betaal je voor een zakelijke website vaak tussen de €1.000 en €5.000 eenmalig. Daar komen hosting, updates en kleine wijzigingen nog bij, meestal €10 tot €30 per maand of een uurtarief. Bij ons is dat één bedrag:</p>
<div class="tabel"><table><thead><tr><th>Pakket</th><th>Per maand</th><th>Wat je krijgt</th></tr></thead><tbody>
<tr><td>Website</td><td>€49</td><td>Complete site met je eigen teksten en foto’s, hosting en onderhoud</td></tr>
<tr><td>Website + AI</td><td>€79</td><td>Plus een assistent die vragen van bezoekers beantwoordt en een offertetool</td></tr>
<tr><td>Website + AI + telefoon</td><td>€149</td><td>Plus een telefoonassistent die opneemt als jij het niet kunt</td></tr>
</tbody></table></div>
<p>Alle prijzen zijn excl. btw. Betaal je per jaar €490, dan krijg je de eerste keer 3 maanden gratis. Je huidige hosting kun je opzeggen, dat scheelt vaak €10 tot €30 per maand.</p>
<div class="pcta"><a class="btn" href="#aanvragen">Vraag je website aan</a><a class="btn ghost" href="/start-2027/">Start 2027: 3 maanden gratis bij een jaar</a></div>
<h2>Wat zit erin?</h2>
<ul><li><strong>Teksten.</strong> Wij schrijven de teksten op basis van je huidige site en een paar vragen per mail. Jij leest mee en keurt goed.</li><li><strong>Je eigen foto’s en projecten.</strong> Geen stockfoto’s van vreemden, maar jouw werk, je bus, je team.</li><li><strong>Gevonden worden.</strong> Elke pagina krijgt een titel en omschrijving voor Google, met je vak en je werkgebied. We melden de site aan bij Google.</li><li><strong>Mobiel eerst.</strong> De meeste klanten zoeken op hun telefoon. Je site laadt snel en je telefoonnummer staat altijd binnen één tik.</li><li><strong>Contactformulier en offerteaanvraag.</strong> Aanvragen komen direct in je mail.</li><li><strong>Hosting, beveiliging en onderhoud.</strong> Updates, back-ups en een beveiligde verbinding regelen wij.</li></ul>
<h2>Zo gaat het</h2><ol class="stappen"><li><strong>Aanvraag.</strong> Je vult het formulier in. Binnen 1 werkdag hoor je van ons.</li><li><strong>Inhoud.</strong> Je stuurt je logo, foto’s en wat je doet. Heb je al een site, dan nemen we de bruikbare teksten mee.</li><li><strong>Live.</strong> Binnen 5 werkdagen nadat we alles hebben, staat je site op je eigen domein.</li><li><strong>Bijhouden.</strong> Wil je iets veranderen, een nieuwe foto of een openingstijd, dan stuur je een mail en wij passen het aan.</li></ol>
<h2>Website laten maken als installateur, aannemer of zzp’er</h2>
<p>Je klanten zoeken op je vak en hun woonplaats, zoals <em>cv installateur Zeist</em> of <em>aannemer Haarlem</em>. Een site die daarop gevonden wordt, laat duidelijk zien wat je doet, waar je werkt en hoe snel iemand je kan bereiken. Daarom maken we voor elk vak en werkgebied een eigen stuk tekst, met je projecten erbij. Kijk ook bij <a href="/ai-voor-installateurs/">installateurs</a>, <a href="/ai-voor-aannemers/">aannemers</a>, <a href="/ai-voor-hoveniers/">hoveniers</a> en <a href="/ai-voor-kappers-en-salons/">kappers</a>.</p>
<h2>Laten maken of zelf maken?</h2>
<p>Zelf een site bouwen met een websitebouwer kan, maar het kost vaak meer avonden dan je denkt, en teksten schrijven die klanten overtuigen is een vak apart. Wil je dat het gewoon goed staat, dan doen wij het. Met een <a href="/website-maken/">gratis voorbeeld</a> zie je vooraf hoe jouw site eruit komt te zien.</p>''',
 faq=[('Wat kost een website laten maken?', 'Bij ToolMatch €49 per maand excl. btw, zonder opstartkosten. Daarin zitten de teksten, het ontwerp, hosting en onderhoud. Tekst en foto’s pas je daarna zelf aan. Kies je voor een jaar, dan krijg je 3 maanden gratis: €490 voor de eerste 15 maanden.'),
      ('Hoe snel staat mijn website live?', 'Binnen 5 werkdagen nadat we je logo, foto’s en informatie hebben.'),
      ('Kan ik mijn eigen domeinnaam en mail houden?', 'Ja. We zetten de site op je eigen domein en je mail blijft werken zoals nu.'),
      ('Wie schrijft de teksten?', 'Wij. Je vertelt kort wat je doet en voor wie, of we gebruiken je huidige site. Jij leest mee en keurt alles goed voordat het live gaat.'),
      ('Is de website ook goed op mobiel?', 'Ja. Elke site is gemaakt voor mobiel, laadt snel en heeft je telefoonnummer en offerteknop altijd in beeld.'),
      ('Wordt mijn website gevonden in Google?', 'We zetten je vak en werkgebied in de titels en teksten en melden de site aan bij Google. Hoe hoog je komt, hangt ook af van je concurrenten, maar je begint met een goede basis.'),
      ('Zit ik ergens aan vast?', 'Nee, je kunt elke maand opzeggen. Kies je voor een jaarabonnement, dan krijg je 3 maanden gratis. Dat loopt de eerste keer 15 maanden, daarna steeds een jaar.')],
 endkop='Klaar met je oude website?', endtekst='Vraag je website aan. Binnen 1 werkdag hoor je hoe we het aanpakken.',
 endknoppen='<a class="btn" href="#aanvragen">Vraag je website aan</a><a class="btn ghost" href="/prijzen/">Bekijk alle prijzen</a>',
 meer=meer(MEER_NL, '/website-laten-maken/')))

# ---------------------------------------------------------------- 2 website onderhoud
PAGINAS.append(dict(
 lang='nl', pad='/website-onderhoud/', alt='/en/website-maintenance/', auteur='Joris Veenstra',
 title='Website onderhoud en hosting: €49 per maand | ToolMatch',
 desc='Website onderhoud uitbesteden: hosting, updates, back-ups en beveiliging voor €49 per maand. Tekst en foto’s pas je zelf aan.',
 crumb='Website onderhoud',
 h1='Website onderhoud uitbesteden: één vast bedrag per maand',
 answer='Website onderhoud kost bij ToolMatch €49 per maand, inclusief hosting. Wij doen de updates, back-ups en beveiliging. Een nieuwe foto of andere openingstijden zet je zelf op je site, ook ’s avonds en zonder technische kennis. Je betaalt geen uurtarief en krijgt geen losse rekeningen.',
 voordelen=[('euro', 'Vast bedrag', '€49 per maand, hosting inbegrepen.'),
            ('shield', 'Veilig en bijgewerkt', 'Updates, back-ups en een beveiligde verbinding.'),
            ('check', 'Zelf aanpassen', 'Tekst of foto veranderen? Je doet het zelf en het staat direct online.')],
 toplink='<a href="/start-2027/">Overstappen in 2027? Bij een jaar krijg je 3 maanden gratis →</a>',
 formkop='Vraag een voorstel aan', formvraag='Wat is het adres van je huidige website?',
 formplaceholder='Bijv. jouwbedrijf.nl, nu bij een webbureau of zelf in WordPress', pakket='Website (onderhoud)', formknop='Vraag een voorstel aan',
 inhoud='''<h2>Wat valt onder website onderhoud?</h2>
<ul><li><strong>Hosting.</strong> Je site staat op snelle servers in Europa, met een beveiligde verbinding (het slotje in de adresbalk).</li><li><strong>Updates en beveiliging.</strong> Geen verouderde plugins of thema’s die je site kwetsbaar maken.</li><li><strong>Back-ups.</strong> Gaat er iets mis, dan zetten we een eerdere versie terug.</li><li><strong>Je eigen aanpasscherm.</strong> Teksten, foto’s, prijzen en openingstijden verander je zelf.</li><li><strong>Controle.</strong> We houden in de gaten of je site bereikbaar is en of formulieren aankomen.</li></ul>
<h2>Wat kost website onderhoud?</h2>
<p>Bij veel webbureaus betaal je voor onderhoud een pakket van €25 tot €100 per maand, en daarnaast een uurtarief voor elke wijziging. Hosting komt er vaak los bij. Bij ons zit alles in één bedrag:</p>
<div class="tabel"><table><thead><tr><th></th><th>Gebruikelijk</th><th>ToolMatch</th></tr></thead><tbody>
<tr><td>Hosting</td><td>€10 tot €30 per maand</td><td>Inbegrepen</td></tr>
<tr><td>Updates en back-ups</td><td>Los onderhoudspakket</td><td>Inbegrepen</td></tr>
<tr><td>Tekst of foto aanpassen</td><td>Per uur</td><td>Doe je zelf, zonder kosten</td></tr>
<tr><td>Totaal</td><td>Wisselend per maand</td><td>€49 per maand</td></tr>
</tbody></table></div>
<p>Prijzen excl. btw. Betaal je per jaar €490, dan krijg je de eerste keer 3 maanden gratis.</p>
<div class="pcta"><a class="btn" href="#aanvragen">Vraag een voorstel aan</a><a class="btn ghost" href="/website-laten-maken/">Of laat een nieuwe site maken</a></div>
<h2>Je bestaande website overzetten</h2>
<p>Heb je nu een WordPress-site of een site bij een ander bureau? Dan maken we een nieuwe, snelle versie met je bestaande teksten en foto’s. Je domein en je mail houd je. Zodra de nieuwe site live staat, kun je je oude hosting en onderhoudscontract opzeggen. Dat scheelt vaak meteen €10 tot €30 per maand.</p>
<h2>WordPress onderhoud: waarom het misgaat</h2>
<p>Een WordPress-site draait op plugins van verschillende makers. Worden die niet bijgewerkt, dan wordt je site traag of onveilig, en soms breekt hij na een update. Dat is precies het werk dat je als ondernemer niet wilt doen. Daarom maken wij sites zonder die stapel plugins: minder onderhoud, sneller en veiliger.</p>
<h2>Meer dan onderhoud</h2>
<p>Wil je dat je site ook vragen van bezoekers beantwoordt of direct een prijsindicatie geeft? Voor €79 per maand komt er een <a href="/assistent/">AI-assistent</a> en een <a href="/offertes-automatiseren-met-ai/">offertetool</a> bij. Voor €149 per maand neemt ook een <a href="/telefoonassistent/">telefoonassistent</a> op als jij het niet kunt.</p>''',
 faq=[('Wat kost website onderhoud per maand?', 'Bij ToolMatch €49 per maand excl. btw, met hosting, updates, back-ups en beveiliging inbegrepen. Tekst en foto’s pas je zelf aan.'),
      ('Kan ik mijn huidige website houden?', 'We maken een nieuwe versie met je bestaande teksten en foto’s, omdat we alleen onderhoud doen op sites die we zelf beheren. Zo weten we zeker dat alles veilig en snel blijft.'),
      ('Houd ik mijn domein en mail?', 'Ja. Je domeinnaam en je mailadressen blijven van jou en blijven werken.'),
      ('Hoe snel worden wijzigingen gedaan?', 'Tekst en foto’s pas je zelf aan en die staan direct online. Voor iets groters, zoals een extra dienst of een nieuw blok, mail je ons. Dat is meestal binnen 1 werkdag klaar.'),
      ('Wat als ik wil stoppen?', 'Je kunt elke maand opzeggen. Betaal je per jaar, dan loopt je abonnement een jaar. Je domein blijft altijd van jou.'),
      ('Doen jullie ook WordPress onderhoud?', 'We zetten WordPress-sites over naar een eigen, snelle site met dezelfde inhoud. Losse WordPress-updates op een site die bij een ander staat doen we niet.')],
 endkop='Nooit meer omkijken naar je website', endtekst='Stuur je huidige adres mee. Binnen 1 werkdag krijg je een voorstel, met wat je bespaart op je oude hosting.',
 endknoppen='<a class="btn" href="#aanvragen">Vraag een voorstel aan</a><a class="btn ghost" href="/prijzen/">Bekijk alle prijzen</a>',
 meer=meer(MEER_NL, '/website-onderhoud/')))

# ---------------------------------------------------------------- 3 telefoonservice
PAGINAS.append(dict(
 lang='nl', pad='/telefoonservice-voor-bedrijven/', alt='/en/answering-service-for-small-business/', auteur='Maarten Schouten',
 title='Telefoonservice voor bedrijven: vaste prijs | ToolMatch',
 desc='Telefoonservice voor bedrijven: een AI-assistent neemt op met je bedrijfsnaam, noteert de vraag en mailt je direct. Vaste prijs, 300 belminuten.',
 crumb='Telefoonservice',
 h1='Telefoonservice voor bedrijven: altijd opgenomen, vaste prijs',
 answer='Een telefoonservice neemt op als jij het niet kunt. Bij ToolMatch doet een AI-telefoonassistent dat: hij neemt op met je bedrijfsnaam, beantwoordt vaste vragen, noteert naam, nummer en wat de beller wil, en mailt je direct een samenvatting. Het kost €99,95 per maand met 300 belminuten, zonder kosten per gesprek. Je houdt je eigen nummer.',
 voordelen=[('phone', 'Altijd opgenomen', 'Ook als je op een klus staat, ’s avonds en in het weekend.'),
            ('euro', 'Vaste prijs', '€99,95 per maand, 300 minuten inbegrepen.'),
            ('check', 'Verzint niets', 'Alleen antwoorden die op je eigen site staan.')],
 toplink='<a href="/telefoonassistent/">Hoor eerst hoe je eigen assistent klinkt →</a>',
 formkop='Vraag je telefoonservice aan', formvraag='Wat is het adres van je website?',
 formplaceholder='Bijv. jouwbedrijf.nl', pakket='Telefoonassistent', formknop='Vraag mijn telefoonservice aan',
 inhoud='''<h2>Gewone telefoonservice of AI-telefoonservice?</h2>
<p>Bij een gewone telefoonservice of antwoordservice neemt een medewerker van een callcenter op. Dat werkt, maar je betaalt meestal een vast bedrag per maand plus een bedrag per gesprek of per minuut. Hoe drukker het is, hoe hoger de rekening. Een AI-telefoonassistent heeft één vaste prijs en is nooit in gesprek.</p>
<div class="tabel"><table><thead><tr><th></th><th>Gewone telefoonservice</th><th>AI-telefoonservice</th></tr></thead><tbody>
<tr><td>Kosten</td><td>Abonnement plus per gesprek of minuut</td><td>€99,95 per maand, 300 minuten</td></tr>
<tr><td>Bereikbaar</td><td>Vaak alleen kantoortijden</td><td>24 uur per dag, 7 dagen per week</td></tr>
<tr><td>Kennis van je bedrijf</td><td>Een vast script</td><td>Kent je diensten, werkgebied en openingstijden van je site</td></tr>
<tr><td>Bericht aan jou</td><td>Mail of sms met een korte notitie</td><td>Mail met samenvatting, naam, nummer en hoe dringend</td></tr>
</tbody></table></div>
<p>Extra belminuten kosten €0,25 per minuut. Prijzen excl. btw.</p>
<div class="pcta"><a class="btn" href="#aanvragen">Vraag je telefoonservice aan</a><a class="btn ghost" href="/telefoonassistent/">Hoor een voorbeeld</a></div>
<h2>Wat doet de telefoonservice?</h2>
<ul><li>Neemt op met de naam van je bedrijf en zegt eerlijk dat het een digitale assistent is.</li><li>Beantwoordt vaste vragen: werkgebied, openingstijden, welke diensten je hebt.</li><li>Noteert terugbelverzoeken, storingen, offerteaanvragen en afspraakwensen, met naam, nummer en adres.</li><li>Mailt je direct na het gesprek een korte samenvatting, zodat jij terugbelt wanneer het jou uitkomt.</li></ul>
<h2>Voor installateurs en aannemers</h2>
<p>Lig je onder een ketel of sta je op een steiger, dan belt de klant gewoon de volgende. De assistent neemt daarom op, noteert de klus en het adres en mailt je alles meteen. Lees meer bij <a href="/ai-voor-installateurs/">installateurs</a> en <a href="/ai-voor-aannemers/">aannemers</a>.</p>
<h2>Zo zet je het aan</h2>
<ol class="stappen"><li><strong>Je website.</strong> Wij maken een assistent die je bedrijf kent, op basis van je site.</li><li><strong>Doorschakelen.</strong> In je telefoon zet je doorschakelen aan bij geen gehoor of in gesprek. Je houdt je eigen nummer.</li><li><strong>Live.</strong> Vanaf dan wordt er altijd opgenomen, en jij krijgt elk gesprek in je mail.</li></ol>
<h2>Voor wie?</h2>
<p>Voor elk bedrijf dat klanten mist omdat de telefoon niet wordt opgenomen: <a href="/ai-voor-installateurs/">installateurs</a>, <a href="/ai-voor-aannemers/">aannemers</a>, <a href="/ai-voor-kappers-en-salons/">kappers</a>, <a href="/ai-voor-horeca/">restaurants</a>, <a href="/ai-voor-makelaars/">makelaars</a>, <a href="/ai-voor-notarissen/">notarissen</a> en <a href="/ai-voor-advocaten/">advocaten</a>.</p>''',
 faq=[('Wat kost een telefoonservice voor bedrijven?', 'De AI-telefoonservice van ToolMatch kost €99,95 per maand excl. btw met 300 belminuten, of €999,50 per jaar. Extra minuten kosten €0,25 per minuut. Er zijn geen kosten per gesprek.'),
      ('Houd ik mijn eigen telefoonnummer?', 'Ja. Je zet doorschakelen aan bij geen gehoor of in gesprek. Klanten bellen gewoon je eigen nummer.'),
      ('Merkt de beller dat het een computer is?', 'De assistent zegt aan het begin eerlijk dat hij een digitale assistent is. Daarna voert hij een gewoon gesprek en noteert wat de beller wil.'),
      ('Kan de assistent afspraken maken?', 'Hij noteert afspraakwensen en terugbelverzoeken en mailt ze direct naar je. Jij bevestigt de afspraak zelf.'),
      ('Wat als de beller iets vraagt dat de assistent niet weet?', 'Dan verzint hij niets, maar noteert hij de vraag en zegt dat je terugbelt.'),
      ('Hoe snel staat het aan?', 'Binnen 5 werkdagen. Je hoort je eigen assistent eerst in een gratis demo.')],
 endkop='Nooit meer een gemiste klant', endtekst='Vraag je telefoonservice aan, of hoor eerst gratis hoe je eigen assistent klinkt.',
 endknoppen='<a class="btn" href="#aanvragen">Vraag je telefoonservice aan</a><a class="btn ghost" href="/telefoonassistent/">Hoor een voorbeeld</a>',
 meer=meer(MEER_NL, '/telefoonservice-voor-bedrijven/')))

# ---------------------------------------------------------------- 4 offerte maken bouw
PAGINAS.append(dict(
 lang='nl', pad='/offerte-maken-bouw/', alt='/en/construction-quote/', auteur='Joris Veenstra',
 title='Offerte maken in de bouw: voorbeeld | ToolMatch',
 desc='Zo maak je een offerte in de bouw of installatietechniek: wat erin moet, een voorbeeld met posten, stelposten en meerwerk, en hoe het sneller kan.',
 crumb='Offerte maken bouw',
 h1='Offerte maken in de bouw: voorbeeld, opbouw en tips',
 answer='Een goede offerte in de bouw of installatietechniek bevat je bedrijfsgegevens, een duidelijke omschrijving van het werk, de prijs per post voor arbeid en materiaal, stelposten waar nog iets onzeker is, de btw, een planning, de geldigheid en je voorwaarden. Hieronder staat een voorbeeld. Maak je er veel, dan kan een offertetool het eerste concept voor je maken met jouw prijzen.',
 voordelen=[('clock', 'Concept in minuten', 'Uit je notities of de mail van de klant.'),
            ('check', 'Jouw prijzen', 'De tool rekent alleen met je eigen prijslijst.'),
            ('euro', 'Vanaf €79 per maand', 'Samen met je website en AI-assistent.')],
 toplink='<a href="/offertes-automatiseren-met-ai/">Zo werkt een offertetool met AI →</a>',
 formkop='Vraag een gratis offertetool-demo aan', formvraag='Wat voor offertes maak je?',
 formplaceholder='Bijv. badkamerrenovaties, 5 per week, nu in Word', pakket='Website + AI (offertetool)', formknop='Vraag gratis demo aan',
 inhoud='''<h2>Wat moet er in een offerte voor de bouw?</h2>
<ul><li><strong>Gegevens.</strong> Je bedrijfsnaam, adres, KvK-nummer, btw-nummer en de gegevens van de klant en het werkadres.</li><li><strong>Omschrijving van het werk.</strong> Wat je doet, waar en met welk materiaal. Hoe concreter, hoe minder discussie achteraf.</li><li><strong>Prijs per post.</strong> Arbeid en materiaal apart, zodat de klant ziet waar het geld heen gaat.</li><li><strong>Stelposten.</strong> Voor onderdelen die nog niet vastliggen, zoals tegels die de klant zelf uitkiest.</li><li><strong>Btw.</strong> Meestal 21%. Voor sommige arbeid aan woningen die ouder zijn dan twee jaar geldt 9%, zoals isoleren en schilderen.</li><li><strong>Planning en geldigheid.</strong> Wanneer je kunt beginnen, hoe lang het duurt en tot wanneer de prijs geldt.</li><li><strong>Betaling en voorwaarden.</strong> Termijnen, meerwerk en je algemene voorwaarden.</li></ul>
<h2>Voorbeeld: offerte badkamerrenovatie</h2>
<div class="tabel"><table><thead><tr><th>Post</th><th>Omschrijving</th><th>Bedrag</th></tr></thead><tbody>
<tr><td>1</td><td>Slopen bestaande badkamer en afvoeren puin</td><td>€950</td></tr>
<tr><td>2</td><td>Leidingwerk water en afvoer aanpassen, arbeid en materiaal</td><td>€1.400</td></tr>
<tr><td>3</td><td>Tegelwerk wand en vloer, 32 m², arbeid</td><td>€2.240</td></tr>
<tr><td>4</td><td>Stelpost tegels, keuze klant, tot €45 per m²</td><td>€1.440</td></tr>
<tr><td>5</td><td>Sanitair plaatsen: inloopdouche, toilet, meubel</td><td>€1.150</td></tr>
<tr><td></td><td><strong>Totaal excl. btw</strong></td><td><strong>€7.180</strong></td></tr>
</tbody></table></div>
<p>Bedragen zijn een voorbeeld. Zet onder de tabel de btw, het totaal incl. btw, de betalingstermijnen (bijvoorbeeld 30% bij opdracht, 60% halverwege, 10% bij oplevering) en hoe lang de offerte geldig is.</p>
<h2>Meerwerk en minderwerk</h2>
<p>Spreek in je offerte af hoe je omgaat met werk dat er tijdens de klus bij komt. Zet erin tegen welk uurtarief en welke materiaalprijzen je meerwerk rekent, en dat je het vooraf meldt. Zo voorkom je discussie bij de eindafrekening.</p>
<h2>Offerte maken als installateur</h2>
<p>Bij een warmtepomp, cv-ketel, airco of thuisbatterij wil de klant vooral weten wat hij krijgt en wat het oplevert. Zet het merk en type erin, het vermogen, wat er bij de installatie zit en wat niet, en, als die er is, welke subsidie of regeling de klant kan aanvragen. Kijk ook bij <a href="/ai-voor-installateurs/">AI voor installateurs</a>.</p>
<h2>Sneller offertes maken</h2>
<p>Veel vakmensen maken offertes ’s avonds in Word of Excel. Dat kost per offerte al gauw drie kwartier. Een offertetool maakt het eerste concept uit je notities, een ingesproken bericht of de mail van de klant, met jouw prijslijst en je voorwaarden. Jij leest na en verstuurt. De AI mag geen prijzen verzinnen: ontbreekt er een prijs, dan staat er een vraag in het concept.</p>
<div class="pcta"><a class="btn" href="#aanvragen">Vraag een gratis demo aan</a><a class="btn ghost" href="/offertes-automatiseren-met-ai/">Lees hoe het werkt</a></div>
<p>De offertetool zit in het pakket Website + AI voor €79 per maand, samen met je website en een assistent die vragen van bezoekers beantwoordt. Alleen een offertetool op maat kan ook, vanaf €99 per maand. Prijzen excl. btw.</p>''',
 faq=[('Wat moet er in een offerte voor de bouw?', 'Je gegevens en die van de klant, een omschrijving van het werk, de prijs per post voor arbeid en materiaal, stelposten, btw, planning, geldigheid, betalingstermijnen en je voorwaarden.'),
      ('Wat is een stelpost?', 'Een bedrag voor een onderdeel dat nog niet vastligt, zoals tegels of sanitair dat de klant zelf kiest. Valt de keuze duurder of goedkoper uit, dan reken je het verschil achteraf.'),
      ('Welk btw-tarief zet ik op de offerte?', 'Meestal 21%. Voor bepaalde arbeid aan woningen die ouder zijn dan twee jaar, zoals isoleren en schilderen, geldt 9% op de arbeid. Twijfel je, vraag het je boekhouder.'),
      ('Hoe lang is een offerte geldig?', 'Dat bepaal je zelf. In de bouw is 30 dagen gebruikelijk, omdat materiaalprijzen kunnen veranderen.'),
      ('Kan een offertetool mijn eigen prijzen gebruiken?', 'Ja. De tool rekent alleen met jouw prijslijst, uurtarief en voorwaarden, en maakt de offerte in jouw huisstijl.'),
      ('Wat kost een offertetool?', 'In het pakket Website + AI €79 per maand, samen met je website. Een losse offertetool op maat kost vanaf €99 per maand. Geen kosten vooraf.')],
 endkop='Geen avonden meer aan offertes', endtekst='Stuur een oude offerte mee. Binnen 48 uur zie je de tool een nieuwe maken met jouw prijzen.',
 endknoppen='<a class="btn" href="#aanvragen">Vraag een gratis demo aan</a><a class="btn ghost" href="/prijzen/">Bekijk prijzen</a>',
 meer=meer(MEER_NL, '/offerte-maken-bouw/')))

# ================================================================ EN
PAGINAS.append(dict(
 # Sinds 26-12-2026 met de hand bijgehouden in de HTML (kostenvergelijking, één prijs): niet opnieuw genereren.
 lang='en', pad='/en/website-for-small-business/', alt='/website-laten-maken/', auteur='Eva Dijkstra',
 title='Small business website from $49/month | ToolMatch',
 desc='Get a business website built with no setup fee: $49 a month including copy, hosting and maintenance. Live in 5 working days.',
 crumb='Website for your business',
 h1='A website for your small business, one fixed monthly price',
 answer='Having a website built with ToolMatch costs $49 per month, with no setup fee. We write the copy, add your own photos and projects, and take care of hosting and maintenance. Your site goes live on your own domain within 5 working days once we have everything. Pay for a year and you get 3 months free.',
 voordelen=[('euro', 'No setup fee', '$49 a month, hosting and maintenance included.'),
            ('clock', 'Live in 5 working days', 'We write with you, you send the photos.'),
            ('check', 'Cancel any month', 'Pay for a year and get 3 months free.')],
 topknoppen='<a class="btn" href="/en/start-2027/">Start 2027: 3 months free with a yearly plan</a><a class="btn ghost" href="/en/website-builder/">Make a free example site</a>',
 inhoud='''<h2>What does a business website cost?</h2>
<p>A web agency often charges $1,000 to $5,000 up front for a business website, plus hosting, updates and small changes every month. With us it is one amount:</p>
<div class="tabel"><table><thead><tr><th>Plan</th><th>Per month</th><th>What you get</th></tr></thead><tbody>
<tr><td>Website</td><td>$49</td><td>Complete site with your own copy and photos, hosting and maintenance</td></tr>
<tr><td>Website + AI</td><td>$79</td><td>Plus an assistant that answers visitors’ questions and a quote tool</td></tr>
<tr><td>Website + AI + phone</td><td>$149</td><td>Plus a phone assistant that answers when you can’t</td></tr>
</tbody></table></div>
<p>Prices excl. sales tax/VAT. EU customers pay in euros. Pay $490 for a year and your first year comes with 3 extra months free.</p>
<h2>What is included</h2>
<ul><li><strong>Copy.</strong> We write it from your current site and a few questions by email. You review and approve.</li><li><strong>Your own photos and projects.</strong> Your work, your van, your team, not stock photos.</li><li><strong>Found on Google.</strong> Every page gets a title and description with your trade and service area, and we submit the site to Google.</li><li><strong>Mobile first.</strong> Fast on phones, with your number always one tap away.</li><li><strong>Contact and quote forms.</strong> Requests land straight in your inbox.</li><li><strong>Hosting, security and maintenance.</strong> Updates and backups are on us.</li></ul>
<h2>How it works</h2><ol class="stappen"><li><strong>Request.</strong> You sign up. You hear from us within 1 working day.</li><li><strong>Content.</strong> You send your logo, photos and what you do.</li><li><strong>Live.</strong> Within 5 working days your site is on your own domain.</li><li><strong>Updates.</strong> Want a change? Send an email and we make it.</li></ol>
<h2>For trades, contractors and freelancers</h2>
<p>Your customers search for your trade and their town, like <em>plumber in Denver</em> or <em>contractor near me</em>. A site that shows up makes it clear what you do, where you work and how fast someone can reach you. See also <a href="/en/ai-for-hvac-and-plumbing/">HVAC and plumbing</a> and <a href="/en/ai-for-contractors/">contractors</a>.</p>''',
 faq=[('What does a website cost?', '$49 per month excl. tax with no setup fee. Copy, design, hosting and maintenance are included. You edit text and photos yourself. Pay for a year and you get 3 months free: $490 for the first 15 months.'),
      ('How soon will my website be live?', 'Within 5 working days once we have your logo, photos and information.'),
      ('Can I keep my domain and email?', 'Yes. We put the site on your own domain and your email keeps working as it does now.'),
      ('Who writes the copy?', 'We do. You tell us briefly what you do, or we use your current site. You approve everything before it goes live.'),
      ('Am I locked in?', 'No, you can cancel any month. Pay for a year and you get 3 months free. The first period then runs for 15 months, and after that for a year at a time.')],
 endkop='Done with your old website?', endtekst='$49 a month, cancel any month. Pay for a year and get 3 months free.',
 endknoppen='<a class="btn" href="/en/start-2027/">Start 2027: 3 months free with a yearly plan</a><a class="btn ghost" href="/en/pricing/">See all prices</a>',
 meer=meer(MEER_EN, '/en/website-for-small-business/')))

PAGINAS.append(dict(
 lang='en', pad='/en/website-maintenance/', alt='/website-onderhoud/', auteur='Joris Veenstra',
 title='Website maintenance and hosting: $49/month | ToolMatch',
 desc='Website maintenance for small businesses: hosting, updates, backups and security for one fixed price of $49 a month.',
 crumb='Website maintenance',
 h1='Website maintenance for small businesses: one fixed monthly price',
 answer='Website maintenance with ToolMatch costs $49 per month, hosting included. We handle updates, backups and security. A new photo or new opening hours? You change them yourself, any time, with no technical skills. No hourly rate, no surprise invoices.',
 voordelen=[('euro', 'Fixed price', '$49 a month, hosting included.'),
            ('shield', 'Safe and up to date', 'Updates, backups and a secure connection.'),
            ('check', 'Edit it yourself', 'Change text or a photo and it is live right away.')],
 topknoppen='<a class="btn" href="/en/start-2027/">Switch in 2027</a><a class="btn ghost" href="/en/pricing/">See pricing</a>',
 inhoud='''<h2>What does website maintenance include?</h2>
<ul><li><strong>Hosting</strong> on fast servers in Europe with a secure connection.</li><li><strong>Updates and security</strong>, so nothing on your site goes out of date.</li><li><strong>Backups</strong>, so we can roll back if something goes wrong.</li><li><strong>Your own editor</strong>, so you change text, photos, prices and opening hours yourself.</li><li><strong>Monitoring</strong> that your site is up and your forms arrive.</li></ul>
<h2>What does website maintenance cost?</h2>
<p>Agencies often charge a maintenance plan of $25 to $100 a month, plus an hourly rate for every change and hosting on top. With us it is all in one price: $49 a month, or $490 a year. Prices excl. sales tax/VAT; EU customers pay in euros.</p>
<h2>Moving your existing website</h2>
<p>Running WordPress or a site with another agency? We build a new, fast version with your existing copy and photos. You keep your domain and email, and once the new site is live you can cancel your old hosting.</p>
<h2>More than maintenance</h2>
<p>For $79 a month your site also gets an <a href="/en/assistant/">AI assistant</a> and a quote tool. For $149 a month a <a href="/en/phone-assistant/">phone assistant</a> answers when you can’t.</p>''',
 faq=[('What does website maintenance cost per month?', '$49 per month excl. tax, including hosting, updates, backups and security. You edit text and photos yourself.'),
      ('Can I keep my current website?', 'We build a new version with your existing copy and photos, because we only maintain sites we host ourselves.'),
      ('Do I keep my domain and email?', 'Yes. Your domain name and email addresses stay yours and keep working.'),
      ('How fast are changes made?', 'You edit text and photos yourself, and they are live right away. For something bigger, such as an extra service or a new section, email us. That is usually done within 1 working day.')],
 endkop='Never worry about your website again', endtekst='$49 a month, cancel any month. Pay for a year and get 3 months free.',
 endknoppen='<a class="btn" href="/en/start-2027/">Start 2027: 3 months free with a yearly plan</a><a class="btn ghost" href="/en/pricing/">See all prices</a>',
 meer=meer(MEER_EN, '/en/website-maintenance/')))

PAGINAS.append(dict(
 lang='en', pad='/en/answering-service-for-small-business/', alt='/telefoonservice-voor-bedrijven/', auteur='Maarten Schouten',
 title='Answering service for small business | ToolMatch',
 desc='An AI answering service for small businesses: answers with your business name, takes the message and emails you right away. Fixed price, 300 minutes.',
 crumb='Answering service',
 h1='An answering service for small businesses, always picked up',
 answer='An answering service picks up when you can’t. At ToolMatch an AI phone assistant does it: it answers with your business name, handles common questions, takes the caller’s name, number and request, and emails you a summary right away. It costs $99.95 per month with 300 call minutes and no per-call fees. You keep your own number.',
 voordelen=[('phone', 'Always answered', 'On a job, in the evening and on weekends.'),
            ('euro', 'Fixed price', '$99.95 a month, 300 minutes included.'),
            ('check', 'Makes nothing up', 'Only answers that are on your own site.')],
 topknoppen='<a class="btn" href="/en/phone-assistant/">Hear your own assistant</a><a class="btn ghost" href="/en/pricing/">See pricing</a>',
 inhoud='''<h2>Traditional answering service or AI?</h2>
<div class="tabel"><table><thead><tr><th></th><th>Traditional answering service</th><th>AI answering service</th></tr></thead><tbody>
<tr><td>Cost</td><td>Subscription plus per call or minute</td><td>$99.95 a month, 300 minutes</td></tr>
<tr><td>Hours</td><td>Often office hours only</td><td>24/7</td></tr>
<tr><td>Knows your business</td><td>A fixed script</td><td>Your services, area and hours from your site</td></tr>
<tr><td>Message to you</td><td>Short note by email or text</td><td>Email summary with name, number and urgency</td></tr>
</tbody></table></div>
<p>Extra minutes are $0.25 per minute. Prices excl. sales tax/VAT; EU customers pay in euros.</p>
<h2>What it does</h2>
<ul><li>Answers with your business name and says honestly that it is a digital assistant.</li><li>Answers common questions about your area, hours and services.</li><li>Takes callback requests, breakdowns, quote requests and appointment wishes.</li><li>Emails you a short summary after every call.</li></ul>
<h2>How to switch it on</h2>
<ol class="stappen"><li><strong>Your website.</strong> We build an assistant that knows your business.</li><li><strong>Call forwarding.</strong> Forward calls on no answer or busy. You keep your number.</li><li><strong>Live.</strong> Every call gets answered and lands in your inbox.</li></ol>''',
 faq=[('What does an answering service cost?', '$99.95 per month excl. tax with 300 call minutes, or $999.50 per year. Extra minutes are $0.25 each. No per-call fees.'),
      ('Do I keep my own number?', 'Yes. You forward calls on no answer or busy. Customers keep calling your own number.'),
      ('Will callers know it is a computer?', 'The assistant says at the start that it is a digital assistant, then has a normal conversation and takes the message.'),
      ('What if a caller asks something it does not know?', 'It makes nothing up. It notes the question and says you will call back.')],
 endkop='Never miss a customer again', endtekst='Hear for free how your own assistant sounds.',
 endknoppen='<a class="btn" href="/en/phone-assistant/">Hear your own assistant</a><a class="btn ghost" href="/en/pricing/">See all prices</a>',
 meer=meer(MEER_EN, '/en/answering-service-for-small-business/')))

PAGINAS.append(dict(
 lang='en', pad='/en/construction-quote/', alt='/offerte-maken-bouw/', auteur='Joris Veenstra',
 title='How to write a construction quote: example | ToolMatch',
 desc='How to write a construction or installation quote: what to include, an example with line items, allowances and variations, and how to do it faster.',
 crumb='Construction quotes',
 h1='How to write a construction quote: example and structure',
 answer='A good construction or installation quote includes your business details, a clear description of the work, a price per line item for labour and materials, allowances where things are still open, tax, a schedule, how long the quote is valid and your terms. There is an example below. If you write a lot of them, a quote tool can draft them for you with your own prices.',
 voordelen=[('clock', 'Draft in minutes', 'From your notes or the customer’s email.'),
            ('check', 'Your prices', 'The tool only uses your own price list.'),
            ('euro', 'From $79 a month', 'Together with your website and AI assistant.')],
 topknoppen='<a class="btn" href="/en/#request">Request a free demo</a><a class="btn ghost" href="/en/automate-quotes-with-ai/">How the quote tool works</a>',
 inhoud='''<h2>What to include in a construction quote</h2>
<ul><li><strong>Details.</strong> Your business name, address and registration numbers, and the customer and site address.</li><li><strong>Scope of work.</strong> What you will do, where and with which materials.</li><li><strong>Price per line item.</strong> Labour and materials separately.</li><li><strong>Allowances.</strong> For items not yet chosen, like tiles the customer picks.</li><li><strong>Tax.</strong> Show the total excluding and including tax.</li><li><strong>Schedule and validity.</strong> When you can start, how long it takes and how long the price stands.</li><li><strong>Payment and terms.</strong> Instalments, variations and your terms and conditions.</li></ul>
<h2>Example: bathroom renovation quote</h2>
<div class="tabel"><table><thead><tr><th>Item</th><th>Description</th><th>Amount</th></tr></thead><tbody>
<tr><td>1</td><td>Strip out existing bathroom and remove waste</td><td>$950</td></tr>
<tr><td>2</td><td>Adjust water and waste pipework, labour and materials</td><td>$1,400</td></tr>
<tr><td>3</td><td>Wall and floor tiling, 32 m², labour</td><td>$2,240</td></tr>
<tr><td>4</td><td>Allowance for tiles, customer’s choice, up to $45 per m²</td><td>$1,440</td></tr>
<tr><td>5</td><td>Fit sanitaryware: walk-in shower, toilet, vanity</td><td>$1,150</td></tr>
<tr><td></td><td><strong>Total excl. tax</strong></td><td><strong>$7,180</strong></td></tr>
</tbody></table></div>
<h2>Variations</h2>
<p>Agree in your quote how you handle extra work: at what hourly rate and material prices, and that you will flag it before you do it.</p>
<h2>Writing quotes faster</h2>
<p>A quote tool drafts the quote from your notes, a voice message or the customer’s email, using your price list and terms. You check and send. The AI may not invent prices: if one is missing, the draft asks for it. It is part of Website + AI for $79 a month; a custom quote tool alone starts at $99 a month.</p>''',
 faq=[('What should a construction quote include?', 'Your details and the customer’s, scope of work, price per line item for labour and materials, allowances, tax, schedule, validity, payment terms and your conditions.'),
      ('What is an allowance?', 'An amount for something not yet chosen, like tiles or fittings. If the final choice costs more or less, the difference is settled afterwards.'),
      ('How long should a quote be valid?', 'You decide. Thirty days is common in construction because material prices change.'),
      ('Can a quote tool use my own prices?', 'Yes. It only calculates with your price list, hourly rate and terms, in your own house style.')],
 endkop='No more evenings spent on quotes', endtekst='Send us an old quote. Within 48 hours you see the tool write a new one with your prices.',
 endknoppen='<a class="btn" href="/en/#request">Request a free demo</a><a class="btn ghost" href="/en/pricing/">See pricing</a>',
 meer=meer(MEER_EN, '/en/construction-quote/')))

# ================================================================ extra's na zoekronde 2 (20-12)
MEER_NL += [('/website-laten-maken-zzp/', 'Website voor zzp'), ('/website-vernieuwen/', 'Website vernieuwen'),
            ('/antwoordservice/', 'Antwoordservice'), ('/offerte-voorbeeld/', 'Offerte voorbeeld'),
            ('/telefoon-doorschakelen/', 'Telefoon doorschakelen')]
MEER_EN += [('/en/website-for-freelancers/', 'Website for freelancers'), ('/en/website-redesign/', 'Website redesign'),
            ('/en/virtual-receptionist/', 'Virtual receptionist'), ('/en/quote-template/', 'Quote template'),
            ('/en/call-forwarding/', 'Call forwarding')]
for _p in PAGINAS:
    _p['meer'] = meer(MEER_NL if _p['lang'] == 'nl' else MEER_EN, _p['pad'])

PAGINAS.append(dict(
 lang='nl', pad='/website-laten-maken-zzp/', alt='/en/website-for-freelancers/', auteur='Eva Dijkstra',
 title='Website laten maken zzp: €49 per maand | ToolMatch',
 desc='Website laten maken als zzp’er: wij schrijven de teksten en regelen hosting en onderhoud voor €49 per maand. Geen opstartkosten.',
 crumb='Website voor zzp',
 h1='Website laten maken als zzp’er',
 answer='Als zzp’er wil je een website die klopt, zonder er zelf avonden in te steken en zonder een rekening van duizenden euro’s vooraf. Bij ToolMatch kost een complete website €49 per maand: wij schrijven de teksten, zetten je eigen foto’s en werk erin en regelen hosting en onderhoud. Je kunt elke maand opzeggen.',
 voordelen=[('euro', '€49 per maand', 'Geen opstartkosten, hosting inbegrepen.'),
            ('clock', 'Live in 5 werkdagen', 'Wij schrijven, jij keurt goed.'),
            ('check', 'Maandelijks opzegbaar', 'Bij een jaar krijg je 3 maanden gratis.')],
 toplink='<a href="/website-maken/">Liever eerst zelf kijken? Maak gratis een voorbeeldwebsite →</a>',
 formkop='Vraag je website aan', formvraag='Wat doe je en waar werk je?',
 formplaceholder='Bijv. zelfstandig schilder in Purmerend, nog geen website', pakket='Website (zzp)', formknop='Vraag mijn website aan',
 inhoud='''<h2>Wat kost een website voor een zzp’er?</h2>
<p>Een webbureau rekent voor een kleine zakelijke site vaak €750 tot €2.500 eenmalig, plus hosting en onderhoud per maand. Een websitebouwer is goedkoper, maar dan doe je alles zelf, ook de teksten. Wij zitten daartussen: €49 per maand voor een complete site die wij voor je maken en bijhouden, of €490 per jaar. Prijzen excl. btw.</p>
<div class="tabel"><table><thead><tr><th></th><th>Zelf bouwen</th><th>Webbureau</th><th>ToolMatch</th></tr></thead><tbody>
<tr><td>Opstartkosten</td><td>Geen</td><td>€750 tot €2.500</td><td>Geen</td></tr>
<tr><td>Per maand</td><td>€10 tot €30</td><td>Hosting en onderhoud los</td><td>€49, alles inbegrepen</td></tr>
<tr><td>Teksten</td><td>Zelf schrijven</td><td>Vaak meerprijs</td><td>Wij schrijven ze</td></tr>
<tr><td>Wijzigingen</td><td>Zelf doen</td><td>Per uur</td><td>Per mail, inbegrepen</td></tr>
</tbody></table></div>
<div class="pcta"><a class="btn" href="#aanvragen">Vraag je website aan</a><a class="btn ghost" href="/start-2027/">Start 2027: 3 maanden gratis bij een jaar</a></div>
<h2>Wat heeft een zzp-website nodig?</h2>
<ul><li><strong>Wat je doet en voor wie.</strong> In de eerste zin, zodat een bezoeker meteen weet of hij goed zit.</li><li><strong>Je werkgebied.</strong> Klanten zoeken op je vak en hun plaats. Noem de plaatsen waar je werkt.</li><li><strong>Voorbeelden van je werk.</strong> Foto’s van klussen of projecten overtuigen meer dan elke tekst.</li><li><strong>Ervaringen van klanten.</strong> Een paar echte reacties met naam.</li><li><strong>Een duidelijke knop.</strong> Bellen, appen of een offerte aanvragen, bovenaan en op elke pagina.</li></ul>
<h2>Voor welke zzp’ers?</h2>
<p>Voor vakmensen zoals schilders, stukadoors, timmerlieden, <a href="/ai-voor-installateurs/">installateurs</a> en <a href="/ai-voor-hoveniers/">hoveniers</a>, maar ook voor coaches, therapeuten, <a href="/ai-voor-kappers-en-salons/">kappers, schoonheidsspecialisten</a> en zakelijke dienstverleners.</p>
<h2>En als je groeit?</h2>
<p>Voor €79 per maand beantwoordt een <a href="/assistent/">AI-assistent</a> vragen van bezoekers en geeft een offertetool direct een prijsindicatie. Voor €149 per maand neemt een <a href="/telefoonservice-voor-bedrijven/">telefoonservice</a> op als jij aan het werk bent.</p>''',
 faq=[('Wat kost een website laten maken als zzp’er?', 'Bij ToolMatch €49 per maand excl. btw, met teksten, hosting en onderhoud. Geen opstartkosten. Kies je voor een jaar, dan krijg je 3 maanden gratis: €490 voor de eerste 15 maanden.'),
      ('Heb ik als zzp’er wel een website nodig?', 'Klanten zoeken je eerst op in Google, voordat ze bellen. Zonder site, of met een verouderde site, kiezen ze sneller voor iemand anders.'),
      ('Kan ik mijn eigen domeinnaam gebruiken?', 'Ja. Heb je er nog geen, dan helpen we je er een te kiezen en vast te leggen.'),
      ('Moet ik zelf teksten schrijven?', 'Nee. Wij schrijven ze op basis van je huidige site en een paar vragen per mail. Jij leest mee en keurt goed.'),
      ('Zit ik ergens aan vast?', 'Nee, je kunt elke maand opzeggen. Betaal je per jaar, dan loopt je abonnement een jaar.')],
 endkop='Een website die klopt, zonder gedoe', endtekst='Vraag je website aan. Binnen 1 werkdag hoor je van ons.',
 endknoppen='<a class="btn" href="#aanvragen">Vraag je website aan</a><a class="btn ghost" href="/website-laten-maken/">Meer over websites</a>',
 meer=meer(MEER_NL, '/website-laten-maken-zzp/')))

PAGINAS.append(dict(
 lang='nl', pad='/website-vernieuwen/', alt='/en/website-redesign/', auteur='Joris Veenstra',
 title='Website vernieuwen voor €49 per maand | ToolMatch',
 desc='Je website vernieuwen voor €49 per maand: nieuwe teksten, snel op mobiel, je domein en mail blijven. Wij nemen je bestaande inhoud mee.',
 crumb='Website vernieuwen',
 h1='Website vernieuwen: snel, mobiel en zonder grote rekening',
 answer='Is je website traag, oud op mobiel of al jaren niet bijgewerkt, dan is vernieuwen vaak goedkoper dan blijven repareren. Bij ToolMatch vernieuwen we je site voor €49 per maand, zonder opstartkosten. We nemen je bestaande teksten en foto’s mee, schrijven bij waar nodig, en je houdt je domein en mail. Je kunt elke maand opzeggen.',
 voordelen=[('check', 'Inhoud gaat mee', 'Je teksten en foto’s, opgefrist.'),
            ('clock', 'Live in 5 werkdagen', 'Op je eigen domein, mail blijft werken.'),
            ('euro', 'Geen opstartkosten', '€49 per maand, hosting en onderhoud erin.')],
 toplink='<a href="/website-maken/">Plak je adres en zie gratis hoe je nieuwe site eruit kan zien →</a>',
 formkop='Vernieuw mijn website', formvraag='Wat is het adres van je huidige website?',
 formplaceholder='Bijv. jouwbedrijf.nl', pakket='Website (vernieuwen)', formknop='Vraag een voorstel aan',
 inhoud='''<h2>Wanneer is het tijd om je website te vernieuwen?</h2>
<ul><li>Hij is lastig te lezen op een telefoon, terwijl de meeste bezoekers daar zitten.</li><li>Hij laadt traag, zodat mensen al weg zijn voordat ze iets zien.</li><li>Je diensten, prijzen of foto’s kloppen niet meer.</li><li>Je weet niet meer wie hem beheert, of elke wijziging kost een rekening.</li><li>Je wordt niet gevonden op je vak en je plaats.</li></ul>
<h2>Wat kost website vernieuwen?</h2>
<p>Bij een bureau is vernieuwen vaak bijna net zo duur als een nieuwe site: €1.000 tot €5.000 eenmalig. Bij ons betaal je €49 per maand, met hosting en onderhoud inbegrepen. Zeg je je oude hosting op, dan bespaar je vaak €10 tot €30 per maand. Prijzen excl. btw.</p>
<div class="pcta"><a class="btn" href="#aanvragen">Vraag een voorstel aan</a><a class="btn ghost" href="/start-2027/">Start 2027: 3 maanden gratis bij een jaar</a></div>
<h2>Zo vernieuwen we je site</h2>
<ol class="stappen"><li><strong>We lezen je huidige site.</strong> Teksten, diensten, foto’s en projecten die bruikbaar zijn, gaan mee.</li><li><strong>We schrijven bij.</strong> Duidelijk wat je doet, voor wie en waar, met je vak en werkgebied voor Google.</li><li><strong>Jij keurt goed.</strong> Pas als jij tevreden bent, gaat de nieuwe site live.</li><li><strong>Overzetten.</strong> We zetten de site op je eigen domein. Oude adressen sturen we door, zodat je vindbaarheid niet verloren gaat.</li></ol>
<h2>Je vindbaarheid behouden</h2>
<p>Bij een nieuwe site veranderen soms de adressen van pagina’s. Zonder doorverwijzing verlies je dan bezoekers uit Google. Daarom sturen we elke oude pagina door naar de nieuwe en melden we de nieuwe site aan bij Google.</p>''',
 faq=[('Wat kost het om mijn website te vernieuwen?', '€49 per maand excl. btw, zonder opstartkosten. Kies je voor een jaar, dan krijg je 3 maanden gratis: €490 voor de eerste 15 maanden.'),
      ('Raak ik mijn plek in Google kwijt?', 'Niet als oude pagina’s worden doorgestuurd naar de nieuwe. Dat regelen wij.'),
      ('Blijft mijn mail werken?', 'Ja. We veranderen alleen waar je website staat. Je mail en domein blijven zoals ze zijn.'),
      ('Kan ik mijn oude teksten houden?', 'Ja. Wat goed is, gaat mee. Wat beter kan, herschrijven we. Jij keurt alles goed.'),
      ('Mijn site is in WordPress, kan dat ook?', 'Ja. We zetten de inhoud over naar een nieuwe, snelle site zonder plugins die je moet bijhouden.')],
 endkop='Tijd voor een site die weer klopt', endtekst='Stuur je huidige adres mee. Binnen 1 werkdag krijg je een voorstel.',
 endknoppen='<a class="btn" href="#aanvragen">Vraag een voorstel aan</a><a class="btn ghost" href="/website-onderhoud/">Over onderhoud</a>',
 meer=meer(MEER_NL, '/website-vernieuwen/')))

PAGINAS.append(dict(
 lang='nl', pad='/antwoordservice/', alt='/en/virtual-receptionist/', auteur='Maarten Schouten',
 title='Antwoordservice 24/7 met vaste prijs | ToolMatch',
 desc='Antwoordservice voor je bedrijf, 24 uur per dag: neemt op met je bedrijfsnaam, noteert het bericht en mailt je direct. €99,95 per maand.',
 crumb='Antwoordservice',
 h1='Antwoordservice die dag en nacht opneemt',
 answer='Een antwoordservice neemt je telefoon op en geeft het bericht aan je door. De AI-antwoordservice van ToolMatch doet dat 24 uur per dag, ook in het weekend: hij neemt op met je bedrijfsnaam, beantwoordt vaste vragen, noteert wie belt en waarom, en mailt je direct. Vaste prijs: €99,95 per maand met 300 belminuten. Je houdt je eigen nummer.',
 voordelen=[('phone', '24/7 bereikbaar', 'Ook ’s nachts, in het weekend en op feestdagen.'),
            ('euro', 'Geen kosten per gesprek', '€99,95 per maand, 300 minuten.'),
            ('check', 'Direct in je mail', 'Naam, nummer, vraag en hoe dringend.')],
 toplink='<a href="/telefoonassistent/">Hoor gratis hoe je eigen antwoordservice klinkt →</a>',
 formkop='Vraag je antwoordservice aan', formvraag='Wat is het adres van je website?',
 formplaceholder='Bijv. jouwbedrijf.nl', pakket='Telefoonassistent (antwoordservice)', formknop='Vraag mijn antwoordservice aan',
 inhoud='''<h2>Wat doet een antwoordservice?</h2>
<p>Een antwoordservice vangt gesprekken op die jij niet kunt aannemen. In plaats van een voicemail die niemand inspreekt, krijgt de beller een vriendelijk antwoord en jij een duidelijk bericht. Onze antwoordservice:</p>
<ul><li>neemt op met de naam van je bedrijf en zegt eerlijk dat hij een digitale assistent is;</li><li>beantwoordt vragen over je diensten, werkgebied en openingstijden;</li><li>noteert terugbelverzoeken, storingen en offerteaanvragen, met naam, nummer en adres;</li><li>mailt je na elk gesprek een samenvatting.</li></ul>
<h2>Antwoordservice voor bouwbedrijven en installateurs</h2>
<p>Op de steiger of onder een ketel kun je niet opnemen, en een klant met een lekkage belt dan de volgende. De assistent neemt op, noteert de klus en het adres en mailt je alles meteen. Lees meer bij <a href="/ai-voor-installateurs/">installateurs</a> en <a href="/ai-voor-aannemers/">aannemers</a>.</p>
<div class="pcta"><a class="btn" href="#aanvragen">Vraag je antwoordservice aan</a><a class="btn ghost" href="/telefoonassistent/">Hoor een voorbeeld</a></div>
<h2>Wat kost een antwoordservice?</h2>
<p>Bij een traditionele antwoordservice betaal je meestal een abonnement plus een bedrag per gesprek, en buiten kantoortijden vaak extra. Onze antwoordservice kost €99,95 per maand of €999,50 per jaar, met 300 belminuten. Dat zijn ongeveer 150 gesprekken van twee minuten. Extra minuten kosten €0,25. Prijzen excl. btw.</p>
<h2>Zo zet je hem aan</h2>
<p>Je krijgt een eigen nummer van ons. In je telefoon zet je <a href="/telefoon-doorschakelen/">doorschakelen</a> aan bij geen gehoor, in gesprek of onbereikbaar. Klanten bellen gewoon je eigen nummer.</p>''',
 faq=[('Wat kost een antwoordservice?', '€99,95 per maand excl. btw met 300 belminuten, of €999,50 per jaar. Extra minuten €0,25. Geen kosten per gesprek en geen toeslag buiten kantoortijden.'),
      ('Is de antwoordservice echt 24/7 bereikbaar?', 'Ja. De assistent neemt dag en nacht op, ook in het weekend en op feestdagen.'),
      ('Houd ik mijn eigen nummer?', 'Ja. Je schakelt door bij geen gehoor of in gesprek, klanten bellen je eigen nummer.'),
      ('Wat is het verschil met een voicemail?', 'Een voicemail wordt vaak niet ingesproken. De antwoordservice voert een gesprek, stelt de juiste vragen en mailt je meteen wat de beller wil.'),
      ('Kan hij afspraken inplannen?', 'Hij noteert de afspraakwens en mailt die direct naar je. Jij bevestigt zelf.')],
 endkop='Elke beller een antwoord', endtekst='Hoor eerst gratis hoe je eigen antwoordservice klinkt.',
 endknoppen='<a class="btn" href="#aanvragen">Vraag je antwoordservice aan</a><a class="btn ghost" href="/telefoonservice-voor-bedrijven/">Telefoonservice vergelijken</a>',
 meer=meer(MEER_NL, '/antwoordservice/')))

PAGINAS.append(dict(
 lang='nl', pad='/offerte-voorbeeld/', alt='/en/quote-template/', auteur='Joris Veenstra',
 title='Offerte maken: voorbeeld en opbouw per vak | ToolMatch',
 datum='2026-12-22',
 desc='Offerte maken? Drie ingevulde voorbeelden voor schilder, installateur en schoonmaak, met uren, materiaal en btw. Gratis kopiëren, zonder e-mailadres.',
 crumb='Offerte voorbeeld',
 h1='Offerte maken: voorbeelden per vak',
 answer='Een goede offerte heeft een vaste opbouw: je gegevens en die van de klant, een korte inleiding, een omschrijving van het werk, de prijs per post, btw en totaal, planning, geldigheid en je voorwaarden. Hieronder staan drie ingevulde voorbeelden, voor een schilder, een installateur en een schoonmaakbedrijf. Je kunt ze kopiëren of printen.',
 voordelen=[('check', 'Drie voorbeelden', 'Met uren, materiaal en btw.'),
            ('clock', 'Sneller met een tool', 'Concept uit je notities in een paar minuten.'),
            ('euro', 'Jouw prijzen', 'De tool rekent alleen met je eigen prijslijst.')],
 toplink='<a href="/offerte-maken-bouw/">Offerte voor de bouw? Bekijk het bouwvoorbeeld →</a>',
 formkop='Laat je offertes maken door een tool', formvraag='Wat voor offertes maak je?',
 formplaceholder='Bijv. schilderwerk, 6 per week, nu in Word', pakket='Website + AI (offertetool)', formknop='Vraag gratis demo aan',
 inhoud='''<h2>De opbouw van een offerte</h2>
<ol class="stappen"><li><strong>Kop.</strong> Je logo, bedrijfsgegevens, KvK- en btw-nummer, offertenummer en datum.</li><li><strong>Klant.</strong> Naam, adres en eventueel het werkadres.</li><li><strong>Inleiding.</strong> Eén of twee zinnen over de vraag van de klant.</li><li><strong>Omschrijving.</strong> Wat je doet, met welk materiaal en wat er niet bij zit.</li><li><strong>Prijzen.</strong> Per post, arbeid en materiaal apart, met btw en totaal.</li><li><strong>Planning en geldigheid.</strong> Wanneer je begint en tot wanneer de offerte geldt.</li><li><strong>Afsluiting.</strong> Hoe de klant akkoord geeft, je voorwaarden en je contactgegevens.</li></ol>
<h2>Voorbeeldtekst</h2>
<p><em>Inleiding:</em> Beste mevrouw De Vries, bedankt voor uw aanvraag en het prettige gesprek van dinsdag. Hierbij ontvangt u onze offerte voor het schilderwerk aan de buitenkant van uw woning.</p>
<p><em>Afsluiting:</em> Deze offerte is 30 dagen geldig. Gaat u akkoord, dan kunt u deze mail beantwoorden of de offerte ondertekend terugsturen. Daarna plannen we samen een startdatum. Heeft u vragen, bel of app gerust.</p>
<h2>Offerte voorbeeld schilder, installateur en schoonmaak</h2>
<p>Drie ingevulde offertes met uren, materiaal en btw. Kopieer er een, vervang de gegevens en zet je eigen prijzen erin. De namen en bedragen zijn voorbeelden.</p>
<style>.offv{border:1px solid var(--line2,#dfe5e1);border-radius:12px;padding:18px 18px 8px;margin:12px 0 28px}.offv p{margin:0 0 10px}.offv td:last-child,.offv th:last-child{text-align:right;white-space:nowrap}.offv table{min-width:0}@media print{body.offv-print>*:not(#main),body.offv-print .doc>*:not(.offv-nu),body.offv-print .offv-k{display:none!important}body.offv-print .offv-nu{border:0;padding:0}}</style>
<h3>Voorbeeldofferte schilder (btw 9%)</h3>
<div class="offv">
<p><strong>Offerte 2027-014</strong> · 11 januari 2027 · geldig tot 10 februari 2027<br>Voor: mevrouw De Vries, buitenschilderwerk woning (bouwjaar 1988)</p>
<p>Bedankt voor uw aanvraag. Wij schilderen acht kozijnen en de voordeur, inclusief voorbereiden en opruimen.</p>
<div class="tabel"><table><thead><tr><th>Post</th><th>Omschrijving</th><th>Bedrag</th></tr></thead><tbody>
<tr><td>1</td><td>Schuren, ontvetten en gaten vullen, 14 uur × €48</td><td>€672,00</td></tr>
<tr><td>2</td><td>Gronden en twee keer aflakken, 26 uur × €48</td><td>€1.248,00</td></tr>
<tr><td>3</td><td>Afdekken en opruimen, 4 uur × €48</td><td>€192,00</td></tr>
<tr><td>4</td><td>Verf, grondverf en plamuur</td><td>€385,00</td></tr>
<tr><td></td><td>Totaal excl. btw</td><td>€2.497,00</td></tr>
<tr><td></td><td>Btw 9%</td><td>€224,73</td></tr>
<tr><td></td><td><strong>Totaal incl. btw</strong></td><td><strong>€2.721,73</strong></td></tr>
</tbody></table></div>
<p>Niet inbegrepen: houtrot herstellen. Vinden we dat, dan overleggen we eerst. Uitvoering: vier tot vijf werkdagen, in overleg vanaf april. Betaling: binnen 14 dagen na oplevering.</p>
<p class="offv-k"><button type="button" class="btn ghost sm" data-offv="kopie">Kopiëren voor Word of mail</button> <button type="button" class="btn ghost sm" data-offv="print">Printen of pdf</button></p>
</div>
<h3>Voorbeeldofferte installateur (btw 21%)</h3>
<div class="offv">
<p><strong>Offerte 2027-022</strong> · 11 januari 2027 · geldig tot 10 februari 2027<br>Voor: de heer Bakker, airco in de woonkamer</p>
<p>Bedankt voor het gesprek bij u thuis. Wij leveren en monteren één split-airco van 3,5 kW, met de buitenunit op de achtergevel.</p>
<div class="tabel"><table><thead><tr><th>Post</th><th>Omschrijving</th><th>Bedrag</th></tr></thead><tbody>
<tr><td>1</td><td>Split-airco 3,5 kW, binnen- en buitenunit</td><td>€1.150,00</td></tr>
<tr><td>2</td><td>Montagemateriaal: leidingen, beugels en 5 meter goot</td><td>€265,00</td></tr>
<tr><td>3</td><td>Montage, 2 monteurs × 6 uur × €62</td><td>€744,00</td></tr>
<tr><td>4</td><td>Aparte groep in de meterkast</td><td>€185,00</td></tr>
<tr><td>5</td><td>Vacumeren, testen en uitleg</td><td>€120,00</td></tr>
<tr><td></td><td>Totaal excl. btw</td><td>€2.464,00</td></tr>
<tr><td></td><td>Btw 21%</td><td>€517,44</td></tr>
<tr><td></td><td><strong>Totaal incl. btw</strong></td><td><strong>€2.981,44</strong></td></tr>
</tbody></table></div>
<p>Niet inbegrepen: schilderwerk en langere leidingen dan 5 meter. Uitvoering: één werkdag. Betaling: 30% bij opdracht, 70% na oplevering.</p>
<p class="offv-k"><button type="button" class="btn ghost sm" data-offv="kopie">Kopiëren voor Word of mail</button> <button type="button" class="btn ghost sm" data-offv="print">Printen of pdf</button></p>
</div>
<h3>Voorbeeldofferte schoonmaak kantoor (btw 21%)</h3>
<div class="offv">
<p><strong>Offerte 2027-031</strong> · 11 januari 2027 · geldig tot 10 februari 2027<br>Voor: administratiekantoor, 220 m², twee keer per week</p>
<p>Bedankt voor de rondleiding. Wij maken elke dinsdag en vrijdag na 18.00 uur schoon, 2,5 uur per keer.</p>
<div class="tabel"><table><thead><tr><th>Post</th><th>Omschrijving</th><th>Bedrag</th></tr></thead><tbody>
<tr><td>1</td><td>Schoonmaak, 5 uur per week × 52 weken ÷ 12 × €32</td><td>€693,33</td></tr>
<tr><td>2</td><td>Schoonmaakmiddelen en materiaal</td><td>€35,00</td></tr>
<tr><td>3</td><td>Glasbewassing binnen en buiten, één keer per maand</td><td>€95,00</td></tr>
<tr><td></td><td>Totaal per maand excl. btw</td><td>€823,33</td></tr>
<tr><td></td><td>Btw 21%</td><td>€172,90</td></tr>
<tr><td></td><td><strong>Totaal per maand incl. btw</strong></td><td><strong>€996,23</strong></td></tr>
</tbody></table></div>
<p>Niet inbegrepen: toiletpapier, zeep en vloeronderhoud. Start: 1 februari 2027. Opzegtermijn: één maand. Betaling: per maand achteraf.</p>
<p class="offv-k"><button type="button" class="btn ghost sm" data-offv="kopie">Kopiëren voor Word of mail</button> <button type="button" class="btn ghost sm" data-offv="print">Printen of pdf</button></p>
</div>
<script>document.addEventListener("click",function(e){var b=e.target.closest("[data-offv]");if(!b)return;var v=b.closest(".offv");if(b.dataset.offv==="print"){v.classList.add("offv-nu");document.body.classList.add("offv-print");window.addEventListener("afterprint",function(){v.classList.remove("offv-nu");document.body.classList.remove("offv-print")},{once:true});window.print();return}var k=v.querySelector(".offv-k"),s=getSelection(),r=document.createRange();r.setStart(v,0);r.setEndBefore(k);s.removeAllRanges();s.addRange(r);var ok=document.execCommand("copy");s.removeAllRanges();if(ok){var t=b.textContent;b.textContent="Gekopieerd";setTimeout(function(){b.textContent=t},2000)}});</script>
<h2>9% of 21% btw op je offerte?</h2>
<p>Schilderwerk, stukadoren, behangen en isoleren van een woning die ouder is dan twee jaar vallen onder 9% btw. Bij schilderwerk geldt dat ook voor de verf. Schoonmaken binnen in een woning is 9%, een kantoor schoonmaken is 21%. Voor bijna al het andere werk aan een woning reken je 21%. Doe je beide in één klus, splits de posten dan op je offerte en factuur.</p>
<h2>Prijsposten per vak</h2>
<div class="tabel"><table><thead><tr><th>Vak</th><th>Voorbeelden van posten</th></tr></thead><tbody>
<tr><td>Schilder</td><td>Voorbereiden en schuren, kitten, grondverf, aflakken per m² of per kozijn, steigerhuur</td></tr>
<tr><td>Installateur</td><td>Apparaat merk en type, montage, leidingwerk, inbedrijfstelling, afvoer oud toestel</td></tr>
<tr><td>Schoonmaak</td><td>Uren per week, frequentie, materiaal, glasbewassing als losse post</td></tr>
<tr><td>Hovenier</td><td>Ontwerp, grondwerk, bestrating per m², beplanting, afvoer groen</td></tr>
<tr><td>Zzp-dienstverlener</td><td>Uurtarief of vaste prijs per onderdeel, reiskosten, meerwerk tegen uurtarief</td></tr>
</tbody></table></div>
<h2>Tips voor een offerte die wint</h2>
<ul><li><strong>Stuur hem snel.</strong> Wie het eerst een duidelijke offerte stuurt, wint vaak de klus.</li><li><strong>Schrijf in de taal van de klant.</strong> Geen vaktermen zonder uitleg.</li><li><strong>Laat zien wat er niet bij zit.</strong> Dat voorkomt discussie achteraf.</li><li><strong>Bel na een paar dagen.</strong> Een korte check levert vaak meer op dan een nieuwe offerte.</li></ul>
<h2>Offertes in minuten in plaats van een uur</h2>
<p>Een offertetool maakt het concept uit je notities, een ingesproken bericht of de mail van de klant, met jouw prijzen, teksten en huisstijl. Jij leest na en verstuurt. De tool zit in het pakket Website + AI voor €79 per maand, of los op maat vanaf €99 per maand. Prijzen excl. btw. Lees <a href="/offertes-automatiseren-met-ai/">hoe offertes automatiseren werkt</a>.</p>
<div class="pcta"><a class="btn" href="#aanvragen">Vraag een gratis demo aan</a><a class="btn ghost" href="/offerte-maken-bouw/">Voorbeeld voor de bouw</a></div>''',
 faq=[('Mag ik deze voorbeeldoffertes gebruiken?', 'Ja, gratis en zonder e-mailadres. Kopieer het voorbeeld naar Word, Google Docs of je mail en vervang de gegevens en bedragen door die van jou.'),
      ('Welk btw-tarief zet ik op een offerte?', 'Meestal 21%. Schilderen, stukadoren, behangen en isoleren van een woning ouder dan twee jaar is 9%, net als schoonmaken binnen in een woning.'),
      ('Wat moet er in een offerte staan?', 'Je bedrijfsgegevens, de gegevens van de klant, een omschrijving van het werk, de prijs per post, btw en totaal, planning, geldigheid en je voorwaarden.'),
      ('Hoe lang is een offerte geldig?', 'Dat bepaal je zelf. Dertig dagen is gebruikelijk. Zet de datum er altijd in.'),
      ('Is een offerte bindend?', 'Zodra de klant akkoord geeft binnen de geldigheid, ben je eraan gebonden. Zet daarom duidelijk wat er wel en niet bij zit.'),
      ('Kan ik een offerte in Word of Excel maken?', 'Ja, maar elke keer opnieuw typen en rekenen kost tijd. Een offertetool maakt het concept met jouw prijzen, jij controleert.'),
      ('Wat kost een offertetool?', 'In het pakket Website + AI €79 per maand, of los op maat vanaf €99 per maand. Geen kosten vooraf.')],
 endkop='Stuur je offerte als eerste', endtekst='Stuur een oude offerte mee. Binnen 48 uur zie je de tool een nieuwe maken met jouw prijzen.',
 endknoppen='<a class="btn" href="#aanvragen">Vraag een gratis demo aan</a><a class="btn ghost" href="/prijzen/">Bekijk prijzen</a>',
 meer=meer(MEER_NL, '/offerte-voorbeeld/')))

PAGINAS.append(dict(
 lang='nl', pad='/telefoon-doorschakelen/', alt='/en/call-forwarding/', auteur='Maarten Schouten',
 title='Telefoon doorschakelen: iPhone en codes | ToolMatch',
 desc='Telefoon doorschakelen bij geen gehoor of in gesprek: stappen voor iPhone en Android, de codes die je intoetst, en hoe je het weer uitzet.',
 crumb='Telefoon doorschakelen',
 h1='Telefoon doorschakelen: zo doe je het op iPhone en Android',
 answer='Je telefoon doorschakelen kan altijd, of alleen bij geen gehoor, in gesprek of als je onbereikbaar bent. De snelste manier is een code intoetsen alsof je belt: **61*nummer# voor geen gehoor, **67*nummer# voor in gesprek en **62*nummer# voor onbereikbaar. Met ##002# zet je alle doorschakelingen weer uit. Dit werkt bij de meeste Nederlandse providers.',
 voordelen=[('phone', 'Werkt op elke telefoon', 'Met codes, zonder app.'),
            ('clock', 'In een minuut geregeld', 'En net zo snel weer uit.'),
            ('check', 'Nooit meer een gemiste beller', 'Schakel door naar een antwoordservice.')],
 toplink='<a href="/antwoordservice/">Doorschakelen naar een antwoordservice die 24/7 opneemt →</a>',
 formkop='Laat gemiste gesprekken opvangen', formvraag='Wat is het adres van je website?',
 formplaceholder='Bijv. jouwbedrijf.nl', pakket='Telefoonassistent (doorschakelen)', formknop='Vraag mijn antwoordservice aan',
 inhoud='''<h2>De codes voor doorschakelen</h2>
<p>Toets de code in de telefoon-app in en druk op bellen. Vervang <em>nummer</em> door het nummer waar je naar wilt doorschakelen, met 06 of het netnummer ervoor.</p>
<div class="tabel"><table><thead><tr><th>Wanneer</th><th>Aanzetten</th><th>Uitzetten</th></tr></thead><tbody>
<tr><td>Altijd</td><td>**21*nummer#</td><td>##21#</td></tr>
<tr><td>Bij geen gehoor</td><td>**61*nummer#</td><td>##61#</td></tr>
<tr><td>Bij in gesprek</td><td>**67*nummer#</td><td>##67#</td></tr>
<tr><td>Bij onbereikbaar</td><td>**62*nummer#</td><td>##62#</td></tr>
<tr><td>Geen gehoor, in gesprek én onbereikbaar</td><td>**004*nummer#</td><td>##004#</td></tr>
<tr><td>Alles uitzetten</td><td></td><td>##002#</td></tr>
</tbody></table></div>
<p>Werkt een code niet, kijk dan op de site van je provider of in de instellingen van je telefoon.</p>
<h2>Doorschakelen op een iPhone</h2>
<p>Ga naar <strong>Instellingen</strong>, dan <strong>Telefoon</strong> (of <strong>Apps</strong>, <strong>Telefoon</strong>) en <strong>Doorschakelen</strong>. Zet het aan en vul het nummer in. Deze knop schakelt altijd door. Wil je alleen doorschakelen bij geen gehoor of in gesprek, gebruik dan de codes hierboven.</p>
<h2>Doorschakelen op Samsung en andere Android-telefoons</h2>
<p>Open de <strong>Telefoon</strong>-app, tik op de drie puntjes en kies <strong>Instellingen</strong>. Ga naar <strong>Aanvullende diensten</strong> of <strong>Oproepen</strong> en dan <strong>Doorschakelen</strong>. Daar kies je per situatie: altijd, bij bezet, bij geen antwoord of bij onbereikbaar. De namen verschillen iets per merk.</p>
<h2>Vaste telefoon doorschakelen naar mobiel</h2>
<p>Bij een vaste lijn of zakelijke telefooncentrale gaat het meestal via een code of via de app of het klantportaal van je provider. Zoek in de instellingen naar ‘doorschakelen’ of ‘call forwarding’.</p>
<h2>Waarnaartoe doorschakelen?</h2>
<p>Als ondernemer wil je niet dat een klant op je voicemail uitkomt, want die spreekt vaak niets in en belt de volgende. Schakel bij geen gehoor door naar een <a href="/antwoordservice/">antwoordservice</a>. Onze AI-antwoordservice neemt op met je bedrijfsnaam, noteert wat de beller wil en mailt het je direct, voor €99,95 per maand met 300 belminuten. Prijzen excl. btw.</p>
<div class="pcta"><a class="btn" href="#aanvragen">Vraag je antwoordservice aan</a><a class="btn ghost" href="/telefoonassistent/">Hoor een voorbeeld</a></div>''',
 faq=[('Hoe schakel ik door bij geen gehoor?', 'Toets **61*nummer# in en druk op bellen. Met ##61# zet je het weer uit.'),
      ('Hoe zet ik doorschakelen uit?', 'Toets ##002# in en druk op bellen. Dan staan alle doorschakelingen uit.'),
      ('Kost doorschakelen geld?', 'Dat hangt af van je abonnement. Een doorgeschakeld gesprek telt bij veel providers als een gesprek vanaf jouw nummer. Kijk bij je provider.'),
      ('Kan ik doorschakelen op een iPhone alleen bij geen gehoor?', 'Niet via de knop in Instellingen, die schakelt altijd door. Gebruik de code **61*nummer#.'),
      ('Waarom zou ik doorschakelen naar een antwoordservice?', 'Zo wordt elke beller geholpen en krijg jij een bericht met naam, nummer en vraag, in plaats van een gemiste oproep.')],
 endkop='Geen gemiste oproepen meer', endtekst='Schakel door naar een antwoordservice die je bedrijf kent. Hoor eerst gratis hoe hij klinkt.',
 endknoppen='<a class="btn" href="#aanvragen">Vraag je antwoordservice aan</a><a class="btn ghost" href="/telefoonassistent/">Hoor een voorbeeld</a>',
 meer=meer(MEER_NL, '/telefoon-doorschakelen/')))

PAGINAS.append(dict(
 lang='en', pad='/en/website-for-freelancers/', alt='/website-laten-maken-zzp/', auteur='Eva Dijkstra',
 title='Website for freelancers: $49 a month | ToolMatch',
 desc='A website for freelancers and sole traders: we write the copy and handle hosting and maintenance for $49 a month. No setup fee.',
 crumb='Website for freelancers',
 h1='A website for freelancers and sole traders',
 answer='As a freelancer you want a website that works without spending your evenings on it and without a big invoice up front. With ToolMatch a complete website costs $49 a month: we write the copy, add your own photos and work, and handle hosting and maintenance. Pay for a year and you get 3 months free.',
 voordelen=[('euro', '$49 a month', 'No setup fee, hosting included.'),
            ('clock', 'Live in 5 working days', 'We write, you approve.'),
            ('check', 'Cancel any month', 'Pay for a year and get 3 months free.')],
 topknoppen='<a class="btn" href="/en/start-2027/">Start 2027: 3 months free with a yearly plan</a><a class="btn ghost" href="/en/website-builder/">Make a free example site</a>',
 inhoud='''<h2>What does a freelancer website cost?</h2>
<p>An agency often charges $750 to $2,500 for a small business site, plus hosting and maintenance. A site builder is cheaper, but you do everything yourself, including the copy. We sit in between: $49 a month for a complete site we build and maintain, or $490 a year. Prices excl. sales tax/VAT; EU customers pay in euros.</p>
<h2>What a freelancer website needs</h2>
<ul><li><strong>What you do and for whom</strong>, in the first sentence.</li><li><strong>Your service area</strong>, because customers search for your trade and their town.</li><li><strong>Examples of your work</strong>, photos of real jobs.</li><li><strong>Customer reviews</strong>, a few real ones with names.</li><li><strong>A clear button</strong> to call, message or request a quote on every page.</li></ul>
<h2>When you grow</h2>
<p>For $79 a month an <a href="/en/assistant/">AI assistant</a> answers visitors’ questions and a quote tool gives instant estimates. For $149 a month an <a href="/en/answering-service-for-small-business/">answering service</a> picks up while you work.</p>''',
 faq=[('What does a freelancer website cost?', '$49 per month excl. tax including copy, hosting and maintenance. No setup fee. Pay for a year and you get 3 months free: $490 for the first 15 months.'),
      ('Do I have to write the copy?', 'No. We write it from a short call. You review and approve.'),
      ('Can I use my own domain?', 'Yes. If you do not have one yet, we help you choose and register it.')],
 endkop='A website that works, without the hassle', endtekst='$49 a month, cancel any month. Pay for a year and get 3 months free.',
 endknoppen='<a class="btn" href="/en/start-2027/">Start 2027: 3 months free with a yearly plan</a><a class="btn ghost" href="/en/website-for-small-business/">More about websites</a>',
 meer=meer(MEER_EN, '/en/website-for-freelancers/')))

PAGINAS.append(dict(
 lang='en', pad='/en/website-redesign/', alt='/website-vernieuwen/', auteur='Joris Veenstra',
 title='Website redesign for a fixed monthly price | ToolMatch',
 desc='Redesign your website for $49 a month: new copy, fast on mobile, keep your domain and email. We bring your existing content across.',
 crumb='Website redesign',
 h1='Website redesign: fast, mobile and no big invoice',
 answer='If your website is slow, looks dated on mobile or has not been updated in years, a redesign is often cheaper than patching it up. With ToolMatch we redesign your site for $49 a month with no setup fee. We bring your existing copy and photos over, rewrite where needed, and you keep your domain and email.',
 voordelen=[('check', 'Your content comes along', 'Your copy and photos, refreshed.'),
            ('clock', 'Live in 5 working days', 'On your own domain, email keeps working.'),
            ('euro', 'No setup fee', '$49 a month, hosting and maintenance included.')],
 topknoppen='<a class="btn" href="/en/start-2027/">Start 2027: 3 months free with a yearly plan</a><a class="btn ghost" href="/en/website-builder/">See a free preview</a>',
 inhoud='''<h2>Signs it is time for a redesign</h2>
<ul><li>It is hard to read on a phone.</li><li>It loads slowly.</li><li>Your services, prices or photos are out of date.</li><li>Every change costs an invoice.</li><li>You are not found for your trade and town.</li></ul>
<h2>What does a redesign cost?</h2>
<p>With an agency a redesign often costs nearly as much as a new site: $1,000 to $5,000. With us it is $49 a month with hosting and maintenance included. Prices excl. sales tax/VAT; EU customers pay in euros.</p>
<h2>Keeping your Google rankings</h2>
<p>When page addresses change, you lose visitors from Google unless old pages redirect to new ones. We set up those redirects and submit the new site to Google.</p>''',
 faq=[('What does a website redesign cost?', '$49 per month excl. tax with no setup fee. Pay for a year and you get 3 months free: $490 for the first 15 months.'),
      ('Will I lose my Google rankings?', 'Not if old pages redirect to the new ones. We take care of that.'),
      ('Will my email keep working?', 'Yes. We only change where your website lives. Your email and domain stay as they are.')],
 endkop='Time for a site that works again', endtekst='$49 a month, cancel any month. Pay for a year and get 3 months free.',
 endknoppen='<a class="btn" href="/en/start-2027/">Start 2027: 3 months free with a yearly plan</a><a class="btn ghost" href="/en/website-maintenance/">About maintenance</a>',
 meer=meer(MEER_EN, '/en/website-redesign/')))

PAGINAS.append(dict(
 lang='en', pad='/en/virtual-receptionist/', alt='/antwoordservice/', auteur='Maarten Schouten',
 title='Online virtual receptionist, 24/7 for $99.95 | ToolMatch',
 desc='An online virtual receptionist that answers 24/7 with your business name, takes messages and emails you. $99.95 a month.',
 crumb='Virtual receptionist',
 h1='Online virtual receptionist that answers day and night',
 answer='An online virtual receptionist answers your phone and passes on the message, without anyone at a desk. The AI virtual receptionist from ToolMatch does it around the clock, weekends included: it answers with your business name, handles common questions, notes who called and why, and emails you right away. Fixed price: $99.95 a month with 300 call minutes. You keep your own number.',
 voordelen=[('phone', '24/7', 'Nights, weekends and holidays.'),
            ('euro', 'No per-call fees', '$99.95 a month, 300 minutes.'),
            ('check', 'Straight to your inbox', 'Name, number, request and urgency.')],
 topknoppen='<a class="btn" href="/en/phone-assistant/">Hear your own receptionist</a><a class="btn ghost" href="/en/pricing/">See pricing</a>',
 inhoud='''<h2>What a virtual receptionist does</h2>
<ul><li>Answers with your business name and says it is a digital assistant.</li><li>Answers questions about your services, area and hours.</li><li>Takes callback requests, breakdowns and quote requests with name, number and address.</li><li>Emails you a summary after every call.</li></ul>
<h2>What does it cost?</h2>
<p>A traditional receptionist service usually charges a subscription plus a fee per call, with extra for out-of-hours calls. Ours is $99.95 a month or $999.50 a year with 300 call minutes, about 150 two-minute calls. Extra minutes are $0.25. Prices excl. sales tax/VAT; EU customers pay in euros.</p>
<h2>How to switch it on</h2>
<p>You get a number from us and set up <a href="/en/call-forwarding/">call forwarding</a> on no answer, busy or unreachable. Customers keep calling your own number.</p>''',
 faq=[('What does a virtual receptionist cost?', '$99.95 per month excl. tax with 300 call minutes, or $999.50 per year. Extra minutes $0.25. No per-call fees.'),
      ('Is it really available 24/7?', 'Yes. It answers day and night, including weekends and holidays.'),
      ('Can it book appointments?', 'It takes the appointment request and emails it to you right away. You confirm it yourself.')],
 endkop='Every caller gets an answer', endtekst='Hear for free how your own receptionist sounds.',
 endknoppen='<a class="btn" href="/en/phone-assistant/">Hear your own receptionist</a><a class="btn ghost" href="/en/answering-service-for-small-business/">Compare answering services</a>',
 meer=meer(MEER_EN, '/en/virtual-receptionist/')))

PAGINAS.append(dict(
 lang='en', pad='/en/quote-template/', alt='/offerte-voorbeeld/', auteur='Joris Veenstra',
 title='Quote template: structure and example text | ToolMatch',
 desc='A quote template with structure, example wording and line items for painters, installers, cleaners and freelancers, plus how to write quotes faster.',
 crumb='Quote template',
 h1='Quote template: how to structure a quote',
 answer='A good quote follows a fixed structure: your details and the customer’s, a short introduction, a description of the work, the price per line item, tax and total, schedule, validity and your terms. Below is a template with wording you can reuse and line items for different trades.',
 voordelen=[('check', 'Example wording', 'An opening and closing you can reuse.'),
            ('clock', 'Faster with a tool', 'A draft from your notes in minutes.'),
            ('euro', 'Your prices', 'The tool only uses your own price list.')],
 topknoppen='<a class="btn" href="/en/#request">Request a free demo</a><a class="btn ghost" href="/en/construction-quote/">Construction example</a>',
 inhoud='''<h2>Structure of a quote</h2>
<ol class="stappen"><li><strong>Header.</strong> Logo, business details, quote number and date.</li><li><strong>Customer.</strong> Name, address and site address.</li><li><strong>Introduction.</strong> One or two sentences about the request.</li><li><strong>Scope.</strong> What you will do, with which materials, and what is excluded.</li><li><strong>Prices.</strong> Per line item, labor and materials separately, with tax and total.</li><li><strong>Schedule and validity.</strong> When you start and how long the quote stands.</li><li><strong>Closing.</strong> How to accept, your terms and contact details.</li></ol>
<h2>Example wording</h2>
<p><em>Opening:</em> Dear Ms. Davis, thank you for your request and our conversation on Tuesday. Please find our quote for the exterior painting of your home below.</p>
<p><em>Closing:</em> This quote is valid for 30 days. To accept, simply reply to this email. We will then agree on a start date together.</p>
<h2>Writing quotes in minutes</h2>
<p>A quote tool drafts the quote from your notes, a voice message or the customer’s email, with your prices, wording and house style. You check and send. It is part of Website + AI for $79 a month, or a custom tool from $99 a month. See <a href="/en/automate-quotes-with-ai/">how automating quotes works</a>.</p>''',
 faq=[('What should a quote include?', 'Your details, the customer’s details, scope of work, price per line item, tax and total, schedule, validity and your terms.'),
      ('How long should a quote be valid?', 'You decide. Thirty days is common. Always state the date.'),
      ('What does a quote tool cost?', '$79 a month as part of Website + AI, or a custom tool from $99 a month. No upfront cost.')],
 endkop='Send your quote first', endtekst='Send us an old quote. Within 48 hours you see the tool write a new one with your prices.',
 endknoppen='<a class="btn" href="/en/#request">Request a free demo</a><a class="btn ghost" href="/en/pricing/">See pricing</a>',
 meer=meer(MEER_EN, '/en/quote-template/')))

PAGINAS.append(dict(
 lang='en', pad='/en/call-forwarding/', alt='/telefoon-doorschakelen/', auteur='Maarten Schouten',
 title='Call forwarding: iPhone, Android and codes | ToolMatch',
 desc='How to forward calls on no answer or busy: steps for iPhone and Android, the GSM codes to dial, and how to turn forwarding off again.',
 crumb='Call forwarding',
 h1='Call forwarding: how to set it up on iPhone and Android',
 answer='You can forward calls always, or only when you do not answer, are busy or unreachable. On most GSM networks in Europe the quickest way is to dial a code: **61*number# for no answer, **67*number# for busy and **62*number# for unreachable. Dial ##002# to turn all forwarding off. In the US, codes differ per carrier, so check your carrier’s help page.',
 voordelen=[('phone', 'Works on any phone', 'With codes, no app needed.'),
            ('clock', 'Set up in a minute', 'And just as quick to turn off.'),
            ('check', 'Never miss a caller', 'Forward to an answering service.')],
 topknoppen='<a class="btn" href="/en/virtual-receptionist/">Forward to a 24/7 receptionist</a><a class="btn ghost" href="/en/phone-assistant/">Hear an example</a>',
 inhoud='''<h2>Call forwarding codes (GSM networks)</h2>
<div class="tabel"><table><thead><tr><th>When</th><th>Turn on</th><th>Turn off</th></tr></thead><tbody>
<tr><td>Always</td><td>**21*number#</td><td>##21#</td></tr>
<tr><td>No answer</td><td>**61*number#</td><td>##61#</td></tr>
<tr><td>Busy</td><td>**67*number#</td><td>##67#</td></tr>
<tr><td>Unreachable</td><td>**62*number#</td><td>##62#</td></tr>
<tr><td>No answer, busy and unreachable</td><td>**004*number#</td><td>##004#</td></tr>
<tr><td>Everything off</td><td></td><td>##002#</td></tr>
</tbody></table></div>
<h2>On an iPhone</h2>
<p>Go to <strong>Settings</strong>, <strong>Phone</strong> (or <strong>Apps</strong>, <strong>Phone</strong>), <strong>Call Forwarding</strong>. Switch it on and enter the number. This always forwards. For no answer or busy only, use the codes above.</p>
<h2>On Samsung and other Android phones</h2>
<p>Open the <strong>Phone</strong> app, tap the three dots, choose <strong>Settings</strong>, then <strong>Supplementary services</strong> or <strong>Calls</strong>, and <strong>Call forwarding</strong>. Choose per situation: always, busy, unanswered or unreachable.</p>
<h2>Where to forward to</h2>
<p>Most callers do not leave a voicemail; they call the next business. Forward unanswered calls to a <a href="/en/virtual-receptionist/">virtual receptionist</a> that answers with your business name and emails you the message, for $99.95 a month with 300 call minutes.</p>''',
 faq=[('How do I forward calls on no answer?', 'On most GSM networks, dial **61*number# and press call. Dial ##61# to turn it off.'),
      ('How do I turn all forwarding off?', 'Dial ##002# and press call.'),
      ('Does call forwarding cost money?', 'That depends on your plan. Many carriers count a forwarded call as a call from your number.')],
 endkop='No more missed calls', endtekst='Forward to a receptionist that knows your business. Hear it for free first.',
 endknoppen='<a class="btn" href="/en/phone-assistant/">Hear your own receptionist</a><a class="btn ghost" href="/en/virtual-receptionist/">Virtual receptionist</a>',
 meer=meer(MEER_EN, '/en/call-forwarding/')))

# ================================================================ EN internationaal (zoekdata VS, 20-12)
_REN = {'/en/website-for-freelancers/': '/en/contractor-website-design/',
        '/en/construction-quote/': '/en/construction-estimate-template/'}
for _p in PAGINAS:
    _p['pad'] = _REN.get(_p['pad'], _p['pad'])
    _p['alt'] = _REN.get(_p['alt'], _p['alt'])
    for _a, _b in _REN.items():
        for _k in ('inhoud', 'topknoppen', 'endknoppen'):
            if _k in _p:
                _p[_k] = _p[_k].replace(_a, _b)
MEER_EN[:] = [(_REN.get(h, h), t) for h, t in MEER_EN]
MEER_EN[:] = [(h, {'Website for freelancers': 'Contractor websites', 'Construction quotes': 'Construction estimates'}.get(t, t)) for h, t in MEER_EN]
_EN = {p['pad']: p for p in PAGINAS if p['lang'] == 'en'}
for _p in PAGINAS:
    if _p['lang'] == 'en':
        _p['meer'] = meer(MEER_EN, _p['pad'])

_W = 'We work with businesses in the US, the UK, Europe and beyond, fully online and in English.'

_EN['/en/website-for-small-business/'].update(
 title='Small business website design from $49/month | ToolMatch',
 desc='Small business website design packages with no setup fee: $49 a month including copy, hosting and maintenance. Live in 5 working days.',
 crumb='Small business website design',
 h1='Small business website design: one fixed monthly price',
 answer='Small business website design with ToolMatch costs $49 per month, with no setup fee. We write the copy, add your own photos and projects, and take care of hosting and maintenance. Your site goes live on your own domain within 5 working days once we have everything. ' + _W)
_EN['/en/website-for-small-business/']['inhoud'] = _EN['/en/website-for-small-business/']['inhoud'].replace(
 '<h2>What does a business website cost?</h2>\n<p>A web agency often charges $1,000 to $5,000 up front for a business website, plus hosting, updates and small changes every month. With us it is one amount:</p>',
 '<h2>Average cost of website design for a small business</h2>\n<p>A web agency or freelance designer often charges $1,000 to $5,000 up front for a small business website, and more for custom work. Hosting, updates and changes cost extra every month. Our small business website packages put it all in one amount:</p>')
_EN['/en/website-for-small-business/']['faq'].insert(0, ('What is the average cost of website design for a small business?', 'Agencies and freelancers often charge $1,000 to $5,000 up front, plus hosting and maintenance. Our packages start at $49 a month excl. tax with no upfront fee.'))

_EN['/en/website-maintenance/'].update(
 title='Website maintenance plans: $49/month | ToolMatch',
 desc='Website maintenance services for your business: hosting, updates, backups and security in one plan for $49 a month. Edit text and photos yourself.',
 h1='Website maintenance services: one simple monthly plan',
 answer='Our website maintenance plan costs $49 per month, hosting included. We handle updates, backups and security. A new photo or new opening hours? You change them yourself, any time, with no technical skills. No hourly rate, no surprise invoices. ' + _W)
_EN['/en/website-maintenance/']['inhoud'] = _EN['/en/website-maintenance/']['inhoud'].replace(
 '<h2>Moving your existing website</h2>',
 '<h2>WordPress website maintenance</h2>\n<p>WordPress sites run on plugins from many different makers. Skip the updates and your site gets slow or unsafe; run them and something may break. We move WordPress sites to a fast site without that pile of plugins, so there is far less to maintain.</p>\n<h2>Moving your existing website</h2>')
_EN['/en/website-maintenance/']['faq'].append(('Do you offer WordPress maintenance plans?', 'We move WordPress sites to our own fast platform with the same content, and maintain them there. We do not run updates on WordPress sites hosted elsewhere.'))

_EN['/en/website-redesign/'].update(
 title='Website redesign services from $49/month | ToolMatch',
 desc='Website redesign services for your business: new copy, fast on mobile, keep your domain and SEO. $49 a month, no setup fee.',
 h1='Website redesign services: fast, mobile and no big invoice',
 answer='If your website is slow, looks dated on mobile or has not been updated in years, a redesign is often cheaper than patching it up. Our website redesign service costs $49 per month with no setup fee. We bring your existing copy and photos over, rewrite where needed, set up redirects to protect your SEO, and you keep your domain and email.')
_EN['/en/website-redesign/']['inhoud'] = _EN['/en/website-redesign/']['inhoud'].replace('<h2>What does a redesign cost?</h2>', '<h2>Website redesign cost</h2>').replace('<h2>Keeping your Google rankings</h2>', '<h2>Website redesign and SEO</h2>')

_c = _EN['/en/contractor-website-design/']
_c.update(
 title='Contractor website design from $49/month | ToolMatch',
 desc='Website design for contractors, plumbers, HVAC and roofing companies: copy, photos, hosting and maintenance for $49 a month. No setup fee.',
 crumb='Contractor website design',
 h1='Contractor website design for trades and home services',
 answer='Contractor website design with ToolMatch costs $49 per month with no setup fee. We build sites for general contractors, plumbers, HVAC, roofing and landscaping companies: we write the copy, add photos of your jobs, list your service area and handle hosting and maintenance. Pay for a year and you get 3 months free.',
 voordelen=[('euro', '$49 a month', 'No setup fee, hosting included.'),
            ('phone', 'Built to get calls', 'Click-to-call and quote button on every page.'),
            ('check', 'Cancel any month', 'Pay for a year and get 3 months free.')],
 inhoud='''<h2>What a contractor website needs</h2>
<ul><li><strong>Your services and service area</strong> in the first screen, so a homeowner knows right away they are in the right place.</li><li><strong>Photos of real jobs.</strong> Before-and-after shots sell better than any stock photo.</li><li><strong>Reviews</strong> from real customers, with names and towns.</li><li><strong>Click-to-call and a quote form</strong> on every page, so a visitor can reach you in one tap.</li><li><strong>Licenses and insurance</strong> where they matter in your trade.</li><li><strong>A page per service and area</strong>, so you show up for searches like <em>roof repair in Austin</em> or <em>emergency plumber near me</em>.</li></ul>
<h2>Plumber, HVAC and roofing websites</h2>
<p>Homeowners with a leak or a broken boiler search on their phone and call the first business that looks reliable. Your site loads fast, puts your number at the top and can add an <a href="/en/answering-service-for-small-business/">after-hours answering service</a> so no emergency call goes to voicemail. See also <a href="/en/ai-for-hvac-and-plumbing/">AI for HVAC and plumbing</a> and <a href="/en/ai-for-contractors/">AI for contractors</a>.</p>
<h2>What does contractor website design cost?</h2>
<p>Agencies that specialize in contractor websites often charge $2,000 to $10,000 up front, or a monthly fee with a long contract. Ours is $49 a month for the website, $79 with an AI assistant and quote tool, and $149 with a phone assistant. Prices excl. sales tax/VAT; EU customers pay in euros. ''' + _W + '''</p>
<h2>Website builder or done for you?</h2>
<p>A website builder for contractors is cheaper on paper, but you write every page yourself. We do it for you, and keep it up to date when you send an email.</p>''',
 faq=[('What does contractor website design cost?', '$49 per month excl. tax including copy, hosting and maintenance, with no setup fee. Pay for a year and you get 3 months free: $490 for the first 15 months.'),
      ('Do you build websites for plumbers and HVAC companies?', 'Yes, and for general contractors, roofers, electricians, landscapers and other home service businesses.'),
      ('Will my site show up on Google?', 'Every page gets your trade and service area in its title and text, and we submit the site to Google. Rankings also depend on your competition, but you start with a solid base.'),
      ('Do I have to write the copy?', 'No. We write it from your current site and a few questions by email. You review and approve.')],
 endkop='A website that brings in jobs', endtekst='$49 a month, cancel any month. Pay for a year and get 3 months free.')

_q = _EN['/en/construction-estimate-template/']
_q.update(
 title='Construction estimate template + example | ToolMatch',
 desc='A construction estimate template with line items, allowances and change orders, a worked example, and how contractors write estimates faster.',
 crumb='Construction estimate template',
 h1='Construction estimate template: structure and example',
 answer='A good construction estimate (or quote) includes your business details, a clear scope of work, a price per line item for labor and materials, allowances where things are still open, tax, a schedule, how long the price is valid and your terms. Below is a template you can copy and a worked example. If you write a lot of them, a quote tool can draft them for you with your own prices.')
_q['inhoud'] = (_q['inhoud']
 .replace('What to include in a construction quote', 'What to include in a construction estimate')
 .replace('Example: bathroom renovation quote', 'Example: bathroom remodel estimate')
 .replace('Wall and floor tiling, 32 m², labour', 'Wall and floor tiling, 350 sq ft, labor')
 .replace('up to $45 per m²', 'up to $4 per sq ft')
 .replace('labour', 'labor').replace('Labour', 'Labor')
 .replace('<h2>Variations</h2>\n<p>Agree in your quote how you handle extra work', '<h2>Change orders</h2>\n<p>Agree in your estimate how you handle change orders and extra work')
 .replace('<h2>Writing quotes faster</h2>', '<h2>Estimate or quote?</h2>\n<p>In the US an estimate is often a best guess that can change, while a quote or bid is a fixed price. In the UK “quote” is the usual word for both. Say clearly on the document which one it is.</p>\n<h2>Writing estimates faster</h2>'))
_q['faq'] = [('What should a construction estimate include?', 'Your details and the customer’s, scope of work, price per line item for labor and materials, allowances, tax, schedule, validity, payment terms and your conditions.'),
             ('What is the difference between an estimate and a quote?', 'An estimate is usually an approximate price that can change; a quote or bid is a fixed price. Say clearly which one you are giving.'),
             ('What is an allowance?', 'An amount for something not yet chosen, like tiles or fixtures. If the final choice costs more or less, the difference is settled afterwards.'),
             ('Can a quote tool use my own prices?', 'Yes. It only calculates with your price list, hourly rate and terms, in your own house style.')]
_q['topknoppen'] = '<a class="btn" href="/en/#request">Request a free demo</a><a class="btn ghost" href="/en/quote-template/">General quote template</a>'

_t = _EN['/en/quote-template/']
_t.update(
 title='Free quote and estimate template | ToolMatch',
 datum='2026-12-22',
 desc='A free quote and estimate template to copy, plus three completed sample quotes for painting, HVAC and cleaning with hours, materials and totals.',
 h1='Quote template and job estimate template',
 answer='A good quote or job estimate follows a fixed structure: your details and the customer’s, a short introduction, a description of the work, the price per line item, tax and total, schedule, validity and your terms. Below is a free template you can copy, three completed sample quotes, and line items for painting, landscaping, roofing, cleaning and service jobs.')
_t['inhoud'] = _t['inhoud'].replace('<h2>Writing quotes in minutes</h2>', '''<h2>Free template to copy</h2>
<pre class="tpl" style="white-space:pre-wrap;background:var(--panel,#f6f8f6);border:1px solid var(--line2,#dfe5e1);border-radius:12px;padding:16px;font-size:15px">[Your business name] · [address] · [phone] · [email]
QUOTE / ESTIMATE no. [number] · Date: [date] · Valid until: [date]

For: [customer name], [address]

Thank you for your request. Below is our quote for [job].

Scope of work
- [what you will do, materials, what is excluded]

Price
1. [item] .......... [amount]
2. [item] .......... [amount]
Subtotal [amount] · Tax [amount] · Total [amount]

Schedule: [start date], about [duration]
Payment: [for example 30% on acceptance, balance on completion]

To accept, reply to this email or sign below.
Signature: ____________  Date: ________</pre>
<h2>Sample quotes: painting, HVAC and cleaning</h2>
<p>Three completed quotes with hours, materials and totals. Copy one, replace the details and use your own prices. Names and amounts are examples.</p>
<style>.offv{border:1px solid var(--line2,#dfe5e1);border-radius:12px;padding:18px 18px 8px;margin:12px 0 28px}.offv p{margin:0 0 10px}.offv td:last-child,.offv th:last-child{text-align:right;white-space:nowrap}.offv table{min-width:0}@media print{body.offv-print>*:not(#main),body.offv-print .doc>*:not(.offv-nu),body.offv-print .offv-k{display:none!important}body.offv-print .offv-nu{border:0;padding:0}}</style>
<h3>Painting quote example</h3>
<div class="offv">
<p><strong>Quote 2027-014</strong> · January 11, 2027 · valid until February 10, 2027<br>For: Ms. Davis, exterior painting</p>
<p>Thank you for your request. We will paint eight window frames and the front door, including preparation and cleanup.</p>
<div class="tabel"><table><thead><tr><th>Item</th><th>Description</th><th>Amount</th></tr></thead><tbody>
<tr><td>1</td><td>Sanding, cleaning and filling, 14 hours × $55</td><td>$770.00</td></tr>
<tr><td>2</td><td>Primer and two finish coats, 26 hours × $55</td><td>$1,430.00</td></tr>
<tr><td>3</td><td>Masking and cleanup, 4 hours × $55</td><td>$220.00</td></tr>
<tr><td>4</td><td>Paint, primer and filler</td><td>$385.00</td></tr>
<tr><td></td><td><strong>Total before tax</strong></td><td><strong>$2,805.00</strong></td></tr>
</tbody></table></div>
<p>Not included: repairing rotten wood. If we find any, we talk to you first. Schedule: four to five working days, from April. Payment: within 14 days of completion.</p>
<p class="offv-k"><button type="button" class="btn ghost sm" data-offv="kopie">Copy for Word or email</button> <button type="button" class="btn ghost sm" data-offv="print">Print or save as PDF</button></p>
</div>
<h3>HVAC quote example</h3>
<div class="offv">
<p><strong>Quote 2027-022</strong> · January 11, 2027 · valid until February 10, 2027<br>For: Mr. Baker, mini split in the living room</p>
<p>Thank you for showing us around. We will supply and install one 12,000 BTU mini split, with the outdoor unit on the rear wall.</p>
<div class="tabel"><table><thead><tr><th>Item</th><th>Description</th><th>Amount</th></tr></thead><tbody>
<tr><td>1</td><td>Mini split 12,000 BTU, indoor and outdoor unit</td><td>$1,250.00</td></tr>
<tr><td>2</td><td>Installation materials: line set, brackets and cover</td><td>$290.00</td></tr>
<tr><td>3</td><td>Installation, 2 technicians × 6 hours × $85</td><td>$1,020.00</td></tr>
<tr><td>4</td><td>Dedicated electrical circuit</td><td>$320.00</td></tr>
<tr><td>5</td><td>Vacuum, testing and walkthrough</td><td>$140.00</td></tr>
<tr><td></td><td><strong>Total before tax</strong></td><td><strong>$3,020.00</strong></td></tr>
</tbody></table></div>
<p>Not included: painting and permits. Schedule: one working day. Payment: 30% on acceptance, 70% on completion.</p>
<p class="offv-k"><button type="button" class="btn ghost sm" data-offv="kopie">Copy for Word or email</button> <button type="button" class="btn ghost sm" data-offv="print">Print or save as PDF</button></p>
</div>
<h3>Office cleaning quote example</h3>
<div class="offv">
<p><strong>Quote 2027-031</strong> · January 11, 2027 · valid until February 10, 2027<br>For: accounting office, 2,400 sq ft, twice a week</p>
<p>Thank you for the tour. We will clean every Tuesday and Friday after 6 pm, 2.5 hours per visit.</p>
<div class="tabel"><table><thead><tr><th>Item</th><th>Description</th><th>Amount</th></tr></thead><tbody>
<tr><td>1</td><td>Cleaning, 5 hours a week × 52 weeks ÷ 12 × $38</td><td>$823.33</td></tr>
<tr><td>2</td><td>Cleaning supplies</td><td>$40.00</td></tr>
<tr><td>3</td><td>Windows inside and outside, once a month</td><td>$110.00</td></tr>
<tr><td></td><td><strong>Total per month before tax</strong></td><td><strong>$973.33</strong></td></tr>
</tbody></table></div>
<p>Not included: paper goods, soap and floor care. Start: February 1, 2027. Notice period: one month. Payment: monthly in arrears.</p>
<p class="offv-k"><button type="button" class="btn ghost sm" data-offv="kopie">Copy for Word or email</button> <button type="button" class="btn ghost sm" data-offv="print">Print or save as PDF</button></p>
</div>
<script>document.addEventListener("click",function(e){var b=e.target.closest("[data-offv]");if(!b)return;var v=b.closest(".offv");if(b.dataset.offv==="print"){v.classList.add("offv-nu");document.body.classList.add("offv-print");window.addEventListener("afterprint",function(){v.classList.remove("offv-nu");document.body.classList.remove("offv-print")},{once:true});window.print();return}var k=v.querySelector(".offv-k"),s=getSelection(),r=document.createRange();r.setStart(v,0);r.setEndBefore(k);s.removeAllRanges();s.addRange(r);var ok=document.execCommand("copy");s.removeAllRanges();if(ok){var t=b.textContent;b.textContent="Copied";setTimeout(function(){b.textContent=t},2000)}});</script>
<p>Add the sales tax or VAT that applies where you work as a separate line below the total.</p>
<h2>Line items per trade</h2>
<div class="tabel"><table><thead><tr><th>Trade</th><th>Typical line items</th></tr></thead><tbody>
<tr><td>Painting</td><td>Prep and sanding, caulking, primer, finish coats per sq ft or per window, scaffolding</td></tr>
<tr><td>Landscaping</td><td>Design, groundwork, paving per sq ft, planting, green waste removal</td></tr>
<tr><td>Roofing</td><td>Tear-off, underlayment, shingles per square, flashing, disposal</td></tr>
<tr><td>Cleaning</td><td>Hours per visit, frequency, supplies, windows as a separate item</td></tr>
<tr><td>Service business</td><td>Hourly rate or fixed price per part, travel, extra work at hourly rate</td></tr>
</tbody></table></div>
<h2>Writing quotes in minutes</h2>''')
_t['faq'].insert(0, ('Is this quote template free?', 'Yes. Copy the template on this page into Word, Google Docs or your email and fill in your details.'))

_a = _EN['/en/answering-service-for-small-business/']
_a.update(
 title='AI answering service for small business | ToolMatch',
 desc='AI answering service for small businesses, including after hours: answers with your business name, takes the message and emails you. $99.95 a month.',
 crumb='AI answering service',
 h1='AI answering service for small business, day and night',
 answer='An AI answering service picks up when you can’t, also after hours. It answers with your business name, handles common questions, takes the caller’s name, number and request, and emails you a summary right away. With ToolMatch it costs $99.95 per month with 300 call minutes and no per-call fees. You keep your own number.')
_a['inhoud'] = _a['inhoud'].replace('<h2>What it does</h2>', '''<h2>After-hours answering service</h2>
<p>Most missed calls happen in the evening, on weekends and when you are on a job. An after-hours answering service makes sure an urgent caller gets an answer and you get the details at once. It works for HVAC and plumbing emergencies, property management, law firms and any business that cannot pick up around the clock.</p>
<h2>What it does</h2>''').replace('Prices excl. sales tax/VAT; EU customers pay in euros.', 'Traditional answering services often charge around a dollar a minute or more. Prices excl. sales tax/VAT; EU customers pay in euros.')
_a['faq'].insert(1, ('Does it work as an after-hours answering service?', 'Yes. It answers 24/7, so you can forward calls only after hours, only when you are busy, or all the time.'))

_v = _EN['/en/virtual-receptionist/']
_v.update(
 title='AI virtual receptionist service, 24/7 | ToolMatch',
 desc='An AI virtual receptionist service for small businesses: answers 24/7 with your business name, takes messages and emails you. $99.95 a month.',
 h1='AI virtual receptionist service that answers day and night',
 answer='A virtual receptionist service answers your phone and passes on the message. The AI virtual receptionist from ToolMatch does it around the clock, weekends included: it answers with your business name, handles common questions, notes who called and why, and emails you right away. Fixed price: $99.95 a month with 300 call minutes. You keep your own number.')
_v['inhoud'] = _v['inhoud'].replace('<h2>What does it cost?</h2>', '''<h2>Who uses a virtual receptionist?</h2>
<p>Real estate agents on viewings, contractors on site, salons with their hands full, law and notary offices, and offices without a front desk. Anyone who loses business when the phone rings out.</p>
<h2>What does it cost?</h2>''')

_f = _EN['/en/call-forwarding/']
_f.update(
 title='Call forwarding: iPhone, Android, Verizon | ToolMatch',
 desc='How to set up call forwarding on iPhone and Android, Verizon, AT&T and T-Mobile codes, and how to turn call forwarding off again.',
 h1='Call forwarding: iPhone, Android, Verizon and how to turn it off',
 answer='Call forwarding sends incoming calls to another number, always or only when you do not answer, are busy or unreachable. On an iPhone, go to Settings, Phone, Call Forwarding. On most GSM networks (AT&T, T-Mobile, the UK and Europe) dial **61*number# for no answer and ##002# to turn all forwarding off. On Verizon, dial *72 plus the number to forward all calls, *71 for busy or no answer, and *73 to turn it off.')
_f['inhoud'] = _f['inhoud'].replace('<h2>On an iPhone</h2>', '''<h2>What is call forwarding?</h2>
<p>Call forwarding is a carrier feature that redirects incoming calls to another number. Conditional forwarding only kicks in when you do not answer, are on another call or have no signal, which is ideal for sending missed calls to a receptionist instead of voicemail.</p>
<h2>Verizon call forwarding</h2>
<div class="tabel"><table><thead><tr><th>What</th><th>Dial</th></tr></thead><tbody>
<tr><td>Forward all calls</td><td>*72 + 10-digit number</td></tr>
<tr><td>Forward when busy or no answer</td><td>*71 + 10-digit number</td></tr>
<tr><td>Turn call forwarding off</td><td>*73</td></tr>
</tbody></table></div>
<p>On AT&amp;T and T-Mobile, use the GSM codes above with the full number including +1.</p>
<h2>Call forwarding on iPhone</h2>''').replace('<h2>On Samsung and other Android phones</h2>', '<h2>Call forwarding on Android and Samsung</h2>').replace('<h2>Where to forward to</h2>', '''<h2>How to turn off call forwarding</h2>
<p>On GSM networks dial ##002#. On Verizon dial *73. On an iPhone you can also switch Call Forwarding off in Settings, Phone. On Android, open the Phone app settings, Call forwarding, and disable each option.</p>
<h2>Where to forward to</h2>''')
_f['faq'] = [('How do I turn off call forwarding?', 'Dial ##002# on GSM networks (AT&T, T-Mobile, UK, Europe) or *73 on Verizon. On an iPhone you can also switch it off in Settings, Phone, Call Forwarding.'),
             ('How do I forward calls on no answer?', 'On GSM networks dial **61*number#. On Verizon dial *71 plus the number.'),
             ('Can I forward only some calls on an iPhone?', 'Not with the switch in Settings, which forwards all calls. Use the carrier codes for no answer or busy.'),
             ('Does call forwarding cost money?', 'That depends on your plan. Many carriers count a forwarded call as a call from your number.')]
