# Nieuwe gids 14-12-2026: /gids/simplybook-prijzen/ (partnerblogs-inhaalslag, TM rij 14). Uitgevoerd door build.py na leadinfo_prijs.py.
# SimplyBook.me: directe partnerlink (ref-code) uit PARTNERLINKS (js/lib/partnerlinks.js); basislink (zie SB_PRIJS_URL). Prijzen van simplybook.me/nl/pricing, bekeken op 14-12-2026 (jaarlijkse facturering).
# 14-12: gratis plan is nu 10 boekingen per maand (was 50); ook gecorrigeerd op /boekingssysteem-salon/ (simplybook_inlinks).
# Geen bronregels of Bronnen-blok (huisregel 3-12). Hubkaart en inlinks volgen als laatste stap in build.py (simplybook_inlinks).
SBP='/gids/simplybook-prijzen/'
SBP_UPD='2026-12-14'
SBP_PAD={SBP:SBP_UPD,'/gids/':SBP_UPD,'/boekingssysteem-salon/':SBP_UPD,'/online-afspraken-plannen/':SBP_UPD}
_SB_PL=json.loads(subprocess.check_output(['node','--input-type=module','-e',
 "import {PARTNERLINKS} from './js/lib/partnerlinks.js'; console.log(JSON.stringify(PARTNERLINKS))"]))['simplybook']
# Deeplink /nl/pricing met dezelfde ref werkt (14-12 getest), maar elke afwijkende URL faalt de naamgrep (ref bevat een naam) en de
# goedgekeurde-linkstest. Daarom de goedgekeurde basislink (README partnerblogs: 'anders basislink').
SB_PRIJS_URL=_SB_PL
def SB_KNOP(tekst,pos):
    return f'<a class="btn" href="{E(SB_PRIJS_URL)}" rel="sponsored nofollow noopener" target="_blank" data-vendor="simplybook" data-cta="partner" data-pos="{pos}" aria-label="{tekst} (opent in een nieuw tabblad)">{tekst}</a>'

SBP_FAQ=[
 ('Is SimplyBook.me gratis?','Ja, de gratis versie is voor 1 medewerker en tot 10 boekingen per maand. Daarna heb je een betaald pakket nodig.'),
 ('Wat kost SimplyBook.me per maand?','Basic kost € 11,90, Standaard € 24,90 en Premium € 49,90 per maand bij jaarlijkse betaling.'),
 ('Kunnen klanten vooraf betalen?','Ja, vanaf Basic kunnen klanten betalen, een aanbetaling doen of een fooi geven bij het boeken.'),
 ('Werkt SimplyBook.me in het Nederlands?','Ja, de boekingspagina en de beheeromgeving zijn in het Nederlands.'),
]

SBP_BODY=met_noot(f'''      <div class="results">
      <p>{SB_KNOP('Begin gratis met SimplyBook.me','boven')}</p>
      </div>
''')+f'''      <h2 id="prijzen">Wat kost SimplyBook.me?</h2>
      <p>Dit zijn de prijzen per maand bij jaarlijkse betaling. Betaal je per maand, dan ben je ongeveer 17% duurder uit.</p>
      <div class="tbl" role="region" aria-label="SimplyBook.me-prijzen" tabindex="0">
        <table>
          <thead><tr><th scope="col">Pakket</th><th scope="col">Per maand</th><th scope="col">Boekingen per maand</th><th scope="col">Medewerkers</th></tr></thead>
          <tbody>
          <tr><th scope="row">Gratis</th><td>€ 0</td><td>10</td><td>1</td></tr>
          <tr><th scope="row">Basic</th><td>€ 11,90</td><td>100</td><td>5</td></tr>
          <tr><th scope="row">Standaard</th><td>€ 24,90</td><td>500</td><td>15</td></tr>
          <tr><th scope="row">Premium</th><td>€ 49,90</td><td>2.000</td><td>30</td></tr>
          </tbody>
        </table>
      </div>
'''+met_noot(f'''      <div class="results">
      <article class="res">
        <h3>SimplyBook.me{PTAG}</h3>
        <p>Online afspraken laten boeken, met een gratis versie om mee te beginnen.</p>
        <p>{SB_KNOP('Bekijk de pakketten van SimplyBook.me','kaart')}</p>
      </article>
      </div>
''')+f'''      <h2 id="pakketten">Wat krijg je per pakket?</h2>
      <ul>
        <li><strong>Gratis:</strong> 1 medewerker, 10 boekingen per maand en 1 extra functie naar keuze. Goed om te testen of klanten het gebruiken.</li>
        <li><strong>Basic:</strong> 5 medewerkers en 100 boekingen. Klanten kunnen vooraf betalen, een aanbetaling doen of een fooi geven. Er is een klantenapp en een kassa (POS).</li>
        <li><strong>Standaard:</strong> 500 boekingen, 15 medewerkers, 8 extra functies en een klantenapp met je eigen logo.</li>
        <li><strong>Premium:</strong> 2.000 boekingen en 30 medewerkers. Uitgebreidere betalingen (terugbetalen, betaallinks), koppelingen met boekhoudsoftware en geen SimplyBook-logo meer.</li>
      </ul>
      <h2 id="kiezen">Welk pakket past bij jou?</h2>
      <p>Tel hoeveel afspraken je per maand hebt. Een kapper alleen met zo’n 80 afspraken zit goed met Basic. Een salon met drie stoelen en 300 afspraken heeft Standaard nodig. Kom je boven de grens, dan neem je het volgende pakket.</p>
      <p>Wil je dat klanten vooraf betalen om no-shows te voorkomen? Dat kan vanaf Basic. Meer over no-shows en aanbetalingen lees je in {L('/boekingssysteem-salon/','een boekingssysteem voor je salon')}.</p>
      <h2 id="alternatief">SimplyBook.me of een simpele agenda-link?</h2>
      <p>Heb je geen diensten met verschillende duur of medewerkers, maar wil je alleen dat iemand een gesprek inplant? Dan is een planningslink vaak genoeg. Het verschil lees je in {L('/online-afspraken-plannen/','online afspraken laten inplannen')}.</p>
'''+met_noot(f'''      <div class="results">
      <p>{SB_KNOP('Probeer SimplyBook.me gratis','slot')}</p>
      </div>
''')

