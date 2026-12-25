import json, html, os, re, subprocess, hashlib, base64
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAANDEN_NL=['januari','februari','maart','april','mei','juni','juli','augustus','september','oktober','november','december']
def BUILD_ISO():
    # L7: PUSH_DATE/BUILD_DATE bij de check; zonder env de geplande dag (19-11, na livecheck abbdcf6).
    return os.environ.get('BUILD_DATE') or os.environ.get('PUSH_DATE') or '2026-11-19'
def BUILD_NL():
    y,m,d=BUILD_ISO().split('-')
    return f"{int(d)} {MAANDEN_NL[int(m)-1]} {y}"
# Cookiemuur: alleen /privacy/ heeft een bodywijziging (L7). Vast de mergedag, niet BUILD_DATE,
# anders herschrijft de L7-check de datum en glipt een verkeerde fallback erdoor.
PRIVACY_UPDATED='2026-12-03'
def PRIVACY_NL():
    y,m,d=PRIVACY_UPDATED.split('-')
    return f"{int(d)} {MAANDEN_NL[int(m)-1]} {y}"
# Trengo-partnerlink: alleen pagina's met een echte wijziging in deze hash.
# /ai-chatbot-website/: body (knop + partnerzin). /keuzehulp/: client-side via partnerlinks.js.
# Hubs niet tillen. lastmod gaat niet achteruit (beide stonden op 18-11).
TRENGO_PAD=('/ai-chatbot-website/','/keuzehulp/')
os.chdir(ROOT)
D='https://toolmatch.nl'
# Inline in <head>: Consent Mode v2 staat standaard op denied, en een bekende keuze verbergt de muur vóór de eerste paint.
# Versie 2 moet gelijk blijven aan CONSENT_VERSION in js/lib/consent.js. gtag.js zit hier niet in.
CONSENT_SRC="""(function(){
window.dataLayer=window.dataLayer||[];
if(!window.gtag)window.gtag=function(){window.dataLayer.push(arguments);};
window.gtag('consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
window.gtag('set','ads_data_redaction',true);
window.gtag('set','url_passthrough',false);
var KEY='tm-consent',VER=2,MAX=365*864e5;
function ok(c){if(!c||c.v!==VER||(c.choice!=='granted'&&c.choice!=='denied'))return false;var t=Date.parse(c.date);if(!isFinite(t))return false;var n=Date.now();return n-t<=MAX&&t-n<=864e5;}
function read(){try{if(ok(JSON.parse(localStorage.getItem(KEY))))return true;}catch(e){}try{var parts=('; '+document.cookie).split('; '+KEY+'=');if(parts.length<2)return false;return ok(JSON.parse(decodeURIComponent(parts.pop().split(';').shift())));}catch(e){return false;}}
if(read())document.documentElement.classList.add('consent-known');
})();"""
CONSENT_HASH=base64.b64encode(hashlib.sha256(CONSENT_SRC.encode()).digest()).decode()
CONSENT_TAG='<script>'+CONSENT_SRC+'</script>'
CSP=f'''<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'sha256-{CONSENT_HASH}' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://*.google-analytics.com https://www.googletagmanager.com; font-src 'self'; connect-src 'self' https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com https://klikteller.matchteller.workers.dev; base-uri 'self'; form-action 'self'; object-src 'none'">'''
MARK='<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="11" fill="#0f6e6e"/><path d="M11 21.5l6 6 12-13" fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M31 4.5l1.3 3.2 3.2 1.3-3.2 1.3L31 13.5l-1.3-3.2L26.5 9l3.2-1.3z" fill="#f0a83c"/></svg>'
CONSENT_WALL='''<section id="consent" class="consent" aria-labelledby="consent-title" aria-describedby="consent-text">
  <div class="consent-in">
    <p id="consent-text"><strong id="consent-title">Cookies</strong> Mogen we bezoeken meten met Google Analytics? Zonder toestemming plaatsen we geen statistiekcookies. <a href="/privacy/#cookies">Privacy en cookies</a></p>
    <div class="consent-btns">
      <button type="button" class="consent-btn" data-c="no">Alleen essentieel</button>
      <button type="button" class="consent-btn" data-c="yes">Accepteren</button>
    </div>
  </div>
</section>
'''
# BreadcrumbList voor de losse pagina's (Home › pagina), gelijk aan het zichtbare kruimelpad.
BC_LOSSE={'/over/':'Over ToolMatch','/partnerlinks/':'Partnerlinks','/contact/':'Contact','/disclaimer/':'Disclaimer','/privacy/':'Privacy en cookies'}
def bc_losse(path):
    if path not in BC_LOSSE: return ''
    crumb={"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":D+"/"},{"@type":"ListItem","position":2,"name":BC_LOSSE[path],"item":D+path}]}
    # Privacy kreeg op 9-11 een zichtbare tekstwijziging (directe partnerlink). Andere losse pagina's blijven een kale BreadcrumbList.
    if path=='/privacy/':
        ld={"@context":"https://schema.org","@graph":[{"@type":"WebPage","url":D+path,"name":BC_LOSSE[path],"inLanguage":"nl-NL","dateModified":PRIVACY_UPDATED},crumb]}
    else:
        ld={"@context":"https://schema.org",**crumb}
    return '<script type="application/ld+json">\n'+json.dumps(ld,ensure_ascii=False,indent=1)+'\n</script>\n'
def head(path,title,desc,ogt,extra=''):
    extra=bc_losse(path)+extra
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{CSP}
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="impact-site-verification" value="4cedf3a1-b7d3-4bae-8898-6a31939e1d08">
<meta name="e08923fead07e26" content="c805cc3c2262098e1a99fce841da04b0" />
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{D}{path}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#0f6e6e">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:site_name" content="ToolMatch">
<meta property="og:locale" content="nl_NL">
<meta property="og:type" content="website">
<meta property="og:title" content="{ogt}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{D}{path}">
<meta property="og:image" content="{D}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ToolMatch: de juiste (AI-)tools voor ondernemers">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/inter-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<script src="/js/nav.js" defer></script>
{CONSENT_TAG}
{extra}</head>
<body>
<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="site">
  <div class="wrap">
    <a class="logo" href="/" aria-label="ToolMatch, naar de homepage">{MARK}<span>Tool<b>Match</b></span></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="main-menu" hidden>Menu</button>
    <nav class="main" id="main-menu" aria-label="Hoofdmenu">
      <a href="/#categorieen">Categorieën</a>
      <a href="/vergelijken/">Vergelijken</a>
      <a href="/gids/">Gidsen</a>
      <a href="/over/">Over</a>
      <a class="nav-cta" href="/keuzehulp/">Start&nbsp;<span class="nm">de&nbsp;</span>keuzehulp</a>
    </nav>
  </div>
