#!/usr/bin/env python3
"""Bouwt /assistent/ (NL): AI-assistent voor je website, instellen vanaf je URL. Draai vanuit de repo-root."""
import sys, re
sys.path.insert(0, 'scripts')
from toolpagina import bouw

CSS = '''<style>
.as-tool{background:#fff;border:1px solid var(--line2);border-radius:18px;padding:22px;margin:24px 0;box-shadow:0 10px 30px rgba(10,30,60,.06)}
.as-tool label{display:block;font:600 14px Inter,sans-serif;margin:0 0 6px}
.as-rij{display:flex;gap:10px;flex-wrap:wrap}.as-rij input{flex:1 1 260px;min-height:52px;border:1px solid var(--line2);border-radius:12px;padding:0 16px;font:400 17px Inter,sans-serif;color:var(--txt);background:#fff}
.as-rij .btn{min-height:52px;white-space:nowrap}
.as-klein{font-size:13px;color:var(--dim);margin:10px 0 0}
.as-msg{margin:10px 0 0;font-size:14px}.as-msg.fout{color:#b42318}
.as-voort{margin-top:16px}.as-voort .bar{height:8px;border-radius:8px;background:var(--tile);overflow:hidden}.as-voort .bar i{display:block;height:100%;width:0;background:var(--green,#5be07a);transition:width .6s ease}
.as-voort p{font-size:14px;color:var(--mut);margin:8px 0 0}
.as-weer{margin-top:12px;font-size:14px}.as-weer button{background:none;border:0;color:inherit;text-decoration:underline;cursor:pointer;font:inherit;padding:0}
.as-vb{margin:28px 0}.as-browser{border:1px solid var(--line2);border-radius:14px;overflow:hidden;background:#fff;box-shadow:0 18px 50px rgba(10,30,60,.10)}
.as-browser .bk{display:flex;align-items:center;gap:8px;padding:10px 14px;background:var(--tile);border-bottom:1px solid var(--line)}.as-browser .bk i{width:10px;height:10px;border-radius:50%;background:#d9dde3}
.as-browser .bk span{margin-left:8px;font-size:13px;color:var(--mut);background:#fff;border-radius:8px;padding:4px 10px;flex:1;max-width:420px}
.as-browser iframe{display:block;width:100%;height:560px;border:0;background:#fff}
.as-geen{padding:48px 24px;text-align:center;color:var(--mut)}
.as-vstand{font-size:13px;color:var(--dim);margin:8px 0 0}
.as-plans{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin:18px 0}
.as-plan{border:1px solid var(--line2);border-radius:16px;padding:18px;background:#fff;position:relative}.as-plan.hot{border:2px solid var(--green-ink,#1d7a3a)}
.as-plan .pill{position:absolute;top:-11px;left:16px;background:var(--green-ink,#1d7a3a);color:#fff;font:600 12px Inter,sans-serif;padding:3px 10px;border-radius:20px}
.as-plan h3{margin:0 0 6px}.as-plan .p{font:700 28px Inter,sans-serif}.as-plan .p small{font:400 14px Inter,sans-serif;color:var(--mut)}.as-plan .j{font-size:13px;color:var(--mut);margin:2px 0 10px}
.as-plan ul{padding-left:18px;margin:0 0 12px;font-size:14px}.as-plan .btn{width:100%;text-align:center}
.as-bestel{background:#fff;border:1px solid var(--line2);border-radius:18px;padding:22px;margin:24px 0}
.as-bestel fieldset{border:0;padding:0;margin:0 0 14px}.as-bestel legend{font:600 14px Inter,sans-serif;margin-bottom:6px}
.as-keus{display:flex;flex-wrap:wrap;gap:8px}.as-keus label{display:flex;align-items:center;gap:6px;border:1px solid var(--line2);border-radius:12px;padding:10px 14px;cursor:pointer;font-size:14px}
.as-keus input:checked+span{font-weight:700}
.as-velden{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}.as-velden input,.as-velden select{min-height:46px;background:#fff;color:inherit;border:1px solid var(--line2);border-radius:10px;padding:0 12px;font:400 15px Inter,sans-serif;width:100%}
.as-som{font-weight:600;margin:12px 0}.as-akk{display:flex;gap:8px;align-items:flex-start;font-size:14px;margin:10px 0}
.as-ok{font-weight:600;color:var(--green-ink,#1d7a3a)}
/* Apple-rust (14-12) */
.as-tool{padding:26px;border-radius:22px;border-color:rgba(10,20,30,.08);box-shadow:0 1px 2px rgba(0,0,0,.04),0 16px 44px -20px rgba(10,30,60,.18)}
.as-plans{gap:16px;margin:24px 0 14px}
.as-plan{border-radius:20px;padding:26px 22px 22px;display:flex;flex-direction:column;border-color:rgba(10,20,30,.10)}
.as-plan.hot{border:2px solid #0b0b0b;box-shadow:0 20px 44px -24px rgba(10,30,60,.28)}
.as-plan .pill{background:#0b0b0b;color:#5be07a;letter-spacing:.01em}
.as-plan h3{font-size:17px}
.as-plan .p{font:400 34px/1.1 "Archivo Black",Inter,sans-serif;letter-spacing:-.01em;margin:4px 0 2px}
.as-plan ul{list-style:none;padding:0;margin:8px 0 20px;flex:1}
.as-plan li{position:relative;padding-left:24px;margin:7px 0;line-height:1.4}
.as-plan li:before{content:"";position:absolute;left:3px;top:.38em;width:9px;height:5px;border-left:2px solid #1d7a3a;border-bottom:2px solid #1d7a3a;transform:rotate(-45deg)}
.as-plan .btn{min-height:46px;display:flex;align-items:center;justify-content:center}
.as-bestel{padding:30px 28px;border-radius:22px;border-color:rgba(10,20,30,.08);box-shadow:0 1px 2px rgba(0,0,0,.04),0 16px 44px -20px rgba(10,30,60,.18)}
.as-bestel h2{margin-top:0}
.as-bestel fieldset{margin:0 0 18px}
.as-bestel legend{font-size:13px;color:var(--mut);margin-bottom:8px}
.as-keus{display:inline-flex;flex-wrap:nowrap;gap:2px;padding:4px;background:#ebebe6;border-radius:12px;max-width:100%}
.as-keus label{position:relative;border:0;padding:0;margin:0;border-radius:9px;flex:1 1 auto}
.as-keus input{position:absolute;opacity:0;width:1px;height:1px;margin:0;pointer-events:none}
.as-keus span{display:block;padding:9px 16px;border-radius:9px;font-size:14px;font-weight:500;color:#4a4f4a;text-align:center;white-space:nowrap;transition:background .2s,color .2s,box-shadow .2s}
.as-keus input:checked+span{background:#fff;color:#0b0b0b;font-weight:600;box-shadow:0 1px 3px rgba(0,0,0,.12)}
.as-keus input:focus-visible+span{outline:2px solid #1d7a3a;outline-offset:2px}
.as-velden{grid-template-columns:1fr 1fr;gap:10px}
.as-velden [name=bedrijf],.as-velden [name=telefoon],.as-velden [name=straat],.as-velden [name=land],.as-velden [name=btwnr],.as-velden [name=site],.as-velden [name=via]{grid-column:1/-1}
.as-velden input,.as-velden select{min-height:50px;border-radius:12px;padding:0 14px;font-size:16px;border-color:rgba(10,20,30,.14);transition:border-color .15s,box-shadow .15s}
.as-velden input:focus,.as-velden select:focus{outline:0;border-color:#1d7a3a;box-shadow:0 0 0 3px rgba(91,224,122,.25)}
.as-som{font-size:15px;margin:18px 0 10px}
.as-akk{gap:10px;color:var(--mut);line-height:1.45;margin:0 0 18px}
.as-akk input{flex:none;width:18px;height:18px;min-height:0;margin:1px 0 0;accent-color:#0b0b0b}
.as-bestel button[type=submit]{width:100%;min-height:54px;font-size:16px;border-radius:14px}
@media (max-width:560px){.as-tool,.as-bestel{padding:22px 18px}.as-velden{grid-template-columns:1fr}.as-keus{display:flex}.as-keus span{padding:9px 10px;white-space:normal}}
@media (max-width:640px){.as-browser iframe{height:420px}}
</style>
'''

