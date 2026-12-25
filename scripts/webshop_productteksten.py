#!/usr/bin/env python3
"""Productteksten-verdieping /ai-voor-webshops/ + /en/ai-for-online-stores/ (nachtrun 23-12-2026, rotatie 3).
Zoekdata: 'productteksten schrijven' en 'seo productteksten' >100 p/m NL (Ahrefs, Easy), GSC-cluster
'ai productteksten webshop' + 'ai voor je webshop' ~80 vert./28d op pos 82-92.
Idempotent via marker; draai na en_branches.py als die pagina's opnieuw gebouwd zijn. Vanuit repo-root."""
import html, json, re

D = "2026-12-23"
M = "<!--productteksten-1-->"
E = lambda t: html.escape(t, quote=False)

NL_VB = [
    ("Rugzak voor de fiets",
     "Rugzak 22 liter, gerecycled polyester, waterafstotend, laptopvak 15,6 inch, borstband, 780 gram, donkergroen.",
     "Elke dag op de fiets naar je werk, ook als het miezert. In deze rugzak van 22 liter past je laptop tot 15,6 inch in een eigen vak, met ruimte over voor je lunch en een trui. De borstband houdt de tas op zijn plek als je doortrapt. De stof is waterafstotend en gemaakt van gerecycled polyester. Met 780 gram draag je vooral je spullen, niet de tas.",
     "Fietsrugzak 22 liter met laptopvak, donkergroen",
     "Waterafstotende rugzak van 22 liter met laptopvak tot 15,6 inch en borstband. Gemaakt van gerecycled polyester en maar 780 gram."),
    ("Eikenhouten snijplank",
     "Snijplank eiken massief 40 x 25 x 3 cm, geolied met lijnolie, sapgeul, ophanggat, niet in de vaatwasser.",
     "Een snijplank die op het aanrecht mag blijven liggen. Hij is gemaakt van massief eiken, 3 centimeter dik en geolied met lijnolie. De sapgeul vangt het vocht van tomaten en vlees op, zodat je werkblad droog blijft. Aan het ophanggat hang je hem na het afwassen te drogen. Was hem met de hand af, want in de vaatwasser kan het hout scheuren.",
     "Eikenhouten snijplank met sapgeul, 40 x 25 cm",
     "Massief eiken snijplank van 40 x 25 x 3 cm, geolied met lijnolie. Met sapgeul en ophanggat. Afwassen met de hand."),
    ("Katoenen dekbedovertrek",
     "Dekbedovertrek 140 x 200 cm, 100% katoen, 1 kussensloop 60 x 70, zandkleur, knoopsluiting, wasbaar op 60 graden.",
     "Rustig zandkleurig beddengoed voor een eenpersoonsbed. Het dekbedovertrek is van 100% katoen en sluit met knopen, dus geen rits die blijft haken. Je krijgt er een kussensloop van 60 x 70 cm bij. Alles kan op 60 graden in de was.",
     "Dekbedovertrek katoen 140 x 200 cm, zand",
     "Zandkleurig dekbedovertrek van 100% katoen, 140 x 200 cm, met kussensloop en knoopsluiting. Wasbaar op 60 graden."),
]
EN_VB = [
    ("Cycling backpack",
     "Backpack 22 liters, recycled polyester, water-repellent, 15.6 inch laptop sleeve, chest strap, 1.7 lb, dark green.",
     "Ride to work every day, even when it drizzles. This 22-liter backpack keeps a laptop of up to 15.6 inches in its own sleeve and leaves room for lunch and a sweater. The chest strap keeps the bag in place when you pick up speed. The fabric is water-repellent and made from recycled polyester. At 1.7 lb you carry your things, not the bag.",
     "Cycling backpack 22L with laptop sleeve, dark green",
     "Water-repellent 22-liter backpack with a 15.6 inch laptop sleeve and chest strap. Made from recycled polyester, only 1.7 lb."),
    ("Oak cutting board",
     "Cutting board, solid oak, 16 x 10 x 1.2 in, finished with linseed oil, juice groove, hanging hole, not dishwasher safe.",
     "A cutting board that can stay out on the counter. It is made of solid oak, 1.2 inches thick and finished with linseed oil. The juice groove catches the liquid from tomatoes and meat, so your countertop stays dry. Hang it up to dry after washing. Wash it by hand, because the wood can crack in the dishwasher.",
     "Solid oak cutting board with juice groove, 16 x 10 in",
     "Solid oak cutting board, 16 x 10 x 1.2 in, finished with linseed oil. With juice groove and hanging hole. Hand wash only."),
    ("Cotton duvet cover",
     "Duvet cover twin 68 x 86 in, 100% cotton, 1 standard pillowcase, sand, button closure, machine washable warm.",
     "Calm, sand-colored bedding for a twin bed. The duvet cover is 100% cotton and closes with buttons, so there is no zipper to snag. A standard pillowcase is included. Everything goes in a warm machine wash.",
     "Cotton duvet cover twin, sand, with pillowcase",
     "Sand-colored duvet cover in 100% cotton, twin 68 x 86 in, with pillowcase and button closure. Machine washable."),
]

