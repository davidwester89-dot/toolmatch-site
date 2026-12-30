#!/usr/bin/env python3
"""Kleedt alle pagina's behalve de homepage aan (28-12-2026): kop met foto of toestel, beeld naast de tekst en een slotblok.
Alles wat dit script toevoegt staat tussen <!--a--> en <!--/a-->. Een nieuwe ronde haalt dat eerst weg, dus de tekst van de
pagina blijft precies zoals hij was en je mag het zo vaak draaien als je wilt. schil.py roept dit script aan.
    python3 scripts/aankleding.py          alles (NL en EN)
    python3 scripts/aankleding.py --uit    alles weer weg
NIEUWE PAGINA: zet hem in PAGINAS. De Engelse pagina volgt vanzelf via de taalknop in de kop.
Foto's: media/branche/<naam>-800.webp en -1600.webp. Schermen: media/scherm/<naam>-<taal>.webp (scripts/schermen.cjs)."""
import re, sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from apparaten import iphone, macbook

WORTEL = Path(__file__).resolve().parent.parent
A, Z = "<!--a-->", "<!--/a-->"

# ---- beelden -------------------------------------------------------------------------------------------------------
def foto(naam, alt="", eerst=False, klas="", maten="(max-width:760px) 100vw, 520px"):
    """Foto uit media/branche; "naam@30% 20%" zet het onderwerp in beeld."""
    naam, _, punt = naam.partition("@")
    return (f'<img{klas and f" class={chr(34)}{klas}{chr(34)}"} src="/media/branche/{naam}-800.webp" srcset="/media/branche/{naam}-800.webp 800w, /media/branche/{naam}-1600.webp 1600w" '
            f'sizes="{"(max-width:760px) 100vw, 70vw" if eerst else maten}" width="1600" height="900" alt="{escape(alt)}" '
            f'{"fetchpriority=" + chr(34) + "high" + chr(34) if eerst else "loading=" + chr(34) + "lazy" + chr(34)} decoding="async"{punt and f" style={chr(34)}object-position:{punt}{chr(34)}"}>')

def scherm(src, w, h, alt, eerst):
    return f'<img src="{src}" width="{w}" height="{h}" alt="{escape(alt)}" {"fetchpriority=" + chr(34) + "high" + chr(34) if eerst else "loading=" + chr(34) + "lazy" + chr(34)} decoding="async">'

BALK = {"bakker": "#1d120b", "horeca": "#1b1613", "kapper": "#f8f0e6", "installateur": "#ffffff", "aannemer": "#ffffff", "hovenier": "#1a2018", "auto": "#ffffff", "makelaar": "#f1f4f8",
        "advocaat": "#17130f", "notaris": "#f2f5f3", "administratie": "#ffffff", "fysio": "#eef6f6", "schoon": "#eff6fb", "transport": "#2b2e31", "webshop": "#f4f5f3"}
NAAM = {"nl": dict(bakker="jouwbakkerij.nl", horeca="jouwrestaurant.nl", kapper="jouwkapsalon.nl", installateur="jouwinstallatiebedrijf.nl", aannemer="jouwaannemer.nl", hovenier="jouwhovenier.nl", auto="jouwautobedrijf.nl",
                   makelaar="jouwmakelaar.nl", advocaat="jouwadvocaat.nl", notaris="jouwnotaris.nl", administratie="jouwadministratiekantoor.nl", fysio="jouwfysio.nl", schoon="jouwschoonmaakbedrijf.nl", transport="jouwtransportbedrijf.nl", webshop="jouwwebshop.nl"),
        "en": dict(bakker="yourbakery.com", horeca="yourrestaurant.com", kapper="yourhairsalon.com", installateur="yourhvac.com", aannemer="yourcontractor.com", hovenier="yourlandscaping.com", auto="yourgarage.com",
                   makelaar="yourrealestate.com", advocaat="yourlawfirm.com", notaris="yournotary.com", administratie="youraccountant.com", fysio="yourphysio.com", schoon="yourcleaning.com", transport="yourtransport.com", webshop="yourstore.com")}
