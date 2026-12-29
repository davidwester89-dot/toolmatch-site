# -*- coding: utf-8 -*-
"""Blog vindbaar in ChatGPT (NL) + AI search optimization (EN), verzoek Dave 28-12-2026.
Zoekvolume Ahrefs keyword generator 28-12: NL 'geo optimalisatie' >1000/mnd (Easy), 'vindbaar in chatgpt', 'gevonden worden in chatgpt'
en 'ai zoekmachine optimalisatie' >100/mnd; VS 'ai search optimization' >1000 (Hard), 'how to show up in chatgpt results' >100.
Bewijs: Search Console, rapport generatieve AI, 3 maanden t/m 26-12-2026 (Goodfellas 14,5K/220, WarmtepompenMatch 2,8K/84) en
cijfers/aeo-meting.md, ronde 23-12 (ChatGPT: 2 van 39 vragen). Wat er in een klantsite zit: websitemaker-straat/maak-site.mjs.
Geen plek beloven. Draai vanuit de repo-root: python3 scripts/blog_chatgpt.py && python3 scripts/oplossingen.py"""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koopwoord_paginas as kp  # noqa: E402

ISO = '2026-12-29'
OPENAI = 'https://developers.openai.com/api/docs/bots'
GOOGLE = 'https://developers.google.com/search/docs/fundamentals/ai-optimization-guide'
CBS = 'https://www.cbs.nl/nl-nl/nieuws/2026/49/meer-mensen-gebruiken-ai-ook-populariteit-slimme-apparaten-gegroeid'
CBS_EN = 'https://www.cbs.nl/en-gb/news/2026/49/over-half-of-the-population-uses-ai-smart-device-adoption-has-expanded'


def bron(url, tekst):
    return '<a href="%s" rel="noopener" target="_blank">%s</a>' % (url, tekst)


def voorbeeld(lang):
    nl = lang == 'nl'
    kop, tekst, label, ph, knop, mini = (
        ('Zie hoe jouw nieuwe website eruitziet', 'Vul je huidige website in. Binnen 2 minuten zie je een voorbeeld met je eigen teksten en foto’s.', 'Adres van je website', 'jouwbedrijf.nl', 'Maak mijn voorbeeld', 'Gratis en zonder e-mailadres.')
        if nl else
        ('See what your new website could look like', 'Enter your current website. Within 2 minutes you’ll see an example with your own copy and photos.', 'Your website address', 'yourbusiness.com', 'Show my example', 'Free, no email needed.'))
    return (f'<section class="asblok" id="voorbeeld"><h2>{kop}</h2><p>{tekst}</p><form action="{"/demo/" if nl else "/en/demo/"}" method="get">'
            f'<label for="vb-u" style="position:absolute;left:-9999px">{label}</label><input id="vb-u" name="u" inputmode="url" autocomplete="url" placeholder="{ph}" required>'
            f'<input type="hidden" name="utm_source" value="{"blog-chatgpt" if nl else "blog-en-chatgpt"}"><button type="submit">{knop}</button></form><p class="asmini">{mini}</p></section>')