def voorbeelden(vb, k):
    uit = ""
    for naam, specs, tekst, titel, meta in vb:
        assert len(titel) <= 60 and len(meta) <= 155, (naam, len(titel), len(meta))
        uit += (f'<h3>{E(naam)}</h3><div class="tabel"><table style="min-width:0"><tbody>'
                f'<tr><th scope="row">{k[0]}</th><td>{E(specs)}</td></tr>'
                f'<tr><th scope="row">{k[1]}</th><td>{E(tekst)}</td></tr>'
                f'<tr><th scope="row">{k[2]}</th><td>{E(titel)}</td></tr>'
                f'<tr><th scope="row">{k[3]}</th><td>{E(meta)}</td></tr></tbody></table></div>\n')
    return uit

NL = f"""{M}
<h2 id="productteksten">Productteksten schrijven: zo bouw je ze op</h2>
<p>Een goede producttekst vertelt in de eerste zin voor wie het product is, vertaalt kenmerken naar wat de klant eraan heeft en noemt de feiten die een retour voorkomen. Deze volgorde werkt voor bijna elk product:</p>
<ol class="stappen"><li><strong>Voor wie of wanneer.</strong> Begin met de situatie van de klant, niet met de merknaam.</li><li><strong>Kenmerk plus voordeel.</strong> Niet alleen “borstband”, maar “de borstband houdt de tas op zijn plek als je doortrapt”.</li><li><strong>Maten en materiaal.</strong> Schrijf ze voluit. Een verkeerde maat is een retour.</li><li><strong>Eerlijke beperking.</strong> Niet in de vaatwasser, valt klein, batterijen niet inbegrepen. Dat scheelt vragen achteraf.</li><li><strong>Titel en omschrijving voor Google.</strong> Productsoort, belangrijkste kenmerk en maat of kleur, in ongeveer 60 en 155 tekens.</li></ol>
<h2>Drie voorbeelden: van specificaties naar producttekst</h2>
<p>In je productlijst staat vaak alleen een regel met kenmerken. Zo ziet dezelfde regel eruit als complete producttekst. De producten zijn voorbeelden.</p>
{voorbeelden(NL_VB, ("Specificaties", "Producttekst", "Titel voor Google", "Omschrijving voor Google"))}<p>Probeer het met een product uit je eigen winkel. In de gratis demo plak je de kenmerken en krijg je binnen tien seconden een eerste concept, zonder account.</p>
<div class="pcta"><a class="btn" href="/gratis-ai-tool-proberen/?vb=product">Schrijf gratis een producttekst</a><a class="btn ghost" href="#aanvragen" data-branche="Webshop">Vraag een demo in jouw stijl aan</a></div>
<h2>SEO-productteksten: waar let Google op?</h2>
<ul><li><strong>Eigen tekst.</strong> Gebruiken tien winkels dezelfde tekst van de fabrikant, dan toont Google meestal maar een paar daarvan. Met een eigen tekst heb je een reden om ertussen te staan.</li><li><strong>De woorden van je klant.</strong> Zoekt iedereen op “fietsrugzak”, noem hem dan niet alleen “commuter bag”.</li><li><strong>Varianten bij elkaar.</strong> Vijf kleuren van hetzelfde product hebben geen vijf bijna gelijke pagina’s nodig. Eén goede pagina met een kleurkeuze is sterker.</li><li><strong>Categorieteksten.</strong> Mensen zoeken vaker op een soort product dan op één artikel. Een korte uitleg boven je categorie levert vaak meer op dan de honderdste producttekst.</li></ul>
<h2>Zelf schrijven, ChatGPT of een eigen tool?</h2>
<div class="tabel"><table style="min-width:0"><thead><tr><th>Manier</th><th>Past bij</th><th>Let op</th></tr></thead><tbody><tr><td>Zelf schrijven</td><td>Een klein assortiment of je topproducten</td><td>Reken op ongeveer een kwartier per product</td></tr><tr><td>ChatGPT of een andere chatbot</td><td>Af en toe een paar teksten</td><td>Je plakt elke keer opnieuw je stijl en kenmerken, en controleert of er niets is verzonnen</td></tr><tr><td>Eigen AI-tool, €99 per maand</td><td>Elke maand tientallen nieuwe producten</td><td>Je stijl en vaste regels zitten erin, jij keurt elk concept goed</td></tr></tbody></table></div>
<p>Een rekenvoorbeeld: 50 nieuwe producten per maand van een kwartier per stuk is 12,5 uur schrijven. Lees je alleen nog concepten na, zo’n 4 minuten per product, dan is het ruim 3 uur. Zet je maar vijf producten per maand online, dan is een eigen tool niet nodig en kom je met de gratis demo een heel eind.</p>
<!--/productteksten-->
"""

