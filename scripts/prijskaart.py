#!/usr/bin/env python3
"""De prijskaart "Website €49" (27-12-2026): eerst €0 voor 3 maanden, daarna het maandbedrag.
Eén bron voor alle pagina's met <!--een-prijs-->. Stijl in style.css, gedrag in prijs.js.
Draaien vanuit de repo-root zet de kaart opnieuw op elke pagina; eigen opsommingen en knoppen per pagina blijven staan."""
import glob, html, json, re

T = {"nl": dict(cur="€", pm="per maand", ex="excl. btw", eerst="Eerste 3 maanden", gratis="de eerste 3 maanden", na="Daarna", kop="Erbij als je wilt",
                knop="Kies deze website", ai="AI-assistent", tel="Telefoonassistent"),
     "en": dict(cur="$", pm="per month", ex="excl. VAT", eerst="First 3 months", gratis="for the first 3 months", na="After that", kop="Add if you like",
                knop="Choose this website", ai="AI assistant", tel="Phone assistant")}
AI = {"nl": "Beantwoordt vragen van bezoekers. Met offerte- of waardebepalingstool.", "en": "Answers your visitors' questions. Includes a quote or valuation tool."}
TEL = {"nl": "Neemt op als jij het niet kunt. Samen met de AI-assistent, 300 belminuten per maand.", "en": "Answers when you can't. Works with the AI assistant, 300 call minutes a month."}

def kaart(taal, punten, ai, tel, keuzes):
    t = T[taal]; c = t["cur"]; k0 = keuzes[0]
    attr = f'href="{html.escape(k0["href"])}"'
    if "pakket" in k0: attr += f' data-pakket="{k0["pakket"]}"'
    if "wm" in k0: attr += f' data-wm-pakket="{k0["wm"]}"'
    data = html.escape(json.dumps(keuzes, ensure_ascii=False))
    def rij(naam, uitleg, plus):
        return f'<label class="ep-x"><input type="checkbox"><span><b>{naam}</b>{uitleg}</span><strong>+ {c}{plus}</strong></label>'
    return (f'<!--een-prijs--><div class="plan ep" data-cur="{c}"><h3>Website</h3>'
            f'<p class="ep-prijs"><s>{c}49</s>{c}0<span>{t["gratis"]}</span></p><p class="ep-na">{t["na"]} {c}49 {t["pm"]} {t["ex"]}</p>'
            f'<ul>{"".join(f"<li>{p}</li>" for p in punten)}</ul>'
            f'<p class="ep-kop">{t["kop"]}</p>{rij(t["ai"], ai, 30)}{rij(t["tel"], tel, 70)}'
            f'<div class="ep-tot" aria-live="polite"><p><span>{t["eerst"]}</span><b>{c}0</b></p><p><span>{t["na"]}</span><span><b class="ep-som">{c}49</b> {t["pm"]}</span></p></div>'
            f'<a class="btn" {attr} data-keuzes="{data}">{t["knop"]}</a></div><!--/een-prijs-->')

def ververs(s, taal):
    m = re.search(r"<!--een-prijs-->.*?<!--/een-prijs-->", s, re.S); oud = m.group(0)
    punten = re.findall(r"<li>(.*?)</li>", oud, re.S)
    ai, tel = re.findall(r'<label class="ep-x">.*?</b>(.*?)</span>', oud, re.S)
    keuzes = json.loads(html.unescape(re.search(r'data-keuzes="([^"]*)"', oud).group(1)))
    return s.replace(oud, kaart(taal, punten, ai, tel, keuzes))

if __name__ == "__main__":
    for p in sorted(glob.glob("**/index.html", recursive=True)):
        s = open(p, encoding="utf8").read()
        if "<!--een-prijs-->" not in s: continue
        n = ververs(s, "en" if p.startswith("en/") else "nl")
        if n != s: open(p, "w", encoding="utf8").write(n); print("prijskaart:", p)
