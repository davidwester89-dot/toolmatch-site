#!/usr/bin/env python3
"""Eén prijs in plaats van drie pakketten naast elkaar (Dave 25-12-2026: "Wederom 3 prijzen. Mega verwarrend").
Zet op home, de websitemaker en de branchepagina's (NL + EN) één kaart: Website €49, met twee extra's om aan te vinken.
Bedragen zijn gelijk gebleven (49, 79 = 49+30, 149 = 49+30+70). Gedrag: /prijs.js. Eenmalig gedraaid, vanuit repo-root.
NIET meer draaien: de kaart komt sinds 27-12-2026 uit scripts/prijskaart.py."""
import glob, html, json, re

CSS = ("<style>.plan.ep{max-width:560px;margin:26px auto 18px;padding:28px 26px}.plan.ep:hover{transform:none}"
"body .plan.ep .price{font-size:52px;margin:10px 0 0}body .plan.ep .price small{display:inline;font-size:17px}"
"body .plan.ep ul{margin:18px 0 22px;padding:0;font-size:16px}body .plan.ep li{font-size:16px}"
".ep-kop{font-weight:700;margin:0 0 10px;padding-top:20px;border-top:1px solid var(--line2)}"
".ep-x{display:grid;grid-template-columns:24px 1fr auto;gap:4px 12px;align-items:start;padding:14px;margin:0 0 10px;border:1px solid var(--line2);border-radius:14px;cursor:pointer}"
".ep-x:has(input:checked){border-color:var(--c-acc);background:#f1faf3}.ep-x input{width:22px;height:22px;margin:1px 0 0;accent-color:#1d7a3a}"
".ep-x b{display:block}.ep-x span{font-size:15px;color:var(--mut);line-height:1.45}.ep-x span b{font-size:16px;color:var(--txt,#121315)}.ep-x>strong{white-space:nowrap}"
".ep-tot{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin:14px 0 16px;font-size:17px;font-weight:700}.ep-tot b{font-size:22px}"
".plan.ep .btn{text-align:center}.ep-los{text-align:center;margin:18px 0 0}</style>")

T = {"nl": dict(cur="€", pm="per maand", kop="Erbij als je wilt", tot="Samen", knop="Kies deze website",
        ai="AI-assistent", tel="Telefoonassistent", mee="Samen met de AI-assistent, 300 belminuten per maand."),
     "en": dict(cur="$", pm="per month", kop="Add if you like", tot="Total", knop="Choose this website",
        ai="AI assistant", tel="Phone assistant", mee="Works with the AI assistant, 300 call minutes a month.")}

def kaart(taal, punten, ai, tel, keuzes):
    t = T[taal]; k0 = keuzes[0]
    attr = f'href="{html.escape(k0["href"])}"'
    if "pakket" in k0: attr += f' data-pakket="{k0["pakket"]}"'
    if "wm" in k0: attr += f' data-wm-pakket="{k0["wm"]}"'
    data = html.escape(json.dumps(keuzes, ensure_ascii=False))
    def rij(naam, uitleg, plus):
        return f'<label class="ep-x"><input type="checkbox"><span><b>{naam}</b>{uitleg}</span><strong>+ {t["cur"]}{plus}</strong></label>'
    return (f'<!--een-prijs-->{CSS}<div class="plan ep" data-cur="{t["cur"]}"><h3>Website</h3>'
            f'<div class="price">{t["cur"]}49 <small>{t["pm"]} {"excl. btw" if taal == "nl" else "excl. VAT"}</small></div>'
            f'<ul>{"".join(f"<li>{p}</li>" for p in punten)}</ul>'
            f'<p class="ep-kop">{t["kop"]}</p>{rij(t["ai"], ai, 30)}{rij(t["tel"], tel + " " + t["mee"], 70)}'
            f'<p class="ep-tot" aria-live="polite"><span>{t["tot"]}</span><span><b class="ep-som">{t["cur"]}49</b> {t["pm"]}</span></p>'
            f'<a class="btn" {attr} data-keuzes="{data}">{t["knop"]}</a></div><!--/een-prijs-->')

PUNTEN = {"nl": ["Wij schrijven alle teksten", "Jouw foto’s en projecten erin", "Hosting en onderhoud inbegrepen", "Live in 5 werkdagen", "Maandelijks opzegbaar"],
          "en": ["We write all the copy", "Your photos and projects included", "Hosting and maintenance included", "Live in 5 working days", "Cancel any month"]}
