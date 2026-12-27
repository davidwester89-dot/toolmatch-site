# -*- coding: utf-8 -*-
"""Gratis contentkalender 2027, NL /contentkalender/ + EN /en/content-calendar-template/ (Dave 26-12-2026: bezoeker laat e-mailadres achter,
wij mailen de kalender via scripts/workers/tm-kalender.js op kalender.toolmatch.nl).
Zoekvolume Ahrefs 26-12: NL 'contentkalender' >1000 (Easy), 'inhaakkalender 2026' >1000, 'contentkalender maken/excel/template/downloaden',
'voorbeeld contentkalender', 'social media contentkalender', 'inhaakkalender (2027)' >100; VS 'content calendar template', 'social media calendar template',
'content calendar template google sheets', 'what is a content calendar', 'how to create a content calendar' >1000. Titels, koppen en FAQ volgen deze vragen.
Draai vanuit de repo-root: python3 scripts/contentkalender_pagina.py"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koopwoord_paginas as kp  # noqa: E402
from contentkalender_xlsx import DAGEN_NL, DAGEN_EN  # noqa: E402

ISO, DNL, DEN = '2026-12-26', '26 december 2026', '26 December 2026'
CSS = '''<style>
/* De actiebalk gaat over websites, niet over deze kalender */
.s27-balk{display:none}
.ck h1,.ck h2{hyphens:manual!important}
.doc.ck>*{max-width:760px;margin-left:auto;margin-right:auto}
.ck .ckform{position:static;margin:22px auto 26px;padding:22px}
.ckform label[for=kmail]{display:block;font-size:14px;color:var(--txt);margin-bottom:5px}
.ckrij{display:grid;grid-template-columns:1fr auto;gap:10px;align-items:start}
.ckform input[type=email]{min-height:50px;font-size:16px;margin:0}.ckrij .btn{width:auto;margin:0;min-height:50px;padding-left:22px;padding-right:22px}
.ckform .chk{font-size:14px;margin:12px 0 0;align-items:center}.ckform .chk input{width:20px;height:20px;margin:0;flex:none}
.ckform .kl{font-size:14px;margin:10px 0 0;color:var(--mut)}.ckform .msg{text-align:left;margin:10px 0 0;min-height:0}.ckform .msg:empty{display:none}
.ck figure{margin:24px auto}.ck figure img{display:block;width:100%;height:auto;border:1px solid var(--line2);border-radius:12px}
.ck .dagen td:first-child{white-space:nowrap}
@media(max-width:700px){.ck figure img{height:230px;object-fit:cover;object-position:left top}.ck .tabel table{min-width:0;font-size:14px}.ck .tabel th,.ck .tabel td{padding-left:6px;padding-right:6px}.ckrij{grid-template-columns:1fr}.ckrij .btn{width:100%}.ck .ckform{padding:18px 16px}}
</style>'''
MND = {'nl': 'jan feb mrt apr mei jun jul aug sep okt nov dec'.split(), 'en': 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()}
WK = {'nl': 'ma di wo do vr za zo'.split(), 'en': 'Mon Tue Wed Thu Fri Sat Sun'.split()}


def dagen(lang):
    nl = lang == 'nl'
    rij = lambda d: '%s %d %s' % (WK[lang][d.weekday()], d.day, MND[lang][d.month - 1]) if nl else '%s, %s %d' % (WK[lang][d.weekday()], MND[lang][d.month - 1], d.day)
    kop = ('Datum', 'Inhaakdag', 'Idee voor een bericht') if nl else ('Date', 'Key date', 'Post idea')
    return '<div class="tabel dagen"><table><thead><tr>%s</tr></thead><tbody>\n%s\n</tbody></table></div>' % (
        ''.join('<th>%s</th>' % k for k in kop), '\n'.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (rij(d), n, t) for d, n, t in (DAGEN_NL if nl else DAGEN_EN)))


NL = dict(
 lang='nl', pad='/contentkalender/', alt='/en/content-calendar-template/', auteur='Maarten Schouten',
 title='Contentkalender 2027: gratis template in Excel | ToolMatch',
 desc='Gratis contentkalender voor 2027 in Excel en Google Sheets, met 41 inhaakdagen en 20 ideeën voor berichten. Vul je e-mailadres in en wij mailen hem.',
 crumb='Contentkalender', h1='Contentkalender 2027: gratis in Excel',
 answer='Met deze contentkalender plan je je berichten voor social media een heel jaar vooruit. Voor elke dinsdag en donderdag in 2027 staat een regel klaar. De inhaakdagen en 20 ideeën voor berichten zitten erbij.',
 alt_img='De contentkalender in Excel, met per bericht de datum, het kanaal, het thema, de tekst en de status',
 inhoud='''<h2>Wat zit er in de contentkalender?</h2>
<ul><li><strong>Kalender.</strong> 104 regels, twee per week. Per bericht vul je het kanaal, het thema, de tekst en het beeld in.</li><li><strong>Inhaakdagen.</strong> 41 dagen in 2027. De kalender laat zelf zien welke dag eraan komt.</li><li><strong>Ideeën.</strong> 20 onderwerpen die bij bijna elk bedrijf passen.</li><li><strong>Overzicht.</strong> Per maand zie je hoeveel berichten klaarstaan en hoeveel er geplaatst zijn.</li></ul>
<h2>Hoe maak je een contentkalender?</h2>
<ol class="stappen"><li><strong>Kies drie of vier thema’s.</strong> Bijvoorbeeld je werk, tips, je team en vragen van klanten.</li><li><strong>Plaats op vaste dagen.</strong> Twee per week is genoeg. Liever dat elke week dan een week lang elke dag.</li><li><strong>Kies je inhaakdagen.</strong> Neem er één of twee per maand die echt bij je bedrijf passen.</li><li><strong>Schrijf een maand vooruit.</strong> Maak alle teksten in één keer. Dat gaat sneller dan elke week opnieuw beginnen.</li><li><strong>Plan de berichten in.</strong> Met Meta Business Suite zet je Instagram en Facebook gratis klaar.</li></ol>
<h2>Voorbeeld van een contentkalender</h2>
<p>Zo ziet januari eruit bij een schildersbedrijf. Het bedrijf is verzonnen.</p>
<div class="tabel"><table><thead><tr><th>Wanneer</th><th>Bericht</th><th>Thema</th></tr></thead><tbody>
<tr><td>Di 5 jan, 18:00</td><td>Binnen schilderen in de winter</td><td>Ons werk</td></tr>
<tr><td>Do 7 jan, 09:00</td><td>Voor en na: een trapgat</td><td>Ons werk</td></tr>
<tr><td>Di 12 jan, 18:00</td><td>Mat of zijdeglans?</td><td>Vraag van klant</td></tr>
<tr><td>Do 14 jan, 09:00</td><td>Een vrolijke kleur voor Blue Monday</td><td>Tips</td></tr>
<tr><td>Di 19 jan, 18:00</td><td>Vocht achter de verf herkennen</td><td>Tips</td></tr>
<tr><td>Do 21 jan, 09:00</td><td>Een dag mee in vijf foto’s</td><td>Ons team</td></tr>
<tr><td>Di 26 jan, 18:00</td><td>Wanneer plan je buitenwerk?</td><td>Aanbod</td></tr>
<tr><td>Do 28 jan, 09:00</td><td>Hoe lang duurt een woonkamer?</td><td>Vraag van klant</td></tr>
</tbody></table></div>
<p>Kom je niet op de tekst? Met de <a href="/social-media-posts-maken/">gratis postmaker</a> maak je in een halve minuut drie berichten over je onderwerp.</p>
<h2>Inhaakkalender 2027: alle dagen op een rij</h2>
<p>Dit zijn de inhaakdagen uit de kalender, met bij elke dag een idee. Je hoeft ze niet allemaal te gebruiken.</p>
''',
 endkop='Liever dat wij de berichten maken?', endtekst='Voor € 79 per maand krijg je elke maand 8 berichten met tekst en beeld, al ingevuld in je kalender. Je ziet eerst gratis twee berichten voor jouw bedrijf.',
 endknop=('/social-media-uitbesteden/', 'Bekijk social media uitbesteden'),
 faq=[('Wat is een contentkalender?', 'Een contentkalender is een overzicht van alle berichten die je gaat plaatsen. Per bericht staat erin wanneer het online gaat, op welk kanaal, waar het over gaat en of het al klaar is.'),
      ('Is deze contentkalender echt gratis?', 'Ja. Je vult je e-mailadres in en krijgt een mail met de downloadlink. Je zit nergens aan vast.'),
      ('Werkt de kalender ook in Google Sheets?', 'Ja. Zet het bestand in Google Drive en open het met Google Spreadsheets. De keuzelijsten en berekeningen blijven werken.'),
      ('Wat is een inhaakkalender?', 'Dat is een lijst met feestdagen en themadagen waar je een bericht over kunt maken, zoals Moederdag, Prinsjesdag of Dierendag. In onze contentkalender zit een inhaakkalender voor 2027.'),
      ('Hoe vaak moet je iets plaatsen op social media?', 'Voor een klein bedrijf is twee keer per week een goed begin. Belangrijker dan het aantal is dat je het volhoudt.'),
      ('Kan ik andere dagen kiezen dan dinsdag en donderdag?', 'Ja. Pas de datum aan in de kalender. De dag van de week en de inhaakdag veranderen dan mee.'),
      ('Wat doen jullie met mijn e-mailadres?', 'We sturen je de kalender en wissen je adres na 30 dagen. Alleen als je aanvinkt dat we je mogen mailen over hulp bij social media, bewaren we het langer.')],
 meer=[('/social-media-uitbesteden/', 'Social media uitbesteden'), ('/social-media-posts-maken/', 'Gratis social media posts maken'), ('/google-bedrijfsprofiel/', 'Google Bedrijfsprofiel'), ('/website-check/', 'Gratis website check'), ('/website-laten-maken/', 'Website laten maken')])

EN = dict(
 lang='en', pad='/en/content-calendar-template/', alt='/contentkalender/', auteur='Eva Dijkstra',
 title='Free content calendar template 2027 (Excel) | ToolMatch',
 desc='Free social media content calendar template for 2027, for Excel and Google Sheets, with 32 key dates and 20 post ideas. Enter your email and we’ll send it.',
 crumb='Content calendar template', h1='Free content calendar template for 2027',
 answer='This content calendar template lets you plan your social media posts for the whole year. There’s a row for every Tuesday and Thursday in 2027, plus US key dates and 20 post ideas. It works in Excel and Google Sheets.',
 alt_img='The content calendar in Excel, with the date, channel, theme, copy and status of each post',
 inhoud='''<h2>What’s in the social media calendar template?</h2>
<ul><li><strong>Calendar.</strong> 104 rows, two a week. For each post you fill in the channel, theme, copy and image.</li><li><strong>Key dates.</strong> 32 US holidays and other days in 2027. The calendar shows which one is coming up.</li><li><strong>Ideas.</strong> 20 topics that suit almost any business.</li><li><strong>Overview.</strong> See how many posts are ready and published each month.</li></ul>
<h2>How to create a social media content calendar</h2>
<ol class="stappen"><li><strong>Pick three or four themes.</strong> For example your work, tips, your team and customer questions.</li><li><strong>Choose fixed days.</strong> Two a week is enough. Better every week than every day for one week.</li><li><strong>Pick your key dates.</strong> Take one or two a month that really suit your business.</li><li><strong>Write a month ahead.</strong> Do all the copy in one go. It’s faster than starting over every week.</li><li><strong>Schedule the posts.</strong> Meta Business Suite lets you schedule Instagram and Facebook for free.</li></ol>
<h2>Content calendar example</h2>
<p>This is January for a painting company. The company is fictional.</p>
<div class="tabel"><table><thead><tr><th>When</th><th>Post</th><th>Theme</th></tr></thead><tbody>
<tr><td>Tue, Jan 5, 6 pm</td><td>Painting indoors in winter</td><td>Our work</td></tr>
<tr><td>Thu, Jan 7, 9 am</td><td>Before and after: a stairwell</td><td>Our work</td></tr>
<tr><td>Tue, Jan 12, 6 pm</td><td>Matte or satin?</td><td>Customer question</td></tr>
<tr><td>Thu, Jan 14, 9 am</td><td>Our hours on Martin Luther King Jr. Day</td><td>Offer</td></tr>
<tr><td>Tue, Jan 19, 6 pm</td><td>How to spot moisture behind paint</td><td>Tips</td></tr>
<tr><td>Thu, Jan 21, 9 am</td><td>A day at work in five photos</td><td>Our team</td></tr>
<tr><td>Tue, Jan 26, 6 pm</td><td>When to plan exterior work</td><td>Offer</td></tr>
<tr><td>Thu, Jan 28, 9 am</td><td>How long does a living room take?</td><td>Customer question</td></tr>
</tbody></table></div>
<p>Stuck on the copy? The <a href="/en/social-media-posts-with-ai/">free post maker</a> gives you three posts about your topic in half a minute.</p>
<h2>Social media holidays and key dates 2027</h2>
<p>These are the key dates in the template, each with a post idea. You don’t have to use them all.</p>
''',
 endkop='Want us to create the posts?', endtekst='For $79 a month you get 8 posts every month with copy and images, already filled in on your calendar. First you see two posts for your business, for free.',
 endknop=('/en/social-media-packages/', 'See the social media package'),
 faq=[('What is a content calendar?', 'A content calendar is an overview of all the posts you’re going to publish. For each post it shows when it goes live, on which channel, what it’s about and whether it’s ready.'),
      ('Is this content calendar template really free?', 'Yes. Enter your email and you’ll get a message with the download link. There’s no obligation.'),
      ('Does the template work in Google Sheets?', 'Yes. Upload the file to Google Drive and open it with Google Sheets. The dropdowns and formulas keep working.'),
      ('How often should a small business post on social media?', 'Twice a week is a good start. Keeping it up matters more than the number of posts.'),
      ('Can I use days other than Tuesday and Thursday?', 'Yes. Change the date in the calendar. The day of the week and the key date update with it.'),
      ('What do you do with my email address?', 'We send you the calendar and delete your address after 30 days. We only keep it longer if you tick the box saying we may email you about help with social media.')],
 meer=[('/en/social-media-packages/', 'Social media packages'), ('/en/social-media-posts-with-ai/', 'Free social media posts with AI'), ('/en/google-business-profile-setup/', 'Google Business Profile setup'), ('/en/website-grader/', 'Free website grader'), ('/en/website-for-small-business/', 'Small business website design')])

JS = '''<script>
(function(){var f=document.getElementById("kform"),m=document.getElementById("kmsg"),EN=document.documentElement.lang==="en",g=0;if(!f)return;
var K=function(l){if(window.ktKlik)window.ktKlik(l,"kalender","")},T=EN?{email:"Please enter a valid email address.",limiet:"You’ve already requested the calendar a few times today. Please check your inbox and spam folder.",fout:"Sending failed. Please try again later, or email us at info@toolmatch.nl.",bezig:"Sending…",ok:"Check your inbox! The calendar is on its way to ",spam:". Nothing there after a few minutes? Look in your spam folder."}:{email:"Vul een geldig e-mailadres in.",limiet:"Je hebt de kalender vandaag al een paar keer aangevraagd. Kijk in je inbox en bij ongewenste mail.",fout:"Versturen lukte niet. Probeer het later nog eens of mail ons op info@toolmatch.nl.",bezig:"Versturen…",ok:"Kijk in je mail! De kalender is onderweg naar ",spam:". Zie je na een paar minuten niets? Kijk dan bij ongewenste mail."};
var zeg=function(t,fout){m.textContent=t;m.style.color=fout?"#c0392b":"#1d7a3a"};
f.addEventListener("input",function(){if(g)return;g=1;if(window.ktStap)window.ktStap("kalender-start")});
f.addEventListener("submit",async function(e){e.preventDefault();var i=f.elements.email,b=f.querySelector("button"),a=i.value.trim();
if(!a||!i.checkValidity()){zeg(T.email,1);i.focus();return}
b.disabled=true;zeg(T.bezig);
try{var r=await fetch("https://kalender.toolmatch.nl/",{method:"POST",credentials:"omit",headers:{"Content-Type":"application/json"},body:JSON.stringify({email:a,taal:EN?"en":"nl",mag:f.elements.mag.checked,website:f.elements.website.value})}),j=await r.json();
if(j.ok){zeg(T.ok+a+T.spam);K(f.elements.mag.checked?"kalender-aangevraagd-mag":"kalender-aangevraagd");f.reset()}else{zeg(T[j.fout]||T.fout,1);K("kalender-fout")}}catch(x){zeg(T.fout,1);K("kalender-fout")}
b.disabled=false})})();
</script>'''


def formulier(nl):
    t = lambda a, b: a if nl else b
    return f'''<form class="formbox ckform" id="kform" novalidate>
  <p class="lpkop" id="{t('kalender', 'calendar')}">{t('Krijg de kalender in je mail', 'Get the calendar by email')}</p>
  <label for="kmail">{t('Je e-mailadres', 'Your email address')}</label>
  <div class="ckrij"><input id="kmail" name="email" type="email" required maxlength="150" autocomplete="email" aria-describedby="kmsg"><button class="btn" type="submit">{t('Stuur mij de kalender', 'Send me the calendar')}</button></div>
  <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
  <div class="chk"><input id="mag" name="mag" type="checkbox"><label for="mag" style="margin:0">{t('Jullie mogen me ook mailen over hulp bij social media', 'You may also email me about help with social media')}</label></div>
  <p class="msg" id="kmsg" role="status"></p>
  <p class="kl">{t('Gratis en geen nieuwsbrief. Lees onze <a href="/privacy.html#kalender">privacyverklaring</a>.', 'Free, and no newsletter. Read our <a href="/privacy.html#kalender">privacy statement</a>.')}</p>
</form>'''


def bouw(p):
    nl = p['lang'] == 'nl'
    t = lambda a, b: a if nl else b
    url, alt = 'https://toolmatch.nl' + p['pad'], 'https://toolmatch.nl' + p['alt']
    img = t('contentkalender-2027-voorbeeld', 'content-calendar-template-2027')
    h = kp.head(dict(p, datum=ISO), p['lang'], url, alt).replace('"datePublished": "2026-12-20"', '"datePublished": "%s"' % ISO)
    assert h.count('"image": "https://toolmatch.nl/og.jpg"') == 1
    h = h.replace('"image": "https://toolmatch.nl/og.jpg"', '"image": "https://toolmatch.nl/media/%s.webp"' % img).replace('</head>', CSS + '\n</head>')
    tpl = t('offertes-automatiseren-met-ai/index.html', 'en/automate-quotes-with-ai/index.html')
    anker, knop = t('kalender', 'calendar'), t('Stuur mij de kalender', 'Send me the calendar')
    kop, n = re.subn(r'<a class="btn sm" href="[^"]*">[^<]*</a>', '<a class="btn sm" href="#%s">%s</a>' % (anker, t('Gratis kalender', 'Free calendar')), kp.header_nav(tpl, p['alt']))
    assert n == 1
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>' % x for x in p['faq'])
    meer = ''.join('<li><a href="%s">%s</a></li>' % x for x in p['meer'])
    body = f'''{kop}<main id="main" class="page">
<article class="doc ck">
  <nav class="crumbs" aria-label="{t('Kruimelpad', 'Breadcrumb')}"><a href="{t('/', '/en/')}">ToolMatch</a> / <span>{p['crumb']}</span></nav>
  <h1>{p['h1']}</h1>
  <p class="answer">{p['answer']}</p>
{formulier(nl)}
  <figure><img src="/media/{img}.webp" srcset="/media/{img}-760.webp 760w, /media/{img}.webp 1520w" sizes="(max-width:700px) 790px, 760px" width="1520" height="@@H" alt="{p['alt_img']}" fetchpriority="high"></figure>
{p['inhoud']}{dagen(p['lang'])}
  <div class="pcta"><a class="btn" href="#{anker}">{knop}</a></div>
<h2>{t('Veelgestelde vragen', 'Frequently asked questions')}</h2>
  <div class="faq">{faq}</div>
  <div class="endcta"><h2>{p['endkop']}</h2><p>{p['endtekst']}</p><div class="pcta"><a class="btn" href="{p['endknop'][0]}">{p['endknop'][1]}</a></div></div>
  <p class="byline">{t('Door', 'By')} {p['auteur']} · {t('bijgewerkt', 'updated')} <time datetime="{ISO}">{t(DNL, DEN)}</time></p>
  <nav class="meer" aria-label="{t('Meer onderwerpen', 'More topics')}"><h2>{t('Meer lezen', 'Read more')}</h2><ul>{meer}</ul></nav>
</article>
</main>'''
    from PIL import Image
    body = body.replace('@@H', str(Image.open(os.path.join(kp.ROOT, 'media', img + '.webp')).height))
    foot = kp.footer(tpl)
    assert foot.count('</body>') == 1
    pad = os.path.join(kp.ROOT, p['pad'].strip('/'), 'index.html')
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    open(pad, 'w', encoding='utf-8').write(h + body + foot.replace('</body>', JS + '\n</body>'))
    print(p['pad'], len(p['title']), len(p['desc']), len(p['answer'].split()))


if __name__ == '__main__':
    bouw(NL); bouw(EN)
