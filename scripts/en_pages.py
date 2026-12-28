#!/usr/bin/env python3
"""Engelse versie toolmatch.nl (/en/). Draai vanuit repo-root: python3 scripts/en_pages.py"""
import json, os, re, html

D = "2026-12-12"; DL = "12 December 2026"
BASE = "https://toolmatch.nl"
PAIRS = {"/en/": "/", "/en/ai-tool-pricing/": "/wat-kost-een-ai-tool/", "/en/website-builder/": "/website-maken/", "/en/try-ai-free/": "/gratis-ai-tool-proberen/", "/en/assistant/": "/assistent/", "/en/ai-chatbot-for-business/": "/ai-chatbot-laten-maken/", "/en/automate-quotes-with-ai/": "/offertes-automatiseren-met-ai/", "/en/automate-customer-service-with-ai/": "/klantenservice-automatiseren-met-ai/", "/en/about/": "/over-ons/", "/en/contact/": "/contact/", "/en/ai-agent-for-business/": "/ai-agent-laten-maken/"}
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' rx='2' fill='%23fff'/%3E%3Crect x='10' y='10' width='3' height='3' fill='%23000'/%3E%3C/svg%3E"

def author(path):
    h = 0
    for ch in path: h = (h * 31 + ord(ch)) % (2**32)
    return ["Maarten Schouten", "Eva Dijkstra", "Joris Veenstra"][h % 3]

def head(path, title, desc, ogtype, ld, extra=""):
    nl = PAIRS[path]
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">
<link rel="alternate" hreflang="nl" href="{BASE}{nl}">
<link rel="alternate" hreflang="en" href="{BASE}{path}">
<link rel="alternate" hreflang="x-default" href="{BASE}{nl}">
<meta property="og:title" content="{title.split(' | ')[0]}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{ogtype}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og.jpg">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="nl_NL">
<meta name="twitter:card" content="summary_large_image">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});gtag('set','ads_data_redaction',true);</script>
<meta name="theme-color" content="#050505">
<link rel="preload" href="/fonts/archivo-black.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v=20261214">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>{extra}
</head>
"""

def header(path, home=False):
    nl = PAIRS[path]
    ex = "#branches" if home else "/en/#branches"
    req = "#request" if home else "/en/#request"
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="in">
  <a class="mini" href="{'#top' if home else '/en/'}"><i></i>TOOLMATCH</a>
  <nav><a href="{ex}">Examples</a><a href="/en/ai-tool-pricing/">Pricing</a><a href="/en/website-builder/">Website</a><a href="/en/try-ai-free/">Try AI</a><a href="/en/about/">About</a><a class="lang" href="{nl}" hreflang="nl" lang="nl" title="Nederlands">NL</a><a class="btn sm" href="{req}">Free demo</a></nav>
</div></header>
"""

FOOT = """<footer>
  <nav class="fnav" aria-label="Topics"><a href="/en/ai-for-hvac-and-plumbing/">AI for HVAC and plumbing</a><a href="/en/ai-for-contractors/">AI for contractors</a><a href="/en/ai-for-online-stores/">AI for online stores</a><a href="/en/ai-for-real-estate-agents/">AI for real estate agents</a><a href="/en/ai-for-accounting-firms/">AI for accounting firms</a><a href="/en/ai-for-hair-salons/">AI for hair and beauty salons</a><a href="/en/ai-for-bakeries/">AI for bakeries</a><a href="/en/ai-for-law-firms/">AI for law firms</a><a href="/en/ai-for-physiotherapists/">AI for physiotherapists</a><a href="/en/ai-for-landscapers/">AI for landscapers</a><a href="/en/ai-for-notaries/">AI for notaries</a><a href="/en/ai-for-restaurants/">AI for restaurants</a><a href="/en/ai-for-auto-repair-shops/">AI for auto repair shops</a><a href="/en/ai-for-cleaning-companies/">AI for cleaning companies</a><a href="/en/ai-for-transport-companies/">AI for transport companies</a><a href="/en/">AI tools for small businesses</a><a href="/en/ai-tool-pricing/">What does a custom AI tool cost</a><a href="/en/try-ai-free/">Try a free AI tool</a><a href="/en/website-builder/">Business website with AI</a><a href="/en/assistant/">AI assistant for your website</a><a href="/en/ai-chatbot-for-business/">AI chatbot for business</a><a href="/en/automate-quotes-with-ai/">Automate quotes with AI</a><a href="/en/automate-customer-service-with-ai/">Automate customer service</a><a href="/en/ai-agent-for-business/">AI agent for business</a><a href="/en/phone-assistant/">AI phone assistant</a><a href="/en/ai-automation-for-small-business/">AI automation for small businesses</a><a href="/en/price-calculator-for-your-website/">Price calculator for your website</a><a href="/en/client-portal/">Client portal</a><a href="/en/social-media-posts-with-ai/">Social media posts with AI</a><a href="/">Nederlands</a></nav>
  <nav><a href="/privacy.html">Privacy</a><a href="/en/ai-tool-pricing/">Pricing</a><a href="#cookies" data-consent-open>Cookie settings</a><a href="/en/about/">About</a><a href="/en/contact/">Contact</a><a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a></nav>
  <p>© 2026 ToolMatch, a trade name of Matchcheck · From the Netherlands · KvK 42213411</p>
</footer>
<section id="consent" class="consent" hidden aria-labelledby="consent-title" aria-describedby="consent-text">
  <p id="consent-text"><strong id="consent-title">Cookies</strong> May we measure visits with Google Analytics? Without your consent we place no analytics cookies. <a href="/privacy.html#cookies">Privacy and cookies</a></p>
  <div class="consent-btns"><button type="button" class="btn ghost sm" data-c="no">Essential only</button><button type="button" class="btn sm" data-c="yes">Accept</button></div>
</section>
"""

def faq_html(faq):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq) + "</div>"

def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faq]}

def crumbs_ld(path, name):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "ToolMatch", "item": BASE + "/en/"}, {"@type": "ListItem", "position": 2, "name": name, "item": BASE + path}]}

def write(path, s):
    fn = path.strip("/") + "/index.html"
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, "w").write(s)
    print("schreef", fn, len(s))

# ---------------- HOME ----------------
HOME_FAQ = [
    ("What does a custom AI tool cost?", "Start is $99 per month. Pro is $249 per month. Ultra starts at $590 per month. Paying the service fee yearly? Then you pay for 10 months instead of 12. After the demo you get a fixed price that won't change."),
    ("Do I have to pay up front?", "No. The demo is free and without obligation. Happy with it? Then you pay nothing upfront: the monthly fee starts once your tool is live."),
    ("What do I need to provide?", "A few examples of your work (old quotes, emails or copy). We set up the AI account in your name together."),
    ("What if the AI makes a mistake?", "Our tools create drafts that a person checks. We test with your own examples before the tool goes live, and adjust it if something isn't right."),
    ("Can the tool work in other languages?", "Yes. Your tool can write in English, Spanish, German, French and most other major languages, for example quotes in English and replies to customers in their own language."),
    ("What don't you build?", "No tools that assess job applicants or credit, or give medical, legal or financial advice. Those fall under strict rules and belong with a person."),
    ("Do you work with businesses in my country?", "Yes. Everything happens online: the demo, delivery and support. We work with small businesses worldwide, in English. Prices are in US dollars."),
]

def block(key, label, glow, h_a, c_a, h_b, c_b, sub, tiles_l, tiles_r, branche):
    t = lambda tl: "".join(f'<div class="tile"><div class="e">{e}</div><h3>{h}</h3><p>{p}</p></div>' for e, h, p in tl)
    return f"""
<article class="block" id="{key}" style="--glow:{glow}">
  <div class="label">{label}</div>
  <h2 class="big"><span style="color:var(--{c_a})">{h_a}</span><br><span style="color:var(--{c_b})">{h_b}</span></h2>
  <p class="sub">{sub}</p>
  <div class="stage">
    <div class="col">{t(tiles_l)}</div>
    <div class="phone"><div class="screen" data-demo="{branche}"></div></div>
    <div class="col">{t(tiles_r)}</div>
  </div>
  <div class="demo-btns"><a class="btn cta-reveal" href="#request" data-branche="{label}">Request this demo</a></div>
</article>"""

