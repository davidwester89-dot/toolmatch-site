# Nieuwe gidsen 16-12-2026 (partnerblogs-inhaalslag, TM rij 17 + 18): /gids/cal-com-gratis-of-betaald/ en /gids/metricool-prijzen/.
# Uitgevoerd door build.py na partnerblogs_1512.py. Partnerlinks uit PARTNERLINKS (js/lib/partnerlinks.js): Cal.com = refer-link (aanmelden),
# Metricool = i.mtr.cool-link (aanmelden). Geen bronregels of Bronnen-blok (huisregel 3-12).
# Cal.com: geen bedragen (Cal.com toont alleen dollars; TM-regel: geen USD op NL-pagina's). Feiten 16-12 op cal.com/nl/pricing: Free voor altijd,
# 1 gebruiker, onbeperkt links, Stripe/PayPal, 100+ apps, Calendly-import; Teams 14 dagen proef, jaarbetaling 25% korting. Calendly Free = 1 event type (16-12).
# Metricool-prijzen 16-12 (EUR, excl. btw, jaarbetaling): Starter €16 (5 merken) / €29 (10), Advanced €43/€69/€130 (15/25/50); maandbetaling Starter €20; tot 24% korting.
CCP='/gids/cal-com-gratis-of-betaald/'
MCP='/gids/metricool-prijzen/'
PB1612_UPD='2026-12-16'
PB1612_PAD={u:PB1612_UPD for u in (CCP,MCP,'/gids/','/online-afspraken-plannen/','/social-media-inplannen/','/gids/canva-voor-ondernemers/')}
def _pb_knop(vid,tekst,pos):
    return f'<a class="btn" href="{E(_PB_PL[vid])}" rel="sponsored nofollow noopener" target="_blank" data-vendor="{vid}" data-cta="partner" data-pos="{pos}" aria-label="{tekst} (opent in een nieuw tabblad)">{tekst}</a>'
def CC_KNOP(t,p): return _pb_knop('calcom',t,p)
def MC_KNOP(t,p): return _pb_knop('metricool',t,p)

