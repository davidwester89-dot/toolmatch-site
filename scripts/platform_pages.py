#!/usr/bin/env python3
"""Installatiegidsen AI-assistent per platform (WordPress, Shopify, Wix), NL + EN.
Draai vanuit repo-root: python3 scripts/platform_pages.py
Template = bestaande NL/EN-artikelpagina (header/footer/consent blijven gelijk)."""
import json, os, re, html

BASE = "https://toolmatch.nl"
D = "2026-12-12"
ZIP = "/assistent/wordpress/ai-tool-match-assistant.zip"
SNIP = '&lt;script src="https://toolmatch.nl/assistent/w.js" data-id="JOUWCODE" async&gt;&lt;/script&gt;'
SNIP_EN = SNIP.replace("JOUWCODE", "YOURCODE")
TPL = {"nl": "ai-chatbot-laten-maken/index.html", "en": "en/ai-chatbot-for-business/index.html"}

def strip(s): return re.sub(r"<[^>]+>", "", s)

def page(lang, path, alt, crumb, title, desc, h1, author, answer, body, faq, howto):
    t = open(TPL[lang]).read()
    nl_path, en_path = (path, alt) if lang == "nl" else (alt, path)
    t = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title, quote=False)}</title>", t, flags=re.S)
    t = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(desc)}">', t)
    t = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{BASE}{path}">', t)
    t = re.sub(r'<link rel="alternate" hreflang="nl" href="[^"]*">', f'<link rel="alternate" hreflang="nl" href="{BASE}{nl_path}">', t)
    t = re.sub(r'<link rel="alternate" hreflang="en" href="[^"]*">', f'<link rel="alternate" hreflang="en" href="{BASE}{en_path}">', t)
    t = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', f'<link rel="alternate" hreflang="x-default" href="{BASE}{nl_path}">', t)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{html.escape(h1)}">', t)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{html.escape(desc)}">', t)
    t = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{BASE}{path}">', t)
    home = "/" if lang == "nl" else "/en/"
    graph = [
        {"@type": "HowTo", "name": h1, "description": strip(answer), "inLanguage": "nl-NL" if lang == "nl" else "en",
         "totalTime": "PT5M", "step": [{"@type": "HowToStep", "position": i + 1, "name": strip(n), "text": strip(x)} for i, (n, x) in enumerate(howto)]},
        {"@type": "Article", "headline": h1, "description": desc, "datePublished": D, "dateModified": D, "author": {"@type": "Person", "name": author},
         "publisher": {"@type": "Organization", "name": "ToolMatch", "url": BASE + home}, "image": BASE + "/og.jpg", "mainEntityOfPage": BASE + path, "inLanguage": "nl-NL" if lang == "nl" else "en"},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ToolMatch", "item": BASE + home},
            {"@type": "ListItem", "position": 2, "name": "AI-assistent" if lang == "nl" else "AI assistant", "item": BASE + ("/assistent/" if lang == "nl" else "/en/assistant/")},
            {"@type": "ListItem", "position": 3, "name": crumb, "item": BASE + path}]}]
    t = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>", t, count=1, flags=re.S)
    # taalknop + kopknop
    t = re.sub(r'<a class="lang" href="[^"]*"', f'<a class="lang" href="{alt}"', t, count=1)
    if lang == "nl":
        t = t.replace('<a class="btn sm" href="#aanvragen">Vraag je tool aan</a>', '<a class="btn sm" href="/assistent/">Maak je assistent</a>', 1)
    else:
        t = re.sub(r'<a class="btn sm" href="[^"]*">Free demo</a>', '<a class="btn sm" href="/en/assistant/">Build my assistant</a>', t, count=1)
    if lang == "nl":
        by = f'Door {author} · bijgewerkt <time datetime="{D}">12 december 2026</time>'
        cr = f'<nav class="crumbs" aria-label="Kruimelpad"><a href="/">ToolMatch</a> / <a href="/assistent/">AI-assistent</a> / <span>{crumb}</span></nav>'
        top = f'<div class="pcta"><a class="btn" href="/assistent/?utm_source=gids&amp;utm_medium={crumb.lower().replace(' ', '-')}">Maak gratis je assistent</a><a class="btn ghost" href="/assistent/#bestellen">Bekijk prijzen</a></div>'
        end = f"""<div class="endcta">
    <h2>Eerst zien wat hij op jouw site zegt?</h2>
    <p>Vul je webadres in en stel binnen een minuut je eerste vraag. Gratis, zonder account.</p>
    <div class="pcta"><a class="btn" href="/assistent/?utm_source=gids&amp;utm_medium={crumb.lower().replace(' ', '-')}-eind">Probeer het op mijn site</a></div>
  </div>
  <nav class="meer" aria-label="Meer onderwerpen"><h2>Meer lezen</h2><ul><li><a href="/assistent/wordpress/">AI-chatbot voor WordPress</a></li><li><a href="/assistent/shopify/">AI-chatbot voor Shopify</a></li><li><a href="/assistent/wix/">AI-chatbot voor Wix</a></li><li><a href="/ai-chatbot-laten-maken/">AI-chatbot op maat</a></li><li><a href="/klantenservice-automatiseren-met-ai/">Klantenservice automatiseren</a></li></ul></nav>"""
        fh = "Veelgestelde vragen"
    else:
        by = f'By {author} · updated <time datetime="{D}">12 December 2026</time>'
        cr = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">ToolMatch</a> / <a href="/en/assistant/">AI assistant</a> / <span>{crumb}</span></nav>'
        top = f'<div class="pcta"><a class="btn" href="/en/assistant/?utm_source=guide&amp;utm_medium={crumb.lower().replace(' ', '-')}">Build my assistant free</a><a class="btn ghost" href="/en/assistant/#order">See pricing</a></div>'
        end = f"""<div class="endcta">
    <h2>See what it says on your site first?</h2>
    <p>Enter your web address and ask your first question within a minute. Free, no account needed.</p>
    <div class="pcta"><a class="btn" href="/en/assistant/?utm_source=guide&amp;utm_medium={crumb.lower().replace(' ', '-')}-end">Try it on my site</a></div>
  </div>
  <nav class="meer" aria-label="More topics"><h2>Read more</h2><ul><li><a href="/en/assistant/wordpress/">AI chatbot for WordPress</a></li><li><a href="/en/assistant/shopify/">AI chatbot for Shopify</a></li><li><a href="/en/assistant/wix/">AI chatbot for Wix</a></li><li><a href="/en/ai-chatbot-for-business/">Custom AI chatbot</a></li><li><a href="/en/automate-customer-service-with-ai/">Automate customer service</a></li></ul></nav>"""
        fh = "Frequently asked questions"
    faqh = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq) + "</div>"
    main = f"""<main id="main" class="page">
<article class="doc">
  {cr}
  <h1>{h1}</h1>
  <p class="byline">{by}</p>
  <p class="answer">{answer}</p>
  {top}
{body}
  <h2>{fh}</h2>
  {faqh}
  {end}
</article>
</main>"""
    t = re.sub(r'<main id="main" class="page">.*?</main>', lambda m: main, t, count=1, flags=re.S)
    fn = path.strip("/") + "/index.html"
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, "w").write(t)
    print("schreef", fn, len(t))