DEMO = '''<div class="as-tool" id="probeer">
<form id="as-form" novalidate>
<label for="as-url">Adres van je website</label>
<div class="as-rij"><input id="as-url" name="url" type="text" inputmode="url" autocomplete="url" placeholder="jouwbedrijf.nl" required><button class="btn" type="submit">Maak mijn assistent</button></div>
<p class="as-klein">Gratis bekijken, zonder account. We lezen alleen openbare pagina's van je site.</p>
<p class="as-msg" id="as-msg" role="alert" hidden></p>
</form>
<div class="as-voort" id="as-voort" hidden><div class="bar"><i id="as-balk"></i></div><p id="as-vtekst">Je website wordt ingelezen…</p></div>
<p class="as-weer" id="as-weer" hidden>Je maakte hier eerder een assistent. <button type="button">Bekijk hem weer</button></p>
</div>
<section class="as-vb" id="as-voorbeeld" hidden aria-label="Je assistent">
<h2>Zo werkt de assistent op <span data-as-naam></span></h2>
<p>Stel rechtsonder een vraag, zoals een klant dat zou doen. De assistent antwoordt alleen met wat op je eigen website staat.</p>
<div class="as-browser"><div class="bk"><i></i><i></i><i></i><span id="as-adres"></span></div><iframe id="as-frame" title="Je website" loading="lazy" referrerpolicy="no-referrer" sandbox="allow-same-origin allow-scripts" hidden></iframe><div class="as-geen" id="as-geenframe" hidden>Je website laat zich hier niet tonen, maar de assistent werkt gewoon. Stel rechtsonder je vraag.</div></div>
<p class="as-vstand" id="as-vstand"></p>
<div class="pcta"><a class="btn" href="#bestellen">Zet hem op mijn site</a></div>
</section>'''