AI = {"nl": "Beantwoordt vragen van bezoekers. Met offerte- of waardebepalingstool.", "en": "Answers your visitors' questions. Includes a quote or valuation tool."}
TEL = {"nl": "Neemt op als jij het niet kunt.", "en": "Answers when you can't."}

def lees(p): return open(p, encoding="utf8").read()
def schrijf(p, s): open(p, "w", encoding="utf8").write(s)
def een(s, oud, nieuw):
    assert s.count(oud) == 1, (s.count(oud), oud[:80]); return s.replace(oud, nieuw)
def sub1(pat, nieuw, s, flags=re.S):
    s, n = re.subn(pat, lambda m: nieuw(m) if callable(nieuw) else nieuw, s, flags=flags); assert n == 1, (n, pat); return s
def js(s, voor="</body>"):
    assert s.count(voor) == 1; return s.replace(voor, '<script src="/prijs.js?v=1" defer></script>\n' + voor)

# Home
for p, taal, anker, namen in (("index.html", "nl", "#aanvragen", ("Website", "Website + AI", "Website + AI + telefoon")),
                              ("en/index.html", "en", "#request", ("Website", "Website + AI", "Website + AI + phone"))):
    s = lees(p)
    k = kaart(taal, PUNTEN[taal], AI[taal], TEL[taal], [dict(href=anker, pakket=n) for n in namen])
    s = sub1(r'<div class="plans">.*?\n  </div>\n(?=  <p class="small">)', k + "\n", s)
    los = ('<p class="ep-los" id="pakketten">Alleen een chatbot of een tool op maat? <a href="/prijzen/">Bekijk alle prijzen</a></p>' if taal == "nl"
           else '<p class="ep-los" id="plans">Just a chatbot or a custom tool? <a href="/en/pricing/">See all prices</a></p>')
    s = sub1(r'<p class="pk-tussen".*?<p class="knoppen">.*?</p>\n(?=</section>)', los + "\n", s)
    s = een(s, "Vaste prijs.<br>Geen verrassingen." if taal == "nl" else "Fixed price.<br>No surprises.",
            "Eén website.<br>Eén vaste prijs." if taal == "nl" else "One website.<br>One fixed price.")
    schrijf(p, js(s))

# Websitemaker: eerst "wij doen het", dan "zelf doen"
p = "website-maken/index.html"; s = lees(p)
wm = [dict(href="#live", wm=n) for n in ("Website afmaken per maand", "Website afmaken + AI per maand", "Website afmaken + AI + telefoon per maand")]
s = sub1(r'<div class="plans">(?=<div class="plan"><h3>Website</h3>).*?</a></div></div>(?=<p>Excl\. btw\. Niets vooraf)', kaart("nl", PUNTEN["nl"], AI["nl"], TEL["nl"], wm), s)
s = een(s, '<h2 id="pakketten">Website en AI in één pakket</h2>', '<h2 id="pakketten">Wij maken je website</h2>')
s = een(s, " Met AI erbij helpt je site bezoekers ook 's avonds en in het weekend.</p>", "</p>")
s = sub1(r'<div class="plan"><h3>Wij doen alles</h3>.*?</a></div>', "", s)
s = een(s, "Gratis proberen, daarna live met Website Zelf of Compleet", "Liever zelf doen?")
zelf = re.search(r'  <h2 id="prijzen-website">.*?</p>\n', s, re.S).group(0)
s = een(s, zelf, "")
s = sub1(r'  <h2>Liever los\? Zet tools bij Website Zelf</h2>.*?<div class="addons">.*?</div></div>\n',
         lambda m: zelf.rstrip("\n").removesuffix("</p>") + " Een AI-assistent of offertetool erbij kost €29 per maand per stuk.</p>\n", s)
schrijf(p, js(s))

