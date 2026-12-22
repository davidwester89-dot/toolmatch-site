# Audit 6-12: exacte zoektermen als kop/titel op pagina's dicht bij pagina 1, en AI Tool Match-blok op AI-teksten.
# Na aeo_0612. Bodywijziging op beide pagina's: datum en lastmod 6-12.
AUD6_UPD='2026-12-06'
AUD6_VERVANG={
 '/websitebezoekers-herkennen/':[
   ('<h2 id="hoe-werkt-het">Hoe bedrijfsherkenning werkt</h2>','<h2 id="hoe-werkt-het">Website bezoekers identificeren: zo werkt bedrijfsherkenning</h2>'),
 ],
 '/ai-tekst-schrijven/':[
   ('<title>AI-tools om Nederlandse teksten te schrijven | ToolMatch</title>','<title>AI tekst schrijven in het Nederlands: tools | ToolMatch</title>'),
   ('content="AI-tools om Nederlandse teksten te schrijven | ToolMatch"','content="AI tekst schrijven in het Nederlands: tools | ToolMatch"'),
 ],
}
AUD6_BLOK={
 '/ai-tekst-schrijven/':('Teksten in jouw eigen stijl laten maken',
   'Een algemene schrijftool kent jouw producten, prijzen en schrijfstijl niet. Wil je een tool die dat wel doet, zoals productteksten voor je webshop of woningteksten voor makelaars? Bij <a href="https://aitoolmatch.nl/" rel="noopener">AI Tool Match</a> laat je zo’n tool op maat maken, vanaf € 99 per maand en met eerst een gratis demo.'),
}
AUD6_PAD=set(AUD6_VERVANG)|set(AUD6_BLOK)
def audit_0612():
    for u in AUD6_PAD:
        f=u.strip('/')+'/index.html'; h=open(f,encoding='utf-8').read()
        for a,b in AUD6_VERVANG.get(u,[]):
            if b in h: continue
            assert h.count(a)>=1, 'audit 6-12: '+u+' '+a[:40]
            h=h.replace(a,b)
        if u in AUD6_BLOK and 'aitoolmatch.nl' not in h:
            kop,tekst=AUD6_BLOK[u]
            a='      <h2 id="verder-lezen">'
            assert h.count(a)==1, 'verder-lezen '+u
            h=h.replace(a,f'      <h2 id="op-maat">{kop}</h2>\n      <p>{tekst}</p>\n'+a)
        h=nuchter_html(h, vloer=AUD6_UPD)
        open(f,'w',encoding='utf-8').write(h)
    sm=open('sitemap.xml').read()
    for u in AUD6_PAD: sm=re.sub(r'(<loc>'+re.escape(D+u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+AUD6_UPD, sm)
    open('sitemap.xml','w').write(sm)
