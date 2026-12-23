# Nieuwe gids 4-12-2026: /gids/leadinfo-prijs/ (partnerblogs-inhaalslag, rij 2g). Uitgevoerd door build.py na nordvpn_ondernemers.py.
# Leadinfo: Daisycon-campagne 20609, goedgekeurd 3-12-2026. Partnerlink alleen uit PARTNERLINKS_PAGINA (js/lib/partnerlinks.js), landt op de tarievenpagina.
# Prijzen van leadinfo.com/nl/tarieven/, bekeken op 4-12-2026 (jaarlijkse facturatie). Geen bronregels of Bronnen-blok (huisregel 3-12).
# Inlinks (/websitebezoekers-herkennen/, /crm-klein-bedrijf/) en hubkaart (/gids/) komen pas aan het eind van build.py (leadinfo_inlinks), na de positionele bronankers.
LIP='/gids/leadinfo-prijs/'
LIP_UPD='2026-12-04'
LIP_PAD={LIP:LIP_UPD,'/gids/':LIP_UPD,'/websitebezoekers-herkennen/':LIP_UPD,'/crm-klein-bedrijf/':LIP_UPD}
_LI_PL=json.loads(subprocess.check_output(['node','--input-type=module','-e',
 "import {PARTNERLINKS_PAGINA} from './js/lib/partnerlinks.js'; console.log(JSON.stringify(PARTNERLINKS_PAGINA))"]))['leadinfo']
def LI_KNOP(tekst,pos):
    return f'<a class="btn" href="{E(_LI_PL)}" rel="sponsored nofollow noopener" target="_blank" data-vendor="leadinfo" data-cta="partner" data-pos="{pos}" aria-label="{tekst} (opent in een nieuw tabblad)">{tekst}</a>'

LIP_FAQ=[
 ('Wat kost Leadinfo per maand?','Starter kost € 69 per maand bij jaarlijkse betaling, voor maximaal 50 herkende bedrijven per maand. Scale begint bij € 159, Pro bij € 359.'),
 ('Kan ik Leadinfo gratis proberen?','Ja, 14 dagen, zonder creditcard.'),
 ('Ziet Leadinfo ook particulieren?','Nee. Leadinfo herkent alleen bedrijven. Bezoek van thuis en via internetproviders valt weg.'),
 ('Telt een bedrijf dat vaker terugkomt dubbel?','Nee, een bedrijf telt één keer per maand, ook als het vaker terugkomt.'),
]

