# Nieuwe gidsen 17-12-2026 (partnerblogs-inhaalslag, TM rij 19 + 20): /gids/trengo-prijzen/ en /gids/hostinger-vs-wix/.
# Uitgevoerd door build.py na partnerblogs_1612.py. Partnerlinks: Trengo uit PARTNERLINKS (demo-aanvraag), Hostinger (Daisycon-deeplink
# website-maken-met-ai) en Wix (Impact, link niet aanpassen) uit PARTNERLINKS_PAGINA. Geen bronregels of Bronnen-blok (huisregel 3-12).
# Trengo-prijzen 17-12 op trengo.com/nl/prijzen (jaarbetaling, EUR): Base € 119 (3 gebr., max 5, 1.200 gesprekken/jaar), Boost € 299 (10, max 100,
# 6.000), Pro € 499 (20, 18.000); per maand tot 20% duurder; AI in Base als extra.
# Hostinger 17-12 (hostinger.com/nl/website-maken-met-ai): verlengprijs Premium € 9,99, Unlimited € 16,99 p/m (actieprijzen bewust niet genoemd);
# 30 dagen geld terug. Wix 17-12 (nl.wix.com/pricing, jaarabonnement, excl. toeslagen): Light € 14, Core € 25, Business € 34 (actie 50% niet genoemd);
# 14 dagen geld terug.
TRP='/gids/trengo-prijzen/'
HWP='/gids/hostinger-vs-wix/'
PB1712_UPD='2026-12-17'
PB1712_PAD={u:PB1712_UPD for u in (TRP,HWP,'/gids/','/ai-chatbot-website/','/ai-website-maken/')}
_PB_PLP=json.loads(subprocess.check_output(['node','--input-type=module','-e',
 "import {PARTNERLINKS_PAGINA} from './js/lib/partnerlinks.js'; console.log(JSON.stringify(PARTNERLINKS_PAGINA))"]))
def _pb_knop2(href,vid,tekst,pos):
    return f'<a class="btn" href="{E(href)}" rel="sponsored nofollow noopener" target="_blank" data-vendor="{vid}" data-cta="partner" data-pos="{pos}" aria-label="{tekst} (opent in een nieuw tabblad)">{tekst}</a>'
def TR_KNOP(t,p): return _pb_knop2(_PB_PL['trengo'],'trengo',t,p)
def HO_KNOP(t,p): return _pb_knop2(_PB_PLP['hostinger'],'hostinger',t,p)
def WX_KNOP(t,p): return _pb_knop2(_PB_PLP['wix'],'wix',t,p)