</header>
'''
FOOT_T=f'''<footer class="site">
  <div class="wrap">
    <div class="cols">
      <div>
        <a class="logo" href="/" aria-label="ToolMatch, naar de homepage">{MARK}<span>Tool<b>Match</b></span></a>
        <p>De juiste (AI-)tools voor ondernemers: onafhankelijk, met echte kosten en privacy als criterium.</p>
      </div>
      <nav aria-label="Over ToolMatch">
        <p class="fh">ToolMatch</p>
        <ul>
          <li><a href="/keuzehulp/">Keuzehulp</a></li>
          <li><a href="/over/">Over ToolMatch</a></li>
          <li><a href="/#zo-vergelijken-we">Zo vergelijken wij</a></li>
          <li><a href="/partnerlinks/">Partnerlinks</a></li>
          <li><a href="/#faq">Veelgestelde vragen</a></li>
        </ul>
      </nav>
      <nav aria-label="Privacy en contact">
        <p class="fh">Privacy en contact</p>
        <ul>
          <li><a href="/contact/">Contact</a></li>
          <li><a href="/privacy/">Privacy en cookies</a></li>
          <li><a href="/disclaimer/">Disclaimer</a></li>
          <li><a href="/privacy/#cookies" data-consent-open>Cookie-instellingen</a></li>
          <li><a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a></li>
        </ul>
      </nav>
    </div>
    <div class="net">
      <p class="fh">Ook van ons</p>
      <ul>
        <li><a href="https://boekhoudmatch.nl/" rel="noopener">Boekhoud<b>Match</b>.nl</a> <span>· Boekhoudprogramma kiezen</span></li>
        <li><a href="https://shopmatch.nl/" rel="noopener">Shop<b>Match</b>.nl</a> <span>· Webshopplatform kiezen</span></li>
        <li><a href="https://kassamatch.nl/" rel="noopener">Kassa<b>Match</b>.nl</a> <span>· Kassasysteem kiezen</span></li>
        <li><a href="https://matchcheck.nl/" rel="noopener">Onderdeel van <b>Matchcheck</b></a> <span>· Alle vergelijkers</span></li>
      </ul>
    </div>
    <p class="fine">© 2026 ToolMatch — alle rechten voorbehouden · <a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a></p>
  </div>
</footer>
{CONSENT_WALL}@@SCRIPTS@@
</body>
</html>
'''
def foot(js='/js/consent.js'): return FOOT_T.replace('@@SCRIPTS@@',f'<script type="module" src="{js}"></script>')
FOOT=foot()
def ico(p): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
CATS=[
('AI-assistenten','<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>','Een algemene AI-assistent voor schrijven, samenvatten en uitzoeken. Kijk eerst wat er al in je Microsoft 365 of Google Workspace zit.',[('/ai-assistenten/','AI-assistenten zoals ChatGPT en Copilot')],''),
('AI-schrijf- en tekstassistenten','<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>','Hulp bij het schrijven en herschrijven van teksten voor je website, blog of LinkedIn. Handig als eerste opzet, maar je eigen controle blijft nodig.',[('/ai-tekst-schrijven/','AI-schrijf- en tekstassistenten')],''),
('AI voor offertes en mail','<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>','Tools die je helpen sneller een offerte, voorstel of zakelijke mail op te stellen. Vaak zitten ze al in je mailprogramma.',[('/ai-mail-en-offertes/','AI voor offertes en mail')],''),
('Facturatie &amp; boekhouding','<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6"/><path d="M8 13h8M8 17h5"/>','Facturen maken, bonnetjes verwerken en je btw-aangifte voorbereiden. Sommige pakketten gebruiken AI om bonnetjes en banktransacties te herkennen.',[],'<span class="xlink">Ben je zzp\'er en zoek je een boekhoudprogramma? Op <a href="https://boekhoudmatch.nl/boekhoudprogramma-kiezen/" rel="noopener">BoekhoudMatch</a> vergelijk je ze op prijs en functies.</span>'),
('Planning &amp; agenda','<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>','Klanten zelf een moment laten kiezen in je agenda. Let op koppelingen met de agenda die je nu al gebruikt.',[('/online-afspraken-plannen/','afspraken laten inplannen')],''),
('CRM &amp; klantbeheer','<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0"/><path d="M17 11h5M19.5 8.5v5"/>','Klantgegevens, contactmomenten en lopende offertes op één plek. Voor een klein bedrijf is een eenvoudig systeem vaak genoeg.',[('/crm-klein-bedrijf/','CRM voor een klein bedrijf')],''),
('Transcriptie &amp; notuleren','<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v4"/>','Gesprekken en online meetings laten uitschrijven en samenvatten. Check hoe goed een tool Nederlands verstaat en waar de opnames worden bewaard.',[('/ai-notuleren/','meetings laten notuleren')],''),
('Ontwerp &amp; social media','<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="m21 15-5-5L5 21"/>','Visuals, presentaties en posts maken en inplannen. Vaak is er een gratis versie, met extra\'s alleen in het betaalde abonnement.',[('/ai-afbeeldingen-en-ontwerp/','visuals en presentaties maken'),('/ai-presentatie-maken/','presentaties maken met AI'),('/social-media-inplannen/','posts vooruit inplannen')],''),
('Automatisering (no-code)','<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>','Losse apps aan elkaar koppelen zodat terugkerend werk vanzelf gaat, zonder te programmeren. Kijk goed hoe de kosten meegroeien met het aantal taken.',[('/automatiseren-zonder-code/','apps koppelen zonder code')],''),
('Chatbot op je website','<circle cx="12" cy="12" r="9"/><path d="M8 10h.01M12 10h.01M16 10h.01"/><path d="M8 15c1.2 1 2.5 1.5 4 1.5s2.8-.5 4-1.5"/>','Een chatbot die vragen van klanten beantwoordt, ook buiten kantoortijd. Regel wel dat een klant altijd een mens kan bereiken.',[('/ai-chatbot-website/','een chatbot op je website')],''),
('Vertalen','<path d="M4 5h8M8 3v2M5 11c2-1 4-3.5 5-6M6 7c1 2 3 3.5 5 4"/><path d="m12 21 4.5-10 4.5 10M13.5 18h6"/>','Mails, teksten en documenten vertalen met AI. Laat een belangrijke vertaling altijd nalezen door iemand die de taal goed kent.',[('/ai-vertalen/','teksten en documenten vertalen')],''),
('Website &amp; bezoekers','<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>','Een website maken met AI, en zien welke bedrijven hem bezoeken. Let op de verlengprijs en op wat de AVG van je vraagt.',[('/ai-website-maken/','een website maken met AI'),('/websitebezoekers-herkennen/','websitebezoekers herkennen')],''),
('Data &amp; analyse','<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/>','Je cijfers laten analyseren met AI of in een dashboard zetten, zonder dat je data-analist bent.',[('/ai-data-analyse/','je cijfers in een dashboard')],''),
]
METH=[
('Onafhankelijk','<path d="M12 3v18M5 7h14"/><path d="M5 7l-3 7a3.5 3.5 0 0 0 6 0zM19 7l-3 7a3.5 3.5 0 0 0 6 0z"/>','De volgorde volgt uit wat bij jouw situatie past. Een vergoeding van een aanbieder verandert daar niets aan. Partnerlinks worden bij de knoppen vermeld.'),
('Privacy en AVG','<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="m9 12 2 2 4-4"/>','We kijken waar een tool je gegevens opslaat (in de EU of daarbuiten), of er een verwerkersovereenkomst is en of je invoer wordt gebruikt om AI te trainen. Dat kan net zo zwaar wegen als de prijs.'),
('Echte kosten per maand','<rect x="2" y="6" width="20" height="13" rx="2"/><path d="M2 10h20M6 15h4"/>','We rekenen met wat je echt betaalt: per maand, inclusief of exclusief btw zoals de aanbieder het vermeldt, en met de beperkingen van een gratis versie. Bij elke prijs staat de bron en de datum waarop we keken.'),
]
QS=[
('Wat gebeurt er met je gegevens?','Lees waar de gegevens worden opgeslagen, of de aanbieder je invoer gebruikt om zijn AI-model te trainen en of je dat kunt uitzetten. Werk je met gegevens van klanten, vraag dan naar een verwerkersovereenkomst. Lees <a href="/gids/ai-veilig-gebruiken/">wat er met je gegevens gebeurt</a> en wat je kunt instellen.'),
('Wat kost het echt?','Kijk verder dan de prijs op de homepage. Gaat het om een maand- of jaarprijs, is het met of zonder btw, en wat zit er niet in de gratis versie? Tel ook mee wat je al betaalt: misschien zit de functie al in een tool die je hebt. Zie <a href="/gids/wat-kosten-ai-abonnementen/">wat AI-abonnementen echt kosten</a>.'),
('Hoe kom je er weer vanaf?','Check de opzegtermijn, of een jaarabonnement automatisch verlengt en of je je eigen gegevens kunt exporteren voordat je stopt.'),
('Werkt het goed in het Nederlands?','Niet elke tool schrijft, verstaat of vat Nederlands even goed samen. Probeer het met een echte opdracht uit je eigen werk, liefst in een gratis proefperiode.'),
('Past het bij wat je al gebruikt?','Een tool die niet koppelt met je mail, agenda of boekhouding levert vaak extra werk op. Kijk welke koppelingen er zijn, en of die in jouw abonnement zitten.'),
]
FAQ=[
('Wat is ToolMatch?','ToolMatch is een Nederlandse site die ondernemers helpt om de juiste (AI-)tools te kiezen: voor tekst, offertes, facturatie, planning, klantbeheer, notuleren, ontwerp en automatisering. We kijken naar wat je werk vraagt, wat een tool echt per maand kost en hoe er met je gegevens wordt omgegaan.'),
('Voor wie is ToolMatch bedoeld?','Voor ondernemers die zelf hun tools kiezen: van zzp\'ers en freelancers tot kleine bedrijven met een paar mensen. Je hebt geen technische kennis nodig.'),
('Kost ToolMatch iets?','Nee. ToolMatch is gratis te gebruiken en je hebt geen account nodig.'),
('Verdient ToolMatch aan de tools die jullie noemen?','Soms. Bij een deel van de knoppen staat een partnerlink, bijvoorbeeld de knop naar Hostinger op <a href="/ai-website-maken/">AI website maken</a>. Klik je daarop en neem je een abonnement, dan kan ToolMatch een vergoeding krijgen; voor jou verandert de prijs daardoor niet. Bij zo\'n knop staat een korte vermelding. In overzichten staan partners bovenaan, met de tag Partner. Partnerlinks tellen niet mee in de uitkomst van de keuzehulp. Meer uitleg staat op <a href="/partnerlinks/">partnerlinks</a>.'),
('Mag ik gegevens van klanten in een AI-tool zetten?','Dat hangt af van de tool en van wat je erin zet. Gaat het om persoonsgegevens, dan geldt de AVG en ben jij verantwoordelijk voor wat ermee gebeurt. Kijk daarom of de aanbieder een verwerkersovereenkomst biedt, waar de gegevens worden opgeslagen en of je invoer wordt gebruikt om het AI-model te trainen. Twijfel je, laat persoonsgegevens dan weg.'),
]
ld={"@context":"https://schema.org","@graph":[
{"@type":"Organization","@id":D+"/#organization","name":"ToolMatch","url":D+"/","logo":D+"/favicon.svg","email":"info@toolmatch.nl","description":"Onafhankelijke Nederlandse site die ondernemers helpt de juiste (AI-)tools te kiezen.","contactPoint":{"@type":"ContactPoint","email":"info@toolmatch.nl","contactType":"customer support","availableLanguage":"nl"}},
{"@type":"WebSite","@id":D+"/#website","url":D+"/","name":"ToolMatch","description":"De juiste (AI-)tools voor ondernemers.","inLanguage":"nl-NL","publisher":{"@id":D+"/#organization"}},
{"@type":"FAQPage","@id":D+"/#faq","inLanguage":"nl-NL","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub(r'<[^>]+>','',a)}} for q,a in FAQ]}]}
LD='<script type="application/ld+json">\n'+json.dumps(ld,ensure_ascii=False,indent=1)+'\n</script>\n'
CHECK='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="#0f6e6e"/><path d="m7.5 12.5 3 3 6-6.5" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ART=open('scripts/hero.svg').read()
def catlinks(ls): return ('\n          <ul class="go-l">'+''.join(f'<li><a href="{h}">{a}</a></li>' for h,a in ls)+'</ul>') if ls else ''
cats=''.join(f'''        <article class="cat">
          <div class="ico">{ico(p)}</div>
          <h3>{t}</h3>
          <p>{d}</p>{catlinks(ls)}{x}
        </article>
