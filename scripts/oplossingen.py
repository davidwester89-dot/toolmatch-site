#!/usr/bin/env python3
"""Overzichtspagina's /oplossingen/ en /en/solutions/ plus de voettekst in drie kolommen (27-12-2026).
Nieuwe pagina gemaakt? Zet hem hieronder in BLOKKEN en draai dit script vanuit de repo-root:
het schrijft beide overzichten, zet de voettekst op elke pagina gelijk, legt de vormgeving eromheen (schil.py) en stopt als een pagina uit de sitemap ontbreekt."""
import glob, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import schil

# (kop, anker, [(NL-url, NL-titel, NL-regel, EN-url, EN-titel, EN-regel)])  None = bestaat niet in die taal
BLOKKEN = [
 (("Websites", "websites"), ("Websites", "websites"), [
  ("/website-laten-maken/", "Website laten maken", "Wij maken hem af voor €49 per maand", "/en/website-for-small-business/", "Small business website design", "Done for you at $49 a month"),
  ("/webshop-laten-maken/", "Webshop laten maken", "Verkopen met iDEAL, de prijs weet je vooraf", "/en/ecommerce-website-design/", "Ecommerce website design", "Sell online, with the price agreed up front"),
  ("/website-abonnement/", "Website abonnement", "Je website huren of kopen: de kosten vergeleken", "/en/pay-monthly-website/", "Pay monthly website", "Renting and buying a website compared"),
  ("/website-maken/", "Website maken met gratis voorbeeld", "Zie in 2 minuten een voorbeeld van jouw site", "/en/website-builder/", "Website builder with a free example", "Done for you or do it yourself"),
  ("/website-vernieuwen/", "Website vernieuwen", "Van verouderd naar snel en mobiel", "/en/website-redesign/", "Website redesign", "From outdated to fast and mobile"),
  ("/website-laten-maken-zzp/", "Website laten maken voor zzp", "Voor wie voor zichzelf werkt", "/en/contractor-website-design/", "Contractor website design", "For trades and home services"),
  ("/website-onderhoud/", "Website onderhoud", "Updates en back-ups, tekst en foto’s pas je zelf aan", "/en/website-maintenance/", "Website maintenance", "Updates and backups, you edit text and photos"),
  ("/wordpress-onderhoud/", "WordPress onderhoud", "Servicecontract voor een site die een ander bouwde", "/en/wordpress-maintenance-services/", "WordPress maintenance", "A plan for a site someone else built"),
  ("/website-voorbeelden/", "Website voorbeelden", "Probeer 18 sites zelf uit", "/en/website-examples/", "Website examples", "Try 18 sites yourself"),
  ("/start-2027/", "Startaanbod 2027", "3 maanden gratis bij een jaar", "/en/start-2027/", "Start 2027 offer", "3 months free when you pay for a year")]),
 (("Door ons gemaakt", "werk"), ("Our work", "work"), [
  ("/werk/van-langen-art/", "Van Langen Art", "Galerie met schilderijen te koop", "/en/work/van-langen-art/", "Van Langen Art", "Gallery with paintings for sale"),
  ("/werk/simracingmatch/", "SimracingMatch", "Ons eerste internationale project", "/en/work/simracingmatch/", "SimracingMatch", "Our first international project")]),
 (("Klantvragen en chat", "chat"), ("Customer questions and chat", "chat"), [
  ("/assistent/", "AI-assistent voor je website", "Beantwoordt vragen dag en nacht", "/en/assistant/", "AI assistant for your website", "Answers questions day and night"),
  ("/ai-chatbot-laten-maken/", "Chatbot laten maken", "Kent jouw prijzen en werkwijze", "/en/ai-chatbot-for-business/", "AI chatbot for small business", "Knows your prices and how you work"),
  ("/klantenservice-automatiseren-met-ai/", "Klantenservice automatiseren", "Een antwoord klaar binnen een minuut", "/en/automate-customer-service-with-ai/", "AI customer service", "A reply ready within a minute"),
  ("/assistent/wordpress/", "Chatbot voor WordPress", "In 5 minuten op je site", "/en/assistant/wordpress/", "Chatbot for WordPress", "On your site in 5 minutes"),
  ("/assistent/shopify/", "Chatbot voor Shopify", "Voor levering en retouren", "/en/assistant/shopify/", "Chatbot for Shopify", "For shipping and returns"),
  ("/assistent/wix/", "Chatbot voor Wix", "Zo zet je hem erop", "/en/assistant/wix/", "Chatbot for Wix", "How to add it"),
  ("/assistent/chatbase-alternatief/", "Alternatief voor Chatbase", "In het Nederlands, in euro’s", "/en/assistant/chatbase-alternative/", "Chatbase alternative", "Zero setup, from $49 a month"),
  ("/assistent/tidio-alternatief/", "Alternatief voor Tidio", "In het Nederlands, in euro’s", "/en/assistant/tidio-alternative/", "Tidio alternative", "500 conversations from $49 a month"),
  ("/muse-whatsapp/", "Muse in WhatsApp", "De risico’s en hoe je het uitzet", "/en/muse-whatsapp/", "Muse on WhatsApp", "The risks and how to turn it off")]),
 (("Telefoon", "telefoon"), ("Phone", "phone"), [
  ("/telefoonassistent/", "Telefoonassistent", "Neemt op als jij het niet kunt", "/en/phone-assistant/", "AI phone assistant", "Answers when you can't"),
  ("/telefoonservice-voor-bedrijven/", "Telefoonservice voor bedrijven", "Altijd opgenomen, voor een vaste prijs", "/en/answering-service-for-small-business/", "Answering service", "Every call answered, day and night"),
  ("/antwoordservice/", "Antwoordservice", "Dag en nacht bereikbaar", "/en/virtual-receptionist/", "Virtual receptionist", "Available around the clock"),
  ("/telefoon-doorschakelen/", "Telefoon doorschakelen", "De codes voor iPhone en Android", "/en/call-forwarding/", "Call forwarding", "The codes for iPhone and Android"),
  ("/voicemail-inspreken/", "Voicemail inspreken", "10 zakelijke voorbeeldteksten", "/en/professional-voicemail-greeting/", "Voicemail greetings", "10 business scripts to copy")]),
 (("Offertes en kantoorwerk", "kantoorwerk"), ("Quotes and admin", "admin"), [
  ("/ai-automatisering-mkb/", "AI-automatisering voor het mkb", "Voorbeelden, kosten en waar je begint", "/en/ai-automation-for-small-business/", "AI automation for small business", "Examples, costs and where to start"),
  ("/offertes-automatiseren-met-ai/", "Offertes automatiseren", "Van notities naar offerte in minuten", "/en/automate-quotes-with-ai/", "Automate quotes", "From notes to quote in minutes"),
  ("/ai-agent-laten-maken/", "AI-agent laten maken", "Voert vaste taken stap voor stap uit", "/en/ai-agent-for-business/", "AI agent for business", "Handles routine tasks step by step"),
  ("/prijscalculator-website/", "Prijscalculator op je website", "Klanten rekenen zelf hun prijs uit", "/en/price-calculator-for-your-website/", "Price calculator for your website", "Customers work out their own price"),
  ("/dashboard-laten-maken/", "Dashboard laten maken", "Je cijfers op één scherm", "/en/small-business-dashboard/", "Small business dashboard", "Your numbers on one screen"),
  ("/klantportaal-laten-maken/", "Klantportaal laten maken", "Voortgang, bestanden en akkoord op één plek", "/en/client-portal/", "Client portal", "Progress, files and approvals in one place"),
  ("/ai-scan/", "AI-scan voor je bedrijf", "Welke drie taken kunnen slimmer?", "/en/ai-readiness-assessment/", "AI readiness assessment", "Which three tasks could run smarter?")]),
 (("Per branche", "branches"), ("By industry", "industries"), [
  ("/ai-voor-installateurs/", "AI voor installateurs", "Offerte in 2 minuten", "/en/ai-for-hvac-and-plumbing/", "AI for HVAC and plumbing", "Quotes from your site notes"),
  ("/ai-voor-aannemers/", "AI voor aannemers", "Offertes en meerwerkbonnen", "/en/ai-for-contractors/", "AI for contractors", "Quotes and change orders"),
  ("/ai-voor-makelaars/", "AI voor makelaars", "Woningteksten en kijkersmails", "/en/ai-for-real-estate-agents/", "AI for real estate agents", "Listings and viewings"),
  ("/ai-voor-webshops/", "AI voor webshops", "Productteksten en klantvragen", "/en/ai-for-online-stores/", "AI for online stores", "Product descriptions and support"),
  ("/ai-voor-horeca/", "AI voor horeca", "Reserveringen en reviews", "/en/ai-for-restaurants/", "AI for restaurants", "Bookings and reviews"),
  ("/ai-voor-kappers-en-salons/", "AI voor kappers en salons", "Berichten en afspraken", "/en/ai-for-hair-salons/", "AI for hair salons", "Messages and appointments"),
  ("/ai-voor-administratiekantoren/", "AI voor administratiekantoren", "Bonnen en klantmail", "/en/ai-for-accounting-firms/", "AI for accounting firms", "Receipts and client email"),
  ("/ai-voor-autobedrijven/", "AI voor autobedrijven", "Occasionteksten en vragen", "/en/ai-for-auto-repair-shops/", "AI for auto repair shops", "Quotes and listings"),
  ("/ai-voor-schoonmaakbedrijven/", "AI voor schoonmaakbedrijven", "Offertes en werkinstructies", "/en/ai-for-cleaning-companies/", "AI for cleaning companies", "Quotes and work instructions"),
  ("/ai-voor-hoveniers/", "AI voor hoveniers", "Telefoon en aanvragen", "/en/ai-for-landscapers/", "AI for landscapers", "Calls and job requests"),
  ("/ai-voor-transportbedrijven/", "AI voor transportbedrijven", "Ritoffertes en planning", "/en/ai-for-transport-companies/", "AI for transport companies", "Quotes and scheduling"),
  ("/ai-voor-bakkers/", "AI voor bakkers", "Bestellingen en telefoon", "/en/ai-for-bakeries/", "AI for bakeries", "Orders and calls"),
  ("/ai-voor-fysiotherapeuten/", "AI voor fysiotherapeuten", "Afspraken en vragen", "/en/ai-for-physiotherapists/", "AI for physiotherapists", "Appointments and questions"),
  ("/ai-voor-advocaten/", "AI voor advocaten", "Wat mag en wat werkt", "/en/ai-for-law-firms/", "AI for law firms", "Intake and the rules"),
  ("/ai-voor-notarissen/", "AI voor notarissen", "Wat kan veilig in het notariaat", "/en/ai-for-notaries/", "AI for notaries", "Calls and client questions")]),
 (("Klanten vinden", "klanten"), ("Getting customers", "marketing"), [
  ("/merkstrategie/", "Merkstrategie", "Waarom klanten jou kiezen, voor €490", "/en/brand-strategy-services/", "Brand strategy", "Why customers pick you, for $490"),
  ("/social-media-uitbesteden/", "Social media uitbesteden", "8 berichten per maand voor €79", "/en/social-media-packages/", "Social media packages", "8 posts a month for $79"),
  ("/leadgeneratie/", "Leadgeneratie", "Elke maand 50 leads die passen", "/en/lead-generation-for-small-business/", "Lead generation", "50 matching leads a month"),
  ("/meer-klanten-aantrekken/", "Meer klanten aantrekken", "7 stappen en waar je nu klanten mist", "/en/how-to-get-more-customers/", "How to get more customers", "7 steps and where you lose them now"),
  ("/google-bedrijfsprofiel/", "Google Bedrijfsprofiel", "Aanmaken en verbeteren in 7 stappen", "/en/google-business-profile-setup/", "Google Business Profile", "Set it up step by step"),
  ("/vindbaar-in-chatgpt/", "Vindbaar in ChatGPT", "Wat AI-zoekmachines van je site willen", "/en/ai-search-optimization/", "AI search optimization", "How to show up in ChatGPT"),
  ("/social-media-posts-maken/", "Social media posts maken", "Drie posts in jouw kleuren uit één zin", "/en/social-media-posts-with-ai/", "Social media post generator", "Three posts in your colors from one line")]),
 (("Gratis hulpmiddelen", "gratis"), ("Free tools", "free"), [
  ("/website-check/", "Website check", "Zie wat er beter kan aan je site", "/en/website-grader/", "Website grader", "See what to fix first"),
  ("/demo/", "Voorbeeld van je nieuwe site", "Op basis van je eigen website", "/en/demo/", "See your new website", "Based on your current website"),
  ("/gratis-ai-tool-proberen/", "Gratis AI-tool proberen", "Maak een offerte of klantmail", "/en/try-ai-free/", "Try a free AI tool", "Create a quote or customer email"),
  ("/offerte-voorbeeld/", "Offerte voorbeeld", "Opbouw en voorbeelden per vak", "/en/quote-template/", "Quote template", "Structure and examples per trade"),
  ("/offerte-maken-bouw/", "Offerte maken in de bouw", "Voorbeeld, opbouw en tips", "/en/construction-estimate-template/", "Construction estimate template", "Structure and example"),
  ("/contentkalender/", "Contentkalender 2027", "Gratis in Excel", "/en/content-calendar-template/", "Content calendar 2027", "Free in Excel"),
  ("/voorbeeldbibliotheek/", "Voorbeeldbibliotheek", "Echte offertes en mails uit de tool", None, None, None)]),
 (("Prijzen en ToolMatch", "over"), ("Pricing and ToolMatch", "about"), [
  ("/prijzen/", "Alle prijzen", "Elk pakket op één pagina", "/en/pricing/", "All prices", "Every plan on one page"),
  ("/wat-kost-een-ai-tool/", "Wat kost een tool op maat?", "Vanaf €99 per maand", "/en/ai-tool-pricing/", "What does a custom tool cost?", "From $99 a month"),
  ("/na-de-demo/", "Na de demo", "Wat jij aanlevert en de planning", "/en/after-the-demo/", "After the demo", "What you provide and when"),
  ("/over-ons/", "Over ToolMatch", "Maak kennis met Dave", "/en/about/", "About ToolMatch", "Meet Dave"),
  ("/contact/", "Contact", "Antwoord binnen 1 werkdag", "/en/contact/", "Contact", "Reply within 1 working day")]),
]