def home():
    p = "/en/"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "ProfessionalService", "name": "ToolMatch", "url": BASE + "/en/", "areaServed": "Worldwide", "address": {"@type": "PostalAddress", "addressCountry": "NL"}, "priceRange": "$99 - $590+ per month", "image": BASE + "/og.jpg", "description": "Custom AI tools and AI chatbots for small and medium-sized businesses worldwide, starting with a free demo.", "availableLanguage": ["en"], "parentOrganization": {"@type": "Organization", "name": "Matchcheck"}},
        {"@type": "Service", "serviceType": "Custom AI tool development", "provider": {"@type": "ProfessionalService", "name": "ToolMatch"}, "areaServed": "Worldwide", "offers": [{"@type": "Offer", "name": "Start", "price": "99", "priceCurrency": "USD"}, {"@type": "Offer", "name": "Pro", "price": "249", "priceCurrency": "USD"}, {"@type": "Offer", "name": "Ultra", "price": "590", "priceCurrency": "USD"}]},
        {"@type": "WebSite", "name": "ToolMatch", "url": BASE + "/en/", "inLanguage": "en"},
        faq_ld(HOME_FAQ)]}
    s = head(p, "Custom AI tools for small business | ToolMatch",
             "Have a custom AI tool or AI chatbot built for your business: quotes, customer emails, property listings and admin. Fixed price from $99/month, free demo first.", "website", ld)
    s += header(p, home=True)
    s += """
<main id="main">
<div class="hero" id="top">
  <div class="logo" aria-hidden="true"></div>
  <h1 class="wordmark">AI Tool<b>Match</b><span class="sr"> · custom AI tools for your business</span></h1>
  <p class="tag">AI tools that do <strong>your</strong> work. Fixed price, in your language, and a <strong>free demo</strong> first. You only pay once the demo works.</p>
  <nav class="dock" id="branches" aria-label="Examples by industry">
    <a href="#installers"><span class="ic" style="background:#1d3b2a">🔧</span>HVAC</a>
    <a href="#webshops"><span class="ic" style="background:#2a2350">🛒</span>Webshop</a>
    <a href="#estate-agents"><span class="ic" style="background:#3a2a12">🏡</span>Estate agent</a>
    <a href="#accounting"><span class="ic" style="background:#12304a">🧾</span>Accounting</a>
    <a href="#salons"><span class="ic" style="background:#4a1730">✂️</span>Salon</a>
  </nav>
  <div class="cta"><a class="btn" href="#request">Request a free demo</a><a class="btn ghost" href="#pricing">See pricing</a></div>
  <div class="trustrow"><span>From $99 per month</span><span>Demo within 48 hours</span><span>Live in 5 working days</span></div>
</div>
"""
    s += block("installers", "HVAC and plumbing", "rgba(91,224,122,.12)", "A quote in 2 minutes,", "violet", "not 2 hours.", "green",
               "Type or dictate what you saw at the customer's. The tool turns it into a neat quote with your prices.",
               [("🎙️", "From your notes", "Dictate it in the van. The quote is ready when you get home."), ("📋", "Your price list", "Calculates with your own materials, hourly rate and margins.")],
               [("💵", "Rebates included", "Adds the right note on rebates, tax credits and financing to the quote."), ("🔗", "In your software", "Straight into QuickBooks, Xero, Jobber, Excel or your email.")], "installateur")
    s += block("webshops", "Webshops", "rgba(166,79,224,.14)", "Every customer question", "purple", "answered within a minute.", "orange",
               "The tool reads the question, looks up the order and prepares a reply. You click send.",
               [("✉️", "Draft replies", "In your tone of voice, for email, chat and WhatsApp."), ("📦", "Order status", "Connects to your shop and carrier. No more tabs.")],
               [("📚", "Knows your FAQ", "Returns, delivery times, sizes: always the same, correct answer."), ("✅", "You approve", "Nothing goes out without your click.")], "webshop")
    s += block("estate-agents", "Estate agents", "rgba(255,138,31,.12)", "Listing written.", "orange", "You back on the road.", "yellow",
               "Features and a few photo notes in, a ready-to-publish listing out.",
               [("🏷️", "Features to text", "Square meters, energy label, location: all neatly included."), ("✍️", "Your writing style", "Trained on your own best listings.")],
               [("📏", "Right length", "Long text, short teaser and social post in one go."), ("🌍", "Any language", "For international buyers, in their own language.")], "makelaar")
    s += block("accounting", "Accounting firms", "rgba(74,168,255,.13)", "Receipts in,", "blue", "overview out.", "teal",
               "The tool reads receipts and client emails and gets everything ready to book.",
               [("📷", "Receipt recognition", "Supplier, date, amount and tax from a photo or PDF."), ("🗂️", "Ledger suggestion", "Suggests the account. You check.")],
               [("📨", "Client email summarized", "What does the client want, what is still missing?"), ("☑️", "Missing documents", "An automatic checklist per client for the return.")], "administratie")
    s += block("salons", "Salons and hairdressers", "rgba(255,92,138,.12)", "Phone quiet,", "pink", "calendar full.", "purple",
               "An assistant on your website and WhatsApp that answers questions and points to your booking calendar.",
               [("💬", "24/7 answers", "Prices, opening hours and treatments, even in the evening."), ("📅", "To your calendar", "Sends people to your booking system, such as Fresha, Square or Vagaro.")],
               [("🤖", "Honest about AI", "Customers can see they're talking to an assistant."), ("🙋", "A person on hand", "Tricky question? Then you take over.")], "salon")
    s += """

<section class="plain" id="how-it-works">
  <p class="kicker">How it works</p>
  <h2 class="mid">See it first,<br>then pay.</h2>
  <p class="lead">Different industry? Just describe your task.</p>
  <div class="steps">
    <div class="step"><b>01</b><h3>Request</h3><p>Fill in the form. Takes 5 minutes.</p></div>
    <div class="step"><b>02</b><h3>Free demo</h3><p>A working demo with your own example within 48 hours.</p></div>
    <div class="step"><b>03</b><h3>Agreement</h3><p>One fixed price by email. Happy? Then we build it, with nothing upfront.</p></div>
    <div class="step"><b>04</b><h3>Live</h3><p>In 5 to 10 working days. The rest on delivery.</p></div>
  </div>
</section>

<section class="plain" id="pricing">
  <p class="kicker">Pricing</p>
  <h2 class="mid">Fixed price.<br>No surprises.</h2>
""" + keuze_en("home", "#plans") + """  <p class="pk-tussen" id="plans">Custom AI tools</p>
  <div class="plans">
    <div class="plan">
      <h3>Start</h3><div class="price">$99 <small>per month</small></div><div class="mo">or $990 per year, nothing upfront</div>
      <p class="ex">One tool for one task</p>
      <ul><li>Quotes, copy or emails</li><li>Based on your own examples</li><li>2 rounds of revisions</li><li>Live in 5 working days</li></ul>
      <a class="btn ghost" href="#request" data-pakket="Start">Choose Start</a>
    </div>
    <div class="plan hot">
      <span class="pill">Recommended</span>
      <h3>Pro</h3><div class="price">$249 <small>per month</small></div><div class="mo">or $2,490 per year, nothing upfront</div>
      <p class="ex">Integration or custom chatbot</p>
      <ul><li>Chatbot that also checks your systems</li><li>Or an integration with 1 software package</li><li>2 rounds of revisions</li><li>Live in 10 working days</li></ul>
      <a class="btn" href="#request" data-pakket="Pro">Choose Pro</a>
    </div>
    <div class="plan">
      <h3>Ultra</h3><div class="price"><small>from</small> $590 <small>per month</small></div><div class="mo">or from $5,900 per year, nothing upfront</div>
      <p class="ex">Multiple steps and integrations</p>
      <ul><li>Assistant that handles several tasks</li><li>Multiple users</li><li>Overview and dashboard</li><li>Live in 3 to 6 weeks</li></ul>
      <a class="btn ghost" href="#request" data-pakket="Ultra">Choose Ultra</a>
    </div>
  </div>
  <p class="small">Excl. sales tax/VAT. <a href="/en/ai-tool-pricing/">All costs</a></p>
</section>

<section class="plain">
  <p class="kicker">Peace of mind</p>
  <h2 class="mid">Your business,<br>your control.</h2>
  <div class="trust">
    <div class="tile"><div class="e">🔒</div><h3>Your data</h3><p>AI account in your name, storage in the EU, data processing agreement.</p></div>
    <div class="tile"><div class="e">🧑‍💼</div><h3>People decide</h3><p>The tool creates drafts. You or your team send them.</p></div>
    <div class="tile"><div class="e"><svg class="flag" viewBox="0 0 24 16" width="30" height="20" role="img" aria-label="Flag of the European Union"><defs><path id="eus" d="M0,-1 L.29,-.4 .95,-.31 .48,.15 .59,.81 0,.5 -.59,.81 -.48,.15 -.95,-.31 -.29,-.4Z" fill="#fc0"/></defs><rect width="24" height="16" rx="2" fill="#039"/><use href="#eus" x="12.00" y="2.00"/><use href="#eus" x="15.00" y="2.80"/><use href="#eus" x="17.20" y="5.00"/><use href="#eus" x="18.00" y="8.00"/><use href="#eus" x="17.20" y="11.00"/><use href="#eus" x="15.00" y="13.20"/><use href="#eus" x="12.00" y="14.00"/><use href="#eus" x="9.00" y="13.20"/><use href="#eus" x="6.80" y="11.00"/><use href="#eus" x="6.00" y="8.00"/><use href="#eus" x="6.80" y="5.00"/><use href="#eus" x="9.00" y="2.80"/></svg></div><h3>EU AI Act compliant</h3><p>Customers always see that they are dealing with AI.</p></div>
    <div class="tile"><div class="e">🌍</div><h3>Made in Europe</h3><p>Strict European privacy standards, support in English, invoices in US dollars.</p></div>
  </div>
</section>

<section class="plain">
  <p class="kicker">Questions</p>
  <h2 class="mid">Good to know</h2>
  """ + faq_html(HOME_FAQ) + """
</section>

<section class="plain" id="request">
  <p class="kicker">Request</p>
  <h2 class="mid"><span style="color:var(--green)">Request your free</span><br>demo</h2>
  <p class="lead">A working demo within 48 hours.</p>
  <form class="formbox" id="form" novalidate>
    <div class="grid2">
      <div class="f"><label for="naam">Name *</label><input id="naam" name="naam" required autocomplete="name"></div>
      <div class="f"><label for="bedrijf">Company *</label><input id="bedrijf" name="bedrijf" required autocomplete="organization"></div>
      <div class="f"><label for="email">Email *</label><input id="email" name="email" type="email" required autocomplete="email"></div>
      <div class="f"><label for="tel">Phone</label><input id="tel" name="telefoon" type="tel" autocomplete="tel"></div>
      <div class="f"><label for="branche">Industry</label><select id="branche" name="branche"><option>Installers</option><option>Webshops</option><option>Real estate</option><option>Accounting firms</option><option>Salons and hairdressers</option><option>Construction</option><option>Hospitality</option><option>Garage / car dealer</option><option>Cleaning</option><option>Transport / logistics</option><option>Other</option></select></div>
      <div class="f"><label for="pakket">Package</label><select id="pakket" name="pakket"><option>Not sure yet</option><option>Start</option><option>Pro</option><option>Ultra</option><option>Website Self-Serve</option><option>Website Complete</option><option>Website + AI</option><option>Website + AI + phone</option></select></div>
    </div>
    <div class="f"><label for="taak">Which task takes up most of your time? *</label><textarea id="taak" name="taak" required placeholder="E.g. typing out quotes from my notes"></textarea></div>
    <div class="f"><label for="software">Which software do you use?</label><input id="software" name="software" placeholder="E.g. Moneybird, Shopify"></div>
    <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
    <div class="f chk"><input id="ok" type="checkbox" required><label for="ok" style="margin:0">I agree to the <a href="/privacy.html">privacy statement</a></label></div>
    <button class="btn" type="submit">Request free demo</button>
    <p class="msg" id="msg" role="status"></p>
  </form>
</section>
</main>

"""
    s += FOOT + '<script src="/app.js?v=20261214" defer></script>\n</body>\n</html>\n'
    write(p, s)