''' for t,p,d,ls,x in CATS)
meth=''.join(f'''        <div class="m">
          <span class="num" data-n="0{i+1}" aria-hidden="true"></span>
          <div class="mi">{ico(p)}</div>
          <h3>{t}</h3>
          <p>{d}</p>
        </div>
''' for i,(t,p,d) in enumerate(METH))
qs=''.join(f'          <li><div><h3>{q}</h3><p>{a}</p></div></li>\n' for q,a in QS)
faq=''.join(f'      <details>\n        <summary>{q}</summary>\n        <p>{a}</p>\n      </details>\n' for q,a in FAQ)
# Home in de volgorde van BoekhoudMatch (2-12-2026): vraag 1, tools per situatie (partners, met tag), categorieën, werkwijze.
HPTAG='<span class="ptag">Partner<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M5 10.5l3 3 7-7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
Q1_OPTS=[('schrijven','Teksten schrijven'),('notuleren','Vergaderen en notuleren'),('klantcontact','Klantcontact en chatbot'),('automatiseren','Werk automatiseren'),('beeld','Beeld en design'),('data','Data en analyse')]
Q1=f'''  <div class="wrap qwrap"><div class="hero-q"><p class="hero-q-step">Vraag 1 van 5</p><p class="hero-q-title" id="hq">Waar wil je vooral hulp bij?</p><div class="hero-q-opts" role="group" aria-labelledby="hq">{''.join(f'<a class="choice" href="/keuzehulp/?doel={v}" rel="nofollow" data-cta="home_q1"><span class="choice-lbl">{l}</span></a>' for v,l in Q1_OPTS)}</div></div></div>
'''
# (id, situatie, naam, prijsregel, punten, vergelijkingspagina, knoptekst). Feiten uit js/lib/tools.js; partnerlink uit js/lib/partnerlinks.js.
HPICKS=[
('calcom','Afspraken laten inplannen','Cal.com','Gratis versie voor één persoon',['Plannen voor teams','Klanten kiezen zelf een moment'],'/online-afspraken-plannen/','Bekijk Cal.com'),
('simplybook','Boekingen voor je salon','SimplyBook.me','Gratis versie',['Eigen boekingswebsite','In hogere plannen ook betalingen en aanbetalingen'],'/boekingssysteem-salon/','Bekijk SimplyBook.me'),
('metricool','Social media inplannen','Metricool','Gratis versie voor één merk',['Plannen en analyseren','Starter: vanaf € 16 per maand bij jaarbetaling'],'/social-media-inplannen/','Bekijk Metricool'),
('make','Werk automatiseren','Make','Gratis versie',['Visuele bouwer voor automatiseringen','Veel controle over elke stap'],'/automatiseren-zonder-code/','Bekijk Make'),
('gemini','AI in Gmail en Documenten','Gemini in Google Workspace','Business Starter: € 8,10 per gebruiker per maand',['Vanaf Business Starter in Gmail en als chat','Vanaf Business Standard ook in Documenten en Meet'],'/ai-assistenten/','Bekijk Gemini'),
('trengo','Eén inbox voor klantcontact','Trengo','Boost: € 299 per maand bij jaarbetaling',['Mail, WhatsApp, chat en social in één inbox','10 gebruikers inbegrepen'],'/ai-chatbot-website/','Bekijk Trengo'),
]
def _hpick(i,sit,naam,prijs,pts,pag,knop):
    # Knop naar de vergelijking: daar staat de partner vooraan, met partnerknop en partnerzin (geen extra uitgaande links op home).
    return f'''        <article class="pick"><p class="pick-badge">{sit}</p><h3 class="pick-name">{naam}{HPTAG}</h3><p class="pick-price">{prijs}</p><ul class="pick-pts">{''.join(f'<li>{p}</li>' for p in pts)}</ul><div class="pick-act"><a class="btn" href="{pag}">{knop}</a></div></article>
