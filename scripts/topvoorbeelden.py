#!/usr/bin/env python3
"""Topvoorbeelden: vier voorbeeldsites met een eigen merk (Kamer & Ketel, Nagloed, Eb & Ontbijt, Peer & Kap).
Bron per site: scripts/topvoorbeelden/<site>/index.html, app.js en site.css. In index.html staat elke tekst als [[Nederlands||English]].
Maakt /website-voorbeeld/<site>/ (NL) en /en/website-example/<site>/ (EN); css, js en beeld worden gedeeld uit de NL-map.
De 3D-beelden (map b/) komen uit Blender; bronnen: /mnt/project-files/topvoorbeelden-2026-12-29/. Draaien: python3 scripts/topvoorbeelden.py"""
import hashlib, html, json, re, shutil
from pathlib import Path

WORTEL = Path(__file__).resolve().parent.parent
BRON = Path(__file__).resolve().parent / "topvoorbeelden"
SITES = json.loads((BRON / "sites.json").read_text(encoding="utf8"))
BALK = {"nl": ("Voorbeeldsite van ToolMatch.<span> Zo'n site maken we ook voor jou.</span>", "Maak je eigen site", "/website-maken/"),
        "en": ("Example site by ToolMatch.<span> We can make one like this for you.</span>", "Make your own site", "/en/website-builder/")}
TAAL = re.compile(r"\[\[(.*?)\|\|(.*?)\]\]", re.S)

def vertaal(s, taal):
    return TAAL.sub(lambda m: m.group(1 if taal == "nl" else 2), s)

def kies(x, taal):
    if isinstance(x, dict) and set(x) == {"nl", "en"}: return kies(x[taal], taal)
    if isinstance(x, dict): return {k: kies(v, taal) for k, v in x.items()}
    if isinstance(x, list): return [kies(v, taal) for v in x]
    return x

def main():
    for s in SITES:
        bron, uit = BRON / s["map"], WORTEL / "website-voorbeeld" / s["map"]
        uit.mkdir(parents=True, exist_ok=True)
        v = hashlib.md5((bron / "site.css").read_bytes() + (bron / "app.js").read_bytes()).hexdigest()[:8]
        for f in ("site.css", "app.js"): shutil.copyfile(bron / f, uit / f)
        sjabloon = (bron / "index.html").read_text(encoding="utf8")
        for taal in ("nl", "en"):
            t = dict(kies(s["t"], taal), beeld=f"/website-voorbeeld/{s['map']}/b/")
            if (bron / "punten.json").exists(): t["punten"] = json.loads((bron / "punten.json").read_text())
            naam, tekst, link = (*BALK[taal],)
            slug = s["map"] if taal == "nl" else s["en"]
            doel = uit if taal == "nl" else WORTEL / "en/website-example" / slug
            doel.mkdir(parents=True, exist_ok=True)
            e = html.escape
            js = json.dumps(t, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            (doel / "index.html").write_text(f'''<!DOCTYPE html>
<html lang="{taal}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(s["titel"][taal])} | ToolMatch</title>
<meta name="description" content="{e(s["omschrijving"][taal])}">
<meta name="robots" content="noindex,follow">
<meta name="theme-color" content="{s["kleur"]}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{"".join(f'<link rel="preload" href="/website-voorbeeld/f/{f}" as="font" type="font/woff2" crossorigin>' for f in s["fonts"])}
<link rel="stylesheet" href="/website-voorbeeld/{s["map"]}/site.css?v={v}">
<link rel="stylesheet" href="/website-voorbeeld/balk.css?v=1">
</head>
{vertaal(sjabloon, taal).strip()}
<aside class="tmbalk"><p>{naam}</p><a href="{link}?utm_source=voorbeeldsite-{slug}">{tekst}</a></aside>
<script type="application/json" id="t">{js}</script>
<script src="/website-voorbeeld/{s["map"]}/app.js?v={v}" defer></script>
<script src="/meet.js" defer></script>
</body></html>
''', encoding="utf8")
    print("topvoorbeelden:", len(SITES) * 2)

if __name__ == "__main__":
    main()