EN = f"""{M}
<h2 id="product-descriptions">How to write a product description that sells</h2>
<p>A good product description says in the first sentence who the product is for, turns features into what the customer gets out of them, and states the facts that prevent a return. This order works for almost any product:</p>
<ol class="stappen"><li><strong>Who it is for, or when.</strong> Start with the customer's situation, not the brand name.</li><li><strong>Feature plus benefit.</strong> Not just “chest strap”, but “the chest strap keeps the bag in place when you pick up speed”.</li><li><strong>Sizes and materials.</strong> Write them out in full. A wrong size is a return.</li><li><strong>Honest limits.</strong> Not dishwasher safe, runs small, batteries not included. That saves questions later.</li><li><strong>Title and description for Google.</strong> Product type, main feature and size or color, in about 60 and 155 characters.</li></ol>
<h2>Product description examples: from specs to finished text</h2>
<p>A product list often holds nothing more than a line of specs. Here is that same line as a complete product description. The products are examples.</p>
{voorbeelden(EN_VB, ("Specs", "Product description", "Title for Google", "Description for Google"))}<p>Try it with a product from your own store. Paste the specs into the free demo and you get a first draft within ten seconds, no account needed.</p>
<div class="pcta"><a class="btn" href="/en/try-ai-free/?vb=product">Write a product description for free</a><a class="btn ghost" href="/en/#request">Request a demo in your style</a></div>
<h2>Product descriptions and SEO: what matters to Google?</h2>
<ul><li><strong>Your own text.</strong> If ten stores use the same text from the manufacturer, Google usually shows only a few of them. Your own text gives you a reason to be there.</li><li><strong>Your customer's words.</strong> If everyone searches for “cycling backpack”, don't only call it a “commuter bag”.</li><li><strong>Variants together.</strong> Five colors of one product don't need five nearly identical pages. One good page with a color choice is stronger.</li><li><strong>Category copy.</strong> People search for a type of product more often than for one item. A short guide above your category often brings in more than your hundredth product description.</li></ul>
<h2>Write them yourself, use ChatGPT or get your own tool?</h2>
<div class="tabel"><table style="min-width:0"><thead><tr><th>Option</th><th>Good for</th><th>Keep in mind</th></tr></thead><tbody><tr><td>Writing them yourself</td><td>A small range or your top products</td><td>Allow about 15 minutes per product</td></tr><tr><td>ChatGPT or another chatbot</td><td>A few descriptions now and then</td><td>You paste your style and specs every time, and check that nothing was made up</td></tr><tr><td>Your own AI tool, $99 per month</td><td>Dozens of new products every month</td><td>Your style and fixed rules are built in, you approve every draft</td></tr></tbody></table></div>
<p>An example: 50 new products a month at 15 minutes each is 12.5 hours of writing. If you only review drafts, about 4 minutes per product, it is just over 3 hours. If you add only five products a month, you don't need your own tool and the free demo will take you a long way.</p>
<!--/productteksten-->
"""

