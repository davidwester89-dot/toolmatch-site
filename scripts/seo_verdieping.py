#!/usr/bin/env python3
"""SEO/AEO-verdieping NL dienst- en branchepagina's (12-12-2026). Idempotent via marker.
Draai vanuit repo-root: python3 scripts/seo_verdieping.py"""
import json, re, html

D, DL = "2026-12-12", "12 december 2026"
M = "<!--verdieping-1-->"

STAPPEN = """<h2>Van gratis demo tot live in vier stappen</h2><ol class="stappen"><li><strong>Gratis demo.</strong> Je stuurt een paar voorbeelden van je eigen werk. Binnen 48 uur zie je de tool werken met jouw situatie.</li><li><strong>Vaste prijs.</strong> Klopt de demo, dan krijg je een vaste prijs. Je betaalt niets vooraf: het maandbedrag start als de tool live staat.</li><li><strong>Live.</strong> Start staat binnen 5 werkdagen live, Pro binnen 10 werkdagen. Het AI-account staat op jouw naam.</li><li><strong>Bijstellen.</strong> Twee correctierondes zitten in de prijs. Daarna houdt het maandbedrag de tool bij en passen we kleine dingen aan.</li></ol>"""

ALG = [
 ("Hoe snel staat de tool live?", "Een Start-tool staat binnen 5 werkdagen live, een Pro-tool binnen 10 werkdagen. Ultra duurt 3 tot 6 weken, omdat er meer taken en koppelingen in zitten."),
 ("Is het veilig voor de gegevens van mijn klanten?", "Ja. Je krijgt een verwerkersovereenkomst en het AI-account staat op jouw naam, zodat je zelf ziet wat er gebeurt. De tool krijgt alleen de gegevens die nodig zijn voor de taak."),
]

