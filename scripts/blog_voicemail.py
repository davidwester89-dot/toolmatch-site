# -*- coding: utf-8 -*-
"""Blog voicemail inspreken (NL) + professional voicemail greeting (EN), 23-12-2026.
Zoekvolume Ahrefs keyword generator 23-12: NL 'voicemail inspreken' >100/mnd (Easy), 'voicemail tekst zakelijk' <100;
VS 'professional voicemail greeting' >1000/mnd (Easy), 'professional voicemail greeting script',
'business voicemail greeting' en 'business voicemail greeting generator' >100/mnd (Easy).
Bronnen stappen: kpn.com, odido.nl, Vodafone-handleiding, support.apple.com.
Hergebruikt de opmaak van scripts/koopwoord_paginas.py. Draai vanuit de repo-root:
python3 scripts/blog_voicemail.py"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koopwoord_paginas as kp  # noqa: E402

DATUM = ('2026-12-23', '23 december 2026', '23 December 2026')

CSS = '''<style>#tekstmaker,#script-maker{scroll-margin-top:90px}.vm-vgl table{min-width:0}@media(max-width:560px){.vm-vgl th,.vm-vgl td{padding-left:6px;padding-right:6px;hyphens:auto}}.vm{border:1px solid var(--line2,#dfe5e1);border-radius:12px;padding:16px 18px;margin:12px 0 22px}.vm blockquote{margin:0 0 12px;padding:0;border:0}.vm p{margin:0}.vm .btn{min-height:44px}.vmt{display:grid;gap:14px;grid-template-columns:1fr 1fr}.vmt label{display:block;font-weight:600;margin-bottom:6px}.vmt input,.vmt select{width:100%;box-sizing:border-box;min-height:46px;padding:10px 12px;font:inherit;font-size:16px;color:inherit;background:var(--panel,#fff);border:1px solid var(--line2,#dfe5e1);border-radius:10px}.vmt [hidden]{display:none}.vmu{margin-top:18px;padding-top:16px;border-top:1px solid var(--line2,#dfe5e1)}@media(max-width:560px){.vmt{grid-template-columns:1fr}}</style>'''


def bron(url, tekst):
    return '<a href="%s" rel="noopener" target="_blank">%s</a>' % (url, tekst)


def voorbeeld(kop, tekst, knop):
    return ('<h3>%s</h3>\n<div class="vm"><blockquote><p>%s</p></blockquote>'
            '<button type="button" class="btn ghost sm" data-vm-kopie>%s</button></div>' % (kop, tekst, knop))


def script(teksten, klaar):
    """Tekstmaker (id vmaker) en kopieerknoppen. Invoer gaat alleen via textContent de pagina in."""
    t = json.dumps(teksten, ensure_ascii=False)
    return '''<script>(function(){var T=%s,m=document.getElementById("vmaker"),g=function(n){return m.querySelector("[name="+n+"]")},u=m.querySelector("[data-vm-tekst]");
function maak(){var s=g("situatie").value,d=g("terug").value.trim(),t=T.zin[s];g("terug").closest("div").hidden=s!=="vakantie";
var r=T.begin.replace("{b}",function(){return g("bedrijf").value.trim()||T.bedrijf})+" "+t.replace("{d}",function(){return d||T.datum})+" "+T.vraag[g("vraag").value]+" "+T.eind[s];u.textContent=r}
m.addEventListener("input",maak);m.addEventListener("change",maak);maak();
document.addEventListener("click",function(e){var b=e.target.closest("[data-vm-kopie]");if(!b)return;var p=b.closest(".vm").querySelector("blockquote p"),s=getSelection(),r=document.createRange();r.selectNodeContents(p);s.removeAllRanges();s.addRange(r);var ok=document.execCommand("copy");s.removeAllRanges();if(ok){var t=b.textContent;b.textContent=%s;setTimeout(function(){b.textContent=t},2000)}})})();</script>''' % (t, json.dumps(klaar))


def maker(o):
    opt = lambda l: ''.join('<option value="%s">%s</option>' % x for x in l)
    return f'''<div class="vm" id="vmaker"><div class="vmt">
<div><label for="vm-b">{o['l_bedrijf']}</label><input id="vm-b" name="bedrijf" maxlength="60" placeholder="{o['ph']}" autocomplete="off"></div>
<div><label for="vm-s">{o['l_situatie']}</label><select id="vm-s" name="situatie">{opt(o['situaties'])}</select></div>
<div><label for="vm-v">{o['l_vraag']}</label><select id="vm-v" name="vraag">{opt(o['vragen'])}</select></div>
<div hidden><label for="vm-d">{o['l_terug']}</label><input id="vm-d" name="terug" maxlength="30" placeholder="{o['ph_terug']}" autocomplete="off"></div>
</div><div class="vmu"><blockquote><p data-vm-tekst aria-live="polite">{o['start']}</p></blockquote><button type="button" class="btn sm" data-vm-kopie>{o['knop']}</button></div></div>'''


# ------------------------------------------------------------------ NL
KN = 'Tekst kopiëren'
VB_NL = [
 ('1. Kort en zakelijk', 'Goedendag, u bent verbonden met de voicemail van [naam] van [bedrijf]. Ik kan nu niet opnemen. Spreek uw naam, nummer en vraag in, dan bel ik u vandaag nog terug.'),
 ('2. Op een klus: installateur, schilder of aannemer', 'Hoi, met [naam] van [bedrijf]. Ik sta op een klus en kan niet opnemen. Laat je naam, je adres en een korte omschrijving van de klus achter, dan bel ik je na vieren terug.'),
 ('3. Buiten openingstijden', 'Welkom bij [bedrijf]. We zijn nu gesloten. Je bereikt ons van maandag tot en met vrijdag tussen half negen en vijf uur. Spreek je naam, nummer en vraag in, dan bellen we je de volgende werkdag terug.'),
 ('4. Zakelijke voicemail tijdens vakantie', 'Goedendag, dit is de voicemail van [naam] van [bedrijf]. Ik ben met vakantie en vanaf [datum] weer bereikbaar. Kan uw vraag niet wachten? Bel dan mijn collega [naam] op [nummer]. Anders bel ik u na mijn vakantie terug.'),
 ('5. Tijdens de feestdagen', 'Welkom bij [bedrijf]. Tijdens de feestdagen zijn we gesloten. Vanaf [datum] staan we weer voor je klaar. Spreek je naam, nummer en vraag in, dan bellen we je die dag terug. Fijne feestdagen!'),
 ('6. Zzp’er', 'Hoi, je spreekt met de voicemail van [naam]. Ik ben aan het werk voor een klant. Laat je naam en nummer achter en vertel kort waar het over gaat, dan bel ik je binnen één werkdag terug.'),
 ('7. Kapper of salon', 'Welkom bij [salon]. We zijn bezig met een klant en kunnen even niet opnemen. Wil je een afspraak maken? Spreek je naam, nummer en gewenste dag in, of boek online via [website].'),
 ('8. Storing of spoed', 'U bent verbonden met [bedrijf]. We kunnen nu niet opnemen. Heeft u een spoedstoring? Bel dan [spoednummer]. Voor andere vragen spreekt u uw naam, adres en nummer in. We bellen u de volgende werkdag terug.'),
 ('9. Restaurant', 'Welkom bij [restaurant]. Je belt tijdens de service of buiten openingstijden. Reserveren kan via [website]. Voor vandaag wijzigen of afzeggen? Spreek je naam, de tijd en het aantal personen in.'),
 ('10. Liever een bericht', 'Hoi, met [naam] van [bedrijf]. Ik luister mijn voicemail niet af. Stuur me een appje op dit nummer of mail naar [mailadres], dan krijg je vandaag nog antwoord.'),
]
NL = dict(
 lang='nl', pad='/voicemail-inspreken/', alt='/en/professional-voicemail-greeting/', auteur='Eva Dijkstra',
 title='Voicemail inspreken: 10 zakelijke voorbeeldteksten',
 desc='Voicemail inspreken voor je bedrijf? Maak je tekst in een halve minuut, kopieer een van de 10 voorbeelden en zie hoe je hem inspreekt.',
 crumb='Voicemail inspreken',
 h1='Voicemail inspreken: 10 zakelijke voorbeeldteksten',
 answer='Je voicemail inspreken doe je bij KPN, Vodafone en Odido door met je mobiel 1233 te bellen en in het menu je begroeting op te nemen. Een goede zakelijke voicemailtekst duurt 10 tot 15 seconden en noemt je bedrijfsnaam, waarom je niet opneemt, wat de beller moet inspreken en wanneer je terugbelt. Hieronder maak je je eigen tekst.',
 voordelen=[('check', '10 voorbeelden', 'Van zzp tot vakantie en spoed, gratis te kopiëren.'), ('clock', 'Zo klaar', 'Vul je bedrijfsnaam in en je tekst staat er.'), ('phone', 'Of laat opnemen', 'Een assistent die de beller wel te woord staat.')],
 toplink='<a href="#tekstmaker">Direct naar de tekstmaker →</a>',
 formkop='Liever dat er altijd iemand opneemt?', formvraag='Wat is je website en wanneer mis je telefoontjes?',
 formplaceholder='Bijv. jouwbedrijf.nl, vaak als ik op een klus sta', pakket='Telefoonassistent (voicemail)', formknop='Vraag een gratis voorbeeld aan',
 inhoud=f'''{CSS}<h2 id="tekstmaker">Maak je zakelijke voicemailtekst</h2>
<p>Vul je bedrijfsnaam in en kies je situatie. Lees de tekst daarna hardop voor terwijl je je voicemail inspreekt.</p>
''' + maker(dict(l_bedrijf='Naam van je bedrijf', ph='Bijv. Schildersbedrijf Jansen', l_situatie='Waarom neem je niet op?',
 situaties=[('bezig', 'Ik ben aan het werk of in gesprek'), ('dicht', 'We zijn gesloten'), ('vakantie', 'Vakantie of feestdagen')],
 l_vraag='Wat moet de beller inspreken?', vragen=[('kort', 'Naam, nummer en vraag'), ('klus', 'Naam, adres en wat de klus is'), ('afspraak', 'Naam, nummer en gewenste dag')],
 l_terug='Wanneer ben je terug?', ph_terug='Bijv. maandag 4 januari',
 start='Goedendag, je bent verbonden met de voicemail van [bedrijf]. We zijn aan het werk en kunnen nu niet opnemen. Spreek na de toon je naam, telefoonnummer en vraag in. Dan bellen we je vandaag nog terug.', knop=KN)) + '''
<h2>Wat zeg je in een zakelijke voicemail?</h2>
<p>Een beller wil twee dingen weten: heb ik het goede bedrijf, en word ik geholpen? Houd daarom deze volgorde aan:</p>
<ol class="stappen">
<li><strong>Je bedrijfsnaam.</strong> Dan weet de beller meteen dat hij goed zit.</li>
<li><strong>Waarom je niet opneemt.</strong> Eén korte zin is genoeg: je bent op een klus, in gesprek of gesloten.</li>
<li><strong>Wat hij moet inspreken.</strong> Vraag om naam, nummer en waar het over gaat. Voor een klus ook het adres.</li>
<li><strong>Wanneer je terugbelt.</strong> Noem een moment dat je echt haalt. “Vandaag nog” werkt beter dan “zo snel mogelijk”.</li>
</ol>
<p>Laat “uw telefoontje is belangrijk voor ons” weg. Het kost tijd en de beller heeft er niets aan.</p>
<h2>10 voorbeelden van een zakelijke voicemailtekst</h2>
<p>Kopieer een tekst en vervang wat tussen de haken staat. Kies zelf voor “je” of “u”, zoals je ook met klanten praat.</p>
''' + '\n'.join(voorbeeld(k, t, KN) for k, t in VB_NL) + f'''
<h2>Voicemail inspreken bij KPN, Vodafone en Odido</h2>
<p>Bel met je eigen mobiel naar 1233. Daarna verschilt het menu per provider:</p>
<div class="tabel"><table><thead><tr><th>Provider</th><th>Zo spreek je je begroeting in</th><th>Uitleg van de provider</th></tr></thead><tbody>
<tr><td>KPN</td><td>Bel 1233, ga naar het hoofdmenu, toets 1 voor begroetingen en daarna 1 of 2 voor je eigen tekst</td><td>{bron('https://www.kpn.com/zakelijk/service/ugs/voicemail', 'KPN Zakelijk')}</td></tr>
<tr><td>Odido</td><td>Bel 1233, kies 2 voor de welkomstboodschap en daarna de persoonlijke boodschap</td><td>{bron('https://www.odido.nl/blog/voicemail-instellen', 'Odido')}</td></tr>
<tr><td>Vodafone</td><td>Bel 1233, toets 11 voor het hoofdmenu, 2 voor persoonlijke instellingen en 1 voor de welkomstboodschap</td><td>{bron('https://community.vodafone.nl/xokyu66525/attachments/xokyu66525/tipsvanvodafone/259/1/Vodafone%20Voicemail_handleiding.pdf', 'Vodafone (pdf)')}</td></tr>
</tbody></table></div>
<p>Zit je bij een andere provider, bel dan ook eerst 1233 en luister naar het keuzemenu. KPN heeft ruimte voor twee eigen begroetingen. Handig: zet er één in voor gewone dagen en één voor je vakantie.</p>
<h2>Voicemail inspreken op iPhone en Samsung</h2>
<p><strong>iPhone.</strong> Open de Telefoon-app en ga naar Voicemail. Tik op Begroeting, kies Aangepast en neem je tekst op. Heb je de nieuwe weergave van de Telefoon-app, dan zit de begroeting onder Wijzig. Zie je deze knoppen niet, dan loopt het via 1233. De stappen staan ook in de {bron('https://support.apple.com/en-mt/guide/iphone/iph3c99490e/ios', 'iPhone-gebruikershandleiding')}.</p>
<p><strong>Samsung en andere Android-telefoons.</strong> Bel 1233 en volg het menu. Bij sommige toestellen kan het ook in de Telefoon-app, via de drie puntjes, Instellingen en Voicemail.</p>
<h2>Zo klinkt je voicemail professioneel</h2>
<ul>
<li>Ga in een stille kamer staan. In een auto of lege ruimte klinkt je stem hol.</li>
<li>Praat iets langzamer dan normaal, zeker bij een telefoonnummer.</li>
<li>Glimlach terwijl je praat. Dat hoor je echt terug.</li>
<li>Bel jezelf daarna met een andere telefoon en luister of alles klopt.</li>
<li>Zet na je vakantie meteen de gewone tekst terug.</li>
</ul>
<h2>Voicemail of altijd iemand die opneemt?</h2>
<p>Een nette voicemail helpt, maar niet elke beller spreekt iets in. Wie een lekkage heeft of snel een offerte wil, belt vaak het volgende bedrijf. Mis je zo klanten, dan kun je je telefoon bij geen gehoor ook laten opnemen door een <a href="/telefoonassistent/">AI-telefoonassistent</a>.</p>
<div class="tabel vm-vgl"><table><thead><tr><th></th><th>Voicemail</th><th>AI-telefoonassistent</th></tr></thead><tbody>
<tr><td>Wat de beller hoort</td><td>Je ingesproken tekst en een piep</td><td>Een gesprek: hij noemt je bedrijfsnaam en vraagt waar het over gaat</td></tr>
<tr><td>Vragen beantwoorden</td><td>Nee</td><td>Ja, over je diensten, werkgebied en openingstijden</td></tr>
<tr><td>Wat jij krijgt</td><td>Een bericht dat je moet afluisteren</td><td>Een mail met naam, nummer en vraag</td></tr>
<tr><td>Kosten</td><td>Meestal bij je abonnement</td><td>€99,95 per maand met 300 belminuten</td></tr>
</tbody></table></div>
<p>Je houdt je eigen nummer. Je zet alleen <a href="/telefoon-doorschakelen/">doorschakelen bij geen gehoor</a> aan. Heb je ook een nieuwe website nodig, dan zit de telefoonassistent in het pakket Website + AI + telefoon. Met het <a href="/start-2027/">startaanbod 2027</a> zijn de eerste drie maanden gratis. Daarna kost het €149 per maand en kun je elke maand opzeggen. Prijzen excl. btw.</p>
''' + script(dict(bedrijf='[bedrijf]', datum='[datum]', begin='Goedendag, je bent verbonden met de voicemail van {b}.',
 zin=dict(bezig='We zijn aan het werk en kunnen nu niet opnemen.', dicht='We zijn op dit moment gesloten.', vakantie='We zijn even dicht en vanaf {d} weer bereikbaar.'),
 vraag=dict(kort='Spreek na de toon je naam, telefoonnummer en vraag in.', klus='Spreek na de toon je naam, telefoonnummer en adres in en vertel kort om welke klus het gaat.', afspraak='Wil je een afspraak maken? Spreek na de toon je naam, telefoonnummer en gewenste dag in.'),
 eind=dict(bezig='Dan bellen we je vandaag nog terug.', dicht='Dan bellen we je de volgende werkdag terug.', vakantie='Dan bellen we je terug zodra we er weer zijn.')), 'Gekopieerd'),
 faq=[('Hoe spreek ik mijn voicemail in?', 'Bel met je mobiel naar 1233 en kies in het menu voor je begroeting of welkomstboodschap. Neem je tekst op, luister hem terug en sla hem op. Dit werkt zo bij KPN, Vodafone en Odido.'),
      ('Wat is een goede zakelijke voicemailtekst?', '“Goedendag, u bent verbonden met de voicemail van [naam] van [bedrijf]. Ik kan nu niet opnemen. Spreek uw naam, nummer en vraag in, dan bel ik u vandaag nog terug.”'),
      ('Hoe lang moet een voicemailtekst zijn?', 'Houd het op 10 tot 15 seconden, dus ongeveer 30 tot 40 woorden. Duurt het langer, dan haken bellers eerder af.'),
      ('Wat spreek ik in als ik met vakantie ben?', 'Noem de datum waarop je weer bereikbaar bent en wie de beller bij spoed kan bellen. Zet na je vakantie meteen je gewone tekst terug.'),
      ('Kan ik mijn voicemail in het Engels inspreken?', 'Ja. Heb je Nederlandse en Engelse klanten, houd dan beide talen kort en begin met het Nederlands. Engelse teksten staan op onze <a href="/en/professional-voicemail-greeting/">Engelse pagina met voorbeelden</a>.'),
      ('Kan iemand anders opnemen in plaats van mijn voicemail?', 'Ja. Je schakelt je telefoon bij geen gehoor door, bijvoorbeeld naar een collega of een telefoonassistent. Onze AI-telefoonassistent kost €99,95 per maand excl. btw met 300 belminuten.')],
 endkop='Laat bellers niet meer bij je voicemail uitkomen', endtekst='Hoor eerst gratis hoe een assistent met jouw bedrijfsnaam klinkt. Daarna beslis je.',
 endknoppen='<a class="btn" href="#aanvragen">Vraag een gratis voorbeeld aan</a><a class="btn ghost" href="/start-2027/">Bekijk het startaanbod 2027</a>',
 meer=[('/telefoonassistent/', 'Telefoonassistent'), ('/telefoon-doorschakelen/', 'Telefoon doorschakelen'), ('/antwoordservice/', 'Antwoordservice'),
       ('/telefoonservice-voor-bedrijven/', 'Telefoonservice voor bedrijven'), ('/ai-voor-installateurs/', 'Installateurs'), ('/ai-voor-aannemers/', 'Aannemers'),
       ('/ai-voor-kappers-en-salons/', 'Kappers en salons'), ('/google-bedrijfsprofiel/', 'Google Bedrijfsprofiel aanmaken'), ('/start-2027/', 'Start 2027: 3 maanden gratis'), ('/prijzen/', 'Prijzen')])

# ------------------------------------------------------------------ EN
KE = 'Copy this script'
VB_EN = [
 ('1. Short and professional', 'Hello, you’ve reached [name] at [company]. I can’t take your call right now. Please leave your name, number and the reason for your call, and I’ll call you back today.'),
 ('2. Contractor or plumber on a job', 'Hi, this is [name] with [company]. I’m on a job and can’t pick up. Leave your name, number, address and a quick description of the work, and I’ll call you back after four.'),
 ('3. After hours', 'Thanks for calling [company]. We’re closed right now. Our hours are Monday through Friday, 8:30 to 5. Leave your name, number and question, and we’ll call you back the next business day.'),
 ('4. Vacation', 'Hello, you’ve reached [name] at [company]. I’m on vacation and back on [date]. If it can’t wait, please call my colleague [name] at [number]. Otherwise, leave a message and I’ll call you when I’m back.'),
 ('5. Holidays', 'Thanks for calling [company]. We’re closed for the holidays and back on [date]. Leave your name, number and question, and we’ll call you that day. Happy holidays!'),
 ('6. Freelancer or sole proprietor', 'Hi, this is [name]. I’m working with a client right now. Leave your name, number and what you need help with, and I’ll get back to you within one business day.'),
 ('7. Hair salon', 'Thanks for calling [salon]. We’re with a client and can’t get to the phone. To book, leave your name, number and the day you’d like, or book online at [website].'),
 ('8. Emergency service', 'You’ve reached [company]. We can’t take your call right now. If this is an emergency, call [emergency number]. For anything else, leave your name, address and number, and we’ll call you back the next business day.'),
 ('9. Restaurant', 'Thanks for calling [restaurant]. We’re either serving guests or closed. You can book a table at [website]. To change or cancel a booking for today, leave your name, the time and the number of guests.'),
 ('10. Office or front desk', 'Thank you for calling [company]. Everyone is helping other customers. Leave your name, number and who you’re trying to reach, and we’ll call you back within the hour.'),
]
EN = dict(
 lang='en', pad='/en/professional-voicemail-greeting/', alt='/voicemail-inspreken/', auteur='Eva Dijkstra',
 title='Professional voicemail greeting: 10 scripts to copy',
 desc='Professional voicemail greeting for your business: use the free script maker, copy one of 10 examples and see how to record it on iPhone or Android.',
 crumb='Professional voicemail greeting',
 h1='Professional voicemail greeting: 10 scripts to copy',
 answer='A professional voicemail greeting takes 10 to 15 seconds and covers four things: your business name, why you can’t answer, what the caller should leave, and when you’ll call back. For example: “You’ve reached Miller Plumbing. We’re on a job right now. Leave your name, number and address, and we’ll call you back today.” Write your own below.',
 voordelen=[('check', '10 examples', 'From contractors to vacation and after hours, free to copy.'), ('clock', 'Done in no time', 'Enter your business name and your script is ready.'), ('phone', 'Or have it answered', 'An assistant that talks to the caller for you.')],
 topknoppen='<a class="btn" href="#script-maker">Write my greeting</a><a class="btn ghost" href="/en/phone-assistant/">Have every call answered</a>',
 inhoud=f'''{CSS}<h2 id="script-maker">Business voicemail greeting generator</h2>
<p>Enter your business name and pick your situation. Then read the script out loud while you record it.</p>
''' + maker(dict(l_bedrijf='Your business name', ph='E.g. Miller Plumbing', l_situatie='Why can’t you answer?',
 situaties=[('bezig', 'We’re working or on another call'), ('dicht', 'We’re closed'), ('vakantie', 'Vacation or holidays')],
 l_vraag='What should the caller leave?', vragen=[('kort', 'Name, number and question'), ('klus', 'Name, address and the job'), ('afspraak', 'Name, number and preferred day')],
 l_terug='When are you back?', ph_terug='E.g. Monday, January 4',
 start='Hello, you’ve reached [company]. We’re helping other customers and can’t take your call right now. Please leave your name, number and question after the tone. We’ll call you back today.', knop=KE)) + '''
<h2>What should a professional voicemail greeting say?</h2>
<p>A caller wants to know two things: is this the right business, and will someone help me? This order answers both:</p>
<ol class="stappen">
<li><strong>Your business name.</strong> The caller knows right away they dialed the right number.</li>
<li><strong>Why you can’t answer.</strong> One short sentence: you’re on a job, on another call or closed.</li>
<li><strong>What to leave.</strong> Ask for a name, a number and the reason for the call. For a job, ask for the address too.</li>
<li><strong>When you’ll call back.</strong> Promise something you can keep. “Today” beats “as soon as possible”.</li>
</ol>
<p>Skip “your call is important to us”. It takes time and tells the caller nothing.</p>
<h2>10 business voicemail greeting examples</h2>
<p>Copy a script and replace the parts in brackets.</p>
''' + '\n'.join(voorbeeld(k, t, KE) for k, t in VB_EN) + f'''
<h2>How to record your voicemail greeting on iPhone</h2>
<ol class="stappen">
<li>Open the <strong>Phone</strong> app and go to <strong>Voicemail</strong>. In the newer unified layout, tap the filter button first.</li>
<li>Tap <strong>Greeting</strong>. In the unified layout, tap <strong>Edit</strong> and then <strong>Edit Voicemail Greeting</strong>.</li>
<li>Choose <strong>Custom</strong>, record your script and play it back.</li>
<li>Save it when you’re happy.</li>
</ol>
<p>Apple describes both layouts in the {bron('https://support.apple.com/en-mt/guide/iphone/iph3c99490e/ios', 'iPhone User Guide')}. If you don’t see these options, your carrier uses a voicemail number instead.</p>
<h2>How to record your voicemail greeting on Android</h2>
<p>Open the Phone app, then press and hold <strong>1</strong> to call your voicemail. Follow the menu to the greeting settings and record your script. The menu keys differ by carrier, so listen to the options before you press anything.</p>
<h2>How to sound professional</h2>
<ul>
<li>Record in a quiet room. Cars and empty rooms make your voice sound hollow.</li>
<li>Speak a little slower than usual, especially when you give a phone number.</li>
<li>Smile while you talk. People really can hear it.</li>
<li>Call yourself from another phone and check that everything is right.</li>
<li>Switch back to your regular greeting as soon as you return from vacation.</li>
</ul>
<h2>Voicemail or someone who always answers?</h2>
<p>A good greeting helps, but not every caller leaves a message. Someone with a burst pipe or a rush job often calls the next business instead. If that costs you customers, an <a href="/en/phone-assistant/">AI phone assistant</a> can pick up the calls you miss.</p>
<div class="tabel vm-vgl"><table><thead><tr><th></th><th>Voicemail</th><th>AI phone assistant</th></tr></thead><tbody>
<tr><td>What the caller hears</td><td>Your recorded greeting and a beep</td><td>A conversation: it answers with your business name and asks what they need</td></tr>
<tr><td>Answers questions</td><td>No</td><td>Yes, about your services, area and hours</td></tr>
<tr><td>What you get</td><td>A message to listen to</td><td>An email with name, number and question</td></tr>
<tr><td>Cost</td><td>Usually part of your phone plan</td><td>$99.95 per month with 300 call minutes</td></tr>
</tbody></table></div>
<p>You keep your own number and only turn on <a href="/en/call-forwarding/">call forwarding for unanswered calls</a>. Need a new website too? The Website + AI + phone plan includes the phone assistant. With <a href="/en/start-2027/">Start 2027</a> the first three months are free. After that it’s $149 per month, and you can cancel any month. Prices excl. sales tax/VAT; EU customers pay in euros.</p>
''' + script(dict(bedrijf='[company]', datum='[date]', begin='Hello, you’ve reached {b}.',
 zin=dict(bezig='We’re helping other customers and can’t take your call right now.', dicht='We’re closed right now.', vakantie='We’re away and back on {d}.'),
 vraag=dict(kort='Please leave your name, number and question after the tone.', klus='After the tone, please leave your name, number and address, and tell us briefly about the job.', afspraak='To make an appointment, leave your name, number and preferred day after the tone.'),
 eind=dict(bezig='We’ll call you back today.', dicht='We’ll call you back the next business day.', vakantie='We’ll call you back when we return.')), 'Copied'),
 faq=[('What is a good professional voicemail greeting?', '“Hello, you’ve reached [name] at [company]. I can’t take your call right now. Please leave your name, number and the reason for your call, and I’ll call you back today.”'),
      ('How long should a business voicemail greeting be?', 'Keep it to 10 to 15 seconds, or about 30 to 40 words. Callers are more likely to hang up on a longer one.'),
      ('What should I say in a vacation voicemail greeting?', 'Say when you’re back and who to call if it can’t wait. Switch back to your regular greeting on your first day back.'),
      ('Is this voicemail greeting generator free?', 'Yes. You can write and copy as many scripts as you like without an account. You record the greeting yourself, which sounds more personal than a computer voice.'),
      ('Can someone answer instead of my voicemail?', 'Yes. Forward unanswered calls to a colleague, an answering service or a phone assistant. Our AI phone assistant costs $99.95 per month excl. tax with 300 call minutes.')],
 endkop='Give callers an answer instead of a beep', endtekst='Hear for free how an assistant sounds with your business name. Then decide.',
 endknoppen='<a class="btn" href="/en/phone-assistant/">Hear your own assistant</a><a class="btn ghost" href="/en/start-2027/">Start 2027: 3 months free</a>',
 meer=[('/en/phone-assistant/', 'Phone assistant'), ('/en/call-forwarding/', 'Call forwarding'), ('/en/virtual-receptionist/', 'Virtual receptionist'),
       ('/en/answering-service-for-small-business/', 'Answering service'), ('/en/ai-for-hvac-and-plumbing/', 'HVAC and plumbing'), ('/en/ai-for-contractors/', 'Contractors'),
       ('/en/ai-for-hair-salons/', 'Hair salons'), ('/en/google-business-profile-setup/', 'Google Business Profile setup'), ('/en/start-2027/', 'Start 2027: 3 months free'), ('/en/pricing/', 'Pricing')])


if __name__ == '__main__':
    for p in (NL, EN):
        pad = kp.pagina(p, p['lang'])
        f = os.path.join(kp.ROOT, pad.strip('/'), 'index.html')
        t = open(f, encoding='utf-8').read()
        for oud, nieuw in zip(('2026-12-20', '20 december 2026', '20 December 2026'), DATUM):
            t = t.replace(oud, nieuw)
        open(f, 'w', encoding='utf-8').write(t)
        print(pad, len(p['title']), len(html.unescape(p['desc'])), len(p['answer'].split()))
