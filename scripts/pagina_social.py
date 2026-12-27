import sys; sys.path.insert(0, 'scripts')
from toolpagina import bouw
css = '''<style>
.soc .cgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px}.soc .f{display:flex;flex-direction:column;gap:4px}.soc label{font-size:13px;color:var(--mut)}
.soc input[type=text],.soc select,.soc textarea{background:var(--tile);border:1px solid var(--line2);border-radius:10px;padding:10px 12px;color:#fff;font:15px Inter,sans-serif;width:100%}
.soc textarea{min-height:84px;resize:vertical;margin-top:10px}.soc .kl{display:flex;gap:8px;align-items:center;margin-top:10px;font-size:13px;color:var(--mut)}
.soc .kl label{width:30px;height:30px;border-radius:50%;cursor:pointer;position:relative;border:2px solid transparent}.soc .kl input{position:absolute;opacity:0}.soc .kl label:has(input:checked){border-color:#fff}
#soc-uit{margin-top:16px}.posts{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.post{background:#fff;border-radius:12px;padding:12px;color:#111;user-select:none;-webkit-user-select:none}
.post .ph{display:flex;gap:8px;align-items:center;margin-bottom:8px}.post .ph i{width:34px;height:34px;border-radius:50%;color:#fff;display:grid;place-items:center;font:800 15px Inter,sans-serif;font-style:normal;flex:none}
.post .ph b{display:block;font-size:13.5px;color:#111}.post .ph span{font-size:11.5px;color:#777}.doc .post p{color:#222;font-size:13.5px;line-height:1.5;margin:0}.post .tag{color:#1d4f91;font-size:13.5px}.posts{align-items:start}
.igbeeld{aspect-ratio:1/1;border-radius:8px;color:#fff;display:flex;flex-direction:column;justify-content:space-between;padding:14px;margin-bottom:8px}.igbeeld span{font:400 19px/1.15 "Archivo Black",Impact,sans-serif}.igbeeld i{font-style:normal;font-size:12px;opacity:.85}
.doc .laden{color:#ccc;grid-column:1/-1}
@media(max-width:860px){.posts{grid-template-columns:1fr}.soc .cgrid{grid-template-columns:1fr}}
</style>
'''
demo = '''  <form id="soc" class="demo soc" aria-label="Social-posts demo" novalidate>
    <div class="vbs" role="group" aria-label="Kies een voorbeeld"><span>Voorbeeld:</span><button type="button" data-vb="bakker">Bakker</button><button type="button" data-vb="schilder">Schilder</button><button type="button" data-vb="salon">Salon</button><button type="button" data-vb="garage">Garage</button></div>
    <div class="cgrid">
      <div class="f"><label for="soc-naam">Bedrijfsnaam</label><input type="text" id="soc-naam" name="naam" maxlength="40" placeholder="Bijv. Bakkerij De Korenschoof"></div>
      <div class="f"><label for="soc-branche">Branche</label><select id="soc-branche" name="branche"><option>Bakkerij</option><option>Schilder</option><option>Kapper / salon</option><option>Garage</option><option>Installateur</option><option>Hovenier</option><option>Horeca</option><option>Winkel</option><option>Zakelijke dienstverlening</option></select></div>
      <div class="f"><label for="soc-toon">Toon</label><select id="soc-toon" name="toon"><option>Vriendelijk</option><option>Zakelijk</option><option>Enthousiast</option></select></div>
      <div class="kl" role="radiogroup" aria-label="Huisstijlkleur"><span>Kleur:</span><label style="background:#2b6cb0"><input type="radio" name="kleur" value="#2b6cb0" checked aria-label="Blauw"></label><label style="background:#1d7a3a"><input type="radio" name="kleur" value="#1d7a3a" aria-label="Groen"></label><label style="background:#b4441f"><input type="radio" name="kleur" value="#b4441f" aria-label="Oranje"></label><label style="background:#c2185b"><input type="radio" name="kleur" value="#c2185b" aria-label="Roze"></label><label style="background:#222222"><input type="radio" name="kleur" value="#222222" aria-label="Zwart"></label></div>
    </div>
    <textarea name="onderwerp" id="soc-ond" maxlength="600" aria-label="Waar gaat de post over" placeholder="Waar gaat de post over? Bijv. nieuwe openingstijden, een actie of een klus die je net afrondde"></textarea>
    <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="acties"><button class="btn" type="submit">Maak mijn posts</button></div>
    <p class="hint" id="soc-hint" role="alert" hidden></p>
    <p class="note">De posts worden met AI gemaakt. We bewaren niets.</p>
    <div id="soc-uit" hidden aria-live="polite"><div class="posts"></div>
      <div class="demo-cta" style="margin-top:14px"><p><strong>Elke week posts in jouw huisstijl, klaar om in te plannen?</strong> Binnen 48 uur een gratis demo met jouw logo en onderwerpen.</p><a class="btn" href="/?pakket=Start#aanvragen" data-pakket="Start">Vraag gratis een demo aan</a></div></div>
  </form>'''