NL_FAQ = [
    ("Hoe lang moet een producttekst zijn?", "Zo lang als nodig is om te kiezen. Voor een eenvoudig product zijn 50 tot 100 woorden vaak genoeg, voor een product met veel keuzes of techniek eerder 150 tot 300. Google heeft geen minimum."),
    ("Kan ik ook gratis productteksten maken met AI?", "Ja. In onze gratis demo plak je de kenmerken van een product en krijg je een concept, zonder account. Ook met ChatGPT kan het. Een eigen tool is pas handig als je elke maand veel producten toevoegt en overal dezelfde stijl wilt."),
    ("Mag je AI-teksten gebruiken in je webshop?", "Ja. Google kijkt of een tekst nuttig is, niet of er AI bij is gebruikt. Controleer wel altijd maten, materialen en beloften, want jij bent verantwoordelijk voor wat er staat."),
]
EN_FAQ = [
    ("How long should a product description be?", "As long as a customer needs to decide. For a simple product, 50 to 100 words is often enough. For a product with many options or technical details, think 150 to 300. Google has no minimum."),
    ("Is there a free AI product description generator?", "Yes. In our free demo you paste the specs of a product and get a draft, no account needed. ChatGPT can do it too. Your own tool makes sense once you add many products every month and want one consistent style."),
    ("Can I use AI-written product descriptions in my store?", "Yes. Google looks at whether a text is useful, not whether AI helped write it. Always check sizes, materials and claims, because you are responsible for what it says."),
]

