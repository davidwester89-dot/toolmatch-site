#!/usr/bin/env python3
"""Eén prijspagina (Dave 18-12-2026): /prijzen/ (NL, euro) en /en/pricing/ (EN, dollar).
Alle routes op één plek: zelf starten, website met AI, tool op maat, losse extra's, wat wel/niet inbegrepen.
Header/footer komen uit wat-kost-een-ai-tool (NL) en en/ai-tool-pricing (EN). Draai vanuit repo-root.
LET OP (25-12-2026): niet opnieuw draaien. scripts/een_prijs.py heeft de prijsblokken daarna vervangen; een nieuwe run zet de drie pakketten terug."""
import re, json, os

CSS = """<style>
.pr-hero{margin:8px 0 26px}.pr-hero .answer{font-size:1.12rem}
.pr-cta{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0 6px}
.pr-routes{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:22px 0 10px}
.pr-route{background:#fff;border:1px solid var(--line2,#dfe5e1);border-radius:18px;padding:22px 20px;display:flex;flex-direction:column}
.pr-route.hot{border:2px solid var(--g,#5be07a)}
.pr-route .k{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--g-txt,#1d7a3a);margin:0 0 6px}
.pr-route h3{margin:0 0 6px;font-size:1.2rem}
.pr-route p{margin:0 0 12px;font-size:15px}
.pr-route ul{list-style:none;padding:0;margin:0 0 14px;font-size:15px}
.pr-route li{display:flex;justify-content:space-between;gap:10px;padding:7px 0;border-bottom:1px solid var(--line2,#e6ebe8)}
.pr-route li b{white-space:nowrap}
.pr-route .btn{margin-top:auto;text-align:center}
.pr-tabel{width:100%;border-collapse:collapse;margin:14px 0 6px;font-size:15px;background:#fff;border-radius:14px;overflow:hidden}
.pr-tabel th,.pr-tabel td{text-align:left;padding:11px 12px;border-bottom:1px solid var(--line2,#e6ebe8);vertical-align:top}
.pr-tabel thead th{background:#f1f4f2;font-size:13px;text-transform:uppercase;letter-spacing:.04em}
.pr-tabel tbody th{font-weight:700}
.pr-tabel .grp td{background:#f7f9f8;font-weight:800;font-size:13px;text-transform:uppercase;letter-spacing:.05em;color:var(--g-txt,#1d7a3a)}
.pr-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch}.doc .pr-tabel.smal{min-width:0}
.pr-in{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:14px 0}
.pr-in div{background:#fff;border:1px solid var(--line2,#dfe5e1);border-radius:16px;padding:18px 20px}
.pr-in h3{margin:0 0 8px;font-size:1.05rem}.pr-in ul{margin:0;padding-left:20px}.pr-in li{margin:6px 0}
@media(max-width:860px){.pr-routes,.pr-in{grid-template-columns:1fr}.pr-tabel{font-size:14px}.pr-tabel th,.pr-tabel td{padding:9px 8px}}
</style>"""