# deze branches tonen het topvoorbeeld (scripts/topvoorbeelden.py): map, Engelse map, kleur bovenaan op de telefoon
TOP = {"installateur": ("kamer-en-ketel", "kamer-en-ketel", "#dfe8f3"), "horeca": ("nagloed", "nagloed", "#eeb999"), "webshop": ("peer-en-kap", "peer-en-kap", "#e9e4fb")}
LICHT = lambda k: int(BALK[k][1:3], 16) > 120

def toestellen(soort, taal, eerst, alt=""):
    """soort: 'site:kapper' laptop en telefoon met de voorbeeldsite; 'mac:naam' laptop met een scherm; 'tel:naam' telefoon met een scherm;
    'mactel:naam:naam' allebei; 'werk' de site van Van Langen Art; 'vernieuwd' dezelfde site voor en na."""
    p = soort.split(":")
    if p[0] == "site":
        k = p[1]
        return (f'<div class="toneel">{macbook(scherm(f"/media/voorbeeldsite/{k}-{taal}.webp", 1280, 800, alt, eerst), NAAM[taal][k])}'
                f'<div class="voor">{iphone(scherm(f"/media/voorbeeldsite/{k}-{taal}-mobiel.webp", 780, 1500, "", eerst), BALK[k], licht=LICHT(k))}</div></div>')
    if p[0] == "top":
        m = TOP[p[1]]
        return (f'<div class="toneel">{macbook(scherm(f"/media/voorbeeldsite/top-{m[0]}-{taal}.webp", 1280, 800, alt, eerst), NAAM[taal][p[1]])}'
                f'<div class="voor">{iphone(scherm(f"/media/voorbeeldsite/top-{m[0]}-{taal}-mobiel.webp", 780, 1500, "", eerst), m[2], licht=True)}</div></div>')
    if p[0] == "mac":
        return f'<div class="toneel solo">{macbook(scherm(f"/media/scherm/{p[1]}-{taal}.webp", 1280, 800, alt, eerst), ADRES[taal].get(p[1], "toolmatch.nl"))}</div>'
    if p[0] == "tel":
        return f'<div class="toneel tel">{iphone(scherm(f"/media/scherm/{p[1]}-{taal}.webp", 780, 1500, alt, eerst), "#fff" if p[1] != "bericht" else "#f2f2f7", licht=True)}</div>'
    if p[0] == "mactel":
        return (f'<div class="toneel">{macbook(scherm(f"/media/scherm/{p[1]}-{taal}.webp", 1280, 800, alt, eerst), ADRES[taal].get(p[1], "toolmatch.nl"))}'
                f'<div class="voor">{iphone(scherm(f"/media/scherm/{p[2]}-{taal}.webp", 780, 1500, "", eerst), "#fff", licht=True)}</div></div>')
    if p[0] == "werk":
        return (f'<div class="toneel">{macbook(scherm("/media/werk/van-langen-art-home-1280.webp", 1280, 800, "Van Langen Art", eerst), "vanlangenart.nl")}'
                f'<div class="voor">{iphone(scherm("/media/werk/van-langen-art-mobiel-780.webp", 780, 1600, "", eerst), "#fff", licht=True)}</div></div>')
    raise SystemExit("onbekend toestel: " + soort)

ADRES = {"nl": dict(dashboard="dashboard.jouwbedrijf.nl", merk="jouwhovenier.nl", assistent="jouwbakkerij.nl", offerte="tool.jouwbedrijf.nl", postvak="tool.jouwbedrijf.nl", portaal="portaal.jouwbedrijf.nl", leads="toolmatch.nl", check="toolmatch.nl/website-check", kalender="toolmatch.nl"),
         "en": dict(dashboard="dashboard.yourcompany.com", merk="yourlandscaping.com", assistent="yourbakery.com", offerte="tool.yourcompany.com", postvak="tool.yourcompany.com", portaal="portal.yourcompany.com", leads="toolmatch.nl", check="toolmatch.nl/en/website-grader", kalender="toolmatch.nl")}

def beeld3d(naam, eerst, alt="", taal="nl"):
    if taal == "en" and (WORTEL / f"media/3d/{naam}-en.webp").exists(): naam += "-en"      # beeld met tekst erin
    d = (WORTEL / f"media/3d/{naam}.webp").read_bytes(); w, h = maat(d)
    return (f'<img class="los" src="/media/3d/{naam}.webp" width="{w}" height="{h}" alt="{escape(alt)}" '
            f'{"fetchpriority=" + chr(34) + "high" + chr(34) if eerst else "loading=" + chr(34) + "lazy" + chr(34)} decoding="async">')