VOET = {
 "nl": [("Diensten", [("/website-laten-maken/", "Website laten maken"), ("/website-vernieuwen/", "Website vernieuwen"), ("/website-onderhoud/", "Website onderhoud"), ("/assistent/", "AI-assistent"), ("/telefoonassistent/", "Telefoonassistent"), ("/offertes-automatiseren-met-ai/", "Offertes automatiseren")], ("/oplossingen/", "Alle oplossingen")),
        ("Populaire branches", [("/ai-voor-installateurs/", "Installateurs"), ("/ai-voor-aannemers/", "Aannemers"), ("/ai-voor-makelaars/", "Makelaars"), ("/ai-voor-webshops/", "Webshops"), ("/ai-voor-horeca/", "Horeca"), ("/ai-voor-kappers-en-salons/", "Kappers en salons")], ("/oplossingen/#branches", "Alle branches")),
        ("Over ToolMatch", [("/over-ons/", "Over ons"), ("/prijzen/", "Prijzen"), ("/contact/", "Contact"), ("/algemene-voorwaarden/", "Voorwaarden"), ("/privacy.html", "Privacy"), ("#cookies", "Cookie-instellingen")], ("mailto:info@toolmatch.nl", "info@toolmatch.nl"))],
 "en": [("Services", [("/en/website-for-small-business/", "Small business websites"), ("/en/website-redesign/", "Website redesign"), ("/en/website-maintenance/", "Website maintenance"), ("/en/assistant/", "AI assistant"), ("/en/phone-assistant/", "Phone assistant"), ("/en/automate-quotes-with-ai/", "Automate quotes")], ("/en/solutions/", "All solutions")),
        ("Popular industries", [("/en/ai-for-hvac-and-plumbing/", "HVAC and plumbing"), ("/en/ai-for-contractors/", "Contractors"), ("/en/ai-for-real-estate-agents/", "Real estate agents"), ("/en/ai-for-online-stores/", "Online stores"), ("/en/ai-for-restaurants/", "Restaurants"), ("/en/ai-for-hair-salons/", "Hair salons")], ("/en/solutions/#industries", "All industries")),
        ("About ToolMatch", [("/en/about/", "About us"), ("/en/pricing/", "Pricing"), ("/en/contact/", "Contact"), ("/en/terms/", "Terms"), ("/privacy.html", "Privacy"), ("#cookies", "Cookie settings"), ("/", "Nederlands")], ("mailto:info@toolmatch.nl", "info@toolmatch.nl"))],
}