P = {
"ai-voor-aannemers": dict(n="een aannemer", reken="Stel: je maakt 6 offertes en 3 meerwerkbonnen per week en dat kost nu samen zo'n 5 uur. Met de tool spreek je de klus in op de bouwplaats en lees je het concept na in een paar minuten per stuk. Dat scheelt al snel 3 uur per week, ruim 130 uur per jaar. Tijd die je op de bouw of bij een nieuwe klant kunt besteden.",
  faq=[("Kan ik een offerte inspreken vanaf de bouwplaats?", "Ja. Je spreekt de klus in op je telefoon of typt een paar regels. De tool maakt er een nette offerte van met posten, voorwaarden en jouw prijzen."), ("Werkt het ook voor verbouwingen met veel losse posten?", "Ja. De tool zet losse posten zoals sloopwerk, materiaal en uren in een overzichtelijke lijst. Bedragen komen uit jouw prijslijst of uit wat je zelf noemt.")]),
"ai-voor-autobedrijven": dict(n="een autobedrijf", reken="Stel: je zet 10 occasions per week online en een goede advertentietekst kost nu 20 minuten. Met de tool vul je kenteken en opties in en lees je het concept na in 5 minuten. Dat scheelt 2,5 uur per week, ruim 120 uur per jaar. En elke advertentie is even verzorgd.",
  faq=[("Kan de tool ook werkplaatsafspraken bevestigen?", "Ja. Hij maakt een nette bevestiging of herinnering voor een APK of onderhoudsbeurt. Jij of je receptie verstuurt die."), ("Kan het teksten maken voor Marktplaats en AutoScout24?", "Ja. De tool schrijft per platform een passende tekst. Jij plaatst hem zelf, zodat je controle houdt over wat er online staat.")]),
"ai-voor-horeca": dict(n="een horecazaak", reken="Stel: je krijgt 25 vragen per week over openingstijden, groepen en parkeren, en je reageert op 10 reviews. Dat kost nu zo'n 4 uur per week, vaak tijdens de service. Met een chatbot en concepten voor reviews blijft daar ongeveer een uur van over. Dat is 150 uur per jaar meer tijd voor je gasten.",
  faq=[("Werkt de chatbot ook in het Engels voor toeristen?", "Ja. De chatbot antwoordt in de taal van de gast, ook in het Engels of Duits, met dezelfde informatie die jij hebt aangeleverd."), ("Kan de tool offertes maken voor bedrijfsfeesten?", "Ja. Uit een aanvraag maakt hij een offerte met menu, prijs per persoon en drankarrangement op basis van jouw kaart.")]),
"ai-voor-installateurs": dict(n="een installateur", reken="Stel: je maakt 8 offertes per week voor warmtepompen, cv-ketels of airco's en elke offerte kost nu 45 minuten. Met de tool lees je een concept na in ongeveer 10 minuten. Dat scheelt bijna 5 uur per week, ruim 200 uur per jaar. Dat zijn extra klussen in plaats van avonden achter de laptop.",
  faq=[("Kan de tool subsidie zoals de ISDE noemen in de offerte?", "Ja, als jij aangeeft welke regeling geldt. De tool zet het bedrag en de voorwaarden dan netjes in de offerte. Hij verzint zelf geen subsidiebedragen."), ("Kan ik de offerte inspreken na een opname bij de klant?", "Ja. Je spreekt in de bus in wat je gezien hebt. De tool maakt er een offerte van met jouw materialen en uurtarief.")]),
"ai-voor-kappers-en-salons": dict(n="een salon", reken="Stel: je beantwoordt 30 berichten per week over prijzen, beschikbaarheid en behandelingen en maakt 3 posts voor Instagram. Dat kost nu zo'n 4 uur, vaak tussen twee klanten door. Met een chatbot en kant-en-klare posts blijft daar ongeveer een uur van over. Dat is ruim 150 uur per jaar.",
  faq=[("Kan de chatbot afspraken inplannen?", "De chatbot stuurt klanten door naar je eigen boekingslink. Een directe koppeling met je boekingssysteem kan in het Pro-pakket als je systeem dat toelaat."), ("Kan de tool nazorgtips na een behandeling sturen?", "Ja. Hij maakt een persoonlijk bericht met nazorgtips per behandeling. Jij kiest of je dat zelf verstuurt of via je boekingssysteem.")]),
"ai-voor-schoonmaakbedrijven": dict(n="een schoonmaakbedrijf", reken="Stel: je maakt 6 offertes per week op basis van vierkante meters en frequentie, en elke offerte kost nu 40 minuten. Met de tool vul je de gegevens in en lees je het concept na in 10 minuten. Dat scheelt 3 uur per week, bijna 150 uur per jaar.",
  faq=[("Kan de tool werkinstructies per object maken?", "Ja. Uit jouw afspraken met de klant maakt hij een duidelijke instructie per ruimte, ook in de taal van je medewerkers."), ("Werkt het voor zowel kantoren als particulieren?", "Ja. De tool rekent met jouw tarieven per soort object en per frequentie, zodat elke offerte past bij de klant.")]),
"ai-voor-webshops": dict(n="een webshop", reken="Stel: je krijgt 60 klantvragen per week over levering en retouren, en je zet 20 nieuwe producten online. Dat kost nu zo'n 8 uur per week. Met conceptantwoorden en producttekstjes uit de tool blijft daar ongeveer 3 uur van over. Dat is 250 uur per jaar.",
  faq=[("Kan de tool de bestelstatus opzoeken?", "Ja, in het Pro-pakket koppelen we de tool aan je winkelsysteem. Dan zet hij de juiste status en track-and-trace in het conceptantwoord."), ("Schrijft de tool ook meta-titels en omschrijvingen voor Google?", "Ja. Bij elke producttekst maakt hij een titel en omschrijving voor zoekmachines, binnen de lengte die Google laat zien.")]),
"ai-chatbot-laten-maken": dict(n="je bedrijf", reken="Stel: je krijgt 40 vragen per week via je site, mail of WhatsApp en de helft is steeds dezelfde vraag over prijs, levertijd of werkwijze. Als de chatbot die vaste vragen opvangt, scheelt dat al snel 3 uur per week. En bezoekers krijgen ook 's avonds en in het weekend direct antwoord.",
  faq=[("Op welke informatie baseert de chatbot zijn antwoorden?", "Alleen op jouw eigen teksten: je website, prijslijst, voorwaarden en veelgestelde vragen. Staat het antwoord er niet in, dan verwijst hij naar jou of je team."), ("Kan ik zien welke vragen bezoekers stellen?", "Ja. Je krijgt een overzicht van de gesprekken. Zo zie je welke vragen vaak terugkomen en wat je op je site kunt verbeteren.")]),
"ai-agent-laten-maken": dict(n="je bedrijf", skip=(0,), reken="Stel: je team besteedt 6 uur per week aan terugkerend werk dat steeds dezelfde stappen volgt, zoals een aanvraag lezen, gegevens opzoeken en een antwoord klaarzetten. Een agent die die stappen voorbereidt, laat daar ongeveer 2 uur controle van over. Dat is 200 uur per jaar.",
  faq=[("Wat is een goed eerste project voor een AI-agent?", "Een taak die vaak terugkomt, vaste stappen heeft en nu veel tijd kost. Bijvoorbeeld aanvragen verwerken, facturen controleren of ontbrekende stukken opvragen."), ("Houd ik controle over wat de agent doet?", "Ja. De agent zet zijn werk klaar en jij keurt goed voordat er iets de deur uitgaat. Elke stap is terug te zien.")]),
"ai-automatisering-mkb": dict(n="je bedrijf", skip=(1,), reken="Stel: je besteedt per week 3 uur aan offertes, 3 uur aan klantmails en 2 uur aan teksten voor je site en social. Met één tool voor de taak die het meeste tijd kost, scheelt dat vaak al 2 tot 3 uur per week. Daarna kun je uitbreiden naar de volgende taak.",
  faq=[("Waar begin ik als ik nog niets met AI doe?", "Met één taak die vaak terugkomt en weinig plezier geeft, zoals offertes of klantmails. Probeer eerst de <a href=\"/gratis-ai-tool-proberen/\">gratis AI-tool</a> en vraag daarna een demo met je eigen voorbeeld aan."), ("Wat is het verschil met ChatGPT zelf gebruiken?", "Met ChatGPT begin je elke keer opnieuw. Een tool op maat kent je prijzen, je toon en je software, en geeft iedereen in je team hetzelfde resultaat.")]),
"offertes-automatiseren-met-ai": dict(n="je bedrijf", kop="Rekenvoorbeeld: wat levert een offertetool op?", reken="Stel: je maakt 8 offertes per week en elke offerte kost nu 45 minuten. Met de tool lees je een concept na in ongeveer 10 minuten. Dat scheelt bijna 5 uur per week, ruim 200 uur per jaar. En omdat je sneller reageert, wint je offerte vaker.",
  faq=[("Kan de offerte in mijn eigen huisstijl?", "Ja. De tool maakt de offerte in jouw huisstijl als pdf of zet hem klaar in je eigen offerte- of boekhoudprogramma."), ("Werkt het met Moneybird of e-Boekhouden?", "Ja. In het Pro-pakket koppelen we de tool aan je boekhoudprogramma, zodat de offerte daar direct klaarstaat.")]),
"klantenservice-automatiseren-met-ai": dict(n="je bedrijf", skip=(1,), reken="Stel: je krijgt 50 klantmails per week en elk antwoord kost nu 6 minuten. Met een concept dat al klaarstaat, ben je per mail nog ongeveer 2 minuten kwijt aan lezen en versturen. Dat scheelt ruim 3 uur per week, zo'n 170 uur per jaar.",
  faq=[("Kan de tool ook WhatsApp-berichten beantwoorden?", "Ja. In het Pro-pakket kan de tool conceptantwoorden maken voor WhatsApp Business. Jij of je team verstuurt ze."), ("Wat als een klant boos is?", "Dan maakt de tool een rustig en persoonlijk concept en markeert hij het bericht, zodat jij het zelf leest voordat er iets verstuurd wordt.")]),
}