# ---------- Trengo ----------
TRP_FAQ=[
 ('Wat kost Trengo per maand?','Base kost € 119 per maand bij jaarlijkse betaling, Boost € 299 en Pro € 499.'),
 ('Welke kanalen kan ik koppelen?','Onder meer e-mail, WhatsApp, live chat op je website, Instagram, Facebook Messenger en telefonie.'),
 ('Zit AI in elk pakket?','In Base is AI een betaalde extra. In Boost en Pro zitten automatisering en AI erin.'),
 ('Kan ik Trengo eerst zien?','Ja, je kunt een gratis demo aanvragen.'),
]
TRP_BODY=_knopblok(TR_KNOP('Vraag een demo van Trengo aan','boven'))+'''      <h2 id="wat">Wat doet Trengo?</h2>
      <p>Vragen komen bij een klein bedrijf overal binnen. Een klant appt, een ander mailt, een derde stuurt een bericht via Instagram. In Trengo komen die samen in één gedeelde inbox. Je wijst een gesprek toe aan een collega, ziet de hele geschiedenis van een klant en gebruikt vaste antwoorden voor veelgestelde vragen.</p>
      <p>Met automatisering en AI kan Trengo vragen sorteren, standaardvragen zelf beantwoorden en gesprekken naar de juiste persoon sturen.</p>
      <h2 id="prijzen">Wat kost Trengo?</h2>
      <p>Dit zijn de prijzen per maand bij jaarlijkse betaling. Per maand betaal je tot 20% meer.</p>
      <div class="tbl" role="region" aria-label="Trengo-prijzen" tabindex="0">
        <table>
          <thead><tr><th scope="col">Pakket</th><th scope="col">Per maand</th><th scope="col">Gebruikers</th><th scope="col">Gesprekken per jaar</th></tr></thead>
          <tbody>
          <tr><th scope="row">Base</th><td>€ 119</td><td>3 (max 5)</td><td>1.200</td></tr>
          <tr><th scope="row">Boost</th><td>€ 299</td><td>10 (max 100)</td><td>6.000</td></tr>
          <tr><th scope="row">Pro</th><td>€ 499</td><td>20</td><td>18.000</td></tr>
          </tbody>
        </table>
      </div>
'''+_kaart('Trengo','Mail, WhatsApp, chat en social in één inbox voor je team.',TR_KNOP('Plan een demo met Trengo','kaart'))+f'''      <h2 id="pakketten">Welk pakket past?</h2>
      <ul>
        <li><strong>Base:</strong> de gedeelde inbox voor al je kanalen, voor een klein team. AI en automatisering kun je los erbij nemen. 1.200 gesprekken per jaar is ongeveer 100 per maand.</li>
        <li><strong>Boost:</strong> automatisering en AI zitten erin, voor 10 gebruikers en 6.000 gesprekken per jaar. Voor een webshop of dienstverlener met dagelijks veel vragen.</li>
        <li><strong>Pro:</strong> voor grotere teams, met uitgebreidere koppelingen en beveiliging, en support via chat en telefoon.</li>
      </ul>
      <h2 id="loont">Wanneer loont Trengo?</h2>
      <p>Beantwoord je alleen een paar mails per dag, dan is je gewone mailbox genoeg. Trengo loont als meerdere mensen klantvragen beantwoorden en die via verschillende kanalen binnenkomen. Dan scheelt het zoeken, dubbel antwoorden en vergeten berichten.</p>
      <p>Wil je vooral dat een chatbot op je website vragen opvangt? Kijk dan ook naar {L('/ai-chatbot-website/','een chatbot op je website')}. Wil je klantgegevens en verkoopkansen bijhouden, lees dan {L('/crm-klein-bedrijf/','een CRM voor een klein bedrijf')}. Hoe je offertes en mails sneller beantwoordt, lees je in {L('/ai-mail-en-offertes/','AI voor mail en offertes')}.</p>
'''+_knopblok(TR_KNOP('Vraag een demo van Trengo aan','slot'))
_tt='Trengo prijzen: wat kost een gedeelde inbox voor klantenservice?'
_td='Wat kost Trengo? Base, Boost en Pro per maand, hoeveel gesprekken en gebruikers erin zitten en wanneer AI en automatisering lonen.'
_tb=TRP_BODY+faq_html(TRP_FAQ)+f'      <p class="note">Redactie ToolMatch · bijgewerkt op <time datetime="{PB1712_UPD}">17 december 2026</time></p>\n'
_tg=[{"@type":"Article","@id":D+TRP+"#artikel","headline":_tt,"description":_td,"inLanguage":"nl-NL","url":D+TRP,"mainEntityOfPage":D+TRP,"datePublished":PB1712_UPD,"dateModified":PB1712_UPD,"image":{"@type":"ImageObject","url":D+"/og.png","width":1200,"height":630},"author":{"@type":"Organization","name":"Redactie ToolMatch","@id":D+"/#organization"},"publisher":ORG},
  crumbs_ld([('Home','/'),('Gidsen','/gids/'),('Trengo prijzen',TRP)]),faq_ld(TRP,TRP_FAQ)]
write(TRP.strip('/')+'/index.html',page(TRP,'Trengo prijzen: wat kost een gedeelde inbox?',_td,'Trengo prijzen',_tt,'Trengo zet al je klantvragen in één inbox: mail, WhatsApp, chat op je website, Instagram en Facebook. Je team ziet wie wat oppakt, en niets blijft liggen. Hier lees je wat Trengo kost, hoeveel gesprekken erin zitten en welk pakket past.',_tb,wide=True,extra=ldscript(_tg)))
SPOKES.append(TRP)

