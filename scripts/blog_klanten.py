# -*- coding: utf-8 -*-
"""Blog meer klanten aantrekken (NL) + how to get more customers (EN), woensdagblog 30-12-2026.
Zoekvolume Ahrefs keyword generator: NL 'meer klanten aantrekken' en 'hoe krijg je meer klanten' elk >100/mnd, Easy (28-12);
VS 'how to get more customers' >100/mnd, Easy (30-12). Hoofdpagina voor dit onderwerp; /leadgeneratie/ houdt 'leads' en b2b-lijsten.
Alle cijfers in de rekentabel zijn een voorbeeld en staan er ook zo. Draai vanuit de repo-root:
python3 scripts/blog_klanten.py && python3 scripts/oplossingen.py"""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koopwoord_paginas as kp  # noqa: E402
from blog_chatgpt import bron, voorbeeld  # noqa: E402

ISO = '2026-12-30'
GOOGLE = 'https://support.google.com/business/answer/7091?hl='
KVK = 'https://www.kvk.nl/marketing/klantvertrouwen-krijgen-van-reviews-tot-persoonlijk-contact/'


def blok(lang):
    return voorbeeld(lang).replace('-chatgpt"', '-klanten"')


NL = dict(
 lang='nl', pad='/meer-klanten-aantrekken/', alt='/en/how-to-get-more-customers/', auteur='Maarten Schouten', zonderform=True, datum=ISO, voordelen=[],
 title='Meer klanten aantrekken: 7 stappen voor ondernemers',
 desc='Meer klanten aantrekken begint bij de klanten die je nu misloopt. Zie waar het misgaat, met 7 stappen, een rekenvoorbeeld en een tekst voor je offerte.',
 crumb='Meer klanten aantrekken',
 h1='Meer klanten aantrekken: 7 stappen die je zelf kunt zetten',
 answer='Meer klanten aantrekken doe je door gevonden te worden op je vak en plaats, je werk te laten zien en snel te antwoorden. Kijk eerst waar je nu mensen kwijtraakt: in Google, op je website of na je offerte. Begin daar, want zo haal je meer uit de bezoekers die je al hebt.',
 topknoppen='<a class="btn" href="#voorbeeld">Bekijk gratis je nieuwe website</a>',
 inhoud=f'''<h2>Waar loop je nu klanten mis?</h2>
<p>Een klant zoekt je, bekijkt je, neemt contact op en zegt ja. Op elk van die momenten kan hij afhaken. Zoek je eigen situatie op in de tabel, dan weet je met welke stap je begint.</p>
<div class="tabel"><table><thead><tr><th>Wat je merkt</th><th>Waar het misgaat</th><th>Begin met</th></tr></thead><tbody>
<tr><td>Klanten komen alleen via bekenden</td><td>Wie jou nog niet kent, vindt je niet</td><td>Stap&nbsp;1&nbsp;en&nbsp;2</td></tr>
<tr><td>Wel bezoekers, bijna geen aanvragen</td><td>Je website overtuigt niet, of contact opnemen is lastig</td><td>Stap&nbsp;3&nbsp;en&nbsp;4</td></tr>
<tr><td>Wel aanvragen, weinig opdrachten</td><td>Je antwoordt laat of volgt je offerte niet op</td><td>Stap&nbsp;5&nbsp;en&nbsp;6</td></tr>
<tr><td>Tevreden klanten, maar je hoort er niets meer van</td><td>Je vraagt niet om een review of aanbeveling</td><td>Stap 7</td></tr>
</tbody></table></div>
<h2>Hoe krijg je meer klanten? De 7 stappen</h2>
<h3>1. Kies welke klant je erbij wilt</h3>
<p>Schrijf op welk werk je het liefst doet en waaraan je goed verdient. Een schilder die “alle schilderwerk” aanbiedt, lijkt op elke andere schilder. Een schilder die vooral trappenhuizen en kozijnen doet in en rond Amersfoort, blijft hangen. Zet dat werk bovenaan op je website en in je profielen.</p>
<h3>2. Word gevonden op je vak en je plaats</h3>
<p>Mensen zoeken op “kapper Zwolle” of “loodgieter in de buurt”. Je hebt twee dingen nodig om daar tussen te staan:</p>
<ul>
<li><strong>Een compleet Google Bedrijfsprofiel.</strong> {bron(GOOGLE + 'nl', 'Google')} kijkt naar drie dingen: hoe goed je bij de zoekvraag past, hoe ver je weg zit en hoe bekend je bent. Een betere plek op de kaart kun je niet kopen. Zo <a href="/google-bedrijfsprofiel/">maak je je profiel in 7 stappen</a>.</li>
<li><strong>Een website met een pagina per dienst.</strong> Noem het vak en de plaatsen waar je werkt in gewone taal. “Badkamer verbouwen in Leiden en omgeving” zegt meer dan “Onze diensten”.</li>
</ul>
<h3>3. Laat zien wat je kunt</h3>
<p>Een nieuwe klant weet nog niet of je goed bent. Eigen foto’s helpen: de situatie vooraf, het resultaat en één zin over wat je hebt gedaan. Zet er een paar reviews bij. Volgens de {bron(KVK, 'KVK')} lezen negen op de tien consumenten reviews voordat ze iets kopen.</p>
<p>Geef ook een idee van de prijs. Een vanafprijs of een voorbeeld als “deze tuin van 60 m² kostte zoveel” voorkomt dat iemand afhaakt omdat hij het niet durft te vragen.</p>
<h3>4. Maak contact opnemen makkelijk</h3>
<p>Pak je telefoon en doe alsof je klant bent. Kun je binnen een paar tellen bellen of een bericht sturen? Zet je nummer bovenaan, zodat het met één tik belt. Vraag in je formulier alleen wat je echt nodig hebt: naam, telefoon of e-mail en de vraag. De rest hoor je later wel.</p>
<h3>5. Antwoord dezelfde dag</h3>
<p>Wie een offerte aanvraagt, stuurt vaak meerdere bedrijven een bericht. Je hoeft niet meteen een prijs te geven. Laat wel weten dat je het gelezen hebt en wanneer je terugkomt:</p>
<div class="vm"><p>Hoi Marieke, bedankt voor je bericht over de badkamer. Ik kan donderdag of vrijdag langskomen om op te meten. Welke dag past jou? Heb je alvast een paar foto’s, stuur die dan gerust mee.</p></div>
<p>Sta je de hele dag bij klanten? Dan kan een <a href="/telefoonassistent/">telefoonassistent</a> opnemen en de vraag voor je noteren.</p>
<h3>6. Volg elke offerte op</h3>
<p>Geen antwoord betekent niet altijd nee. Je offerte kan ondergesneeuwd zijn, of er is nog een vraag. Stuur na een week één vriendelijk bericht:</p>
<div class="vm"><p>Hoi Marieke, vorige week stuurde ik je de offerte voor de badkamer. Heb je er nog vragen over, of wil je iets anders zien? Laat het gerust weten, ook als je voor een ander kiest.</p></div>
<p>Kost een offerte je een halve avond? Begin dan met een vaste opzet. Bekijk ons <a href="/offerte-voorbeeld/">voorbeeld van een offerte</a> per vak.</p>
<h3>7. Vraag tevreden klanten om hulp</h3>
<p>Doe dat op de dag dat je klaar bent, want dan is het resultaat nog vers. Vraag om een Google-review en stuur de link meteen mee. Zeg er ook bij dat je plek hebt voor nieuw werk: “Ken je iemand die ook met zijn tuin bezig is? Geef mijn nummer gerust door.”</p>
<h2>Wat levert het op? Een rekenvoorbeeld</h2>
<p>Stel, je website krijgt 200 bezoekers per maand. Vier daarvan vragen iets aan en de helft wordt klant. De getallen zijn verzonnen, dus vul je eigen aantallen in.</p>
<div class="tabel"><table><thead><tr><th>Situatie</th><th>Bezoekers</th><th>Aanvragen</th><th>Nieuwe klanten</th></tr></thead><tbody>
<tr><td>Nu</td><td>200</td><td>4</td><td>2</td></tr>
<tr><td>Twee keer zoveel bezoekers</td><td>400</td><td>8</td><td>4</td></tr>
<tr><td>Zelfde bezoekers, twee keer zoveel aanvragen</td><td>200</td><td>8</td><td>4</td></tr>
<tr><td>Zelfde aanvragen, vaker een ja</td><td>200</td><td>4</td><td>3</td></tr>
</tbody></table></div>
<p>Een website die beter overtuigt, kan dus evenveel doen als twee keer zoveel bezoekers. Daarom raden we aan om eerst je website en je opvolging op orde te brengen en pas daarna te adverteren. Anders betaal je voor bezoekers die weer weggaan.</p>
{blok('nl')}
<h2>Hoe weet je of je website klanten kost?</h2>
<p>Doe de <a href="/website-check/">gratis website check</a>. Je ziet binnen een halve minuut hoe je homepage scoort op telefoon, snelheid, veiligheid en Google. Laat hem daarna aan iemand zien die je bedrijf niet kent. Weet die na vijf seconden wat je doet, waar je werkt en hoe hij je bereikt? Dan zit de basis goed.</p>
<p>Zo niet, dan kun je hem zelf aanpassen of <a href="/website-laten-maken/">een nieuwe website laten maken</a>. Bij ToolMatch kost dat €49 per maand exclusief btw, met teksten, hosting en onderhoud.</p>
<h2>Meer klanten in je winkel, zaak of agenda</h2>
<p>De stappen zijn voor iedereen hetzelfde, maar wat het eerst telt, verschilt:</p>
<ul>
<li><strong>Winkel:</strong> houd je openingstijden in Google actueel, ook op feestdagen. Zet foto’s van je assortiment online, zodat mensen weten waarvoor ze langskomen.</li>
<li><strong>Restaurant of café:</strong> zorg dat je menukaart op een telefoon te lezen is en dat reserveren zonder bellen kan.</li>
<li><strong>Kapper, salon of praktijk:</strong> laat zien wanneer er plek is en wat een behandeling kost.</li>
<li><strong>Bouw en techniek:</strong> laat projecten zien met plaatsnaam en zeg eerlijk vanaf wanneer je weer tijd hebt.</li>
<li><strong>Zakelijke klanten:</strong> wacht niet alleen tot ze jou vinden. Maak een korte lijst met bedrijven die bij je passen en vertel per bedrijf waarom je contact opneemt. Een lijst laten maken kan ook, zie <a href="/leadgeneratie/">leadgeneratie</a>.</li>
</ul>
<h2>Begin deze week met drie dingen</h2>
<ol class="stappen">
<li><strong>Vraag het je laatste vijf klanten.</strong> Hoe hebben ze je gevonden en waarom kozen ze voor jou? Gebruik hun woorden op je website.</li>
<li><strong>Stuur open offertes een bericht.</strong> Kijk welke van de afgelopen maand nog geen antwoord hebben.</li>
<li><strong>Houd een lijstje bij.</strong> Noteer bij elke aanvraag hoe iemand bij je kwam en of het een opdracht werd. Na drie maanden zie je waar je tijd het beste heen gaat.</li>
</ol>''',
 faq=[('Hoe krijg ik meer klanten zonder budget?', 'Maak je Google Bedrijfsprofiel compleet, vraag tevreden klanten om een review en volg open offertes op. Dat kost alleen tijd. Pas daarna is geld uitgeven aan een website of advertenties logisch.'),
      ('Hoe krijg ik meer klanten in mijn winkel?', 'Zorg dat je openingstijden, adres en foto’s in Google kloppen en laat online zien wat je verkoopt. Zo weten mensen in de buurt waarvoor ze bij je kunnen langskomen.'),
      ('Hoe snel krijg ik meer klanten?', 'Offertes opvolgen en sneller antwoorden kan deze week al iets opleveren. Beter gevonden worden in Google duurt langer, vaak een paar maanden. Een vast aantal klanten kan niemand beloven.'),
      ('Werkt adverteren om klanten aan te trekken?', 'Dat kan, als je website bezoekers ook overtuigt. Begin met een klein bedrag, richt je op één dienst in je eigen regio en houd bij hoeveel aanvragen eruit komen.'),
      ('Heb ik een website nodig om klanten te krijgen?', 'Niet altijd. Heb je genoeg werk via bekenden, dan kun je zonder. Wil je klanten die je nog niet kennen, dan is een website de plek waar ze je werk, prijzen en reviews kunnen bekijken.')],
 endkop='Een website die bezoekers klant maakt', endtekst='Bekijk eerst gratis hoe die van jou eruit kan zien. Daarna beslis je of je verder wilt.',
 endknoppen='<a class="btn" href="#voorbeeld">Bekijk gratis je nieuwe website</a>',
 meer=[('/website-laten-maken/', 'Website laten maken'), ('/website-check/', 'Gratis website check'), ('/google-bedrijfsprofiel/', 'Google Bedrijfsprofiel aanmaken'), ('/vindbaar-in-chatgpt/', 'Vindbaar in ChatGPT'),
       ('/offerte-voorbeeld/', 'Offerte voorbeeld'), ('/leadgeneratie/', 'Leadgeneratie'), ('/prijzen/', 'Prijzen')])

