#!/usr/bin/env python3
"""Home NL + EN met websites voorop (Dave 25-12-2026, keuzekaart "Ja, websites voorop").
Volgorde: website (kop, wat erin zit, voorbeeld, werkwijze, prijzen, afspraken), daarna pas tools en assistent.
Woordkeus (Dave 25-12): op toolmatch.nl geen "AI-tool", behalve op pagina's waar het een gezocht zoekwoord is.
Zoekwoord home NL: "website laten maken" (1.000+ p/m, Ahrefs NL 20-12); EN: "small business website" (US).
Eenmalige ombouw, idempotent via marker. Daarna de teksten gewoon in index.html en en/index.html aanpassen.
Draai vanuit repo-root: python3 scripts/home_websites.py
LET OP (25-12-2026): niet opnieuw draaien. scripts/een_prijs.py heeft de prijsblokken daarna vervangen; een nieuwe run zet de drie pakketten terug."""
import json, re

M = "<!--home-websites-1-->"
V = "20261225"

def svg(p):
    return ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>')

IC = {
    "tekst": svg('<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>'),
    "foto": svg('<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.1-3.1a2 2 0 0 0-2.8 0L6 21"/>'),
    "zoek": svg('<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>'),
    "mobiel": svg('<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M12 18h.01"/>'),
    "mail": svg('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>'),
    "schild": svg('<path d="M20 13c0 5-3.5 7.5-8 9-4.5-1.5-8-4-8-9V5l8-3 8 3z"/><path d="m9 12 2 2 4-4"/>'),
    "slot": svg('<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>'),
    "duim": svg('<path d="M20 6 9 17l-5-5"/>'),
    "wereld": svg('<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20a15 15 0 0 1 0-20"/>'),
}

