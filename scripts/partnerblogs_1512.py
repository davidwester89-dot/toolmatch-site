# Nieuwe gidsen 15-12-2026 (partnerblogs-inhaalslag, TM rij 15 + 16): /gids/make-voor-ondernemers/ en /gids/gemini-google-workspace-prijs/.
# Uitgevoerd door build.py na simplybook_prijzen.py. Partnerlinks uit PARTNERLINKS (js/lib/partnerlinks.js): Make = registratiepagina (pc-code),
# Google Workspace = Impact Advocate-link (aanmeldpagina Workspace, zelfde tabblad, geen target). Geen bronregels of Bronnen-blok (huisregel 3-12).
# Make: geen bedragen (Make toont alleen dollars; TM-regel: geen USD op NL-pagina's). Make-feiten 15-12 op make.com/en/pricing: Free 1.000 credits,
# 15 minuten, 2 actieve scenario's; 3.500+ apps; jaarbetaling tot 25% korting. Workspace-prijzen gelijk aan de NL-prijzen elders op de site.
# Hubkaarten en inlinks volgen als laatste stap in build.py (partnerblogs_1512_inlinks).
MKP='/gids/make-voor-ondernemers/'
GWP='/gids/gemini-google-workspace-prijs/'
PB1512_UPD='2026-12-15'
PB1512_PAD={u:PB1512_UPD for u in (MKP,GWP,'/gids/','/automatiseren-zonder-code/','/vergelijken/zapier-vs-make-vs-n8n/','/ai-assistenten/','/vergelijken/chatgpt-vs-gemini/','/gids/wat-kosten-ai-abonnementen/')}
_PB_PL=json.loads(subprocess.check_output(['node','--input-type=module','-e',
 "import {PARTNERLINKS} from './js/lib/partnerlinks.js'; console.log(JSON.stringify(PARTNERLINKS))"]))
def MK_KNOP(tekst,pos):
    return f'<a class="btn" href="{E(_PB_PL["make"])}" rel="sponsored nofollow noopener" target="_blank" data-vendor="make" data-cta="partner" data-pos="{pos}" aria-label="{tekst} (opent in een nieuw tabblad)">{tekst}</a>'
def GW_KNOP(tekst,pos):
    # Google Workspace: zelfde tabblad, nooit framen (PARTNERLINKS_ZELFDE_TAB).
    return f'<a class="btn" href="{E(_PB_PL["gemini"])}" rel="sponsored nofollow noopener" data-vendor="gemini" data-cta="partner" data-pos="{pos}" aria-label="{tekst}">{tekst}</a>'

def _knopblok(k): return met_noot(f'''      <div class="results">
      <p>{k}</p>
      </div>
''')
def _kaart(h,p,k): return met_noot(f'''      <div class="results">
      <article class="res">
        <h3>{h}{PTAG}</h3>
        <p>{p}</p>
        <p>{k}</p>
      </article>
      </div>
''')

