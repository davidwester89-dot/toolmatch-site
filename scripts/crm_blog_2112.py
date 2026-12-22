# Nieuwe gids 21-12-2026: /gids/wat-is-een-crm-systeem/. Onderwerp op zoekvolume (regel Dave 21-12; Ahrefs NL 21-12: "crm systeem" >1000 Easy,
# "crm betekenis" >1000 Easy, "wat is een crm systeem" >100 Easy). Uitgevoerd door build.py na partnerblogs_1712.py.
# Geen betaalde CRM-partner: HubSpot, Pipedrive en Zoho alleen genoemd met feiten die al op /crm-klein-bedrijf/ staan (gecontroleerd 20-10),
# zonder knop. Leadinfo (Official Partner, LI_KNOP uit leadinfo_prijs.py) bij "bezoekers naar je CRM". Geen bronregels of Bronnen-blok (huisregel 3-12).
# Hubkaart, inlinks en datum volgen als laatste stap in build.py (crm_blog_2112_inlinks).
CRMB='/gids/wat-is-een-crm-systeem/'
CRMB_UPD='2026-12-21'
CRMB_PAD={u:CRMB_UPD for u in (CRMB,'/gids/','/crm-klein-bedrijf/')}

CRMB_FAQ=[
 ('Wat is een CRM-systeem?','Een CRM-systeem is software waarin je al je klanten, contactmomenten, offertes en verkoopkansen op één plek bijhoudt. CRM staat voor Customer Relationship Management: het beheren van je klantrelaties.'),
 ('Wat betekent CRM?','CRM betekent Customer Relationship Management, in het Nederlands klantrelatiebeheer. Meestal bedoelen mensen er de software mee waarin je dat doet.'),
 ('Heb ik als zzp\'er een CRM nodig?','Niet altijd. Met een handvol vaste klanten is een spreadsheet vaak genoeg. Een CRM helpt als je veel offertes, contactmomenten en opvolgacties tegelijk bijhoudt, of met meer mensen dezelfde klanten bedient.'),
 ('Is er een gratis CRM?','Ja. HubSpot heeft een gratis basis en Zoho CRM is gratis voor maximaal 3 gebruikers, volgens de aanbieders. Pipedrive heeft een proefperiode van 14 dagen.'),
 ('Wat is het verschil tussen een CRM en een spreadsheet?','In een spreadsheet zet je gegevens. Een CRM herinnert je ook aan opvolgacties, toont welke deals in welke fase zitten en bewaart mails en notities per klant. Met meer mensen in één systeem raak je minder snel iets kwijt.'),
]
CRMB_BODY=f'''      <p class="note"><strong>Direct verder:</strong> drie CRM's voor kleine bedrijven naast elkaar zie je in {L('/crm-klein-bedrijf/','CRM voor een klein bedrijf')}, of {L('/keuzehulp/','doe de keuzehulp')}.</p>
      <h2 id="betekenis">Wat betekent CRM?</h2>
      <p>CRM staat voor Customer Relationship Management: het beheren van je klantrelaties. Wie het over "een CRM" heeft, bedoelt bijna altijd de software. Daarin staat per klant wie het is, wanneer je contact had, welke offerte openstaat en wat de volgende stap is.</p>
      <h2 id="wat-doet">Wat doet een CRM-systeem?</h2>
      <ul>
        <li><strong>Klantgegevens op één plek.</strong> Namen, bedrijven, telefoonnummers en mailadressen, voor iedereen in je team gelijk.</li>
        <li><strong>Contactgeschiedenis.</strong> Mails, gesprekken en notities per klant, zodat je weet wat er is afgesproken.</li>
        <li><strong>Verkoopkansen volgen.</strong> In een pipeline zie je per deal in welke fase hij zit: eerste contact, offerte, onderhandeling of gewonnen.</li>
        <li><strong>Opvolgen.</strong> Taken en herinneringen, zodat een offerte niet blijft liggen.</li>
        <li><strong>Overzicht.</strong> Hoeveel offertes openstaan, wat ze waard zijn en welke klanten lang niets hoorden.</li>
      </ul>
      <h2 id="nodig">Wanneer heb je een CRM nodig?</h2>
      <p>Een CRM loont als je klanten door je vingers glippen. Dat merk je aan offertes die je vergeet na te bellen, of aan collega's die niet weten wat een klant al heeft gehoord. Je merkt het ook als je in oude mails moet zoeken wat je hebt afgesproken.</p>
      <p>Heb je een paar vaste klanten en weinig nieuwe aanvragen, dan is een spreadsheet vaak genoeg. Begin dan daar, en stap over als het onoverzichtelijk wordt.</p>
      <h2 id="soorten">Welke soorten CRM zijn er?</h2>
      <ul>
        <li><strong>Verkoop-CRM:</strong> draait om deals in een pipeline. Pipedrive is daar een voorbeeld van.</li>
        <li><strong>Alles-in-één:</strong> een gratis basis voor contacten en deals, uit te breiden met marketing en service. HubSpot werkt zo.</li>
        <li><strong>Uitgebreid en aanpasbaar:</strong> veel velden, rapporten en automatisering. Zoho CRM hoort daarbij, met een gratis versie voor kleine teams.</li>
      </ul>
      <h2 id="kosten">Wat kost een CRM-systeem?</h2>
      <p>De meeste CRM's rekenen per gebruiker per maand. Er zijn gratis opties: HubSpot heeft een gratis basis en Zoho CRM is gratis voor maximaal 3 gebruikers. Pipedrive kun je 14 dagen proberen. Wat de betaalde pakketten kosten en wat erin zit, zie je in {L('/crm-klein-bedrijf/','CRM voor een klein bedrijf')}.</p>
      <h2 id="kiezen">Zo kies je een CRM</h2>
      <ol>
        <li><strong>Tel de gebruikers.</strong> Je betaalt meestal per persoon.</li>
        <li><strong>Begin klein.</strong> Zet eerst je klanten en lopende offertes erin; extra functies komen later.</li>
        <li><strong>Check de koppelingen.</strong> Werkt het met je mail, agenda en boekhouding? Zo niet, dan kan het vaak via {L('/automatiseren-zonder-code/','een koppelingstool zonder code')}.</li>
        <li><strong>Check de export.</strong> Kun je je gegevens meenemen als je wilt overstappen?</li>
        <li><strong>Denk aan de AVG.</strong> Je bewaart persoonsgegevens. Vraag waar de gegevens staan en sluit een verwerkersovereenkomst.</li>
      </ol>
      <h2 id="leads">Nieuwe klanten in je CRM</h2>
      <p>Een CRM is zo goed als wat erin komt. Veel kleine bedrijven missen de bezoekers die op hun website rondkijken maar geen formulier invullen. Een tool als Leadinfo laat zien welke bedrijven je site bezochten en welke pagina's ze bekeken. Die zet je daarna in je CRM om op te volgen. Hoe dat werkt, lees je in {L('/websitebezoekers-herkennen/','websitebezoekers herkennen')}.</p>
'''+_kaart('Leadinfo','Zie welke bedrijven je website bezoeken en zet ze door naar je CRM. 14 dagen gratis proberen, zonder creditcard.',LI_KNOP('Probeer Leadinfo 14 dagen gratis','crm_kaart'))
_cbt='Wat is een CRM-systeem? Betekenis, voorbeelden en kosten'
_cbd='Wat is een CRM-systeem en wat betekent CRM? Wat het doet, wanneer je het nodig hebt, welke soorten er zijn en wat een CRM voor een klein bedrijf kost.'
_cbb=CRMB_BODY+faq_html(CRMB_FAQ)+f'      <p class="note">Redactie ToolMatch · bijgewerkt op <time datetime="{CRMB_UPD}">21 december 2026</time></p>\n'
_cbg=[{"@type":"Article","@id":D+CRMB+"#artikel","headline":_cbt,"description":_cbd,"inLanguage":"nl-NL","url":D+CRMB,"mainEntityOfPage":D+CRMB,"datePublished":CRMB_UPD,"dateModified":CRMB_UPD,"image":{"@type":"ImageObject","url":D+"/og.png","width":1200,"height":630},"author":{"@type":"Organization","name":"Redactie ToolMatch","@id":D+"/#organization"},"publisher":ORG},
  crumbs_ld([('Home','/'),('Gidsen','/gids/'),('Wat is een CRM-systeem',CRMB)]),faq_ld(CRMB,CRMB_FAQ)]