def ol(steps): return '<ol class="stappen">' + "".join(f"<li><strong>{n}</strong> {x}</li>" for n, x in steps) + "</ol>"

# ---------------- NL ----------------
NL_WAT = """  <h2>Wat doet de assistent op je site?</h2><p>Rechtsonder verschijnt een chatvenster in je eigen kleuren. Bezoekers stellen hun vraag in gewone taal en krijgen meteen antwoord, ook 's avonds en in het weekend. De assistent gebruikt alleen wat op je eigen website staat. Prijzen, tijden en telefoonnummers noemt hij alleen als ze er letterlijk staan. Weet hij het niet, dan vraagt hij de bezoeker om naam en e-mail of telefoon, en die krijg jij direct in je mail.</p>"""
NL_PRIJS = """  <h2>Wat kost het?</h2><div class="tabel"><table><thead><tr><th>Pakket</th><th>Per maand</th><th>Per jaar</th><th>Gesprekken per maand</th></tr></thead><tbody><tr><td>Basis</td><td>€49</td><td>€490</td><td>500</td></tr><tr><td>Plus</td><td>€89</td><td>€890</td><td>1.500</td></tr><tr><td>Premium</td><td>€129</td><td>€1.290</td><td>4.000</td></tr></tbody></table></div><p>Bedragen excl. btw. Bij een jaarabonnement is de eerste maand gratis en kun je in die maand kosteloos opzeggen.</p>"""

