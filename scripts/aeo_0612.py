# 6-12 SEO/AEO-ronde: titel op de zoekterm en een direct antwoord als lead.
# Na aitoolmatch_inlinks: /social-media-inplannen/ krijgt een nieuwe lead (bodywijziging, datum 6-12);
# /online-afspraken-plannen/ alleen een scherpere title (geen bodywijziging, datum blijft).
AEO6_UPD='2026-12-06'
AEO6_TITELS={
 '/social-media-inplannen/':('Social media inplannen: planners vergeleken | ToolMatch','Social media inplannen: 3 planners vergeleken | ToolMatch'),
 '/online-afspraken-plannen/':('Online afspraken laten plannen door klanten | ToolMatch','Online afsprakenplanner vergelijken | ToolMatch'),
}
AEO6_LEADS={
 '/social-media-inplannen/':('Eén keer per week je posts klaarzetten in plaats van elke dag. Dit zijn de planners, met wat de gratis versie kan en wat je per maand betaalt.',
   'Social media inplannen doe je met een planner als Metricool, Buffer of Hootsuite: je zet je posts voor LinkedIn, Instagram en Facebook één keer per week klaar en de tool plaatst ze op het gekozen moment. Metricool en Buffer hebben een gratis versie; Metricool Starter kost vanaf € 16 per maand bij jaarbetaling.'),
}
AEO6_PAD=set(AEO6_LEADS)
def aeo_0612():
    for u,(oud,nieuw) in AEO6_TITELS.items():
        f=u.strip('/')+'/index.html'; h=open(f,encoding='utf-8').read()
        assert h.count(oud)>=1, 'titel '+u
        h=h.replace(oud,nieuw)
        if u in AEO6_LEADS:
            a,b=AEO6_LEADS[u]
            assert h.count('<p class="lead">'+a+'</p>')==1, 'lead '+u
            h=h.replace('<p class="lead">'+a+'</p>','<p class="lead">'+b+'</p>')
            h=nuchter_html(h, vloer=AEO6_UPD)
        open(f,'w',encoding='utf-8').write(h)
    sm=open('sitemap.xml').read()
    for u in AEO6_PAD: sm=re.sub(r'(<loc>'+re.escape(D+u)+r'</loc><lastmod>)[^<]+', lambda m: m[1]+AEO6_UPD, sm)
    open('sitemap.xml','w').write(sm)