def maat(d):
    """Breedte en hoogte uit een webp met doorzichtigheid (VP8X)."""
    if d[12:16] == b"VP8X": return 1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")
    if d[12:16] == b"VP8L": b = int.from_bytes(d[21:25], "little"); return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
    return int.from_bytes(d[26:28], "little") & 0x3FFF, int.from_bytes(d[28:30], "little") & 0x3FFF

# ---- welke pagina krijgt wat ---------------------------------------------------------------------------------------
def P(kop, duo=(), slot=None, site=None, **k): return dict(kop=kop, duo=duo, slot=slot, site=site, **k)

PAGINAS = {
    # branches: foto, voorbeeldsite, foto's bij de tekst
    "ai-voor-bakkers": P("foto:bakker-1", ["bakker-telefoon"], "bakker-4", "bakker"),
    "ai-voor-horeca": P("foto:horeca-1", ["horeca-4"], "horeca-3", "horeca"),
    "ai-voor-kappers-en-salons": P("foto:kapper-5", ["kapper-1"], "kapper-2", "kapper"),
    "ai-voor-installateurs": P("foto:installateur-1", ["installateur-3"], "installateur-2", "installateur"),
    "ai-voor-aannemers": P("foto:aannemer-1", ["aannemer-2"], "vakman", "aannemer"),
    "ai-voor-hoveniers": P("foto:hovenier-4", ["hovenier-2"], "hovenier-3", "hovenier"),
    "ai-voor-autobedrijven": P("foto:auto-3", ["auto-2"], "auto-1", "auto"),
    "ai-voor-makelaars": P("foto:makelaar-1", ["makelaar-4"], "makelaar-2", "makelaar"),
    "ai-voor-advocaten": P("foto:advocaat-1", ["advocaat-3"], "advocaat-2", "advocaat"),
    "ai-voor-notarissen": P("foto:notaris-5", ["notaris-4"], "notaris-2", "notaris"),
    "ai-voor-administratiekantoren": P("foto:administratie-1", ["administratie-2"], "administratie-4", "administratie"),
    "ai-voor-fysiotherapeuten": P("foto:fysio-1", ["fysio-5"], "fysio-2", "fysio"),
    "ai-voor-schoonmaakbedrijven": P("foto:schoon-1", ["schoon-3"], "schoon-4", "schoon"),
    "ai-voor-transportbedrijven": P("foto:transport-1", ["installateur-3"], "transport-2", "transport"),
    "ai-voor-webshops": P("3d:webshop", ["tel:chat"], "bakker-telefoon", "webshop"),
    # websites
    "website-laten-maken": P("werk", ["site:hovenier", "aannemer-1", "site:kapper", "avondwerk"], "vakman"),
    "website-abonnement": P("site:bakker", ["kapper-1", "administratie-2", "hovenier-4"], slot="bakker-5", tekst="abo"),
    "webshop-laten-maken": P("top:webshop", ["bakker-5", "3d:webshop", "avondwerk"], slot="bakker-telefoon", tekst="shop"),
    "website-maken": P("site:hovenier", ["bakker-4"], slot="kapper-1", tekst="site"),
    "website-laten-maken-zzp": P("foto:vakman-telefoon", ["site:aannemer", "aannemer-3", "fysio-1"], "hovenier-3"),
    "website-onderhoud": P("3d:onderhoud", ["site:auto", "auto-5", "tel:chat"], "auto-1"),
    "wordpress-onderhoud": P("tel:storing", ["avondwerk", "administratie-4"], slot="vakman-telefoon", tekst="service"),
    "website-vernieuwen": P("site:installateur", ["site:notaris", "installateur-3", "avondwerk"], "installateur-2"),
    "website-check": P("mac:check", ["site:fysio", "auto-2"], slot="vakman-telefoon", tekst="site"),
    "google-bedrijfsprofiel": P("tel:profiel", ["bakker-4", "site:bakker"], "horeca-4"),
    "vindbaar-in-chatgpt": P("foto:vakman-telefoon", ["hovenier-2", "site:hovenier"], "bakker-4"),
    "prijzen": P("site:kapper", [], "kapper-2"),
    "start-2027": P("site:makelaar", [], None),
    # telefoon
    "telefoonassistent": P("foto:kapper-telefoon", ["tel:belverslag", "bakker-telefoon", "installateur-4"], "vakman-telefoon"),
    "telefoonservice-voor-bedrijven": P("foto:installateur-4", ["tel:belverslag", "kapper-5"], "auto-3"),
    "antwoordservice": P("foto:kapper-5", ["tel:belverslag", "hovenier-1"], "bakker-telefoon"),
    "telefoon-doorschakelen": P("foto:installateur-5", ["tel:belverslag", "vakman-telefoon"], "transport-2"),
    "voicemail-inspreken": P("foto:assistent-avond", ["kapper-telefoon", "tel:belverslag"], "installateur-4"),
    # offertes en kantoorwerk
    "offertes-automatiseren-met-ai": P("foto:avondwerk", ["mac:offerte", "aannemer-5"], "vakman"),
    "offerte-maken-bouw": P("foto:aannemer-5", ["mac:offerte", "aannemer-2"], "vakman"),
    "offerte-voorbeeld": P("mac:offerte", ["aannemer-3", "installateur-2", "avondwerk"], "vakman-telefoon"),
    "ai-agent-laten-maken": P("mac:postvak", ["avondwerk"], "administratie-2"),
    "ai-automatisering-mkb": P("foto:vakman", [], slot="avondwerk", tekst="demo"),
    "wat-kost-een-ai-tool": P("3d:rekenen", [], "vakman-telefoon"),
    "klantportaal-laten-maken": P("mac:portaal", ["administratie-3", "makelaar-1", "3d:portaal"], "administratie-1"),
    "dashboard-laten-maken": P("mac:dashboard", ["administratie-2", "installateur-2"], slot="horeca-3", tekst="dash"),
    "prijscalculator-website": P("tel:calculator", ["hovenier-2", "schoon-5"], "aannemer-4"),
    # klantvragen
    "assistent": P("mactel:assistent:chat", ["site:fysio", "assistent-avond", "3d:privacy"], "assistent-avond"),
    "ai-chatbot-laten-maken": P("tel:chat", ["mac:assistent", "assistent-avond"], "kapper-5"),
    "klantenservice-automatiseren-met-ai": P("foto:assistent-avond", ["mac:postvak"], "avondwerk"),
    "assistent/wordpress": P("mac:assistent", ["tel:chat", "3d:koppelen"], "kapper-5"),
    "assistent/shopify": P("3d:webshop", ["tel:chat", "3d:koppelen"], "bakker-telefoon"),
    "assistent/wix": P("site:fysio", ["tel:chat", "3d:koppelen"], "fysio-5"),
    "assistent/chatbase-alternatief": P("3d:vergelijken", ["tel:chat", "assistent-avond"], "kapper-5"),
    "assistent/tidio-alternatief": P("3d:vergelijken", ["tel:chat", "assistent-avond"], "kapper-5"),
    "muse-whatsapp": P("foto:kapper-telefoon", ["assistent-avond", "tel:chat"], "vakman-telefoon"),
    # klanten vinden
    "meer-klanten-aantrekken": P("foto:horeca-4", ["site:kapper", "bakker-3"], "hovenier-3"),
    "social-media-posts-maken": P("tel:bericht", ["mac:kalender", "bakker-3"], "horeca-2"),
    "social-media-uitbesteden": P("mactel:kalender:bericht", ["bakker-2", "kapper-1", "avondwerk"], slot="horeca-2", tekst="social"),
    "contentkalender": P("3d:kalender", ["bakker-3"], "horeca-2"),
    "merkstrategie": P("mac:merk", ["hovenier-2", "bakker-4"], slot="hovenier-3", tekst="merk"),
    "leadgeneratie": P("mac:leads", ["advocaat-4", "transport-1", "schoon-2"], slot="advocaat-3", tekst="leads"),
    # proberen en over
    "gratis-ai-tool-proberen": P("foto:vakman-telefoon", ["mac:postvak", "administratie-2"], "avondwerk"),
    "demo": P("site:installateur", ["bakker-5"], slot="bakker-1", tekst="site"),
    "na-de-demo": P("3d:koppelen", [], slot="vakman", tekst="demo"),
    "voorbeeldbibliotheek": P("mac:offerte", [], "vakman-telefoon"),
    "ai-scan": P("3d:check", ["avondwerk", "administratie-4"], slot="administratie-5", tekst="scan"),
    "over-ons": P("werk", ["vakman", "avondwerk"], "bakker-4"),
    "contact": P("3d:contact"),
    "website-voorbeelden": P("top:webshop", [], "vakman-telefoon"),
    "oplossingen": P("mactel:assistent:chat", kaarten=True),
}
TEKST = {   # slotblok voor pagina's die er nog geen hadden
    "nl": dict(site=("Laat ons hem maken", "Een website met je eigen teksten en foto's voor €49 per maand, live binnen 5 werkdagen.", [("/website-laten-maken/#aanvragen", "Vraag je website aan"), ("/prijzen/", "Bekijk de prijzen")]),
               demo=("Zien wat het voor jou doet?", "Stuur één voorbeeld uit je eigen werk. Binnen 48 uur zie je een werkende demo.", [("/contact/#aanvragen", "Vraag een gratis demo aan"), ("/prijzen/", "Bekijk de prijzen")]),
               social=("Volgende maand staat het klaar", "Acht berichten in jouw stijl. Jij keurt ze goed en plaatst ze wanneer het je uitkomt.", [("/contact/#aanvragen", "Vraag social media aan"), ("/contentkalender/", "Gratis contentkalender")]),
               leads=("Nieuwe klanten vinden?", "Vertel wie je zoekt. Je krijgt eerst te horen hoeveel bedrijven er aan je eisen voldoen.", [("/contact/#aanvragen", "Vraag leads aan"), ("/website-laten-maken/", "Eerst een betere website")]),
               dash=("Jouw cijfers op één scherm", "Vertel wat je wilt zien en waar het nu staat. Binnen 48 uur heb je een gratis demo.", [("#aanvragen", "Vraag een gratis demo aan"), ("/prijzen/", "Bekijk de prijzen")]),
               abo=("Een nieuwe website zonder grote rekening", "Voor €49 per maand, live binnen 5 werkdagen en elke maand opzegbaar.", [("#aanvragen", "Vraag je website aan"), ("/demo/", "Bekijk gratis een voorbeeld")]),
               shop=("Wat ga jij verkopen?", "Vertel wat je verkoopt en hoeveel producten je hebt. Dan weet je vooraf wat je webshop kost.", [("#aanvragen", "Vraag je prijs aan"), ("/website-voorbeeld/peer-en-kap/", "Probeer een voorbeeldwebshop")]),
               service=("Wie houdt jouw website bij?", "Stuur je webadres. Je hoort gratis of wij het onderhoud kunnen overnemen.", [("#aanvragen", "Laat je website bekijken"), ("/website-vernieuwen/", "Liever een nieuwe website")]),
               merk=("Eén verhaal, overal hetzelfde", "Binnen 10 werkdagen weet je wat je zegt, tegen wie en waarom het klopt.", [("#aanvragen", "Vraag je merkstrategie aan"), ("#voorbeeld", "Bekijk het voorbeeld")]),
               scan=("Weten waar je tijd blijft?", "De AI-scan laat zien welke drie taken slimmer kunnen en wat dat oplevert.", [("#top", "Terug naar de scan"), ("/contact/#aanvragen", "Stel eerst een vraag")])),
    "en": dict(site=("Let us build it", "A website with your own copy and photos for $49 a month, live within 5 working days.", [("/en/#request", "Request your website"), ("/en/pricing/", "See pricing")]),
               demo=("See what it does for you", "Send one example from your own work. Within 48 hours you see a working demo.", [("/en/contact/#request", "Request a free demo"), ("/en/pricing/", "See pricing")]),
               social=("Ready for next month", "Eight posts in your style. You approve them and post them when it suits you.", [("/en/contact/#request", "Request social media"), ("/en/content-calendar-template/", "Free content calendar")]),
               leads=("Looking for new customers?", "Tell us who you’re looking for. We first tell you how many companies match.", [("/en/contact/#request", "Request leads"), ("/en/website-for-small-business/", "A better website first")]),
               dash=("Your numbers on one screen", "Tell us what you want to see and where it is now. Within 48 hours you have a free demo.", [("#request", "Request a free demo"), ("/en/pricing/", "See pricing")]),
               abo=("A new website without the big bill", "For $49 a month, live within 5 working days. Cancel any month.", [("#request", "Request your website"), ("/en/demo/", "See a free example")]),
               shop=("What are you going to sell?", "Tell us what you sell and how many products you have. You’ll know what your store costs up front.", [("#request", "Request your price"), ("/en/website-example/peer-en-kap/", "Try an example store")]),
               service=("Who looks after your website?", "Send your web address. We’ll tell you for free whether we can take over the maintenance.", [("#request", "Have your website checked"), ("/en/website-redesign/", "Get a new website instead")]),
               merk=("One story, the same everywhere", "Within 10 working days you know what to say, to whom and why it’s true.", [("#request", "Request your brand strategy"), ("#example", "See the example")]),
               scan=("Where does your time go?", "The AI scan shows which three tasks can be done smarter and what that saves you.", [("#top", "Back to the scan"), ("/en/contact/#request", "Ask a question first")])),
}
WOORD = {"nl": dict(site="Zo kan jouw website eruitzien", open="Open de voorbeeldsite", basis="/website-voorbeeld/"),
         "en": dict(site="This could be your website", open="Open the example site", basis="/en/website-example/")}