wp_steps = [("Maak je assistent.", 'Vul je webadres in op <a href="/assistent/">de assistentpagina</a>. Binnen een minuut kun je hem op je eigen site uitproberen. Kies daarna een pakket en je krijgt je assistentcode van 10 tekens.'),
            ("Installeer de plugin.", f'Download <a href="{ZIP}">de WordPress-plugin</a>. Ga in WordPress naar Plugins &gt; Nieuwe plugin &gt; Plugin uploaden, kies het zip-bestand en klik op Nu installeren en daarna Activeren.'),
            ("Plak je code.", "Ga naar Instellingen &gt; AI-assistent, plak je assistentcode (of de hele regel uit je portaal) en klik op Opslaan."),
            ("Controleer het.", "Open je site in een privévenster. Rechtsonder staat de assistent. Stel een vraag zoals een klant dat zou doen.")]
page("nl", "/assistent/wordpress/", "/en/assistant/wordpress/", "WordPress",
     "AI-chatbot voor WordPress: in 5 minuten live | ToolMatch",
     "Zet een AI-chatbot op je WordPress-site met onze gratis plugin. Antwoordt met je eigen website, verzint geen prijzen. Vanaf €49 per maand, eerst proberen.",
     "AI-chatbot voor WordPress, in 5 minuten op je site", "Joris Veenstra",
     "Met de gratis plugin van ToolMatch zet je een AI-chatbot op je WordPress-site die vragen van bezoekers beantwoordt met de inhoud van je eigen website. Installeren, assistentcode plakken, klaar. Werkt met elk thema, WooCommerce, Elementor en Divi. De assistent kost vanaf €49 per maand en je probeert hem eerst gratis op je eigen site.",
     NL_WAT + "\n  <h2>Zo installeer je de assistent in WordPress</h2>" + ol(wp_steps) + f"""
  <h2>Liever zonder plugin?</h2><p>Dat kan ook. Plak deze ene regel in de footer van je site, bijvoorbeeld met een plugin voor kop- en voettekstcode of in je thema onder Weergave &gt; Thema-editor, vlak voor <code>&lt;/body&gt;</code>:</p><pre><code>{SNIP}</code></pre><p>Vervang JOUWCODE door je eigen assistentcode. De plugin doet precies hetzelfde, maar dan zonder code en met een paar handige opties: automatisch openen en verbergen op mobiel.</p>
  <h2>Werkt het met WooCommerce?</h2><p>Ja. Voor webshops is de assistent juist handig: vragen over levertijden, verzendkosten, retourneren en maten worden direct beantwoord met wat in je winkel en voorwaarden staat. Bezoekers die afhaken omdat ze een vraag hebben, houd je zo vast.</p>
""" + NL_PRIJS,
     [("Heb ik een OpenAI- of ChatGPT-API-sleutel nodig?", "Nee. De AI, hosting en het gebruik zitten in je pakket. Je hebt geen eigen API-sleutel nodig en betaalt geen tokenkosten."),
      ("Is de plugin gratis?", "Ja. De plugin zelf is gratis. Je betaalt alleen voor de assistent: vanaf €49 per maand, of €490 per jaar met de eerste maand gratis."),
      ("Maakt de plugin mijn site trager?", "Nee. Het script laadt asynchroon na je pagina, is ongeveer 15 KB en draait in een eigen afgeschermde laag, zodat het je thema niet raakt."),
      ("Werkt het met Elementor, Divi of een ander thema?", "Ja. De assistent werkt los van je thema en paginabouwer en verschijnt op elke pagina."),
      ("Moet ik de assistent trainen?", "Nee. Hij leest zelf de openbare pagina's van je site en leest ze opnieuw als je iets verandert. Elke week krijg je een mail met vragen die hij niet kon beantwoorden, zodat je die kunt aanvullen."),
      ("Is het AVG-proof?", "Gesprekken worden in de EU bewaard en na 12 maanden automatisch verwijderd. Bezoekers zien altijd dat ze met AI praten en bij elk pakket hoort een verwerkersovereenkomst.")],
     wp_steps)

