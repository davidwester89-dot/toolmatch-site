#!/usr/bin/env python3
"""Maakt /betalen/ (doorsturen naar de betaalpagina), /betaald/ (stand na betalen) en /afmelden/ (geen nieuws meer) op basis van de opmaak van /correcties/."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
basis = (R / "correcties/index.html").read_text(encoding="utf-8")

def pagina(pad, titel, kruimel, inhoud, script):
    s = basis
    s = re.sub(r"<title>.*?</title>", f"<title>{titel} | ToolMatch</title>", s, flags=re.S)
    s = s.replace("https://toolmatch.nl/correcties/", f"https://toolmatch.nl/{pad}/")
    s = re.sub(r'(<meta name="description" content=")[^"]*(")', rf"\g<1>{titel} bij ToolMatch.\g<2>", s)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', rf"\g<1>{titel}\g<2>", s)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', rf"\g<1>{titel} bij ToolMatch.\g<2>", s)
    i, j = s.find('<main'), s.find('</main>')
    s = s[:i] + f'<main id="main" class="page">\n<article class="doc">\n  <nav class="crumbs" aria-label="Kruimelpad"><a href="/">ToolMatch</a> / <span>{kruimel}</span></nav>\n{inhoud}\n</article>\n' + s[j:]
    s = re.sub(r'<script src="/correcties/correcties\.js\?v=\d+" defer></script>', f'<script src="/{pad}/{script}?v=3" defer></script>', s)
    assert f"/{pad}/{script}" in s and 'name="robots" content="noindex' in s
    (R / pad).mkdir(exist_ok=True); (R / pad / "index.html").write_text(s, encoding="utf-8")

pagina("betalen", "Betalen", "Betalen", '''  <h1>Je gaat naar de betaalpagina</h1>
  <p class="answer" id="bt-tekst">Een ogenblik, we sturen je door naar de beveiligde betaalpagina van Mollie (iDEAL of creditcard).</p>
  <p id="bt-hand" hidden><a class="btn" id="bt-link" href="#">Ga naar de betaalpagina</a></p>
  <p class="cr-msg fout" id="bt-fout" hidden>Deze betaallink klopt niet. Gebruik de knop uit je bestelmail of de link in je factuur. Lukt het niet? Mail ons op <a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a>.</p>''', "betalen.js")

pagina("betaald", "Je betaling", "Je betaling", '''  <h1 id="bd-kop">Even kijken naar je betaling</h1>
  <p class="answer" id="bd-tekst" aria-live="polite">We halen de stand van je betaling op.</p>
  <div class="cr-stand" id="bd-kaart" hidden><b id="bd-nr"></b><span id="bd-bedrag"></span></div>
  <p id="bd-opnieuw" hidden><a class="btn" id="bd-link" href="#">Betaal nu</a></p>
  <p id="bd-factuur" hidden><a id="bd-pdf" href="#" target="_blank" rel="noopener">Open je factuur (pdf)</a></p>
  <p id="bd-verder" hidden>Je krijgt een bevestiging per mail. Daarna zetten we je website klaar en krijg je een link om alles rustig te controleren.</p>''', "betaald.js")
pagina("afmelden", "Afmelden", "Afmelden", '''  <h1 id="af-kop">Geen nieuws meer ontvangen</h1>
  <p class="answer" id="af-tekst" aria-live="polite">Met één klik krijg je geen nieuws en aanbiedingen meer van ToolMatch. Mails over je bestelling, je facturen en je website blijf je wel krijgen.</p>
  <p id="af-doe"><button class="btn" id="af-knop" type="button">Meld me af</button></p>
  <p class="cr-msg fout" id="af-fout" hidden>Deze afmeldlink klopt niet. Mail ons op <a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a>, dan melden wij je af.</p>''', "afmelden.js")
print("geschreven: betalen/index.html, betaald/index.html, afmelden/index.html")