def ld_bij(s, faq, extra):
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    d = json.loads(m.group(1))
    for x in d["@graph"]:
        if x["@type"] == "FAQPage":
            x["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]
        if x["@type"] == "Article":
            x["dateModified"] = D
            x.update(extra)
    return s[:m.start(1)] + json.dumps(d, ensure_ascii=False) + s[m.end(1):]

def eens(s, oud, nieuw):
    assert s.count(oud) >= 1, oud[:70]
    return s.replace(oud, nieuw)

def pagina(fn, anker, blok, faq, vervang, extra, datum):
    s = open(fn, encoding="utf8").read()
    if M in s:
        print("al gedaan", fn); return
    for o, n in vervang:
        s = eens(s, o, n)
    i = s.index(anker)
    s = s[:i] + blok + s[i:]
    i = s.index("</div>", s.index('<div class="faq">'))
    s = s[:i] + "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq) + s[i:]
    s, n = re.subn(r'<time datetime="[^"]*">[^<]*</time>', f'<time datetime="{D}">{datum}</time>', s, count=1)
    assert n == 1
    open(fn, "w", encoding="utf8").write(ld_bij(s, faq, extra))
    print("schreef", fn)

if __name__ == "__main__":
    H1 = "AI voor webshops: productteksten schrijven en klantvragen beantwoorden"
    DS = "AI voor je webshop: productteksten schrijven met voorbeelden, plus antwoorden op klantvragen en retourmails. Probeer gratis, eigen tool vanaf €99 per maand."
    pagina("ai-voor-webshops/index.html", "<!--assistent-blok-1-->", NL, NL_FAQ, [
        ("<title>AI voor webshops: teksten en klantvragen | ToolMatch</title>", "<title>AI voor webshops: productteksten schrijven | ToolMatch</title>"),
        ("AI voor webshops: productteksten en klantvragen in jouw toon", H1),
        ("AI-tool voor webshops: productteksten in jouw stijl, antwoorden op klantvragen en retourmails. Vaste prijs vanaf €99 per maand, eerst een gratis demo.", DS),
        ("Dat is beter voor Google, want dubbele teksten scoren slecht.", "Dat is beter voor Google, want bij gelijke teksten kiest Google meestal één versie om te tonen."),
        ('AI-chatbot laten maken</a> of de <a href="/assistent/">AI-assistent voor je website</a>.</p>', 'AI-chatbot laten maken</a> of over de <a href="/assistent/">AI-assistent voor je website</a>.</p>'),
        ("conceptantwoorden en producttekstjes uit de tool", "conceptantwoorden en productteksten uit de tool"),
    ], {"headline": H1, "description": DS}, "23 december 2026")
    pagina("en/ai-for-online-stores/index.html", "<!--assistent-blok-1-->", EN, EN_FAQ, [], {}, "23 December 2026")

    # Exacte ankers vanaf verwante pagina's
    for fn, o, n in [
        ("ai-automatisering-mkb/index.html", "<strong>Teksten schrijven.</strong> Productteksten, woningteksten", '<strong>Teksten schrijven.</strong> <a href="/ai-voor-webshops/#productteksten">Productteksten schrijven</a>, woningteksten'),
        ("assistent/shopify/index.html", "<p>We werken aan een app in de Shopify App Store.", '<p>Zoek je ook hulp bij je productpagina’s? Bekijk de voorbeelden bij <a href="/ai-voor-webshops/#productteksten">productteksten schrijven met AI</a>.</p><p>We werken aan een app in de Shopify App Store.'),
        ("en/ai-automation-for-small-business/index.html", "<strong>Writing help.</strong> Product descriptions and", '<strong>Writing help.</strong> <a href="/en/ai-for-online-stores/#product-descriptions">Product descriptions</a> and'),
        ("en/assistant/shopify/index.html", "<p>We're working on an app for the Shopify App Store.", '<p>Need help with your product pages too? See the <a href="/en/ai-for-online-stores/#product-descriptions">product description examples</a>.</p><p>We\'re working on an app for the Shopify App Store.'),
    ]:
        s = open(fn, encoding="utf8").read()
        if n in s: continue
        assert s.count(o) == 1, (fn, s.count(o))
        open(fn, "w", encoding="utf8").write(s.replace(o, n))

    s = open("sitemap.xml", encoding="utf8").read()
    for u in ("/ai-voor-webshops/", "/en/ai-for-online-stores/"):
        s, n = re.subn(r"(<loc>https://toolmatch\.nl" + re.escape(u) + r"</loc><lastmod>)[^<]*", r"\g<1>" + D, s)
        assert n == 1, u
    open("sitemap.xml", "w", encoding="utf8").write(s)
    s = open("llms.txt", encoding="utf8").read()
    s = s.replace("(https://toolmatch.nl/ai-voor-webshops/)\n", "(https://toolmatch.nl/ai-voor-webshops/): productteksten schrijven met drie voorbeelden, SEO-tips en klantvragen beantwoorden\n")
    s = s.replace("(https://toolmatch.nl/en/ai-for-online-stores/)\n", "(https://toolmatch.nl/en/ai-for-online-stores/): how to write product descriptions, three examples from specs to text, SEO tips\n")
    open("llms.txt", "w", encoding="utf8").write(s)