# ---------- Cal.com ----------
CCP_FAQ=[
 ('Is Cal.com echt gratis?','Ja, voor één gebruiker. De gratis versie heeft geen tijdslimiet en onbeperkt planningslinks.'),
 ('Wat is het verschil tussen Cal.com en Calendly?','Bij Cal.com krijg je gratis onbeperkt planningslinks en betalen via Stripe of PayPal. Bij de gratis versie van Calendly is dat beperkt.'),
 ('Kan ik mijn Calendly-links overzetten?','Ja, Cal.com kan je Calendly-afspraken importeren.'),
 ('Wanneer heb ik Cal.com Teams nodig?','Als je afspraken verdeelt over meerdere mensen, of je boekingspagina zonder Cal.com-logo wilt.'),
]
CCP_BODY=_knopblok(CC_KNOP('Begin gratis met Cal.com','boven'))+'''      <h2 id="gratis">Wat kan de gratis versie?</h2>
      <p>De gratis versie blijft gratis, zonder tijdslimiet. Voor één gebruiker krijg je:</p>
      <ul>
        <li>onbeperkt planningslinks en gekoppelde agenda’s (Google, Outlook, Apple);</li>
        <li>herinneringen per mail en sms;</li>
        <li>betalen bij het boeken via Stripe of PayPal;</li>
        <li>meer dan 100 koppelingen, zoals Zoom, Google Meet en HubSpot;</li>
        <li>een app voor je telefoon en een browserextensie;</li>
        <li>je Calendly-afspraken importeren met één klik.</li>
      </ul>
      <p>Voor een zzp’er is dat vaak alles wat nodig is.</p>
'''+_kaart('Cal.com','Planningslinks voor je agenda. Gratis voor één gebruiker, zonder tijdslimiet.',CC_KNOP('Maak een gratis Cal.com-account','kaart'))+f'''      <h2 id="teams">Wanneer heb je Teams nodig?</h2>
      <p>Het betaalde pakket Teams is voor als je met meer mensen afspraken deelt. Je betaalt per gebruiker per maand, en per jaar ben je 25% goedkoper uit. Je krijgt onder meer:</p>
      <ul>
        <li>gedeelde beschikbaarheid: een klant ziet wanneer iemand van het team vrij is;</li>
        <li>round robin: afspraken worden eerlijk verdeeld over het team;</li>
        <li>afspraken met meerdere teamleden tegelijk;</li>
        <li>terugkerende afspraken;</li>
        <li>geen Cal.com-logo op je boekingspagina;</li>
        <li>formulieren die een klant naar de juiste persoon sturen.</li>
      </ul>
      <p>Je kunt Teams 14 dagen gratis proberen.</p>
      <h2 id="calendly">Cal.com of Calendly?</h2>
      <p>Bij Calendly is de gratis versie beperkt tot één type afspraak. Bij Cal.com maak je gratis zoveel links als je wilt. Cal.com is ook open source: je kunt zien hoe het werkt. Wil je betalen bij het boeken, dan kan dat bij Cal.com al gratis.</p>
      <p>Heb je diensten met verschillende duur, medewerkers en een kassa, zoals in een salon? Dan past een boekingssysteem beter. Zie {L('/boekingssysteem-salon/','een boekingssysteem voor je salon')} en {L('/gids/simplybook-prijzen/','de prijzen van SimplyBook.me')}. Alle planningstools naast elkaar staan op {L('/online-afspraken-plannen/','online afspraken laten inplannen')}.</p>
'''+_knopblok(CC_KNOP('Probeer Cal.com gratis','slot'))
_ct='Cal.com: gratis of betaald, wat heb je nodig?'
_cd='Is Cal.com gratis? Wat de gratis versie kan, wanneer je Teams nodig hebt en hoe Cal.com zich verhoudt tot Calendly.'
_cb=CCP_BODY+faq_html(CCP_FAQ)+f'      <p class="note">Redactie ToolMatch · bijgewerkt op <time datetime="{PB1612_UPD}">16 december 2026</time></p>\n'
_cg=[{"@type":"Article","@id":D+CCP+"#artikel","headline":_ct,"description":_cd,"inLanguage":"nl-NL","url":D+CCP,"mainEntityOfPage":D+CCP,"datePublished":PB1612_UPD,"dateModified":PB1612_UPD,"image":{"@type":"ImageObject","url":D+"/og.png","width":1200,"height":630},"author":{"@type":"Organization","name":"Redactie ToolMatch","@id":D+"/#organization"},"publisher":ORG},
  crumbs_ld([('Home','/'),('Gidsen','/gids/'),('Cal.com gratis of betaald',CCP)]),faq_ld(CCP,CCP_FAQ)]
write(CCP.strip('/')+'/index.html',page(CCP,_ct,_cd,'Cal.com gratis of betaald',_ct,'Cal.com is een planningstool waarmee klanten zelf een afspraak kiezen in je agenda. Veel mensen gebruiken het als gratis alternatief voor Calendly. De gratis versie kan voor één persoon bijna alles. Hier lees je wat je gratis krijgt en wanneer betalen zin heeft.',_cb,wide=True,extra=ldscript(_cg)))
SPOKES.append(CCP)