sh_steps = [("Maak je assistent.", 'Vul het adres van je winkel in op <a href="/assistent/">de assistentpagina</a>, probeer hem uit en kies een pakket. Je krijgt je assistentcode van 10 tekens.'),
            ("Open je thema-code.", "Ga in Shopify naar Online Store &gt; Thema's. Klik bij je huidige thema op de drie puntjes en kies Code bewerken."),
            ("Plak de regel.", f"Open <code>layout/theme.liquid</code> en plak deze regel vlak boven <code>&lt;/body&gt;</code>: <code>{SNIP}</code> Vervang JOUWCODE door je code en klik op Opslaan."),
            ("Controleer het.", "Open je winkel in een privévenster en stel een vraag over verzending of retourneren.")]
page("nl", "/assistent/shopify/", "/en/assistant/shopify/", "Shopify",
     "AI-chatbot voor Shopify: levering en retour | ToolMatch",
     "AI-chatbot voor je Shopify-winkel: beantwoordt vragen over levertijd, verzending, retour en maten met je eigen winkelinfo. Vanaf €49 per maand.",
     "AI-chatbot voor Shopify, live in 5 minuten", "Eva Dijkstra",
     "Een AI-chatbot voor Shopify beantwoordt vragen van shoppers over levertijden, verzendkosten, retourneren en maten met de informatie uit je eigen winkel. Je plakt één regel code in je thema en hij staat live. De assistent van ToolMatch kost vanaf €49 per maand en je probeert hem eerst gratis op je eigen winkel.",
     NL_WAT + "\n  <h2>Zo zet je de assistent in je Shopify-winkel</h2>" + ol(sh_steps) + """
  <h2>Welke vragen beantwoordt hij in een webshop?</h2><ul><li><strong>Wanneer wordt het bezorgd?</strong> Met de levertijden uit je verzendbeleid.</li><li><strong>Wat kost verzenden?</strong> Alleen als het op je site staat, anders vraagt hij de klant om contactgegevens.</li><li><strong>Hoe stuur ik iets terug?</strong> Volgens je eigen retourvoorwaarden.</li><li><strong>Welke maat moet ik hebben?</strong> Met je maattabel en productinformatie.</li></ul>
  <h2>Wat levert het op?</h2><p>Stel: je krijgt 60 vragen per week via mail en chat en de helft gaat over levering en retour. Beantwoordt de assistent die, dan scheelt dat al snel 2 tot 3 uur per week. En een shopper met een vraag om 23:00 krijgt meteen antwoord in plaats van de winkel te verlaten.</p>
""" + NL_PRIJS,
     [("Is er een Shopify-app?", "We werken aan een app in de Shopify App Store. Tot die tijd plak je één regel in je thema. Dat kost een paar minuten en werkt in elk Shopify-thema."),
      ("Kan de assistent de status van een bestelling opzoeken?", "De kant-en-klare assistent antwoordt met wat op je site staat. Wil je orderstatus en track-and-trace erin, dan bouwen we dat op maat met een koppeling."),
      ("Werkt het in meerdere talen?", "Ja. De assistent antwoordt in de taal waarin de klant schrijft."),
      ("Verzint hij prijzen of kortingen?", "Nee. Bedragen die niet letterlijk op je site staan, noemt hij niet."),
      ("Wat als mijn thema een update krijgt?", "Controleer na een thema-wissel of de regel nog in theme.liquid staat. Bij een gewone thema-update blijft je code staan.")],
     sh_steps)

