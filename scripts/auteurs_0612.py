# Auteursnamen 6-12 (Dave): bij artikelen een gewone Nederlandse naam in plaats van "Redactie ToolMatch".
# Vaste naam per pagina (zelfde hash als de andere matchsites), alleen de naam: geen functie, bio of foto.
# Loopt als laatste stap: byline, meta author en schema-auteur (Person). Pagina's met een gewijzigde byline krijgen datum en lastmod 6-12.
AUT_UPD='2026-12-06'
AUTEURS=['Martijn Kuipers','Iris van den Berg','Stefan Koster']
AUT_GEEN_NAAM={'/over/','/privacy/','/disclaimer/','/contact/','/partnerlinks/'}  # servicepagina's: alleen de datum, geen auteur
def auteur_voor(pad):
    h=0
    for c in pad: h=(h*31+ord(c)) & 0xFFFFFFFF
    return AUTEURS[h % len(AUTEURS)]
def auteurs_0612():
    gewijzigd=[]
    for root,dirs,files in os.walk('.'):
        dirs[:]=[d for d in dirs if not d.startswith('.') and d not in ('node_modules','scripts','test','_site')]
        for fn in files:
            if fn!='index.html': continue
            f=os.path.join(root,fn); u='/'+os.path.relpath(root,'.').replace(os.sep,'/').strip('./')+'/'
            if u=='//': u='/'
            h=open(f,encoding='utf-8').read(); o=h
            naam=auteur_voor(u)
            if u in AUT_GEEN_NAAM:
                h=re.sub(r'<p class="note">Redactie ToolMatch · (\w)', lambda m: '<p class="note">'+m[1].upper(), h)
            else:
                h=h.replace('<p class="note">Redactie ToolMatch · ', f'<p class="note">Door {naam} · ')
            h=h.replace('<meta name="author" content="Redactie ToolMatch">', f'<meta name="author" content="{naam}">')
            h=re.sub(r'"author": \{\n(\s*)"@type": "Organization",\n\s*"name": "Redactie ToolMatch",\n\s*"@id": "https://toolmatch\.nl/#organization"\n(\s*)\}',
                     lambda m: '"author": {\n'+m[1]+'"@type": "Person",\n'+m[1]+'"name": "'+naam+'"\n'+m[2]+'}', h)
            if h!=o:
                if '<p class="note">' in o and o.split('<p class="note">')!=h.split('<p class="note">'):
                    h=nuchter_html(h, vloer=AUT_UPD); gewijzigd.append(u)
                open(f,'w',encoding='utf-8').write(h)
    sm=open('sitemap.xml').read()
    for u in gewijzigd: sm=re.sub(r'(<loc>'+re.escape(D+u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+AUT_UPD, sm)
    open('sitemap.xml','w').write(sm)
