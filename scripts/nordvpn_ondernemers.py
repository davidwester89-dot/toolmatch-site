# Nieuwe gids 3-12-2026: /gids/nordvpn-voor-ondernemers/ (partnerblogs-inhaalslag, rij 2d). Wordt uitgevoerd door build.py na boekingssysteem_salon.py.
# NordVPN: Daisycon-campagne 13179, goedgekeurd 3-12-2026. Partnerlink alleen uit PARTNERLINKS_PAGINA (js/lib/partnerlinks.js).
# Prijzen van nordvpn.com/nl/pricing/, bekeken op 3-12-2026 vanuit NL (Cyber Monday-introductieprijzen, plus verlengprijzen).
# Huisregel Dave 3-12: geen bronregels, geen Bronnen-blok, geen rekensommen of fotobijschriften. Vaste datums (niet BUILD_ISO): build blijft deterministisch.
NVPN='/gids/nordvpn-voor-ondernemers/'
NVPN_UPD='2026-12-03'
NVPN_PAD={NVPN:NVPN_UPD,'/gids/':NVPN_UPD,'/gids/ai-veilig-gebruiken/':NVPN_UPD}
_NV_PL=json.loads(subprocess.check_output(['node','--input-type=module','-e',
 "import {PARTNERLINKS_PAGINA} from './js/lib/partnerlinks.js'; console.log(JSON.stringify(PARTNERLINKS_PAGINA))"]))['nordvpn']
NV_KNOP=f'<a class="btn" href="{E(_NV_PL)}" rel="sponsored nofollow noopener" target="_blank" data-vendor="nordvpn" data-cta="partner" aria-label="Bekijk de abonnementen van NordVPN (opent in een nieuw tabblad)">Bekijk NordVPN</a>'

NVPN_FAQ=[
 ('Wat kost NordVPN per maand?','Per maand betaal je € 14,99 voor Basic, € 19,99 voor Complete en € 23,79 voor Ultimate Max. Met een abonnement van 1 of 2 jaar ligt de prijs per maand veel lager, maar dan betaal je vooraf.'),
 ('Op hoeveel apparaten kan ik NordVPN gebruiken?','Op tot 10 apparaten tegelijk met één account. Dat geldt voor alle drie de abonnementen.'),
 ('Is NordVPN geschikt voor een team?','Voor een zzp’er of een klein team dat zelf de app installeert wel. Wil je centraal beheren wie waar toegang toe heeft, dan wijst NordVPN je op NordLayer, de zakelijke variant met minimaal 5 licenties.'),
 ('Kan ik NordVPN eerst proberen?','Elk abonnement heeft volgens NordVPN een geld-terug-garantie van 30 dagen.'),
]

NVPN_BODY=f'''      <h2 id="waarom">Waarom een VPN als ondernemer</h2>
      <p>Je werkt in de trein, in een hotel of bij een klant op het gastnetwerk. Op zo’n openbaar netwerk kun je niet zien wie er meekijkt. Een VPN versleutelt de verbinding tussen je laptop of telefoon en de VPN-server. Zo blijven je mail, je boekhouding en de bestanden van klanten buiten bereik van anderen op hetzelfde netwerk.</p>
      <p>Een VPN vervangt geen goede wachtwoorden of tweestapsverificatie. Het is een extra laag voor als je buiten je eigen kantoor werkt. Welke gegevens je beter helemaal niet in online tools zet, lees je in {L('/gids/ai-veilig-gebruiken/','AI veilig gebruiken in je bedrijf')}.</p>
      <h2 id="abonnementen">De drie abonnementen</h2>
      <p>NordVPN heeft drie abonnementen. In alle drie zit de VPN voor maximaal 10 apparaten tegelijk, bescherming tegen scams en phishing en een melding als je e-mailadres in een datalek opduikt.</p>
      <ul>
        <li><strong>Basic:</strong> alleen de VPN met de basisbescherming. Genoeg als je vooral veilig wilt werken op openbare wifi.</li>
        <li><strong>Complete:</strong> daarbovenop antivirus, een advertentie- en trackerblocker, een wachtwoordmanager en 1 TB versleutelde cloudopslag. Volgens NordVPN het populairste abonnement.</li>
        <li><strong>Ultimate Max:</strong> alles van Complete, plus een vast eigen IP-adres (dedicated IP) en een cyberverzekering. Dat vaste IP-adres is handig als een klant of systeem alleen toegang geeft vanaf een bekend adres.</li>
      </ul>
      <h2 id="prijzen">Prijzen in euro</h2>
      <p>Hoe langer je vastlegt, hoe lager de prijs per maand. Bij de jaarabonnementen betaal je het hele bedrag vooraf en krijg je nu 3 maanden extra.</p>
      <div class="tbl" role="region" aria-label="NordVPN-prijzen" tabindex="0">
        <table>
          <thead><tr><th scope="col">Abonnement</th><th scope="col">Per maand opzegbaar</th><th scope="col">1 jaar (eerste 15 maanden)</th><th scope="col">2 jaar (eerste 27 maanden)</th></tr></thead>
          <tbody>
          <tr><th scope="row">Basic</th><td>€ 14,99 per maand</td><td>€ 74,85</td><td>€ 80,73</td></tr>
          <tr><th scope="row">Complete</th><td>€ 19,99 per maand</td><td>€ 89,85</td><td>€ 107,73</td></tr>
          <tr><th scope="row">Ultimate Max</th><td>€ 23,79 per maand</td><td>€ 149,85</td><td>€ 215,73</td></tr>
          </tbody>
        </table>
      </div>
      <p>Let op de verlenging. Na de eerste periode betaal je bij het 2-jaarabonnement de gewone prijs: € 139,08 per jaar voor Basic, € 219,48 voor Complete en € 338,28 voor Ultimate Max. De lage bedragen zijn actieprijzen voor nieuwe klanten, en NordVPN past die regelmatig aan. NordVPN meldt ook dat er btw bij kan komen. Het bedrag dat je bij het afsluiten ziet, is wat je betaalt.</p>
'''+met_noot(f'''      <div class="results">
      <article class="res">
        <h3>NordVPN{PTAG}</h3>
        <p>VPN voor maximaal 10 apparaten, met 30 dagen geld-terug-garantie.</p>
        <p>{NV_KNOP}</p>
      </article>
      </div>
''')+f'''      <h2 id="welk-abonnement">Welk abonnement past bij je bedrijf?</h2>
      <ul>
        <li><strong>Basic</strong> als je alleen een VPN zoekt voor onderweg en al een wachtwoordmanager en antivirus hebt.</li>
        <li><strong>Complete</strong> als je nog geen wachtwoordmanager gebruikt. Dan heb je die er meteen bij, en scheelt het je een los abonnement.</li>
        <li><strong>Ultimate Max</strong> als je een vast IP-adres nodig hebt, bijvoorbeeld voor toegang tot een klantsysteem of een server die alleen bekende adressen toelaat.</li>
      </ul>
      <h2 id="team">Werk je met een team?</h2>
      <p>NordVPN is gemaakt voor één account met tot 10 apparaten. Voor een eenmanszaak of een klein team dat elk zelf de app installeert, werkt dat prima. Wil je centraal regelen wie waar toegang toe heeft, of toegang tot je bedrijfsnetwerk beveiligen, dan verwijst NordVPN zelf naar NordLayer. Daar geldt een minimum van 5 licenties.</p>
      <p>Houd je abonnementen bij elkaar in de gaten: een VPN komt naast je kantoorsoftware en eventuele AI-tools. In {L('/gids/wat-kosten-ai-abonnementen/','wat AI-abonnementen kosten')} zie je wat de rest kost. Twijfel je welke tools je nog meer nodig hebt? {L('/keuzehulp/','Doe de keuzehulp')}.</p>
'''