PLANS = '''<div class="as-plans">
<div class="as-plan"><h3>Basis</h3><div class="p">€ 41<small> /mnd</small></div><p class="j">€ 490 per jaar, of € 49 per maand</p><ul><li>500 gesprekken per maand</li><li>Tot 50 pagina's ingelezen</li><li>Leads per mail</li><li>Weekmail met open vragen</li></ul><a class="btn ghost" href="#bestellen" data-kies="basis">Kies Basis</a></div>
<div class="as-plan hot"><span class="pill">Aanbevolen</span><h3>Plus</h3><div class="p">€ 74<small> /mnd</small></div><p class="j">€ 890 per jaar, of € 89 per maand</p><ul><li>1.500 gesprekken per maand</li><li>Vaste antwoorden instellen</li><li>Maandrapport met tijdwinst</li><li>Alles van Basis</li></ul><a class="btn" href="#bestellen" data-kies="plus">Kies Plus</a></div>
<div class="as-plan"><h3>Premium</h3><div class="p">€ 108<small> /mnd</small></div><p class="j">€ 1.290 per jaar, of € 129 per maand</p><ul><li>4.000 gesprekken per maand</li><li>Zonder ToolMatch-vermelding</li><li>Voorrang bij vragen</li><li>Alles van Plus</li></ul><a class="btn ghost" href="#bestellen" data-kies="pro">Kies Premium</a></div>
</div>
<p class="as-klein">Bedragen per maand bij jaarbetaling, excl. btw. Bij een jaarabonnement is de eerste maand gratis en kun je in die maand kosteloos opzeggen.</p>'''

BESTEL = '''<section class="as-bestel" id="bestellen">
<h2>Zet de assistent op je site</h2>
<form id="as-bestel-form">
<fieldset><legend>Pakket</legend><div class="as-keus">
<label><input type="radio" name="pakket" value="basis"><span>Basis</span></label>
<label><input type="radio" name="pakket" value="plus" checked><span>Plus</span></label>
<label><input type="radio" name="pakket" value="pro"><span>Premium</span></label></div></fieldset>
<fieldset><legend>Betalen</legend><div class="as-keus">
<label><input type="radio" name="periode" value="jaar" checked><span>Per jaar, eerste maand gratis</span></label>
<label><input type="radio" name="periode" value="maand"><span>Per maand</span></label></div></fieldset>
<div class="as-velden">
<input name="bedrijf" required autocomplete="organization" placeholder="Bedrijfsnaam" aria-label="Bedrijfsnaam">
<input name="naam" required autocomplete="name" placeholder="Je naam" aria-label="Je naam">
<input name="email" type="email" required autocomplete="email" placeholder="E-mailadres" aria-label="E-mailadres">
<input name="telefoon" type="tel" autocomplete="tel" placeholder="Telefoon (mag leeg)" aria-label="Telefoon">
<input name="straat" required autocomplete="street-address" placeholder="Straat en huisnummer" aria-label="Straat en huisnummer">
<input name="postcode" required autocomplete="postal-code" placeholder="Postcode" aria-label="Postcode">
<input name="plaats" required autocomplete="address-level2" placeholder="Plaats" aria-label="Plaats">
<select name="land" required autocomplete="country" aria-label="Land"><option value="NL" selected>Nederland</option></select>
<input name="btwnr" data-btw hidden autocomplete="off" placeholder="Btw-nummer (EU-bedrijf, voor btw verlegd)" aria-label="Btw-nummer">
<input name="site" hidden autocomplete="url" placeholder="Je website, bijvoorbeeld jouwbedrijf.nl" aria-label="Je website">
<input name="via" placeholder="Aangeraden door een klant? (mag leeg)" aria-label="Aangeraden door">
</div>
<p class="as-som" id="as-som"></p>
<label class="as-akk"><input type="checkbox" name="akkoord" required><span>Ik bestel voor mijn bedrijf of organisatie en ga akkoord met de <a href="/algemene-voorwaarden/" target="_blank">algemene voorwaarden</a> en de <a href="/privacy.html" target="_blank">privacyverklaring</a>.</span></label>
<button class="btn" type="submit">Bestellen</button>
<p class="as-msg" id="as-bmsg" role="alert"></p>
</form>
</section>'''