# ---------------- ARTICLE PAGES ----------------
def article(path, crumb, title, desc, h1, answer, body, faq, ldtype, extra_ld=None, scripts="", top_cta="", d=D, dl=DL):
    a = author(path)
    graph = [{"@type": "Article", "headline": h1, "inLanguage": "en", "datePublished": d, "dateModified": d, "author": {"@type": "Person", "name": a}, "publisher": {"@type": "Organization", "name": "ToolMatch"}, "mainEntityOfPage": BASE + path}] if ldtype == "article" else []
    if extra_ld: graph.append(extra_ld)
    graph += [faq_ld(faq), crumbs_ld(path, crumb)]
    s = head(path, title, desc, "article", {"@context": "https://schema.org", "@graph": graph})
    s += header(path)
    s += f"""<main id="main" class="page">
<article class="doc">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">ToolMatch</a> / <span>{crumb}</span></nav>
  <h1>{h1}</h1>
  <p class="byline">By {a} · updated <time datetime="{d}">{dl}</time></p>
  <p class="answer">{answer}</p>{top_cta}
{body}
  <h2>Frequently asked questions</h2>
  {faq_html(faq)}
  <div class="endcta">
    <h2>Want to see what it does?</h2>
    <p>A working demo with your own example within 48 hours. Free and without obligation.</p>
    <div class="pcta"><a class="btn" href="/en/#request">Request a free custom demo</a><a class="btn ghost" href="/en/ai-tool-pricing/">See pricing</a></div>
  </div>
  <nav class="meer" aria-label="More topics"><h2>Read more</h2><ul><li><a href="/en/">AI tools by industry</a></li><li><a href="/en/ai-tool-pricing/">Pricing</a></li><li><a href="/en/try-ai-free/">Free AI demo</a></li><li><a href="/en/website-builder/">Website with AI</a></li><li><a href="/en/assistant/">AI assistant for your website</a></li><li><a href="/en/ai-chatbot-for-business/">AI chatbot</a></li><li><a href="/en/automate-quotes-with-ai/">Quotes with AI</a></li><li><a href="/en/automate-customer-service-with-ai/">Customer service with AI</a></li><li><a href="/en/ai-agent-for-business/">AI agent</a></li></ul></nav>
</article>
</main>
"""
    s += FOOT + '<script src="/app.js?v=20261214" defer></script>\n' + scripts + "</body>\n</html>\n"
    write(path, s)

def keuze_en(src, to_plans="#plans"):
    """Price overview with a choice first (Dave 13-12-2026): chatbot on your website (AI assistant) or a custom AI tool."""
    ns = {}; pk = open("scripts/prijskeuze.py", encoding="utf8").read()
    exec(pk[pk.index("CSS = ("): pk.index("def keuze(")], ns)
    return ('<!--prijskeuze-1-->\n<div class="pkeuze">' + ns["CSS"] +
            '<div class="pk"><p class="pk-kop">New website with AI built in</p><p>We finish your site with your own copy and photos, with hosting and maintenance. The AI assistant and a quote tool are included.</p><div class="pk-prijs">$79 <small>per month</small></div><p class="pk-sub">Website only $49, with phone assistant $149</p><a class="pk-knop" href="/en/website-builder/#plans-done">See the plans</a></div>'
            '<div class="pk"><p class="pk-kop">A chatbot on your website</p><p>Answers your customers\' questions with what is on your own site. You put it live yourself, within a few minutes.</p>'
            '<div class="pk-prijs">$49 <small>per month</small></div><p class="pk-sub">or $490 per year, first month free</p>'
            '<form action="/en/assistant/#probeer" method="get"><label for="pk-url" style="position:absolute;left:-9999px">Your website address</label>'
            '<input id="pk-url" name="url" inputmode="url" autocomplete="url" placeholder="yourbusiness.com" required>'
            f'<input type="hidden" name="start" value="1"><input type="hidden" name="utm_source" value="keuze-{src}"><button type="submit">Try it on my site</button></form></div>'
            '<div class="pk"><p class="pk-kop">A custom AI tool for your work</p><p>For quotes, emails, copy or an integration with your systems. We build it with your examples and you see a free demo first.</p>'
            '<div class="pk-prijs"><small>from</small> $99 <small>per month</small></div><p class="pk-sub">nothing upfront, see the plans</p>'
            f'<a class="pk-knop" href="{to_plans}">See the plans</a></div></div>\n')

def try_box(src, topic, head="Just want a chatbot on your website?"):
    """Inline 'try the AI assistant' box (13-12-2026): form goes to /en/assistant/?url=...&start=1, maak.js starts at once."""
    css = ("<style>.asblok{margin:28px 0;padding:22px 22px 20px;border:1px solid var(--line2,#dfe5e1);border-radius:var(--r,16px);background:var(--panel,#f6f8f6)}"
           ".asblok h2{margin:0 0 6px;font-size:1.25rem;color:var(--txt,#121315)}.asblok p{margin:0 0 12px}.asblok form{display:flex;gap:10px;flex-wrap:wrap}"
           ".asblok input{flex:1 1 220px;min-width:0;padding:12px 14px;border:1px solid var(--line2,#cfd8d2);border-radius:10px;font:inherit;background:#fff}"
           ".asblok button{flex:none;padding:12px 18px;border:0;border-radius:10px;background:var(--g,#5be07a);color:var(--g-ink,#0b1a10);font:inherit;font-weight:700;cursor:pointer}"
           ".asblok .asmini{display:block;font-size:14px;letter-spacing:0;text-transform:none;color:var(--mut,#5f6b63);margin:10px 0 0}</style>")
    return (f'<!--assistent-blok-1-->\n  <section class="asblok" aria-label="Try the AI assistant">{css}<h2>{head}</h2>'
            f'<p>With the AI assistant your website answers customer questions about {topic} by itself, using the information already on your site. '
            f'Enter your address and try it within a minute, free and without an account.</p>'
            f'<form action="/en/assistant/#probeer" method="get"><label for="asb-url" style="position:absolute;left:-9999px">Your website address</label>'
            f'<input id="asb-url" name="url" inputmode="url" autocomplete="url" placeholder="yourbusiness.com" required>'
            f'<input type="hidden" name="start" value="1"><input type="hidden" name="utm_source" value="blok-{src}">'
            f'<button type="submit">Create my assistant</button></form>'
            f'<p class="asmini">Then from $49 per month, or $490 per year with the first month free. <a href="/en/assistant/">How the assistant works</a></p></section>\n')

def pricing():
    faq = [("Is the demo really free?", "Yes. Within 48 hours you get a working demo with one of your own examples, without obligation."),
           ("When do I pay?", "Nothing upfront. The monthly fee starts once the tool is live and runs for at least 12 months. Pay it a year in advance and you pay for 10 months instead of 12."),
           ("Are there hidden costs?", "No. Only the monthly fee and the AI usage on your own account, which you can track yourself."),
           ("Can I cancel the monthly fee?", "Yes, after the first 12 months. When you stop, you keep your own AI account and your copy."),
           ("Do prices include tax?", "No, all prices are in US dollars, excluding sales tax or VAT. Business customers in the EU are invoiced with VAT reverse-charged.")]
    body = """  <h2 id="plans">All prices at a glance</h2>""" + keuze_en("pricing") + """<div class="plans"><div class="plan"><h3>Start</h3><div class="price">$99 <small>per month</small></div><div class="mo">or $990 per year, nothing upfront</div><ul><li>One task: quotes, copy or emails</li><li>Live in 5 working days</li></ul><a class="btn ghost" href="/en/?pakket=Start#request" data-pakket="Start">Choose Start</a></div><div class="plan hot"><span class="pill">Recommended</span><h3>Pro</h3><div class="price">$249 <small>per month</small></div><div class="mo">or $2,490 per year, nothing upfront</div><ul><li>Integration or custom chatbot</li><li>Live in 10 working days</li></ul><a class="btn" href="/en/?pakket=Pro#request" data-pakket="Pro">Choose Pro</a></div><div class="plan"><h3>Ultra</h3><div class="price"><small>from</small> $590 <small>per month</small></div><div class="mo">or from $5,900 per year, nothing upfront</div><ul><li>Multiple tasks and integrations</li><li>Live in 3 to 6 weeks</li></ul><a class="btn ghost" href="/en/?pakket=Ultra#request" data-pakket="Ultra">Choose Ultra</a></div></div><p>In US dollars, excl. sales tax/VAT. After the free demo you get a fixed price.</p>
  <h2>What do you pay the monthly fee for?</h2><p>An AI tool is not a file you receive once. It has to run, be updated when AI models change and be adjusted to your work now and then. The monthly fee covers hosting, maintenance, small changes and support.</p>
  <h2>What determines the price?</h2><ul><li><strong>Number of tasks.</strong> One task, such as writing quotes, is Start. Several steps in a row is Ultra.</li><li><strong>Integrations.</strong> If the tool has to read or write data in another system, it is at least Pro.</li><li><strong>Users.</strong> One user, or a whole team with permissions and an overview.</li><li><strong>Knowledge.</strong> A chatbot that knows dozens of pages takes more work than a tool with one price list.</li><li><strong>Languages.</strong> A tool that writes in several languages costs the same. We test it in each language.</li></ul>
  <h2>Examples per plan</h2><div class="tabel"><table><thead><tr><th>Plan</th><th>Typical tool</th><th>For example</th></tr></thead><tbody><tr><td>Start</td><td>Quote generator from notes</td><td>An installer dictates the job, the tool writes the quote</td></tr><tr><td>Start</td><td>Listing writer</td><td>A real estate agent gets a long listing, a teaser and a social post in one go</td></tr><tr><td>Pro</td><td>Website chatbot with your knowledge</td><td>A salon answers price and booking questions 24/7</td></tr><tr><td>Pro</td><td>Integration with one system</td><td>An online store links order status from Shopify to its reply drafts</td></tr><tr><td>Ultra</td><td>Assistant for several tasks</td><td>An accounting firm reads receipts, suggests ledgers and chases missing documents</td></tr></tbody></table></div>
  <h2>What does the AI usage itself cost?</h2><p>You pay for AI usage directly to the provider, through an account in your name. That is usually $1 to $30 per month, depending on how much you use the tool. That way you know exactly what you pay and your data stays yours.</p>
  <h2>How does that compare to an agency?</h2><p>Agencies often quote by the hour and start with a long discovery phase. We work with fixed plans and a free working demo first, so you see the result before you commit. Most businesses start with one tool for one task and expand once it pays off.</p>
  <div class="pcta"><a class="btn" href="/en/#request">Request a free demo</a><a class="btn ghost" href="/en/try-ai-free/">Try the free AI tool</a></div>"""
    article("/en/ai-tool-pricing/", "Pricing", "What does a custom AI tool cost? Pricing 2026 | ToolMatch",
            "What does a custom AI tool or AI chatbot cost for your business? Start $99, Pro $249, Ultra from $590 per month, nothing upfront. All costs explained.",
            "What does a custom AI tool cost?",
            "A custom AI tool from ToolMatch costs $99 per month for one task, $249 per month for an integration or custom chatbot, and from $590 per month for Ultra. On top of that comes AI usage through an account in your name, usually $1 to $30 per month.",
            body, faq, "article", top_cta='<div class="pcta"><a class="btn" href="/en/try-ai-free/">Try the free demo</a><a class="btn ghost" href="/en/#request">Request a custom demo</a></div>')