LIP_BODY=met_noot(f'''      <div class="results">
      <p>{LI_KNOP('Probeer Leadinfo 14 dagen gratis','boven')}</p>
      </div>
''')+f'''      <h2 id="hoe">Hoe werkt Leadinfo?</h2>
      <p>Je zet een stukje code op je website. Leadinfo kijkt bij elk bezoek naar het IP-adres en zoekt op welk bedrijf erachter zit. Thuisgebruikers en internetproviders vallen af. Je ziet dus alleen bedrijven, met de pagina’s die ze bekeken en hoe lang.</p>
      <p>Daarmee weet je welk bedrijf drie keer je prijspagina bekeek. Dat is een warme lead om te bellen of te mailen. Je kunt de bedrijven doorzetten naar je CRM, zodat je verkoop er direct mee verder kan.</p>
      <h2 id="prijzen">Wat kost Leadinfo?</h2>
      <p>De prijs per maand hangt af van het pakket en van het aantal bedrijven dat je per maand herkent. Een bedrijf dat vaker terugkomt, telt één keer. Dit zijn de prijzen bij jaarlijkse betaling.</p>
      <div class="tbl" role="region" aria-label="Leadinfo-prijzen" tabindex="0">
        <table>
          <thead><tr><th scope="col">Pakket</th><th scope="col">Prijs per maand</th><th scope="col">Gebruikers</th><th scope="col">Voor wie</th></tr></thead>
          <tbody>
          <tr><th scope="row">Starter</th><td>€ 69 (tot 50 bedrijven), € 99 (51 tot 100)</td><td>3</td><td>Kleine website, eerste stap</td></tr>
          <tr><th scope="row">Scale</th><td>vanaf € 159 (tot 250 bedrijven)</td><td>10</td><td>Salesteam met CRM en advertenties</td></tr>
          <tr><th scope="row">Pro</th><td>vanaf € 359 (tot 750 bedrijven)</td><td>onbeperkt</td><td>Grote teams, Salesforce of Marketo</td></tr>
          </tbody>
        </table>
      </div>
      <p>Je kunt Leadinfo 14 dagen gratis proberen, zonder creditcard. In die twee weken zie je meteen hoeveel bedrijven je site bezoeken. Dat is ook het getal waarop je pakket wordt berekend.</p>
'''+met_noot(f'''      <div class="results">
      <article class="res">
        <h3>Leadinfo{PTAG}</h3>
        <p>Zie welke bedrijven je website bezoeken. 14 dagen gratis proberen, geen creditcard nodig.</p>
        <p>{LI_KNOP('Bekijk de tarieven van Leadinfo','kaart')}</p>
      </article>
      </div>
''')+f'''      <h2 id="pakketten">Wat zit er in elk pakket?</h2>
      <ul>
        <li><strong>Starter:</strong> 3 gebruikers, 3 automatiseringen, koppelingen met 67 CRM-pakketten en met Google Ads. Support per mail. Genoeg om te zien of het werkt voor je bedrijf.</li>
        <li><strong>Scale:</strong> 10 gebruikers, koppelingen met GA4, Looker Studio, LinkedIn Ads, HubSpot en Microsoft Dynamics, en schermopnames van bezoeken (7 dagen bewaard). Support ook per telefoon.</li>
        <li><strong>Pro:</strong> onbeperkt gebruikers, koppelingen met Salesforce en Marketo, mobiele nummers van contactpersonen en een vaste contactpersoon bij Leadinfo.</li>
      </ul>
      <p>Er zijn betaalde extra’s, zoals Autopilot (vanaf € 59 per maand) voor automatische opvolging en een chatbot (Leadbot, vanaf € 59).</p>
      <h2 id="loont">Wanneer loont Leadinfo?</h2>
      <p>Leadinfo past bij bedrijven die aan andere bedrijven verkopen en een website hebben met genoeg bezoek. Verkoop je aan consumenten, dan zie je vrijwel niets: thuisbezoek valt weg.</p>
      <p>Een simpele rekensom helpt. Kost Starter € 69 per maand en levert één extra klant per kwartaal genoeg op, dan verdien je het terug. Twijfel je, gebruik dan de 14 gratis dagen en kijk of er bekende namen tussen de bezoekers staan.</p>
      <h2 id="avg">Mag dit volgens de AVG?</h2>
      <p>Leadinfo toont bedrijfsgegevens, geen namen van personen. Toch moet je het in je privacyverklaring noemen en uitleggen waarom je het gebruikt. Leadinfo is ISO 27001-gecertificeerd. Meer over veilig werken met online tools lees je in {L('/gids/ai-veilig-gebruiken/','AI veilig gebruiken in je bedrijf')}.</p>
      <h2 id="alternatieven">Leadinfo of iets anders?</h2>
      <p>Op {L('/websitebezoekers-herkennen/','websitebezoekers herkennen')} vergelijk je Leadinfo met andere tools. Werk je nog zonder CRM, kijk dan eerst naar {L('/crm-klein-bedrijf/','een CRM voor een klein bedrijf')}, zodat je de leads ook kunt opvolgen.</p>
'''+met_noot(f'''      <div class="results">
      <p>{LI_KNOP('Probeer Leadinfo gratis','slot')}</p>
      </div>
''')

_lt='Leadinfo prijs: wat kost het en voor wie is het?'
_ld='Leadinfo kost vanaf € 69 per maand (Starter, tot 50 bedrijven), Scale vanaf € 159 en Pro vanaf € 359, bij jaarbetaling. 14 dagen gratis proberen.'
_ltitel='Leadinfo prijs en kosten: vanaf € 69 per maand'  # zoekvragen 'leadinfo prijzen/kosten' (zoekwoordenplan 21-12); prijzen leadinfo.com/nl/tarieven 24-12
_lb=LIP_BODY+faq_html(LIP_FAQ)+f'      <p class="note">Redactie ToolMatch · bijgewerkt op <time datetime="{LIP_UPD}">4 december 2026</time></p>\n'
_lg=[{"@type":"Article","@id":D+LIP+"#artikel","headline":_lt,"description":_ld,"inLanguage":"nl-NL","url":D+LIP,"mainEntityOfPage":D+LIP,"datePublished":LIP_UPD,"dateModified":LIP_UPD,"image":{"@type":"ImageObject","url":D+"/og.png","width":1200,"height":630},"author":{"@type":"Organization","name":"Redactie ToolMatch","@id":D+"/#organization"},"publisher":ORG},
  crumbs_ld([('Home','/'),('Gidsen','/gids/'),('Leadinfo prijs',LIP)]),faq_ld(LIP,LIP_FAQ)]