# ---------- Make ----------
MKP_FAQ=[
 ('Is Make gratis?','Ja, het Free-pakket geeft 1.000 credits per maand. Daarmee kun je een paar kleine scenario’s laten draaien.'),
 ('Wat is een credit in Make?','Elke stap die Make uitvoert in een scenario kost credits. Hoe meer stappen en hoe vaker een scenario draait, hoe meer credits je gebruikt.'),
 ('Wat gebeurt er als mijn credits op zijn?','Dan stoppen je scenario’s tot de volgende maand, tenzij je credits bijkoopt of automatisch bijkopen aanzet.'),
 ('Moet ik kunnen programmeren?','Nee. Je bouwt scenario’s door blokken te slepen en te koppelen.'),
]
MKP_BODY=_knopblok(MK_KNOP('Begin gratis met Make','boven'))+f'''      <h2 id="hoe">Hoe werkt Make?</h2>
      <p>In Make bouw je een scenario. Dat is een reeks stappen op een tekenbord: als dit gebeurt, doe dan dat. Je sleept apps naar elkaar toe en kiest wat er moet gebeuren. Make werkt met meer dan 3.500 apps, zoals Gmail, Google Sheets, Moneybird, Shopify en Slack.</p>
      <p>Met filters en routers bepaal je wat er gebeurt in welke situatie. Bijvoorbeeld: een bestelling boven een bepaald bedrag gaat naar een andere lijst dan een kleine bestelling.</p>
      <h2 id="voorbeelden">Drie voorbeelden voor een klein bedrijf</h2>
      <ul>
        <li><strong>Offerteaanvragen:</strong> een formulier op je site maakt een regel in je klantenlijst en stuurt jou een melding.</li>
        <li><strong>Facturen:</strong> een betaalde bestelling in je webshop wordt automatisch een factuur in je boekhoudpakket.</li>
        <li><strong>Social media:</strong> een nieuw blog op je site staat meteen klaar als post in je planning.</li>
      </ul>
      <p>Meer ideeën voor mail en offertes staan in {L('/ai-mail-en-offertes/','AI voor mail en offertes')}.</p>
'''+_kaart('Make','Apps koppelen zonder code. Gratis te beginnen met 1.000 credits per maand.',MK_KNOP('Maak een gratis Make-account','kaart'))+f'''      <h2 id="pakketten">De pakketten</h2>
      <ul>
        <li><strong>Free:</strong> 1.000 credits per maand, alle apps en 2 actieve scenario’s. Een scenario draait hooguit elke 15 minuten. Genoeg om te proberen.</li>
        <li><strong>Core:</strong> onbeperkt actieve scenario’s en planning tot op de minuut. Voor de meeste kleine bedrijven het eerste betaalde pakket.</li>
        <li><strong>Pro:</strong> je scenario’s krijgen voorrang, en je kunt zoeken in de logboeken. Handig als er veel tegelijk draait.</li>
        <li><strong>Teams:</strong> samenwerken met rollen en gedeelde sjablonen.</li>
      </ul>
      <p>Betaal je per jaar, dan is een betaald pakket tot 25% goedkoper dan per maand.</p>
      <h2 id="credits">Hoe werken credits?</h2>
      <p>Elke stap die Make uitvoert, kost credits. Een scenario met vier stappen dat 100 keer per maand draait, gebruikt dus zo’n 400 credits. Zijn je credits op, dan stoppen je scenario’s tot je bijkoopt of de nieuwe maand begint. Zet daarom automatisch bijkopen aan als een scenario belangrijk is.</p>
      <p>Begin klein. Bouw één scenario, kijk een maand hoeveel credits het gebruikt en kies dan pas een pakket.</p>
      <h2 id="vergelijken">Make, Zapier of n8n?</h2>
      <p>Make is vaak goedkoper dan Zapier bij veel stappen, en makkelijker dan n8n als je niet technisch bent. Het hele verschil lees je in {L('/vergelijken/zapier-vs-make-vs-n8n/','Zapier vs Make vs n8n')}. Een overzicht van alle tools staat op {L('/automatiseren-zonder-code/','automatiseren zonder code')}.</p>
'''+_knopblok(MK_KNOP('Probeer Make gratis','slot'))
_mt='Make voor ondernemers: zo automatiseer je zonder code'
_md='Wat is Make en wat kost automatiseren? De pakketten Free, Core, Pro en Teams, hoe credits werken en drie voorbeelden voor een klein bedrijf.'
_mb=MKP_BODY+faq_html(MKP_FAQ)+f'      <p class="note">Redactie ToolMatch · bijgewerkt op <time datetime="{PB1512_UPD}">15 december 2026</time></p>\n'
_mg=[{"@type":"Article","@id":D+MKP+"#artikel","headline":_mt,"description":_md,"inLanguage":"nl-NL","url":D+MKP,"mainEntityOfPage":D+MKP,"datePublished":PB1512_UPD,"dateModified":PB1512_UPD,"image":{"@type":"ImageObject","url":D+"/og.png","width":1200,"height":630},"author":{"@type":"Organization","name":"Redactie ToolMatch","@id":D+"/#organization"},"publisher":ORG},
  crumbs_ld([('Home','/'),('Gidsen','/gids/'),('Make voor ondernemers',MKP)]),faq_ld(MKP,MKP_FAQ)]
write(MKP.strip('/')+'/index.html',page(MKP,_mt,_md,'Make voor ondernemers',_mt,'Met Make koppel je apps aan elkaar, zodat werk vanzelf gaat. Een nieuwe bestelling komt in je boekhouding, een formulier wordt een taak in je planning. Je hoeft niet te programmeren. Hier lees je hoe Make werkt, wat de pakketten zijn en hoe de kosten meegroeien.',_mb,wide=True,extra=ldscript(_mg)))
SPOKES.append(MKP)