'''
HPICKS_HTML=f'''  <section class="sec picks-sec" aria-labelledby="h-picks">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow">Per situatie</span>
        <h2 id="h-picks">Tools per situatie</h2>
        <p>Wat bij jou past, zie je in de vergelijking per categorie of in de keuzehulp.</p>
      </div>
      <div class="picks out">
{''.join(_hpick(*x) for x in HPICKS)}        <article class="pick pick-q"><p class="pick-badge">Twijfel je nog?</p><h3 class="pick-name">De keuzehulp</h3><p class="pick-price">5 vragen</p><ul class="pick-pts"><li>Wat je wilt doen</li><li>Budget en aantal mensen</li><li>Opslag in de EU</li></ul><div class="pick-act"><a class="btn" href="/keuzehulp/" data-cta="home_pick">Start de keuzehulp</a></div></article>
      </div>
    </div>
  </section>
'''
HBAND='''  <section class="sec" id="klaar" aria-labelledby="h-klaar">
    <div class="wrap">
      <div class="cta-band">
        <div>
          <h2 id="h-klaar">Klaar om te kiezen?</h2>
          <p>Vijf vragen over je werk, je budget en je gegevens. Je ziet direct welke tools passen.</p>
        </div>
        <a class="btn" href="/keuzehulp/" data-cta="home_band">Start de keuzehulp</a>
      </div>
    </div>
  </section>
'''
TITLE="AI-tools voor ondernemers: kies wat past | ToolMatch"
DESC="Welke (AI-)tools heb je als ondernemer echt nodig? ToolMatch helpt je kiezen op wat je doet, wat het per maand kost en waar je gegevens staan."
idx=head('/',TITLE,DESC,"ToolMatch: de juiste (AI-)tools voor ondernemers",LD)+f'''
<main id="inhoud">
  <section class="hero" aria-labelledby="h1">
    <div class="wrap">
      <div>
        <p class="h1-brand">Tool<b>Match</b>.nl</p>
        <h1 id="h1">Kies de <span class="hl">(AI-)tools</span> die je werk écht lichter maken</h1>
        <p class="lead">Er komen steeds nieuwe AI-tools bij, en veel ervan werken met een maandabonnement. ToolMatch helpt je als ondernemer kiezen wat je echt nodig hebt. Zo verspil je geen geld aan dubbele abonnementen en geen tijd aan tools die niet bij je werk passen.</p>
        <div class="actions">
          <a class="btn" href="/keuzehulp/">Start de keuzehulp <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
          <a class="btn ghost" href="#categorieen">Bekijk de categorieën</a>
        </div>
        <ul class="trust">
          <li>{CHECK}Onafhankelijk</li>
          <li>{CHECK}Echte kosten per maand</li>
          <li>{CHECK}Privacy en AVG als criterium</li>
        </ul>
      </div>
      <div class="hero-art">
{ART}
      </div>
    </div>
  </section>
{Q1}
{HPICKS_HTML}
  <section class="sec" id="categorieen" aria-labelledby="h-cat">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow">Categorieën</span>
        <h2 id="h-cat">Kies een categorie</h2>
        <p>Per categorie zetten we de tools naast elkaar, met wat ze kosten, waar je gegevens staan en de bron bij elke prijs. Weet je nog niet waar je moet beginnen? <a href="/keuzehulp/">Doe de keuzehulp in 5 vragen</a>.</p>
      </div>
      <div class="cats">
{cats}      </div>
      <p class="hub-l">Twee bekende tools naast elkaar? Bekijk <a href="/vergelijken/">alle vergelijkingen</a>.</p>
    </div>
  </section>

  <section class="sec tint" id="zo-vergelijken-we" aria-labelledby="h-zo">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow">Werkwijze</span>
        <h2 id="h-zo">Zo vergelijken wij</h2>
        <p>Een vergelijking heb je alleen iets aan als je hem kunt vertrouwen. Daarom houden we ons aan drie vaste regels.</p>
      </div>
      <div class="method">
{meth}      </div>
      <div class="pledge">{ico('<circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16.5v.01"/>')}<p>We verzinnen geen cijfers, beoordelingen of reviews. Weten we iets niet zeker, dan schrijven we dat erbij.</p></div>
    </div>
  </section>

  <section class="sec warm" id="vijf-vragen" aria-labelledby="h-vragen">
    <div class="wrap split">
      <div class="sec-head">
        <span class="eyebrow">Checklist</span>
        <h2 id="h-vragen">5 vragen voordat je een AI-tool kiest</h2>
        <p>Een proefperiode is snel gestart, een abonnement nog sneller vergeten. Loop deze vragen even langs voordat je ergens je gegevens of je creditcard invult. Meer uitleg staat in onze <a href="/gids/">gidsen over veilig en slim AI gebruiken</a>.</p>
      </div>
      <ol class="qs">
{qs}      </ol>
    </div>
  </section>

  <section class="sec" id="faq" aria-labelledby="h-faq">
    <div class="wrap faq">
      <div class="sec-head">
        <span class="eyebrow">Veelgestelde vragen</span>
        <h2 id="h-faq">Goed om te weten</h2>
      </div>
{faq}      <p class="note">Redactie ToolMatch · bijgewerkt op 2 december 2026</p>
    </div>
  </section>

{HBAND}
  <section class="sec tint" id="contact" aria-labelledby="h-contact">
    <div class="wrap">
      <div class="cta-band">
        <div>
          <h2 id="h-contact">Een vraag, een tip of een fout gezien?</h2>
          <p>Mail ons op info@toolmatch.nl. We lezen alles en werken de site bij als iets niet klopt.</p>
        </div>
        <a class="btn" href="mailto:info@toolmatch.nl">Mail info@toolmatch.nl</a>
      </div>
    </div>
  </section>
</main>

'''+FOOT
open('index.html','w').write(idx)

def sub(path,title,desc,crumb,h1,lead,body):
    return head(path,title,desc,title)+f'''
<main id="inhoud">
  <section class="page-hero">
    <div class="wrap">
      <p class="crumbs"><a href="/">Home</a> › {crumb}</p>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </div>
  </section>
  <div class="wrap">
    <div class="prose">
{body}
    </div>
  </div>
</main>