write(LIP.strip('/')+'/index.html',page(LIP,_ltitel,_ld,'Leadinfo prijs',_lt,'Leadinfo laat zien welke bedrijven je website bezoeken, ook als ze geen formulier invullen. Wat dat kost, hangt af van hoeveel bedrijven je per maand ziet. Hier lees je wat elk pakket kost, wat erin zit en wanneer het loont.',_lb,wide=True,extra=ldscript(_lg)))
SPOKES.append(LIP)

def leadinfo_inlinks():
    """Na apply_plan en de NOOT-datums: hubkaart /gids/, inlinks en datum 4-12 (bodywijziging, L7)."""
    g='gids/index.html'; h=open(g,encoding='utf-8').read()
    if LIP not in h:
        card='''      <article class="res">
        <h3><a href="/gids/leadinfo-prijs/">Leadinfo prijs: wat kost het en voor wie is het?</a></h3>
        <p>Zie welke bedrijven je website bezoeken: de pakketten van Leadinfo en wat ze per maand kosten.</p>
      </article>
'''
        a='        <h3><a href="/gids/nordvpn-voor-ondernemers/">'
        i=h.index(a); j=h.index('      </article>\n',i)+len('      </article>\n')
        h=h[:j]+card+h[j:]
        h,n=re.subn(r'("url": "https://toolmatch\.nl/gids/nordvpn-voor-ondernemers/"\n    \})',
               r'\1,\n    {\n     "@type": "ListItem",\n     "position": 9,\n     "name": "Leadinfo prijs: wat kost het en voor wie is het?",\n     "url": "https://toolmatch.nl/gids/leadinfo-prijs/"\n    }',h,count=1)
        assert n==1, 'ItemList /gids/'
        open(g,'w',encoding='utf-8').write(h)
    w='websitebezoekers-herkennen/index.html'; h=open(w,encoding='utf-8').read()
    if LIP not in h:
        # Eigen alinea na 'Past als' bij Leadinfo: de bestaande alinea's zijn beoordeelde bronfragmenten en blijven byte-gelijk.
        i=h.index('      <h3 id="leadinfo">'); j=h.index('<strong>Past als</strong>',i); k=h.index('</p>\n',j)+5
        h=h[:k]+'      <p>Wat elk pakket precies kost en wat erin zit, lees je in <a href="/gids/leadinfo-prijs/">Leadinfo prijs</a>.</p>\n'+h[k:]
        open(w,'w',encoding='utf-8').write(h)
    c='crm-klein-bedrijf/index.html'; h=open(c,encoding='utf-8').read()
    if LIP not in h:
        oud='<p>Nog niet zeker? <a href="/keuzehulp/">Doe de keuzehulp</a> en zie wat bij jouw situatie past.</p>'
        assert h.count(oud)==1, 'inlink crm'
        h=h.replace(oud,oud[:-4]+' Wil je ook weten welke bedrijven je website bezoeken, zodat je ze in je CRM kunt opvolgen? Lees <a href="/gids/leadinfo-prijs/">wat Leadinfo kost</a>.</p>')
        open(c,'w',encoding='utf-8').write(h)
    for u in ('/gids/','/websitebezoekers-herkennen/','/crm-klein-bedrijf/'):
        f=u.strip('/')+'/index.html'; _s=nuchter_html(open(f,encoding='utf-8').read(), vloer=LIP_UPD); open(f,'w',encoding='utf-8').write(_s)
    sm=open('sitemap.xml').read()
    for u in LIP_PAD: sm=re.sub(r'(<loc>'+re.escape(D+u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+LIP_UPD, sm)
    open('sitemap.xml','w').write(sm)