# ---------- Google Workspace / Gemini ----------
GWP_FAQ=[
 ('Kost Gemini extra in Google Workspace?','Nee. Gemini zit in elk Business-pakket. Hoeveel je ermee kunt, hangt af van het pakket.'),
 ('Wat kost Google Workspace per gebruiker?','Business Starter kost € 6,80, Standard € 13,60 en Plus € 21,10 per gebruiker per maand bij een jaarcontract.'),
 ('Gebruikt Google mijn bedrijfsgegevens om Gemini te trainen?','Volgens Google niet. Gegevens in Workspace worden niet gebruikt om de AI te trainen.'),
 ('Kan ik Google Workspace gratis proberen?','Ja, 14 dagen.'),
]
GWP_BODY=_knopblok(GW_KNOP('Probeer Google Workspace 14 dagen gratis','boven'))+'''      <h2 id="prijzen">Wat kost Google Workspace?</h2>
      <p>Je betaalt per gebruiker per maand. Dit zijn de prijzen bij een contract van een jaar. Betaal je per maand zonder contract, dan ben je ongeveer 16% duurder uit: Starter kost dan € 8,10.</p>
      <div class="tbl" role="region" aria-label="Google Workspace-prijzen" tabindex="0">
        <table>
          <thead><tr><th scope="col">Pakket</th><th scope="col">Per gebruiker per maand</th><th scope="col">Opslag per gebruiker</th><th scope="col">Gemini</th></tr></thead>
          <tbody>
          <tr><th scope="row">Business Starter</th><td>€ 6,80</td><td>30 GB</td><td>Beperkt: in Gmail, plus de Gemini-app</td></tr>
          <tr><th scope="row">Business Standard</th><td>€ 13,60</td><td>2 TB</td><td>In Gmail, Documenten, Meet en meer</td></tr>
          <tr><th scope="row">Business Plus</th><td>€ 21,10</td><td>5 TB</td><td>Als Standard, met extra beveiliging</td></tr>
          </tbody>
        </table>
      </div>
'''+_kaart('Google Workspace met Gemini','Zakelijke mail, Drive en Gemini in één abonnement. 14 dagen gratis proberen.',GW_KNOP('Bekijk de pakketten van Google Workspace','kaart'))+f'''      <h2 id="gemini">Wat doet Gemini in Workspace?</h2>
      <ul>
        <li><strong>In Gmail:</strong> mails samenvatten en een antwoord voorstellen.</li>
        <li><strong>In Documenten en Spreadsheets</strong> (vanaf Standard): teksten schrijven en herschrijven, tabellen opzetten.</li>
        <li><strong>In Meet</strong> (vanaf Standard): aantekeningen maken tijdens een gesprek.</li>
        <li><strong>Gemini-app:</strong> een chat zoals ChatGPT. Google gebruikt je bedrijfsgegevens niet om de AI te trainen.</li>
      </ul>
      <h2 id="kiezen">Welk pakket past?</h2>
      <p><strong>Starter</strong> is genoeg als je vooral zakelijke mail en een AI-chat zoekt. <strong>Standard</strong> is voor de meeste kleine bedrijven de beste keuze: veel meer opslag, Gemini in al je documenten, gesprekken opnemen en een eigen afsprakenpagina. Die laatste kan een losse planningstool vervangen. Lees daarover meer in {L('/online-afspraken-plannen/','online afspraken laten inplannen')}.</p>
      <p><strong>Plus</strong> is pas nodig als je extra beveiliging of archivering moet regelen.</p>
      <h2 id="vergelijken">Gemini of ChatGPT?</h2>
      <p>Werk je al in Gmail en Google Drive, dan zit Gemini er gewoon bij. Gebruik je Microsoft 365, dan ligt Copilot meer voor de hand. Het verschil lees je in {L('/vergelijken/chatgpt-vs-gemini/','ChatGPT vs Gemini')} en in {L('/ai-assistenten/','AI-assistenten')}. Wat alle AI-abonnementen samen kosten, zie je in {L('/gids/wat-kosten-ai-abonnementen/','wat AI-abonnementen kosten')}.</p>
'''+_knopblok(GW_KNOP('Probeer Google Workspace gratis','slot'))
_gt='Gemini in Google Workspace: wat kost het per gebruiker?'
_gd='Wat kost Google Workspace met Gemini? Business Starter, Standard en Plus per gebruiker, welke AI je krijgt en welk pakket past bij een klein bedrijf.'
_gb=GWP_BODY+faq_html(GWP_FAQ)+f'      <p class="note">Redactie ToolMatch · bijgewerkt op <time datetime="{PB1512_UPD}">15 december 2026</time></p>\n'
_gg=[{"@type":"Article","@id":D+GWP+"#artikel","headline":_gt,"description":_gd,"inLanguage":"nl-NL","url":D+GWP,"mainEntityOfPage":D+GWP,"datePublished":PB1512_UPD,"dateModified":PB1512_UPD,"image":{"@type":"ImageObject","url":D+"/og.png","width":1200,"height":630},"author":{"@type":"Organization","name":"Redactie ToolMatch","@id":D+"/#organization"},"publisher":ORG},
  crumbs_ld([('Home','/'),('Gidsen','/gids/'),('Gemini in Google Workspace',GWP)]),faq_ld(GWP,GWP_FAQ)]
