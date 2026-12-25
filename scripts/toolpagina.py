#!/usr/bin/env python3
"""Hulpje: bouwt een NL tool-pagina in de stijl van /gratis-ai-tool-proberen/ (head, header, footer, consent)."""
import re, json
def bouw(path, crumb, title, ogtitle, desc, h1, answer, demo_html, body_html, faq, endtitle, endtekst, script, css="", app_ld=None, cta_pakket="Start"):
    src = open('gratis-ai-tool-proberen/index.html').read()
    h = 0
    for ch in path: h = (h * 31 + ord(ch)) % (2**32)
    auteur = ["Maarten Schouten", "Eva Dijkstra", "Joris Veenstra"][h % 3]
    graph = [{"@type": "Article", "headline": h1, "inLanguage": "nl-NL", "datePublished": "2026-12-09", "dateModified": "2026-12-09", "author": {"@type": "Person", "name": auteur}, "publisher": {"@type": "Organization", "name": "ToolMatch", "url": "https://toolmatch.nl/"}, "mainEntityOfPage": "https://toolmatch.nl" + path, "image": "https://toolmatch.nl/og.jpg"}]
    if app_ld: graph.append(app_ld)
    graph += [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faq]},
              {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "ToolMatch", "item": "https://toolmatch.nl/"}, {"@type": "ListItem", "position": 2, "name": crumb, "item": "https://toolmatch.nl" + path}]}]
    hp = src.split('</head>')[0]
    hp = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', hp)
    for k, v in [('name="description"', desc), ('property="og:description"', desc), ('property="og:title"', ogtitle)]:
        hp = re.sub(r'(<meta ' + re.escape(k) + r' content=")[^"]*', lambda m: m.group(1) + v, hp)
    hp = hp.replace('https://toolmatch.nl/gratis-ai-tool-proberen/', 'https://toolmatch.nl' + path)
    hp = re.sub(r'<link rel="alternate" hreflang[^>]*>\n', '', hp)
    hp = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + '</script>', hp, flags=re.S)
    top = src[src.index('</head>'):src.index('<main')]
    top = re.sub(r'<a class="lang" href="[^"]*"', '<a class="lang" href="/en/"', top)
    faqh = '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</div>'
    main = f'''<main id="main" class="page">
<article class="doc">
  <nav class="crumbs" aria-label="Kruimelpad"><a href="/">ToolMatch</a> / <span>{crumb}</span></nav>
  <h1>{h1}</h1>
  <p class="byline">Door {auteur} · bijgewerkt <time datetime="2026-12-09">9 december 2026</time></p>
  <p class="answer">{answer}</p>
{demo_html}
{body_html}
  <h2>Veelgestelde vragen</h2>
  {faqh}
  <div class="endcta">
    <h2>{endtitle}</h2>
    <p>{endtekst}</p>
    <div class="pcta"><a class="btn" href="/?pakket={cta_pakket}#aanvragen">Vraag gratis een demo aan</a><a class="btn ghost" href="/wat-kost-een-ai-tool/">Bekijk prijzen</a></div>
  </div>
'''
    rest = src[src.index('  <nav class="meer"'):]
    rest = re.sub(r'<script src="/demo.js\?v=\d+" defer></script>', f'<script src="{script}" defer></script>', rest)
    assert script in rest
    out = hp + css + top + main + rest
    open(path.strip('/') + '/index.html', 'w').write(out)
    print('schreef', path, len(out))