body = '''<h2>Waarom social media zo veel tijd kost</h2>
<p>Iets posten lijkt snel, maar elke keer moet je bedenken wat je zegt, het in de juiste toon zetten, een beeld kiezen en het voor elk kanaal anders opschrijven. Voor een klein bedrijf schiet het er daardoor vaak bij in. Juist de bedrijven die regelmatig iets laten zien, blijven bij klanten in beeld en worden vaker gevonden in Google.</p>
<p>Met deze tool typ je in een paar woorden waar het over gaat. De AI schrijft er drie posts van, elk passend bij het kanaal, en zet ze in je eigen huisstijl.</p>
<div class="pcta"><a class="btn" href="#soc">Probeer het gratis</a><a class="btn ghost" href="/#aanvragen">Vraag een demo op maat aan</a></div>

<h2>Wat maakt de tool?</h2>
<ul><li><strong>Facebook.</strong> Een korte, persoonlijke post met een duidelijke oproep, zoals bellen, bestellen of langskomen.</li><li><strong>Instagram.</strong> Een pakkende eerste zin, een beeld in jouw kleuren en passende hashtags.</li><li><strong>Google Bedrijfsprofiel.</strong> Een zakelijke update die meetelt voor je vindbaarheid in Google Maps.</li></ul>
<p>In de versie op maat leert de tool van je eigen eerdere posts, gebruikt hij je logo en lettertype, en zet hij je eigen foto's in het beeld. Jij keurt elke post goed voordat hij wordt ingepland.</p>

<h2>Ideeën voor posts per branche</h2>
<div class="tabel"><table><thead><tr><th>Branche</th><th>Waar je over kunt posten</th></tr></thead><tbody>
<tr><td>Bakker of slager</td><td>Seizoensproducten, feestdagen, bestellen voor het weekend</td></tr>
<tr><td>Schilder, aannemer, hovenier</td><td>Voor en na van een klus, plek in de planning, tips per seizoen</td></tr>
<tr><td>Kapper of salon</td><td>Nieuwe behandeling, nieuwe collega, vrije plekken deze week</td></tr>
<tr><td>Garage</td><td>Winterbanden, APK-herinnering, occasion van de week</td></tr>
<tr><td>Horeca</td><td>Nieuwe kaart, groepsmenu, evenementen</td></tr>
<tr><td>Zakelijke dienstverlening</td><td>Deadlines voor klanten, nieuwe regels, een korte tip</td></tr>
</tbody></table></div>

<h2>Van los idee naar vaste planning</h2>
<ol class="stappen"><li><strong>Jij geeft onderwerpen door.</strong> Een paar woorden per week is genoeg, of een foto met een zin erbij.</li><li><strong>De AI schrijft de posts.</strong> In jouw toon, voor elk kanaal apart, met beeld in je huisstijl.</li><li><strong>Jij keurt goed.</strong> Aanpassen kan met één klik of een korte opmerking.</li><li><strong>Inplannen.</strong> De posts gaan op het moment dat jouw klanten het meest kijken.</li></ol>
<p>Een tool die posts schrijft in je huisstijl valt onder het Start-pakket. Met automatisch inplannen en meerdere kanalen is het Pro. Bekijk <a href="/wat-kost-een-ai-tool/">alle pakketten en prijzen</a>, of probeer ook de <a href="/gratis-ai-tool-proberen/">gratis AI-tool voor offertes en klantmails</a>.</p>

<h2>Eerlijk over AI</h2>
<p>De AI verzint geen acties, prijzen of feiten. Wat niet in je onderwerp staat, komt niet in de post. Volgens de Europese AI-regels is bij gewone marketingteksten die je zelf controleert een AI-label meestal niet nodig, maar beelden die echt lijken en met AI zijn gemaakt, moet je wel herkenbaar maken. Daar letten we bij de versie op maat op.</p>'''
faq = [("Kan ik met AI gratis social media posts maken?", "Ja. Met deze demo maak je gratis drie posts voor Facebook, Instagram en je Google Bedrijfsprofiel. Je hebt geen account nodig."),
       ("Kan ik de posts direct kopiëren?", "Nee. De demo laat zien wat de tool kan. In de versie op maat krijg je posts in je eigen huisstijl, klaar om in te plannen."),
       ("Schrijft de AI in mijn eigen stijl?", "In de versie op maat wel: de tool leert van je eerdere posts en teksten op je website, zodat het klinkt zoals jij."),
       ("Kan de tool ook beelden maken?", "Ja. In de versie op maat zet de tool je eigen foto's en logo in een vast sjabloon in je huisstijl. Zo blijft alles herkenbaar."),
       ("Worden de posts automatisch geplaatst?", "Alleen als jij dat wilt. Standaard keur je elke post eerst goed. Automatisch inplannen kan met een koppeling naar je kanalen."),
       ("Wordt mijn tekst bewaard?", "Nee. Je onderwerp gaat alleen naar het AI-model om de posts te maken en wordt daarna niet opgeslagen.")]
bouw('/social-media-posts-maken/', 'Social-media-posts', 'Social media posts maken met AI in je huisstijl | ToolMatch', 'Social media posts maken met AI, in je eigen huisstijl',
     'Maak gratis social media posts met AI voor Facebook, Instagram en Google Bedrijfsprofiel, in je eigen kleuren. Typ een onderwerp en zie direct drie posts.',
     'Social media posts maken met AI, in je eigen huisstijl',
     'Typ in een paar woorden waar je post over gaat. De AI schrijft er drie posts van: voor Facebook, Instagram en je Google Bedrijfsprofiel, in de toon en kleuren van je bedrijf. Gratis, zonder account, en we bewaren niets.',
     demo, body, faq, 'Elke week posts zonder gedoe?', 'Binnen 48 uur een werkende demo met jouw huisstijl en onderwerpen. Gratis en zonder verplichting.', '/social.js?v=2', css,
     {"@type": "WebPage", "name": "Social media posts maken met AI (demo)", "url": "https://toolmatch.nl/social-media-posts-maken/", "inLanguage": "nl-NL", "isAccessibleForFree": True})