wx_steps = [("Maak je assistent.", 'Vul je webadres in op <a href="/assistent/">de assistentpagina</a>, probeer hem uit en kies een pakket. Je krijgt je assistentcode van 10 tekens.'),
            ("Open Aangepaste code.", "Ga in je Wix-dashboard naar Instellingen en klik onder Ontwikkeling en integraties op Aangepaste code. Klik rechtsboven op Aangepaste code toevoegen."),
            ("Plak de regel.", f"Plak <code>{SNIP}</code> met je eigen code in plaats van JOUWCODE. Kies Alle pagina's, plaats de code in Body - einde en klik op Toepassen."),
            ("Controleer het.", "Open je gepubliceerde site in een privévenster. Rechtsonder staat de assistent.")]
page("nl", "/assistent/wix/", "/en/assistant/wix/", "Wix",
     "AI-chatbot voor Wix: in 5 minuten op je site | ToolMatch",
     "Zet een AI-chatbot op je Wix-site via Aangepaste code. Antwoordt met je eigen website en verzint geen prijzen. Vanaf €49 per maand, eerst gratis proberen.",
     "AI-chatbot voor Wix, zo zet je hem erop", "Maarten Schouten",
     "Op een Wix-site zet je de AI-assistent van ToolMatch via Instellingen &gt; Aangepaste code: één regel plakken, Alle pagina's kiezen, klaar. Hij beantwoordt vragen van bezoekers met de inhoud van je eigen site en stuurt leads naar je mail. Kosten vanaf €49 per maand, eerst gratis proberen.",
     NL_WAT + "\n  <h2>Zo zet je de assistent op je Wix-site</h2>" + ol(wx_steps) + """
  <h2>Wat heb je nodig?</h2><p>Wix staat aangepaste code toe op een gepubliceerde site met een gekoppeld eigen domein, en daarvoor heb je een betaald Wix-pakket nodig. Heb je dat nog niet, dan kun je de assistent toch eerst gratis uitproberen op onze pagina: daar zie je hem werken met de inhoud van je eigen site.</p>
  <h2>Voor wie is het handig?</h2><ul><li><strong>Salons, praktijken en studio's</strong> met vragen over behandelingen, prijzen en boeken.</li><li><strong>Horeca en B&amp;B's</strong> met vragen over openingstijden, menu en reserveren.</li><li><strong>Dienstverleners</strong> die van vragen een offerteaanvraag willen maken.</li></ul>
""" + NL_PRIJS,
     [("Werkt het met een gratis Wix-site?", "Nee, Wix laat aangepaste code alleen toe met een betaald pakket en eigen domein. Uitproberen kan wel gratis op onze site."),
      ("Komt er een Wix-app?", "We werken aan een app in de Wix App Market. De regel code werkt nu al op elke Wix-site met eigen domein."),
      ("Werkt het in Wix Studio?", "Ja, daar staat Aangepaste code op dezelfde plek onder de site-instellingen."),
      ("Kan ik de assistent op één pagina zetten?", "Ja. Kies in plaats van Alle pagina's de pagina's waar hij moet verschijnen."),
      ("Hoe snel staat hij live?", "Direct na opslaan. Publiceer je site opnieuw als hij niet meteen verschijnt.")],
     wx_steps)

# ---------------- EN ----------------
EN_WAT = """  <h2>What does the assistant do on your site?</h2><p>A chat window in your own colors appears at the bottom right. Visitors ask their question in plain language and get an answer right away, in the evening and on weekends too. The assistant only uses what's on your own website. Prices, times and phone numbers are only mentioned when they are literally there. If it doesn't know, it asks the visitor for a name and email or phone, and you get them in your inbox straight away.</p>"""
EN_PRIJS = """  <h2>What does it cost?</h2><div class="tabel"><table><thead><tr><th>Plan</th><th>Monthly</th><th>Yearly</th><th>Conversations per month</th></tr></thead><tbody><tr><td>Basic</td><td>$49</td><td>$490</td><td>500</td></tr><tr><td>Plus</td><td>$89</td><td>$890</td><td>1,500</td></tr><tr><td>Premium</td><td>$129</td><td>$1,290</td><td>4,000</td></tr></tbody></table></div><p>Excl. sales tax/VAT. With a yearly plan the first month is free and you can cancel free of charge during that month.</p>"""