T = {
 "nl": dict(
    fn="index.html", form="#aanvragen", prijs="#prijzen", site="/website-laten-maken/",
    title="Website laten maken voor je bedrijf | ToolMatch",
    desc="Wij maken je website met je eigen foto’s en teksten: €49 per maand, hosting en onderhoud erin, maandelijks opzegbaar. Ook voor een assistent of tool op maat.",
    ogt="Website laten maken? Wij regelen alles", ogd="€49 per maand, met hosting en onderhoud erin. Maandelijks opzegbaar.",
    nav='<a href="#website">Websites</a><a href="#ai">Tools</a><a href="#prijzen">Prijzen</a><a href="#werkwijze">Werkwijze</a><a href="/over-ons/">Over ons</a><a class="lang" href="/en/" hreflang="en" lang="en" title="English">EN</a><a class="btn sm" href="#aanvragen" data-pakket="Website">Vraag je website aan</a>',
    eyebrow="Minder geregel. Meer vakwerk.",
    h1='Website laten maken.<br><em>Wij regelen alles.</em>',
    tag='Een complete site met je eigen foto’s en teksten die wij voor je schrijven. <strong>€49 per maand</strong>, hosting en onderhoud zitten erin. 3 maanden gratis bij een jaar.',
    cta1="Vraag je website aan", cta2="Zie eerst een voorbeeld",
    zeker="Geen opstartkosten · Maandelijks opzegbaar · Antwoord binnen 1 werkdag",
    werk="/werk/van-langen-art/", werkalt="Galerie op de website van Van Langen Art", werkmob="De website van Van Langen Art op een telefoon",
    werkbij="<b>Van Langen Art</b>, door ons gemaakt", werklink="Bekijk hoe hij werkt",
    k1="Website laten maken", h2="Eén bedrag per maand.<br><span class=\"acc\">Alles zit erin.</span>",
    l1="Jij vertelt wat je doet. Wij maken de site, zetten hem live en houden hem bij.",
    tegels=[("tekst","Teksten","Wij schrijven ze. Jij leest mee en keurt goed."),
            ("foto","Je eigen foto’s","Jouw werk, je bus, je team. Geen stockfoto’s van vreemden."),
            ("zoek","Te vinden in Google","Je vak en werkgebied in de titels en teksten, en aangemeld bij Google."),
            ("mobiel","Goed op je telefoon","Laadt snel, met je telefoonnummer binnen één tik."),
            ("mail","Aanvragen in je mail","Een contactformulier dat direct bij jou binnenkomt."),
            ("schild","Hosting en onderhoud","Updates en back-ups regelen wij. Tekst en foto’s pas je zelf aan.")],
    pillab="Meer over websites",
    pills=[("/website-laten-maken/","Website laten maken"),("/website-vernieuwen/","Website vernieuwen"),("/website-laten-maken-zzp/","Website voor zzp"),("/website-onderhoud/","Website onderhoud")],
    wk="Werkwijze", wh="In vier stappen<br>live.", wid="werkwijze",
    stappen=[("Je aanvraag","Je vult het formulier in. Binnen 1 werkdag hoor je van ons."),
             ("Je inhoud","Je stuurt je logo, foto’s en wat je doet. Heb je al een site, dan nemen we de bruikbare teksten mee."),
             ("Live","Binnen 5 werkdagen nadat we alles hebben, staat je site op je eigen domein."),
             ("Bijhouden","Iets veranderen? Stuur een mail en wij passen het aan.")],
    pk="Prijzen", ph="Vaste prijs.<br>Geen verrassingen.", pid="prijzen", aanb="Aanbevolen",
    plannen=[("Website","€49","per maand","of €490 per jaar","Complete site, wij houden hem bij",
              ["Wij schrijven alle teksten","Jouw foto’s en projecten erin","Hosting en onderhoud inbegrepen","2 correctierondes","Live in 5 werkdagen"],"Kies Website","Website"),
             ("Website + AI","€79","per maand","of €790 per jaar","Je site beantwoordt ook vragen",
              ["Alles van Website","AI-assistent die bezoekers antwoord geeft","Offerte- of waardebepalingstool","Los samen €107 per maand"],"Kies Website + AI","Website + AI"),
             ("Website + AI + telefoon","€149","per maand","of €1.490 per jaar","Ook bereikbaar als jij op de klus bent",
              ["Alles van Website + AI","AI-telefoonassistent die opneemt als jij het niet kunt","300 belminuten per maand","Los samen €206,95 per maand"],"Kies met telefoon","Website + AI + telefoon")],
    pklein="Excl. btw. Niets vooraf, het maandbedrag start als je site live staat. Maandelijks opzegbaar, per jaar betaal je 10 maanden. Je oude hosting kun je opzeggen, je domein en mail houd je gewoon.",
    ptussen="Alleen een chatbot of tool?", pvid="pakketten", palles="/prijzen/", pallest="Alle prijzen en wat erbij zit", preken="/prijzen/#reken", prekent="Reken uit wat het je oplevert",
    ak="Tools en assistent", ah="Ook na je website<br><span class=\"acc\">werk uit handen.</span>",
    al="Een assistent die vragen van klanten beantwoordt, of een tool die offertes, mails en teksten voor je klaarzet. Je ziet eerst gratis een werkende demo.",
    ameer='<p class="more"><a href="/na-de-demo/">Zo gaat het van demo tot tool →</a></p>',
    fk="Vragen", fh="Goed om te weten",
    faq=[("Wat kost een website laten maken?","€49 per maand excl. btw, zonder kosten vooraf. Daarin zitten de teksten, het ontwerp, hosting en onderhoud. Tekst en foto’s pas je daarna zelf aan. Met het startaanbod voor 2027 betaal je de eerste drie maanden niets."),
         ("Hoe snel staat mijn website live?","Binnen 5 werkdagen nadat we je logo, foto’s en informatie hebben."),
         ("Kan ik mijn eigen domeinnaam en mail houden?","Ja. We zetten de site op je eigen domein en je mail blijft werken zoals nu."),
         ("Zit ik ergens aan vast?","Een website kun je elke maand opzeggen. Betaal je per jaar, dan loopt je abonnement een jaar. Een tool op maat loopt minimaal 12 maanden."),
         ("Wat heb ik zelf nodig?","Voor een website: je logo, je foto’s en een korte uitleg van wat je doet. Voor een tool: een paar voorbeelden van je werk, zoals oude offertes of mails."),
         ("Wat kost een tool op maat?","Start €99 per maand. Pro €249 per maand. Ultra vanaf €590 per maand. Na de demo krijg je een vaste prijs, die verandert niet meer. Betaal je per jaar vooruit, dan betaal je 10 maanden in plaats van 12."),
         ("Wat als een tool een fout maakt?","Onze tools maken concepten die een mens controleert. We testen met jouw voorbeelden voordat de tool live gaat, en passen hem aan als iets niet klopt."),
         ("Wat doen jullie niet?","Geen tools die sollicitanten beoordelen, kredieten beoordelen of medisch, juridisch of financieel advies geven. Ook geen tools die zelf iets versturen of betalen zonder jouw akkoord. Daar hoort een mens te beslissen."),
         ("Werken jullie ook in België?","Ja, voor bedrijven in Vlaanderen. De factuur gaat met verlegde btw.")],
    rk="Aanvragen", rh='<span class="acc">Vertel wat</span><br>je nodig hebt', rl="Een paar zinnen is genoeg. Binnen 1 werkdag heb je antwoord.",
    soort="Waar gaat het om?", s_web="Een website", s_ai="Een tool of assistent", s_x="Weet ik nog niet",
    v={"web":["Wat voor bedrijf heb je en waar zit je? *","Bijv. installatiebedrijf in Zeist, nu een oude WordPress-site"],
       "ai":["Welke taak kost je nu de meeste tijd? *","Eén zin is genoeg. Bijv. offertes uittypen uit mijn notities"],
       "x":["Waar kunnen we je mee helpen? *","Eén zin is genoeg"]},
    onbekend="Weet ik nog niet", dank="Dank je! Je aanvraag is binnen. Je hoort binnen 1 werkdag van ons.", knop="Stuur mijn aanvraag"),
 "en": dict(
    fn="en/index.html", form="#request", prijs="#pricing", site="/en/website-for-small-business/",
    title="Small business websites, done for you | ToolMatch",
    desc="We build your small business website with your own photos and copy: $49 a month, hosting and maintenance included, cancel any month. Custom tools too.",
    ogt="Your small business website, done for you", ogd="$49 a month, hosting and maintenance included. Cancel any month.",
    nav='<a href="#website">Websites</a><a href="#ai">Tools</a><a href="#pricing">Pricing</a><a href="#how-it-works">How it works</a><a href="/en/about/">About</a><a class="lang" href="/" hreflang="nl" lang="nl" title="Nederlands">NL</a><a class="btn sm" href="#request" data-pakket="Website">Get your website</a>',
    eyebrow="Less paperwork. More craft.",
    h1='Small business websites.<br><em>All done for you.</em>',
    tag='A complete site with your own photos and copy that we write for you. <strong>$49 a month</strong>, with hosting and maintenance included. 3 months free when you pay for a year.',
    cta1="Get your website", cta2="See how it works", 
    zeker="No setup fee · Cancel any month · Reply within 1 working day",
    werk="/en/work/van-langen-art/", werkalt="Gallery on the Van Langen Art website", werkmob="The Van Langen Art website on a phone",
    werkbij="<b>Van Langen Art</b>, built by us", werklink="See how it works",
    k1="Your website", h2="One monthly price.<br><span class=\"acc\">Everything included.</span>",
    l1="You tell us what you do. We build the site, put it live and keep it up to date.",
    tegels=[("tekst","Copy","We write it. You read along and approve."),
            ("foto","Your own photos","Your work, your van, your team. No stock photos of strangers."),
            ("zoek","Found on Google","Your trade and service area in the titles and copy, and submitted to Google."),
            ("mobiel","Great on phones","Loads fast, with your phone number one tap away."),
            ("mail","Leads in your inbox","A contact form that comes straight to you."),
            ("schild","Hosting and maintenance","We take care of updates and backups. You edit text and photos yourself.")],
    pillab="More about websites",
    pills=[("/en/website-for-small-business/","Small business website design"),("/en/website-redesign/","Website redesign"),("/en/contractor-website-design/","Contractor websites"),("/en/website-maintenance/","Website maintenance")],
    wk="How it works", wh="Live in<br>four steps.", wid="how-it-works",
    stappen=[("Your request","You fill in the form. You hear from us within 1 working day."),
             ("Your content","You send your logo, photos and what you do. Already have a site? We reuse the copy that still works."),
             ("Live","Your site is on your own domain within 5 working days after we have everything."),
             ("Upkeep","Need a change? Send an email and we take care of it.")],
    pk="Pricing", ph="Fixed price.<br>No surprises.", pid="pricing", aanb="Recommended",
    plannen=[("Website","$49","per month","or $490 per year","A complete site that we keep up to date",
              ["We write all the copy","Your photos and projects included","Hosting and maintenance included","2 rounds of revisions","Live in 5 working days"],"Choose Website","Website"),
             ("Website + AI","$79","per month","or $790 per year","Your site answers questions too",
              ["Everything in Website","AI assistant that answers your visitors","Quote or valuation tool","Separately $107 per month"],"Choose Website + AI","Website + AI"),
             ("Website + AI + phone","$149","per month","or $1,490 per year","Reachable while you are on the job",
              ["Everything in Website + AI","AI phone assistant that answers when you can't","300 call minutes per month","Separately $206.95 per month"],"Choose with phone","Website + AI + phone")],
    pklein="In US dollars, excl. sales tax/VAT. Nothing upfront: the monthly fee starts once your site is live. Cancel any month, or pay yearly for the price of 10 months. You can cancel your old hosting and keep your domain and email.",
    ptussen="Just a chatbot or a tool?", pvid="plans", palles="/en/pricing/", pallest="All prices and what is included", preken="/en/pricing/#reken", prekent="Work out what it saves you",
    ak="Tools and assistant", ah="After your website,<br><span class=\"acc\">less admin too.</span>",
    al="An assistant that answers your customers' questions, or a tool that drafts quotes, emails and copy for you. You see a free working demo first.",
    ameer='<p class="more"><a href="/en/after-the-demo/">From demo to live tool →</a></p>',
    fk="Questions", fh="Good to know",
    faq=[("How much does a small business website cost?","$49 per month excl. sales tax/VAT, with nothing upfront. That covers the copy, the design, hosting and maintenance. After that you edit text and photos yourself. With the Start 2027 offer the first three months are free."),
         ("How soon will my website be live?","Within 5 working days after we have your logo, photos and information."),
         ("Can I keep my own domain and email?","Yes. We put the site on your own domain and your email keeps working as it does now."),
         ("Am I tied to a contract?","You can cancel a website any month. If you pay yearly, your plan runs for a year. A custom tool runs for at least 12 months."),
         ("What do I need to provide?","For a website: your logo, your photos and a short description of what you do. For a tool: a few examples of your work, such as old quotes or emails."),
         ("What does a custom tool cost?","Start is $99 per month. Pro is $249 per month. Ultra starts at $590 per month. After the demo you get a fixed price that won't change. Pay yearly and you pay for 10 months instead of 12."),
         ("What if a tool makes a mistake?","Our tools create drafts that a person checks. We test with your own examples before the tool goes live, and adjust it if something isn't right."),
         ("What don't you build?","No tools that assess job applicants or credit, or give medical, legal or financial advice. Also no tools that send or pay anything without your approval. Those decisions belong to a person."),
         ("Do you work with businesses in my country?","Yes. Everything happens online: the website, delivery and support. We work with small businesses worldwide, in English. Prices are in US dollars.")],
    rk="Request", rh='<span class="acc">Tell us what</span><br>you need', rl="A few sentences is enough. You get a reply within 1 working day.",
    soort="What is it about?", s_web="A website", s_ai="A tool or assistant", s_x="Not sure yet",
    v={"web":["What kind of business do you have, and where? *","E.g. plumbing company in Austin, with an old WordPress site"],
       "ai":["Which task takes up most of your time? *","One sentence is enough. E.g. typing out quotes from my notes"],
       "x":["What can we help you with? *","One sentence is enough"]},
    onbekend="Not sure yet", dank="Thank you! Your request is in. You'll hear from us within 1 working day.", knop="Send my request"),
}