# ---------- Metricool ----------
MCP_FAQ=[
 ('Is Metricool gratis?','Ja, voor 1 merk en 20 geplande posts per maand. LinkedIn en X zitten niet in de gratis versie.'),
 ('Wat kost Metricool per maand?','Starter kost € 16 per maand voor 5 merken bij jaarlijkse betaling. Per maand betaal je vanaf € 20.'),
 ('Kan ik met Metricool op LinkedIn posten?','Ja, vanaf het pakket Starter.'),
 ('Werkt Metricool met Canva?','Ja, vanaf Starter koppel je Canva en Google Drive.'),
]
MCP_BODY=_knopblok(MC_KNOP('Begin gratis met Metricool','boven'))+'''      <h2 id="prijzen">Wat kost Metricool?</h2>
      <p>Een merk is één bedrijf of klant met al zijn accounts. Dit zijn de prijzen per maand bij jaarlijkse betaling, exclusief btw.</p>
      <div class="tbl" role="region" aria-label="Metricool-prijzen" tabindex="0">
        <table>
          <thead><tr><th scope="col">Pakket</th><th scope="col">Per maand</th><th scope="col">Merken</th></tr></thead>
          <tbody>
          <tr><th scope="row">Free</th><td>€ 0</td><td>1</td></tr>
          <tr><th scope="row">Starter</th><td>€ 16 / € 29</td><td>5 / 10</td></tr>
          <tr><th scope="row">Advanced</th><td>€ 43 / € 69 / € 130</td><td>15 / 25 / 50</td></tr>
          </tbody>
        </table>
      </div>
      <p>Betaal je per maand, dan begint Starter bij € 20. Per jaar betaal je tot 24% minder.</p>
'''+_kaart('Metricool','Posts inplannen en resultaten zien voor al je kanalen. Gratis voor één merk.',MC_KNOP('Bekijk de pakketten van Metricool','kaart'))+f'''      <h2 id="pakketten">Wat krijg je per pakket?</h2>
      <ul>
        <li><strong>Free:</strong> 1 merk, 20 geplande posts per maand, alle netwerken behalve LinkedIn en X, en 30 dagen statistieken. Er zit een AI-assistent in voor teksten.</li>
        <li><strong>Starter:</strong> onbeperkt posts inplannen, ook op LinkedIn. Rapporten als PDF of PowerPoint, een link-in-bio-pagina, al je oude statistieken en koppelingen met Canva en Google Drive.</li>
        <li><strong>Advanced:</strong> voor bureaus en teams. Rollen per teamlid, posts laten goedkeuren door een klant, statistieken van X, rapportsjablonen en koppelingen met Looker Studio, Zapier en Make.</li>
      </ul>
      <h2 id="kiezen">Welk pakket past?</h2>
      <p>Post je één of twee keer per week voor je eigen bedrijf, dan is Free vaak genoeg. Post je vaker, of wil je LinkedIn erbij, neem dan Starter. Dat is voor de meeste ondernemers de logische stap. Advanced is voor wie social media voor klanten doet.</p>
      <p>Maak je je posts in Canva? Dan zet je ze vanuit Metricool direct in je planning. Lees meer in {L('/gids/canva-voor-ondernemers/','Canva voor ondernemers')}. Hulp bij de teksten vind je in {L('/ai-tekst-schrijven/','teksten schrijven met AI')}.</p>
      <h2 id="vergelijken">Metricool of een andere planner?</h2>
      <p>Op {L('/social-media-inplannen/','social media inplannen')} zie je Metricool naast andere tools. Metricool valt op door de gratis versie en de lage prijs per merk.</p>
'''+_knopblok(MC_KNOP('Probeer Metricool gratis','slot'))
_mct='Metricool prijzen: gratis, Starter of Advanced?'
_mcd='Wat kost Metricool? De gratis versie, Starter en Advanced in euro, wat je per pakket krijgt en welk pakket past bij een klein bedrijf.'
_mcb=MCP_BODY+faq_html(MCP_FAQ)+f'      <p class="note">Redactie ToolMatch · bijgewerkt op <time datetime="{PB1612_UPD}">16 december 2026</time></p>\n'
_mcg=[{"@type":"Article","@id":D+MCP+"#artikel","headline":_mct,"description":_mcd,"inLanguage":"nl-NL","url":D+MCP,"mainEntityOfPage":D+MCP,"datePublished":PB1612_UPD,"dateModified":PB1612_UPD,"image":{"@type":"ImageObject","url":D+"/og.png","width":1200,"height":630},"author":{"@type":"Organization","name":"Redactie ToolMatch","@id":D+"/#organization"},"publisher":ORG},
  crumbs_ld([('Home','/'),('Gidsen','/gids/'),('Metricool prijzen',MCP)]),faq_ld(MCP,MCP_FAQ)]