'''+FOOT
PRIV=f'''      <h2 id="cookies">Cookies en statistieken</h2>
      <p>Als je de site voor het eerst bezoekt, vragen we in een venster of je cookies voor statistieken goedvindt. Je kiest zelf: <strong>Accepteren</strong> of <strong>Alleen essentieel</strong>. De knoppen zijn gelijk. Tot je kiest, is de pagina erachter niet te gebruiken.</p>
      <ul>
        <li><strong>Alleen essentieel.</strong> Dan laden we geen statistieken. Er gaat geen verzoek naar Google en we plaatsen geen Analytics-cookies.</li>
        <li><strong>Accepteren.</strong> Dan meten we met Google Analytics 4 hoe de site wordt gebruikt, bijvoorbeeld welke pagina's worden bekeken. Google Analytics zet daarvoor cookies (_ga en _ga_…), die maximaal 12 maanden bewaard blijven.</li>
      </ul>
      <p>We hebben Google Analytics zo ingesteld dat er geen advertentiegegevens worden gedeeld: Google-signalen en advertentiepersonalisatie staan uit, en meten start pas na Accepteren. We sturen alleen het adres van de pagina mee, zonder de extra tekst achter het vraagteken.</p>
      <div class="tbl">
        <table class="cookies">
          <caption class="sr">Cookies op ToolMatch</caption>
          <thead>
            <tr><th>Cookie</th><th>Doel</th><th>Bewaartermijn</th></tr>
          </thead>
          <tbody>
            <tr><td>tm-consent</td><td>Onthoudt je keuze (essentieel). Dezelfde keuze staat ook in de browseropslag onder de sleutel tm-consent.</td><td>12 maanden</td></tr>
            <tr><td>_ga en _ga_…</td><td>Statistieken via Google Analytics 4. Alleen na Accepteren.</td><td>maximaal 12 maanden</td></tr>
          </tbody>
        </table>
      </div>
      <p>Na 12 maanden, of als deze uitleg verandert, vragen we je keuze opnieuw.</p>
      <p><strong>Van gedachten veranderd?</strong> Via <a href="/privacy/#cookies" data-consent-open>Cookie-instellingen</a> (ook onderaan elke pagina) pas je je keuze aan. Kies je Alleen essentieel, dan stoppen de statistieken en wissen we de Analytics-cookies.</p>

      <h2>Geen account, geen nieuwsbrief</h2>
      <p>Je hoeft geen account aan te maken en er is geen nieuwsbrief. Je antwoorden in de keuzehulp blijven in je browser en staan alleen in de adresbalk; die tekst sturen we nooit naar Google.</p>

      <h2>Links naar aanbieders</h2>
      <p>Klik je door naar een aanbieder of neem je daar een abonnement, dan geldt de privacyverklaring van die aanbieder.</p>
      <p>Partnerlinks worden bij de knoppen vermeld. Sommige lopen via een affiliatenetwerk (Daisycon of Impact). Dat netwerk plaatst op zijn eigen domein een cookie of klik-ID, om vast te leggen dat je via ToolMatch kwam. Andere partnerlinks gaan rechtstreeks naar de aanbieder (nu Make, Cal.com, Metricool en SimplyBook.me, via een trackingcode in de link); dan kan de aanbieder zelf op het eigen domein een cookie of klik-ID zetten. Sluit je iets af, dan kunnen wij daardoor een vergoeding krijgen. Het netwerk of de aanbieder is zelf verantwoordelijk voor die gegevens; zie het privacybeleid van <a href="https://daisycon.com/en/legal-information/privacy-policy/" rel="noopener">Daisycon</a>, <a href="https://impact.com/privacy-policy/" rel="noopener">Impact</a>, <a href="https://www.make.com/en/privacy-notice" rel="noopener">Make</a>, <a href="https://cal.com/privacy" rel="noopener">Cal.com</a>, <a href="https://metricool.com/privacy-policy/" rel="noopener">Metricool</a> en <a href="https://simplybook.me/en/policy" rel="noopener">SimplyBook.me</a>.</p>
      <p><strong>Klikteller.</strong> Klik je op een link naar een aanbieder, dan tellen we die klik anoniem: alleen de datum, de pagina en de aanbieder. Zonder cookies en zonder IP-adres of ander kenmerk van jou, dus ook zonder toestemming. Grond: gerechtvaardigd belang (artikel 6 lid 1 sub f AVG), namelijk weten welke vergelijkingen bezoekers echt verder helpen. De telling loopt via Cloudflare (Cloudflare, Inc. doet mee aan het EU-US Data Privacy Framework). Cloudflare ziet technisch je IP-adres om het verzoek af te handelen, maar wij ontvangen en bewaren het niet.</p>

      <h2>Als je ons mailt</h2>
      <p>Mail je naar <a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a>, dan gebruiken we je mailadres en je bericht alleen om je te antwoorden. We delen ze met niemand.</p>

      <h2>Hosting</h2>
      <p>De site draait op GitHub Pages. Zoals bij elke website verwerkt de hostingpartij technische gegevens, zoals je IP-adres, om de pagina's te kunnen tonen en de site te beveiligen.</p>

      <h2>Je rechten</h2>
      <p>Je mag vragen welke gegevens we van je hebben en vragen om ze te laten verwijderen. Mail daarvoor naar <a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a>. Ben je het niet eens met hoe we met je gegevens omgaan, dan kun je een klacht indienen bij de <a href="https://www.autoriteitpersoonsgegevens.nl/" rel="noopener">Autoriteit Persoonsgegevens</a>.</p>

      <p class="note">Redactie ToolMatch · bijgewerkt op {PRIVACY_NL()}</p>'''
OVER='''      <h2>Wie we zijn</h2>
      <p>Bij ToolMatch zoeken we uit wat tools echt doen, wat ze per maand kosten en hoe ze met je gegevens omgaan. Dat zetten we in gewone taal op een rij, voor ondernemers die zelf hun tools kiezen: van zzp'ers tot kleine teams.</p>

      <h2>Zo werken we</h2>
      <ul>
        <li><strong>Eerlijke keuzehulp.</strong> De uitkomst van de keuzehulp volgt uit wat bij jouw situatie past, nooit uit een vergoeding. In overzichten staan partners bovenaan, met de tag Partner.</li>
        <li><strong>Partnerlinks herkenbaar.</strong> Partnerlinks worden bij de knoppen vermeld. Hoe dat werkt, lees je op <a href="/partnerlinks/">partnerlinks</a>.</li>
        <li><strong>Alleen echte gegevens.</strong> Prijzen en functies halen we bij de aanbieder zelf, met de bron en de datum erbij. We verzinnen geen cijfers, beoordelingen of reviews.</li>
        <li><strong>Privacy telt mee.</strong> Waar je gegevens staan en wat een tool ermee doet, weegt mee in onze vergelijkingen.</li>
      </ul>

      <h2>Contact</h2>
      <p>Een vraag, een tip of een fout gezien? Mail naar <a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a>.</p>

      <p class="note">Redactie ToolMatch · bijgewerkt op 2 december 2026</p>'''
open('privacy/index.html','w').write(sub('/privacy/','Privacy en cookies | ToolMatch','Hoe ToolMatch met je gegevens omgaat: statistieken alleen na Accepteren, en je keuze 12 maanden in browser en cookie.','Privacy en cookies','Privacy en cookies','ToolMatch verzamelt zo min mogelijk. Tot je een keuze maakt plaatsen we geen cookies en meten we niets.',PRIV))
open('over/index.html','w').write(sub('/over/','Over ToolMatch: wie we zijn en hoe we werken','ToolMatch helpt ondernemers de juiste (AI-)tools kiezen. Lees hoe ToolMatch werkt: onafhankelijk, met echte prijzen en privacy als criterium.','Over ToolMatch','Over ToolMatch','ToolMatch helpt ondernemers de juiste (AI-)tools te kiezen, zonder geld en tijd te verspillen aan abonnementen die niet bij hun werk passen.',OVER))
exec(open('scripts/pages.py').read())
exec(open('scripts/spokes.py').read())
exec(open('scripts/website_leads.py').read())
exec(open('scripts/ai_presentatie.py').read())
exec(open('scripts/canva_ondernemers.py').read())
exec(open('scripts/boekingssysteem_salon.py').read())
exec(open('scripts/nordvpn_ondernemers.py').read())
exec(open('scripts/leadinfo_prijs.py').read())
exec(open('scripts/simplybook_prijzen.py').read())
exec(open('scripts/partnerblogs_1512.py').read())
exec(open('scripts/partnerblogs_1612.py').read())
exec(open('scripts/partnerblogs_1712.py').read())
exec(open('scripts/crm_blog_2112.py').read())
exec(open('scripts/aitoolmatch_links.py').read())
exec(open('scripts/aeo_0612.py').read())
exec(open('scripts/audit_0612.py').read())
exec(open('scripts/auteurs_0612.py').read())
URLS+=SPOKES
# Pagina's met schema-update 26-10: Article image (vergelijken/gids) en BreadcrumbList (losse pagina's).
LASTMOD={u:'2026-10-26' for u in URLS if u in BC_LOSSE or (u.startswith(('/vergelijken/','/gids/')) and u not in ('/vergelijken/','/gids/'))}
LASTMOD.update(WL_LASTMOD)
LASTMOD.update(VALUTA_UPD); LASTMOD['/keuzehulp/']='2026-10-27'
LASTMOD['/partnerlinks/']='2026-10-28'; LASTMOD['/privacy/']='2026-10-28'  # partnerlink Hostinger: stand van zaken + privacysectie
LASTMOD.update({u:'2026-10-29' for u in ('/ai-afbeeldingen-en-ontwerp/','/ai-assistenten/','/ai-chatbot-website/','/ai-data-analyse/','/ai-mail-en-offertes/','/ai-notuleren/','/ai-tekst-schrijven/','/automatiseren-zonder-code/','/crm-klein-bedrijf/','/online-afspraken-plannen/','/social-media-inplannen/','/gids/ai-veilig-gebruiken/','/gids/ai-beleid-opstellen/')})  # Verder lezen + gidslinks 29-10 (L7)
LASTMOD.update(NOTULY_UPD)  # Notuly op /ai-notuleren/ 30-10 (L7)
LASTMOD.update(LOGO_UPD); LASTMOD['/keuzehulp/']='2026-10-30'  # logo's van aanbieders 30-10 (L7)
LASTMOD['/keuzehulp/']='2026-11-10'  # register-URL in partnerlinks.js telt als client-side wijziging (L7, 10-11)
LASTMOD.update(PRIJS_UPD)  # NL-IP-prijscheck 30-10 (L7)
LASTMOD.update(HUB_UPD)  # hubs /gids/ en /vergelijken/ = nieuwste kind 2026-10-30 (L7-hubregel)
LASTMOD.update({'/':'2026-11-03','/over/':'2026-11-03'})  # partner-FAQ en /over/ actueel: partnerlinks staan live (externe feedback nov, L7)
LASTMOD.update(BS_PAD)  # nieuwe pagina /boekingssysteem-salon/ 19-11 (L7)
LASTMOD.update(PRES_PAD)  # nieuwe pagina /ai-presentatie-maken/ + link terug op /ai-afbeeldingen-en-ontwerp/ 3-11 (L7)
LASTMOD.update(INBOUND_UPD)  # /ai-tekst-schrijven/ Verder lezen + /ai-presentatie-maken/ 5-11 (L7)
LASTMOD.update(MAKE_UPD)  # Make-partnerlink 9-11, na LOGO_UPD (die de twee pagina's nog op 30-10 zet)
LASTMOD['/privacy/']='2026-11-09'  # directe partnerlink naast Daisycon (L7, 9-11)
LASTMOD.update(CANVA_PAD)  # /gids/canva-voor-ondernemers/ + hub + inbound ontwerp 10-11 (L7)
LASTMOD.update(CANVA_NEUTRAAL_PAD)  # Canva + Power Automate-CTA neutraal: ontwerp, presentatie, keuzehulp, automatiseren 12-11; /gids/ niet tillen
LASTMOD.update(AFFILIATES_PAD)  # vier affiliate-CTA's 17-11 (Cal.com, Metricool, SimplyBook.me, Gemini); hubs niet tillen
LASTMOD.update(SALON_INLINK_PAD)  # inlink naar /boekingssysteem-salon/ vanaf afspraken + keuzehulp 19-11 (L7)
LASTMOD.update(CTA_NEUTRAAL_PAD); LASTMOD.update({u:WL_UPD[u] for u in WL_UPD})  # onbetaalde CTA's neutraal 17-11 (L7); hubs niet tillen
LASTMOD.update({u:BUILD_ISO() for u in TRENGO_PAD})  # Trengo-partnerlink: alleen body/client-wijziging; datum = BUILD_DATE (nuchter_datums bewaart later via max)
LASTMOD[CANVA]=BUILD_ISO()  # Canva-gids: privacy-URL-fix live op 19-11; alleen deze pagina, hub /gids/ niet tillen
LASTMOD['/privacy/']=PRIVACY_UPDATED  # cookiemuur: body van /privacy/ (L7); hubs niet tillen
LASTMOD.update(G2_PAD)  # AEO + CRO Golf 2 (2-12): twee pagina's met eigen bodywijziging; hubs niet tillen
LASTMOD.update(DR_PAD); LASTMOD.update({u:DR_UPD for u in ('/','/over/','/partnerlinks/')})  # partners eerst 2-12 (L7)
NOOT_UPD='2026-12-03'  # live na middernacht
NOOT_PAD={u:NOOT_UPD for u in ('/ai-presentatie-maken/','/ai-website-maken/','/automatiseren-zonder-code/','/vergelijken/zapier-vs-make-vs-n8n/')}
# Stijlregel 3-12 (Dave): euroteken met spatie (€ 25); bodywijziging op deze pagina's (L7), zelfde datummechaniek als NOOT_PAD.
NOOT_PAD.update({u:NOOT_UPD for u in ('/','/ai-afbeeldingen-en-ontwerp/','/ai-assistenten/','/ai-chatbot-website/','/ai-data-analyse/','/ai-mail-en-offertes/','/ai-notuleren/','/ai-tekst-schrijven/','/ai-vertalen/','/gids/wat-kosten-ai-abonnementen/','/online-afspraken-plannen/','/social-media-inplannen/','/vergelijken/chatgpt-vs-claude/','/vergelijken/chatgpt-vs-copilot/','/vergelijken/chatgpt-vs-gemini/','/websitebezoekers-herkennen/')})
NOOT_PAD['/gids/ai-veilig-gebruiken/']=NOOT_UPD  # 3-12 inlink naar /gids/nordvpn-voor-ondernemers/ (bodywijziging, L7)
LASTMOD.update(CRMB_PAD)  # nieuwe gids Wat is een CRM-systeem 21-12 (hub en inlink volgen in crm_blog_2112_inlinks)
LASTMOD.update(PB1712_PAD)  # nieuwe gidsen Trengo + Hostinger vs Wix 17-12 (hub en inlinks volgen in partnerblogs_1712_inlinks)
LASTMOD.update(PB1612_PAD)  # nieuwe gidsen Cal.com + Metricool 16-12 (hub en inlinks volgen in partnerblogs_1612_inlinks)
LASTMOD.update(PB1512_PAD)  # nieuwe gidsen Make + Gemini Workspace 15-12 (hub en inlinks volgen in partnerblogs_1512_inlinks)
LASTMOD.update(SBP_PAD)  # nieuwe gids SimplyBook.me prijzen 14-12 (hub en inlinks volgen in simplybook_inlinks)
LASTMOD.update(LIP_PAD)  # nieuwe gids Leadinfo prijs 4-12 (hub en inlinks volgen in leadinfo_inlinks)
LASTMOD.update(NVPN_PAD)  # nieuwe gids NordVPN + hub /gids/ (nieuwe kaart) 3-12 (L7)
LASTMOD.update(NOOT_PAD)  # sitecheck 2-12: partnerzin kort ('Sommige links zijn partnerlinks.'); bodywijziging (L7)
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{D}{u}</loc><lastmod>{LASTMOD.get(u,GC)}</lastmod></url>\n' for u in URLS)+'</urlset>\n')

# GitHub Pages: vaste alias, geen artikel en niet in de sitemap.
write('blog/index.html', f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{CSP}
<title>Gidsen | ToolMatch</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{D}/gids/">
<meta http-equiv="refresh" content="0; url=/gids/">
</head>
<body>
<p>De blogs van ToolMatch staan bij <a href="/gids/">Gidsen</a>.</p>
</body>
</html>
''')