VOORBEELD_NL = '''<section class="plain" id="voorbeeld">
  <p class="kicker">Gratis voorbeeld</p>
  <h2 class="mid">Zie eerst hoe<br><span class="acc">jouw site kan worden.</span></h2>
  <p class="lead">Vul het adres van je huidige website in. Binnen 2 minuten zie je een nieuwe homepage met je eigen logo, foto’s en diensten.</p>
  <form class="hd" action="/demo/" method="get" data-klik="home-voorbeeld">
    <label for="hw-u">Adres van je website</label>
    <div class="hd-r"><input type="text" id="hw-u" name="u" inputmode="url" autocomplete="url" placeholder="jouwbedrijf.nl" required><button type="submit">Laat zien</button></div>
    <p>Nog geen website? <a href="/website-maken/">Maak hier een voorbeeld →</a></p>
  </form>
  <figure class="bw-vn hw-vn" data-vn style="--pos:9%">
    <div class="bw-vn-in">
      <img class="bw-voor" src="/media/bewijs-voor-1280.webp" srcset="/media/bewijs-voor-640.webp 640w, /media/bewijs-voor-1280.webp 1280w" sizes="(max-width:760px) 92vw, 920px" width="1280" height="578" loading="lazy" decoding="async" alt="Oude website van Makelaardij De Linde">
      <img class="bw-na" src="/media/bewijs-na-1280.webp" srcset="/media/bewijs-na-640.webp 640w, /media/bewijs-na-1280.webp 1280w" sizes="(max-width:760px) 92vw, 920px" width="1280" height="578" loading="lazy" decoding="async" alt="Nieuwe website van Makelaardij De Linde">
      <span class="bw-tag l">Voor</span><span class="bw-tag r">Na</span>
      <span class="bw-greep" aria-hidden="true"></span>
      <input type="range" min="0" max="100" value="9" aria-label="Schuif tussen oude en nieuwe website">
    </div>
    <figcaption>Makelaardij De Linde, een voorbeeldkantoor in Amersfoort. Schuif naar rechts en je ziet de oude site. <a href="/website-maken/">Bekijk de hele site →</a></figcaption>
  </figure>
</section>

'''