VAST = {"zelf-aanpassen": "tel:aanpassen"}      # blok met dit id krijgt altijd dit beeld, los van de rij in PAGINAS

# ---- html lezen ----------------------------------------------------------------------------------------------------
LEEG = {"img", "input", "br", "hr", "source", "meta", "link", "path", "rect", "circle", "line", "polyline", "polygon", "ellipse", "col", "wbr", "use"}
def stukken(b):
    """Splitst de inhoud van het artikel in de elementen van het bovenste niveau: [(tag, attributen, begin, eind)]."""
    uit, diep, start, kop = [], 0, 0, None
    for m in re.finditer(r"<!--.*?-->|<(/?)([a-zA-Z][\w-]*)([^>]*)>", b, re.S):
        if m[2] is None: continue
        tag = m[2].lower()
        if m[1]: diep -= 1
        else:
            if diep == 0: start, kop = m.start(), (tag, m[3])
            if tag in LEEG or m[3].endswith("/"):
                if diep == 0: uit.append((*kop, m.start(), m.end()))
                continue
            diep += 1
        if m[1] and diep == 0: uit.append((*kop, start, m.end()))
    assert diep == 0, "tags niet in balans"
    return uit

klas = lambda e: (re.search(r'class="([^"]*)"', e[1]) or [0, ""])[1].split()
plat = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()