BODY = '''<h2>Wat doet de AI-assistent?</h2>
<p>De assistent staat als chatvenster op je website en beantwoordt vragen van bezoekers, dag en nacht. Denk aan openingstijden, prijzen, levertijden, retouren, beschikbaarheid of hoe een afspraak werkt. Hij gebruikt alleen wat op je eigen site staat.</p>
<ul>
<li><strong>Verzint niets.</strong> Prijzen, tijden en telefoonnummers noemt hij alleen als ze letterlijk op je site staan. Weet hij het niet, dan zegt hij dat eerlijk.</li>
<li><strong>Levert klanten op.</strong> Kan hij een vraag niet beantwoorden, dan laat de bezoeker naam en mail of telefoon achter. Die krijg je meteen in je mail.</li>
<li><strong>Leert elke week bij.</strong> Je krijgt een korte mail met de vragen die hij niet kon beantwoorden. Vul het antwoord in en hij weet het voortaan.</li>
<li><strong>Blijft actueel.</strong> Pas je je site aan, dan leest hij die vanzelf opnieuw in.</li>
<li><strong>In je eigen huisstijl.</strong> Kleur en logo komen van je website. Spreek je klanten aan met u, dan doet de assistent dat ook.</li>
</ul>
<h2>Zo zet je hem op je site</h2>
<ol class="stappen">
<li><strong>Vul het adres van je website in.</strong> Binnen een minuut staat er een werkende assistent die je kunt uitproberen.</li>
<li><strong>Kies een pakket.</strong> Bij een jaarabonnement is de eerste maand gratis.</li>
<li><strong>Plak één regel code in je site.</strong> Werkt met <a href="/assistent/wordpress/">WordPress</a> (met gratis plugin), <a href="/assistent/wix/">Wix</a>, <a href="/assistent/shopify/">Shopify</a>, Lightspeed, JouwWeb en elk ander systeem. Lukt dat niet zelf, stuur de code dan met één klik naar je webbouwer.</li>
</ol>
<h2>Voor wie is de assistent?</h2>
<ul>
<li><strong>Webshops:</strong> verzending, retour, maten en levertijd.</li>
<li><strong>Kappers, salons en praktijken:</strong> behandelingen, prijzen en hoe je een afspraak maakt.</li>
<li><strong>Restaurants, bakkers en B&amp;B's:</strong> openingstijden, menu, allergenen en reserveren.</li>
<li><strong>Dienstverleners:</strong> makelaars, schoonmaak, hoveniers en schilders. Vragen worden leads met een offertevraag.</li>
</ul>
<h2>Prijzen</h2>
''' + PLANS + '''
<h2>Privacy en veiligheid</h2>
<p>Gesprekken worden opgeslagen in de EU, zodat jij ze kunt teruglezen, en na 12 maanden automatisch gewist. Bezoekers zien altijd dat ze met een AI-assistent chatten. Medisch, juridisch of financieel advies geeft hij niet. Een <a href="/verwerkersovereenkomst/">verwerkersovereenkomst</a> zit standaard bij elk pakket.</p>
'''

