#!/usr/bin/env python3
"""Home helderder (Dave 18-12-2026): demo-invoer in de hero, tijdlijn 'na je aanvraag', prijzen verwijzen naar /prijzen/,
blok 'jij drukt op de knop' met vergelijking en wat we niet doen, minder herhaling van 'gratis demo'.
Idempotent via marker. Draai vanuit repo-root: python3 scripts/home_helder.py"""
M = "<!--home-helder-1-->"
fn = "index.html"
s = open(fn, encoding="utf8").read()
if M in s:
    raise SystemExit("al gedaan")

def ver(oud, nieuw, n=1):
    global s
    assert s.count(oud) >= 1, oud[:70]
    s = s.replace(oud, nieuw) if n == 0 else s.replace(oud, nieuw, n)

# 1. hero: zelf je website plakken
ver('  <p class="lp-demo">Heb je al een website? <a href="/demo/">Zie in 2 minuten je gratis demo →</a></p>\n',
    M + '''
  <form class="hd" action="/demo/" method="get" data-klik="hero-demo">
    <style>.hd{max-width:560px;margin:22px auto 6px;background:#fff;border:1px solid var(--line2,#dfe5e1);border-radius:18px;padding:16px 16px 12px;text-align:left;box-shadow:0 6px 24px rgba(18,19,21,.06)}.hd label{display:block;font-weight:800;margin:0 0 8px;color:var(--txt,#121315)}.hd .hd-r{display:flex;gap:8px;flex-wrap:wrap}.hd input[type=text]{flex:1 1 200px;min-width:0;padding:12px 14px;border:1px solid var(--line2,#cfd8d2);border-radius:10px;font:inherit;background:#fff}.hd button{flex:none;padding:12px 18px;border:0;border-radius:10px;background:var(--g,#5be07a);color:var(--g-ink,#0b1a10);font:inherit;font-weight:700;cursor:pointer}.hd p{margin:8px 0 0;font-size:14px;color:var(--mut,#5f6b63)}@media(max-width:560px){.hd button{flex:1 1 100%}}</style>
    <label for="hd-u">Plak je website en zie je eigen voorbeeld</label>
    <div class="hd-r"><input type="text" id="hd-u" name="u" inputmode="url" autocomplete="url" placeholder="jouwbedrijf.nl" required><input type="hidden" name="utm_source" value="home-hero"><button type="submit">Maak mijn voorbeeld</button></div>
    <p>Klaar in 2 minuten. Geen website? <a href="/gratis-ai-tool-proberen/">Probeer de AI met je eigen vraag →</a></p>
  </form>
''')

# 2. werkwijze wordt tijdlijn 'na je aanvraag'
a = s.index('<section class="plain" id="werkwijze">'); b = s.index('</section>', a) + len('</section>')
s = s[:a] + '''<section class="plain" id="werkwijze">
  <p class="kicker">Werkwijze</p>
  <h2 class="mid">Wat gebeurt er<br>na je aanvraag?</h2>
  <p class="lead">Je weet vooraf wat er komt en wanneer.</p>
  <style>.tl{list-style:none;margin:28px auto 0;padding:0;max-width:720px;text-align:left}.tl li{position:relative;padding:0 0 22px 34px}.tl li:before{content:"";position:absolute;left:6px;top:6px;width:12px;height:12px;border-radius:50%;background:var(--g,#5be07a)}.tl li:after{content:"";position:absolute;left:11px;top:22px;bottom:0;width:2px;background:var(--line2,#dfe5e1)}.tl li:last-child{padding-bottom:0}.tl li:last-child:after{display:none}.tl b{display:block;font-size:13px;letter-spacing:.05em;text-transform:uppercase;color:var(--g-txt,#1d7a3a)}.tl h3{margin:2px 0 4px;font-size:1.15rem}.tl p{margin:0}</style>
  <ol class="tl">
    <li><b>Vandaag</b><h3>Je aanvraag</h3><p>Je vertelt welke taak je tijd kost. Dat kost 5 minuten.</p></li>
    <li><b>Binnen 1 werkdag</b><h3>Een mail van een mens</h3><p>Met hooguit twee vragen, zodat de demo over jouw werk gaat.</p></li>
    <li><b>Binnen 48 uur</b><h3>Je demo staat in je mail</h3><p>Een werkende versie met jouw eigen voorbeeld. Je probeert hem zelf uit.</p></li>
    <li><b>Na de demo</b><h3>Eén vaste prijs, per mail</h3><p>Je weet vooraf precies wat het kost. Past het niet? Dan stopt het hier en betaal je niets.</p></li>
    <li><b>5 tot 10 werkdagen later</b><h3>Je tool staat live</h3><p>Pas nu start het maandbedrag. Twee correctierondes zitten erin.</p></li>
  </ol>
</section>''' + s[b:]