def voettekst(taal):
    uit = '<div class="fk">'
    for kop, links, alle in VOET[taal]:
        uit += f'\n    <nav aria-label="{kop}"><b>{kop}</b>'
        for h, x in links:
            extra = ' data-consent-open' if h == "#cookies" else ' hreflang="nl" lang="nl"' if h == "/" else ""
            uit += f'<a href="{h}"{extra}>{x}</a>'
        uit += f'<a class="alle" href="{alle[0]}">{alle[1]}</a></nav>'
    return uit + '\n  </div>'

PAG = {
 "nl": dict(pad="oplossingen/index.html", url="/oplossingen/", titel="Oplossingen voor je bedrijf: website tot telefoon | ToolMatch", h1="Alle oplossingen voor je bedrijf",
   desc="Alles van ToolMatch op één pagina: je website, klantvragen, telefoon, offertes, 15 branches en gratis hulpmiddelen. Eerst zien, dan pas betalen.",
   intro="De meeste ondernemers beginnen met hun website: €49 per maand, maandelijks opzegbaar. Loop je vast in offertes, telefoontjes of klantvragen, dan nemen we dat werk uit handen.",
   k1=("/#aanvragen", "Vraag je website aan"), k2=("/#voorbeeld", "Bekijk gratis een voorbeeld"), snel="Ga naar", kruim="Oplossingen",
   vk="Waar begin je?", vragen=[
     ("Ik heb nog geen website. Waar begin ik?", "Bij je website. Wij schrijven de teksten, gebruiken je eigen foto’s en zetten hem binnen 5 werkdagen live. Je betaalt €49 per maand excl. btw en kunt elke maand opzeggen."),
     ("Mijn website is goed, maar ik verlies tijd aan kantoorwerk.", "Kies de taak die het vaakst terugkomt, zoals offertes, klantmails of de telefoon. Een tool op maat kost vanaf €99 per maand. Je ziet eerst een gratis demo met je eigen voorbeeld."),
     ("Kan ik een website en een assistent combineren?", "Ja. Een AI-assistent bij je website kost €30 per maand extra. Met een telefoonassistent erbij komt daar €70 per maand bij.")],
   eind=("Weet je het nog niet?", "Schrijf in een paar zinnen wat je zoekt. Binnen 1 werkdag heb je antwoord van Dave."),
   menu='<a href="/website-laten-maken/">Websites</a><a href="/website-voorbeelden/">Voorbeelden</a><a href="/prijzen/">Prijzen</a><a href="/over-ons/">Over ons</a><a class="lang" href="/en/solutions/" hreflang="en" lang="en" title="English">EN</a><a class="btn sm" href="/#aanvragen">Vraag je website aan</a>',
   skip="Naar de inhoud", thuis="/", kl="Kruimelpad", loc="nl_NL", lang="nl-NL"),
 "en": dict(pad="en/solutions/index.html", url="/en/solutions/", titel="Business solutions: website to phone | ToolMatch", h1="All solutions for your business",
   desc="Everything ToolMatch does on one page: your website, customer questions, phone, quotes, 15 industries and free tools. See it first, then pay.",
   intro="Most businesses start with their website: $49 a month, cancel any month. Stuck on quotes, calls or customer questions? We take that work off your plate too.",
   k1=("/en/#request", "Get your website"), k2=("/en/#work", "See our work"), snel="Jump to", kruim="Solutions",
   vk="Where do you start?", vragen=[
     ("I don't have a website yet. Where do I start?", "With your website. We write the copy, use your own photos and put it live within 5 working days. You pay $49 per month excl. tax and can cancel any month."),
     ("My website is fine, but I lose time on admin.", "Pick the task that comes back most often, such as quotes, customer emails or the phone. A custom tool starts at $99 per month. You see a free demo with your own example first."),
     ("Can I combine a website and an assistant?", "Yes. An AI assistant adds $30 per month to your website. A phone assistant adds another $70 per month.")],
   eind=("Not sure yet?", "Tell us in a few sentences what you are looking for. Dave replies within 1 working day."),
   menu='<a href="/en/website-for-small-business/">Websites</a><a href="/en/website-examples/">Examples</a><a href="/en/pricing/">Pricing</a><a href="/en/about/">About</a><a class="lang" href="/oplossingen/" hreflang="nl" lang="nl" title="Nederlands">NL</a><a class="btn sm" href="/en/#request">Get your website</a>',
   skip="Skip to content", thuis="/en/", kl="Breadcrumb", loc="en_US", lang="en"),
}

