#!/usr/bin/env python3
"""Maakt /koppelingen/ (intake voor koppelingen op maat) en /correcties/bestanden/ (meegestuurde bestanden bekijken) op basis van de opmaak van /correcties/."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
basis = (R / "correcties/index.html").read_text(encoding="utf-8")

def pagina(pad, titel, kruimel, inhoud, script, css=""):
    s = basis
    s = re.sub(r"<title>.*?</title>", f"<title>{titel} | ToolMatch</title>", s, flags=re.S)
    s = s.replace("https://toolmatch.nl/correcties/", f"https://toolmatch.nl/{pad}/")
    s = re.sub(r'(<meta name="description" content=")[^"]*(")', rf"\g<1>{titel} bij ToolMatch.\g<2>", s)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', rf"\g<1>{titel}\g<2>", s)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', rf"\g<1>{titel} bij ToolMatch.\g<2>", s)
    i, j = s.find('<main'), s.find('</main>')
    s = s[:i] + f'<main id="main" class="page">\n<article class="doc">\n  <nav class="crumbs" aria-label="Kruimelpad"><a href="/">ToolMatch</a> / <span>{kruimel}</span></nav>\n{inhoud}\n</article>\n' + s[j:]
    s, n = re.subn(r'<script src="/correcties/correcties\.js\?v=\d+" defer></script>', f'<script src="/{pad}/{script}?v=1" defer></script>', s)
    assert n == 1 and 'name="robots" content="noindex' in s
    if css: s = s.replace("[hidden]{display:none!important}\n</style>", css.strip() + "\n[hidden]{display:none!important}\n</style>", 1); assert css.strip() in s
    (R / pad).mkdir(parents=True, exist_ok=True); (R / pad / "index.html").write_text(s, encoding="utf-8")

KP_CSS = '''
.kp-form label,.kp-form legend{font-weight:600;font-size:15.5px;color:var(--txt)}
.kp-form label span,.kp-form legend span{font-weight:400;color:var(--mut)}
.kp-kaart{border:1px solid var(--line2);border-radius:14px;padding:16px 16px 14px;margin:0 0 14px;min-width:0}
.kp-kaart legend{padding:0 8px;margin-left:-8px}
.kp-form select,.kp-form input[type=text],.kp-form input[type=email]{display:block;width:100%;min-height:48px;background:#fff;border:1px solid var(--line2);border-radius:12px;padding:0 14px;color:var(--txt);font:inherit;font-size:16px}
.kp-form input[type=text],.kp-form input[type=email]{margin-top:10px}
.kp-form select:focus-visible,.kp-form input:focus-visible{outline:2px solid var(--c-acc,#1d7a3a);outline-offset:1px}
.kp-form textarea{min-height:96px}
.kp-wat{margin-top:12px}.kp-wat p{margin:0 0 6px;font-size:14.5px;color:var(--mut)}
.kp-wat label{display:flex;gap:10px;align-items:flex-start;font-weight:400;font-size:15.5px;margin:0;padding:7px 0;cursor:pointer}
.kp-wat input{flex:none;width:20px;height:20px;margin:2px 0 0;accent-color:var(--c-acc,#1d7a3a)}
.kp-veld{margin:0 0 14px}
.kp-twee{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}@media(max-width:560px){.kp-twee{grid-template-columns:1fr}}
.kp-veilig{margin:4px 0 0;padding:12px 14px;border-radius:12px;background:#eef6f0;border-left:3px solid var(--c-acc,#1d7a3a);font-size:14.5px;color:var(--txt)}
'''
pagina("koppelingen", "Koppelingen doorgeven", "Koppelingen doorgeven", '''  <h1>Geef door waarmee je website moet samenwerken</h1>
  <p class="answer">Kies per onderdeel het pakket dat je gebruikt. Daarna krijg je van ons een voorstel met een vaste prijs.</p>

  <p class="cr-msg fout" id="kp-geen" hidden>Deze pagina open je met de knop uit je bestelmail. Kun je die niet vinden? Mail ons op <a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a>.</p>

  <div id="kp-blok" hidden>
    <div class="cr-stand" aria-live="polite"><b id="kp-titel"></b><span id="kp-sub"></span></div>
    <form class="cr-form kp-form" id="kp-form" novalidate>
      <div id="kp-keuzes"></div>
      <div class="kp-veld">
        <label for="kp-anders">Nog iets anders koppelen <span>(optioneel)</span></label>
        <textarea id="kp-anders" maxlength="600" placeholder="Bijvoorbeeld je nieuwsbrief, webshop of planning"></textarea>
      </div>
      <fieldset class="kp-kaart">
        <legend>Wie beheert deze pakketten bij jullie <span>(optioneel)</span></legend>
        <div class="kp-twee">
          <input type="text" id="kp-bnaam" maxlength="60" placeholder="Naam" autocomplete="name" aria-label="Naam van de beheerder">
          <input type="email" id="kp-bmail" maxlength="120" placeholder="E-mailadres" autocomplete="email" aria-label="E-mailadres van de beheerder">
        </div>
      </fieldset>
      <div class="kp-veld">
        <label for="kp-opm">Opmerking <span>(optioneel)</span></label>
        <textarea id="kp-opm" maxlength="1200" placeholder="Bijvoorbeeld wanneer het klaar moet zijn"></textarea>
      </div>
      <p class="kp-veilig">Vul hier geen wachtwoorden of API-sleutels in. De toegang regelen we later veilig samen.</p>
      <input type="text" id="kp-web" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
      <button class="btn" type="submit" id="kp-knop">Verstuur</button>
      <p class="cr-msg" id="kp-msg" role="status"></p>
    </form>
  </div>

  <h2>Zo gaat het verder</h2>
  <ol>
    <li><strong>Je geeft door waarmee je werkt.</strong> Dat kost een paar minuten en je kunt het later nog aanpassen.</li>
    <li><strong>Je krijgt een voorstel met een vaste prijs.</strong> Binnen één werkdag. We beginnen pas na je akkoord.</li>
    <li><strong>De toegang regelen we veilig.</strong> Met een uitnodiging of de inlog van het pakket zelf. Je wachtwoord hebben we nooit nodig.</li>
  </ol>''', "koppelingen.js", KP_CSS)

CB_CSS = '''
.cb-lijst{list-style:none;margin:16px 0;padding:0}.cb-lijst li{border:1px solid var(--line2);border-radius:12px;padding:12px 14px;margin:0 0 10px;background:#fff}
.cb-rij{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.cb-rij b{flex:1;min-width:140px;overflow-wrap:anywhere}.cb-rij span{color:var(--mut);font-size:14px}
.cb-lijst .btn{min-height:40px;padding:0 14px;font-size:14.5px}
.cb-lijst img{display:block;max-width:100%;height:auto;margin-top:12px;border-radius:8px}
'''
pagina("correcties/bestanden", "Bestanden bij een correctieronde", "Bestanden", '''  <h1 id="cb-kop">Bestanden bij een correctieronde</h1>
  <p class="answer" id="cb-sub">De bestanden worden opgehaald.</p>
  <p class="cr-msg fout" id="cb-geen" hidden>Deze link klopt niet of de bestanden zijn al opgeruimd.</p>
  <ul class="cb-lijst" id="cb-lijst"></ul>
  <p class="cr-msg" id="cb-msg" role="status"></p>''', "bestanden.js", CB_CSS)
print("geschreven: koppelingen/index.html, correcties/bestanden/index.html")