ewp = [("Create your assistant.", 'Enter your web address on <a href="/en/assistant/">the assistant page</a>. Within a minute you can try it on your own site. Then choose a plan and you get your 10-character assistant code.'),
       ("Install the plugin.", f'Download <a href="{ZIP}">the WordPress plugin</a>. In WordPress go to Plugins &gt; Add New Plugin &gt; Upload Plugin, choose the zip file, click Install Now and then Activate.'),
       ("Paste your code.", "Go to Settings &gt; AI Assistant, paste your assistant code (or the full line from your portal) and click Save."),
       ("Check it.", "Open your site in a private window. The assistant is at the bottom right. Ask a question the way a customer would.")]
page("en", "/en/assistant/wordpress/", "/assistent/wordpress/", "WordPress",
     "WordPress AI chatbot plugin, live in 5 min | ToolMatch",
     "Add an AI chatbot to your WordPress site with our free plugin. Answers with your own content and never makes up prices. From $49/month, try it free first.",
     "AI chatbot for WordPress, live in 5 minutes", "Joris Veenstra",
     "With the free ToolMatch plugin you add an AI chatbot to your WordPress site that answers visitor questions using the content of your own website. Install, paste your assistant code, done. Works with any theme, WooCommerce, Elementor and Divi. The assistant starts at $49 per month and you can try it free on your own site first.",
     EN_WAT + "\n  <h2>How to install the assistant in WordPress</h2>" + ol(ewp) + f"""
  <h2>Prefer no plugin?</h2><p>That works too. Paste this single line into your site's footer, for example with a header and footer code plugin or in your theme just before <code>&lt;/body&gt;</code>:</p><pre><code>{SNIP_EN}</code></pre><p>Replace YOURCODE with your own assistant code. The plugin does exactly the same without touching code, plus a couple of handy options: open automatically and hide on mobile.</p>
  <h2>Does it work with WooCommerce?</h2><p>Yes, and that's where it shines: questions about delivery times, shipping costs, returns and sizes are answered right away with what's in your store and policies. Shoppers who would leave because of an unanswered question stay.</p>
""" + EN_PRIJS,
     [("Do I need an OpenAI or ChatGPT API key?", "No. The AI, hosting and usage are included in your plan. You don't need your own API key and there are no token costs."),
      ("Is the plugin free?", "Yes. The plugin itself is free. You only pay for the assistant: from $49 per month, or $490 per year with the first month free."),
      ("Will it slow down my site?", "No. The script loads asynchronously after your page, is about 15 KB and runs in its own isolated layer, so it doesn't touch your theme."),
      ("Does it work with Elementor, Divi or my theme?", "Yes. The assistant works independently of your theme and page builder and shows on every page."),
      ("Do I need to train the assistant?", "No. It reads the public pages of your site itself and reads them again when you change something. A weekly email lists the questions it couldn't answer so you can fill them in."),
      ("Is it GDPR compliant?", "Conversations are stored in the EU and deleted automatically after 12 months. Visitors always see they're chatting with AI, and a data processing agreement comes with every plan.")],
     ewp)

esh = [("Create your assistant.", 'Enter your store address on <a href="/en/assistant/">the assistant page</a>, try it and choose a plan. You get your 10-character assistant code.'),
       ("Open your theme code.", "In Shopify go to Online Store &gt; Themes. Click the three dots next to your current theme and choose Edit code."),
       ("Paste the line.", f"Open <code>layout/theme.liquid</code> and paste this line just above <code>&lt;/body&gt;</code>: <code>{SNIP_EN}</code> Replace YOURCODE with your code and click Save."),
       ("Check it.", "Open your store in a private window and ask a question about shipping or returns.")]