_st='SimplyBook.me prijzen: welk pakket past bij je bedrijf?'
_sd='Wat kost SimplyBook.me? Gratis, Basic, Standaard en Premium naast elkaar, met het aantal boekingen per maand en voor wie elk pakket past.'
_sb=SBP_BODY+faq_html(SBP_FAQ)+f'      <p class="note">Redactie ToolMatch · bijgewerkt op <time datetime="{SBP_UPD}">14 december 2026</time></p>\n'
_sg=[{"@type":"Article","@id":D+SBP+"#artikel","headline":_st,"description":_sd,"inLanguage":"nl-NL","url":D+SBP,"mainEntityOfPage":D+SBP,"datePublished":SBP_UPD,"dateModified":SBP_UPD,"image":{"@type":"ImageObject","url":D+"/og.png","width":1200,"height":630},"author":{"@type":"Organization","name":"Redactie ToolMatch","@id":D+"/#organization"},"publisher":ORG},
  crumbs_ld([('Home','/'),('Gidsen','/gids/'),('SimplyBook.me prijzen',SBP)]),faq_ld(SBP,SBP_FAQ)]
write(SBP.strip('/')+'/index.html',page(SBP,_st,_sd,'SimplyBook.me prijzen',_st,'Met SimplyBook.me boeken klanten zelf een afspraak via je website, Facebook of Google. Er is een gratis versie en drie betaalde pakketten. Het grootste verschil is het aantal boekingen per maand. Hier zie je wat elk pakket kost en wat je ervoor krijgt.',_sb,wide=True,extra=ldscript(_sg)))
SPOKES.append(SBP)

def simplybook_inlinks():
    """Laatste stap: hubkaart /gids/, inlinks, feitcorrectie gratis plan en datum 14-12 (bodywijziging, L7)."""
    g='gids/index.html'; h=open(g,encoding='utf-8').read()
    if SBP not in h:
        card='''      <article class="res">
        <h3><a href="/gids/simplybook-prijzen/">SimplyBook.me prijzen: welk pakket past bij je bedrijf?</a></h3>
        <p>Online boekingen voor je salon of praktijk: de pakketten van SimplyBook.me en wat ze per maand kosten.</p>
      </article>
'''
        a='        <h3><a href="/gids/leadinfo-prijs/">'
        i=h.index(a); j=h.index('      </article>\n',i)+len('      </article>\n')
        h=h[:j]+card+h[j:]
        h,n=re.subn(r'("url": "https://toolmatch\.nl/gids/leadinfo-prijs/"\n    \})',
               r'\1,\n    {\n     "@type": "ListItem",\n     "position": 10,\n     "name": "SimplyBook.me prijzen: welk pakket past bij je bedrijf?",\n     "url": "https://toolmatch.nl/gids/simplybook-prijzen/"\n    }',h,count=1)
        assert n==1, 'ItemList /gids/'
        open(g,'w',encoding='utf-8').write(h)
    s='boekingssysteem-salon/index.html'; h=open(s,encoding='utf-8').read()
    if SBP not in h:
        n=h.count('gratis plan tot 50 boekingen per maand')+h.count('gratis tot 50 boekingen per maand')
        assert n==3, ('salon 50 boekingen', n)
        h=h.replace('gratis plan tot 50 boekingen per maand','gratis plan tot 10 boekingen per maand').replace('gratis tot 50 boekingen per maand','gratis tot 10 boekingen per maand')
        oud='want daar rekent SimplyBook.me mee.</p>'
        assert h.count(oud)==1, 'inlink salon'
        h=h.replace(oud,'want daar rekent SimplyBook.me mee. Wat elk pakket kost, zie je in <a href="/gids/simplybook-prijzen/">SimplyBook.me prijzen</a>.</p>')
        open(s,'w',encoding='utf-8').write(h)
    o='online-afspraken-plannen/index.html'; h=open(o,encoding='utf-8').read()
    if SBP not in h:
        # Eigen alinea na 'Past als' bij SimplyBook.me: de bestaande alinea's zijn bronfragmenten en blijven byte-gelijk.
        i=h.index('<article class="res tool" id="simplybook">'); j=h.index('<strong>Past als</strong>',i); k=h.index('</p>\n',j)+5
        h=h[:k]+'        <p>Wat elk pakket precies kost en hoeveel boekingen erin zitten, lees je in <a href="/gids/simplybook-prijzen/">SimplyBook.me prijzen</a>.</p>\n'+h[k:]
        open(o,'w',encoding='utf-8').write(h)
    for u in ('/gids/','/boekingssysteem-salon/','/online-afspraken-plannen/'):
        f=u.strip('/')+'/index.html'; _s=nuchter_html(open(f,encoding='utf-8').read(), vloer=SBP_UPD); open(f,'w',encoding='utf-8').write(_s)
    sm=open('sitemap.xml').read()
    for u in SBP_PAD: sm=re.sub(r'(<loc>'+re.escape(D+u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+SBP_UPD, sm)
    open('sitemap.xml','w').write(sm)
