#!/usr/bin/env python3
"""Bouwt "Mijn site": /mijn-site/ en /en/my-site/ (noindex, alleen voor klanten) en de voorbeeldsite om uit te proberen.
    python3 scripts/klantsite/mijnsite_pagina.py        (vanuit de repo-root)
Kop en voettekst komen van het assistentportaal. De voorbeeldsite is de bakkerij uit scripts/voorbeeldsites.py."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from maak_bewerkbaar import map_om

V = "3"
W = Path(__file__).resolve().parents[2]
for bron, doel, titel, noscript, anders in (
        ("assistent/portaal", "mijn-site", "Mijn site: pas je website zelf aan | ToolMatch", "Zet JavaScript aan om je site aan te passen.", "/en/my-site/"),
        ("en/assistant/portal", "en/my-site", "My site: edit your website yourself | ToolMatch", "Turn on JavaScript to edit your site.", "/mijn-site/")):
    s = (W / bron / "index.html").read_text(encoding="utf8")
    s = re.sub(r"<title>.*?</title>", f"<title>{titel}</title>", s)
    s = re.sub(r"<main.*?</main>", f'<main id="main">\n<div id="mijnsite"><noscript>{noscript}</noscript></div>\n</main>', s, flags=re.S)
    s = re.sub(r'<script src="[^"]*portaal\.js[^"]*" defer></script>', f'<script src="/mijn-site/mijnsite.js?v={V}" defer></script>', s)
    s = re.sub(r'(<link rel="stylesheet" href="/pagina\.css[^>]*>)', rf'\1\n<link rel="stylesheet" href="/mijn-site/mijnsite.css?v={V}">', s)
    s = s.replace('<a class="btn sm" href="/#aanvragen">Vraag je tool aan</a>', '<a class="btn sm" href="/website-laten-maken/#aanvragen">Vraag je website aan</a>')
    s = s.replace('<a class="btn sm" href="/en/#request">Free demo</a>', '<a class="btn sm" href="/en/#request">Get your website</a>')
    s = re.sub(r'(<a class="lang" href=")[^"]*', rf"\g<1>{anders}", s)
    (W / doel).mkdir(parents=True, exist_ok=True); (W / doel / "index.html").write_text(s, encoding="utf8")
for bron, doel in (("website-voorbeeld/bakkerij", "mijn-site/proef"), ("en/website-example/bakery", "en/my-site/demo")):
    s = (W / bron / "index.html").read_text(encoding="utf8")
    s = re.sub(r'<aside class="tmbalk">.*?</aside>\n?|<script src="/meet\.js" defer></script>\n?', "", s, flags=re.S)
    (W / doel).mkdir(parents=True, exist_ok=True); (W / doel / "index.html").write_text(s, encoding="utf8")
    print(doel, *map_om(W / doel, "proef", alleen_lijst=True))