write(MCP.strip('/')+'/index.html',page(MCP,_mct,_mcd,'Metricool prijzen',_mct,'Met Metricool plan je posts vooruit voor al je social media en zie je wat ze opleveren. Er is een gratis versie en twee betaalde pakketten. De prijs hangt af van hoeveel merken je beheert. Hier lees je wat elk pakket kost en wat je ervoor krijgt.',_mcb,wide=True,extra=ldscript(_mcg)))
SPOKES.append(MCP)

def partnerblogs_1612_inlinks():
    """Laatste stap: twee hubkaarten op /gids/, inlinks en datum 16-12 (bodywijziging, L7)."""
    g='gids/index.html'; h=open(g,encoding='utf-8').read()
    if CCP not in h:
        card=f'''      <article class="res">
        <h3><a href="{CCP}">{_ct}</a></h3>
        <p>Wat de gratis versie van Cal.com kan, wanneer je Teams nodig hebt en het verschil met Calendly.</p>
      </article>
      <article class="res">
        <h3><a href="{MCP}">{_mct}</a></h3>
        <p>Social media inplannen: de pakketten van Metricool in euro en wat je per pakket krijgt.</p>
      </article>
'''
        a=f'        <h3><a href="{GWP}">'
        i=h.index(a); j=h.index('      </article>\n',i)+len('      </article>\n')
        h=h[:j]+card+h[j:]
        h,n=re.subn(r'("url": "https://toolmatch\.nl/gids/gemini-google-workspace-prijs/"\n    \})',
               lambda m: m[1]+f',\n    {{\n     "@type": "ListItem",\n     "position": 13,\n     "name": "{_ct}",\n     "url": "{D+CCP}"\n    }},\n    {{\n     "@type": "ListItem",\n     "position": 14,\n     "name": "{_mct}",\n     "url": "{D+MCP}"\n    }}',h,count=1)
        assert n==1, 'ItemList /gids/'
        open(g,'w',encoding='utf-8').write(h)
    _inlink('online-afspraken-plannen/index.html','<strong>Past als</strong> je alleen werkt en gratis wilt beginnen, of later met een team.</a></p>\n',
            f'<strong>Past als</strong> je alleen werkt en gratis wilt beginnen, of later met een team.</a></p>\n        <p>Wat de gratis versie kan en wanneer je Teams nodig hebt, lees je in <a href="{CCP}">Cal.com: gratis of betaald</a>.</p>\n')
    _inlink('social-media-inplannen/index.html','<p><strong>Past als</strong> je plannen en analyseren wilt combineren; de gratis versie is zonder LinkedIn.</p>\n',
            f'<p><strong>Past als</strong> je plannen en analyseren wilt combineren; de gratis versie is zonder LinkedIn.</p>\n        <p>Alle pakketten en prijzen in euro zie je in <a href="{MCP}">Metricool prijzen</a>.</p>\n')
    _inlink('gids/canva-voor-ondernemers/index.html','      <p>Nog niet zeker welke tools bij jouw bedrijf passen? <a href="/keuzehulp/">Doe de keuzehulp</a>.</p>\n',
            f'      <p>Nog niet zeker welke tools bij jouw bedrijf passen? <a href="/keuzehulp/">Doe de keuzehulp</a>. Je ontwerpen uit Canva direct inplannen op al je kanalen? Lees wat dat kost in <a href="{MCP}">Metricool prijzen</a>.</p>\n')
    for u in PB1612_PAD:
        if u in (CCP,MCP): continue
        f=u.strip('/')+'/index.html'; _s=nuchter_html(open(f,encoding='utf-8').read(), vloer=PB1612_UPD); open(f,'w',encoding='utf-8').write(_s)
    sm=open('sitemap.xml').read()
    for u in PB1612_PAD: sm=re.sub(r'(<loc>'+re.escape(D+u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+PB1612_UPD, sm)
    open('sitemap.xml','w').write(sm)