EN = dict(
 lang='en', pad='/en/how-to-get-more-customers/', alt='/meer-klanten-aantrekken/', auteur='Maarten Schouten', zonderform=True, datum=ISO, voordelen=[],
 title='How to get more customers: 7 steps for your business',
 desc='How to get more customers starts with the ones you’re losing now. Find the weak spot with 7 steps, a worked example and follow-up messages to copy.',
 crumb='How to get more customers',
 h1='How to get more customers: 7 steps you can take yourself',
 answer='To get more customers, make sure people find you by trade and location, show them your work and reply fast. First check where you lose people now: on Google, on your website or after your quote. Start there, so you get more out of the visitors you already have.',
 topknoppen='<a class="btn" href="#voorbeeld">See your new website for free</a>',
 inhoud=f'''<h2>Where are you losing customers now?</h2>
<p>A customer searches, looks you up, gets in touch and says yes. They can drop out at any of those moments. Find your situation in the table and you’ll know which step to start with.</p>
<div class="tabel"><table><thead><tr><th>What you notice</th><th>Where it goes wrong</th><th>Start with</th></tr></thead><tbody>
<tr><td>Customers only come through people you know</td><td>People who don’t know you can’t find you</td><td>Steps&nbsp;1&nbsp;and&nbsp;2</td></tr>
<tr><td>Visitors, but hardly any inquiries</td><td>Your website doesn’t convince, or getting in touch is hard</td><td>Steps&nbsp;3&nbsp;and&nbsp;4</td></tr>
<tr><td>Inquiries, but few jobs</td><td>You reply late or don’t follow up on quotes</td><td>Steps&nbsp;5&nbsp;and&nbsp;6</td></tr>
<tr><td>Happy customers you never hear from again</td><td>You don’t ask for a review or referral</td><td>Step 7</td></tr>
</tbody></table></div>
<h2>How to attract more customers in 7 steps</h2>
<h3>1. Decide which customers you want</h3>
<p>Write down the work you enjoy most and that pays well. A painter who offers “all painting work” looks like every other painter. A painter who mainly does stairwells and window frames in and around Denver is easier to remember. Put that work first on your website and in your profiles.</p>
<h3>2. Get found by trade and location</h3>
<p>People search for “hair salon Austin” or “plumber near me”. You need two things to show up there:</p>
<ul>
<li><strong>A complete Google Business Profile.</strong> {bron(GOOGLE + 'en', 'Google')} looks at three things: how well you match the search, how far away you are and how well known you are. You can’t pay for a better local ranking. Here’s how to <a href="/en/google-business-profile-setup/">set up your profile in 7 steps</a>.</li>
<li><strong>A website with a page for each service.</strong> Name your trade and the places you work in plain words. “Bathroom remodeling in Columbus and nearby” says more than “Our services”.</li>
</ul>
<h3>3. Show what you can do</h3>
<p>A new customer doesn’t know yet whether you’re good. Your own photos help: the situation before, the result and one sentence about what you did. Add a few reviews. According to Google, more reviews and positive ratings can also help your local ranking.</p>
<p>Give people an idea of the price, too. A starting price or an example like “this 600 sq ft yard cost this much” keeps people from leaving because they’re afraid to ask.</p>
<h3>4. Make it easy to get in touch</h3>
<p>Pick up your phone and pretend you’re a customer. Can you call or send a message within a few seconds? Put your number at the top so that one tap starts the call. In your form, only ask for what you really need: name, phone or email, and the question. The rest can wait.</p>
<h3>5. Reply the same day</h3>
<p>People who ask for a quote often message more than one company. You don’t have to name a price right away. Do let them know you’ve read it and when you’ll get back to them:</p>
<div class="vm"><p>Hi Megan, thanks for your message about the bathroom. I can come by on Thursday or Friday to measure. Which day works for you? If you have a few photos already, feel free to send them.</p></div>
<p>With customers all day? A <a href="/en/phone-assistant/">phone assistant</a> can pick up and write down the question for you.</p>
<h3>6. Follow up on every quote</h3>
<p>No reply doesn’t always mean no. Your quote may be buried in their inbox, or they may still have a question. Send one friendly message after a week:</p>
<div class="vm"><p>Hi Megan, I sent you the quote for the bathroom last week. Do you have any questions, or would you like to see something different? Just let me know, even if you go with someone else.</p></div>
<p>Does a quote take you half an evening? Start with a fixed structure. See our <a href="/en/quote-template/">quote template</a> with examples per trade.</p>
<h3>7. Ask happy customers for help</h3>
<p>Do it on the day you finish, while the result is still fresh. Ask for a Google review and send the link right away. Mention that you have room for new work as well: “Do you know anyone else working on their yard? Feel free to pass on my number.”</p>
<h2>What does it bring in? A worked example</h2>
<p>Say your website gets 200 visitors a month. Four of them send an inquiry and half of those become customers. The figures are made up, so fill in your own.</p>
<div class="tabel"><table><thead><tr><th>Situation</th><th>Visitors</th><th>Inquiries</th><th>New customers</th></tr></thead><tbody>
<tr><td>Now</td><td>200</td><td>4</td><td>2</td></tr>
<tr><td>Twice as many visitors</td><td>400</td><td>8</td><td>4</td></tr>
<tr><td>Same visitors, twice as many inquiries</td><td>200</td><td>8</td><td>4</td></tr>
<tr><td>Same inquiries, more people say yes</td><td>200</td><td>4</td><td>3</td></tr>
</tbody></table></div>
<p>So a website that convinces more people can do as much as twice the visitors. That’s why we suggest getting your website and your follow-up right first, and only then advertising. Otherwise you pay for visitors who leave again.</p>
{blok('en')}
<h2>How do you know if your website costs you customers?</h2>
<p>Try the <a href="/en/website-grader/">free website grader</a>. Within half a minute you see how your homepage scores on mobile, speed, security and Google. Then show it to someone who doesn’t know your business. After five seconds, can they tell what you do, where you work and how to reach you? Then the basics are right.</p>
<p>If not, you can change it yourself or have <a href="/en/website-for-small-business/">a new website designed for you</a>. At ToolMatch that costs $49 per month excluding sales tax, including copy, hosting and maintenance.</p>
<h2>More customers for your store, restaurant or schedule</h2>
<p>The steps are the same for everyone, but where to start depends on your business:</p>
<ul>
<li><strong>Store:</strong> keep your opening hours on Google up to date, including holidays. Put photos of your products online, so people know what to come in for.</li>
<li><strong>Restaurant or café:</strong> make sure your menu is easy to read on a phone and people can book without calling.</li>
<li><strong>Hair salon or practice:</strong> show when you have openings and what a treatment costs.</li>
<li><strong>Construction and trades:</strong> show projects with the location and be honest about when you’re available again.</li>
<li><strong>Business customers:</strong> don’t just wait for them to find you. Make a short list of companies that fit and tell each one why you’re getting in touch. You can also have a list made, see <a href="/en/lead-generation-for-small-business/">lead generation</a>.</li>
</ul>
<h2>Start with three things this week</h2>
<ol class="stappen">
<li><strong>Ask your last five customers.</strong> How did they find you and why did they choose you? Use their words on your website.</li>
<li><strong>Message your open quotes.</strong> See which ones from the past month haven’t had an answer.</li>
<li><strong>Keep a simple list.</strong> For every inquiry, note how the person found you and whether it became a job. After three months you’ll see where your time is best spent.</li>
</ol>''',
 faq=[('How can I get more customers without a budget?', 'Complete your Google Business Profile, ask happy customers for a review and follow up on open quotes. That only takes time. After that, it makes sense to spend money on a website or ads.'),
      ('How do I get more customers in my store?', 'Make sure your opening hours, address and photos on Google are right, and show online what you sell. That way people nearby know what they can come in for.'),
      ('How fast can I get more customers?', 'Following up on quotes and replying faster can pay off as early as this week. Getting found on Google takes longer, often a few months. Nobody can promise you a fixed number of customers.'),
      ('Does advertising work to attract customers?', 'It can, if your website also convinces visitors. Start with a small amount, focus on one service in your own area and track how many inquiries you get from it.'),
      ('Do I need a website to get customers?', 'Not always. If you get enough work through people you know, you can do without. If you want customers who don’t know you yet, a website is where they can check your work, prices and reviews.')],
 endkop='A website that turns visitors into customers', endtekst='First see for free what yours could look like. Then decide if you want to go ahead.',
 endknoppen='<a class="btn" href="#voorbeeld">See your new website for free</a>',
 meer=[('/en/website-for-small-business/', 'Website for your business'), ('/en/website-grader/', 'Free website grader'), ('/en/google-business-profile-setup/', 'Google Business Profile setup'), ('/en/ai-search-optimization/', 'AI search optimization'),
       ('/en/quote-template/', 'Quote template'), ('/en/lead-generation-for-small-business/', 'Lead generation'), ('/en/pricing/', 'Pricing')])

if __name__ == '__main__':
    for p in (NL, EN):
        f = os.path.join(kp.ROOT, kp.pagina(p, p['lang']).strip('/'), 'index.html')
        t = open(f, encoding='utf-8').read().replace('2026-12-20', ISO)
        open(f, 'w', encoding='utf-8').write(t)
        print(p['pad'], len(p['title']), len(html.unescape(p['desc'])), len(p['answer'].split()))