# L7: stijlronde na de goedgekeurde affiliateketen; uitsluitend gewijzigde pagina's.
exec(open('scripts/nuchter_datums.py').read())
# Reviewed source anchors on the actual claims; source lists and schema stay intact.
from claim_sources import apply_plan
apply_plan()
# 3-12: Leadinfo (Official Partner) eerst op /websitebezoekers-herkennen/: kolom in de tabel en toolblok. Na apply_plan, want de bronankers werken op positie.
def _leadinfo_eerst():
    f='websitebezoekers-herkennen/index.html'; h=open(f,encoding='utf-8').read()
    a=h.index('      <h3 id="albacross">'); l=h.index('      <h3 id="leadinfo">'); e=h.index('      <h2 id="opvolgen">')
    h=h[:a]+h[l:e]+h[a:l]+h[e:]
    k=h.index('data-vendor="leadinfo"'); k=h.index('</p>\n',k)+5
    if not h[k:].startswith(PNOOT): h=h[:k]+PNOOT+h[k:]
    i=h.index('<table class="vs">'); j=h.index('</table>',i); t=h[i:j]
    def rij(m):
        cel=re.findall(r'<t[hd][ >].*?</t[hd]>',m.group(2),flags=re.S)
        assert len(cel)==4, cel
        return m.group(1)+cel[0]+cel[3]+cel[1]+cel[2]+m.group(3)
    t,n=re.subn(r'(<tr>)(.*?)(</tr>)',rij,t,flags=re.S)
    assert n>=8, n
    open(f,'w',encoding='utf-8').write(h[:i]+t+h[j:])