FAQ = [
    ("Hoe snel staat de assistent op mijn site?", "Uitproberen kan direct: vul je websiteadres in en binnen een minuut kun je vragen stellen. Na je bestelling plak je één regel code in je site en staat hij live."),
    ("Verzint de assistent antwoorden?", "Nee. Hij gebruikt alleen wat op je eigen website staat. Bedragen, tijden, telefoonnummers en adressen die niet letterlijk op je site staan, laat hij weg. Weet hij iets niet, dan vraagt hij de bezoeker om gegevens achter te laten."),
    ("Wat kost de AI-assistent?", "Basis kost € 49, Plus € 89 en Premium € 129 per maand, excl. btw. Per jaar betaal je 10 maanden: € 490, € 890 of € 1.290. Bij een jaarabonnement is de eerste maand gratis."),
    ("Kan ik opzeggen?", "Ja. Een maandabonnement zeg je per maand op. Bij een jaarabonnement kun je in de gratis eerste maand kosteloos opzeggen. Daarna loopt het per jaar."),
    ("Werkt het met mijn website?", "Ja, met elke website waar je een regel code in kunt plakken: WordPress, WooCommerce, Shopify, Wix, Squarespace, Lightspeed, JouwWeb en maatwerk."),
    ("Wat gebeurt er als een vraag niet beantwoord kan worden?", "Dan zegt de assistent dat eerlijk en kan de bezoeker naam en contactgegevens achterlaten. Jij krijgt dat meteen per mail, en de vraag komt in je weekmail zodat je het antwoord kunt toevoegen."),
    ("Wat is het verschil met Chatbase?", "Chatbase is een sterk platform om zelf in te stellen, in het Engels en in dollars. Onze assistent leest je site zelf in, werkt in het Nederlands, factureert in euro en verzint geen prijzen. <a href=\"/assistent/chatbase-alternatief/\">Bekijk de vergelijking</a>."),
    ("Wat is het verschil met Tidio?", "Tidio is sterk in live chat met een gedeelde inbox en heeft een gratis plan. Het Starter-pakket kost $390 per jaar voor 50 gesprekken per maand; onze Basis €490 per jaar voor 500 gesprekken, in euro en zonder instelwerk. <a href=\"/assistent/tidio-alternatief/\">Bekijk de vergelijking</a>."),
    ("Spreekt de assistent ook Engels?", "Ja. Stelt een bezoeker zijn vraag in het Engels, dan antwoordt de assistent in het Engels."),
    ("Wat gebeurt er met de gesprekken?", "Je leest ze terug in je portaal. Ze worden in de EU bewaard en na 12 maanden gewist. We gebruiken ze niet om AI-modellen te trainen."),
]

bouw('/assistent/', 'AI-assistent voor je website',
     'AI-assistent voor je website: in 2 minuten live | ToolMatch',
     'AI-assistent voor je website, in 2 minuten live',
     'Een AI-assistent op je website die vragen van klanten beantwoordt met jouw eigen informatie. Vul je websiteadres in en probeer hem direct. Eerste maand gratis.',
     'AI-assistent voor je website, in 2 minuten live',
     'Vul het adres van je website in en zie binnen een minuut een AI-assistent die vragen van je klanten beantwoordt. Met jouw eigen informatie, in jouw huisstijl, en hij verzint niets.',
     DEMO, BODY + BESTEL, FAQ,
     'Probeer het met je eigen website', 'Binnen een minuut zie je wat de assistent je klanten antwoordt. Gratis en zonder account.',
     '/assistent/maak.js?v=7', css=CSS,
     app_ld={"@type": "Service", "name": "AI-assistent voor je website", "provider": {"@type": "Organization", "name": "ToolMatch", "url": "https://toolmatch.nl/"}, "offers": [{"@type": "Offer", "price": p, "priceCurrency": "EUR", "name": n} for n, p in [("Basis", "49"), ("Plus", "89"), ("Premium", "129")]]})

# Eind-CTA naar het invulveld in plaats van het aanvraagformulier
p = 'assistent/index.html'
s = open(p).read()
s = s.replace('<div class="pcta"><a class="btn" href="/?pakket=Start#aanvragen">Vraag gratis een demo aan</a><a class="btn ghost" href="/wat-kost-een-ai-tool/">Bekijk prijzen</a></div>\n  </div>',
              '<div class="pcta"><a class="btn" href="#probeer">Maak mijn assistent</a><a class="btn ghost" href="#bestellen">Direct bestellen</a></div>\n  </div>')
s = s.replace('<a class="lang" href="/en/"', '<a class="lang" href="/en/assistant/"')
s = s.replace('<link rel="canonical" href="https://toolmatch.nl/assistent/">', '<link rel="canonical" href="https://toolmatch.nl/assistent/">\n<link rel="alternate" hreflang="nl" href="https://toolmatch.nl/assistent/">\n<link rel="alternate" hreflang="en" href="https://toolmatch.nl/en/assistant/">\n<link rel="alternate" hreflang="x-default" href="https://toolmatch.nl/assistent/">')
open(p, 'w').write(s)
print('ok', 'href="#probeer"' in s, 'hreflang="en"' in s)
