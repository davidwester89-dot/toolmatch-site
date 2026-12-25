# -*- coding: utf-8 -*-
"""AI-scan als test, NL /ai-scan/ + EN /en/ai-readiness-assessment/ (Dave 25-12-2026: "Ja, als test").
Zoekvolume Ahrefs keyword generator 25-12: NL 'ai scan' >100 (Hard), 'ai consultant' >100 (Easy), 'ai implementatie mkb' >100;
VS 'ai readiness assessment' >1000 (Easy), 'ai consultant for small business' >100.
De scan staat bewust niet op /prijzen/, niet in het menu en niet in koude mails.
Voorbeeldrapport: scripts/ai_scan_rapport.py. Vragenlijst: /ai-scan.js + app.js.
Draai vanuit de repo-root: python3 scripts/ai_scan.py"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koopwoord_paginas as kp  # noqa: E402

ISO, DNL, DEN = '2026-12-25', '25 december 2026', '25 December 2026'
JSV = '1'
CSS = '''<style>
.as h1,.as h2{hyphens:manual!important}
.doc.as>*{max-width:760px;margin-left:auto;margin-right:auto}
.as-feit{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:22px auto}
.as-feit div{background:#fff;border:1px solid var(--line2);border-radius:14px;padding:16px}
.as-feit b{display:block;font:400 22px/1.2 "Archivo Black",sans-serif;color:var(--txt)}.as-feit span{font-size:14px;color:var(--mut)}
.as-vb{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px auto}.as-vb img{width:100%;height:auto;display:block;background:#fff;border:1px solid var(--line2);border-radius:10px}
.as .lpform{position:static;max-width:760px;margin:20px auto 30px}
.as fieldset{border:0;padding:0;margin:0 0 6px}.as legend{font-weight:600;font-size:17px;color:var(--txt);padding:0;margin:14px 0 10px}
.as .lpform label{font-size:14px;color:var(--txt);display:block;margin-bottom:5px}.as .lpform input:not([type=checkbox]),.as .lpform select{min-height:46px;font-size:16px}.as .lpform textarea{font-size:16px}
.as-2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.as-t{display:grid;grid-template-columns:1fr 128px 142px;gap:10px;align-items:end}
@media(max-width:700px){.as-feit{gap:8px}.as-feit div{padding:12px 10px}.as-feit b{font-size:16px}.as-feit span{font-size:13px;line-height:1.35;display:block}.as-2{grid-template-columns:1fr}.as-2{gap:0}.as-t{grid-template-columns:1fr 1fr;padding-bottom:8px}.as-t>:first-child{grid-column:1/-1;margin-bottom:0}}
</style>'''

NL = dict(
 lang='nl', pad='/ai-scan/', alt='/en/ai-readiness-assessment/', auteur='Joris Veenstra',
 title='AI-scan voor je bedrijf: rapport voor €149 | ToolMatch',
 desc='Vul een vragenlijst in en krijg een kort rapport: welke drie taken kunnen slimmer met AI, wat levert dat op en wat kost het. Vaste prijs, geen gesprek nodig.',
 crumb='AI-scan', h1='AI-scan: welke drie taken kunnen slimmer?',
 answer='Je vult een korte vragenlijst in over je werk. Wij rekenen uit welke drie taken het meeste opleveren als AI helpt, en wat dat kost. Je krijgt een kort rapport per mail. Een gesprek is niet nodig.',
 inhoud='''<h2>Wat staat er in het rapport?</h2>
<ul><li><strong>Drie taken die slimmer kunnen.</strong> Per taak lees je hoe het nu gaat en wat er verandert.</li><li><strong>Wat het oplevert.</strong> Uren per maand, berekend met je eigen aantallen.</li><li><strong>Wat het kost.</strong> Ook als het gratis kan. Heb je voor een taak geen tool van ons nodig, dan staat dat er gewoon in.</li><li><strong>De volgorde.</strong> Waar je begint, wat je eerst op orde brengt en wat je beter zelf blijft doen.</li></ul>
<h2>Voorbeeld van een AI-scan</h2>
<p>Dit rapport gaat over een verzonnen winkel met zakelijke klanten. Zo ziet dat van jou er ook uit, met jouw taken en cijfers.</p>
<div class="as-vb"><a href="/media/ai-scan/voorbeeldrapport-ai-scan.pdf" target="_blank" rel="noopener"><img src="/media/ai-scan/nl-2.jpg" width="700" height="852" alt="Samenvatting met drie taken, besparing in uren en kosten per maand" loading="lazy"></a><a href="/media/ai-scan/voorbeeldrapport-ai-scan.pdf" target="_blank" rel="noopener"><img src="/media/ai-scan/nl-3.jpg" width="700" height="852" alt="Uitleg per taak: hoe het nu gaat, wat er verandert en waar je op let" loading="lazy"></a></div>
<div class="pcta"><a class="btn ghost" href="/media/ai-scan/voorbeeldrapport-ai-scan.pdf" target="_blank" rel="noopener">Bekijk het hele voorbeeld (pdf)</a></div>
<h2>Zo werkt het</h2>
<ol class="stappen"><li><strong>Je vult de vragenlijst in.</strong> Dat kost ongeveer vijf minuten.</li><li><strong>Je hoort binnen 1 werkdag of de scan zin heeft.</strong> Zien we te weinig winst, dan zeggen we dat en betaal je niets.</li><li><strong>Je betaalt €149 excl. btw.</strong> Je krijgt daarvoor een betaallink per mail.</li><li><strong>Je krijgt het rapport.</strong> Binnen 3 werkdagen na je betaling, als pdf in je mail.</li></ol>
<p>Neem je daarna een tool bij ons, dan gaat de €149 van je eerste maandbedragen af.</p>''',
 na='''<h2>AI-scan of een AI-consultant?</h2>
<p>Een AI-consultant komt langs, praat met je team en rekent meestal per uur of per dag. Dat past bij een groter bedrijf met veel systemen. Heb je een klein bedrijf en wil je vooral weten waar je begint, dan is een scan sneller en weet je vooraf wat je kwijt bent.</p>
<h2>AI-implementatie in het mkb: begin klein</h2>
<p>Kies één taak die elke week terugkomt en meet hoeveel tijd die nu kost. Pas als de besparing klopt, pak je de volgende. Meer daarover lees je bij <a href="/ai-automatisering-mkb/">AI-automatisering voor het mkb</a>. Wil je eerst zelf iets proberen, dan kan dat met de <a href="/gratis-ai-tool-proberen/">gratis AI-demo</a>.</p>''',
 faq=[('Voor wie is de AI-scan?', 'Voor kleine bedrijven en zzp’ers die elke week tijd kwijt zijn aan hetzelfde werk, zoals offertes, mails, planning of teksten. Je hoeft niets van AI te weten.'),
      ('Zit ik ergens aan vast na de scan?', 'Nee. Het rapport is van jou. Je kunt er zelf mee aan de slag of het aan een ander geven.'),
      ('Wanneer gaat de €149 eraf?', 'Als je na de scan een tool op maat, een AI-assistent of een telefoonassistent bij ons neemt. We trekken het bedrag dan af van je eerste maandbedragen.'),
      ('Gebruiken jullie zelf AI voor het rapport?', 'Ja, AI helpt bij het uitwerken. De aantallen komen uit jouw vragenlijst. Waar we iets moeten schatten, staat dat erbij.'),
      ('Hoe zeker is de besparing?', 'Het blijft een schatting. We rekenen met de tijden die jij opgeeft en laten zien hoe we aan de uitkomst komen. Zo kun je het zelf narekenen.'),
      ('Wat doen jullie met mijn antwoorden?', 'Die gebruiken we voor je rapport en om je te antwoorden. Zet er geen namen of gegevens van klanten in. Meer staat in de <a href="/privacy.html#aiscan">privacyverklaring</a>.')],
 meer=[('/ai-automatisering-mkb/', 'AI-automatisering mkb'), ('/gratis-ai-tool-proberen/', 'Gratis AI-demo'), ('/offertes-automatiseren-met-ai/', 'Offertes automatiseren'), ('/klantenservice-automatiseren-met-ai/', 'Klantenservice automatiseren'), ('/ai-agent-laten-maken/', 'AI-agent laten maken'), ('/website-check/', 'Gratis website check')])

EN = dict(
 lang='en', pad='/en/ai-readiness-assessment/', alt='/ai-scan/', auteur='Eva Dijkstra',
 title='AI readiness assessment for small business: $149',
 desc='Fill in a questionnaire and get a short report: which three tasks AI can help with, what that saves and what it costs. Fixed price, no call needed.',
 crumb='AI readiness assessment', h1='AI readiness assessment for small businesses',
 answer='Answer a short questionnaire about your work. We work out which three tasks gain the most from AI, and what that costs. You get a short report by email. No call needed.',
 inhoud='''<h2>What’s in the report?</h2>
<ul><li><strong>Three tasks you can do smarter.</strong> For each one you read how it works now and what changes.</li><li><strong>What it saves.</strong> Hours a month, based on your own numbers.</li><li><strong>What it costs.</strong> Including when it can be done for free. If you don’t need a tool from us, the report says so.</li><li><strong>The order.</strong> Where to start, what to fix first and what to keep doing yourself.</li></ul>
<h2>Sample AI assessment report</h2>
<p>This report is about a fictional shop with business customers. Yours will look the same, with your tasks and figures.</p>
<div class="as-vb"><a href="/media/ai-scan/sample-ai-scan-report.pdf" target="_blank" rel="noopener"><img src="/media/ai-scan/en-2.jpg" width="700" height="852" alt="Summary with three tasks, hours saved and monthly cost" loading="lazy"></a><a href="/media/ai-scan/sample-ai-scan-report.pdf" target="_blank" rel="noopener"><img src="/media/ai-scan/en-3.jpg" width="700" height="852" alt="Each task explained: how it works now, what changes and what to watch out for" loading="lazy"></a></div>
<div class="pcta"><a class="btn ghost" href="/media/ai-scan/sample-ai-scan-report.pdf" target="_blank" rel="noopener">View the full sample (PDF)</a></div>
<h2>How it works</h2>
<ol class="stappen"><li><strong>You fill in the questionnaire.</strong> It takes about five minutes.</li><li><strong>Within 1 working day you hear whether it’s worth it.</strong> If we see too little to gain, we tell you and you pay nothing.</li><li><strong>You pay $149, excluding tax.</strong> We email you a payment link.</li><li><strong>You get the report.</strong> Within 3 working days of your payment, as a PDF by email.</li></ol>
<p>If you then get a tool from us, the $149 comes off your first monthly payments.</p>''',
 na='''<h2>What does AI readiness mean?</h2>
<p>A business is ready for AI when three things are in place: a task that repeats often, information that is correct (such as a price list) and someone who checks the result. You don’t need special software or technical staff. The assessment looks at all three.</p>
<h2>AI assessment or an AI consultant for your small business?</h2>
<p>An AI consultant talks to your team and usually charges by the hour or day. That suits a larger company with many systems. If you run a small business and mainly want to know where to start, an assessment is faster and you know the price upfront. Prefer to read first? See <a href="/en/ai-automation-for-small-business/">AI automation for small business</a>, or <a href="/en/try-ai-free/">try AI for free</a>.</p>''',
 faq=[('Who is the AI readiness assessment for?', 'Small businesses and freelancers who spend time every week on the same work, such as quotes, emails, scheduling or writing. You don’t need to know anything about AI.'),
      ('Am I tied to anything afterwards?', 'No. The report is yours. Use it yourself or hand it to someone else.'),
      ('When does the $149 come off?', 'When you get a custom tool, an AI assistant or a phone assistant from us after the assessment. We deduct it from your first monthly payments.'),
      ('Do you use AI to write the report?', 'Yes, AI helps us work it out. The numbers come from your questionnaire. Where we have to estimate, the report says so.'),
      ('How certain are the savings?', 'They are an estimate. We use the times you give us and show how we got to the result, so you can check it yourself.'),
      ('What do you do with my answers?', 'We use them for your report and to reply to you. Please leave out names or details of your customers. See the <a href="/privacy.html#aiscan">privacy statement</a> (in Dutch).')],
 meer=[('/en/ai-automation-for-small-business/', 'AI automation for small business'), ('/en/try-ai-free/', 'Try AI for free'), ('/en/automate-quotes-with-ai/', 'Automate quotes'), ('/en/automate-customer-service-with-ai/', 'Automate customer service'), ('/en/ai-agent-for-business/', 'AI agent for business'), ('/en/website-grader/', 'Free website grader')])


def vragenlijst(nl):
    t = lambda a, b: a if nl else b
    vb = t(['Offertes uittypen', 'Mails beantwoorden', 'Berichten schrijven voor social media'], ['Typing up quotes', 'Answering emails', 'Writing social media posts'])
    rijen = ''
    for i in (1, 2, 3):
        ster = ' *' if i == 1 else ''
        req = ' required' if i == 1 else ''
        rijen += f'''<div class="as-t"><div class="f"><label for="t{i}">{t('Taak', 'Task')} {i}{ster}</label><input id="t{i}" name="t{i}" maxlength="200"{req} placeholder="{t('Bijv.', 'E.g.')} {vb[i-1][0].lower() + vb[i-1][1:]}"></div>
  <div class="f"><label for="k{i}">{t('Keer per week', 'Times a week')}{ster}</label><input id="k{i}" name="k{i}" type="number" min="0" max="999" step="any" inputmode="decimal"{req}></div>
  <div class="f"><label for="m{i}">{t('Minuten per keer', 'Minutes each')}{ster}</label><input id="m{i}" name="m{i}" type="number" min="0" max="999" step="any" inputmode="decimal"{req}></div></div>'''
    mensen = ''.join('<option>%s</option>' % x for x in t(['Alleen ik', '2 tot 5', '6 tot 15', 'Meer dan 15'], ['Just me', '2 to 5', '6 to 15', 'More than 15']))
    return f'''<form class="formbox lpform" id="form" novalidate data-dank="{t('Dank je! Je hoort binnen 1 werkdag of de scan zin heeft voor jouw bedrijf.', 'Thank you! Within 1 working day you’ll hear whether the assessment is worth it for your business.')}">
  <p class="lpkop" id="{t('aanvragen', 'request')}">{t('Vragenlijst AI-scan', 'AI assessment questionnaire')}</p>
  <p>{t('Je betaalt nu nog niets. Een schatting is goed genoeg.', 'You don’t pay anything yet. A rough estimate is fine.')}</p>
  <fieldset><legend>{t('Je bedrijf', 'Your business')}</legend>
  <div class="as-2"><div class="f"><label for="bezigheid">{t('Wat doet je bedrijf?', 'What does your business do?')} *</label><input id="bezigheid" name="bezigheid" required maxlength="200"></div>
  <div class="f"><label for="mensen">{t('Met hoeveel mensen werk je?', 'How many people work there?')}</label><select id="mensen" name="mensen">{mensen}</select></div></div></fieldset>
  <fieldset><legend>{t('Welke taken kosten je elke week tijd?', 'Which tasks take up time every week?')}</legend>{rijen}</fieldset>
  <fieldset><legend>{t('Hoe je nu werkt', 'How you work now')}</legend>
  <div class="as-2"><div class="f"><label for="as-software">{t('Welke programma’s gebruik je?', 'Which software do you use?')}</label><input id="as-software" name="software" maxlength="280" placeholder="{t('Bijv. Outlook, Excel, Moneybird', 'E.g. Outlook, Excel, QuickBooks')}"></div>
  <div class="f"><label for="waarde">{t('Wat is een uur van jou waard? (€)', 'What is an hour of your time worth? ($)')}</label><input id="waarde" name="waarde" type="number" min="0" max="9999" step="any" inputmode="decimal"></div></div>
  <div class="f"><label for="nooit">{t('Wat wil je zelf blijven doen?', 'What do you want to keep doing yourself?')}</label><textarea id="nooit" name="nooit" rows="2" maxlength="500"></textarea></div></fieldset>
  <fieldset><legend>{t('Waar sturen we het rapport heen?', 'Where should we send the report?')}</legend>
  <div class="as-2"><div class="f"><label for="naam">{t('Naam', 'Name')} *</label><input id="naam" name="naam" required maxlength="110" autocomplete="name"></div>
  <div class="f"><label for="bedrijf">{t('Bedrijf', 'Company')} *</label><input id="bedrijf" name="bedrijf" required maxlength="150" autocomplete="organization"></div>
  <div class="f"><label for="email">{t('E-mail', 'Email')} *</label><input id="email" name="email" type="email" required maxlength="150" autocomplete="email"></div>
  <div class="f"><label for="site">Website</label><input id="site" name="site" maxlength="150" inputmode="url" autocapitalize="none" placeholder="{t('jouwbedrijf.nl', 'yourcompany.com')}"></div></div></fieldset>
  <input type="hidden" id="branche" name="branche" value="Anders"><input type="hidden" id="pakket" name="pakket" value="AI-scan"><input type="hidden" name="taak" value="">
  <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
  <div class="f chk"><input id="ok" type="checkbox" required><label for="ok" style="margin:0">{t('Akkoord met de <a href="/privacy.html">privacyverklaring</a>', 'I agree to the <a href="/privacy.html">privacy statement</a>')}</label></div>
  <button class="btn" type="submit">{t('Vraag de AI-scan aan', 'Request the assessment')}</button>
  <p class="msg" id="msg" role="status"></p>
</form>'''


def bouw(p):
    nl = p['lang'] == 'nl'
    t = lambda a, b: a if nl else b
    url, alt = 'https://toolmatch.nl' + p['pad'], 'https://toolmatch.nl' + p['alt']
    h = kp.head(dict(p, datum=ISO), p['lang'], url, alt).replace('"datePublished": "2026-12-20"', '"datePublished": "%s"' % ISO)
    dienst = {"@type": "Service", "name": t('AI-scan', 'AI readiness assessment'), "url": url, "description": p['desc'], "areaServed": t('NL', 'Worldwide'),
              "provider": {"@type": "Organization", "name": "ToolMatch", "url": "https://toolmatch.nl/"},
              "offers": {"@type": "Offer", "price": "149", "priceCurrency": t('EUR', 'USD'), "url": url}}
    assert h.count('"@graph": [') == 1
    h = h.replace('"@graph": [', '"@graph": [' + json.dumps(dienst, ensure_ascii=False) + ', ').replace('</head>', CSS + '\n</head>')
    tpl = t('offertes-automatiseren-met-ai/index.html', 'en/automate-quotes-with-ai/index.html')
    anker = t('aanvragen', 'request')
    kop = kp.header_nav(tpl, p['alt'])
    # knop rechtsboven gaat naar de vragenlijst op deze pagina
    kop, n = re.subn(r'<a class="btn sm" href="[^"]*">[^<]*</a>', '<a class="btn sm" href="#%s">%s</a>' % (anker, t('Vraag de AI-scan aan', 'Request the assessment')), kop)
    assert n == 1
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>' % x for x in p['faq'])
    meer = ''.join('<li><a href="%s">%s</a></li>' % x for x in p['meer'])
    body = f'''{kop}<main id="main" class="page">
<article class="doc as">
  <nav class="crumbs" aria-label="{t('Kruimelpad', 'Breadcrumb')}"><a href="{t('/', '/en/')}">ToolMatch</a> / <span>{p['crumb']}</span></nav>
  <h1>{p['h1']}</h1>
  <p class="answer">{p['answer']}</p>
  <div class="pcta"><a class="btn" href="#{anker}">{t('Vul de vragenlijst in', 'Fill in the questionnaire')}</a></div>
  <div class="as-feit"><div><b>{t('€149', '$149')}</b><span>{t('vaste prijs, excl. btw', 'fixed price, excluding tax')}</span></div><div><b>{t('5 minuten', '5 minutes')}</b><span>{t('om de vragenlijst in te vullen', 'to fill in the questionnaire')}</span></div><div><b>{t('3 werkdagen', '3 working days')}</b><span>{t('na betaling heb je het rapport', 'after payment you have the report')}</span></div></div>
{p['inhoud']}
{vragenlijst(nl)}
{p['na']}
<h2>{t('Veelgestelde vragen', 'Frequently asked questions')}</h2>
  <div class="faq">{faq}</div>
  <p class="byline">{t('Door', 'By')} {p['auteur']} · {t('bijgewerkt', 'updated')} <time datetime="{ISO}">{t(DNL, DEN)}</time></p>
  <nav class="meer" aria-label="{t('Meer onderwerpen', 'More topics')}"><h2>{t('Meer lezen', 'Read more')}</h2><ul>{meer}</ul></nav>
</article>
</main>'''
    foot = kp.footer(tpl)
    assert foot.count('</body>') == 1
    uit = h + body + foot.replace('</body>', f'<script src="/ai-scan.js?v={JSV}" defer></script>\n</body>')
    pad = os.path.join(kp.ROOT, p['pad'].strip('/'), 'index.html')
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    open(pad, 'w', encoding='utf-8').write(uit)
    print(p['pad'], len(p['title']), len(p['desc']))


if __name__ == '__main__':
    bouw(NL); bouw(EN)
