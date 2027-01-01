import sys; sys.path.insert(0, 'scripts')
from toolpagina import bouw
css = '''<style>
#portaal{--pk:#2b6cb0;background:#f4f5f7;color:#1a1a1a;border-radius:14px;overflow:hidden;margin:22px 0;border:1px solid var(--line2)}
.wl{background:#0d0d0e;color:#ddd;padding:12px 14px;display:flex;flex-wrap:wrap;gap:10px;align-items:center;font-size:13px;border-bottom:1px solid var(--line2)}
.wl input[type=text]{background:#16171a;border:1px solid var(--line2);border-radius:8px;color:#fff;padding:8px 10px;font:14px Inter,sans-serif;width:170px}
.wl .kl{display:flex;gap:6px}.wl .kl label{width:28px;height:28px;border-radius:50%;cursor:pointer;position:relative;border:2px solid transparent}.wl .kl input{position:absolute;opacity:0}.wl .kl label:has(input:checked){border-color:#fff}
.phead{background:var(--pk);color:#fff;padding:14px 16px;display:flex;align-items:center;gap:10px}.phead i{width:34px;height:34px;border-radius:8px;background:#fff;color:var(--pk);display:grid;place-items:center;font:800 17px Inter,sans-serif;font-style:normal}
.phead b{font-size:16px}.phead span{margin-left:auto;font-size:12.5px;opacity:.85}
.ptabs{display:flex;gap:4px;padding:8px 10px 0;background:#fff;border-bottom:1px solid #e2e4e8;overflow-x:auto}.ptabs button{border:0;background:none;padding:10px 12px;font:600 14px Inter,sans-serif;color:#666;cursor:pointer;border-bottom:3px solid transparent;min-height:44px}
.ptabs button[aria-selected=true]{color:var(--pk);border-color:var(--pk)}
.ptab{padding:16px}#portaal h4{margin:0 0 8px;font-size:15px;color:#111}#portaal p,#portaal li{color:#333;font-size:14px;line-height:1.5}
.fases{list-style:none;padding:0;margin:0 0 14px;display:grid;grid-template-columns:repeat(5,1fr);gap:6px}.fases li{background:#fff;border:1px solid #e2e4e8;border-radius:10px;padding:8px;font-size:12.5px;margin:0}
.fases li b{display:block;font-size:13px;color:#111}.fases li span{color:#777;font-size:12px}.fases li.klaar{border-color:#2f9e55}.fases li.klaar span{color:#2f9e55}.fases li.nu{border:2px solid var(--pk)}.fases li.nu span{color:var(--pk);font-weight:600}
.pkaart,.pmap{background:#fff;border:1px solid #e2e4e8;border-radius:10px;padding:14px;margin-bottom:10px}.pkaart ul,.pmap ul{margin:0 0 10px;padding-left:18px}
#portaal label{font-size:13px;color:#555;display:block;margin:6px 0 4px}#portaal textarea,#portaal input:not([type=radio]):not([type=file]),#portaal select{width:100%;border:1px solid #cfd3d9;border-radius:8px;padding:9px 10px;font:14px Inter,sans-serif;background:#fff;color:#111}
#portaal textarea{min-height:64px}.prij{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}.prij select{width:auto!important}
.pbtn{background:var(--pk);color:#fff;border:0;border-radius:8px;padding:10px 14px;font:600 14px Inter,sans-serif;cursor:pointer;min-height:44px}.pbtn.ghost{background:#fff;color:var(--pk);border:1px solid var(--pk)}
.pmsg{color:#b0003a!important;font-size:13px!important;margin:6px 0 0}.plog{border-top:1px solid #eee;margin-top:10px;padding-top:8px}.plog p,.pticket p{margin:4px 0}
.pupload{display:inline-block;border:1px dashed var(--pk);color:var(--pk)!important;border-radius:8px;padding:10px 14px;cursor:pointer;font-weight:600}
.pform{background:#fff;border:1px solid #e2e4e8;border-radius:10px;padding:12px;display:grid;gap:8px;margin-bottom:12px}
.pbord{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.pkol{background:#eceef2;border-radius:10px;padding:8px}.pkol h4{font-size:13px!important}
.pticket{background:#fff;border-radius:8px;padding:8px;margin-bottom:6px;font-size:13px}.pticket summary{cursor:pointer;color:#111;font-size:13px}.ps{font-size:11px;border-radius:99px;padding:1px 7px;background:#e6f0ff;color:#1d4f91}.ps.bug{background:#ffe6ea;color:#a0102a}.ps.wens{background:#e8f8ee;color:#1d7a3a}
.ph{font-size:11px;color:#a0102a;font-weight:700}.pleeg{color:#888!important;font-size:12.5px!important}
.doc .fases{padding-left:0}#portaal .wl input#wl-naam{width:190px;flex:0 1 190px}
@media(max-width:640px){.fases{grid-template-columns:1fr 1fr}.pbord{grid-template-columns:1fr}.phead span{display:none}}
</style>
'''
demo = '''  <div class="pcta"><a class="btn" href="#portaal">Probeer het portaal</a><a class="btn ghost" href="/?pakket=Pro#aanvragen">Vraag een demo op maat aan</a></div>
  <div id="portaal" aria-label="Klantportaal demo">
    <div class="wl"><span>Huisstijl:</span><input type="text" id="wl-naam" value="Bouwbedrijf Noord" maxlength="30" aria-label="Bedrijfsnaam">
      <div class="kl" role="radiogroup" aria-label="Kleur"><label style="background:#2b6cb0"><input type="radio" name="wl-kleur" value="#2b6cb0" checked aria-label="Blauw"></label><label style="background:#1d7a3a"><input type="radio" name="wl-kleur" value="#1d7a3a" aria-label="Groen"></label><label style="background:#b4441f"><input type="radio" name="wl-kleur" value="#b4441f" aria-label="Oranje"></label><label style="background:#5b2a86"><input type="radio" name="wl-kleur" value="#5b2a86" aria-label="Paars"></label><label style="background:#222"><input type="radio" name="wl-kleur" value="#222222" aria-label="Zwart"></label></div></div>
    <div class="phead"><i id="p-logo">B</i><b id="p-naam">Bouwbedrijf Noord</b><span>Voorbeeldproject · Nieuwe website</span></div>
    <div class="ptabs" role="tablist"><button type="button" role="tab" data-tab="voortgang" aria-selected="true">Voortgang</button><button type="button" role="tab" data-tab="bestanden" aria-selected="false">Bestanden</button><button type="button" role="tab" data-tab="tickets" aria-selected="false">Tickets</button></div>
    <div class="ptab" id="t-voortgang"></div><div class="ptab" id="t-bestanden" hidden></div><div class="ptab" id="t-tickets" hidden></div>
  </div>
  <p class="note">Dit is een voorbeeld met verzonnen gegevens. Er wordt niets verstuurd of bewaard.</p>
  <div class="demo-cta"><p><strong>Een portaal in jouw huisstijl, voor jouw klanten?</strong> Binnen 48 uur een gratis demo met jouw logo en projectfases.</p><a class="btn" href="/?pakket=Pro#aanvragen" data-pakket="Pro">Vraag gratis een demo aan</a></div>'''