NL = dict(
 lang='nl', pad='/vindbaar-in-chatgpt/', alt='/en/ai-search-optimization/', auteur='Joris Veenstra', zonderform=True, datum=ISO, voordelen=[],
 title='GEO-optimalisatie: zo word je vindbaar in ChatGPT',
 desc='GEO-optimalisatie zonder vaktaal: hoe ChatGPT en Google AI bedrijven kiezen, wat je website nodig heeft en wat wij op onze eigen sites meten.',
 crumb='Vindbaar in ChatGPT',
 h1='Hoe word je vindbaar in ChatGPT en andere AI-zoekmachines?',
 answer='Je wordt vindbaar in ChatGPT met een website die AI-zoekmachines mogen lezen, die duidelijk zegt wat je doet en waar, en die antwoord geeft op vragen van klanten. Vermeldingen op andere websites helpen ook. Dit heet GEO-optimalisatie. Een vaste plek kan niemand beloven, een goede basis kun je wel zelf regelen.',
 topknoppen='<a class="btn" href="#voorbeeld">Bekijk gratis je nieuwe website</a>',
 inhoud=f'''<h2>Wat is GEO-optimalisatie?</h2>
<p>GEO staat voor generative engine optimization: je website zo maken dat AI-zoekmachines hem kunnen lezen, begrijpen en als bron gebruiken. Denk aan ChatGPT, Gemini, Perplexity en de AI-antwoorden bovenaan in Google. Je komt ook de termen AEO en AI-vindbaarheid tegen. Daarmee wordt ongeveer hetzelfde bedoeld.</p>
<p>Het verschil met gewoon zoeken: je klant krijgt geen lijst met tien links, maar één antwoord met een paar namen erin. Volgens het {bron(CBS, 'CBS')} gebruikte in 2026 bijna 54% van de Nederlanders vanaf 12 jaar AI. Een jaar eerder was dat 41%.</p>
<h2>Hoe kiest ChatGPT welke bedrijven het noemt?</h2>
<p>Zoekt ChatGPT op internet, dan leest het websites en maakt het daar een antwoord van, vaak met bronnen erbij. OpenAI publiceert geen lijst met regels voor wie er genoemd wordt. Dit is wel bekend:</p>
<ul>
<li><strong>ChatGPT moet je site mogen lezen.</strong> Volgens {bron(OPENAI, 'OpenAI')} verschijnt een site die de zoekrobot OAI-SearchBot blokkeert, niet in de zoekantwoorden van ChatGPT.</li>
<li><strong>Google stelt geen aparte eisen voor AI.</strong> Je pagina moet in Google staan en met een stukje tekst getoond mogen worden, schrijft {bron(GOOGLE, 'Google')}. Gewone SEO blijft dus de basis.</li>
<li><strong>Eigen ervaring telt.</strong> Google raadt aan om niet te herhalen wat al overal staat. Je eigen projecten, prijzen en werkwijze heeft niemand anders.</li>
</ul>
<h2>Wat heeft je website nodig?</h2>
<div class="tabel"><table><thead><tr><th>Onderdeel</th><th>Waarom</th><th>In een website van ToolMatch</th></tr></thead><tbody>
<tr><td>Open voor AI-zoekmachines</td><td>Wat ze niet mogen lezen, kunnen ze niet noemen</td><td>Ja, we blokkeren geen enkele zoekrobot</td></tr>
<tr><td>Tekst direct in de pagina</td><td>Elke robot kan hem lezen, zonder eerst een programma te draaien</td><td>Ja, op elke pagina</td></tr>
<tr><td>Vak, plaats en diensten in gewone taal</td><td>Zo past je bedrijf bij een vraag als “hovenier in Utrecht”</td><td>Ja, wij schrijven de teksten</td></tr>
<tr><td>Bedrijfsgegevens als code</td><td>Naam, plaats en telefoonnummer zijn niet verkeerd te lezen</td><td>Ja, met schema.org</td></tr>
<tr><td>Vragen van klanten met een antwoord</td><td>Mensen stellen AI hele vragen</td><td>Ja, met de antwoorden die jij ons geeft</td></tr>
<tr><td>Aangemeld bij Google</td><td>Zonder Google ook geen AI-antwoord in Google</td><td>Ja, met een sitemap</td></tr>
<tr><td>Vermeldingen op andere websites</td><td>Een ander die jou noemt, weegt anders dan je eigen verhaal</td><td>Nee, dat doe je zelf</td></tr>
</tbody></table></div>
<p>Alles met een ja zit in de €49 per maand voor een <a href="/website-laten-maken/">website van ToolMatch</a>. Je betaalt er niets extra voor.</p>
{voorbeeld('nl')}
<h2>Waarom kan ToolMatch dit goed?</h2>
<p>Omdat we het eerst op onze eigen websites doen. We hebben er ruim tien, en we meten elke week wat AI ermee doet. Dit telde Google in drie maanden, tot en met 26 december 2026:</p>
<div class="tabel"><table><thead><tr><th>Eigen website</th><th>Getoond in AI-antwoorden van Google</th><th>Kliks naar de site</th></tr></thead><tbody>
<tr><td><a href="/werk/goodfellas/">Goodfellas Simracing</a></td><td>14.500 keer</td><td>220</td></tr>
<tr><td>WarmtepompenMatch</td><td>2.800 keer</td><td>84</td></tr>
</tbody></table></div>
<p>De pagina’s die het vaakst terugkomen, beantwoorden één duidelijke vraag. Bij Goodfellas is dat hoe je je beeldscherm instelt voor een racespel. Bij WarmtepompenMatch zijn het vergelijkingen tussen twee merken.</p>
<p>Ook ChatGPT testen we. Op 23 december stelden we 39 vragen over de onderwerpen van onze sites. Twee keer kwam een van onze sites terug: KassaMatch als bron bij de kosten van een kassasysteem, en Goodfellas als simracingteam. Bij de andere 37 vragen niet. Zo lastig is het dus, en daarom geloven we niet in beloftes over een vaste plek.</p>
<h2>Wat kun je zelf doen?</h2>
<ol class="stappen">
<li><strong>Vraag het ChatGPT.</strong> Typ wat een klant zou typen, zoals “welke schilder in Amersfoort kan een trapgat doen?”. Kijk wie er genoemd wordt en welke bronnen erbij staan.</li>
<li><strong>Schrijf de vragen op die klanten je stellen.</strong> Wat kost het, hoe lang duurt het, kom je ook in mijn plaats? Zet het antwoord op je site, het liefst in de eerste zin.</li>
<li><strong>Maak je Google Bedrijfsprofiel compleet.</strong> Google noemt het zelf als hulp om in AI-antwoorden te komen. Lees <a href="/google-bedrijfsprofiel/">hoe je dat in 7 stappen doet</a>.</li>
<li><strong>Zorg dat anderen je noemen.</strong> Denk aan je brancheorganisatie, een leverancier, de lokale krant of een tevreden klant met een website.</li>
<li><strong>Controleer je basis.</strong> Onze <a href="/website-check/">gratis website check</a> laat zien of Google je homepage kan vinden en hoe snel hij is.</li>
</ol>
<h2>Waar hoef je geen geld aan uit te geven?</h2>
<p>Je hoort vaak dat je een speciaal bestand voor AI nodig hebt, llms.txt. Google schrijft dat het zulke bestanden negeert: ze helpen niet en schaden niet. Op onze eigen sites staat er een, omdat het weinig moeite kost. Voor je klanten maakt een duidelijke pagina over je werk meer verschil.</p>
<p>Wees ook voorzichtig met bureaus die een plek in ChatGPT garanderen. Die plek is niet te koop via je website, en hetzelfde antwoord kan morgen andere namen bevatten.</p>''',
 faq=[('Hoe krijg ik mijn bedrijf in ChatGPT?', 'Zorg dat ChatGPT je website mag lezen, zet er duidelijk op wat je doet en waar, en beantwoord de vragen die klanten stellen. Laat ook andere websites je noemen. Aanmelden bij ChatGPT hoeft niet.'),
      ('Wat is het verschil tussen SEO en GEO?', 'SEO gaat over je plek in de gewone zoekresultaten. GEO gaat over genoemd worden in het antwoord van een AI-zoekmachine. De basis is hetzelfde: een leesbare site met duidelijke, eigen informatie.'),
      ('Hoe lang duurt het voordat ChatGPT mijn website kent?', 'Daar is geen vaste termijn voor. Pas je aan welke robots je site mogen lezen, dan verwerkt OpenAI dat in ongeveer 24 uur. Wanneer je daarna genoemd wordt, verschilt per vraag.'),
      ('Kan ToolMatch een plek in ChatGPT garanderen?', 'Nee, dat kan niemand. Wij zorgen dat je website leesbaar en duidelijk is voor AI-zoekmachines en Google. Of je genoemd wordt, bepalen zij.'),
      ('Wat kost een website die klaar is voor AI-zoekmachines?', 'Bij ToolMatch €49 per maand exclusief btw, met teksten, hosting en onderhoud. Je kunt maandelijks opzeggen en ziet vooraf gratis een voorbeeld.')],
 endkop='Klaar voor klanten die het aan AI vragen', endtekst='Begin met een website die goed te lezen is. Bekijk eerst gratis hoe die van jou eruit kan zien.',
 endknoppen='<a class="btn" href="#voorbeeld">Bekijk gratis je nieuwe website</a>',
 meer=[('/website-laten-maken/', 'Website laten maken'), ('/website-check/', 'Gratis website check'), ('/google-bedrijfsprofiel/', 'Google Bedrijfsprofiel aanmaken'), ('/website-vernieuwen/', 'Website vernieuwen'),
       ('/werk/goodfellas/', 'Goodfellas Simracing'), ('/assistent/', 'AI-assistent voor je website'), ('/prijzen/', 'Prijzen')])

