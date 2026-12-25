#!/usr/bin/env python3
"""Maakt /algemene-voorwaarden/index.html uit scripts/algemene-voorwaarden.md (definitieve tekst, gelijk aan de pdf)."""
import re, html, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
md = (R / "scripts/algemene-voorwaarden.md").read_text(encoding="utf-8")
basis = (R / "over-ons/index.html").read_text(encoding="utf-8")
versie = md.split("\n")[2].split(".")[0]  # "Versie 4, 10 december 2026"

def inline(t):
    t = html.escape(t, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)

uit, lijst = [], False
for regel in md[md.find("## Artikel 1."):].split("\n"):
    r = regel.rstrip()
    if r.startswith("- "):
        if not lijst: uit.append("<ul>"); lijst = True
        uit.append("<li>" + inline(r[2:]) + "</li>"); continue
    if lijst: uit.append("</ul>"); lijst = False
    if not r or r == "---": continue
    m = re.match(r"## (Artikel (\d+)\. .*)", r)
    if m: uit.append(f'<h2 id="artikel-{m.group(2)}">{inline(m.group(1))}</h2>'); continue
    m = re.match(r"(\d{1,2}\.\d{1,2}) (.*)", r)
    uit.append(f'<p><strong>{m.group(1)}</strong> {inline(m.group(2))}</p>' if m else f"<p>{inline(r)}</p>")
if lijst: uit.append("</ul>")

titel = "Algemene voorwaarden | ToolMatch"
kop = basis[:basis.find("<body")]
kop = re.sub(r"<title>.*?</title>", f"<title>{titel}</title>", kop, flags=re.S)
kop = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="De algemene voorwaarden van ToolMatch, ook als pdf.">\n<meta name="robots" content="noindex">', kop)
kop = kop.replace("https://toolmatch.nl/over-ons/", "https://toolmatch.nl/algemene-voorwaarden/")
kop = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Algemene voorwaarden ToolMatch">', kop)
kop = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="De algemene voorwaarden van ToolMatch, ook als pdf.">', kop)
kop = re.sub(r'<link rel="alternate" hreflang="en"[^>]*>\n?', "", kop)  # geen Engelse voorwaardenpagina
kop = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", kop, flags=re.S)
start = re.search(r"<body.*?<main[^>]*>", basis, re.S).group(0)
eind = basis[basis.find("</main>"):]
pagina = (kop + start + '\n<article class="doc">\n<p class="crumbs"><a href="/">ToolMatch</a> › Algemene voorwaarden</p>\n<h1>Algemene voorwaarden</h1>\n'
          f'<p class="byline">{html.escape(versie)} · Matchcheck (eenmanszaak) · KvK 42213411 · Nederland</p>\n'
          '<p><a class="btn sm" href="/algemene-voorwaarden/algemene-voorwaarden-toolmatch.pdf">Download als pdf</a></p>\n'
          + "\n".join(uit) + "\n</article>\n" + eind)
(R / "algemene-voorwaarden/index.html").write_text(pagina, encoding="utf-8")
print("geschreven", len(pagina), "tekens,", sum(1 for x in uit if x.startswith("<h2")), "artikelen")