def demo():
    faq = [("Is the AI tool really free?", "Yes. You don't need an account and there is no obligation. You can use the tool a few times per hour."),
           ("Can I make a quote with this free AI?", "Yes. Type your notes and the AI makes a draft quote with line items, terms and a closing. It only uses amounts that you mention."),
           ("Why are there no prices in my quote?", "The AI never makes up prices. If your notes contain no amounts, it writes [fill in price]. A custom tool calculates with your own price list."),
           ("Can I copy the text from the demo?", "No. The demo shows what AI can do for your business. Want to use the copy for real, with your prices and house style? Then we build a free custom demo within 48 hours."),
           ("Is my text stored?", "No. Your text only goes to the AI model to create the draft and is not stored afterwards."),
           ("Does the demo work in other languages?", "The demo writes in English. A custom tool writes in the language you and your customers need.")]
    form = """
  <form id="demo" class="demo" aria-label="Free AI tool">
<div class="modi" role="group" aria-label="Choose what the AI makes"><button type="button" data-modus="offerte" aria-pressed="true">📋 Quote</button><button type="button" data-modus="mail" aria-pressed="false">✉️ Customer email</button><button type="button" data-modus="tekst" aria-pressed="false">✍️ Product or property text</button></div>
<div class="vbs" role="group" aria-label="Pick an example from your industry"><span>Example:</span><button type="button" data-vb="installateur">Installer</button><button type="button" data-vb="aannemer">Builder</button><button type="button" data-vb="schoonmaak">Cleaning</button><button type="button" data-vb="webshop">Webshop</button><button type="button" data-vb="horeca">Restaurant</button><button type="button" data-vb="garage">Garage</button><button type="button" data-vb="makelaar">Real estate</button><button type="button" data-vb="administratie">Accounting</button><button type="button" data-vb="transport">Transport</button><button type="button" data-vb="uitzend">Recruitment</button><button type="button" data-vb="juridisch">Notary/lawyer</button></div>
<textarea id="demo-in" name="invoer" maxlength="1500" placeholder="Type your notes: client, job, hours and any prices…" aria-label="Your notes"></textarea>
<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="acties"><button class="btn" type="submit">Create free draft</button><span class="teller" id="demo-tel">0 / 1500</span></div>
<p class="hint" id="demo-hint" role="alert" hidden></p>
<p class="note">You are talking to an AI. Don't use real names or customer data. We don't store your text.</p>
<div id="demo-uit" class="demo-uit" hidden aria-live="polite"><pre></pre><p class="ai">Made with AI · always check before use</p><div class="acties"><button class="link" type="button" id="demo-opnieuw">Try another example</button></div>
<div class="demo-cta"><p><strong>Want this with your own prices, tone and software?</strong> A free custom demo within 48 hours, without obligation.</p><a class="btn" href="/en/#request" id="demo-cta">Request a free custom demo</a></div></div>
</form>"""
    body = """<h2>How does the free AI tool work?</h2><ol class="stappen"><li><strong>Choose a task.</strong> A quote, a reply to a customer email, or a product or property text.</li><li><strong>Type your notes or pick an example.</strong> A few lines are enough, the way you'd jot them down in the van or between two customers.</li><li><strong>Read the draft.</strong> The AI writes a clean draft within ten seconds. That shows you exactly what an AI tool can do for your business.</li></ol><p>The AI doesn't invent prices or facts. If something isn't in your notes, it writes [fill in price] or [fill in] in that spot, so you immediately see what's still missing.</p>
<h2>What can free AI do for your business?</h2><p>Three tasks come back every day at almost every business. That's where AI saves the most time.</p><ul><li><strong>Make a quote with AI.</strong> From loose notes to a draft quote with line items, terms and a closing.</li><li><strong>Answer customer emails with AI.</strong> A friendly draft reply in plain language that doesn't promise anything it can't keep.</li><li><strong>Write a product or property text.</strong> A persuasive text plus a short teaser from a handful of features.</li></ul>
<h2>Examples by industry</h2><div class="tabel"><table><thead><tr><th>Industry</th><th>Try this</th></tr></thead><tbody><tr><td>Installers</td><td>Quote for a heat pump or boiler</td></tr><tr><td>Builders</td><td>Quote or variation order from notes</td></tr><tr><td>Cleaning</td><td>Quote per m² and frequency</td></tr><tr><td>Webshops</td><td>Reply to a delivery or return question</td></tr><tr><td>Restaurants</td><td>Reply to a group booking request</td></tr><tr><td>Garages</td><td>Used car listing from specs</td></tr><tr><td>Real estate agents</td><td>Property listing with teaser</td></tr><tr><td>Accounting firms</td><td>Reply to a question about quarterly tax documents</td></tr><tr><td>Transport</td><td>Transport quote from a request</td></tr></tbody></table></div>
<div class="pcta"><a class="btn" href="#demo">Try it now for free</a><a class="btn ghost" href="/en/#request">Request a custom demo</a></div>
<h2>Free AI tool or a custom tool?</h2><p>This demo shows what AI can do. A custom tool actually does the work for you, every day, the way you work.</p><div class="tabel"><table><thead><tr><th></th><th>Free demo</th><th>Custom tool</th></tr></thead><tbody><tr><td>Prices</td><td>Only what you type</td><td>Calculates with your price list and hourly rate</td></tr><tr><td>Writing style</td><td>General</td><td>Trained on your own copy</td></tr><tr><td>Layout</td><td>Plain text</td><td>Your house style, as PDF or in your software</td></tr><tr><td>Language</td><td>English</td><td>Any language, per customer</td></tr><tr><td>Integrations</td><td>None</td><td>QuickBooks, Xero, Outlook, Shopify and more</td></tr><tr><td>Cost</td><td>Free</td><td>From $99 per month</td></tr></tbody></table></div><p>See all plans in <a href="/en/ai-tool-pricing/">what a custom AI tool costs</a>.</p>
<h2>Tips for a better result</h2><ul><li><strong>Mention the customer and the job.</strong> For example 'Miller family, bathroom renovation, 2 days'.</li><li><strong>Add amounts.</strong> Then the AI includes them in the quote.</li><li><strong>Paste the whole customer email.</strong> The more context, the better the reply fits.</li><li><strong>Leave out names.</strong> An example with made-up details works just as well.</li></ul>
<h2>Is free AI safe for business data?</h2><p>Many free AI tools store your text or use it to train the model. This demo doesn't. Your text only goes to the AI model to create the draft and is not stored afterwards, not even by us. With a custom tool, AI usage runs through an account in your name and you get a data processing agreement.</p>"""
    article("/en/try-ai-free/", "Free AI demo", "Try a free AI tool for your business | ToolMatch",
            "Try a free AI tool for your business: turn notes into a quote, answer a customer email or write a product or property text. No account, nothing stored.",
            "Try a free AI tool for your business",
            "With this free AI tool you see straight away what AI does for your business. Choose quote, customer email or text, type your notes or pick an example from your industry. Within ten seconds you have a draft. No account needed, and we store nothing.",
            body, faq, "article", top_cta=form, scripts='<script src="/demo.js?v=10" defer></script>\n',
            extra_ld={"@type": "WebPage", "name": "Free AI tool by ToolMatch", "url": BASE + "/en/try-ai-free/", "inLanguage": "en", "isAccessibleForFree": True})

