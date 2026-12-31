# -*- coding: utf-8 -*-
"""Dashboards, servicecontract en merkstrategie (Dave 28-12-2026: "Dashboards kunnen we toch ook?", "Merkstrategie ook", "En servicecontracten helemaal").
/dashboard-laten-maken/, /wordpress-onderhoud/, /merkstrategie/, /website-abonnement/, /webshop-laten-maken/ en de Engelse versies. Inhoud per dienst in dienst_*.py, opbouw hier.
Een dashboard is een tool op maat: prijzen Start, Pro en Ultra zoals op /prijzen/. Wijzigt een prijs, dan ook in KEN in voorbeeld/chat.js, llms.txt en de voorwaarden.
Draai vanuit de repo-root: python3 scripts/diensten.py en daarna python3 scripts/oplossingen.py"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import koopwoord_paginas as kp  # noqa: E402
import dienst_abonnement, dienst_dashboard, dienst_merk, dienst_service, dienst_webshop  # noqa: E402

MND = {'nl': 'januari februari maart april mei juni juli augustus september oktober november december'.split(),
       'en': 'January February March April May June July August September October November December'.split()}

# Alle eigen velden komen samen in het veld taak; app.js verstuurt het formulier.
JS = '''<script>
(function(){var f=document.getElementById("form"),g=0;if(!f)return;var v=[].slice.call(f.querySelectorAll("[data-kop]"));
f.addEventListener("formdata",function(e){var d=e.formData,r=v.map(function(x){var t=String(d.get(x.name)||"").trim();if(x.name!=="taak")d.delete(x.name);return t&&x.dataset.kop+": "+t}).filter(Boolean);d.set("taak",r.join("\\n")||"-")});
f.addEventListener("submit",function(){if(!f.checkValidity()){var x=f.querySelector("input:invalid,textarea:invalid");if(x)x.focus()}});
f.addEventListener("input",function(){if(g)return;g=1;if(window.ktStap)window.ktStap("%s-start")})})();
</script>'''
# Komt iemand met zijn webadres uit de demo (?shop=), dan staat dat al in het tekstvak.
VOORVUL = '''
<script>
(function(){var s=(new URLSearchParams(location.search).get("shop")||"").slice(0,80),t=document.getElementById("taak");if(t&&!t.value&&/^[a-z0-9.-]+\\.[a-z]{2,}$/i.test(s))t.value="%s "+s+". %s "})();
</script>'''


def formulier(p, t):
    fm = p['form']
    veld = lambda n, k, l, ph: f'<div class="f"><label for="{n}">{l} *</label><input id="{n}" name="{n}" data-kop="{k}" required maxlength="150" placeholder="{ph}"></div>'
    # website per maand of per jaar: de bezoeker kiest het zelf (Dave 29-12-2026)
    betaal = f'<input type="hidden" id="pakket" name="pakket" value="{p["pakket"]}">'
    if p.get('betaal'):
        betaal = f'<div class="f"><label for="pakket">{t("Hoe wil je betalen?", "How would you like to pay?")}</label><select id="pakket" name="pakket">' + ''.join(f'<option value="{w}">{l}</option>' for w, l in p['betaal']) + '</select></div>'
    return f'''<form class="formbox lpform" id="form" novalidate data-dank="{fm['dank']}">
  <p class="lpkop" id="{t('aanvragen', 'request')}">{fm['kop']}</p>
  <p>{fm['uitleg']}</p>
  <div class="su-2"><div class="f"><label for="naam">{t('Naam', 'Name')} *</label><input id="naam" name="naam" required maxlength="110" autocomplete="name"></div>
  <div class="f"><label for="bedrijf">{t('Bedrijf', 'Company')} *</label><input id="bedrijf" name="bedrijf" required maxlength="150" autocomplete="organization"></div>
  <div class="f"><label for="email">{t('E-mail', 'Email')} *</label><input id="email" name="email" type="email" required maxlength="150" autocomplete="email"></div>
  {veld(*fm['veld'])}</div>
  <div class="f"><label for="taak">{fm['vraag']} *</label><textarea id="taak" name="taak" data-kop="{fm['vraagkop']}" rows="3" required maxlength="800" placeholder="{fm['vb']}"></textarea></div>
  <input type="hidden" id="branche" name="branche" value="Anders">{betaal}
  <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
  <div class="f chk"><input id="ok" type="checkbox" required><label for="ok" style="margin:0">{t('Akkoord met de <a href="/privacy.html">privacyverklaring</a>', 'I agree to the <a href="/privacy.html">privacy statement</a>')}</label></div>
  <button class="btn" type="submit">{p['knop']}</button>
  <p class="msg" id="msg" role="status"></p>
</form>'''


def bouw(p):
    nl = p['lang'] == 'nl'
    t = lambda a, b: a if nl else b
    url, alt, iso = 'https://toolmatch.nl' + p['pad'], 'https://toolmatch.nl' + p['alt'], p['datum']
    h = kp.head(p, p['lang'], url, alt).replace('"datePublished": "2026-12-20"', f'"datePublished": "{p["gemaakt"]}"')
    munt = t('EUR', 'USD')
    # prijs=None: per klant een prijs vooraf (webshop), dan ook geen aanbod met een bedrag in de gegevens voor Google
    prijs = {"price": p['prijs'], "priceCurrency": munt, "valueAddedTaxIncluded": False}
    if p['per']: prijs.update({"@type": "UnitPriceSpecification", "unitText": t('maand', 'month')})
    else: prijs["@type"] = "PriceSpecification"
    dienst = {"@type": "Service", "name": p['crumb'], "url": url, "description": p['desc'], "areaServed": t('NL', 'Worldwide'),
              "provider": {"@type": "Organization", "name": "ToolMatch", "url": "https://toolmatch.nl/"},
              "offers": {"@type": "Offer", "price": p['prijs'], "priceCurrency": munt, "url": url, "priceSpecification": prijs}}
    if p['prijs'] is None: del dienst["offers"]
    assert h.count('"@graph": [') == 1
    h = h.replace('"@graph": [', '"@graph": [' + json.dumps(dienst, ensure_ascii=False) + ', ')
    tpl = t('offertes-automatiseren-met-ai/index.html', 'en/automate-quotes-with-ai/index.html')
    anker = t('aanvragen', 'request')
    kop, n = re.subn(r'<a class="btn sm" href="[^"]*">[^<]*</a>', f'<a class="btn sm" href="#{anker}">{p["knopkort"]}</a>', kp.header_nav(tpl, p['alt']))
    assert n == 1
    j, m, d = iso.split('-')
    datum = f'{int(d)} {MND[p["lang"]][int(m) - 1]} {j}'
    feit = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in p['feit'])
    tweede = f'<a class="btn ghost" href="{p["knop2"][0]}">{p["knop2"][1]}</a>' if p.get('knop2') else ''
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in p['faq'])
    meer = ''.join(f'<li><a href="{u}">{x}</a></li>' for u, x in p['meer'])
    body = f'''{kop}<main id="main" class="page">
<article class="doc su">
  <nav class="crumbs" aria-label="{t('Kruimelpad', 'Breadcrumb')}"><a href="{t('/', '/en/')}">ToolMatch</a> / <span>{p['crumb']}</span></nav>
  <h1>{p['h1']}</h1>
  <p class="answer">{p['answer']}</p>
  <div class="pcta"><a class="btn" href="#{anker}">{p['knop']}</a>{tweede}</div>
  <div class="su-feit">{feit}</div>
{p['inhoud']}
{formulier(p, t)}
{p['na']}
<h2>{t('Veelgestelde vragen', 'Frequently asked questions')}</h2>
  <div class="faq">{faq}</div>
  <p class="byline">{t('Door', 'By')} {p['auteur']} · {t('bijgewerkt', 'updated')} <time datetime="{iso}">{datum}</time></p>
  <nav class="meer" aria-label="{t('Meer onderwerpen', 'More topics')}"><h2>{t('Meer lezen', 'Read more')}</h2><ul>{meer}</ul></nav>
</article>
</main>'''
    foot = kp.footer(tpl)
    assert foot.count('</body>') == 1
    extra = JS % p['stap'] + (VOORVUL % p['voorvul'] if p.get('voorvul') else '') + ''.join(f'\n<script src="{s}" defer></script>' for s in p.get('scripts', []))
    pad = os.path.join(kp.ROOT, p['pad'].strip('/'), 'index.html')
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    open(pad, 'w', encoding='utf-8').write(h + body + foot.replace('</body>', extra + '\n</body>'))
    print(p['pad'], 'titel', len(p['title']), 'omschrijving', len(p['desc']), 'antwoord', len(p['answer'].split()))


if __name__ == '__main__':
    for d in (dienst_abonnement, dienst_dashboard, dienst_service, dienst_merk, dienst_webshop): bouw(d.NL); bouw(d.EN)