NL = dict(
    lang="nl", path="/prijzen/", tpl="wat-kost-een-ai-tool/index.html", alt="/en/pricing/",
    title="Prijzen ToolMatch: alle pakketten op één pagina",
    desc="Alle prijzen van ToolMatch op één pagina: AI-assistent vanaf €49, website met AI vanaf €49, tool op maat vanaf €99 per maand. Wat erbij zit en wat niet.",
    crumb="Prijzen", h1="Prijzen",
    answer="Bij ToolMatch betaal je alleen een maandbedrag. Geen opstartkosten. Kies hoe je wilt beginnen: zelf, met een website waar de AI al in zit, of met een tool op maat die wij voor je bouwen.",
    cta=('<a class="btn" href="/#aanvragen">Vraag een demo aan</a><a class="btn ghost" href="/assistent/#probeer">Probeer zelf op je site</a>'),
    routes=[
      dict(k="Zelf starten", h="Direct online, zonder gesprek", p="Je probeert het meteen op je eigen site en zet het zelf live.",
           rows=[("AI-assistent op je site","€49 p/m"),("Website Zelf","€19 p/m"),("AI-tool bij Website Zelf","+ €29 p/m")],
           btn=("Probeer op mijn site","/assistent/#probeer"), hot=False),
      dict(k="Website met AI", h="Wij maken je site af", p="Met je eigen teksten en foto's, hosting en onderhoud erin. Live in 5 werkdagen.",
           rows=[("Website","€49 p/m"),("Website + AI-assistent en offertetool","€79 p/m"),("Website + AI + telefoonassistent","€149 p/m")],
           btn=("Bekijk de websitepakketten","/website-maken/#pakketten"), hot=True),
      dict(k="Tool op maat", h="Wij bouwen jouw tool", p="Voor offertes, mails, teksten of koppelingen. Eerst een demo met jouw voorbeeld.",
           rows=[("Start: één taak","€99 p/m"),("Pro: koppeling of chatbot op maat","€249 p/m"),("Ultra: meerdere taken","vanaf €590 p/m")],
           btn=("Vraag een demo aan","/#aanvragen"), hot=False),
    ],
    th=("Pakket","Per maand","Per jaar","Wat je krijgt","Live"),
    groups=[
      ("Zelf starten",[
        ("AI-assistent Basis","€49","€490","500 gesprekken per maand, leest je site in","Zelf, in minuten"),
        ("AI-assistent Plus","€89","€890","1.500 gesprekken, vaste antwoorden, maandrapport","Zelf, in minuten"),
        ("AI-assistent Premium","€129","€1.290","4.000 gesprekken, zonder onze vermelding","Zelf, in minuten"),
        ("Website Zelf","€19","€179","Je site op je eigen domein, contactformulier, aangemeld bij Google","Zelf, in de websitemaker"),
      ]),
      ("Website met AI",[
        ("Website","€49","€490","Wij maken je site af, hosting en onderhoud erin","5 werkdagen"),
        ("Website + AI","€79","€790","Plus AI-assistent en offerte- of waardebepalingstool","5 werkdagen"),
        ("Website + AI + telefoon","€149","€1.490","Plus telefoonassistent met 300 belminuten per maand","5 werkdagen"),
      ]),
      ("Tool op maat",[
        ("Start","€99","€990","Eén tool voor één taak, 2 correctierondes","5 werkdagen"),
        ("Pro","€249","€2.490","Chatbot die in je systemen kijkt of koppeling met 1 pakket, 2 correctierondes","10 werkdagen"),
        ("Ultra","vanaf €590","vanaf €5.900","Meerdere taken en koppelingen, gebruikers, dashboard","3 tot 6 weken"),
      ]),
      ("Losse extra's",[
        ("Telefoonassistent","€99,95","€999,50","Neemt op als jij het niet kunt, 300 belminuten per maand","5 werkdagen"),
        ("AI-assistent of offertetool bij Website Zelf","€29","€279","Op je eigen site, naast je website","Zelf"),
      ]),
    ],
    note="Alle prijzen excl. btw. Per jaar betaal je 10 maanden in plaats van 12.",
    incl_h="Wat er altijd bij zit", incl=[
      "Hosting, onderhoud en updates als AI-modellen veranderen",
      "Support per mail, binnen 1 werkdag antwoord van een mens",
      'Opslag van gegevens in de EU (website en AI-assistent) en een <a href="/verwerkersovereenkomst/">verwerkersovereenkomst</a>',
      "Bij een tool op maat: 2 correctierondes en een demo vooraf, zonder kosten",
      "Bij de AI-assistent, de websitepakketten en de telefoonassistent: het AI-gebruik",
    ],
    excl_h="Wat er niet bij zit", excl=[
      "Bij een tool op maat: het AI-gebruik via een account op jouw naam, meestal €1 tot €30 per maand",
      "Je domeinnaam en e-mail: die houd je gewoon zelf",
      "Meer dan 300 belminuten: €0,25 per extra minuut",
      "Extra correctierondes of nieuwe wensen: eerst een vaste prijs, of €85 per uur met een maximum",
      "Btw",
    ],
    pay_h="Zo betaal je",
    pay=[("Tool op maat","Niets vooraf. Het maandbedrag start pas als alles live staat. Minimaal 12 maanden."),
         ("Websitepakketten","Geen opstartkosten. Je betaalt per maand vanaf je bestelling en kunt elke maand opzeggen. Bij een jaar krijg je 3 maanden gratis."),
         ("AI-assistent, Website Zelf en telefoonassistent","Je sluit zelf online af. Per maand opzegbaar, of per jaar voordeliger. Bij een jaarabonnement op de AI-assistent is de eerste maand gratis."),
         ("Klant werft klant","Raad je ons aan bij een andere ondernemer, dan krijgen jullie allebei een maand abonnement cadeau.")],
    faq_h="Vragen over de prijzen",
    faq=[("Zijn er opstartkosten?","Nee. Bij alle pakketten betaal je alleen een maandbedrag of jaarbedrag. De bouw zit daarin."),
         ("Wat is het verschil tussen de AI-assistent en een chatbot op maat?","De AI-assistent zet je zelf op je site voor €49 per maand. Hij beantwoordt vragen met wat op je site staat. Een chatbot op maat (Pro, €249 per maand) bouwen wij voor je. Die kijkt ook in je systemen, zoals je agenda of bestellingen."),
         ("Wat kost het AI-gebruik?","Bij de AI-assistent, de websitepakketten en de telefoonassistent zit het in de prijs. Bij een tool op maat loopt het via een account op jouw naam. Dat is meestal €1 tot €30 per maand, en je ziet zelf precies wat het kost."),
         ("Hoe lang zit ik eraan vast?","De websitepakketten, de AI-assistent en de telefoonassistent zijn maandelijks opzegbaar. Betaal je per jaar, dan ben je voordeliger uit en loopt je abonnement een jaar. Bij een website krijg je er de eerste keer 3 maanden gratis bij. Alleen een tool op maat loopt minimaal 12 maanden."),
         ("Wat als ik niet weet welk pakket past?","Vraag een demo aan en beschrijf de taak die je tijd kost. Je krijgt dan advies en één vaste prijs.")],
    lees=("Meer over wat een AI-tool kost","/wat-kost-een-ai-tool/"),
    endh="Liever eerst zien wat het doet?", endp="Je krijgt een werkende demo met jouw eigen voorbeeld, binnen 48 uur.",
)