def website():
    faq = [("What does Website Self-Serve cost?", "$179 per year excl. sales tax/VAT, paid in one go. Prefer monthly? That's $19 per month, cancel any month. Your site is live on your own domain, with a working contact form, submitted to Google and changes via chat."),
           ("Can my website be in English?", "Yes. We build your site in English, or in several languages with a language switch. Choose Website Complete and we write and check all the copy in the languages you need."),
           ("Can I use my own logo and photos?", "Yes. With Website Self-Serve we put your own logo, colors and photos on the site. If you already have a website, we use the real photos from it. No logo yet? Then we make a simple word logo."),
           ("What if I don't have time to finish it myself?", "Choose Website Complete for $49 per month. We write and check all the copy, add your photos and projects and put the site live within 5 working days. Hosting and maintenance are included, so you can cancel your old web hosting and save. You keep your domain and email. No setup fee, cancel any month. Pay for a year and you get 3 months free."),
           ("Can I add an AI chatbot or integration later?", "Yes. With Website + AI ($79 per month) the AI assistant and a quote tool are included; add the AI phone assistant with Website + AI + phone ($149 per month). With Website Self-Serve an AI chatbot or quote tool can be added for $29 per month. For the chatbot that is a website discount: the standalone AI assistant is $49 per month. Integrations with your own systems, such as your calendar or accounting, are custom-built from the Pro plan up."),
           ("How soon will my website be live?", "Website Self-Serve is usually live within a few days after you send your details. With Website Complete we write everything and put the site live within 5 working days.")]
    body = """  <h2>How it works</h2><ol class="stappen"><li><strong>Tell us about your business.</strong> Send the address of your current website, or a few lines about what you do, for whom and where.</li><li><strong>We build your site.</strong> A homepage with a strong headline, your services, examples of your work and a clear button at the top. In English or several languages.</li><li><strong>You check it.</strong> You get a preview link. Changes are made via chat or email.</li><li><strong>Live on your domain.</strong> With a working contact form, submitted to Google and found on mobile and desktop.</li></ol>
  <div class="pcta"><a class="btn" href="#live">Get your website</a><a class="btn ghost" href="#website-pricing">See pricing</a></div>
  <h2 id="website-pricing">Pricing</h2><div class="plans"><div class="plan"><h3>Website Self-Serve</h3><div class="price">$179 <small>per year</small></div><div class="mo">or $19 per month</div><ul><li>Live on your own domain</li><li>Your own logo, colors and photos</li><li>Working contact form</li><li>Submitted to Google</li><li>Changes via chat</li></ul><a class="btn ghost" href="#live" data-pakket="Website Self-Serve per year">Choose Self-Serve</a></div><div class="plan"><h3>We do it all</h3><div class="price"><small>from</small> $49 <small>per month</small></div><div class="mo">Website and AI in one plan, hosting included</div><ul><li>We write all the copy</li><li>English or several languages</li><li>With AI assistant from $79 per month</li><li>Cancel your old web hosting and save</li></ul><a class="btn ghost" href="#plans-done">See the plans</a></div><div class="plan"><h3>AI add-ons</h3><div class="price">$29 <small>per month</small></div><div class="mo">per tool, with Self-Serve</div><ul><li>AI assistant (chatbot) with your own copy (standalone $49)</li><li>Quote or valuation tool</li><li>AI phone assistant $99.95 per month</li></ul><a class="btn ghost" href="/en/#request">Ask about add-ons</a></div></div><p>In US dollars, excl. sales tax/VAT. Self-Serve monthly: $19 per month, cancel any month.</p>
  <h2 id="plans-done">Website and AI in one plan</h2><p>We finish your site with your own copy and photos and put it live. Hosting and maintenance are included, so you can cancel your old web hosting. You keep your domain and email. With AI added, your site helps visitors in the evening and on weekends too.</p><div class="plans"><div class="plan"><h3>Website</h3><div class="price">$49 <small>per month</small></div><div class="mo">or $490 per year</div><ul><li>We write all the copy</li><li>Your photos and projects included</li><li>Hosting and maintenance included</li><li>Live in 5 working days</li></ul><a class="btn ghost" href="#live" data-pakket="Website Complete">Choose Website</a></div><div class="plan hot"><span class="pill">Recommended</span><h3>Website + AI</h3><div class="price">$79 <small>per month</small></div><div class="mo">or $790 per year</div><ul><li>Everything in Website</li><li>AI assistant that answers your visitors</li><li>Quote or valuation tool</li><li>Separately $107 per month</li></ul><a class="btn" href="#live" data-pakket="Website + AI">Choose Website + AI</a></div><div class="plan"><h3>Website + AI + phone</h3><div class="price">$149 <small>per month</small></div><div class="mo">or $1,490 per year</div><ul><li>Everything in Website + AI</li><li>AI phone assistant that answers when you can't</li><li>300 call minutes per month</li><li>Separately $206.95 per month</li></ul><a class="btn ghost" href="#live" data-pakket="Website + AI + phone">Choose with phone</a></div></div><p>In US dollars, excl. sales tax/VAT. Nothing upfront, cancel any month. Pay yearly and you pay for 10 months. Payment is by automatic direct debit or card after your first payment.</p>
  <h2>Who is it for?</h2><p>Businesses anywhere that want a clean, fast website without a big agency budget: contractors, real estate agents, salons, auto shops, cleaning companies and consultants. Also useful if you serve customers in more than one language.</p>
  <h2>Make your site smarter with an AI tool</h2><p>Your new site can do more than look good. Add a tool that helps visitors straight away, even in the evening and on weekends.</p><ul><li><strong>AI chatbot.</strong> Answers visitors' questions using the text on your own site, in the visitor's language.</li><li><strong>Quote or valuation tool.</strong> Visitors get an instant estimate, you get a warm lead in your inbox.</li><li><strong>Integrations.</strong> Your site talks to your calendar, accounting or CRM. See <a href="/en/ai-tool-pricing/">pricing for custom tools</a>.</li></ul>
  <h2 id="live">Get your website live</h2><p>Leave your details. We'll get back to you within one working day.</p>
  <form class="formbox" id="form" novalidate>
    <div class="grid2">
      <div class="f"><label for="naam">Name *</label><input id="naam" name="naam" required autocomplete="name"></div>
      <div class="f"><label for="bedrijf">Company *</label><input id="bedrijf" name="bedrijf" required autocomplete="organization"></div>
      <div class="f"><label for="email">Email *</label><input id="email" name="email" type="email" required autocomplete="email"></div>
      <div class="f"><label for="tel">Phone</label><input id="tel" name="telefoon" type="tel" autocomplete="tel"></div>
      <div class="f"><label for="pakket">Choice</label><select id="pakket" name="pakket"><option>Website Self-Serve per year</option><option>Website Self-Serve per month</option><option>Website Complete</option><option>Website + AI</option><option>Website + AI + phone</option></select></div>
      <div class="f"><label for="software">Current website or desired domain</label><input id="software" name="software" placeholder="E.g. www.yourbusiness.com"></div>
    </div>
    <input type="hidden" name="branche" value="Website (EN)">
    <div class="f"><label for="taak">What should your website do? *</label><textarea id="taak" name="taak" required placeholder="E.g. a site for my cleaning company, with a quote form"></textarea></div>
    <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
    <div class="f chk"><input id="ok" type="checkbox" required><label for="ok" style="margin:0">I agree to the <a href="/privacy.html">privacy statement</a></label></div>
    <button class="btn" type="submit">Send</button>
    <p class="msg" id="msg" role="status"></p>
  </form>"""
    article("/en/website-builder/", "Website", "Website builder for small business, free example | ToolMatch",
            "A professional business website built with AI, in English or several languages. Live on your own domain from $179 per year, or done for you for $49 per month.",
            "Website builder for small business with a free example",
            "We build a complete website for your business in English or several languages, with copy for your industry and the real photos from your current site. Live on your own domain with Website Self-Serve for $179 per year, or let us do everything for $49 per month.",
            body, faq, "article", top_cta='<div class="pcta"><a class="btn" href="#live">Get your website</a><a class="btn ghost" href="#website-pricing">See pricing</a></div>',
            extra_ld={"@type": "Service", "serviceType": "Business website", "provider": {"@type": "Organization", "name": "ToolMatch", "url": BASE + "/en/"}, "areaServed": "Worldwide", "offers": [{"@type": "Offer", "name": "Website Self-Serve per year", "price": "179", "priceCurrency": "USD"}, {"@type": "Offer", "name": "Website Self-Serve per month", "price": "19", "priceCurrency": "USD"}, {"@type": "Offer", "name": "Website Complete per month", "price": "49", "priceCurrency": "USD"}, {"@type": "Offer", "name": "Website + AI per month", "price": "79", "priceCurrency": "USD"}, {"@type": "Offer", "name": "Website + AI + phone per month", "price": "149", "priceCurrency": "USD"}]})

