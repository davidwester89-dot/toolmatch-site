#!/usr/bin/env python3
"""SEO/AEO-verdieping /klantportaal-laten-maken/ (nachtrun 14-12-2026, rotatie 3).
Query-cluster 'klantportaal laten maken/bouwen' (~60 vert./28d, pos 53-91). Idempotent via marker.
Prijzen letterlijk uit /wat-kost-een-ai-tool/. Draai vanuit repo-root."""
import json, re, html

D, DL = "2026-12-14", "14 december 2026"
M = "<!--verdieping-kp-1-->"
FN = "klantportaal-laten-maken/index.html"

VOOR_KOST = f"""{M}
<h2>Rekenvoorbeeld: wat levert een klantportaal op?</h2>
<p>Stel: je hebt 12 lopende projecten en elke klant mailt of belt gemiddeld twee keer per week over de stand van zaken, een bestand of een akkoord. Met 5 minuten per contact is dat 2 uur per week. Zien klanten de voortgang en bestanden zelf in het portaal, dan blijft daar vaak minder dan de helft van over. Dat is ruim 50 uur per jaar, en elk akkoord staat vast met datum en tijd.</p>
<h2>Klantportaal op maat of standaardsoftware?</h2>
<p>Werk je al met projectsoftware die een klantportaal heeft en past die bij je werkwijze, dan is dat vaak de goedkoopste keuze. Een portaal op maat past beter als je fases afwijken van wat standaardpakketten bieden, als je het in je eigen huisstijl en op je eigen domein wilt, of als het moet samenwerken met software die je al gebruikt. Twijfel je, vraag dan eerst de gratis demo aan en vergelijk het met wat je nu hebt.</p>
"""

KOST_OUD = re.compile(r'<h2>Wat kost een klantportaal\?</h2>\s*<p>.*?</p>', re.S)
KOST_NIEUW = """<h2>Wat kost een klantportaal laten maken?</h2>
<p>Een klantportaal met fases, bestanden en tickets valt onder het Pro-pakket: €249 per maand, of €2.490 per jaar. Wil je het koppelen aan je planning, boekhouding of CRM, of met meerdere teams en rechten werken, dan heb je het Ultra-pakket nodig: vanaf €590 per maand. Daarbovenop komt het AI-gebruik via een account op jouw naam, meestal €1 tot €30 per maand. Alle prijzen zijn excl. btw.</p>
<p>Je ziet eerst een gratis demo in je eigen huisstijl. Klopt die, dan betaal je pas een maandbedrag als hij live staat. Bekijk <a href="/wat-kost-een-ai-tool/">alle pakketten en prijzen</a>, of combineer het met een <a href="/prijscalculator-website/">prijscalculator met online akkoord</a> op je website.</p>
<h2>Van gratis demo tot live portaal in vier stappen</h2><ol class="stappen"><li><strong>Gratis demo.</strong> Je stuurt je logo en de fases van je werkwijze. Binnen 48 uur zie je het portaal in je eigen huisstijl.</li><li><strong>Vaste prijs.</strong> Klopt de demo, dan krijg je een vaste prijs. Je betaalt niets vooraf: het maandbedrag start als de tool live staat.</li><li><strong>Live.</strong> Een portaal in het Pro-pakket staat binnen 10 werkdagen live, op je eigen domein. Met koppelingen (Ultra) duurt het 3 tot 6 weken.</li><li><strong>Bijstellen.</strong> Twee correctierondes zitten in de prijs. Daarna houdt het maandbedrag het portaal bij en passen we kleine dingen aan.</li></ol>"""

FAQ = [
 ("Wat kost een klantportaal laten maken?", "Een portaal met fases, bestanden en tickets kost €249 per maand (Pro). Met koppelingen aan je planning, boekhouding of CRM heb je het Ultra-pakket nodig: vanaf €590 per maand. Alle prijzen zijn excl. btw."),
 ("Hoe snel staat een klantportaal live?", "In het Pro-pakket binnen 10 werkdagen. Met koppelingen en meerdere teams (Ultra) duurt het 3 tot 6 weken. Je ziet binnen 48 uur eerst een gratis demo."),
 ("Kan ik ook een partnerportaal of serviceportaal laten maken?", "Ja. De opzet is hetzelfde: een eigen plek met fases, bestanden en tickets. Alleen de stappen en de mensen die inloggen verschillen, bijvoorbeeld partners of klanten met een servicecontract."),
 ("Waar staan de gegevens van mijn klanten?", "In de EU. Je krijgt een verwerkersovereenkomst en elke klant ziet alleen zijn eigen project."),
]

def run():
    s = open(FN, encoding="utf8").read()
    if M in s:
        print("al gedaan"); return
    s, n = KOST_OUD.subn(lambda m: VOOR_KOST + KOST_NIEUW, s, count=1)
    assert n == 1, "kostblok niet gevonden"
    i = s.index('<div class="faq">')
    k = s.index("</div>", i)
    s = s[:k] + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ) + s[k:]
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    ld = json.loads(m.group(1))
    for node in ld["@graph"]:
        if node["@type"] == "FAQPage":
            node["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]
        if node["@type"] == "Article":
            node["dateModified"] = D
    s = s[:m.start(1)] + json.dumps(ld, ensure_ascii=False) + s[m.end(1):]
    s = re.sub(r'bijgewerkt <time datetime="[^"]*">[^<]*</time>', f'bijgewerkt <time datetime="{D}">{DL}</time>', s, count=1)
    open(FN, "w", encoding="utf8").write(s)
    print("bijgewerkt", FN)

run()