def lees(p): return open(p, encoding="utf8").read()
def schrijf(p, s): open(p, "w", encoding="utf8").write(s)

def overzicht(taal):
    t = PAG[taal]; nl = taal == "nl"; bron = lees("over-ons/index.html" if nl else "en/about/index.html")
    B = "https://toolmatch.nl"
    lijst, blok, pills = [], "", ""
    for nlk, enk, regels in BLOKKEN:
        kop, anker = nlk if nl else enk
        r = [x[:3] if nl else x[3:] for x in regels]; r = [x for x in r if x[0]]
        lijst += r; pills += f'<a href="#{anker}">{kop}</a>'
        blok += f'\n  <h2 id="{anker}">{kop}</h2>\n  <ul class="opl-l">' + "".join(f'<li><a href="{u}"><b>{x}</b><span>{y}</span></a></li>' for u, x, y in r) + "</ul>"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": t["h1"], "url": B + t["url"], "description": t["desc"], "inLanguage": t["lang"], "isPartOf": {"@type": "WebSite", "name": "ToolMatch", "url": B + t["thuis"]},
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "name": x, "url": B + u} for i, (u, x, _) in enumerate(lijst, 1)]}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "ToolMatch", "item": B + t["thuis"]}, {"@type": "ListItem", "position": 2, "name": t["kruim"], "item": B + t["url"]}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["vragen"]]}]}
    gtag = re.search(r"<script>window\.dataLayer.*?</script>", bron, re.S).group(0)
    staart = bron[bron.index("<footer>"):]
    s = f'''<!doctype html>
<html lang="{taal}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["titel"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="canonical" href="{B}{t["url"]}">
<link rel="alternate" hreflang="nl" href="{B}/oplossingen/">
<link rel="alternate" hreflang="en" href="{B}/en/solutions/">
<link rel="alternate" hreflang="x-default" href="{B}/oplossingen/">
<meta property="og:title" content="{t["h1"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:type" content="website">
<meta property="og:url" content="{B}{t["url"]}">
<meta property="og:image" content="{B}/og.jpg">
<meta property="og:locale" content="{t["loc"]}">
<meta name="twitter:card" content="summary_large_image">
{gtag}
<meta name="theme-color" content="#ffffff">
<link rel="preload" href="/fonts/inter-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/apple.css?v={schil.APPLE_V}">
<link rel="stylesheet" href="/pagina.css?v={schil.PAGINA_V}">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header class="top"><div class="in">
  <a class="mini" href="{t["thuis"]}"><i></i>TOOLMATCH</a>
  <nav>{t["menu"]}</nav>
</div></header>
<main id="main" class="page">
<article class="doc opl">
  <nav class="crumbs" aria-label="{t["kl"]}"><a href="{t["thuis"]}">ToolMatch</a> / <span>{t["kruim"]}</span></nav>
  <div class="opl-in">
  <h1>{t["h1"]}</h1>
  <p class="answer">{t["intro"]}</p>
  <div class="pcta"><a class="btn" href="{t["k1"][0]}">{t["k1"][1]}</a><a class="btn ghost" href="{t["k2"][0]}">{t["k2"][1]}</a></div>
  <nav class="bw-pills" aria-label="{t["snel"]}">{pills}</nav>
  </div>{blok}
  <div class="opl-in">
  <h2>{t["vk"]}</h2>
  <div class="faq">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["vragen"])}</div>
  <div class="endcta">
    <h2>{t["eind"][0]}</h2>
    <p>{t["eind"][1]}</p>
    <div class="pcta"><a class="btn" href="{t["k1"][0]}">{t["k1"][1]}</a><a class="btn ghost" href="{"/contact/" if nl else "/en/contact/"}">Contact</a></div>
  </div>
  </div>
</article>
</main>
{staart}'''
    import os; os.makedirs(os.path.dirname(t["pad"]), exist_ok=True); schrijf(t["pad"], s)
    return {u for u, _, _ in lijst}