def run():
    for slug, d in P.items():
        fn = f"{slug}/index.html"
        s = open(fn, encoding="utf8").read()
        if M in s:
            print("al gedaan", slug); continue
        faq_new = d["faq"] + [x for k, x in enumerate(ALG) if k not in d.get("skip", ())]
        kop = d.get("kop") or f'Hoeveel tijd scheelt het voor {d["n"]}?'
        blok = f'{M}\n<h2>{kop}</h2><p>{d["reken"]}</p>\n{STAPPEN}\n'
        i = s.index("<h2>Veelgestelde vragen</h2>")
        s = s[:i] + blok + s[i:]
        extra = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq_new)
        j = s.index('<div class="faq">', i)
        k = s.index("</div>", j)
        s = s[:k] + extra + s[k:]
        # schema
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        ld = json.loads(m.group(1))
        for node in ld["@graph"]:
            if node["@type"] == "FAQPage":
                node["mainEntity"] += [{"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faq_new]
            if node["@type"] == "Article":
                node["dateModified"] = D
        s = s[:m.start(1)] + json.dumps(ld, ensure_ascii=False) + s[m.end(1):]
        s = re.sub(r'bijgewerkt <time datetime="[^"]*">[^<]*</time>', f'bijgewerkt <time datetime="{D}">{DL}</time>', s, count=1)
        open(fn, "w", encoding="utf8").write(s)
        print("bijgewerkt", slug)

run()