EN = dict(
    lang="en", path="/en/pricing/", tpl="en/ai-tool-pricing/index.html", alt="/prijzen/",
    title="ToolMatch pricing: every plan on one page",
    desc="All ToolMatch prices on one page: AI assistant from $49, website with AI from $49, custom tool from $99 per month. What is included and what is not.",
    crumb="Pricing", h1="Pricing",
    answer="With ToolMatch you only pay a monthly fee. No setup costs. Choose how you want to start: on your own, with a website that already has AI in it, or with a custom tool we build for you.",
    cta=('<a class="btn" href="/en/#request">Request a demo</a><a class="btn ghost" href="/en/assistant/#probeer">Try it on your site</a>'),
    routes=[
      dict(k="Do it yourself", h="Online right away, no call", p="Try it on your own site straight away and put it live yourself.",
           rows=[("AI assistant on your site","$49/mo"),("Website Self","$19/mo"),("AI tool with Website Self","+ $29/mo")],
           btn=("Try it on my site","/en/assistant/#probeer"), hot=False),
      dict(k="Website with AI", h="We finish your site", p="With your own copy and photos, hosting and maintenance included. Live in 5 working days.",
           rows=[("Website","$49/mo"),("Website + AI assistant and quote tool","$79/mo"),("Website + AI + phone assistant","$149/mo")],
           btn=("See the website plans","/en/website-builder/#website-pricing"), hot=True),
      dict(k="Custom tool", h="We build your tool", p="For quotes, emails, copy or integrations. First a demo with your own example.",
           rows=[("Start: one task","$99/mo"),("Pro: integration or custom chatbot","$249/mo"),("Ultra: several tasks","from $590/mo")],
           btn=("Request a demo","/en/#request"), hot=False),
    ],
    th=("Plan","Per month","Per year","What you get","Live"),
    groups=[
      ("Do it yourself",[
        ("AI assistant Basic","$49","$490","500 conversations a month, reads your site","Yourself, in minutes"),
        ("AI assistant Plus","$89","$890","1,500 conversations, fixed answers, monthly report","Yourself, in minutes"),
        ("AI assistant Premium","$129","$1,290","4,000 conversations, no ToolMatch branding","Yourself, in minutes"),
        ("Website Self","$19","$179","Your site on your own domain, contact form, submitted to Google","Yourself, in the builder"),
      ]),
      ("Website with AI",[
        ("Website","$49","$490","We finish your site, hosting and maintenance included","5 working days"),
        ("Website + AI","$79","$790","Plus AI assistant and quote or valuation tool","5 working days"),
        ("Website + AI + phone","$149","$1,490","Plus phone assistant with 300 call minutes a month","5 working days"),
      ]),
      ("Custom tool",[
        ("Start","$99","$990","One tool for one task, 2 revision rounds","5 working days"),
        ("Pro","$249","$2,490","Chatbot that looks into your systems or integration with 1 package, 2 revision rounds","10 working days"),
        ("Ultra","from $590","from $5,900","Several tasks and integrations, users, dashboard","3 to 6 weeks"),
      ]),
      ("Extras",[
        ("Phone assistant","$99.95","$999.50","Answers when you can't, 300 call minutes a month","5 working days"),
        ("AI assistant or quote tool with Website Self","$29","$279","On your own site, next to your website","Yourself"),
      ]),
    ],
    note="All prices excl. sales tax/VAT. EU customers pay in euros. Pay yearly and you pay for 10 months instead of 12.",
    incl_h="Always included", incl=[
      "Hosting, maintenance and updates when AI models change",
      "Support by email, an answer from a human within 1 working day",
      'Data stored in the EU (website and AI assistant) and a <a href="/en/data-processing-agreement/">data processing agreement</a>',
      "With a custom tool: 2 revision rounds and a demo up front, free of charge",
      "With the AI assistant, website plans and phone assistant: the AI usage",
    ],
    excl_h="Not included", excl=[
      "With a custom tool: AI usage through an account in your name, usually $1 to $30 a month",
      "Your domain name and email: you simply keep those",
      "More than 300 call minutes: $0.25 per extra minute",
      "Extra revision rounds or new requests: a fixed price first, or $85 an hour with a cap",
      "Sales tax/VAT",
    ],
    pay_h="How you pay",
    pay=[("Custom tool","Nothing up front. The monthly fee only starts when everything is live. Minimum 12 months."),
         ("Website plans","No setup fee. You pay monthly from your order and can cancel any month. Pay for a year and get 3 months free."),
         ("AI assistant, Website Self and phone assistant","You sign up online yourself. Cancel monthly, or pay yearly and save. With a yearly AI assistant plan the first month is free."),
         ("Refer a business","Recommend us to another business owner and you both get one month free.")],
    faq_h="Questions about pricing",
    faq=[("Are there setup costs?","No. Every plan is just a monthly or yearly fee. The build is included."),
         ("What is the difference between the AI assistant and a custom chatbot?","You add the AI assistant to your site yourself for $49 a month. It answers questions with what is on your site. A custom chatbot (Pro, $249 a month) also looks into your systems, such as your calendar or orders, and we build it for you."),
         ("What does the AI usage cost?","With the AI assistant, website plans and phone assistant it is included. With a custom tool it runs through an account in your name. That is usually $1 to $30 a month, and you see exactly what it costs."),
         ("How long am I committed?","You can cancel website plans, the AI assistant and the phone assistant any month. If you pay yearly, you save money and your plan runs for a year. With a website you get 3 months free on top the first time. Only a custom tool runs for at least 12 months."),
         ("What if I don't know which plan fits?","Request a demo and describe the task that takes your time. You get advice and one fixed price.")],
    lees=("More on what an AI tool costs","/en/ai-tool-pricing/"),
    endh="Rather see what it does first?", endp="You get a working demo with your own example within 48 hours.",
)