p = "en/website-builder/index.html"; s = lees(p)
enw = [dict(href="#live", pakket=n) for n in ("Website Complete", "Website + AI", "Website + AI + phone")]
s = sub1(r'<div class="plans">(?=<div class="plan"><h3>Website</h3>).*?</a></div></div>(?=<p>In US dollars)', kaart("en", PUNTEN["en"], AI["en"], TEL["en"], enw), s)
s = een(s, '<h2 id="plans-done">Website and AI in one plan</h2>', '<h2 id="plans-done">We build your website</h2>')
s = een(s, " With AI added, your site helps visitors in the evening and on weekends too.</p>", "</p>")
s = sub1(r'<div class="plan"><h3>We do it all</h3>.*?</a></div>', "", s)
s = sub1(r'<div class="plan"><h3>AI add-ons</h3>.*?</a></div>', "", s)
s = een(s, '<div class="plans"><div class="plan"><h3>Website Self-Serve', '<div class="plans" style="grid-template-columns:minmax(0,560px);justify-content:center"><div class="plan"><h3>Website Self-Serve')
s = een(s, '<h2 id="website-pricing">Pricing</h2>', '<h2 id="website-pricing">Rather do it yourself?</h2>')
zelf = re.search(r'  <h2 id="website-pricing">.*?</p>\n', s, re.S).group(0)
s = een(s, zelf, "")
s = een(s, "  <h2>Who is it for?</h2>", zelf.rstrip("\n").removesuffix("</p>") + " An AI assistant or quote tool is $29 per month each.</p>\n  <h2>Who is it for?</h2>")
schrijf(p, js(s))

# Branchepagina's: eigen voorbeelden per vak blijven staan
n = 0
for p in sorted(glob.glob("ai-voor-*/index.html")):
    s = lees(p); m = re.search(r'<div class="plans" style="margin-top:18px">.*?</a></div></div>', s, re.S)
    if not m: continue
    li = re.findall(r"<li>(.*?)</li>", m.group(0)); href = [html.unescape(h) for h in re.findall(r'href="([^"]*)"', m.group(0))]
    assert len(li) == 10 and len(href) == 3, p
    ai = re.sub(r"^AI-assistent b", "B", li[5]) + ". " + li[6] + "."
    tel = re.sub(r"^Telefoonassistent (.)", lambda x: x.group(1).upper(), li[8]) + "."
    s = s.replace(m.group(0), kaart("nl", li[:4] + ["Maandelijks opzegbaar"], ai, tel, [dict(href=h) for h in href]))
    s, k = re.subn(r"(<!--pakket-blok-->.*?<h2>)Alles voor (.*?) in één pakket(</h2>)<p>Een nieuwe website met AI die meewerkt\. ", r"\1Een nieuwe website voor \2\3<p>", s, flags=re.S)
    assert k == 1, p
    schrijf(p, js(s)); n += 1
print("branchepagina's:", n)