AFSPRAKEN = [
    ("Demo eerst, gratis", "Demo eerst, gratis", "Binnen 48 uur een werkende demo met jouw voorbeelden. Past hij niet? Dan stopt het daar en betaal je niets.",
     "Eerst zien, gratis", "Eerst zien, gratis", "Je bekijkt een voorbeeld van je nieuwe website, of een werkende demo van je tool. Past het niet? Dan stopt het daar en betaal je niets."),
    ("Vaste prijs", "Vaste prijs", "Na de demo krijg je één prijs voor wat in de offerte staat. Duurt het bouwen langer, dan is dat voor ons.",
     "Vaste prijs", "Vaste prijs", "Je weet vooraf wat je per maand betaalt. Duurt het bouwen langer, dan is dat voor ons."),
    ("Pas betalen na akkoord", "Pas betalen als hij live staat", "Geen kosten vooraf. Het maandbedrag start als de tool live staat en werkt.",
     "Pas betalen als hij live staat", "Pas betalen als hij live staat", "Geen kosten vooraf. Het maandbedrag start als je website of tool live staat en werkt."),
    ("Alles op jouw naam", "Alles op jouw naam", "Het AI-account staat op jouw naam en je gegevens blijven van jou, opgeslagen in de EU. Met verwerkersovereenkomst.",
     "Alles op jouw naam", "Alles op jouw naam", "Je domein, je mail en je gegevens blijven van jou. Bij een tool staat ook het AI-account op jouw naam, met opslag in de EU en een verwerkersovereenkomst."),
]

