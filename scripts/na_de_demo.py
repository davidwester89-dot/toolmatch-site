#!/usr/bin/env python3
"""Checklist na de demo (Dave 18-12-2026): /na-de-demo/ en /en/after-the-demo/.
Gebruikt de schil van de prijspagina; draai dus eerst scripts/prijzen_pagina.py. Draai vanuit repo-root."""
import re, json, os
P = [dict(src="prijzen/index.html", path="/na-de-demo/", crumb="Na de demo", home="/",
  title="Na je demo: wat jij aanlevert en de planning | ToolMatch",
  desc="Checklist na je demo bij ToolMatch: wat je zelf aanlevert, wat wij doen en wanneer je tool live staat. Zo weet je precies wat er gebeurt.",
  h1="Na je demo: zo gaat het verder", answer="Je hebt je demo gezien. Hieronder staat wat jij aanlevert, wat wij doen en wanneer je tool live staat. Zo weet je vooraf waar je aan toe bent.",
  cta='<a class="btn" href="/#aanvragen">Vraag een demo aan</a><a class="btn ghost" href="/prijzen/">Bekijk de prijzen</a>',
  a_h="Dit lever jij aan", a=["3 voorbeelden van je eigen werk, zoals oude offertes, mails of teksten","Je prijslijst of tarieven, als de tool ermee moet rekenen","De naam van de software waar de tool mee moet werken, als dat nodig is","Eén contactpersoon die de correcties bundelt"],
  b_h="Dit doen wij", b=["De tool bouwen en testen met jouw voorbeelden","Samen het AI-account op jouw naam aanmaken","De verwerkersovereenkomst opstellen","De tool live zetten en je laten zien hoe hij werkt","Twee correctierondes verwerken","Hosting, onderhoud en updates daarna"],
  p_h="De planning", p=[("Dag 0","Akkoord op de vaste prijs"),("Dag 1 tot 2","Jij stuurt je voorbeelden en prijslijst"),("Dag 2 tot 5","Wij bouwen en testen. Bij Pro duurt dit tot dag 10"),("Dag 5","Je tool staat live. Het maandbedrag start nu"),("Week 2 en 3","Twee correctierondes, elk met één lijst van jou")],
  note="De planning geldt voor Start. Pro staat binnen 10 werkdagen live, Ultra in 3 tot 6 weken.", alt_nl="/na-de-demo/", alt_en="/en/after-the-demo/", lang="nl"),
 dict(src="en/pricing/index.html", path="/en/after-the-demo/", crumb="After the demo", home="/en/",
  title="After your demo: what you provide and timing | ToolMatch",
  desc="Checklist after your ToolMatch demo: what you provide, what we do and when your tool goes live, so you know exactly what happens next.",
  h1="After your demo: what happens next", answer="You have seen your demo. Below is what you provide, what we do and when your tool goes live, so you know where you stand up front.",
  cta='<a class="btn" href="/en/#request">Request a demo</a><a class="btn ghost" href="/en/pricing/">See pricing</a>',
  a_h="What you provide", a=["3 examples of your own work, such as old quotes, emails or texts","Your price list or rates, if the tool needs to calculate with them","The name of the software the tool has to work with, if needed","One contact person who bundles the revisions"],
  b_h="What we do", b=["Build and test the tool with your examples","Set up the AI account in your name, together","Draw up the data processing agreement","Put the tool live and show you how it works","Handle two revision rounds","Hosting, maintenance and updates afterwards"],
  p_h="The timeline", p=[("Day 0","Agreement on the fixed price"),("Day 1 to 2","You send your examples and price list"),("Day 2 to 5","We build and test. For Pro this takes until day 10"),("Day 5","Your tool is live. The monthly fee starts now"),("Week 2 and 3","Two revision rounds, each with one list from you")],
  note="This timeline is for Start. Pro is live within 10 working days, Ultra in 3 to 6 weeks.", alt_nl="/na-de-demo/", alt_en="/en/after-the-demo/", lang="en")]
B = "https://toolmatch.nl"
VIDEO = '  <figure style="margin:0 0 22px"><video controls preload="none" playsinline poster="/media/proces/poster.jpg" width="1280" height="720" style="width:100%;height:auto;border-radius:18px;display:block;background:#000"><source src="/media/proces/zo-werkt-het.mp4" type="video/mp4"></video></figure>\n'
for c in P:
    s = open(c["src"], encoding="utf8").read()
    url = B + c["path"]
    s = re.sub(r"<title>.*?</title>", f"<title>{c['title']}</title>", s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*', r"\g<1>" + c["desc"], s, count=1)
    s = re.sub(r'(<link rel="canonical" href=")[^"]*', r"\g<1>" + url, s, count=1)
    s = re.sub(r'(hreflang="nl" href=")[^"]*', r"\g<1>" + B + c["alt_nl"], s, count=1)
    s = re.sub(r'(<link rel="alternate" hreflang="en" href=")[^"]*', r"\g<1>" + B + c["alt_en"], s, count=1)
    s = re.sub(r'(hreflang="x-default" href=")[^"]*', r"\g<1>" + B + c["alt_nl"], s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', r"\g<1>" + c["h1"], s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', r"\g<1>" + c["desc"], s, count=1)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', r"\g<1>" + url, s, count=1)
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "WebPage", "name": c["title"], "url": url, "description": c["desc"]},
          {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "ToolMatch", "item": B + c["home"]}, {"@type": "ListItem", "position": 2, "name": c["crumb"], "item": url}]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>", s, count=1, flags=re.S)
    s = re.sub(r'(<a class="lang" href=")[^"]*', r"\g<1>" + (c["alt_en"] if c["lang"] == "nl" else c["alt_nl"]), s, count=1)
    art = (f'<article class="doc">\n  <nav class="crumbs"><a href="{c["home"]}">ToolMatch</a> / <span>{c["crumb"]}</span></nav>\n'
           f'  <div class="pr-hero"><h1>{c["h1"]}</h1><p class="answer">{c["answer"]}</p><div class="pr-cta">{c["cta"]}</div></div>\n' + (VIDEO if c["lang"] == "nl" else "") +
           f'  <div class="pr-in"><div><h3>{c["a_h"]}</h3><ul>' + "".join(f"<li>{x}</li>" for x in c["a"]) + f'</ul></div><div><h3>{c["b_h"]}</h3><ul>' + "".join(f"<li>{x}</li>" for x in c["b"]) + "</ul></div></div>\n"
           f'  <h2>{c["p_h"]}</h2>\n  <div class="pr-wrap"><table class="pr-tabel smal"><tbody>' + "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in c["p"]) + f'</tbody></table></div><p class="small">{c["note"]}</p>\n</article>')
    s = re.sub(r'<article class="doc">.*?</article>', lambda m: art, s, count=1, flags=re.S)
    os.makedirs(c["path"].strip("/"), exist_ok=True)
    open(c["path"].strip("/") + "/index.html", "w", encoding="utf8").write(s); print("ok", c["path"])
