# -*- coding: utf-8 -*-
"""Koopwoord-pagina's (zoekdata 20-12-2026): ondernemers zoeken op hun probleem
(website, onderhoud, telefoon, offerte), niet op 'AI'. NL + EN.
Draai vanuit de repo-root: python3 scripts/koopwoord_paginas.py
Header/footer worden uit bestaande pagina's gehaald, zodat ze gelijk blijven."""
import json, os, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from koopwoord_inhoud import PAGINAS  # noqa: E402

ICN = {
 'check': '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
 'euro': '<path d="M4 10h12M4 14h9M19 6a7.7 7.7 0 0 0-5.2-2A7.9 7.9 0 0 0 6 12c0 4.4 3.5 8 7.8 8 2 0 3.8-.8 5.2-2"/>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
}


def icn(n):
    return ('<span class="icn"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
            'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg></span>' % ICN[n])


def lees(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def footer(tpl):
    t = lees(tpl)
    return t[t.index('</main>') + len('</main>'):]


def header_nav(tpl, own_alt):
    t = lees(tpl)
    h = t[t.index('<a class="skip"'):t.index('<main')]
    return re.sub(r'(<a class="lang" href=")[^"]*(")', r'\g<1>%s\g<2>' % own_alt, h)


def head(p, lang, url, alt):
    nl_url = url if lang == 'nl' else alt
    en_url = alt if lang == 'nl' else url
    faq = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in p['faq']]
    home = 'https://toolmatch.nl/' + ('' if lang == 'nl' else 'en/')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": p['h1'], "description": p['desc'], "datePublished": "2026-12-20",
         "dateModified": p.get('datum', '2026-12-20'), "author": {"@type": "Person", "name": p['auteur']},
         "publisher": {"@type": "Organization", "name": "ToolMatch", "url": "https://toolmatch.nl/"},
         "image": "https://toolmatch.nl/og.jpg", "mainEntityOfPage": url, "inLanguage": "nl-NL" if lang == 'nl' else 'en'},
        {"@type": "FAQPage", "mainEntity": faq},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ToolMatch", "item": home},
            {"@type": "ListItem", "position": 2, "name": p['crumb'], "item": url}]}]}
    e = html.escape
    loc = '<meta property="og:locale" content="nl_NL">' if lang == 'nl' else '<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="nl_NL">'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="nl" href="{nl_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{nl_url}">
<meta property="og:title" content="{e(p['h1'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://toolmatch.nl/og.jpg">
{loc}
<meta name="twitter:card" content="summary_large_image">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});gtag('set','ads_data_redaction',true);</script>
<meta name="theme-color" content="#050505">
<link rel="preload" href="/fonts/archivo-black.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v=20261215">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body>
'''


def formulier(p, lang):
    if lang == 'nl':
        return f'''<form class="formbox lpform" id="form" novalidate>
  <p class="lpkop" id="aanvragen">{p['formkop']}</p>
  <div class="f"><label for="naam">Naam *</label><input id="naam" name="naam" required autocomplete="name"></div>
  <div class="f"><label for="bedrijf">Bedrijf *</label><input id="bedrijf" name="bedrijf" required autocomplete="organization"></div>
  <div class="f"><label for="email">E-mail *</label><input id="email" name="email" type="email" required autocomplete="email"></div>
  <div class="f"><label for="taak">{p['formvraag']} *</label><textarea id="taak" name="taak" required rows="3" placeholder="{p['formplaceholder']}"></textarea></div>
  <input type="hidden" id="branche" name="branche" value="Anders"><input type="hidden" id="pakket" name="pakket" value="{p['pakket']}">
  <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
  <div class="f chk"><input id="ok" type="checkbox" required><label for="ok" style="margin:0">Akkoord met de <a href="/privacy.html">privacyverklaring</a></label></div>
  <button class="btn" type="submit">{p['formknop']}</button>
  <p class="msg" id="msg" role="status"></p>
</form>'''
    return ''


def pagina(p, lang):
    url = 'https://toolmatch.nl' + p['pad']
    alt_pad = p['alt']
    alt = 'https://toolmatch.nl' + alt_pad
    tpl = 'offertes-automatiseren-met-ai/index.html' if lang == 'nl' else 'en/automate-quotes-with-ai/index.html'
    voordelen = ''.join(f'<li>{icn(i)}<b>{b}</b><span>{s}</span></li>' for i, b, s in p['voordelen'])
    kruim = 'Kruimelpad' if lang == 'nl' else 'Breadcrumb'
    home = '/' if lang == 'nl' else '/en/'
    door = 'Door' if lang == 'nl' else 'By'
    bij = 'bijgewerkt' if lang == 'nl' else 'updated'
    iso = p.get('datum', '2026-12-20')
    datum = '%d %s 2026' % (int(iso[8:]), 'december' if lang == 'nl' else 'December')
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in p['faq'])
    faqkop = 'Veelgestelde vragen' if lang == 'nl' else 'Frequently asked questions'
    meerkop = ('Meer lezen', 'Meer onderwerpen') if lang == 'nl' else ('Read more', 'More topics')
    meer = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in p['meer'])
    if p.get('zonderform'):    # één knop in de kop, geen aanvraagformulier (blog_chatgpt.py)
        top = f'''<p class="answer">{p['answer']}</p><div class="pcta">{p['topknoppen']}</div>'''
    elif lang == 'nl':
        top = f'''<div class="lp"><div class="lp-l"><p class="answer">{p['answer']}</p><ul class="voordelen">{voordelen}</ul><p class="lp-demo">{p['toplink']}</p></div>{formulier(p, lang)}</div>'''
    else:
        top = f'''<p class="answer">{p['answer']}</p><ul class="voordelen">{voordelen}</ul><div class="pcta">{p['topknoppen']}</div>'''
    body = f'''{header_nav(tpl, alt_pad)}<main id="main" class="page">
<article class="doc">
  <nav class="crumbs" aria-label="{kruim}"><a href="{home}">ToolMatch</a> / <span>{p['crumb']}</span></nav>
  <h1>{p['h1']}</h1>
  <p class="byline">{door} {p['auteur']} · {bij} <time datetime="{iso}">{datum}</time></p>
  {top}
{p['inhoud']}
<h2>{faqkop}</h2>
  <div class="faq">{faq}</div>
  <div class="endcta">
    <h2>{p['endkop']}</h2>
    <p>{p['endtekst']}</p>
    <div class="pcta">{p['endknoppen']}</div>
  </div>
  <nav class="meer" aria-label="{meerkop[1]}"><h2>{meerkop[0]}</h2><ul>{meer}</ul></nav>
</article>
</main>'''
    out = head(p, lang, url, alt) + body + footer(tpl)
    pad = os.path.join(ROOT, p['pad'].strip('/'), 'index.html')
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    with open(pad, 'w', encoding='utf-8') as f:
        f.write(out)
    return p['pad']


if __name__ == '__main__':
    for p in PAGINAS:
        print(pagina(p, p['lang']), len(p['title']), len(p['desc']))