def een(s, oud, nieuw):
    assert s.count(oud) == 1, (s.count(oud), oud[:120])
    return s.replace(oud, nieuw)

def knip(s, start, eind, na=""):
    """Haalt s[start:eind) eruit; geeft (rest, stuk)."""
    i = s.index(start); j = s.index(eind, i) + len(eind)
    return s[:i] + na + s[j:], s[i:j]

def hero(t):
    return f'''<div class="hero" id="top">
  <p class="eyebrow"><span class="dot"></span>{t["eyebrow"]}</p>
  <h1 class="headline web">{t["h1"]}</h1>
  <p class="tag">{t["tag"]}</p>
{M}
  <div class="cta"><a class="btn" href="{t["form"]}" data-pakket="Website">{t["cta1"]}</a><a class="btn ghost" href="{"#voorbeeld" if t["fn"] == "index.html" else "#" + t["wid"]}">{t["cta2"]}</a></div>
  <p class="zeker">{t["zeker"]}</p>
  <figure class="toon">
    <a href="{t["werk"]}" class="toon-in">
      <div class="mac"><div class="mac-kap"><div class="mac-scherm"><div class="mac-balk" aria-hidden="true"><i></i><i></i><i></i><span>vanlangenart.nl</span></div><img src="/media/werk/van-langen-art-home-1280.webp?v=2" srcset="/media/werk/van-langen-art-home-640.webp?v=2 640w, /media/werk/van-langen-art-home-1280.webp?v=2 1280w" sizes="(max-width:1000px) 92vw, 920px" width="1280" height="800" decoding="async" alt="{t["werkalt"]}"></div></div><div class="mac-voet" aria-hidden="true"></div></div>
      <div class="toon-tel"><div class="iph licht"><div class="iph-kast"><div class="iph-scherm" style="--k:#fcfaf6"><div class="iph-balk" aria-hidden="true"><b>9:41</b><em></em><svg viewBox="0 0 66 12" fill="currentColor"><rect y="8" width="3" height="4" rx="1"/><rect x="4.7" y="5.5" width="3" height="6.5" rx="1"/><rect x="9.4" y="3" width="3" height="9" rx="1"/><rect x="14.1" width="3" height="12" rx="1"/><path d="M30 2.4c2.2 0 4.2.9 5.7 2.3l1.2-1.3A10 10 0 0 0 30 .6a10 10 0 0 0-6.9 2.8l1.2 1.3A8.2 8.2 0 0 1 30 2.4zm0 4c1.2 0 2.2.4 3 1.2l1.2-1.3a6.1 6.1 0 0 0-8.4 0L27 7.6c.8-.8 1.8-1.2 3-1.2zm0 3.3-1.9 1L30 12l1.9-1.3z"/><rect x="41.5" y=".5" width="21" height="11" rx="3.3" fill="none" stroke="currentColor" opacity=".45"/><rect x="43" y="2" width="18" height="8" rx="2"/><path d="M64 4v4c.8-.3 1.4-1.1 1.4-2S64.8 4.3 64 4z" opacity=".5"/></svg></div><img src="/media/werk/van-langen-art-mobiel-780.webp?v=3" width="780" height="1600" decoding="async" alt="{t["werkmob"]}"></div></div></div></div>
    </a>
    <figcaption>{t["werkbij"]}. <a href="{t["werk"]}">{t["werklink"]} →</a></figcaption>
  </figure>
</div>

'''

def website(t):
    tg = "\n".join(f'    <div class="tile"><div class="e icn">{IC[i]}</div><h3>{k}</h3><p>{p}</p></div>' for i, k, p in t["tegels"])
    pl = "".join(f'<a href="{u}">{k}</a>' for u, k in t["pills"])
    st = "\n".join(f'    <li class="step"><b>{n}</b><h3>{k}</h3><p>{p}</p></li>' for n, (k, p) in enumerate(t["stappen"], 1))
    return f'''<section class="plain" id="website">
  <p class="kicker">{t["k1"]}</p>
  <h2 class="mid">{t["h2"]}</h2>
  <p class="lead">{t["l1"]}</p>
  <div class="trust drie">
{tg}
  </div>
  <nav class="bw-pills midden" aria-label="{t["pillab"]}">{pl}</nav>
</section>

{VOORBEELD_NL if t["fn"] == "index.html" else ""}<section class="plain" id="{t["wid"]}">
  <p class="kicker">{t["wk"]}</p>
  <h2 class="mid">{t["wh"]}</h2>
  <ol class="steps">
{st}
  </ol>
</section>

'''