_leadinfo_eerst()
# Partners eerst (Dave 2-12): na de bronankers (die op positie werken) partnerrijen en partnerkaarten bovenaan zetten,
# daarna de rest in de bestaande alfabetische volgorde. Alleen categoriepagina's in DR_PAD.
def _partners_eerst(html):
    def sorteer(m, item_re):
        items=re.findall(item_re, m.group(2), flags=re.S)
        assert ''.join(items)==m.group(2), 'onverwachte opbouw'
        p=[x for x in items if 'class="ptag"' in x]
        return m.group(1)+''.join(p+[x for x in items if 'class="ptag"' not in x])+m.group(3)
    html,n1=re.subn(r'(<tbody>\n)((?:          <tr>.*?</tr>\n)+)(          </tbody>)', lambda m: sorteer(m, r'          <tr>.*?</tr>\n'), html, count=1, flags=re.S)
    html,n2=re.subn(r'(<div class="results">\n)((?:      <article class="res tool".*?</article>\n)+)(      </div>)', lambda m: sorteer(m, r'      <article class="res tool".*?</article>\n'), html, count=1, flags=re.S)
    assert n1==1 and n2==1, 'partners eerst: tabel of kaarten niet gevonden'
    return html
for _u in DR_PAD:
    _f=_u.strip('/')+'/index.html'
    _s=open(_f).read(); open(_f,'w').write(_partners_eerst(_s))
# Sitecheck 2-12: datum mee met de korte partnerzin (na de bronankers, die op positie werken).
for _u in NOOT_PAD:  # sitecheck 2-12: datum mee met de korte partnerzin
    _f=(_u.strip('/')+'/' if _u!='/' else '')+'index.html'; _s=nuchter_html(open(_f).read(), vloer=NOOT_UPD); open(_f,'w').write(_s)