def voet_overal():
    n = 0
    for p in sorted(glob.glob("**/*.html", recursive=True)):
        s = o = lees(p)
        if p.startswith("scripts/") or "<footer>" not in s: continue
        taal = "en" if p.startswith("en/") else "nl"
        # oude vorm: nav.fnav + kleine nav; nieuwe vorm: div.fk
        s = re.sub(r'<nav class="fnav".*?</nav>\s*<nav>.*?</nav>', lambda m: voettekst(taal), s, count=1, flags=re.S)
        s = re.sub(r'<div class="fk">.*?\n  </div>', lambda m: voettekst(taal), s, count=1, flags=re.S)
        if s != o: schrijf(p, s); n += 1
    return n

if __name__ == "__main__":
    gezien = overzicht("nl") | overzicht("en")
    print("voettekst bijgewerkt:", voet_overal())
    print("vormgeving bijgewerkt:", schil.alles())
    sm = set(re.findall(r"<loc>https://toolmatch\.nl(/[^<]*)</loc>", lees("sitemap.xml")))
    mist = sm - gezien - {"/", "/en/", "/oplossingen/", "/en/solutions/"}
    if mist: sys.exit("Niet op een overzichtspagina: " + ", ".join(sorted(mist)))
    print("alle", len(sm), "pagina's uit de sitemap staan op een overzicht")
