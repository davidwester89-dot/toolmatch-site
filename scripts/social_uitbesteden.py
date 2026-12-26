# -*- coding: utf-8 -*-
"""Social media als dienst, NL /social-media-uitbesteden/ + EN /en/social-media-packages/ (Dave 26-12-2026: "Ja, als test").
Zoekvolume Ahrefs keyword generator 26-12: NL 'social media uitbesteden' >1000 (Easy), 'social media beheer', '... uitbesteden', '... kosten',
'social media uitbesteden pakketten' en 'social media laten beheren' >100 (Easy), 'contentkalender' >1000 (Easy);
'social media beheer pakketten', 'contentkalender maken' en 'social media manager inhuren' >100 (Easy);
VS 'social media packages (for small business)', 'pricing social media packages', 'social media management for small business',
'how much does social media management cost' >100. Koppen en FAQ-vragen volgen deze zoekvragen.
Eén prijs: 79 per maand. Bewust niet op /prijzen/, niet in het menu en niet in koude mails.
Draai vanuit de repo-root: python3 scripts/social_uitbesteden.py"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koopwoord_paginas as kp  # noqa: E402

ISO, DNL, DEN = '2026-12-26', '26 december 2026', '26 December 2026'
CSS = '''<style>
/* De actiebalk gaat over websites: hier weg, anders lijkt social media 3 maanden gratis */
.s27-balk{display:none}
.su h1,.su h2{hyphens:manual!important}
.doc.su>*{max-width:760px;margin-left:auto;margin-right:auto}
.su-feit{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:22px auto}
.su-feit div{background:#fff;border:1px solid var(--line2);border-radius:14px;padding:16px}
.su-feit b{display:block;font:400 22px/1.2 "Archivo Black",sans-serif;color:var(--txt)}.su-feit span{font-size:14px;color:var(--mut)}
.su-posts{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px auto;align-items:start}
.su-post{background:#fff;border:1px solid var(--line2);border-radius:14px;padding:14px;margin:0}
.su-post .ph{display:flex;gap:10px;align-items:center;margin-bottom:10px}.su-post .ph i{width:36px;height:36px;border-radius:50%;background:#2b6cb0;color:#fff;display:grid;place-items:center;font:800 15px Inter,sans-serif;flex:none}
.su-post .ph b{display:block;font-size:14px;line-height:1.3;color:var(--txt)}.su-post .ph span{font-size:12.5px;color:var(--mut)}
.su-beeld{position:relative;overflow:hidden;aspect-ratio:4/3;border-radius:10px;background:#2b6cb0;color:#fff;display:flex;flex-direction:column;justify-content:space-between;padding:16px;margin-bottom:10px}
.su-beeld svg{position:absolute;inset:0;width:100%;height:100%}.su-beeld b,.su-beeld span{position:relative}.su-beeld b{font:400 22px/1.15 "Archivo Black",sans-serif}.su-beeld span{font-size:13px}
.su-post p{font-size:15px;line-height:1.5;margin:0 0 8px}.su-post p:last-child{margin:0}.su-post .tag{color:#1d4f91;font-size:15px}
.su .lpform{position:static;max-width:760px;margin:20px auto 30px}
.su .lpform label{font-size:14px;color:var(--txt);display:block;margin-bottom:5px}.su .lpform input:not([type=checkbox]){min-height:46px;font-size:16px}.su .lpform textarea{font-size:16px}
.su-2{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}
@media(max-width:700px){.su .tabel table{min-width:0;font-size:14px}.su .tabel th,.su .tabel td{padding-left:6px;padding-right:6px}.su-feit{gap:8px}.su-feit div{padding:12px 10px}.su-feit b{font-size:16px}.su-feit span{font-size:13px;line-height:1.35;display:block}.su-2,.su-posts{grid-template-columns:1fr}}
</style>'''


# Tekeningen in de voorbeeldberichten: een verfroller en drie kleurstalen
ROLLER = '<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path d="M150 300V178h150v122z" fill="#7fb2e6"/><rect x="138" y="138" width="174" height="46" rx="12" fill="#f4f7fb"/><path d="M312 161h28v52h-62v24" fill="none" stroke="#16365c" stroke-width="8" stroke-linejoin="round"/><rect x="267" y="236" width="22" height="80" rx="9" fill="#f2b84b"/></svg>'
STALEN = '<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g transform="rotate(-9 200 210)"><rect x="92" y="112" width="66" height="128" rx="8" fill="#f4f7fb"/><rect x="92" y="112" width="66" height="88" rx="8" fill="#f2b84b"/><rect x="172" y="112" width="66" height="128" rx="8" fill="#f4f7fb"/><rect x="172" y="112" width="66" height="88" rx="8" fill="#7fb2e6"/><rect x="252" y="112" width="66" height="128" rx="8" fill="#f4f7fb"/><rect x="252" y="112" width="66" height="88" rx="8" fill="#8cc49a"/></g></svg>'


def post(kanaal, beeld, regels, naam):
    b = '<div class="su-beeld">%s<b>%s</b><span>%s</span></div>' % (ROLLER if kanaal == 'Facebook' else STALEN, beeld, naam)
    return '<div class="su-post"><div class="ph"><i>V</i><div><b>%s</b><span>%s</span></div></div>%s%s</div>' % (naam, kanaal, b, ''.join('<p>%s</p>' % r for r in regels))


NL = dict(
 lang='nl', pad='/social-media-uitbesteden/', alt='/en/social-media-packages/', auteur='Maarten Schouten',
 title='Social media uitbesteden: €79 per maand | ToolMatch',
 desc='Social media uitbesteden voor een vaste prijs: elke maand 8 berichten voor Instagram en Facebook, met tekst en beeld. €79 per maand, maandelijks opzegbaar.',
 crumb='Social media uitbesteden', h1='Social media uitbesteden voor € 79 per maand',
 answer='Wij maken elke maand 8 berichten voor je Instagram en Facebook, met tekst en beeld in jouw stijl. Je krijgt ze in één overzicht: de contentkalender. Jij keurt ze goed en plaatst ze. Je ziet eerst gratis twee berichten voor jouw bedrijf.',
 inhoud='''<h2>Wat krijg je elke maand?</h2>
<ul><li><strong>8 berichten.</strong> Twee per week, uitgeschreven voor Instagram en voor Facebook.</li><li><strong>Een beeld bij elk bericht.</strong> In je eigen kleuren, met je eigen foto’s als je die aanlevert.</li><li><strong>Een contentkalender.</strong> Per bericht staan de dag, de tijd en het doel erbij.</li><li><strong>Eén correctieronde.</strong> Je geeft door wat anders moet en wij passen het aan.</li></ul>
<h2>Voorbeeld van een contentkalender</h2>
<p>Zo kan een maand eruitzien. Het schildersbedrijf in dit voorbeeld is verzonnen.</p>
<div class="tabel"><table><thead><tr><th>Wanneer</th><th>Bericht</th><th>Doel</th></tr></thead><tbody>
<tr><td>Di 5 jan, 18:00</td><td>Binnen schilderen in de winter</td><td>Aanvragen</td></tr>
<tr><td>Do 7 jan, 09:00</td><td>Voor en na: een trapgat</td><td>Vertrouwen</td></tr>
<tr><td>Di 12 jan, 18:00</td><td>Mat of zijdeglans?</td><td>Bewaren</td></tr>
<tr><td>Do 14 jan, 09:00</td><td>Wie komt er bij je thuis?</td><td>Kennismaken</td></tr>
<tr><td>Di 19 jan, 18:00</td><td>Vocht achter de verf herkennen</td><td>Bewaren</td></tr>
<tr><td>Do 21 jan, 09:00</td><td>Een dag op de klus</td><td>Kennismaken</td></tr>
<tr><td>Di 26 jan, 18:00</td><td>Wanneer plan je buitenwerk?</td><td>Aanvragen</td></tr>
<tr><td>Do 28 jan, 09:00</td><td>Vraag van een klant beantwoord</td><td>Reacties</td></tr>
</tbody></table></div>
<p>Elk bericht krijgt per kanaal een eigen tekst. Dit is het eerste bericht:</p>
<div class="su-posts">''' + post('Facebook', 'Binnen schilderen kan ook in januari', ['Buiten is het te koud om te schilderen. Binnen niet.', 'We werken met verf die weinig ruikt, dus je kunt gewoon thuis blijven. We dekken alles af en ruimen aan het eind van de dag op.', 'Welke kamer wil jij aanpakken? Stuur ons een foto, dan denken we mee.'], 'Schildersbedrijf Visser') + post('Instagram', 'Welke kamer eerst?', ['Januari is een goede maand om binnen te schilderen.', 'Slaapkamer, gang of trapgat? Zet in de reacties welke kamer bij jou als eerste aan de beurt is.', '<span class="tag">#schilder #binnenschilderwerk #interieur</span>'], 'Schildersbedrijf Visser') + '''</div>
<h2>Hoe werkt social media uitbesteden bij ons?</h2>
<ol class="stappen"><li><strong>Je vraagt twee berichten aan.</strong> We bekijken je website en maken ze binnen 48 uur. Dat is gratis.</li><li><strong>Bevalt het, dan start je.</strong> Je betaalt per maand vooruit via een betaallink.</li><li><strong>Je krijgt je kalender.</strong> De eerste maand staat binnen 5 werkdagen klaar.</li><li><strong>Jij keurt goed en plaatst.</strong> Met de gratis planner van Meta zet je alle berichten in één keer klaar.</li></ol>''',
 na='''<h2>Wat kost social media uitbesteden?</h2>
<p>Dat hangt vooral af van wie het doet en wat erbij zit. Een bureau doet meer: het plaatst vaak zelf, beantwoordt reacties en maakt een strategie. Wij maken alleen de berichten. Daarom kan het voor een lager bedrag.</p>
<div class="tabel"><table><thead><tr><th>Wie</th><th>Per maand</th><th>Berichten</th></tr></thead><tbody>
<tr><td>ToolMatch</td><td>€79</td><td>8</td></tr>
<tr><td>Freelancer, instap</td><td>€300 tot €750</td><td>8 tot 12</td></tr>
<tr><td>Bureau, basispakket</td><td>€500 tot €1.500</td><td>8 tot 12</td></tr>
</tbody></table></div>
<p>De bedragen voor freelancers en bureaus komen van <a href="https://searchlab.nl/kosten/wat-kost-social-media-marketing-uitbesteden" target="_blank" rel="noopener">Searchlab</a>. Onze prijs is exclusief btw.</p>
<h2>Social media beheer uitbesteden: wat doen we wel en niet?</h2>
<p>We bedenken de onderwerpen, schrijven de teksten, maken de beelden en zetten alles in een kalender. We plaatsen de berichten niet voor je en we beantwoorden geen reacties. Ook advertenties en filmen horen er niet bij. Zoek je iemand voor het complete social media beheer, dan ben je bij een freelancer of bureau beter af.</p>
<h2>Social media manager inhuren of zelf doen?</h2>
<p>Een social media manager inhuren past bij je als je elke dag wilt plaatsen en iemand zoekt die ook met je volgers praat. Zelf doen is gratis en kan prima als je er elke week tijd voor maakt. Lukt dat al maanden niet, dan helpt een vaste kalender.</p>
<h2>Contentkalender maken: zo doe je het zelf</h2>
<ol class="stappen"><li><strong>Kies drie of vier thema’s.</strong> Bijvoorbeeld je werk, tips, je team en vragen van klanten.</li><li><strong>Zet vaste dagen vast.</strong> Twee per week is genoeg. Liever dat elke week dan een week lang elke dag.</li><li><strong>Maak een tabel.</strong> In Excel of Google Sheets, met kolommen voor dag, tijd, kanaal, thema, tekst en beeld.</li><li><strong>Vul een maand vooruit.</strong> Schrijf alle teksten in één keer en plan ze daarna in.</li></ol>
<p>Weet je niet wat je moet schrijven? Met onze <a href="/social-media-posts-maken/">gratis postmaker</a> zie je in een halve minuut drie berichten over je eigen onderwerp.</p>''',
 faq=[('Welke pakketten zijn er om social media uit te besteden?', 'Bij ons is er één pakket: 8 berichten per maand voor Instagram en Facebook, met tekst, beeld en een contentkalender, voor € 79 per maand excl. btw. Freelancers en bureaus werken vaak met pakketten vanaf 8 tot 12 berichten per maand.'),
      ('Wat kost social media beheer per maand?', 'Volgens Searchlab betaal je een freelancer € 300 tot € 750 per maand voor een instappakket en een bureau € 500 tot € 1.500. Bij ons kost het € 79 per maand, omdat we alleen de berichten maken en jij ze zelf plaatst.'),
      ('Zit ik aan een contract vast?', 'Nee. Je betaalt per maand en kunt elke maand opzeggen per e-mail. Het stopt aan het einde van de maand die je hebt betaald.'),
      ('Moet ik een website van ToolMatch hebben?', 'Nee. Je kunt dit los nemen. De prijs is hetzelfde als je ook een website bij ons hebt.'),
      ('Plaatsen jullie de berichten ook?', 'Nee, dat doe je zelf. In Meta Business Suite plan je berichten voor Instagram en Facebook gratis vooruit. Je hoeft ons dus geen toegang tot je accounts te geven.'),
      ('Gebruiken jullie AI?', 'Ja, AI helpt bij het schrijven. We lezen elk bericht na en verzinnen geen acties, prijzen of klantverhalen. Jij keurt alles goed voordat het online gaat.'),
      ('Waar halen jullie de onderwerpen vandaan?', 'Van je website en uit wat je ons doorgeeft, zoals een klus, een nieuwe collega of een vraag die klanten vaak stellen. Eén mail per maand is genoeg.'),
      ('Krijg ik hier meer klanten door?', 'Dat kunnen we niet beloven. Met vaste berichten zien mensen dat je bedrijf actief is en wat je maakt. Hoeveel aanvragen dat oplevert, verschilt per bedrijf.')],
 meer=[('/social-media-posts-maken/', 'Gratis social media posts maken'), ('/google-bedrijfsprofiel/', 'Google Bedrijfsprofiel'), ('/website-check/', 'Gratis website check'), ('/website-laten-maken/', 'Website laten maken'), ('/voicemail-inspreken/', 'Voicemail inspreken'), ('/telefoonservice-voor-bedrijven/', 'Telefoonservice voor bedrijven')])

EN = dict(
 lang='en', pad='/en/social-media-packages/', alt='/social-media-uitbesteden/', auteur='Eva Dijkstra',
 title='Social media packages for small business: $79 a month',
 desc='One social media package for small businesses: 8 posts a month for Instagram and Facebook, with copy and images. $79 a month, cancel any month.',
 crumb='Social media packages', h1='Social media package for small businesses: $79 a month',
 answer='Every month we create 8 posts for your Instagram and Facebook, with copy and images in your style. You get them in one overview: the content calendar. You approve and publish them. First you see two posts for your business, for free.',
 inhoud='''<h2>What’s in the social media package?</h2>
<ul><li><strong>8 posts a month.</strong> Two a week, written for Instagram and for Facebook.</li><li><strong>An image with every post.</strong> In your own colors, with your own photos if you send them.</li><li><strong>A content calendar.</strong> With the day, time and goal of each post.</li><li><strong>One round of changes.</strong> Tell us what should be different and we adjust it.</li></ul>
<h2>Sample content calendar</h2>
<p>This is what a month can look like. The painting company in this example is fictional.</p>
<div class="tabel"><table><thead><tr><th>When</th><th>Post</th><th>Goal</th></tr></thead><tbody>
<tr><td>Tue, Jan 5, 6 pm</td><td>Painting indoors in winter</td><td>Inquiries</td></tr>
<tr><td>Thu, Jan 7, 9 am</td><td>Before and after: a stairwell</td><td>Trust</td></tr>
<tr><td>Tue, Jan 12, 6 pm</td><td>Matte or satin?</td><td>Saves</td></tr>
<tr><td>Thu, Jan 14, 9 am</td><td>Who comes to your home?</td><td>Introduction</td></tr>
<tr><td>Tue, Jan 19, 6 pm</td><td>How to spot moisture behind paint</td><td>Saves</td></tr>
<tr><td>Thu, Jan 21, 9 am</td><td>A day on the job</td><td>Introduction</td></tr>
<tr><td>Tue, Jan 26, 6 pm</td><td>When to plan exterior work</td><td>Inquiries</td></tr>
<tr><td>Thu, Jan 28, 9 am</td><td>A customer question answered</td><td>Comments</td></tr>
</tbody></table></div>
<p>Each post gets its own copy per channel. This is the first one:</p>
<div class="su-posts">''' + post('Facebook', 'You can paint indoors in January', ['It’s too cold to paint outside. Inside is fine.', 'We use low-odor paint, so you can stay at home while we work. We cover everything and clean up at the end of the day.', 'Which room would you start with? Send us a photo and we’ll think along.'], 'Visser Painting') + post('Instagram', 'Which room first?', ['January is a good month to paint indoors.', 'Bedroom, hallway or stairwell? Tell us in the comments which room is first in line at your place.', '<span class="tag">#painter #interiorpainting #homeimprovement</span>'], 'Visser Painting') + '''</div>
<h2>How does it work?</h2>
<ol class="stappen"><li><strong>You request two posts.</strong> We look at your website and create them within 48 hours. That’s free.</li><li><strong>If you like them, you start.</strong> You pay monthly in advance through a payment link.</li><li><strong>You get your calendar.</strong> The first month is ready within 5 working days.</li><li><strong>You approve and publish.</strong> With Meta’s free planner you schedule all posts in one go.</li></ol>''',
 na='''<h2>How much does social media management cost?</h2>
<p>It mainly depends on who does the work and what’s included. An agency does more: it often publishes for you, answers comments and builds a strategy. We only create the posts, so the price can be lower.</p>
<div class="tabel"><table><thead><tr><th>Who</th><th>Per month</th></tr></thead><tbody>
<tr><td>ToolMatch, 8 posts</td><td>$79</td></tr>
<tr><td>Freelancer</td><td>$500 to $3,000</td></tr>
<tr><td>Agency</td><td>$2,000 to $10,000 or more</td></tr>
</tbody></table></div>
<p>The freelancer and agency prices come from <a href="https://sproutsocial.com/insights/social-media-packages-small-business/" target="_blank" rel="noopener">Sprout Social</a>. Our price excludes tax.</p>
<h2>Social media management for small business: what we do and don’t do</h2>
<p>We come up with topics, write the copy, create the images and put everything in a calendar. We don’t publish the posts for you and we don’t answer comments. Ads and filming aren’t included either. If you want full social media management for your small business, a freelancer or agency is a better fit.</p>
<h2>How to make a content calendar yourself</h2>
<ol class="stappen"><li><strong>Pick three or four themes.</strong> For example your work, tips, your team and customer questions.</li><li><strong>Choose fixed days.</strong> Two a week is enough. Better every week than every day for one week.</li><li><strong>Make a table.</strong> In Excel or Google Sheets, with columns for day, time, channel, theme, copy and image.</li><li><strong>Fill a month ahead.</strong> Write all the copy in one go, then schedule it.</li></ol>
<p>Not sure what to write? Our <a href="/en/social-media-posts-with-ai/">free post maker</a> shows you three posts about your own topic in half a minute.</p>''',
 faq=[('Which social media packages do you offer?', 'One package: 8 posts a month for Instagram and Facebook, with copy, images and a content calendar, for $79 a month excluding tax.'),
      ('What is the usual pricing for social media packages?', 'According to Sprout Social, freelancers charge $500 to $3,000 a month and agencies $2,000 to $10,000 or more. Ours is $79 a month because we only create the posts and you publish them yourself.'),
      ('Is there a contract?', 'No. You pay per month and can cancel any month by email. It stops at the end of the month you’ve paid for.'),
      ('Do I need a website from ToolMatch?', 'No. You can take this on its own. The price is the same if you also have a website with us.'),
      ('Do you publish the posts too?', 'No, you do that yourself. In Meta Business Suite you can schedule posts for Instagram and Facebook for free. That way you don’t have to give us access to your accounts.'),
      ('Do you use AI?', 'Yes, AI helps with the writing. We read every post and never make up promotions, prices or customer stories. You approve everything before it goes online.'),
      ('Where do the topics come from?', 'From your website and from what you tell us, such as a job, a new colleague or a question customers often ask. One email a month is enough.'),
      ('Will this get me more customers?', 'We can’t promise that. Regular posts show people that your business is active and what you make. How many inquiries that brings differs per business.')],
 meer=[('/en/social-media-posts-with-ai/', 'Free social media posts with AI'), ('/en/google-business-profile-setup/', 'Google Business Profile setup'), ('/en/website-grader/', 'Free website grader'), ('/en/website-for-small-business/', 'Small business website design'), ('/en/professional-voicemail-greeting/', 'Professional voicemail greeting')])

# Eigen adres en wensen samen in het veld taak; app.js verstuurt het formulier.
JS = '''<script>
(function(){var f=document.getElementById("form"),g=0;if(!f)return;
f.addEventListener("formdata",function(e){var d=e.formData,s=String(d.get("site")||"").trim(),t=String(d.get("taak")||"").trim();d.delete("site");d.set("taak",[s&&"Website: "+s,t].filter(Boolean).join("\\n")||"-")});
f.addEventListener("submit",function(){if(!f.checkValidity()){var x=f.querySelector("input:invalid,textarea:invalid");if(x)x.focus()}});
f.addEventListener("input",function(){if(g)return;g=1;if(window.ktStap)window.ktStap("social-start")})})();
</script>'''


def formulier(nl):
    t = lambda a, b: a if nl else b
    return f'''<form class="formbox lpform" id="form" novalidate data-dank="{t('Dank je! Je krijgt binnen 48 uur twee berichten voor jouw bedrijf.', 'Thank you! You’ll get two posts for your business within 48 hours.')}">
  <p class="lpkop" id="{t('aanvragen', 'request')}">{t('Zie eerst twee berichten voor jouw bedrijf', 'See two posts for your business first')}</p>
  <p>{t('Gratis, en je zit nergens aan vast.', 'Free, with no obligation.')}</p>
  <div class="su-2"><div class="f"><label for="naam">{t('Naam', 'Name')} *</label><input id="naam" name="naam" required maxlength="110" autocomplete="name"></div>
  <div class="f"><label for="bedrijf">{t('Bedrijf', 'Company')} *</label><input id="bedrijf" name="bedrijf" required maxlength="150" autocomplete="organization"></div>
  <div class="f"><label for="email">{t('E-mail', 'Email')} *</label><input id="email" name="email" type="email" required maxlength="150" autocomplete="email"></div>
  <div class="f"><label for="site">{t('Website, Instagram of Facebook', 'Website, Instagram or Facebook')} *</label><input id="site" name="site" required maxlength="150" inputmode="url" autocapitalize="none" placeholder="{t('jouwbedrijf.nl', 'yourcompany.com')}"></div></div>
  <div class="f"><label for="taak">{t('Waar mag een bericht over gaan?', 'What could a post be about?')}</label><textarea id="taak" name="taak" rows="2" maxlength="800" placeholder="{t('Bijv. een klus die net klaar is', 'E.g. a job you just finished')}"></textarea></div>
  <input type="hidden" id="branche" name="branche" value="Anders"><input type="hidden" id="pakket" name="pakket" value="Social media">
  <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
  <div class="f chk"><input id="ok" type="checkbox" required><label for="ok" style="margin:0">{t('Akkoord met de <a href="/privacy.html">privacyverklaring</a>', 'I agree to the <a href="/privacy.html">privacy statement</a>')}</label></div>
  <button class="btn" type="submit">{t('Vraag twee berichten aan', 'Request two posts')}</button>
  <p class="msg" id="msg" role="status"></p>
</form>'''


def bouw(p):
    nl = p['lang'] == 'nl'
    t = lambda a, b: a if nl else b
    url, alt = 'https://toolmatch.nl' + p['pad'], 'https://toolmatch.nl' + p['alt']
    h = kp.head(dict(p, datum=ISO), p['lang'], url, alt).replace('"datePublished": "2026-12-20"', '"datePublished": "%s"' % ISO)
    dienst = {"@type": "Service", "name": p['crumb'], "url": url, "description": p['desc'], "areaServed": t('NL', 'Worldwide'),
              "provider": {"@type": "Organization", "name": "ToolMatch", "url": "https://toolmatch.nl/"},
              "offers": {"@type": "Offer", "price": "79", "priceCurrency": t('EUR', 'USD'), "url": url,
                         "priceSpecification": {"@type": "UnitPriceSpecification", "price": "79", "priceCurrency": t('EUR', 'USD'), "unitText": t('maand', 'month'), "valueAddedTaxIncluded": False}}}
    assert h.count('"@graph": [') == 1
    h = h.replace('"@graph": [', '"@graph": [' + json.dumps(dienst, ensure_ascii=False) + ', ').replace('</head>', CSS + '\n</head>')
    tpl = t('offertes-automatiseren-met-ai/index.html', 'en/automate-quotes-with-ai/index.html')
    anker = t('aanvragen', 'request')
    knop = t('Vraag twee berichten aan', 'Request two posts')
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
  <div class="su-feit"><div><b>{t('€79', '$79')}</b><span>{t('per maand, excl. btw', 'per month, excluding tax')}</span></div><div><b>{t('8 berichten', '8 posts')}</b><span>{t('per maand, met beeld', 'per month, with images')}</span></div><div><b>{t('Per maand', 'Monthly')}</b><span>{t('opzegbaar', 'cancel any month')}</span></div></div>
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
