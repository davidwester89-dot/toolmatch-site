# -*- coding: utf-8 -*-
"""Voorbeeldrapport van de AI-scan, NL + EN (25-12-2026). Tegelijk het sjabloon voor echte rapporten.
Opmaak = de websiteanalyse die Dave eerder maakte. Bedrijf en cijfers zijn verzonnen; zet hier nooit een echte klant in.
Draai vanuit de repo-root: python3 scripts/ai_scan_rapport.py <map>   (schrijft rapport-nl.html en rapport-en.html)
Daarna naar pdf: node scripts/ai_scan_pdf.js <map>/rapport-nl.html <uit>.pdf"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEKEN = 52 / 12
UURWAARDE = 50
# keren per week, minuten nu, minuten straks, deel dat de hulp overneemt
TAKEN = [(6, 25, 5, 1), (40, 4, 0, .5), (3, 30, 10, 1)]
UREN = [round(n * (a - b) * d / 60 * WEKEN, 1) for n, a, b, d in TAKEN]
GELD = [int(round(u * UURWAARDE / 10.0) * 10) for u in UREN]
KOSTEN = [99, 49, 0]

CSS = '''@page{size:A4;margin:20mm 20mm 18mm}@page :first{margin:0}
*{box-sizing:border-box;margin:0;padding:0}
@font-face{font-family:"Archivo Black";src:url(FONTS/archivo-black.woff2)}
@font-face{font-family:Inter;font-weight:300;src:url(FONTS/inter-300.woff2)}@font-face{font-family:Inter;font-weight:400;src:url(FONTS/inter-400.woff2)}@font-face{font-family:Inter;font-weight:600;src:url(FONTS/inter-600.woff2)}
:root{--zwart:#050505;--ink:#121315;--grijs:#5f5f5f;--lijn:#e4e4e4;--vlak:#f4f4f2;--groen:#5be07a;--gt:#1d7a3a}
body{font:400 10pt/1.55 Inter,Arial,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.cover{height:297mm;width:210mm;position:relative;padding:22mm;page-break-after:always;overflow:hidden}
.cover:before{content:"";position:absolute;left:0;top:0;width:100%;height:6mm;background:var(--zwart)}
.cover:after{content:"";position:absolute;left:22mm;top:6mm;width:34mm;height:2mm;background:var(--groen)}
.cover .logo{width:62mm;margin:6mm 0 0 -4mm}
.cover h1{font:400 40pt/1.05 "Archivo Black",sans-serif;margin-top:52mm}
.cover h1 span{background:linear-gradient(transparent 62%,var(--groen) 62%,var(--groen) 92%,transparent 92%)}
.cover .sub{font-size:14pt;font-weight:300;margin-top:8mm;max-width:150mm;line-height:1.45}
.voor,.rechts{position:absolute;bottom:30mm;line-height:1.6}.voor{left:22mm}.rechts{right:22mm;text-align:right}
.lbl{color:var(--grijs);font-size:8.5pt;text-transform:uppercase;letter-spacing:.12em;margin-bottom:1.5mm}
.sec+.sec{page-break-before:always}
.nr{font:600 8.5pt Inter;color:var(--gt);letter-spacing:.14em;text-transform:uppercase;margin-bottom:2mm}
h2{font:400 21pt/1.12 "Archivo Black",sans-serif;margin-bottom:5mm}h3{font:600 11.5pt/1.3 Inter;margin:6mm 0 1.8mm}
p{margin-bottom:2.6mm}.lead{font-size:11.5pt;font-weight:300;margin-bottom:5mm}
ul{list-style:none;margin:1mm 0 3mm}li{padding-left:5.5mm;position:relative;margin:1.3mm 0}
li:before{content:"";position:absolute;left:0;top:2mm;width:2.2mm;height:2.2mm;background:var(--groen)}.x li:before{background:var(--zwart)}
.score{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin:3mm 0 6mm}.score div{border-top:2px solid var(--zwart);padding-top:2.5mm}
.score b{display:block;font:400 17pt/1.1 "Archivo Black",sans-serif;margin-bottom:1mm}.score span{font-size:8.5pt;color:var(--grijs);line-height:1.35;display:block}
.kaart{background:var(--vlak);border-radius:2.5mm;padding:4.5mm 5mm;margin-bottom:4.5mm;break-inside:avoid}.kaart h3{margin-top:0}
.kaart p{margin-bottom:1.6mm}.som{border-top:1px solid #d9d9d4;padding-top:2mm;margin:2.5mm 0 0!important}
table{width:100%;border-collapse:collapse;font-size:9pt;margin:2mm 0 4mm}
th{text-align:left;font-weight:600;font-size:8pt;color:var(--grijs);border-bottom:1px solid var(--zwart);padding:1.6mm 2mm 1.6mm 0}
td{padding:2mm 2mm 2mm 0;border-bottom:1px solid var(--lijn);vertical-align:top}
.pr{display:inline-block;font:600 7.5pt Inter;padding:.6mm 2.2mm;border-radius:10mm;background:var(--groen);white-space:nowrap}.pr.z{background:var(--zwart);color:#fff}.pr.g{background:#e6e6e2}
.noot{font-size:8.6pt;color:var(--grijs)}
.eind{background:var(--zwart);color:#fff;border-radius:3mm;padding:7mm 8mm;margin-top:6mm;break-inside:avoid}
.eind h3{margin-top:0;font:400 14pt/1.2 "Archivo Black",sans-serif}.eind p{color:#ddd;margin-bottom:0}'''

LOGO = ('<svg class="logo" viewBox="0 0 380 120" aria-label="ToolMatch"><rect x="24" y="28" width="64" height="64" rx="5" fill="#050505"/><rect x="70" y="70" width="10" height="10" fill="#fff"/>'
        '<text x="116" y="64" style="font:300 40px Inter,Arial,sans-serif;letter-spacing:12.8px" fill="#050505">TOOL</text><text x="118" y="96" style="font:600 26px Inter,Arial,sans-serif;letter-spacing:10.9px" fill="#6f6f6f">MATCH</text></svg>')


def rapport(nl):
    t = lambda a, b: a if nl else b
    g = lambda n: ('€%d' if nl else '$%d') % n
    u = lambda x: ('%.1f' % x).replace('.', ',' if nl else '.')
    pm = t('per maand', 'a month')
    ruim = t('uur', 'hours')

    def som(i, extra=''):
        return '<p class="som"><b>%s %s %s</b> · %s %s · %s</p>' % (
            u(UREN[i]), ruim, pm, t('waarde circa', 'worth about'), g(GELD[i]),
            (t('kosten ', 'cost ') + g(KOSTEN[i]) + ' ' + pm if KOSTEN[i] else t('geen vaste kosten', 'no fixed cost')) + extra)
    lang = 'nl' if nl else 'en'
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{t('Voorbeeldrapport AI-scan | ToolMatch', 'Sample AI scan report | ToolMatch')}</title><style>{CSS.replace('FONTS', 'file://' + ROOT + '/fonts')}</style></head><body>
<section class="cover">{LOGO}
<h1>{t('AI-scan', 'AI scan')}<br><span>{t('Voorbeeldrapport', 'Sample report')}</span></h1>
<p class="sub">{t('Drie taken die slimmer kunnen, wat dat oplevert en wat het kost. Op volgorde, zodat je weet waar je begint.', 'Three tasks you can do smarter, what that saves and what it costs. In order, so you know where to start.')}</p>
<div class="voor"><p class="lbl">{t('Voor', 'For')}</p><p><b>{t('Een winkel met zakelijke klanten', 'A shop with business customers')}</b><br>{t('Verzonnen bedrijf en cijfers', 'Fictional business and figures')}</p></div>
<div class="rechts"><p class="lbl">{t('Van', 'From')}</p><p><b>ToolMatch</b><br>toolmatch.nl</p></div></section>

<section class="sec"><p class="nr">01 · {t('In het kort', 'In short')}</p>
<h2>{t('Begin bij de zakelijke offertes', 'Start with the business quotes')}</h2>
<p class="lead">{t('De winkel heeft vier mensen in dienst en levert ook aan bedrijven. Offertes gaan ’s avonds de deur uit, overdag gaat de telefoon steeds voor dezelfde vragen. Daar zit de meeste winst.', 'The shop has a staff of four and also supplies businesses. Quotes go out in the evening, and during the day the phone keeps ringing with the same questions. That is where the biggest gain is.')}</p>
<div class="score"><div><b>{u(sum(UREN))} {ruim}</b><span>{t('per maand te besparen met alle drie de taken', 'a month to save with all three tasks')}</span></div>
<div><b>{g(sum(GELD))}</b><span>{t('waarde per maand, bij €50 per uur', 'value a month, at $50 an hour')}</span></div>
<div><b>{g(sum(KOSTEN))}</b><span>{t('kosten per maand excl. btw, plus €1 tot €30 AI-gebruik', 'cost a month excl. tax, plus $1 to $30 in AI usage')}</span></div></div>
<table><tr><th style="width:9%"></th><th>{t('Taak', 'Task')}</th><th>{t('Besparing per maand', 'Saving a month')}</th><th>{t('Kosten per maand', 'Cost a month')}</th><th>{t('Advies', 'Advice')}</th></tr>
<tr><td>1</td><td>{t('Offertes voor bedrijven', 'Quotes for businesses')}</td><td>{u(UREN[0])} {ruim}</td><td>{g(KOSTEN[0])}</td><td><span class="pr z">{t('Eerst doen', 'Do first')}</span></td></tr>
<tr><td>2</td><td>{t('Steeds dezelfde klantvragen', 'The same customer questions')}</td><td>{u(UREN[1])} {ruim}</td><td>{g(KOSTEN[1])}</td><td><span class="pr">{t('Daarna', 'Next')}</span></td></tr>
<tr><td>3</td><td>{t('Berichten voor social media', 'Social media posts')}</td><td>{u(UREN[2])} {ruim}</td><td>{g(0)}</td><td><span class="pr g">{t('Kun je zelf', 'Do it yourself')}</span></td></tr></table>
<h3>{t('Zo hebben we gerekend', 'How we calculated this')}</h3>
<p>{t('De aantallen en minuten komen uit de vragenlijst. We rekenen met 4,3 weken per maand en €50 per uur. Bespaarde tijd is pas geld waard als je die tijd ook ergens voor gebruikt. Kijk daarom eerst naar de uren.', 'The numbers and minutes come from the questionnaire. We use 4.3 weeks a month and $50 an hour. Saved time is only worth money if you put it to use, so look at the hours first.')}</p></section>

<section class="sec"><p class="nr">02 · {t('De drie taken', 'The three tasks')}</p>
<h2>{t('Wat er slimmer kan', 'What can be done smarter')}</h2>
<div class="kaart"><h3>1. {t('Offertes voor bedrijven', 'Quotes for businesses')}</h3>
<p><b>{t('Nu.', 'Now.')}</b> {t('Zes offertes per week, 25 minuten per stuk. De prijzen staan in een spreadsheet en worden overgetypt.', 'Six quotes a week, 25 minutes each. Prices sit in a spreadsheet and get retyped.')}</p>
<p><b>{t('Straks.', 'Then.')}</b> {t('Je typt een paar notities. Een tool op maat pakt de juiste prijzen en zet de offerte klaar. Nakijken en versturen kost vijf minuten.', 'You type a few notes. A custom tool picks the right prices and prepares the quote. Checking and sending takes five minutes.')}</p>
<p><b>{t('Let op.', 'Watch out.')}</b> {t('De prijslijst moet eerst kloppen. Reken op een middag werk om die bij te werken.', 'The price list has to be right first. Set aside an afternoon to update it.')}</p>{som(0, t(' plus AI-gebruik', ' plus AI usage'))}</div>
<div class="kaart"><h3>2. {t('Steeds dezelfde klantvragen', 'The same customer questions')}</h3>
<p><b>{t('Nu.', 'Now.')}</b> {t('Zo’n veertig vragen per week over openingstijden, bezorgen en bestellen, vier minuten per keer.', 'About forty questions a week about opening hours, delivery and ordering, four minutes each.')}</p>
<p><b>{t('Straks.', 'Then.')}</b> {t('Een assistent op de website geeft antwoord met de informatie van de site zelf. We gaan ervan uit dat hij de helft opvangt. Bellen blijft gewoon mogelijk.', 'An assistant on the website answers with the information on the site itself. We assume it handles half. People can still call.')}</p>
<p><b>{t('Let op.', 'Watch out.')}</b> {t('Bezorgkosten staan nog niet op de site. Zet die er eerst op, anders kan de assistent er niets over zeggen.', 'Delivery costs are not on the site yet. Add them first, or the assistant can’t answer questions about them.')}</p>{som(1)}</div>
<div class="kaart"><h3>3. {t('Berichten voor social media', 'Social media posts')}</h3>
<p><b>{t('Nu.', 'Now.')}</b> {t('Drie berichten per week, een half uur per stuk.', 'Three posts a week, half an hour each.')}</p>
<p><b>{t('Straks.', 'Then.')}</b> {t('Hier heb je geen tool van ons voor nodig. Met een gratis chatbot en één vaste opdracht ben je in tien minuten klaar. Een opdracht om mee te beginnen:', 'You don’t need a tool from us for this. With a free chatbot and one standing prompt you’re done in ten minutes. A prompt to start with:')}</p>
<p><i>{t('“Schrijf een bericht van hooguit 60 woorden voor onze winkel. Toon: nuchter en vriendelijk, geen uitroeptekens. Onderwerp: [vul in]. Sluit af met onze openingstijden: [vul in].”', '“Write a post of no more than 60 words for our shop. Tone: friendly and down to earth, no exclamation marks. Topic: [fill in]. End with our opening hours: [fill in].”')}</i></p>{som(2)}</div></section>

<section class="sec"><p class="nr">03 · {t('Aan de slag', 'Getting started')}</p>
<h2>{t('De volgorde, en wat je beter zelf blijft doen', 'The order, and what to keep doing yourself')}</h2>
<table><tr><th style="width:20%">{t('Wanneer', 'When')}</th><th>{t('Wat', 'What')}</th></tr>
<tr><td>{t('Deze week', 'This week')}</td><td>{t('Bezorgkosten op de website zetten. De vaste opdracht voor social media uitproberen.', 'Put delivery costs on the website. Try the standing prompt for social media.')}</td></tr>
<tr><td>{t('Deze maand', 'This month')}</td><td>{t('Prijslijst bijwerken en drie oude offertes klaarleggen als voorbeeld. Dan kan de offertetool gemaakt worden.', 'Update the price list and pick three old quotes as examples. Then the quote tool can be built.')}</td></tr>
<tr><td>{t('Na een maand', 'After a month')}</td><td>{t('Tel hoeveel tijd een offerte nu kost. Klopt de besparing, zet dan de assistent op de site.', 'Measure how long a quote takes now. If the saving is real, add the assistant to the site.')}</td></tr></table>
<h3>{t('Niet automatiseren', 'Don’t automate')}</h3>
<ul class="x"><li><b>{t('Klachten.', 'Complaints.')}</b> {t('Een boze klant wil een mens spreken.', 'An unhappy customer wants to talk to a person.')}</li>
<li><b>{t('Onderhandelen met vaste klanten.', 'Negotiating with regular customers.')}</b> {t('Dat draait om de relatie, niet om snelheid.', 'That is about the relationship, not about speed.')}</li>
<li><b>{t('Inkopen.', 'Purchasing.')}</b> {t('Dit kost maar een kwartier per dag en vraagt vakkennis.', 'It only takes fifteen minutes a day and needs your expertise.')}</li></ul>
<h3>{t('Klantgegevens', 'Customer data')}</h3>
<p>{t('Zet geen namen, adressen of telefoonnummers van klanten in een gratis chatbot. Voor de offertetool is een verwerkersovereenkomst nodig. Die zit bij een tool op maat inbegrepen.', 'Don’t put customers’ names, addresses or phone numbers into a free chatbot. The quote tool needs a data processing agreement, which is included with a custom tool.')}</p>
<div class="eind"><h3>{t('Dit rapport is van jou', 'This report is yours')}</h3><p>{t('Je kunt er zelf mee aan de slag of het aan een ander geven. Neem je een tool bij ToolMatch, dan gaat de prijs van de scan van je eerste maandbedragen af.', 'Use it yourself or hand it to someone else. If you get a tool from ToolMatch, the price of the scan comes off your first monthly payments.')}</p></div></section></body></html>'''


if __name__ == '__main__':
    uit = sys.argv[1]
    for nl in (True, False):
        open(os.path.join(uit, 'rapport-%s.html' % ('nl' if nl else 'en')), 'w', encoding='utf-8').write(rapport(nl))
    print(UREN, sum(UREN), GELD, sum(GELD), KOSTEN)