write(GWP.strip('/')+'/index.html',page(GWP,_gt,_gd,'Gemini in Google Workspace',_gt,'Gemini zit tegenwoordig in elk pakket van Google Workspace. Je hoeft er dus niet apart voor te betalen. Wat je krijgt verschilt wel per pakket. Hier zie je de prijs per gebruiker, welke AI erin zit en welk pakket past bij een klein bedrijf.',_gb,wide=True,extra=ldscript(_gg)))
SPOKES.append(GWP)

def _inlink(f,oud,nieuw):
    h=open(f,encoding='utf-8').read()
    if nieuw in h: return
    assert h.count(oud)==1, ('inlink', f, h.count(oud))
    open(f,'w',encoding='utf-8').write(h.replace(oud,nieuw))

def partnerblogs_1512_inlinks():
    """Laatste stap: twee hubkaarten op /gids/, inlinks en datum 15-12 (bodywijziging, L7)."""
    g='gids/index.html'; h=open(g,encoding='utf-8').read()
    if MKP not in h:
        card=f'''      <article class="res">
        <h3><a href="{MKP}">{_mt}</a></h3>
        <p>Apps koppelen zonder te programmeren: hoe Make werkt, de pakketten en hoe credits werken.</p>
      </article>
      <article class="res">
        <h3><a href="{GWP}">{_gt}</a></h3>
        <p>Business Starter, Standard en Plus per gebruiker, en welke AI van Gemini erin zit.</p>
      </article>
'''
        a='        <h3><a href="/gids/simplybook-prijzen/">'
        i=h.index(a); j=h.index('      </article>\n',i)+len('      </article>\n')
        h=h[:j]+card+h[j:]
        h,n=re.subn(r'("url": "https://toolmatch\.nl/gids/simplybook-prijzen/"\n    \})',
               lambda m: m[1]+f',\n    {{\n     "@type": "ListItem",\n     "position": 11,\n     "name": "{_mt}",\n     "url": "{D+MKP}"\n    }},\n    {{\n     "@type": "ListItem",\n     "position": 12,\n     "name": "{_gt}",\n     "url": "{D+GWP}"\n    }}',h,count=1)
        assert n==1, 'ItemList /gids/'
        open(g,'w',encoding='utf-8').write(h)
    _inlink('automatiseren-zonder-code/index.html','>Naar Make</a></p>\n      <p class="pnoot">Sommige links zijn partnerlinks.</p>\n',
            f'>Naar Make</a></p>\n      <p class="pnoot">Sommige links zijn partnerlinks.</p>\n      <p>Hoe Make werkt, welke pakketten er zijn en hoe credits werken, lees je in <a href="{MKP}">Make voor ondernemers</a>.</p>\n')
    _inlink('vergelijken/zapier-vs-make-vs-n8n/index.html','en meer over <a href="/gids/ai-veilig-gebruiken/">EU-hosting en je gegevens</a>.</li>',
            f'en meer over <a href="/gids/ai-veilig-gebruiken/">EU-hosting en je gegevens</a>. Hoe je met Make begint, staat in <a href="{MKP}">Make voor ondernemers</a>.</li>')
    _inlink('vergelijken/chatgpt-vs-gemini/index.html','bekijk welk Workspace-abonnement de functies heeft die je nodig hebt.</li>',
            f'bekijk welk Workspace-abonnement de functies heeft die je nodig hebt. Wat elk pakket per gebruiker kost, lees je in <a href="{GWP}">Gemini in Google Workspace</a>.</li>')
    _inlink('gids/wat-kosten-ai-abonnementen/index.html','met een contract van 1 jaar € 6,80.</li>',
            f'met een contract van 1 jaar € 6,80. Alle Workspace-pakketten naast elkaar zie je in <a href="{GWP}">Gemini in Google Workspace</a>.</li>')
    a='ai-assistenten/index.html'; h=open(a,encoding='utf-8').read()
    if GWP not in h:
        i=h.index('<article class="res tool" id="gemini">'); j=h.index('<strong>Past als</strong>',i); k=h.index('</p>\n',j)+5
        h=h[:k]+f'        <p>Wat Gemini per gebruiker kost en wat elk pakket biedt, lees je in <a href="{GWP}">Gemini in Google Workspace</a>.</p>\n'+h[k:]
        open(a,'w',encoding='utf-8').write(h)
    for u in PB1512_PAD:
        if u in (MKP,GWP): continue
        f=u.strip('/')+'/index.html'; _s=nuchter_html(open(f,encoding='utf-8').read(), vloer=PB1512_UPD); open(f,'w',encoding='utf-8').write(_s)
    sm=open('sitemap.xml').read()
    for u in PB1512_PAD: sm=re.sub(r'(<loc>'+re.escape(D+u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+PB1512_UPD, sm)
    open('sitemap.xml','w').write(sm)