write(CRMB.strip('/')+'/index.html',page(CRMB,'Wat is een CRM-systeem? Betekenis en voorbeelden',_cbd,'Wat is een CRM-systeem',_cbt,'Een CRM-systeem is software waarin je al je klanten, contactmomenten, offertes en verkoopkansen op één plek bijhoudt. CRM staat voor Customer Relationship Management. Zo zie je in één oogopslag wie je moet nabellen en welke offerte nog openstaat, ook als je met meer mensen werkt.',_cbb,wide=True,extra=ldscript(_cbg)))
SPOKES.append(CRMB)

def crm_blog_2112_inlinks():
    """Laatste stap: hubkaart op /gids/, inlink op /crm-klein-bedrijf/ en datum 21-12 (bodywijziging, L7)."""
    g='gids/index.html'; h=open(g,encoding='utf-8').read()
    if CRMB not in h:
        card=f'''      <article class="res">
        <h3><a href="{CRMB}">{_cbt}</a></h3>
        <p>Wat een CRM doet, wanneer je het nodig hebt, welke soorten er zijn en wat het kost.</p>
      </article>
'''
        a=f'        <h3><a href="{HWP}">'
        i=h.index(a); j=h.index('      </article>\n',i)+len('      </article>\n')
        h=h[:j]+card+h[j:]
        h,n=re.subn(r'("url": "https://toolmatch\.nl/gids/hostinger-vs-wix/"\n    \})',
               lambda m: m[1]+f',\n    {{\n     "@type": "ListItem",\n     "position": 17,\n     "name": "{_cbt}",\n     "url": "{D+CRMB}"\n    }}',h,count=1)
        assert n==1, 'ItemList /gids/'
        open(g,'w',encoding='utf-8').write(h)
    _inlink('crm-klein-bedrijf/index.html','<p>Nog niet zeker? <a href="/keuzehulp/">Doe de keuzehulp</a> en zie wat bij jouw situatie past.',
            f'<p>Nog niet zeker? <a href="/keuzehulp/">Doe de keuzehulp</a> en zie wat bij jouw situatie past. Wat een CRM precies doet, lees je in <a href="{CRMB}">wat is een CRM-systeem</a>.')
    for u in CRMB_PAD:
        if u==CRMB: continue
        f=u.strip('/')+'/index.html'; _s=nuchter_html(open(f,encoding='utf-8').read(), vloer=CRMB_UPD); open(f,'w',encoding='utf-8').write(_s)
    sm=open('sitemap.xml').read()
    for u in CRMB_PAD: sm=re.sub(r'(<loc>'+re.escape(D+u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+CRMB_UPD, sm)
    open('sitemap.xml','w').write(sm)