def beeld(soort, taal, eerst=False, alt=""):
    if soort.startswith("foto:"): return foto(soort[5:], alt, eerst)
    if soort.startswith("3d:"): return beeld3d(soort[3:], eerst, alt, taal)
    if ":" in soort or soort == "werk": return toestellen(soort, taal, eerst, alt)
    return foto(soort, alt, eerst)

def slug_en():
    import json
    return {s["key"]: (s["nl"]["slug"], s["en"]["slug"]) for s in json.loads((WORTEL / "scripts/data/voorbeeldsites.json").read_text(encoding="utf8"))}
SITES = slug_en()

def aankleden(b, c, taal):
    """b = inhoud van <article>, c = regel uit PAGINAS."""
    E = stukken(b); erin = []      # (positie, volgorde, tekst)
    zet = lambda pos, t, v=0: erin.append((pos, v, A + t + Z))
    # kop: kruimelpad, titel, regel met auteur, korte uitleg en knoppen
    i = 0
    while i < len(E) and (E[i][0] == "h1" or {"crumbs", "byline", "answer", "pcta", "pr-hero", "opl-in"} & set(klas(E[i]))): 
        i += 1
        if {"pcta", "pr-hero", "opl-in"} & set(klas(E[i - 1])): break
    kopdeel = b[E[0][2]:E[i - 1][3]]
    titel = plat(re.search(r"<h1[^>]*>(.*?)</h1>", kopdeel, re.S)[1])
    fotokop = c["kop"].startswith("foto:")
    knop = ""
    m = re.search(r'<p class="lpkop" id="([^"]+)">(.*?)</p>', b, re.S)
    if m and "pcta" not in kopdeel and "pr-cta" not in kopdeel:
        n = re.search(r'<div class="pcta lp-naar">\s*<a class="btn"[^>]*>(.*?)</a>', b, re.S)
        knop = f'<p class="kop-knop"><a class="btn" href="#{m[1]}">{n[1] if n else plat(m[2])}</a></p>'
    zet(E[0][2], f'<div class="kop {"kop-foto" if fotokop else "kop-licht"}"><div class="kop-in"><div class="kop-t">')
    zet(E[i - 1][3], f'{knop}</div><div class="kop-b">{beeld(c["kop"], taal, True, titel)}</div></div></div>')
    # tekst met beeld ernaast
    if c["duo"]:
        vakken, vast = [], []
        j = i
        while j < len(E):
            if E[j][0] == "h2":
                k = j + 1
                while k < len(E) and (E[k][0] in ("p", "ul") or "pcta" in klas(E[k])) and "byline" not in klas(E[k]): k += 1
                n = len(plat(b[E[j][2]:E[k - 1][3]]))
                volgt = E[k][0] if k < len(E) else ""
                if k > j + 1 and 170 < n < 1500 and not (n < 260 and volgt in ("div", "ol", "table", "section")): 
                    anker = (re.search(r'id="([^"]+)"', E[j][1]) or [0, ""])[1]
                    if anker in VAST: vast.append((j, k - 1, VAST[anker]))
                    else: vakken.append((j, k - 1))
                j = k
            else: j += 1
        beelden = list(c["duo"])[:len(vakken)]
        kies = [vakken[round(x * (len(vakken) - 1) / max(1, len(beelden) - 1))] for x in range(len(beelden))] if len(beelden) > 1 else vakken[:1]
        rij = sorted([(j, k, wat) for (j, k), wat in zip(kies, beelden)] + vast)
        for nr, (j, k, wat) in enumerate(rij):
            kop2 = plat(b[E[j][2]:E[j][3]])
            toestel = ":" in wat
            zet(E[j][2], f'<div class="duo{" om" if nr % 2 else ""}"><div class="duo-t">')
            zet(E[k][3], f'</div><div class="duo-b{" vlak" if toestel else ""}">{beeld(wat, taal, False, kop2)}</div></div>')
    # voorbeeldsite in het websiteblok
    if c["site"]:
        for e in E:
            if "pkblok" in klas(e):
                binnen = re.search(r"</h2>\s*<p>.*?</p>", b[e[2]:e[3]], re.S)
                w = WOORD[taal]; top = TOP.get(c["site"]); url = w["basis"] + (top or SITES[c["site"]])[taal == "en"] + "/"
                zet(e[2] + binnen.end(), f'<a class="vbsite" href="{url}">{toestellen(("top:" if top else "site:") + c["site"], taal, False, w["site"])}<span><b>{w["site"]}</b><em>{w["open"]}</em></span></a>')
    # slotblok
    if c["slot"]:
        f = foto(c["slot"], "", False, "slot-foto", "(max-width:1120px) 100vw, 1080px")
        einde = [e for e in E if "endcta" in klas(e)]
        if einde: zet(einde[-1][2] + b[einde[-1][2]:].index(">") + 1, f)
        else:
            k, p, kn = TEKST[taal][c["tekst"]]
            knoppen = "".join(f'<a class="btn{" ghost" if x else ""}" href="{h}">{t}</a>' for x, (h, t) in enumerate(kn))
            na = [e for e in E if "meer" in klas(e)]
            zet(na[0][2] if na else len(b.rstrip()), f'<div class="endcta">{f}<h2>{k}</h2><p>{p}</p><div class="pcta">{knoppen}</div></div>')
    if c.get("kaarten"): erin += kaarten(b, taal)
    for pos, v, t in sorted(erin, key=lambda x: -x[0]): b = b[:pos] + t + b[pos:]
    return b