# ---------------- AI ASSISTANT ----------------
def assistant():
    path = "/en/assistant/"
    q3 = "'" * 3
    src = open("scripts/pagina_assistent.py").read()
    css = src[src.index("CSS = " + q3) + 9:]
    css = css[:css.index(q3)]
    faq = [("How quickly is the assistant live on my site?", "You can try it right away: enter your website address and within a minute you can ask questions. After ordering you paste one line of code into your site and it's live."),
           ("Does the assistant make up answers?", "No. It only uses what's on your own website. Amounts, times, phone numbers and addresses that aren't literally on your site are left out. If it doesn't know something, it asks the visitor to leave their details."),
           ("How much does the AI assistant cost?", "Basic is $49, Plus $89 and Premium $129 per month, excl. sales tax/VAT. Pay yearly and you pay for 10 months: $490, $890 or $1,290. With a yearly plan the first month is free. Customers in the EU pay the same amounts in euros, customers in the UK pay £39, £69 or £99 per month."),
           ("Can I cancel?", "Yes. You can cancel a monthly plan any month. With a yearly plan you can cancel free of charge during the free first month. After that it runs per year."),
           ("Does it work with my website?", "Yes, with any website where you can paste a line of code: WordPress, WooCommerce, Shopify, Wix, Squarespace, Webflow and custom sites."),
           ("What happens when a question can't be answered?", "The assistant says so honestly and the visitor can leave their name and contact details. You get them by email straight away, and the question shows up in your weekly email so you can add the answer."),
           ("How is it different from Chatbase?", "Chatbase is a strong platform to configure yourself. Our assistant reads your site by itself, never makes up prices and emails you the questions it couldn't answer every week. <a href=\"/en/assistant/chatbase-alternative/\">See the comparison</a>."),
           ("How is it different from Tidio?", "Tidio is strong at live chat with a shared inbox and has a free plan. Its Starter plan is $390 per year for 50 conversations a month; our Basic is $490 per year for 500 conversations, without setup. <a href=\"/en/assistant/tidio-alternative/\">See the comparison</a>."),
           ("Which languages does it speak?", "It answers in the language the visitor writes in, such as English, Spanish, German or French, using the information on your site."),
           ("What happens to the conversations?", "You can read them back in your portal. They are stored in the EU and deleted after 12 months. We don't use them to train AI models.")]
    demo = """<div class="as-tool" id="probeer">
<form id="as-form" novalidate>
<label for="as-url">Your website address</label>
<div class="as-rij"><input id="as-url" name="url" type="text" inputmode="url" autocomplete="url" placeholder="yourbusiness.com" required><button class="btn" type="submit">Build my assistant</button></div>
<p class="as-klein">Free to try, no account needed. We only read public pages of your site.</p>
<p class="as-msg" id="as-msg" role="alert" hidden></p>
</form>
<div class="as-voort" id="as-voort" hidden><div class="bar"><i id="as-balk"></i></div><p id="as-vtekst">Reading your website…</p></div>
<p class="as-weer" id="as-weer" hidden>You built an assistant here before. <button type="button">See it again</button></p>
</div>
<section class="as-vb" id="as-voorbeeld" hidden aria-label="Your assistant">
<h2>Here's the assistant on <span data-as-naam></span></h2>
<p>Ask a question at the bottom right, just like a customer would. The assistant only answers with what's on your own website.</p>
<div class="as-browser"><div class="bk"><i></i><i></i><i></i><span id="as-adres"></span></div><iframe id="as-frame" title="Your website" loading="lazy" referrerpolicy="no-referrer" sandbox="allow-same-origin allow-scripts" hidden></iframe><div class="as-geen" id="as-geenframe" hidden>Your website can't be shown here, but the assistant works fine. Ask your question at the bottom right.</div></div>
<p class="as-vstand" id="as-vstand"></p>
<div class="pcta"><a class="btn" href="#order">Put it on my site</a></div>
</section>"""
    plans = """<div class="as-plans">
<div class="as-plan"><h3>Basic</h3><div class="p">$41<small> /mo</small></div><p class="j">$490 per year, or $49 per month</p><ul><li>500 conversations per month</li><li>Up to 50 pages read</li><li>Leads by email</li><li>Weekly email with open questions</li></ul><a class="btn ghost" href="#order" data-kies="basis">Choose Basic</a></div>
<div class="as-plan hot"><span class="pill">Recommended</span><h3>Plus</h3><div class="p">$74<small> /mo</small></div><p class="j">$890 per year, or $89 per month</p><ul><li>1,500 conversations per month</li><li>Set fixed answers</li><li>Monthly report with time saved</li><li>Everything in Basic</li></ul><a class="btn" href="#order" data-kies="plus">Choose Plus</a></div>
<div class="as-plan"><h3>Premium</h3><div class="p">$108<small> /mo</small></div><p class="j">$1,290 per year, or $129 per month</p><ul><li>4,000 conversations per month</li><li>No ToolMatch branding</li><li>Priority support</li><li>Everything in Plus</li></ul><a class="btn ghost" href="#order" data-kies="pro">Choose Premium</a></div>
</div>
<p class="as-klein">Monthly amounts when paid yearly, in US dollars, excl. sales tax/VAT. EU customers pay in euros, UK customers in pounds. With a yearly plan the first month is free and you can cancel free of charge during that month.</p>"""
    order = """<section class="as-bestel" id="order">
<h2>Put the assistant on your site</h2>
<form id="as-bestel-form">
<fieldset><legend>Plan</legend><div class="as-keus">
<label><input type="radio" name="pakket" value="basis"><span>Basic</span></label>
<label><input type="radio" name="pakket" value="plus" checked><span>Plus</span></label>
<label><input type="radio" name="pakket" value="pro"><span>Premium</span></label></div></fieldset>
<fieldset><legend>Billing</legend><div class="as-keus">
<label><input type="radio" name="periode" value="jaar" checked><span>Yearly, first month free</span></label>
<label><input type="radio" name="periode" value="maand"><span>Monthly</span></label></div></fieldset>
<div class="as-velden">
<input name="bedrijf" required autocomplete="organization" placeholder="Company name" aria-label="Company name">
<input name="naam" required autocomplete="name" placeholder="Your name" aria-label="Your name">
<input name="email" type="email" required autocomplete="email" placeholder="Email address" aria-label="Email address">
<input name="telefoon" type="tel" autocomplete="tel" placeholder="Phone (optional)" aria-label="Phone">
<input name="straat" required autocomplete="street-address" placeholder="Street address" aria-label="Street address">
<input name="postcode" required autocomplete="postal-code" placeholder="ZIP / postal code" aria-label="ZIP or postal code">
<input name="plaats" required autocomplete="address-level2" placeholder="City" aria-label="City">
<select name="land" required autocomplete="country" aria-label="Country"><option value="US" selected>United States</option></select>
<input name="btwnr" data-btw hidden autocomplete="off" placeholder="EU VAT number (for reverse charge)" aria-label="EU VAT number">
<input name="site" hidden autocomplete="url" placeholder="Your website, e.g. yourbusiness.com" aria-label="Your website">
<input name="via" placeholder="Referred by a customer? (optional)" aria-label="Referred by">
</div>
<p class="as-som" id="as-som"></p>
<label class="as-akk"><input type="checkbox" name="akkoord" required><span>I am ordering for my business or organization and agree to the <a href="/en/terms/" target="_blank">terms and conditions</a> and the <a href="/privacy.html" target="_blank">privacy statement</a>.</span></label>
<button class="btn" type="submit">Order</button>
<p class="as-msg" id="as-bmsg" role="alert"></p>
</form>
</section>"""
    body = """<h2>What does the AI assistant do?</h2>
<p>The assistant sits on your website as a chat window and answers visitors' questions, day and night. Think opening hours, prices, delivery times, returns, availability or how booking works. It only uses what's on your own site.</p>
<ul>
<li><strong>Makes nothing up.</strong> Prices, times and phone numbers are only mentioned if they're literally on your site. If it doesn't know, it says so honestly.</li>
<li><strong>Brings in customers.</strong> If it can't answer a question, the visitor leaves their name and email or phone. You get it in your inbox right away.</li>
<li><strong>Learns every week.</strong> You get a short email with the questions it couldn't answer. Fill in the answer and it knows from then on.</li>
<li><strong>Stays up to date.</strong> Change your site and it reads it again automatically.</li>
<li><strong>In your brand style.</strong> Colors and logo come from your website, and it speaks the visitor's language.</li>
</ul>
<h2>How to put it on your site</h2>
<ol class="stappen">
<li><strong>Enter your website address.</strong> Within a minute you have a working assistant to try out.</li>
<li><strong>Choose a plan.</strong> With a yearly plan the first month is free.</li>
<li><strong>Paste one line of code into your site.</strong> Works with <a href="/en/assistant/wordpress/">WordPress</a> (free plugin), <a href="/en/assistant/shopify/">Shopify</a>, <a href="/en/assistant/wix/">Wix</a>, Squarespace, Webflow and any other system. Can't do it yourself? Send the code to your web developer in one click.</li>
</ol>
<h2>Who is it for?</h2>
<ul>
<li><strong>Online stores:</strong> shipping, returns, sizes and delivery times.</li>
<li><strong>Salons, spas and clinics:</strong> treatments, prices and how to book.</li>
<li><strong>Restaurants, cafés and B&amp;Bs:</strong> opening hours, menu, allergens and reservations.</li>
<li><strong>Service businesses:</strong> real estate, cleaning, landscaping and contractors. Questions turn into leads with a quote request.</li>
<li><strong>Web agencies:</strong> add an assistant to your clients' sites.</li>
</ul>
<h2>Pricing</h2>
""" + plans + """
<h2>Privacy and security</h2>
<p>Conversations are stored in the EU so you can read them back, and deleted automatically after 12 months. Visitors always see that they're chatting with an AI assistant. It doesn't give medical, legal or financial advice. A <a href="/en/data-processing-agreement/">data processing agreement</a> (GDPR) is included with every plan.</p>
"""
    a = author(path)
    graph = [{"@type": "Article", "headline": "AI chatbot for your website, live in 2 minutes", "inLanguage": "en", "datePublished": "2026-12-12", "dateModified": "2026-12-12", "author": {"@type": "Person", "name": a}, "publisher": {"@type": "Organization", "name": "ToolMatch"}, "mainEntityOfPage": BASE + path},
             {"@type": "Service", "name": "AI assistant for your website", "provider": {"@type": "Organization", "name": "ToolMatch", "url": "https://toolmatch.nl/"}, "offers": [{"@type": "Offer", "price": p, "priceCurrency": "USD", "name": n} for n, p in [("Basic", "49"), ("Plus", "89"), ("Premium", "129")]]},
             faq_ld(faq), crumbs_ld(path, "AI assistant")]
    s = head(path, "AI chatbot for your website in 2 minutes | ToolMatch",
             "An AI assistant for your website that answers customer questions with your own info. Enter your web address and try it now. First month free on yearly plans.",
             "article", {"@context": "https://schema.org", "@graph": graph}, extra="\n" + css.strip())
    s += header(path)
    s += f"""<main id="main" class="page">
<article class="doc">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">ToolMatch</a> / <span>AI assistant</span></nav>
  <h1>AI chatbot for your website, live in 2 minutes</h1>
  <p class="byline">By {a} · updated <time datetime="2026-12-12">12 December 2026</time></p>
  <p class="answer">Enter your website address and within a minute you'll see an AI assistant that answers your customers' questions. With your own information, in your brand style, and it never makes things up.</p>
{demo}
{body}
{order}
  <h2>Frequently asked questions</h2>
  {faq_html(faq)}
  <div class="endcta">
    <h2>Try it with your own website</h2>
    <p>Within a minute you'll see what the assistant tells your customers. Free, no account needed.</p>
    <div class="pcta"><a class="btn" href="#probeer">Build my assistant</a><a class="btn ghost" href="#order">Order now</a></div>
  </div>
  <nav class="meer" aria-label="More topics"><h2>Read more</h2><ul><li><a href="/en/">Custom AI tools</a></li><li><a href="/en/ai-tool-pricing/">Pricing</a></li><li><a href="/en/website-builder/">Website with AI</a></li></ul></nav>
</article>
</main>
"""
    s += FOOT + '<script src="/app.js?v=20261214" defer></script>\n<script src="/assistent/maak.js?v=7" defer></script>\n</body>\n</html>\n'
    write(path, s)

home(); pricing(); demo(); website(); assistant()

# ---------------- SEO-dienstpagina's EN (12-12) ----------------
def svc(path, crumb, title, desc, h1, answer, body, faq, service_type, offers, **kw):
    ld = {"@type": "Service", "serviceType": service_type, "provider": {"@type": "Organization", "name": "ToolMatch", "url": BASE + "/en/"}, "areaServed": "Worldwide",
          "offers": [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "USD"} for n, p in offers]}
    article(path, crumb, title, desc, h1, answer, body, faq, "article", extra_ld=ld, **kw,
            top_cta='<div class="pcta"><a class="btn" href="/en/#request">Request a free demo</a><a class="btn ghost" href="/en/try-ai-free/">Try the free AI tool</a></div>')

STEPS_EN = """<h2>From free demo to live in four steps</h2><ol class="stappen"><li><strong>Free demo.</strong> Send a few examples of your own work. Within 48 hours you see the tool working on your situation.</li><li><strong>Fixed price.</strong> Happy with the demo? You get a fixed price and pay nothing upfront: the monthly fee starts once the tool is live.</li><li><strong>Live.</strong> Start is live within 5 working days, Pro within 10. The AI account is in your name.</li><li><strong>Fine-tuning.</strong> Two rounds of changes are included. After that the monthly fee keeps the tool up to date.</li></ol>"""