body = '''<h2>Wat is een klantportaal?</h2>
<p>Een klantportaal is een eigen, beveiligde plek waar je klant de voortgang van zijn project ziet, bestanden vindt, feedback geeft en vragen stelt. Geen losse mailtjes, WhatsApp-berichten en bijlagen meer, maar alles op één plek. Je klant logt in met een link in zijn mail en ziet alleen zijn eigen project.</p>
<ul><li><strong>Minder mail en telefoon.</strong> Klanten zien zelf hoe ver het is en waar ze op moeten reageren.</li><li><strong>Akkoord per fase.</strong> Elke goedkeuring wordt vastgelegd met datum en tijd. Geen discussie achteraf.</li><li><strong>Alle bestanden bij elkaar.</strong> Tekeningen, offertes, foto's en de overdracht in vaste mappen.</li><li><strong>Tickets in plaats van losse vragen.</strong> Vragen, fouten en wensen met prioriteit en status.</li><li><strong>In jouw huisstijl.</strong> Jouw naam, logo en kleuren, op je eigen domein.</li></ul>

<h2>Voor wie is een klantportaal?</h2>
<div class="tabel"><table><thead><tr><th>Branche</th><th>Fases in het portaal</th><th>Wat de klant er doet</th></tr></thead><tbody>
<tr><td>Aannemer of verbouwer</td><td>Ontwerp, vergunning, bouw, oplevering</td><td>Tekeningen goedkeuren, meerwerk goedkeuren, opleverpunten melden</td></tr>
<tr><td>Installateur</td><td>Advies, offerte, installatie, inregelen</td><td>Offerte tekenen, foto's van de meterkast uploaden, storing melden</td></tr>
<tr><td>Webbureau of ontwerper</td><td>Ontwerp, bouw, testen, livegang</td><td>Feedback per fase, teksten aanleveren, bugs melden</td></tr>
<tr><td>Administratiekantoor</td><td>Stukken, verwerking, controle, aangifte</td><td>Bonnen uploaden, vragen beantwoorden, aangifte goedkeuren</td></tr>
<tr><td>Interieur en keukens</td><td>Ontwerp, bestelling, montage</td><td>Ontwerp goedkeuren, leverdatum volgen, servicevraag stellen</td></tr>
</tbody></table></div>
<div class="pcta"><a class="btn" href="#portaal">Probeer het portaal</a><a class="btn ghost" href="/#aanvragen">Vraag een demo op maat aan</a></div>

<h2>Waar zit de AI in het portaal?</h2>
<p>Het portaal zelf is overzicht en structuur. AI helpt op de plekken waar het tijd scheelt:</p>
<ul><li><strong>Tickets sorteren.</strong> Een nieuwe melding krijgt automatisch een soort en prioriteit, en een voorstel voor het antwoord.</li><li><strong>Samenvattingen.</strong> Lange feedback van een klant wordt een kort lijstje met actiepunten voor je team.</li><li><strong>Statusupdates.</strong> Aan het einde van de week een korte update per klant, klaar om te versturen.</li></ul>
<p>Net als bij onze andere tools maakt de AI concepten. Jij of je team beslist wat er naar de klant gaat. Meer over hoe dat werkt bij <a href="/klantenservice-automatiseren-met-ai/">klantenservice automatiseren</a>.</p>

<h2>Veilig en van jou</h2>
<p>Je klant logt in met een eenmalige link in zijn mail, zonder wachtwoord dat kan uitlekken. Elke klant ziet alleen zijn eigen project. Bestanden en gegevens staan in de EU en je krijgt een verwerkersovereenkomst. Het portaal draait op je eigen domein, bijvoorbeeld portaal.jouwbedrijf.nl.</p>

<h2>Wat kost een klantportaal?</h2>
<p>Een portaal met fases, bestanden en tickets valt onder het Pro-pakket. Wil je het koppelen aan je planning, boekhouding of CRM, of met meerdere teams en rechten werken, dan heb je het Ultra-pakket nodig. Je ziet eerst een gratis demo in je eigen huisstijl. Bekijk <a href="/wat-kost-een-ai-tool/">alle pakketten en prijzen</a>, of combineer het met een <a href="/prijscalculator-website/">prijscalculator met online akkoord</a> op je website.</p>'''
faq = [("Wat is het verschil met een gedeelde map of mail?", "In een portaal heeft alles een vaste plek: fases, akkoorden, bestanden en vragen. Je ziet in één oogopslag wat er nog openstaat en elke goedkeuring wordt vastgelegd."),
       ("Moet mijn klant een account aanmaken?", "Nee. Je klant krijgt een inloglink per mail. Klikken is genoeg, en hij ziet alleen zijn eigen project."),
       ("Kan het portaal in mijn eigen huisstijl?", "Ja. Naam, logo, kleuren en contactgegevens stellen we in op jouw huisstijl, en het portaal draait op je eigen domein."),
       ("Welke fases kan ik gebruiken?", "Die bepaal je zelf. We zetten de stappen van jouw werkwijze erin, met per fase de onderdelen waar de klant op moet reageren."),
       ("Kan ik het koppelen aan mijn software?", "Ja. Koppelingen met bijvoorbeeld je agenda, boekhouding of CRM bouwen we op maat. Dat valt onder het Ultra-pakket."),
       ("Wordt er in deze demo iets bewaard?", "Nee. De demo draait helemaal in je browser met verzonnen gegevens. Een bestand dat je kiest, wordt niet geüpload.")]
bouw('/klantportaal-laten-maken/', 'Klantportaal', 'Klantportaal laten maken in je eigen huisstijl | ToolMatch', 'Klantportaal laten maken in je eigen huisstijl',
     'Een klantportaal in je eigen huisstijl: klanten volgen de voortgang, keuren fases goed, delen bestanden en melden vragen als ticket. Probeer de demo.',
     'Klantportaal laten maken in je eigen huisstijl',
     'Een klantportaal is één plek waar je klant de voortgang ziet, fases goedkeurt, bestanden vindt en vragen stelt als ticket. In jouw huisstijl, op je eigen domein, en met AI die tickets sorteert en updates voorbereidt. Probeer hieronder hoe het werkt.',
     demo, body, faq, 'Een portaal voor jouw klanten?', 'Binnen 48 uur een werkende demo in jouw huisstijl. Gratis en zonder verplichting.', '/portal.js?v=1', css,
     {"@type": "WebPage", "name": "Klantportaal (demo)", "url": "https://toolmatch.nl/klantportaal-laten-maken/", "inLanguage": "nl-NL", "isAccessibleForFree": True}, cta_pakket="Pro")
