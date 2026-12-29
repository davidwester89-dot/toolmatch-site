#!/usr/bin/env python3
"""Zet de vormgeving van 27-12-2026 (Apple-stijl) om elke pagina heen: kop met menuknop, lettertype en de CSS.
Oudere scripts in deze map schrijven nog de vorige kop en style.css. Draai daarom na elke nieuwe of opnieuw gemaakte pagina:
    python3 scripts/schil.py
Daarna zet het de foto's, toestellen en slotblokken erop (scripts/aankleding.py).
Het script mag je zo vaak draaien als je wilt. voorbeeld/ (voorbeelden voor anderen) blijft zoals het is; de homepage krijgt alleen de versienummers."""
import glob, re, sys
from pathlib import Path

APPLE_V, HOME_V, PAGINA_V = "3", "7", "7"    # apple.css, home.css, pagina.css
APP_V, PRIJS_V = "20270101", "3"
sys.path.insert(0, str(Path(__file__).parent))
from apparaten import iphone

HOME = {"index.html", "en/index.html"}

def kop(m):
    """Merk links, menu, knop en op de telefoon een menuknop."""
    blok = re.sub(r"(<i></i>)TOOLMATCH", r"\1ToolMatch", m[0])
    nav = re.search(r"<nav>(.*?)</nav>", blok, re.S)
    if not nav: return blok
    knop = re.search(r'<a class="btn sm".*?</a>', nav[1], re.S)
    menu = nav[1].replace(knop[0], "") if knop else nav[1]
    nieuw = f'<nav id="menu">{menu}</nav>\n  ' + (knop[0] + "\n  " if knop else "") + '<button class="menuknop" type="button" aria-controls="menu" aria-expanded="false" aria-label="Menu"></button>'
    return blok.replace(nav[0], nieuw)

def pijl(m):
    """'Lees verder →' wordt een link met een getekend pijltje."""
    attr = m[1]
    if 'class="' in attr: attr = attr.replace('class="', 'class="verder ', 1)
    else: attr = ' class="verder"' + attr
    return f"<a{attr}>{m[2]}</a>"

def kaart_donker(s):
    """De zwarte blokken (startaanbod, gemiste klus) krijgen hun vorm uit pagina.css."""
    def schoon(m):
        b = re.sub(r'(<aside class="(?:s27|gemist)")[^>]*>', r"\1>", m[0])
        rollen = iter(["bk-label", "bk-kop", "", "bk-knop"] if 'class="s27"' in b else ["bk-kop", ""])
        b = re.sub(r'<p style="[^"]*">', lambda _: (lambda r: f'<p class="{r}">' if r else "<p>")(next(rollen, "")), b)
        return re.sub(r'(<a[^>]*?) style="[^"]*"', r"\1", b)
    return re.sub(r'<aside class="(?:s27|gemist)" style=.*?</aside>', schoon, s, flags=re.S)

def omzetten(s):
    s = re.sub(r'<link rel="stylesheet" href="/?style\.css[^"]*">', f'<link rel="stylesheet" href="/apple.css?v={APPLE_V}">\n<link rel="stylesheet" href="/pagina.css?v={PAGINA_V}">', s)
    s = s.replace("/fonts/archivo-black.woff2", "/fonts/inter-600.woff2")
    s = re.sub(r'(<meta name="theme-color" content=")[^"]*', r"\1#ffffff", s)
    s = re.sub(r'<header class="top">.*?</header>', kop, s, count=1, flags=re.S)
    s = re.sub(r"<style[^>]*>.*?</style>\n?", "", s, flags=re.S)
    s = kaart_donker(s)
    s = re.sub(r"<a((?: [^>]*)?)>([^<]*?) →</a>", pijl, s)
    s = re.sub(r'\s*<p class="kicker">[^<]*</p>', "", s)
    s = re.sub(r'<div class="phone">(<div class="screen"[^>]*></div>)</div>', lambda m: iphone(m[1], "#fff", licht=True), s)
    s = re.sub(r'(<video[^>]*?) style="[^"]*"', r"\1", s)
    s = s.replace('<section class="pkblok" style="margin:32px 0"', '<section class="pkblok"')
    s = re.sub(r'(<section class="pkblok"[^>]*?) style="margin:32px 0"', r"\1", s)
    s = s.replace('<p style="font-size:14px;color:var(--mut)">', '<p class="small">')
    return s

def versies(s):
    for naam, v in (("apple.css", APPLE_V), ("home.css", HOME_V), ("pagina.css", PAGINA_V), ("app.js", APP_V), ("prijs.js", PRIJS_V)):
        s = re.sub(rf'(["/]){re.escape(naam)}\?v=\w+', rf"\g<1>{naam}?v={v}", s)
    return s

def alles():
    n = 0
    for p in sorted(glob.glob("**/*.html", recursive=True)):
        if p.startswith(("voorbeeld/", "website-voorbeeld/", "en/website-example/", "scripts/", "_site/")): continue
        f = Path(p); o = f.read_text(encoding="utf8")
        s = versies(o if p in HOME else omzetten(o))
        if s != o: f.write_text(s, encoding="utf8"); n += 1
    import aankleding
    aankleding.main()    # foto's, toestellen en slotblokken
    return n

if __name__ == "__main__":
    print("bijgewerkt:", alles())