REKEN = {"nl": dict(h="Reken uit wat het je oplevert", l1="Hoe vaak per week doe je deze taak?", l2="Minuten per keer, nu", l3="Minuten per keer, met de tool", l4="Wat is een uur van jou waard? (€)",
    uit="Je wint ongeveer <b>{u} uur per maand</b>. Dat is <b>€{w}</b> aan tijd. Start kost €99 per maand: dat heb je terugverdiend na <b>{n} keer</b>.", nul="Vul je eigen cijfers in.", noot="Rekenvoorbeeld met je eigen cijfers. Bijvoorbeeld offertes, klantmails of woningteksten.", cur="€", prijs=99, loc="nl-NL"),
  "en": dict(h="Work out what it saves you", l1="How often per week do you do this task?", l2="Minutes each time, now", l3="Minutes each time, with the tool", l4="What is an hour of your time worth? ($)",
    uit="You save about <b>{u} hours a month</b>. That is <b>${w}</b> of your time. Start costs $99 a month: you earn that back after <b>{n} times</b>.", nul="Fill in your own numbers.", noot="Example with your own numbers. For instance quotes, customer emails or listings.", cur="$", prijs=99, loc="en-US")}

def reken(lang):
    r = REKEN[lang]
    return f"""<h2 id="reken">{r['h']}</h2>
<div class="pr-rk"><style>.pr-rk{{background:#fff;border:1px solid var(--line2,#dfe5e1);border-radius:18px;padding:20px 22px;margin:14px 0}}.pr-rk .g{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}}.pr-rk label{{display:block;font-size:14px;font-weight:600;margin:0 0 6px}}.pr-rk input{{width:100%;padding:11px 12px;border:1px solid var(--line2,#cfd8d2);border-radius:10px;font:inherit;background:#fff}}.pr-rk output{{display:block;margin:16px 0 4px;font-size:1.1rem;line-height:1.5}}@media(max-width:860px){{.pr-rk .g{{grid-template-columns:1fr 1fr}}}}</style>
<div class="g"><div><label for="rk-n">{r['l1']}</label><input id="rk-n" type="number" min="0" max="500" value="8" inputmode="numeric"></div><div><label for="rk-a">{r['l2']}</label><input id="rk-a" type="number" min="0" max="600" value="40" inputmode="numeric"></div><div><label for="rk-b">{r['l3']}</label><input id="rk-b" type="number" min="0" max="600" value="5" inputmode="numeric"></div><div><label for="rk-t">{r['l4']}</label><input id="rk-t" type="number" min="0" max="1000" value="60" inputmode="numeric"></div></div>
<output id="rk-uit" aria-live="polite"></output><p class="small" style="margin:0">{r['noot']}</p>
<script>(function(){{var T={json.dumps(r['uit'], ensure_ascii=False)},N={json.dumps(r['nul'], ensure_ascii=False)},P={r['prijs']},L="{r['loc']}",f=function(i){{return Math.max(0,parseFloat(document.getElementById(i).value)||0)}},o=document.getElementById("rk-uit");function b(){{var n=f("rk-n"),m=Math.max(0,f("rk-a")-f("rk-b")),t=f("rk-t"),u=n*m*52/12/60,w=u*t,pk=m/60*t;if(!(u>0&&t>0)){{o.textContent=N;return}}o.innerHTML=T.replace("{{u}}",u.toLocaleString(L,{{maximumFractionDigits:u<10?1:0}})).replace("{{w}}",Math.round(w).toLocaleString(L)).replace("{{n}}",Math.ceil(P/pk).toLocaleString(L))}}["rk-n","rk-a","rk-b","rk-t"].forEach(function(i){{document.getElementById(i).addEventListener("input",b)}});b()}})();</script></div>"""