# Prijspagina's: per route één prijs, de volledige tabel uitklapbaar
for p, taal in (("prijzen/index.html", "nl"), ("en/pricing/index.html", "en")):
    s = lees(p); nl = taal == "nl"
    c, mnd = ("€", "per maand") if nl else ("$", "per month")
    van = "vanaf " if nl else "from "
    regels = iter([(van, 49, ["Leest je eigen site in", "Zelf live in een paar minuten"] if nl else ["Reads your own site", "Live in a few minutes"]),
                   ("", 49, ["AI-assistent erbij: + €30", "Telefoonassistent erbij: + €70"] if nl else ["Add an AI assistant: + $30", "Add a phone assistant: + $70"]),
                   (van, 99, ["Eén tool voor één taak", "Je ziet eerst een gratis demo"] if nl else ["One tool for one task", "You see a free demo first"])])
    def route(m):
        v, b, li = next(regels)
        return f'<div class="pr-een">{v and f"<small>{v}</small>"}{c}{b} <small>{mnd}</small></div><ul>' + "".join(f"<li>{x}</li>" for x in li) + "</ul>"
    s, k = re.subn(r"<ul><li><span>.*?</ul>", route, s, flags=re.S); assert k == 3, k
    s = een(s, "<p class=\"k\">Zelf starten</p><h3>Direct online, zonder gesprek</h3>" if nl else "<p class=\"k\">Do it yourself</p><h3>Online right away, no call</h3>",
            "<p class=\"k\">Chatbot</p><h3>Een AI-assistent op je eigen site</h3>" if nl else "<p class=\"k\">Chatbot</p><h3>An AI assistant on your own site</h3>")
    s = een(s, '<p class="k">Website met AI</p>' if nl else '<p class="k">Website with AI</p>', '<p class="k">Website</p>')
    s = een(s, "<h3>Wij maken je site af</h3>" if nl else "<h3>We finish your site</h3>", "<h3>Wij maken je website</h3>" if nl else "<h3>We build your website</h3>")
    s = een(s, "Bekijk de websitepakketten" if nl else "See the website plans", "Kies je website" if nl else "Choose your website")
    s = s.replace("/en/website-builder/#website-pricing", "/en/website-builder/#plans-done")
    # Website vooraan, dan chatbot, dan tool op maat
    s = sub1(r'(<div class="pr-routes">)(<div class="pr-route">.*?</a></div>)(<div class="pr-route hot">.*?</a></div>)', lambda m: m.group(1) + m.group(3) + m.group(2), s)
    s = een(s, "Kies hoe je wilt beginnen: zelf, met een website waar de AI al in zit, of met een tool op maat die wij voor je bouwen." if nl
            else "Choose how you want to start: on your own, with a website that already has AI in it, or with a custom tool we build for you.",
            "Kies wat je nodig hebt: een website, een chatbot of een tool op maat." if nl else "Choose what you need: a website, a chatbot or a custom tool.")
    s = een(s, "<h2>Kies hoe je begint</h2>" if nl else "<h2>Choose how you start</h2>", "<h2>Wat heb je nodig?</h2>" if nl else "<h2>What do you need?</h2>")
    s = een(s, "</style>", "body .doc .pr-een{font-family:'Archivo Black',sans-serif;font-size:34px;line-height:1.1;margin:2px 0 10px}.pr-een small{font:400 15px Inter,sans-serif;color:var(--mut)}.pr-alles{margin:14px 0}.pr-alles summary{cursor:pointer;font-weight:700;padding:16px 18px;background:#fff;border:1px solid var(--line2,#dfe5e1);border-radius:14px}</style>") if s.count("</style>") == 1 else s.replace("</style>", "body .doc .pr-een{font-family:'Archivo Black',sans-serif;font-size:34px;line-height:1.1;margin:2px 0 10px}.pr-een small{font:400 15px Inter,sans-serif;color:var(--mut)}.pr-alles{margin:14px 0}.pr-alles summary{cursor:pointer;font-weight:700;padding:16px 18px;background:#fff;border:1px solid var(--line2,#dfe5e1);border-radius:14px}</style>", 1)
    s = sub1(r'<div class="pr-wrap"><table class="pr-tabel"><thead>.*?</table></div>', lambda m: f'<details class="pr-alles"><summary>{"Toon de volledige prijslijst" if nl else "Show the full price list"}</summary>{m.group(0)}</details>', s)
    schrijf(p, s)

# Lopende tekst: €49 is de prijs, de rest komt erbij
VERVANG = [
 (", of €79 met AI-assistent en offertetool erbij", ""), (", or $79 with the AI assistant and quote tool", ""),
 ("Website en AI samen kan ook: Website €49, Website + AI €79 en met telefoonassistent €149 per maand.", "Een website kost €49 per maand. Een AI-assistent erbij kost €30 extra, met telefoonassistent komt daar nog €70 bij."),
 ("Website $49, Website + AI $79 and with the phone assistant $149 per month.", "a website is $49 per month, an AI assistant adds $30 and a phone assistant another $70."),
 ("Daarna betaal je de gewone pakketprijs per maand: <strong>€79 per maand</strong> voor Website + AI. Alleen de website kan ook, voor €49 per maand, of met een telefoonassistent erbij voor €149 per maand.", "Daarna kost je website <strong>€49 per maand</strong>. Wil je er een AI-assistent bij, dan komt daar €30 per maand bij. Een telefoonassistent erbij kost nog eens €70 per maand."),
 ("After that you pay the normal monthly plan price: <strong>$79 per month</strong> for Website + AI. Website only is $49 per month, or $149 per month with a phone assistant.", "After that your website is <strong>$49 per month</strong>. An AI assistant adds $30 per month, and a phone assistant another $70 per month."),
 ('<option value="Start2027 Website + AI">Website + AI, daarna €79 per maand</option><option value="Start2027 Website">Website, daarna €49 per maand</option>', '<option value="Start2027 Website">Website, daarna €49 per maand</option><option value="Start2027 Website + AI">Website + AI, daarna €79 per maand</option>'),
 ('<option value="Start2027 Website + AI">Website + AI, then $79 per month</option><option value="Start2027 Website">Website, then $49 per month</option>', '<option value="Start2027 Website">Website, then $49 per month</option><option value="Start2027 Website + AI">Website + AI, then $79 per month</option>'),
]
for p in glob.glob("**/*.html", recursive=True) + ["scripts/start2027_blok.py"]:
    s = o = lees(p)
    for a, b in VERVANG: s = s.replace(a, b)
    if s != o: schrijf(p, s); print("tekst:", p)
