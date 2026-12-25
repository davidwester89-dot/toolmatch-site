"""Maakt SEO-/branchepagina's compact (Dave 9-12): kop, voordelen in blokjes en aanvraagformulier bovenaan,
lange tekst ingeklapt onder 'Lees meer', FAQ zichtbaar. Idempotent: pagina's met class="lp" worden overgeslagen.
Draai na elke generator-run: python3 scripts/compacte_landing.py"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["ai-agent-laten-maken","ai-automatisering-mkb","ai-chatbot-laten-maken","ai-voor-aannemers","ai-voor-administratiekantoren",
 "ai-voor-autobedrijven","ai-voor-horeca","ai-voor-installateurs","ai-voor-kappers-en-salons","ai-voor-makelaars",
 "ai-voor-schoonmaakbedrijven","ai-voor-transportbedrijven","ai-voor-webshops","klantenservice-automatiseren-met-ai",
 "offertes-automatiseren-met-ai","wat-kost-een-ai-tool"]
SVG = lambda p: '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+p+'</svg>'
IC = {
 "demo": '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
 "prijs": '<path d="M4 10h12M4 14h9M19 6a7.7 7.7 0 0 0-5.2-2A7.9 7.9 0 0 0 6 12c0 4.4 3.5 8 7.8 8 2 0 3.8-.8 5.2-2"/>',
 "regie": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>'}
VOORDELEN = [("demo","Gratis demo in 48 uur","Met jouw eigen voorbeeld. Je betaalt pas als hij klopt."),
             ("prijs","Vaste prijs","Vanaf €99 per maand, geen kosten vooraf."),
             ("regie","Jij houdt de regie","De tool maakt concepten, jij keurt goed en verstuurt.")]
def form(branche):
    return f'''<form class="formbox lpform" id="form" novalidate>
  <p class="lpkop" id="aanvragen">Vraag je gratis demo aan</p>
  <div class="f"><label for="naam">Naam *</label><input id="naam" name="naam" required autocomplete="name"></div>
  <div class="f"><label for="bedrijf">Bedrijf *</label><input id="bedrijf" name="bedrijf" required autocomplete="organization"></div>
  <div class="f"><label for="email">E-mail *</label><input id="email" name="email" type="email" required autocomplete="email"></div>
  <div class="f"><label for="taak">Welke taak kost je nu de meeste tijd? *</label><textarea id="taak" name="taak" required rows="3" placeholder="Bijv. offertes uittypen uit mijn notities"></textarea></div>
  <input type="hidden" id="branche" name="branche" value="{branche}"><input type="hidden" id="pakket" name="pakket" value="Weet ik nog niet">
  <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
  <div class="f chk"><input id="ok" type="checkbox" required><label for="ok" style="margin:0">Akkoord met de <a href="/privacy.html">privacyverklaring</a></label></div>
  <button class="btn" type="submit">Vraag gratis demo aan</button>
  <p class="msg" id="msg" role="status"></p>
</form>'''
def doe(path):
    s = path.read_text()
    if 'class="lp"' in s: return "al gedaan"
    m = re.search(r'(<p class="answer">.*?</p>)\s*(<div class="pcta">(.*?)</div>)', s, re.S)
    if not m: return "geen answer+pcta"
    pcta = m.group(3)
    b = re.search(r'data-branche="([^"]+)"', s); branche = b.group(1) if b else "Anders"
    d = re.search(r'href="(/gratis-ai-tool-proberen/[^"]*)"', pcta); demo = d.group(1) if d else "/gratis-ai-tool-proberen/"
    tiles = "".join(f'<li><span class="icn">{SVG(IC[k])}</span><b>{t}</b><span>{x}</span></li>' for k,t,x in VOORDELEN)
    lp = (f'<div class="lp"><div class="lp-l">{m.group(1)}<ul class="voordelen">{tiles}</ul>'
          f'<p class="lp-demo"><a href="{demo}">Eerst zelf proberen? Probeer de gratis AI-demo →</a></p></div>{form(branche)}</div>')
    s = s[:m.start()] + lp + s[m.end():]
    # lange tekst inklappen tot aan de FAQ
    i = s.index(lp) + len(lp)
    j = s.find('<h2>Veelgestelde vragen', i)
    if j < 0: j = s.find('<div class="endcta">', i)
    k = s.find('<h2', i)
    if 0 <= k < j:
        h1 = re.search(r'<h1>(.*?)</h1>', s, re.S).group(1)
        onderwerp = re.sub(r'<[^>]+>', '', h1).split(':')[0].strip()
        s = s[:k] + f'<details class="lees"><summary>Lees meer: hoe het werkt, voorbeelden en kosten</summary><div class="lees-in">' + s[k:j] + '</div></details>\n' + s[j:]
    # knoppen naar het formulier op deze pagina laten wijzen
    s = re.sub(r'href="/(\?[^"#]*)?#aanvragen"', 'href="#aanvragen"', s)
    path.write_text(s); return "ok " + branche
for p in PAGES:
    print(p, doe(ROOT / p / "index.html"))