_sm=open('sitemap.xml').read()
for _u in NOOT_PAD: _sm=re.sub(r'(<loc>'+re.escape(D+_u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+NOOT_UPD, _sm)
open('sitemap.xml','w').write(_sm)
leadinfo_inlinks()  # 4-12 partnerblog Leadinfo: hubkaart, inlinks en datum (na NOOT-datums)
aitoolmatch_inlinks()  # 4-12 kruisbestuiving naar aitoolmatch.nl (na leadinfo_inlinks)
aeo_0612()  # 6-12 SEO/AEO-ronde: titels + direct antwoord (na aitoolmatch_inlinks)
audit_0612()  # 6-12 audit: exacte zoektermen + AI Tool Match-blok op AI-teksten (na aeo_0612)
auteurs_0612()  # 6-12 auteursnamen i.p.v. Redactie ToolMatch (laatste stap)
# 12-12 AITM-prijs in de kruislink (vanaf €895): bodywijziging, dus datum en lastmod 12-12 op deze twee pagina's.
PRIJS1212_UPD='2026-12-12'
for _u in ('/ai-mail-en-offertes/','/ai-tekst-schrijven/'):
    _f=_u.strip('/')+'/index.html'; _h=open(_f,encoding='utf-8').read()
    open(_f,'w',encoding='utf-8').write(nuchter_html(_h, vloer=PRIJS1212_UPD))
_sm=open('sitemap.xml').read()
for _u in ('/ai-mail-en-offertes/','/ai-tekst-schrijven/'): _sm=re.sub(r'(<loc>'+re.escape(D+_u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+PRIJS1212_UPD, _sm)
open('sitemap.xml','w').write(_sm)
simplybook_inlinks()  # 14-12 partnerblog SimplyBook.me: hubkaart, inlinks, feitcorrectie en datum (laatste stap)
# 14-12 taalronde: "€ 895" (AITM-kruislink) en "voor maximaal" (Leadinfo, NordVPN): bodywijziging, dus datum en lastmod 14-12 (laatste stap).
TAAL1412_UPD='2026-12-14'
TAAL1412_PAD=('/ai-mail-en-offertes/','/ai-tekst-schrijven/','/gids/leadinfo-prijs/','/gids/nordvpn-voor-ondernemers/')
for _u in TAAL1412_PAD:
    _f=_u.strip('/')+'/index.html'; _h=open(_f,encoding='utf-8').read()
    open(_f,'w',encoding='utf-8').write(nuchter_html(_h, vloer=TAAL1412_UPD))
_sm=open('sitemap.xml').read()
for _u in TAAL1412_PAD: _sm=re.sub(r'(<loc>'+re.escape(D+_u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+TAAL1412_UPD, _sm)
open('sitemap.xml','w').write(_sm)
partnerblogs_1512_inlinks()  # 15-12 partnerblogs Make + Gemini Workspace: hubkaarten, inlinks en datum (laatste stap)
partnerblogs_1612_inlinks()  # 16-12 partnerblogs Cal.com + Metricool: hubkaarten, inlinks en datum (laatste stap)
partnerblogs_1712_inlinks()  # 17-12 partnerblogs Trengo + Hostinger vs Wix: hubkaarten, inlinks en datum (laatste stap)
crm_blog_2112_inlinks()  # 21-12 gids Wat is een CRM-systeem: hubkaart, inlink en datum (na 17-12, want de kaart volgt op Hostinger vs Wix)
# 18-12 taalronde: Trengo-gids "Hoe je offertes en mails sneller beantwoordt, lees je in": bodywijziging, dus datum en lastmod 18-12 (na partnerblogs).
TAAL1812_UPD='2026-12-18'
TAAL1812_PAD=('/gids/trengo-prijzen/',)
for _u in TAAL1812_PAD:
    _f=_u.strip('/')+'/index.html'; _h=open(_f,encoding='utf-8').read()
    open(_f,'w',encoding='utf-8').write(nuchter_html(_h, vloer=TAAL1812_UPD))
_sm=open('sitemap.xml').read()
for _u in TAAL1812_PAD: _sm=re.sub(r'(<loc>'+re.escape(D+_u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+TAAL1812_UPD, _sm)
open('sitemap.xml','w').write(_sm)
# Taalronde 19-12: 'Lees daarover meer in' (gemini-google-workspace-prijs)
TAAL1912_UPD='2026-12-19'
TAAL1912_PAD=('/gids/gemini-google-workspace-prijs/',)
for _u in TAAL1912_PAD:
    _f=_u.strip('/')+'/index.html'; _h=open(_f,encoding='utf-8').read()
    open(_f,'w',encoding='utf-8').write(nuchter_html(_h, vloer=TAAL1912_UPD))
_sm=open('sitemap.xml').read()
for _u in TAAL1912_PAD: _sm=re.sub(r'(<loc>'+re.escape(D+_u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+TAAL1912_UPD, _sm)
open('sitemap.xml','w').write(_sm)
# Taalronde 20-12: komma na bijzin vooraan op /gids/leadinfo-prijs/ ('Wat dat kost, hangt af van'). L7.
TAAL2012_UPD='2026-12-20'
TAAL2012_PAD=('/gids/leadinfo-prijs/',)
for _u in TAAL2012_PAD:
    _f=_u.strip('/')+'/index.html'; _h=open(_f,encoding='utf-8').read()
    open(_f,'w',encoding='utf-8').write(nuchter_html(_h, vloer=TAAL2012_UPD))
_sm=open('sitemap.xml').read()
for _u in TAAL2012_PAD: _sm=re.sub(r'(<loc>'+re.escape(D+_u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+TAAL2012_UPD, _sm)
open('sitemap.xml','w').write(_sm)
# Zoekvolume 21-12 (regel Dave): /websitebezoekers-herkennen/ title/H1 op 'websitebezoekers identificeren' en 'welke bedrijven bezoeken
# je website' (GSC 90 d), FAQ 'Hoe kan ik websitebezoekers identificeren?' en 'Wat kost Leadinfo?'. L7.
ZOEK2112_UPD='2026-12-21'
ZOEK2112_PAD=('/websitebezoekers-herkennen/',)
for _u in ZOEK2112_PAD:
    _f=_u.strip('/')+'/index.html'; _h=open(_f,encoding='utf-8').read()
    open(_f,'w',encoding='utf-8').write(nuchter_html(_h, vloer=ZOEK2112_UPD))
_sm=open('sitemap.xml').read()
for _u in ZOEK2112_PAD: _sm=re.sub(r'(<loc>'+re.escape(D+_u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+ZOEK2112_UPD, _sm)
open('sitemap.xml','w').write(_sm)
# Taalronde 22-12: volledige zin op /gids/wat-is-een-crm-systeem/ ('Je merkt het ook als je in oude mails moet zoeken'). L7.
TAAL2212_UPD='2026-12-22'
TAAL2212_PAD=('/websitebezoekers-herkennen/','/ai-data-analyse/',  # AEO 22-12: antwoorden op vragen uit GSC
 '/gids/wat-is-een-crm-systeem/','/ai-mail-en-offertes/','/ai-tekst-schrijven/')  # laatste twee: AITM-prijs in de kruislink vanaf € 99 per maand (Dave 22-12)
for _u in TAAL2212_PAD:
    _f=_u.strip('/')+'/index.html'; _h=open(_f,encoding='utf-8').read()
    open(_f,'w',encoding='utf-8').write(nuchter_html(_h, vloer=TAAL2212_UPD))
_sm=open('sitemap.xml').read()
for _u in TAAL2212_PAD: _sm=re.sub(r'(<loc>'+re.escape(D+_u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+TAAL2212_UPD, _sm)
open('sitemap.xml','w').write(_sm)
# Taalronde 23-12: 'offertetool' aaneen, 'in eigen hand' (/ai-mail-en-offertes/), 'kan informatie ... ook iets zeggen' (/websitebezoekers-herkennen/). L7.
TAAL2312_UPD='2026-12-23'
TAAL2312_PAD=('/ai-mail-en-offertes/','/websitebezoekers-herkennen/')
for _u in TAAL2312_PAD:
    _f=_u.strip('/')+'/index.html'; _h=open(_f,encoding='utf-8').read()
    open(_f,'w',encoding='utf-8').write(nuchter_html(_h, vloer=TAAL2312_UPD))
_sm=open('sitemap.xml').read()
for _u in TAAL2312_PAD: _sm=re.sub(r'(<loc>'+re.escape(D+_u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+TAAL2312_UPD, _sm)
open('sitemap.xml','w').write(_sm)
# Taalronde 24-12: 'losstaat van', 'honderden euro's' (/ai-assistenten/), 'jullie krijgen allebei' (/online-afspraken-plannen/). L7.
TAAL2412_UPD='2026-12-24'
TAAL2412_PAD=('/ai-assistenten/','/online-afspraken-plannen/')
for _u in TAAL2412_PAD:
    _f=_u.strip('/')+'/index.html'; _h=open(_f,encoding='utf-8').read()
    open(_f,'w',encoding='utf-8').write(nuchter_html(_h, vloer=TAAL2412_UPD))
_sm=open('sitemap.xml').read()
for _u in TAAL2412_PAD: _sm=re.sub(r'(<loc>'+re.escape(D+_u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+TAAL2412_UPD, _sm)
open('sitemap.xml','w').write(_sm)
# Taalronde 25-12: 'Lees daarover meer in' (/gids/ai-act-ondernemers/). L7.
TAAL2512_UPD='2026-12-25'
TAAL2512_PAD=('/gids/ai-act-ondernemers/',)
for _u in TAAL2512_PAD:
    _f=_u.strip('/')+'/index.html'; _h=open(_f,encoding='utf-8').read()
    open(_f,'w',encoding='utf-8').write(nuchter_html(_h, vloer=TAAL2512_UPD))
_sm=open('sitemap.xml').read()
for _u in TAAL2512_PAD: _sm=re.sub(r'(<loc>'+re.escape(D+_u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+TAAL2512_UPD, _sm)
open('sitemap.xml','w').write(_sm)
subprocess.run(['node', 'scripts/llms.mjs', '.'], check=True)  # llms.txt voor AI-antwoordmachines uit sitemap + titles (XXL AEO-ronde 17-12-2026)