# 3. prijzen: knoppen zonder herhaling, één verwijzing naar de prijspagina
for p in ("Start", "Pro", "Ultra"):
    ver(f'data-pakket="{p}">Start met een gratis demo</a>', f'data-pakket="{p}">Kies {p}</a>')
ver('<p class="small">Excl. btw. Raad je ons aan bij een andere ondernemer, dan krijgen jullie allebei een maand abonnement cadeau. <a href="/wat-kost-een-ai-tool/#klant-werft-klant">Alle kosten</a></p>',
    '<p class="small">Excl. btw. Geen opstartkosten: je betaalt alleen het maandbedrag, vanaf het moment dat je tool live staat. Het AI-gebruik loopt bij een tool op maat via een account op jouw naam, meestal €1 tot €30 per maand.</p>\n'
    '  <p style="margin-top:18px"><a class="btn ghost" href="/prijzen/">Alle prijzen en wat erbij zit</a></p>')

# 4. zekerheid: scherper, plus vergelijking en wat we niet doen
ver('<h3>Mens beslist</h3><p>De tool maakt concepten. Jij of je team verstuurt.</p>',
    '<h3>Jij drukt op de knop</h3><p>Wij bouwen alleen tools die concepten maken. Versturen doe jij.</p>')
a = s.index('<section class="plain">\n  <p class="kicker">Vragen</p>')
s = s[:a] + '''<section class="plain" id="verschil">
  <p class="kicker">Het verschil</p>
  <h2 class="mid">Zelf ChatGPT gebruiken<br><span class="acc">of een tool van ons?</span></h2>
  <style>.vg{width:100%;max-width:860px;margin:26px auto 0;border-collapse:collapse;text-align:left;background:#fff;border-radius:16px;overflow:hidden;font-size:15.5px}.vg th,.vg td{padding:13px 14px;border-bottom:1px solid var(--line2,#e6ebe8);vertical-align:top}.vg thead th{background:#f1f4f2;font-size:13px;letter-spacing:.04em;text-transform:uppercase}.vg thead th:last-child{background:var(--g,#5be07a);color:var(--g-ink,#0b1a10)}.vg tbody th{font-weight:700;width:24%}.vg tr:last-child td,.vg tr:last-child th{border-bottom:0}.nd{max-width:860px;margin:22px auto 0;background:#fff;border:1px solid var(--line2,#dfe5e1);border-radius:16px;padding:20px 22px;text-align:left}.nd h3{margin:0 0 8px}.nd ul{margin:0 0 10px;padding-left:20px}.nd li{margin:5px 0}.nd p{margin:0}@media(max-width:640px){.vg{font-size:14px}.vg th,.vg td{padding:10px 9px}.vg tbody th{width:26%}}</style>
  <table class="vg">
    <thead><tr><th scope="col"></th><th scope="col">Zelf ChatGPT</th><th scope="col">Tool van ToolMatch</th></tr></thead>
    <tbody>
      <tr><th scope="row">Jouw bedrijf</th><td>Elke keer opnieuw uitleggen wie je bent en wat je vraagt</td><td>Kent je prijzen, je toon en je eigen voorbeelden</td></tr>
      <tr><th scope="row">Waar je werkt</th><td>Een los venster, met kopiëren en plakken</td><td>In je website, je mail of je eigen pakket</td></tr>
      <tr><th scope="row">Je klanten</th><td>Kunnen er niets mee</td><td>Krijgen dag en nacht antwoord op je site</td></tr>
      <tr><th scope="row">Je gegevens</th><td>Op een persoonlijk account, zonder afspraken over klantgegevens</td><td>Account op jouw naam, opslag in de EU, verwerkersovereenkomst</td></tr>
      <tr><th scope="row">Je tijd</th><td>Jij zoekt uit wat werkt en houdt het zelf bij</td><td>Wij bouwen, testen met jouw voorbeelden en onderhouden</td></tr>
    </tbody>
  </table>
  <div class="nd">
    <h3>Wat we bewust niet bouwen</h3>
    <ul>
      <li>Tools die sollicitanten beoordelen of selecteren</li>
      <li>Tools die krediet of verzekeringen beoordelen</li>
      <li>Tools die medisch, juridisch of financieel advies geven</li>
      <li>Tools die zelf iets versturen of betalen zonder jouw akkoord</li>
    </ul>
    <p>Daar hoort een mens te beslissen. Zo weet je ook waar je bij ons aan toe bent.</p>
  </div>
</section>

''' + s[a:]

# 5. minder herhaling rond het formulier
ver('Stuur mijn aanvraag, gratis', 'Stuur mijn aanvraag')
ver('href="#prijzen">Prijzen</a><a href="#cookies"', 'href="/prijzen/">Prijzen</a><a href="#cookies"')
open(fn, "w", encoding="utf8").write(s)
print("home ok")