def kaarten(b, taal):
    """Overzichtspagina: klein beeld bij elke link."""
    uit = []
    for m in re.finditer(r'<li><a href="([^"]+)">', b):
        doel = m[1]
        nl = EN_NAAR_NL.get(doel.strip("/"), doel.strip("/")) if taal == "en" else doel.strip("/")
        src = KAART.get(nl)
        if not src and nl in PAGINAS:
            k = PAGINAS[nl]["kop"]
            f = k[5:] if k.startswith("foto:") else PAGINAS[nl]["slot"]
            src = f"/media/branche/{f}-800.webp" if f else None
        if src: uit.append((m.end(), 0, f'{A}<img src="{src.replace("{t}", taal)}" width="800" height="450" alt="" loading="lazy" decoding="async">{Z}'))
    return uit
KAART = {"werk/van-langen-art": "/media/werk/van-langen-art-home-640.webp", "werk/simracingmatch": "/media/werk/simracingmatch-home-640.webp",
         "website-laten-maken": "/media/voorbeeldsite/hovenier-{t}.webp", "website-abonnement": "/media/voorbeeldsite/bakker-{t}.webp", "webshop-laten-maken": "/media/voorbeeldsite/top-peer-en-kap-{t}.webp", "website-maken": "/media/voorbeeldsite/kapper-{t}.webp", "website-vernieuwen": "/media/voorbeeldsite/installateur-{t}.webp", "website-onderhoud": "/media/voorbeeldsite/auto-{t}.webp",
         "website-laten-maken-zzp": "/media/voorbeeldsite/aannemer-{t}.webp", "start-2027": "/media/voorbeeldsite/makelaar-{t}.webp", "website-check": "/media/scherm/check-{t}.webp", "assistent": "/media/scherm/assistent-{t}.webp",
         "klantportaal-laten-maken": "/media/scherm/portaal-{t}.webp", "offerte-voorbeeld": "/media/scherm/offerte-{t}.webp", "ai-agent-laten-maken": "/media/scherm/postvak-{t}.webp", "leadgeneratie": "/media/scherm/leads-{t}.webp", "dashboard-laten-maken": "/media/scherm/dashboard-{t}.webp", "merkstrategie": "/media/scherm/merk-{t}.webp",
         "social-media-uitbesteden": "/media/scherm/kalender-{t}.webp", "ai-voor-webshops": "/media/voorbeeldsite/webshop-{t}.webp", "contentkalender": "/media/contentkalender-2027-voorbeeld-760.webp", "over-ons": "/media/dave-800.webp",
         "assistent/wordpress": "/media/voorbeeldsite/fysio-{t}.webp", "assistent/shopify": "/media/voorbeeldsite/webshop-{t}.webp", "assistent/wix": "/media/voorbeeldsite/notaris-{t}.webp", "assistent/chatbase-alternatief": "/media/branche/advocaat-4-800.webp",
         "assistent/tidio-alternatief": "/media/branche/administratie-5-800.webp", "antwoordservice": "/media/branche/hovenier-1-800.webp", "ai-chatbot-laten-maken": "/media/voorbeeldsite/horeca-{t}.webp", "wat-kost-een-ai-tool": "/media/branche/administratie-2-800.webp",
         "contact": "/media/branche/kapper-5-800.webp", "prijzen": "/media/voorbeeldsite/transport-{t}.webp", "google-bedrijfsprofiel": "/media/branche/bakker-4-800.webp", "voorbeeldbibliotheek": "/media/branche/aannemer-5-800.webp"}