def esc(s): return s.replace("&","&amp;").replace("<","&lt;")

def bouw(c):
    t = open(c["tpl"], encoding="utf8").read()
    header = re.search(r'<header class="top">.*?</header>', t, re.S).group(0)
    footer_tot_eind = t[t.index("<footer>"):]
    # header: EN/NL-wissel naar de tegenhanger, Prijzen-link naar deze pagina
    header = re.sub(r'(<a class="lang" href=")[^"]*', r'\g<1>' + c["alt"], header)
    header = header.replace('href="/wat-kost-een-ai-tool/">Prijzen', 'href="/prijzen/">Prijzen').replace('href="/en/ai-tool-pricing/">Pricing', 'href="/en/pricing/">Pricing')
    header = header.replace('href="#aanvragen"', 'href="/#aanvragen"').replace('href="#request"', 'href="/en/#request"')
    url = "https://toolmatch.nl" + c["path"]
    nl_url, en_url = ("https://toolmatch.nl/prijzen/", "https://toolmatch.nl/en/pricing/")
    home = "/" if c["lang"] == "nl" else "/en/"
    routes = "".join(
        f'<div class="pr-route{" hot" if r["hot"] else ""}"><p class="k">{r["k"]}</p><h3>{r["h"]}</h3><p>{r["p"]}</p><ul>'
        + "".join(f"<li><span>{a}</span><b>{b}</b></li>" for a, b in r["rows"])
        + f'</ul><a class="btn{"" if r["hot"] else " ghost"}" href="{r["btn"][1]}">{r["btn"][0]}</a></div>' for r in c["routes"])
    rows = ""
    for g, items in c["groups"]:
        rows += f'<tr class="grp"><td colspan="5">{g}</td></tr>'
        for n, pm, pj, w, l in items:
            rows += f"<tr><th scope=\"row\">{n}</th><td>{pm}</td><td>{pj or '–'}</td><td>{w}</td><td>{l}</td></tr>"
    tabel = (f'<div class="pr-wrap"><table class="pr-tabel"><thead><tr>' + "".join(f"<th scope=\"col\">{h}</th>" for h in c["th"])
             + f"</tr></thead><tbody>{rows}</tbody></table></div><p class=\"small\">{c['note']}</p>")
    inex = (f'<div class="pr-in"><div><h3>✓ {c["incl_h"]}</h3><ul>' + "".join(f"<li>{x}</li>" for x in c["incl"])
            + f'</ul></div><div><h3>✕ {c["excl_h"]}</h3><ul>' + "".join(f"<li>{x}</li>" for x in c["excl"]) + "</ul></div></div>")
    pay = "".join(f"<p><strong>{a}.</strong> {b}</p>" for a, b in c["pay"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in c["faq"])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": c["title"], "url": url, "inLanguage": "nl-NL" if c["lang"] == "nl" else "en",
         "description": c["desc"], "isPartOf": {"@type": "WebSite", "name": "ToolMatch", "url": "https://toolmatch.nl/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ToolMatch", "item": "https://toolmatch.nl" + home},
            {"@type": "ListItem", "position": 2, "name": c["crumb"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]}]}
    kopjes = {"nl": ("Kies hoe je begint", "Alle prijzen op één rij", "Wat zit erbij en wat niet", "Meer lezen"),
              "en": ("Choose how you start", "Every price in one table", "What is included and what is not", "Read more")}[c["lang"]]
    html = f"""<!doctype html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{c['title']}</title>
<meta name="description" content="{c['desc']}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="nl" href="{nl_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{nl_url}">
<meta property="og:title" content="{c['title']}">
<meta property="og:description" content="{c['desc']}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://toolmatch.nl/og.jpg">
<meta property="og:locale" content="{'nl_NL' if c['lang']=='nl' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});gtag('set','ads_data_redaction',true);</script>
<meta name="theme-color" content="#f7f7f4">
<link rel="preload" href="/fonts/archivo-black.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v=20261215">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{CSS}
</head><body>
<a class="skip" href="#main">{'Naar de inhoud' if c['lang']=='nl' else 'Skip to content'}</a>
{header}
<main id="main" class="page">
<article class="doc">
  <nav class="crumbs" aria-label="{'Kruimelpad' if c['lang']=='nl' else 'Breadcrumb'}"><a href="{home}">ToolMatch</a> / <span>{c['crumb']}</span></nav>
  <div class="pr-hero"><h1>{c['h1']}</h1><p class="answer">{c['answer']}</p><div class="pr-cta">{c['cta']}</div></div>
  <h2>{kopjes[0]}</h2>
  <div class="pr-routes">{routes}</div>
  {reken(c["lang"])}
  <h2 id="tabel">{kopjes[1]}</h2>
  {tabel}
  <h2 id="inbegrepen">{kopjes[2]}</h2>
  {inex}
  <h2>{c['pay_h']}</h2>
  {pay}
  <h2>{c['faq_h']}</h2>
  <div class="faq">{faq}</div>
  <div class="endcta"><h2>{c['endh']}</h2><p>{c['endp']}</p><div class="pcta">{c['cta']}</div></div>
  <p><a href="{c['lees'][1]}">{c['lees'][0]} →</a></p>
</article>
</main>
{footer_tot_eind}"""
    html = html.replace('href="#aanvragen"', 'href="/#aanvragen"')
    os.makedirs(c["path"].strip("/"), exist_ok=True)
    open(c["path"].strip("/") + "/index.html", "w", encoding="utf8").write(html)
    print("ok", c["path"])

if __name__ == "__main__":
    bouw(NL); bouw(EN)
