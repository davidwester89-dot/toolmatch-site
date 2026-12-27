#!/usr/bin/env python3
"""Maakt uit de teksten in scripts/ de pagina's van de voorwaarden (/algemene-voorwaarden/ en /en/terms/)
en van de verwerkersovereenkomst (/verwerkersovereenkomst/ en /en/data-processing-agreement/).
De Nederlandse tekst is leidend voor de inhoud: wijzig je die, vertaal de wijziging dan ook in de Engelse en draai dit script en voorwaarden_pdf.py."""
import re, html, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
TALEN = {
    "nl": dict(ander="en", bron="scripts/algemene-voorwaarden.md", basis="over-ons/index.html", van="https://toolmatch.nl/over-ons/", pad="/algemene-voorwaarden/", kop="Algemene voorwaarden",
               artikel="Artikel", anker="artikel", titel="Algemene voorwaarden | ToolMatch", og="Algemene voorwaarden ToolMatch", tekst="De algemene voorwaarden van ToolMatch, ook als pdf.",
               home="/", onder="Matchcheck (eenmanszaak) · KvK 42213411 · Nederland", pdf="/algemene-voorwaarden/algemene-voorwaarden-toolmatch.pdf", knop="Download als pdf", extra=""),
    "en": dict(ander="nl", bron="scripts/terms-and-conditions.md", basis="en/about/index.html", van="https://toolmatch.nl/en/about/", pad="/en/terms/", kop="Terms and conditions",
               artikel="Article", anker="article", titel="Terms and conditions | ToolMatch", og="Terms and conditions ToolMatch", tekst="The terms and conditions of ToolMatch, also available as a PDF.",
               home="/en/", onder="Matchcheck (sole proprietorship) · KvK 42213411 · The Netherlands", pdf="/en/terms/terms-and-conditions-toolmatch.pdf", knop="Download as PDF",
               extra='<p>This is a translation of our <a href="/algemene-voorwaarden/" hreflang="nl">Dutch terms and conditions</a>.</p>\n'),
}
TALEN["avg-nl"] = dict(TALEN["nl"], ander="avg-en", bron="scripts/verwerkersovereenkomst.md", pad="/verwerkersovereenkomst/", kop="Verwerkersovereenkomst",
    titel="Verwerkersovereenkomst | ToolMatch", og="Verwerkersovereenkomst ToolMatch", tekst="De verwerkersovereenkomst van ToolMatch volgens de AVG, ook als pdf.",
    pdf="/verwerkersovereenkomst/verwerkersovereenkomst-toolmatch.pdf", extra='<p>Deze overeenkomst hoort bij onze <a href="/algemene-voorwaarden/">algemene voorwaarden</a>.</p>\n')
TALEN["avg-en"] = dict(TALEN["en"], ander="avg-nl", bron="scripts/data-processing-agreement.md", pad="/en/data-processing-agreement/", kop="Data processing agreement",
    titel="Data processing agreement | ToolMatch", og="Data processing agreement ToolMatch", tekst="The GDPR data processing agreement of ToolMatch, also available as a PDF.",
    pdf="/en/data-processing-agreement/data-processing-agreement-toolmatch.pdf",
    extra='<p>This agreement forms part of our <a href="/en/terms/">terms and conditions</a>. It is a translation of the <a href="/verwerkersovereenkomst/" hreflang="nl">Dutch data processing agreement</a>.</p>\n')

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"toolmatch\.nl(/[\w/-]+/)", r'<a href="\1">toolmatch.nl\1</a>', t)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)

def maak(taal):
    t, ander = TALEN[taal], TALEN[TALEN[taal]["ander"]]
    nl, en = (t, ander) if taal.endswith("nl") else (ander, t)
    md = (R / t["bron"]).read_text(encoding="utf-8")
    basis = (R / t["basis"]).read_text(encoding="utf-8")
    versie = md.split("\n")[2].split(".")[0]  # "Versie 4, 10 december 2026"
    uit, lijst = [], False
    for regel in md[md.find(f"## {t['artikel']} 1."):].split("\n"):
        r = regel.rstrip()
        if r.startswith("- "):
            if not lijst: uit.append("<ul>"); lijst = True
            uit.append("<li>" + inline(r[2:]) + "</li>"); continue
        if lijst: uit.append("</ul>"); lijst = False
        if not r or r == "---": continue
        m = re.match(rf"## ({t['artikel']} (\d+)\. .*)", r)
        if m: uit.append(f'<h2 id="{t["anker"]}-{m.group(2)}">{inline(m.group(1))}</h2>'); continue
        m = re.match(r"(\d{1,2}\.\d{1,2}) (.*)", r)
        uit.append(f'<p><strong>{m.group(1)}</strong> {inline(m.group(2))}</p>' if m else f"<p>{inline(r)}</p>")
    if lijst: uit.append("</ul>")

    kop = basis[:basis.find("<body")]
    kop = re.sub(r"<title>.*?</title>", f"<title>{t['titel']}</title>", kop, flags=re.S)
    kop = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{t["tekst"]}">\n<meta name="robots" content="noindex">', kop)
    kop = kop.replace(t["van"], "https://toolmatch.nl" + t["pad"])
    kop = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t["og"]}">', kop)
    kop = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{t["tekst"]}">', kop)
    for hl, pad in (("nl", nl["pad"]), ("en", en["pad"]), ("x-default", nl["pad"])):
        kop = re.sub(rf'(<link rel="alternate" hreflang="{hl}" href=")[^"]*', rf"\1https://toolmatch.nl{pad}", kop)
    kop = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", kop, flags=re.S)
    start = re.search(r"<body.*?<main[^>]*>", basis, re.S).group(0)
    start = re.sub(r'(<a class="lang" href=")[^"]*', rf"\1{ander['pad']}", start)  # taalknop naar dezelfde pagina
    eind = basis[basis.find("</main>"):]
    pagina = (kop + start + f'\n<article class="doc">\n<p class="crumbs"><a href="{t["home"]}">ToolMatch</a> › {t["kop"]}</p>\n<h1>{t["kop"]}</h1>\n'
              f'<p class="byline">{html.escape(versie)} · {t["onder"]}</p>\n' + t["extra"] +
              f'<p><a class="btn sm" href="{t["pdf"]}">{t["knop"]}</a></p>\n'
              + "\n".join(uit) + "\n</article>\n" + eind)
    doel = R / t["pad"].strip("/") / "index.html"
    doel.parent.mkdir(parents=True, exist_ok=True)
    doel.write_text(pagina, encoding="utf-8")
    print("geschreven", doel.relative_to(R), len(pagina), "tekens,", sum(1 for x in uit if x.startswith("<h2")), "artikelen")

for taal in TALEN: maak(taal)