EN_NAAR_NL = {}
def main(uit=False):
    n = 0; paren = []; anders = []
    for nl in PAGINAS:
        s = (WORTEL / nl / "index.html").read_text(encoding="utf8")
        en = re.search(r'<a class="lang" href="/(en/[^"]*?)/?" hreflang="en"', s)
        paren.append((nl, "nl", nl))
        if en and en[1] not in EN_NAAR_NL:
            EN_NAAR_NL[en[1]] = nl; paren.append((en[1], "en", nl))
    for pad, taal, nl in paren:
        f = WORTEL / pad / "index.html"; o = f.read_text(encoding="utf8")
        s = re.sub(re.escape(A) + ".*?" + re.escape(Z), "", o, flags=re.S)
        if not uit:
            try: s = re.sub(r'(<article class="doc[^"]*">)(.*?)(</article>)', lambda m: m[1] + aankleden(m[2], PAGINAS[nl], taal) + m[3], s, count=1, flags=re.S)
            except Exception as e: raise SystemExit(f"{pad}: {e!r}")
        if s != o: f.write_text(s, encoding="utf8"); n += 1; anders.append(pad)
    print("aangekleed:" if not uit else "uitgekleed:", n, "van", len(paren), anders if n < 5 else "")

if __name__ == "__main__":
    main("--uit" in sys.argv)
