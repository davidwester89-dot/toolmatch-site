# 4-12: kruisbestuiving ToolMatch -> AI Tool Match (Dave: alleen deze kant op).
# Een eigen sectie vlak voor 'Verder lezen' op de vier pagina's waar lezers zoeken naar AI die hun eigen werk doet.
# Na de NOOT-datums en leadinfo_inlinks: zichtbare bodywijziging, dus datum en lastmod 4-12.
ATM_UPD='2026-12-04'
ATM_LINKS={
 '/ai-chatbot-website/':('Liever een chatbot die jouw bedrijf al kent?',
   'Geen zin om zelf een chatbottool in te richten? Bij <a href="https://aitoolmatch.nl/ai-chatbot-laten-maken/" rel="noopener">AI Tool Match</a> laat je een AI-chatbot op maat maken met de kennis van jouw bedrijf, voor een vaste prijs en met eerst een gratis demo. AI Tool Match hoort net als ToolMatch bij Matchcheck.'),
 '/ai-mail-en-offertes/':('Een offerte-tool op maat laten maken',
   'Wil je dat AI offertes maakt met jouw eigen prijslijst en uurtarief? Bij <a href="https://aitoolmatch.nl/ai-voor-installateurs/" rel="noopener">AI Tool Match</a> laat je zo’n tool op maat bouwen, vanaf € 99 per maand en met eerst een gratis demo. AI Tool Match hoort net als ToolMatch bij Matchcheck.'),
 '/automatiseren-zonder-code/':('Liever laten bouwen dan zelf koppelen?',
   'Geen tijd om zelf automatiseringen te bouwen? Bij <a href="https://aitoolmatch.nl/" rel="noopener">AI Tool Match</a> laat je een AI-tool of koppeling op maat maken voor een vaste prijs, met eerst een gratis demo. Wat het kost, lees je op <a href="https://aitoolmatch.nl/wat-kost-een-ai-tool/" rel="noopener">wat kost een AI-tool</a>. AI Tool Match hoort net als ToolMatch bij Matchcheck.'),
 '/ai-assistenten/':('Een AI-assistent die jouw werk kent',
   'Een algemene assistent kent jouw prijzen, klanten en werkwijze niet. Wil je een tool die dat wel doet, zoals woningteksten voor makelaars of antwoorden op klantvragen voor een webshop? Bij <a href="https://aitoolmatch.nl/" rel="noopener">AI Tool Match</a> laat je die op maat maken, met eerst een gratis demo. AI Tool Match hoort net als ToolMatch bij Matchcheck.'),
}
ATM_PAD=set(ATM_LINKS)
def aitoolmatch_inlinks():
    for u,(kop,tekst) in ATM_LINKS.items():
        f=u.strip('/')+'/index.html'; h=open(f,encoding='utf-8').read()
        if 'aitoolmatch.nl' not in h:
            a='      <h2 id="verder-lezen">'
            assert h.count(a)==1, 'verder-lezen '+u
            blok=f'      <h2 id="op-maat">{kop}</h2>\n      <p>{tekst}</p>\n'
            h=h.replace(a,blok+a)
        h=nuchter_html(h, vloer=ATM_UPD)
        open(f,'w',encoding='utf-8').write(h)
    sm=open('sitemap.xml').read()
    for u in ATM_PAD: sm=re.sub(r'(<loc>'+re.escape(D+u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+ATM_UPD, sm)
    open('sitemap.xml','w').write(sm)