# ---------- Hostinger vs Wix ----------
HWP_FAQ=[
 ('Is Hostinger goedkoper dan Wix?','Ja. Na de eerste periode betaal je bij Hostinger Premium € 9,99 per maand. Het goedkoopste betaalde pakket van Wix, Light, kost € 14 per maand.'),
 ('Kan ik bij Wix gratis een website maken?','Ja, maar dan staat er Wix-reclame op je site en heb je geen eigen domein.'),
 ('Welke is beter voor een webshop?','Voor een paar producten werken beide. Voor een groeiende webshop is Wix Business sterker.'),
 ('Zit zakelijke mail erbij?','Bij Hostinger wel, het eerste jaar gratis. Bij Wix regel je mail apart.'),
]
HWP_BODY=_knopblok(HO_KNOP('Bekijk Hostinger','boven')+' '+WX_KNOP('Bekijk Wix','boven'))+'''      <h2 id="kort">Het verschil in het kort</h2>
      <ul>
        <li><strong>Hostinger</strong> is goedkoop en simpel. Je krijgt hosting, een domein voor het eerste jaar en zakelijke mail erbij. Goed voor een nette bedrijfssite.</li>
        <li><strong>Wix</strong> is duurder, maar je kunt meer: afspraken, een uitgebreide webshop, ledenomgeving en veel apps. Goed als je site moet meegroeien.</li>
      </ul>
      <h2 id="prijzen">Wat kosten ze?</h2>
      <p>Hostinger rekent met een lage prijs voor de eerste periode en daarna een vaste verlengprijs. Wix heeft vaste maandprijzen bij een jaarabonnement. Hieronder staan de prijzen per maand die je na de eerste periode betaalt, exclusief btw.</p>
      <div class="tbl" role="region" aria-label="Prijzen Hostinger en Wix" tabindex="0">
        <table>
          <thead><tr><th scope="col">Pakket</th><th scope="col">Per maand</th><th scope="col">Belangrijkste</th></tr></thead>
          <tbody>
          <tr><th scope="row">Hostinger Premium</th><td>€ 9,99</td><td>Tot 3 sites, 2 mailboxen per site, domein 1 jaar gratis</td></tr>
          <tr><th scope="row">Hostinger Unlimited</th><td>€ 16,99</td><td>Onbeperkt sites en mailboxen, webshop 1 jaar gratis</td></tr>
          <tr><th scope="row">Wix Light</th><td>€ 14</td><td>Eigen domein, geen Wix-reclame, 2 GB</td></tr>
          <tr><th scope="row">Wix Core</th><td>€ 25</td><td>Betalingen ontvangen, basiswebshop, 50 GB</td></tr>
          <tr><th scope="row">Wix Business</th><td>€ 34</td><td>Volledige webshop, 100 GB</td></tr>
          </tbody>
        </table>
      </div>
      <p>Bij Hostinger kun je 30 dagen je geld terugvragen, bij Wix 14 dagen. Wix heeft ook een gratis versie, maar daar staat Wix-reclame op en je hebt geen eigen domein.</p>
'''+met_noot(f'''      <div class="results">
      <article class="res">
        <h3>Hostinger{PTAG}</h3>
        <p>AI-websitebouwer met hosting, domein en mail erbij. Laagste prijs.</p>
        <p>{HO_KNOP('Bekijk de AI-websitebouwer van Hostinger','kaart')}</p>
      </article>
      <article class="res">
        <h3>Wix{PTAG}</h3>
        <p>AI-websitebouwer met veel apps, afspraken en webshop. Groeit mee.</p>
        <p>{WX_KNOP('Bekijk de pakketten van Wix','kaart')}</p>
      </article>
      </div>
''')+f'''      <h2 id="ai">Wat doet de AI?</h2>
      <p>Bij <strong>Hostinger</strong> beantwoord je een paar vragen over je bedrijf. De AI maakt een site met teksten en afbeeldingen, die je daarna aanpast in een simpele editor. Er zitten ook AI-hulpjes in voor teksten, een logo en zoekmachines.</p>
      <p>Bij <strong>Wix</strong> voer je een gesprek met de AI over wat je site moet doen. Daarna kies je uit voorstellen en pas je alles aan. De editor geeft meer vrijheid, maar vraagt ook meer tijd om te leren.</p>
      <h2 id="webshop">En een webshop?</h2>
      <p>Wil je een paar producten verkopen, dan kan dat bij allebei. Bij Hostinger zit de webshop in Unlimited, bij Wix kun je betalingen ontvangen vanaf Core. Verkoop je veel producten, of wil je later uitbreiden met voorraad en verzending, dan is Wix Business sterker. Meer over Hostinger als webshop lees je op ShopMatch: <a href="https://shopmatch.nl/blog/hostinger-website-webshop-kosten/" rel="noopener">Hostinger: website of webshop</a>.</p>
      <h2 id="kiezen">Welke past bij jou?</h2>
      <ul>
        <li><strong>Kies Hostinger</strong> als je een simpele, goedkope bedrijfssite wilt met mail erbij, en je die snel online wilt hebben.</li>
        <li><strong>Kies Wix</strong> als je site meer moet doen: afspraken laten boeken, een webshop, een blog of een klantenomgeving.</li>
      </ul>
      <p>Meer AI-websitebouwers naast elkaar zie je op {L('/ai-website-maken/','een website maken met AI')}. Staat je site online, dan wil je weten wie er komt. Lees daarvoor {L('/websitebezoekers-herkennen/','websitebezoekers herkennen')}.</p>
'''+_knopblok(HO_KNOP('Begin met Hostinger','slot')+' '+WX_KNOP('Begin met Wix','slot'))
_ht='Hostinger vs Wix: welke AI-websitebouwer past bij jou?'
_hd='Hostinger of Wix voor je bedrijfswebsite? Prijzen na de actieperiode, wat de AI doet, webshopmogelijkheden en voor wie elk past.'
_hb=HWP_BODY+faq_html(HWP_FAQ)+f'      <p class="note">Redactie ToolMatch · bijgewerkt op <time datetime="{PB1712_UPD}">17 december 2026</time></p>\n'
_hg=[{"@type":"Article","@id":D+HWP+"#artikel","headline":_ht,"description":_hd,"inLanguage":"nl-NL","url":D+HWP,"mainEntityOfPage":D+HWP,"datePublished":PB1712_UPD,"dateModified":PB1712_UPD,"image":{"@type":"ImageObject","url":D+"/og.png","width":1200,"height":630},"author":{"@type":"Organization","name":"Redactie ToolMatch","@id":D+"/#organization"},"publisher":ORG},
  crumbs_ld([('Home','/'),('Gidsen','/gids/'),('Hostinger vs Wix',HWP)]),faq_ld(HWP,HWP_FAQ)]