_nt='NordVPN voor ondernemers: abonnementen en prijzen'
_nd='NordVPN voor zzp’ers en kleine bedrijven: wat Basic, Complete en Ultimate Max bieden, wat ze per maand en per jaar kosten en wanneer NordLayer beter past.'
_nh1='NordVPN voor ondernemers: abonnementen en prijzen'
_nb=NVPN_BODY+faq_html(NVPN_FAQ)+f'      <p class="note">Redactie ToolMatch · bijgewerkt op <time datetime="{NVPN_UPD}">3 december 2026</time></p>\n'
_ng=[{"@type":"Article","@id":D+NVPN+"#artikel","headline":_nh1,"description":_nd,"inLanguage":"nl-NL","url":D+NVPN,"mainEntityOfPage":D+NVPN,"datePublished":NVPN_UPD,"dateModified":NVPN_UPD,"image":{"@type":"ImageObject","url":D+"/og.png","width":1200,"height":630},"author":{"@type":"Organization","name":"Redactie ToolMatch","@id":D+"/#organization"},"publisher":ORG},
  crumbs_ld([('Home','/'),('Gidsen','/gids/'),('NordVPN voor ondernemers',NVPN)]),faq_ld(NVPN,NVPN_FAQ)]
write(NVPN.strip('/')+'/index.html',page(NVPN,_nt,_nd,'NordVPN voor ondernemers',_nh1,'Veilig werken op de wifi van een hotel, de trein of een klant. Dit zijn de drie abonnementen van NordVPN, wat ze kosten en welke past bij je bedrijf.',_nb,wide=True,extra=ldscript(_ng)))
SPOKES.append(NVPN)

# Hub /gids/: kaart + ItemList + datum (eigen bodywijziging, L7)
_gh=open('gids/index.html',encoding='utf-8').read()
if NVPN not in _gh:
    _card='''      <article class="res">
        <h3><a href="/gids/nordvpn-voor-ondernemers/">NordVPN voor ondernemers: abonnementen en prijzen</a></h3>
        <p>Veilig werken op openbare wifi: de drie abonnementen van NordVPN en wat ze in euro kosten.</p>
      </article>
'''
    _gh=_gh.replace('      </div>\n      <p class="note">Redactie ToolMatch · bijgewerkt op 10 november 2026</p>',_card+'      </div>\n      <p class="note">Redactie ToolMatch · bijgewerkt op 3 december 2026</p>',1)
    _gh=_gh.replace('"dateModified": "2026-11-10"','"dateModified": "2026-12-03"',1)
    _gh=re.sub(r'("url": "https://toolmatch\.nl/gids/canva-voor-ondernemers/"\n    \})',
               r'\1,\n    {\n     "@type": "ListItem",\n     "position": 8,\n     "name": "NordVPN voor ondernemers: abonnementen en prijzen",\n     "url": "https://toolmatch.nl/gids/nordvpn-voor-ondernemers/"\n    }',_gh,count=1)
    open('gids/index.html','w',encoding='utf-8').write(_gh)