EN = dict(
 lang='en', pad='/en/ai-search-optimization/', alt='/vindbaar-in-chatgpt/', auteur='Joris Veenstra', zonderform=True, datum=ISO, voordelen=[],
 title='AI search optimization: how to show up in ChatGPT',
 desc='AI search optimization in plain English: how ChatGPT and Google AI pick businesses, what your website needs and what we measure on our own sites.',
 crumb='AI search optimization',
 h1='AI search optimization: how to show up in ChatGPT results',
 answer='To show up in ChatGPT results, you need a website that AI search engines are allowed to read, that clearly says what you do and where, and that answers customers’ questions. Mentions on other websites help too. This is called AI search optimization, or GEO. Nobody can promise you a spot, but you can get the basics right.',
 topknoppen='<a class="btn" href="#voorbeeld">See your new website for free</a>',
 inhoud=f'''<h2>What is AI search optimization?</h2>
<p>AI search optimization means building your website so that AI search engines can read it, understand it and use it as a source. Think of ChatGPT, Gemini, Perplexity and the AI answers at the top of Google. You’ll also see the terms generative engine optimization (GEO) and AEO. They mean roughly the same thing.</p>
<p>The difference from regular search: your customer doesn’t get a list of ten links, but one answer with a few names in it. And more people ask AI every year. In the Netherlands, where we’re based, almost 54% of people aged 12 and over used AI in 2026, up from 41% a year earlier, according to {bron(CBS_EN, 'Statistics Netherlands')}.</p>
<h2>How does ChatGPT choose which businesses to mention?</h2>
<p>When ChatGPT searches the web, it reads websites and turns them into an answer, often with sources. OpenAI doesn’t publish a list of rules for who gets mentioned. This much is known:</p>
<ul>
<li><strong>ChatGPT has to be allowed to read your site.</strong> According to {bron(OPENAI, 'OpenAI')}, a site that blocks its search crawler, OAI-SearchBot, won’t appear in ChatGPT search answers.</li>
<li><strong>Google has no separate requirements for AI.</strong> Your page has to be indexed and eligible to show with a snippet, says {bron(GOOGLE, 'Google')}. So regular SEO is still the foundation.</li>
<li><strong>First-hand experience counts.</strong> Google advises against repeating what is already out there. Nobody else has your projects, prices and way of working.</li>
</ul>
<h2>What does your website need?</h2>
<div class="tabel"><table><thead><tr><th>What</th><th>Why</th><th>In a ToolMatch website</th></tr></thead><tbody>
<tr><td>Open to AI search engines</td><td>They can’t mention what they can’t read</td><td>Yes, we don’t block any search crawler</td></tr>
<tr><td>Text directly in the page</td><td>Every crawler can read it without running code first</td><td>Yes, on every page</td></tr>
<tr><td>Trade, location and services in plain words</td><td>That matches you to a question like “landscaper in Austin”</td><td>Yes, we write the copy</td></tr>
<tr><td>Business details as code</td><td>Name, location and phone number can’t be misread</td><td>Yes, with schema.org</td></tr>
<tr><td>Customer questions with answers</td><td>People ask AI full questions</td><td>Yes, using the answers you give us</td></tr>
<tr><td>Submitted to Google</td><td>Not in Google means not in Google’s AI answers</td><td>Yes, with a sitemap</td></tr>
<tr><td>Mentions on other websites</td><td>Someone else naming you is different from your own story</td><td>No, that part is up to you</td></tr>
</tbody></table></div>
<p>Everything marked yes is part of the $49 a month for a <a href="/en/website-for-small-business/">ToolMatch website</a>. There is no extra charge.</p>
{voorbeeld('en')}
<h2>Why is ToolMatch good at this?</h2>
<p>Because we do it on our own websites first. We run more than ten, and we check every week what AI does with them. This is what Google counted in three months, through December 26, 2026:</p>
<div class="tabel"><table><thead><tr><th>Our own website</th><th>Shown in Google’s AI answers</th><th>Clicks to the site</th></tr></thead><tbody>
<tr><td><a href="/en/work/goodfellas/">Goodfellas Sim Racing</a></td><td>14,500 times</td><td>220</td></tr>
<tr><td>WarmtepompenMatch (heat pumps, in Dutch)</td><td>2,800 times</td><td>84</td></tr>
</tbody></table></div>
<p>The pages that come back most often answer one clear question. For Goodfellas, that’s how to set up your screen for a racing game. For WarmtepompenMatch, it’s comparisons between two brands.</p>
<p>We test ChatGPT too. On December 23 we asked it 39 questions about the topics our sites cover. One of our sites came up twice: KassaMatch as a source on what a point-of-sale system costs, and Goodfellas as a sim racing team. For the other 37 questions, none did. That’s how hard it is, and why we don’t believe in promises about a fixed spot.</p>
<h2>What can you do yourself?</h2>
<ol class="stappen">
<li><strong>Ask ChatGPT.</strong> Type what a customer would type, such as “which painter in Denver can do a stairwell?”. See who gets mentioned and which sources are listed.</li>
<li><strong>Write down what customers ask you.</strong> What does it cost, how long does it take, do you work in my area? Put the answer on your site, ideally in the first sentence.</li>
<li><strong>Complete your Google Business Profile.</strong> Google itself lists it as a way to show up in AI answers. Here’s <a href="/en/google-business-profile-setup/">how to set it up in 7 steps</a>.</li>
<li><strong>Get others to mention you.</strong> Think of your trade association, a supplier, the local paper or a happy customer with a website.</li>
<li><strong>Check your basics.</strong> Our <a href="/en/website-grader/">free website grader</a> shows whether Google can find your homepage and how fast it is.</li>
</ol>
<h2>What isn’t worth paying for?</h2>
<p>You’ll often hear that you need a special file for AI, llms.txt. Google says it ignores those files: they neither help nor hurt. We have one on our own sites because it takes little effort. For your customers, a clear page about your work makes more of a difference.</p>
<p>Be careful with agencies that guarantee a spot in ChatGPT, too. Your website can’t buy that spot, and the same question may bring up different names tomorrow.</p>''',
 faq=[('How do I get my business to show up in ChatGPT?', 'Make sure ChatGPT is allowed to read your website, state clearly what you do and where, and answer the questions customers ask. Get other websites to mention you as well. You don’t need to register with ChatGPT.'),
      ('What is the difference between SEO and GEO?', 'SEO is about your place in regular search results. GEO is about being mentioned in an AI search engine’s answer. The foundation is the same: a readable site with clear information of your own.'),
      ('How long does it take before ChatGPT knows my website?', 'There is no fixed time. If you change which crawlers may read your site, OpenAI picks that up in about 24 hours. When you get mentioned after that differs per question.'),
      ('Can ToolMatch guarantee a spot in ChatGPT?', 'No, nobody can. We make sure your website is readable and clear for AI search engines and Google. Whether you get mentioned is up to them.'),
      ('What does a website that is ready for AI search cost?', 'At ToolMatch, $49 per month excluding sales tax, including copy, hosting and maintenance. You can cancel any month and you see an example for free first.')],
 endkop='Ready for customers who ask AI', endtekst='Start with a website that’s easy to read. First see for free what yours could look like.',
 endknoppen='<a class="btn" href="#voorbeeld">See your new website for free</a>',
 meer=[('/en/website-for-small-business/', 'Website for your business'), ('/en/website-grader/', 'Free website grader'), ('/en/google-business-profile-setup/', 'Google Business Profile setup'), ('/en/website-redesign/', 'Website redesign'),
       ('/en/work/goodfellas/', 'Goodfellas Sim Racing'), ('/en/assistant/', 'AI assistant for your website'), ('/en/pricing/', 'Pricing')])

if __name__ == '__main__':
    for p in (NL, EN):
        f = os.path.join(kp.ROOT, kp.pagina(p, p['lang']).strip('/'), 'index.html')
        t = open(f, encoding='utf-8').read().replace('2026-12-20', ISO)
        open(f, 'w', encoding='utf-8').write(t)
        print(p['pad'], len(p['title']), len(html.unescape(p['desc'])), len(p['answer'].split()))