write(HWP.strip('/')+'/index.html',page(HWP,_ht,_hd,'Hostinger vs Wix',_ht,'Hostinger en Wix laten je allebei een website maken met AI. Je beschrijft je bedrijf, en binnen een paar minuten staat er een eerste versie. Maar de prijs, de vrijheid en wat je later kunt uitbreiden verschillen flink. Hier zie je de verschillen en voor wie welke past.',_hb,wide=True,extra=ldscript(_hg)))
SPOKES.append(HWP)

def partnerblogs_1712_inlinks():
    """Laatste stap: twee hubkaarten op /gids/, inlinks en datum 17-12 (bodywijziging, L7)."""
    g='gids/index.html'; h=open(g,encoding='utf-8').read()
    if TRP not in h:
        card=f'''      <article class="res">
        <h3><a href="{TRP}">{_tt}</a></h3>
        <p>Base, Boost en Pro van Trengo: prijs, gebruikers en gesprekken, en wanneer een gedeelde inbox loont.</p>
      </article>
      <article class="res">
        <h3><a href="{HWP}">{_ht}</a></h3>
        <p>Twee AI-websitebouwers naast elkaar: prijzen na de actieperiode, webshop en voor wie elk past.</p>
      </article>
'''
        a=f'        <h3><a href="{MCP}">'
        i=h.index(a); j=h.index('      </article>\n',i)+len('      </article>\n')
        h=h[:j]+card+h[j:]
        h,n=re.subn(r'("url": "https://toolmatch\.nl/gids/metricool-prijzen/"\n    \})',
               lambda m: m[1]+f',\n    {{\n     "@type": "ListItem",\n     "position": 15,\n     "name": "{_tt}",\n     "url": "{D+TRP}"\n    }},\n    {{\n     "@type": "ListItem",\n     "position": 16,\n     "name": "{_ht}",\n     "url": "{D+HWP}"\n    }}',h,count=1)
        assert n==1, 'ItemList /gids/'
        open(g,'w',encoding='utf-8').write(h)
    _inlink('ai-chatbot-website/index.html','aria-label="Naar de site van Trengo (opent in een nieuw tabblad)">Naar de site van Trengo</a></p>\n',
            f'aria-label="Naar de site van Trengo (opent in een nieuw tabblad)">Naar de site van Trengo</a></p>\n        <p>Alle pakketten, gebruikers en gesprekken zie je in <a href="{TRP}">Trengo prijzen</a>.</p>\n')
    _inlink('ai-website-maken/index.html','<p><strong>Past als</strong> je alles in één pakket wilt en lang vooruit betalen geen bezwaar is.</p>',
            f'<p><strong>Past als</strong> je alles in één pakket wilt en lang vooruit betalen geen bezwaar is. Twijfel je tussen Hostinger en Wix? Lees <a href="{HWP}">Hostinger vs Wix</a>.</p>')
    for u in PB1712_PAD:
        if u in (TRP,HWP): continue
        f=u.strip('/')+'/index.html'; _s=nuchter_html(open(f,encoding='utf-8').read(), vloer=PB1712_UPD); open(f,'w',encoding='utf-8').write(_s)
    sm=open('sitemap.xml').read()
    for u in PB1712_PAD: sm=re.sub(r'(<loc>'+re.escape(D+u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+PB1712_UPD, sm)
    open('sitemap.xml','w').write(sm)