def prijzen(t, s27, pkeuze):
    kaarten = []
    for n, (naam, bedrag, per, jaar, ex, punten, knop, pakket) in enumerate(t["plannen"]):
        hot = n == 1
        kaarten.append(f'''    <div class="plan{" hot" if hot else ""}">
      {f'<span class="pill">{t["aanb"]}</span>' if hot else ""}
      <h3>{naam}</h3><div class="price">{bedrag} <small>{per}</small></div><div class="mo">{jaar}</div>
      <p class="ex">{ex}</p>
      <ul>{"".join(f"<li>{p}</li>" for p in punten)}</ul>
      <a class="btn{"" if hot else " ghost"}" href="{t["form"]}" data-pakket="{pakket}">{knop}</a>
    </div>'''.replace("\n      \n", "\n"))
    return f'''{s27}<section class="plain" id="{t["pid"]}">
  <p class="kicker">{t["pk"]}</p>
  <h2 class="mid">{t["ph"]}</h2>
  <div class="plans">
{chr(10).join(kaarten)}
  </div>
  <p class="small">{t["pklein"]}</p>
  <p class="pk-tussen" id="{t["pvid"]}">{t["ptussen"]}</p>
{pkeuze}  <p class="knoppen"><a class="btn ghost" href="{t["palles"]}">{t["pallest"]}</a> <a class="btn ghost" href="{t["preken"]}">{t["prekent"]}</a></p>
</section>

'''

def ai(t, hd):
    return f'''<section class="plain" id="ai">
  <p class="kicker">{t["ak"]}</p>
  <h2 class="mid">{t["ah"]}</h2>
  <p class="lead">{t["al"]}</p>
{hd}  <span id="branches"></span>
</section>

'''

def formulier(t):
    vj = json.dumps(t["v"], ensure_ascii=False).replace("'", "&#39;")
    fid = t["form"][1:]
    en = t["fn"] != "index.html"
    nm, em, ak = (("Name *", "Email *", 'I agree to the <a href="/privacy.html">privacy statement</a>') if en else
                  ("Naam *", "E-mail *", 'Akkoord met de <a href="privacy.html">privacyverklaring</a>'))
    return f'''<section class="plain" id="{fid}">
  <p class="kicker">{t["rk"]}</p>
  <h2 class="mid">{t["rh"]}</h2>
  <p class="lead">{t["rl"]}</p>
  <form class="formbox" id="form" novalidate data-dank="{t["dank"]}">
    <fieldset class="f soort" data-soort='{vj}' data-onbekend="{t["onbekend"]}"><legend>{t["soort"]}</legend>
      <label><input type="radio" name="soort" value="web" checked><span>{t["s_web"]}</span></label><label><input type="radio" name="soort" value="ai"><span>{t["s_ai"]}</span></label><label><input type="radio" name="soort" value="x"><span>{t["s_x"]}</span></label>
    </fieldset>
    <div class="grid2">
      <div class="f"><label for="naam">{nm}</label><input id="naam" name="naam" required autocomplete="name"></div>
      <div class="f"><label for="email">{em}</label><input id="email" name="email" type="email" required autocomplete="email"></div>
    </div>
    <div class="f"><label for="taak">{t["v"]["web"][0]}</label><textarea id="taak" name="taak" required rows="2" placeholder="{t["v"]["web"][1]}"></textarea></div>
    <input type="hidden" id="bedrijf" name="bedrijf" value=""><input type="hidden" id="branche" name="branche" value="{"Other" if en else "Anders"}"><input type="hidden" id="pakket" name="pakket" value="Website">
    <input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
    <div class="f chk"><input id="ok" type="checkbox" required><label for="ok" style="margin:0">{ak}</label></div>
    <button class="btn" type="submit">{t["knop"]}</button>
    <p class="msg" id="msg" role="status"></p>
  </form>
</section>
'''

def iconen_en(s, nl):
    """EN-tegels kregen nog emoji's; zelfde lijniconen als NL, in dezelfde volgorde."""
    for en_id, nl_id in (("installers", "installateurs"), ("webshops", "webshops"), ("estate-agents", "makelaars"), ("accounting", "administratie"), ("salons", "salons")):
        bron = re.search(rf'<article class="block" id="{nl_id}".*?</article>', nl, re.S).group(0)
        ics = re.findall(r'<div class="e icn">(<svg.*?</svg>)</div>', bron)
        a = re.search(rf'<article class="block" id="{en_id}".*?</article>', s, re.S).group(0)
        assert len(ics) == 4 and len(re.findall(r'<div class="e">[^<]*</div>', a)) == 4, en_id
        it = iter(ics)
        b = re.sub(r'<div class="e">[^<]*</div>', lambda m: f'<div class="e icn">{next(it)}</div>', a)
        b = re.sub(r' style="--glow:[^"]*"', '', b)
        b = re.sub(r'<h2 class="big"><span style="[^"]*">(.*?)</span><br><span style="[^"]*">(.*?)</span></h2>', r'<h2 class="big">\1<br><span class="acc">\2</span></h2>', b)
        s = s.replace(a, b)
    for emo, i in (("🔒", "slot"), ("🧑‍💼", "duim"), ("🌍", "wereld")):
        s = een(s, f'<div class="e">{emo}</div>', f'<div class="e icn">{IC[i]}</div>')
    return s