def chatbot():
    faq = [("How much does an AI chatbot for a small business cost?", "Ready-made: the <a href=\"/en/assistant/\">AI assistant</a> from $49 per month, set up in a minute from your website. Custom: Pro at $249 per month, with integrations and your own workflow. Prices exclude tax."),
           ("What does a business chatbot cost in the first year?", "With ToolMatch, $490 for the AI assistant with yearly billing or $588 paid monthly, with no setup fee. A custom chatbot with integrations costs $2,988 in the first year. Prices exclude tax."),
            ("Where does the chatbot get its answers?", "Only from your own content: your website, price list, terms and FAQs. If the answer isn't there, it says so and refers the visitor to you or your team."),
           ("Will the chatbot make up prices?", "No. It only quotes prices that are in your own information. If a price is missing, it offers to have someone get back to the visitor."),
           ("Does it work on any website?", "Yes. You add one line of code, or we do it for you. It works with WordPress, Shopify, Wix, Squarespace, Webflow and custom sites."),
           ("Can it answer in my customers' language?", "Yes. The chatbot replies in the language the visitor writes in, using the same information you provided."),
           ("Do visitors know they are talking to AI?", "Yes. That is required in many countries and simply fairer. The chatbot introduces itself as a digital assistant and always offers a way to reach a person.")]
    body = """  <h2>What is the difference with a standard chatbot?</h2><p>Old-style chatbots follow a fixed script with buttons. As soon as a visitor asks something slightly different, they get stuck. An AI chatbot understands the question in plain language and answers with your own information, the way a well-informed colleague would.</p>
  <h2>Ready-made assistant or custom chatbot?</h2><div class="tabel"><table><thead><tr><th></th><th>AI assistant</th><th>Custom chatbot (Pro)</th></tr></thead><tbody><tr><td>Set-up</td><td>Enter your web address, live in minutes</td><td>Built with you in 10 working days</td></tr><tr><td>Knowledge</td><td>Your website, refreshed automatically</td><td>Website, documents, price lists and internal knowledge</td></tr><tr><td>Integrations</td><td>Leads by email</td><td>Booking system, CRM, order status and more</td></tr><tr><td>Price</td><td>From $49 per month</td><td>$249 per month</td></tr></tbody></table></div><p>Most businesses start with the <a href="/en/assistant/">AI assistant</a>. Need integrations or several tasks? Then a custom chatbot fits better.</p>
  <h2>What does an AI chatbot cost in the first year?</h2><p>Some providers charge per message, others per conversation or a fixed fee. This is what you pay in the first year with yearly billing, based on the prices on the providers' websites on 22 December 2026.</p><div class="tabel"><table><thead><tr><th>Provider</th><th>Set-up</th><th>First year</th><th>Good to know</th></tr></thead><tbody><tr><td>Chatbase Hobby</td><td>Do it yourself</td><td>$384</td><td>700 message credits a month. Removing their branding is $99 a month extra</td></tr><tr><td>Tidio Starter</td><td>Do it yourself</td><td>$390</td><td>50 conversations a month, with live chat and a shared inbox</td></tr><tr><td><strong>ToolMatch assistant</strong></td><td>Reads your site itself</td><td><strong>$490</strong>, or $588 paid monthly</td><td>500 conversations a month. First month free with yearly billing</td></tr><tr><td>Chatbase Basic</td><td>Do it yourself</td><td>$1,440</td><td>4,000 message credits a month, with a helpdesk inbox</td></tr><tr><td><strong>ToolMatch custom chatbot</strong></td><td>Built for you, no setup fee</td><td><strong>$2,988</strong></td><td>With integrations, plus the AI usage on your own account</td></tr></tbody></table></div><p>With only a few conversations a month, or if you want live chat with your team, Tidio is a good place to start. If you like to configure everything yourself, look at Chatbase. Want an assistant that fills itself with your website and has room for 500 conversations? Then the <a href="/en/assistant/">AI assistant</a> costs less per conversation.</p>
  <h2>Who is an AI chatbot right for?</h2><ul><li><strong>Webshops</strong> with many questions about delivery, returns and sizes.</li><li><strong>Appointment businesses</strong> such as salons, clinics and garages that answer the same price and availability questions every day.</li><li><strong>Service businesses</strong> such as cleaners, contractors and agencies that want warm leads, also at night.</li><li><strong>Hospitality</strong> with questions about opening hours, groups and dietary needs.</li></ul>
  <h2>How much time does it save?</h2><p>Say you get 40 questions a week through your site, email and chat, and half of them are the same questions about price, delivery or how you work. If the chatbot handles those, you save around 3 hours a week. And visitors get an answer in the evening and on weekends too.</p>
""" + try_box("chatbot", "prices, opening hours and delivery") + """""" + STEPS_EN
    svc("/en/ai-chatbot-for-business/", "AI chatbot", "Custom AI chatbot for small business: cost",
        "Get an AI chatbot for your business website that answers with your own information. Ready-made from $49 per month or custom from $249 per month. Free demo.",
        "A custom AI chatbot for your small business",
        "An AI chatbot answers your visitors' questions with your own information, day and night, and passes leads on to you. With ToolMatch you choose a ready-made assistant from $49 per month or a custom chatbot with integrations for $249 per month.",
        body, faq, "AI chatbot development", [("AI assistant Basic", "49"), ("Custom chatbot Pro", "1895")])

def quotes():
    faq = [("Will the AI make up prices?", "No. The tool calculates only with your own price list, hourly rate and materials. If a price is missing, it writes [fill in price] so you see at once what's left."),
           ("Do I need new quoting software?", "No. The tool writes the quote as a PDF in your house style or prepares it in the software you already use, for example QuickBooks, Xero or your CRM, if it has an integration."),
           ("Can I still edit the quote?", "Yes. The tool makes a draft. You read it, change what you want and send it yourself."),
           ("Can I dictate a quote on my phone?", "Yes. Speak or type a few lines after a site visit. The tool turns it into a neat quote with line items, terms and your prices."),
           ("What does a quote tool cost?", "Start: $99 per month. Integration with your accounting or CRM: Pro, $249 per month. Prices exclude tax."),
           ("How soon will it be live?", "A Start tool is live within 5 working days after you approve the demo.")]
    body = """  <h2>How does writing quotes with AI work?</h2><ol class="stappen"><li><strong>Your notes in.</strong> Type or dictate the job: customer, work, hours, materials.</li><li><strong>Draft quote out.</strong> Within seconds you get a quote with line items, your prices, terms and a friendly closing.</li><li><strong>Check and send.</strong> You read it, adjust if needed and send it from your own email or software.</li></ol>
  <h2>Who is it for?</h2><p>Any business that writes the same kind of quote over and over: installers, contractors, cleaning companies, landscapers, painters, movers, event caterers and agencies. The more quotes you write, the faster it pays off.</p>
  <h2>How much time does it save?</h2><p>Say you write 8 quotes a week and each one takes 45 minutes. With the tool you check a draft in about 10 minutes. That saves almost 5 hours a week, over 200 hours a year. And because you reply faster, you win more jobs.</p>
  <div class="tabel"><table><thead><tr><th>Industry</th><th>Example</th></tr></thead><tbody><tr><td>HVAC and plumbing</td><td>Heat pump or boiler replacement from site visit notes</td></tr><tr><td>Construction</td><td>Renovation quote or change order with materials and labor</td></tr><tr><td>Cleaning</td><td>Office cleaning per square foot and frequency</td></tr><tr><td>Events</td><td>Catering quote with menu and price per person</td></tr><tr><td>Agencies</td><td>Project proposal with phases and fixed fee</td></tr></tbody></table></div>
""" + STEPS_EN
    svc("/en/automate-quotes-with-ai/", "Quotes", "Automate quotes with AI: notes to quote | ToolMatch",
        "Turn job notes into a professional quote with your own prices in minutes. Custom AI quote tool from $99 per month. Try it free, no account needed.",
        "Automate your quotes with AI",
        "With an AI quote tool you turn loose notes into a professional quote with your own prices, terms and house style in a few minutes. You check and send it yourself. A custom quote tool from ToolMatch costs $99 per month.",
        body, faq, "AI quote automation", [("Start", "895"), ("Pro", "1895")])

def support():
    faq = [("Does it work with Gmail and Outlook?", "Yes. The tool prepares draft replies in your own inbox. You or your team read them and press send."),
           ("Can it look up order status?", "Yes, with Pro we connect the tool to your shop or system, for example Shopify or WooCommerce, so the right status and tracking link go into the draft."),
           ("What happens to my customers' data?", "The AI account is in your name and you get a data processing agreement. The tool only receives what it needs to write the reply."),
           ("Won't the replies sound robotic?", "No. We train the tool on your own replies, so it writes in your tone. You can always adjust a draft before sending."),
           ("What if a customer is angry?", "The tool writes a calm, personal draft and flags the message, so you read it yourself before anything goes out."),
           ("What does it cost?", "Draft replies for one inbox: Start, $99 per month. A chatbot or integration: Pro, $249 per month. Only a chatbot on your site? The <a href=\"/en/assistant/\">AI assistant</a> starts at $49 per month.")]
    body = """  <h2>Which questions can AI answer?</h2><ul><li><strong>Where is my order?</strong> With the status and tracking link from your system.</li><li><strong>Returns and exchanges.</strong> According to your own return policy.</li><li><strong>Prices, availability and opening hours.</strong> From your own information.</li><li><strong>Booking and rescheduling.</strong> With a link to your booking page.</li><li><strong>Complaints.</strong> A careful draft that you always check yourself.</li></ul>
  <h2>Draft replies or a chatbot?</h2><p>Draft replies help your team answer email faster without losing control: every reply is checked by a person. A chatbot answers visitors on your website directly, day and night. Many businesses start with one and add the other later.</p>
  <h2>How much time does it save?</h2><p>Say you get 50 customer emails a week and each reply takes 6 minutes. With a draft ready, you spend about 2 minutes reading and sending. That saves over 3 hours a week, around 170 hours a year.</p>
""" + try_box("support", "delivery, returns and opening hours") + """""" + STEPS_EN
    svc("/en/automate-customer-service-with-ai/", "Customer service", "AI customer service for small business | ToolMatch",
        "Answer customer emails faster with AI drafts in your own tone, or add a chatbot to your site. Custom from $99 per month, ready-made assistant from $49/month.",
        "AI customer service for small business",
        "AI writes draft replies to customer emails in your own tone, with the right order status and your own policies. You check and send. A custom customer service tool from ToolMatch costs $99 per month; a chatbot on your site starts at $49 per month.",
        body, faq, "AI customer service automation", [("Start", "895"), ("Pro", "1895"), ("AI assistant Basic", "49")])