page("en", "/en/assistant/shopify/", "/assistent/shopify/", "Shopify",
     "Shopify AI chatbot app: shipping and returns | ToolMatch",
     "AI chatbot for your Shopify store: answers questions about delivery, shipping, returns and sizes with your own store info. From $49/month.",
     "AI chatbot for Shopify, live in 5 minutes", "Eva Dijkstra",
     "An AI chatbot for Shopify answers shopper questions about delivery times, shipping costs, returns and sizes using the information in your own store. You paste one line of code into your theme and it's live. The ToolMatch assistant starts at $49 per month and you can try it free on your own store first.",
     EN_WAT + "\n  <h2>How to add the assistant to your Shopify store</h2>" + ol(esh) + """
  <h2>Which questions does it answer in a store?</h2><ul><li><strong>When will it arrive?</strong> With the delivery times from your shipping policy.</li><li><strong>How much is shipping?</strong> Only if it's on your site, otherwise it asks the shopper for contact details.</li><li><strong>How do I return something?</strong> Following your own return policy.</li><li><strong>Which size do I need?</strong> With your size chart and product information.</li></ul>
  <h2>What's it worth?</h2><p>Say you get 60 questions a week by email and chat and half are about delivery and returns. If the assistant handles those, you easily save 2 to 3 hours a week. And a shopper with a question at 11 pm gets an answer instead of leaving your store.</p>
""" + EN_PRIJS,
     [("Is there a Shopify app?", "We're working on an app for the Shopify App Store. Until then you paste one line into your theme. It takes a few minutes and works in every Shopify theme."),
      ("Can the assistant look up order status?", "The ready-made assistant answers with what's on your site. If you want order status and tracking, we build that as a custom integration."),
      ("Does it work in several languages?", "Yes. The assistant answers in the language the shopper writes in."),
      ("Will it make up prices or discounts?", "No. Amounts that aren't literally on your site are never mentioned."),
      ("What happens when my theme updates?", "After switching themes, check that the line is still in theme.liquid. A regular theme update keeps your code in place.")],
     esh)

ewx = [("Create your assistant.", 'Enter your web address on <a href="/en/assistant/">the assistant page</a>, try it and choose a plan. You get your 10-character assistant code.'),
       ("Open Custom Code.", "In your Wix dashboard go to Settings and click Custom Code under Development &amp; integrations. Click Add Custom Code at the top right."),
       ("Paste the line.", f"Paste <code>{SNIP_EN}</code> with your own code instead of YOURCODE. Choose All pages, place the code in Body - end and click Apply."),
       ("Check it.", "Open your published site in a private window. The assistant is at the bottom right.")]
page("en", "/en/assistant/wix/", "/assistent/wix/", "Wix",
     "AI chatbot for Wix: add it in 5 minutes | ToolMatch",
     "Add an AI chatbot to your Wix site with Custom Code. Answers with your own website content and never makes up prices. From $49/month, try it free first.",
     "AI chatbot for Wix: how to add it", "Maarten Schouten",
     "On a Wix site you add the ToolMatch assistant under Settings &gt; Custom Code: paste one line, choose All pages, done. It answers visitor questions with your own site content and sends leads to your inbox. From $49 per month, try it free first.",
     EN_WAT + "\n  <h2>How to add the assistant to your Wix site</h2>" + ol(ewx) + """
  <h2>What do you need?</h2><p>Wix allows custom code on a published site with a connected custom domain, which needs a paid Wix plan. Don't have that yet? You can still try the assistant free on our page and see it working with your own site's content.</p>
  <h2>Who is it for?</h2><ul><li><strong>Salons, clinics and studios</strong> with questions about treatments, prices and booking.</li><li><strong>Restaurants and B&amp;Bs</strong> with questions about opening hours, menus and reservations.</li><li><strong>Service businesses</strong> that want to turn questions into quote requests.</li></ul>
""" + EN_PRIJS,
     [("Does it work on a free Wix site?", "No, Wix only allows custom code with a paid plan and your own domain. You can still try it free on our site."),
      ("Is there a Wix app?", "We're working on an app for the Wix App Market. The line of code already works on every Wix site with a custom domain."),
      ("Does it work in Wix Studio?", "Yes, Custom Code is in the same place under your site settings."),
      ("Can I show it on one page only?", "Yes. Instead of All pages, choose the pages where it should appear."),
      ("How soon will it be live?", "Right after saving. Republish your site if it doesn't show straight away.")],
     ewx)