def schema(s, t):
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    d = json.loads(m.group(1)); en = t["fn"] != "index.html"; cur = "USD" if en else "EUR"
    for g in d["@graph"]:
        if g["@type"] == "ProfessionalService":
            g["priceRange"] = "$49 - $590+ per month" if en else "€49 - €590+ per maand"
            g["description"] = ("Websites, custom tools and AI assistants for businesses worldwide." if en else
                                "Websites, tools op maat en AI-assistenten voor het mkb in Nederland en Vlaanderen.")
            if "knowsAbout" in g:
                g["knowsAbout"] = ["website laten maken", "webdesign", "website onderhoud"] + g["knowsAbout"]
        if g["@type"] == "FAQPage":
            g["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]
    i = next(k for k, g in enumerate(d["@graph"]) if g["@type"] == "Service")
    web = {"@type": "Service", "serviceType": "Small business website design" if en else "Website laten maken", "url": "https://toolmatch.nl" + t["site"],
           "provider": {"@type": "ProfessionalService", "name": "ToolMatch"}, "areaServed": d["@graph"][i]["areaServed"],
           "offers": [{"@type": "Offer", "name": p[0], "price": re.sub(r"[^0-9]", "", p[1]), "priceCurrency": cur} for p in t["plannen"]]}
    d["@graph"].insert(i, web)
    return s[:m.start(1)] + "\n" + json.dumps(d, ensure_ascii=False) + "\n" + s[m.end(1):]

def doe(taal, nl_orig):
    t = T[taal]; s = open(t["fn"], encoding="utf-8").read(); en = taal == "en"
    if M in s:
        print(taal, "al gedaan"); return
    if en: s = iconen_en(s, nl_orig)
    # kop van de pagina
    s = re.sub(r"<title>.*?</title>", f'<title>{t["title"]}</title>', s, count=1)
    for naam, attr, w in (("description", "name", t["desc"]), ("og:title", "property", t["ogt"]), ("og:description", "property", t["ogd"])):
        s, n = re.subn(rf'<meta {attr}="{naam}" content="[^"]*">', f'<meta {attr}="{naam}" content="{w}">', s, count=1); assert n == 1, naam
    s, n = re.subn(r'/style\.css\?v=\d+', f'/style.css?v={V}', s); assert n == 1
    s, n = re.subn(r'/app\.js\?v=\d+', f'/app.js?v={V}', s); assert n == 1
    s = schema(s, t)
    s = re.sub(r'(<a class="mini" href="#top"><i></i>TOOLMATCH</a>\s*<nav>).*?(</nav>)', lambda m: m.group(1) + t["nav"] + m.group(2), s, count=1, flags=re.S)
    # stukken die verhuizen
    hd = re.search(r'  <form class="hd".*?</form>\n', s, re.S).group(0); hd = re.sub(r'\s*<style>.*?</style>', '', hd, flags=re.S)
    s, s27 = knip(s, "<!--s27-->", "<!--/s27-->")
    pk = re.search(r'<!--prijskeuze-1-->\n<div class="pkeuze">.*?</div></div>\n', s, re.S).group(0)
    pk, n = re.subn(r'<div class="pk"><p class="pk-kop">(?:Ook een nieuwe website nodig\?|Need a new website too\?)</p>.*?</a></div>(</div>\n)$', r'\1', pk, flags=re.S); assert n == 1, "websitekaart"
    pk = een(pk, 'href="#pakketten"' if not en else 'href="#plans"', f'href="{t["palles"]}"')
    # oude hero, werkwijze, prijzen, aanvraag en vragen eruit
    s, _ = knip(s, '<div class="hero" id="top">', '\n</div>\n', "@@HERO@@")
    s, tick = knip(s, '<div class="ticker"', '</div></div>\n\n') if not en else (s, "")
    s, _ = knip(s, f'<section class="plain" id="{t["wid"]}">', '</section>\n\n')
    s, _ = knip(s, f'<section class="plain" id="{t["pid"]}">', '</section>\n\n')
    s, _ = knip(s, f'<section class="plain" id="{t["form"][1:]}">', '</section>\n', formulier(t))
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    s, n = re.subn(r'<div class="faq">.*?</div>\n?</section>', lambda m: f'<div class="faq">{faq}</div>\n</section>', s, count=1, flags=re.S); assert n == 1
    # Van Langen Art staat nu in de kop
    s, n = re.subn(r'<!--werk-->.*?<!--/werk-->\n', '', s, flags=re.S); assert n == 1
    s, n = re.subn(r'  <div class="nd">.*?</div>\n(?=</section>)', '', s, flags=re.S); assert n == 1
    afs = ""
    if not en:
        s, afs = knip(s, '<section class="plain" id="afspraken">', '</section>\n\n')
        for chip, kop, tekst, chip2, kop2, tekst2 in AFSPRAKEN:
            afs = een(afs, f"<span>{chip}</span>", f"<span>{chip2}</span>")
            afs = een(afs, f"<h3>{kop}</h3><p>{tekst}</p>", f"<h3>{kop2}</h3><p>{tekst2}</p>")
        s = een(s, "<h3>Jij drukt op de knop</h3><p>Wij bouwen alleen tools die concepten maken. Versturen doe jij.</p>",
                   "<h3>Jij keurt goed</h3><p>Je site gaat live na jouw akkoord. Tools maken concepten, versturen doe jij.</p>")
        s = een(s, "<h3>Jouw data</h3><p>AI-account op jouw naam, opslag in de EU, verwerkersovereenkomst.</p>",
                   "<h3>Jouw gegevens</h3><p>Je domein en mail blijven van jou. Klantgegevens staan in de EU, met verwerkersovereenkomst.</p>")
        s, _ = knip(s, '  <ul class="bw-tel">', '</ul>\n')
        s, knop = knip(s, '  <p><a class="btn ghost" href="/voorbeeldbibliotheek/">', '</p>\n')
        s = een(s, '<div class="bw-gal">', '<div class="bw-gal twee">')
        s = een(s, '  <div class="bw-erv" id="ervaringen"', knop.replace("<p>", '<p class="knoppen">') + '  <div class="bw-erv" id="ervaringen"')
        s = een(s, "AVG: verwerkersovereenkomst bij elke tool", "AVG: verwerkersovereenkomst inbegrepen")
    else:
        s = een(s, "<h3>You press the button</h3><p>We only build tools that create drafts. Sending is up to you.</p>",
                   "<h3>You approve</h3><p>Your site goes live after your OK. Tools create drafts, sending is up to you.</p>")
        s = een(s, "<h3>Your data</h3><p>AI account in your name, storage in the EU, data processing agreement.</p>",
                   "<h3>Your data</h3><p>Your domain and email stay yours. Customer data is stored in the EU, with a data processing agreement.</p>")
    s = een(s, "@@HERO@@\n" if "@@HERO@@\n" in s else "@@HERO@@", hero(t) + website(t) + prijzen(t, s27, pk) + afs + ai(t, hd))
    # link naar de werkwijze van een tool onder de branchevoorbeelden
    laatste = s.rindex("</article>") + len("</article>\n")
    s = s[:laatste] + t["ameer"] + "\n" + s[laatste:]
    # keuze in het formulier: stuurt label, voorbeeldtekst en het verborgen veld 'pakket' aan
    s = een(s, "</body>", SOORT_JS + "\n</body>")
    open(t["fn"], "w", encoding="utf-8").write(s); print(taal, "ok", len(s))

SOORT_JS = r'''<script>
/* Formulier: soort aanvraag (website, AI of nog niet zeker) */
addEventListener("DOMContentLoaded",function(){var f=document.querySelector("[data-soort]");if(!f)return;
var v=JSON.parse(f.dataset.soort),p=document.getElementById("pakket"),t=document.getElementById("taak"),l=document.querySelector("label[for=taak]");
function toon(k){f.querySelector("[value="+k+"]").checked=true;l.textContent=v[k][0];t.placeholder=v[k][1]}
function uit(){return !p.value||p.value===f.dataset.onbekend}
f.addEventListener("change",function(e){var k=e.target.value;toon(k);p.value=k==="web"?"Website":f.dataset.onbekend});
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("[data-pakket],[data-branche]");if(!a)return;
if(a.dataset.pakket)toon(/^Website/.test(a.dataset.pakket)?"web":"ai");else{toon("ai");if(/^Website/.test(p.value))p.value=f.dataset.onbekend}});
f.form.addEventListener("reset",function(){setTimeout(function(){toon("web");p.value="Website"},0)});
var q=new URLSearchParams(location.search);if(q.get("pakket")||q.get("branche")){if(!q.get("pakket"))p.value=f.dataset.onbekend;toon(/^Website/.test(p.value)?"web":uit()&&!q.get("branche")?"x":"ai")}
else{var h="";try{var r=new URL(document.referrer);if(r.host===location.host)h=r.pathname}catch(e){}
if(/^\/voorbeeld\//.test(h)){toon("x");p.value=f.dataset.onbekend}
else if(!/website/.test(h)&&/ai-|assist|telefoon|phone|antwoordservice|answering|receptionist|voicemail|doorschakelen|forwarding|offerte|quote|estimate|automatis|automate|klantportaal|portal|social-media|calculator|muse|bibliotheek|na-de-demo|after-the-demo/.test(h)){toon("ai");p.value=f.dataset.onbekend}}
});
</script>'''

if __name__ == "__main__":
    nl = open("index.html", encoding="utf-8").read()
    doe("nl", nl); doe("en", nl)