def agent():
    # 15-12-2026 nachtrun: EN-tegenhanger van /ai-agent-laten-maken/ (prijzen = /en/ai-tool-pricing/)
    faq = [("What does it cost to have an AI agent built?", "An agent that combines several steps and systems falls under Ultra: from $590 per month. A simple agent for one task with one integration fits in Pro: $249 per month. Prices exclude tax. After the free demo you get a fixed price."),
           ("Which systems can an agent use?", "Anything with an integration (API), such as Gmail, Outlook, QuickBooks, Xero, Shopify or your calendar. In the demo we check what works with your systems."),
           ("Can an agent make mistakes?", "Yes, which is why it asks you to approve important steps first. When it is unsure, it asks a question instead of guessing."),
           ("How long does it take to build?", "An Ultra agent is usually live within 3 to 6 weeks, after a free demo."),
           ("What is a good first project for an AI agent?", "A task that comes back often, follows fixed steps and takes a lot of time now. For example handling requests, checking invoices or chasing missing documents."),
           ("Is it safe for my customers' data?", "Yes. You get a data processing agreement and the AI account is in your name, so you can see what happens. The tool only receives the data it needs for the task.")]
    body = """  <h2>What is the difference between a chatbot and an AI agent?</h2><p>A chatbot answers questions. An AI agent also does something with the answer. It can look in your inbox, calendar or accounts and take the next step there.</p><ul><li><strong>Handle email.</strong> Read incoming requests, sort them and prepare a draft reply.</li><li><strong>Copy data.</strong> Enter an order, receipt or form into your software, without typos.</li><li><strong>Follow up.</strong> Send a reminder when a customer has not replied to a quote after a week.</li><li><strong>Report.</strong> Every Monday a short overview of what came in and what is still open.</li></ul>
  <h2>Is an AI agent safe?</h2><p>An agent only does what was agreed in advance. Anything that leaves your business, such as an email or a payment, waits for your approval. The agent works through an AI account in your name, and we don't store customer data outside your own systems.</p><p>We don't build high-risk tasks, such as screening job applicants or assessing credit applications.</p>
  <h2>Chatbot, Pro or Ultra?</h2><div class="tabel"><table><thead><tr><th></th><th>What it does</th><th>Price</th></tr></thead><tbody><tr><td><a href="/en/assistant/">AI assistant</a></td><td>Answers visitors on your website</td><td>From $49 per month</td></tr><tr><td>Pro</td><td>One task with one integration</td><td>$249 per month</td></tr><tr><td>Ultra</td><td>An agent across several steps and systems</td><td>From $590 per month</td></tr></tbody></table></div><p>All costs are explained on the <a href="/en/ai-tool-pricing/">pricing page</a>.</p>
  <h2>How much time does it save?</h2><p>Say your team spends 6 hours a week on recurring work that always follows the same steps, such as reading a request, looking up data and preparing a reply. An agent that prepares those steps leaves about 2 hours of checking. That is 200 hours a year.</p>
""" + STEPS_EN
    svc("/en/ai-agent-for-business/", "AI agent", "AI agent for your business: fixed price | ToolMatch",
        "Have an AI agent built that carries out tasks: sorting email, copying data, preparing quotes. Fixed price from $249 per month, free demo first.",
        "An AI agent for your business: a digital colleague for routine work",
        "An AI agent doesn't just write text, it also carries out steps: reading an email, looking up data in your system, preparing a quote and creating a task. At ToolMatch we build an agent for one clear process, at a fixed price and always with a person who has the final say.",
        body, faq, "AI agent development", [("Pro", "1895"), ("Ultra", "4950")], d="2026-12-15", dl="15 December 2026")

# ---------------- ABOUT + CONTACT (14-12-2026, Dave: for trust) ----------------
ORG = {"@type": "ProfessionalService", "name": "ToolMatch", "url": BASE + "/en/", "email": "info@toolmatch.nl", "areaServed": "Worldwide", "address": {"@type": "PostalAddress", "addressCountry": "NL"}, "parentOrganization": {"@type": "Organization", "name": "Matchcheck"}}

def plain_page(path, crumb, title, desc, ldtype, body, faq, d="2026-12-14"):
    ld = {"@context": "https://schema.org", "@graph": [{"@type": ldtype, "name": title.split(" | ")[0], "url": BASE + path, "description": desc, "inLanguage": "en", "dateModified": d, "about": ORG}, faq_ld(faq), crumbs_ld(path, crumb)]}
    s = head(path, title, desc, "website", ld)
    s += header(path)
    s += f"""<main id="main" class="page">
<article class="doc over">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">ToolMatch</a> / <span>{crumb}</span></nav>
{body}
  <h2>Frequently asked questions</h2>
  {faq_html(faq)}
</article>
</main>
"""
    s += FOOT + '<script src="/app.js?v=20261214" defer></script>\n</body>\n</html>\n'
    write(path, s)

def about():
    faq = [("Who is behind ToolMatch?", "ToolMatch is a trade name of Matchcheck, a business registered with the Dutch Chamber of Commerce (KvK) under 42213411. You deal with Dave, from the first email to delivery and support."),
           ("Where are you based?", "In the Netherlands. We work fully online, so the demo, delivery and support all happen remotely, wherever your business is."),
           ("Which AI models do you use?", "Proven models from the large providers. We pick the model that fits the task and test it with your own examples before the tool goes live."),
           ("Who owns the tool and the data?", "You do. The AI account is in your name, data is stored in the EU and you get a data processing agreement."),
           ("How do I get in touch?", "Email <a href=\"mailto:info@toolmatch.nl\">info@toolmatch.nl</a> or use the <a href=\"/en/contact/\">contact form</a>. You get a reply from a person within one working day.")]
    body = """  <h1>We build AI tools that simply work.</h1>
  <p class="answer">ToolMatch is a small business from the Netherlands that helps small businesses with AI. No advisory reports or workshops, but one tool that takes over one task: quotes, customer questions, property listings or receipts.</p>
  <div class="pcta"><a class="btn" href="/en/#request">Request a free demo</a><a class="btn ghost" href="/en/contact/">Contact</a></div>
  <h2>Why we do this</h2>
  <p>Many business owners hear about AI every day, but don't know where to start. Large agencies start at $5,000 and an eighty-page plan. We start with the task you like least and show within 48 hours whether AI can take it over.</p>
  <h2>How we work</h2>
  <p>You email with the same person every time: Dave. No account manager and no call center. We build with proven AI models and test every tool with your own examples before it goes live.</p>
  <ol class="afspraken">
    <li><h3>Demo first, for free</h3><p>A working demo with your examples within 48 hours. Not a good fit? Then it ends there.</p></li>
    <li><h3>Fixed price</h3><p>After the demo, one price for what is in the quote.</p></li>
    <li><h3>Pay once it is live</h3><p>Nothing upfront. The monthly fee starts once the tool is live and working.</p></li>
    <li><h3>Everything in your name</h3><p>AI account in your name, data stored in the EU, with a data processing agreement.</p></li>
  </ol>
  <h2>What we stand for</h2>
  <ul>
    <li>Show first, invoice later.</li>
    <li>People decide. The tool makes drafts, you or your team send them.</li>
    <li>Honest with your customers: they always see that they are talking to AI.</li>
  </ul>
  <h2>What we don't do</h2>
  <p>No tools for job applications, credit decisions, or medical, legal or financial advice. Those belong with a person.</p>
  <h2>Working with businesses abroad</h2>
  <p>Everything happens online, in English. Prices are in US dollars. Business customers in the EU are invoiced with VAT reverse-charged, customers outside the EU without Dutch VAT. Your tool can write in the language you and your customers need.</p>
  <h2>Company details</h2>
  <p>ToolMatch is a trade name of Matchcheck, registered with the Dutch Chamber of Commerce (KvK) under 42213411. Based in the Netherlands. Email: <a class="mail" href="mailto:info@toolmatch.nl">info@toolmatch.nl</a>.</p>
  <div class="endcta">
    <h2>Want to see what it does?</h2>
    <p>A working demo with your own example within 48 hours. Free and without obligation.</p>
    <div class="pcta"><a class="btn" href="/en/#request">Request a free demo</a><a class="btn ghost" href="/en/contact/">Contact</a></div>
  </div>"""
    plain_page("/en/about/", "About", "About us: custom AI tools for small businesses | ToolMatch",
               "ToolMatch builds custom AI tools for small businesses: one tool for one task, a free demo first, a fixed price. From the Netherlands, working worldwide.",
               "AboutPage", body, faq)

def contact():
    faq = [("How fast do you reply?", "Within one working day, from a person, not a bot. A working demo follows within 48 hours."),
           ("What should I include in my message?", "Your business, the task that takes up most of your time and, if you have them, a few examples such as an old quote or a typical customer email. Leave out real customer names."),
           ("Do you work with businesses outside the Netherlands?", "Yes. Everything happens online and in English, with prices in US dollars."),
           ("Is there a phone number?", "We work by email, so you always get a considered answer in writing. Email <a href=\"mailto:info@toolmatch.nl\">info@toolmatch.nl</a>.")]
    body = """  <h1>Just ask.</h1>
  <div class="lp"><div class="lp-l"><p class="answer">Email us at <a class="mail" href="mailto:info@toolmatch.nl">info@toolmatch.nl</a> or use the form. You get a reply within one working day from a person, not a bot.</p>
  
  <ol class="hierna" aria-label="What happens next">
    <li><b>1</b>We read your request and email you within one working day.</li>
    <li><b>2</b>A working demo with your example within 48 hours.</li>
    <li><b>3</b>Happy with it? Then you get a fixed price. Not happy? Then it ends there.</li>
  </ol>
  <p>ToolMatch is a trade name of Matchcheck · KvK 42213411 · Based in the Netherlands. <a href="/en/about/">About us</a></p>
  </div><div class="lp-r"><form class="formbox lpform" id="form" novalidate>
  <p class="lpkop" id="request">Request your free demo</p>
  <div class="f"><label for="naam">Name *</label><input id="naam" name="naam" required autocomplete="name"></div>
  <div class="f"><label for="bedrijf">Company *</label><input id="bedrijf" name="bedrijf" required autocomplete="organization"></div>
  <div class="f"><label for="email">Email *</label><input id="email" name="email" type="email" required autocomplete="email"></div>
  <div class="f"><label for="taak">Which task takes up most of your time? *</label><textarea id="taak" name="taak" required rows="3" placeholder="E.g. typing out quotes from my notes"></textarea></div>
  <input type="hidden" id="branche" name="branche" value="Contact (EN)"><input type="hidden" id="pakket" name="pakket" value="Not sure yet">
  <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
  <div class="f chk"><input id="ok" type="checkbox" required><label for="ok" style="margin:0">I agree to the <a href="/privacy.html">privacy statement</a></label></div>
  <button class="btn" type="submit">Send my request, free</button>
  <p class="zeker">No obligation. Reply within one working day.</p>
  <p class="msg" id="msg" role="status"></p>
</form></div></div>"""
    plain_page("/en/contact/", "Contact", "Contact: questions or a free demo | ToolMatch",
               "Contact ToolMatch: email info@toolmatch.nl or request a free demo with the form. A reply from a person within one working day.",
               "ContactPage", body, faq)


home(); pricing(); demo(); website(); assistant(); chatbot(); quotes(); support(); about(); contact(); agent()
