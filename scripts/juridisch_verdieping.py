#!/usr/bin/env python3
"""Verdieping /ai-voor-advocaten/ + /ai-voor-notarissen/ en de EN-tegenhangers (nachtrun 24-12-2026).
Zoekdata: 'ai voor advocaten' en 'ai advocaat' >100 p/m NL, 'ai for law firms' >1000 en 'ai receptionist for
law firms' >100 (Easy) VS (Ahrefs 24-12); GSC 28d: 'ai voor advocaten' pos 51, notariaat-cluster 25 zoekvragen
('ai notariaat' pos 4, 'vertrouwelijke ai notaris', 'ai leverancier notariaat').
Bronnen: NOvA Aanbevelingen AI in de advocatuur (nov 2026), KNB AI (afwegings)kader deel 1 + 2 (2025),
ABA Formal Opinion 512 (29-7-2024). Idempotent via marker; draai na en_branches.py. Vanuit repo-root."""
import html, json, re

D = "2026-12-24"
M = "<!--juridisch-1-->"
E = lambda t: html.escape(t, quote=False)
NOVA = "https://www.advocatenorde.nl/sites/default/files/2026-11/Aanbevelingen%20AI%20in%20de%20advocatuur%202026%20DEF.pdf"
KNB1 = "https://www.knb.nl/publish/pages/12688/ai_afwegingskader_ai_weegschaal.pdf"
KNB2 = "https://www.knb.nl/publish/pages/12780/ai_afwegingskader_ai_weegschaal_deel_2.pdf"
ABA = "https://thebarexaminer.ncbex.org/article/fall-2024/generative-artificial-intelligence-tools/"
A = lambda u, t: f'<a href="{u}" rel="noopener" target="_blank">{t}</a>'

def tabel(kop, rijen):
    return ('<div class="tabel"><table style="min-width:0;table-layout:fixed;hyphens:auto;overflow-wrap:break-word"><thead><tr>' + "".join(f"<th>{k}</th>" for k in kop) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rijen) + "</tbody></table></div>\n")

NL_ADV = f"""{M}
<h2 id="regels">Mag je als advocaat AI gebruiken?</h2>
<p>Ja. De Nederlandse orde van advocaten (NOvA) verbiedt AI niet, maar geeft wel richting. In november 2026 verscheen een herziene versie van de {A(NOVA, "aanbevelingen AI in de advocatuur")}. Ze zijn niet bindend, maar sluiten vaak aan op regels die al voor je gelden, zoals je geheimhoudingsplicht. Dit zijn de punten waar een klein kantoor het eerst mee te maken krijgt:</p>
<ul><li><strong>Maak een kort AI-beleid.</strong> Zet op papier welke tools zijn toegestaan en wie erover gaat.</li><li><strong>Deel alleen wat nodig is.</strong> Anonimiseren is verstandig als er veel op het spel staat.</li><li><strong>Houd gegevens zoveel mogelijk in de EER.</strong> De NOvA waarschuwt dat ook dat geen garantie is tegen toegang door buitenlandse overheden.</li><li><strong>Laat vastleggen dat er niet wordt getraind op jouw gegevens.</strong> Vraag dat ook na voor het taalmodel dat achter de tool zit.</li><li><strong>Controleer alles zelf.</strong> Zoek jurisprudentie op via het ECLI-nummer en lees de originele overweging, niet alleen de samenvatting.</li><li><strong>Vertel het je cliënt.</strong> Neem een vaste alinea over AI op in je opdrachtbevestiging of algemene voorwaarden.</li></ul>
<p>Gratis of betaald zegt volgens de NOvA op zichzelf niets over de veiligheid. Kijk dus naar de afspraken, niet naar de prijs.</p>
<h2>Welke AI past bij welk werk?</h2>
<p>“AI voor advocaten” kan van alles zijn. Voor juridisch onderzoek heb je iets anders nodig dan voor de telefoon. Zo kies je:</p>
{tabel(("Werk", "Wat past erbij", "Let op"), [
 ("Jurisprudentie en literatuur zoeken", "Een juridische databank met AI, van een juridische uitgever", "Dit leveren wij niet. Controleer elke verwijzing"),
 ("Dossiers analyseren", "Een tool die voor dossierwerk is gemaakt, met harde afspraken over geheimhouding", "Begin hier pas mee als je beleid klaar is"),
 ("Telefoon als je op zitting bent", '<a href="/telefoonassistent/">Telefoonassistent</a>, €99,95 per maand', "Vraagt naam, nummer en onderwerp, geen zaakdetails"),
 ("Vragen op je website", '<a href="/assistent/">AI-assistent</a>, vanaf €49 per maand', "Leest alleen de openbare pagina’s van je site"),
 ("Intake en standaardbrieven", "Eigen tool, €99 per maand", "Je krijgt een concept, jij beoordeelt en verstuurt"),
])}<p>Wil je klein beginnen? Start dan met de telefoon of je website. Daar komen de minste zaakgegevens langs en merk je het verschil meteen.</p>
<h2>Vijf vragen aan elke AI-leverancier</h2>
<ol class="stappen"><li><strong>Waar staan de gegevens?</strong> En waar draait het taalmodel dat ze verwerkt?</li><li><strong>Hoelang blijven ze bewaard?</strong> Vraag om een termijn, niet om “zo kort mogelijk”.</li><li><strong>Wordt er mee getraind?</strong> Laat het antwoord in het contract zetten.</li><li><strong>Is er een verwerkersovereenkomst?</strong> Met daarin welke andere partijen meekijken of meeverwerken.</li><li><strong>Hoe kom je eraf?</strong> Je wilt je gegevens mee kunnen nemen en laten wissen.</li></ol>
<p>Stel ze ook aan ons, voordat je iets afneemt. Dat iemand een advocaat belt, is al vertrouwelijk.</p>
<!--/juridisch-->
"""
NL_NOT = f"""{M}
<h2 id="regels">Mag een notaris AI gebruiken?</h2>
<p>Ja, als je geheimhouding overeind blijft en jij de uitkomst controleert. De beroepsorganisatie KNB maakte er een afwegingskader voor, met de {A(KNB1, "AI-weegschaal")}: weeg de risico’s af tegen de maatregelen die je neemt. Je blijft als notaris eindverantwoordelijk en neemt een uitkomst van AI nooit ongecontroleerd over.</p>
<p>Over gratis, algemene AI-tools is de KNB in {A(KNB2, "deel 2 van het kader")} duidelijk: gebruik ze nu niet voor je werk. Je weet niet wat er met je invoer gebeurt en je schendt mogelijk je geheimhoudingsplicht. Een chatbot met veelgestelde vragen op je website noemt de KNB juist als voorbeeld van wat een kantoor kan doen.</p>
<h2>Hoe kun je AI gebruiken op een notariskantoor?</h2>
<p>Kijk per taak hoeveel vertrouwelijke gegevens erbij komen. Hoe minder, hoe makkelijker je begint:</p>
{tabel(("Taak", "Vertrouwelijke gegevens", "Wat past erbij"), [
 ("Vragen op je website over werkwijze, stukken en kosten", "Bijna geen", '<a href="/assistent/">AI-assistent</a>, vanaf €49 per maand. Hij leest alleen de openbare pagina’s van je site'),
 ("Telefoon tijdens een passeerafspraak", "Naam, nummer en onderwerp", '<a href="/telefoonassistent/">Telefoonassistent</a>, €99,95 per maand. Geen opname, transcript na 30 dagen gewist'),
 ("Nieuwe aanvragen op een rij, standaardbrieven", "Meer, dus eerst afspraken op papier", "Eigen tool, €99 per maand. Je krijgt een concept, je medewerker controleert"),
 ("Akten opstellen, dossieronderzoek", "Alles", "Software die voor het notariaat is gemaakt. Dit leveren wij niet"),
])}<h2>AI-software voor het notariaat kiezen: vraag dit eerst</h2>
<p>Een deel van deze vragen komt uit het kader van de KNB. Ze werken bij elke leverancier:</p>
<ol class="stappen"><li><strong>Staat het systeem in Europa, en wordt het vanuit Europa beheerd?</strong> Vraag het ook voor het taalmodel erachter.</li><li><strong>Bewaart het persoonsgegevens, en hoelang?</strong></li><li><strong>Worden je gegevens gebruikt om het model te trainen?</strong> Laat het antwoord in het contract zetten.</li><li><strong>Begrijp je hoe het tot een antwoord komt?</strong> Kun je dat niet uitleggen, dan kun je het ook niet controleren.</li><li><strong>Is er een verwerkersovereenkomst?</strong> Met daarin welke andere partijen meeverwerken.</li></ol>
<p>Stel ze ook aan ons, voordat je iets afneemt. Dat iemand belt over een testament, is al vertrouwelijk.</p>
<!--/juridisch-->
"""
EN_LAW = f"""{M}
<h2 id="ai-receptionist">AI receptionist for law firms: what it does and what it should not do</h2>
<p>An AI receptionist answers the calls you can't take, says it is a digital assistant, and writes down who is calling, what it is about and how to reach them. You get a short summary by email and call back yourself. It should not judge a case, quote a fee you haven't published or promise that you will take the matter.</p>
{tabel(("Call", "What the assistant does", "What stays with you"), [
 ("A new client with a question", "Notes name, number and subject", "Conflict check, first assessment and fee"),
 ("An existing client asking for an update", "Notes the question and the best time to call", "Everything about the case itself"),
 ("Opening hours, address, practice areas", "Answers from your website", "Nothing"),
 ("Someone with a deadline tomorrow", "Notes it and sends you the summary right after the call", "Calling back in time"),
])}<p>Our <a href="/en/phone-assistant/">phone assistant</a> costs $99.95 per month with 300 call minutes. Do you get only a few calls a week, or do you want a person to talk clients through a crisis? Then an answering service with people is the better choice.</p>
<h2 id="rules">Can lawyers use AI? What the ABA says</h2>
<p>Yes, with care. The American Bar Association set out how in {A(ABA, "Formal Opinion 512")} of July 29, 2024. In short:</p>
<ul><li><strong>Know where client information goes.</strong> Read the terms and privacy policy of a tool, or have someone do it who understands them.</li><li><strong>Ask for informed consent</strong> before you put client information into a tool that learns from what you enter. A standard clause in your engagement letter is not enough for that.</li><li><strong>Check the output.</strong> How much checking depends on the tool and the task, but you stay responsible.</li><li><strong>Set a firm policy.</strong> Make clear which tools are allowed and train your staff.</li><li><strong>Bill actual time.</strong> If AI makes the work faster, you charge the hours you really spent.</li></ul>
<p>State bars and other countries have their own rules, so check those too.</p>
<h2>Which AI fits which work?</h2>
{tabel(("Work", "What fits", "Keep in mind"), [
 ("Legal research and case law", "A legal database with AI from a legal publisher", "We don't offer this. Check every citation"),
 ("Calls while you are in court", '<a href="/en/phone-assistant/">Phone assistant</a>, $99.95 per month', "Asks for name, number and subject, not case details"),
 ("Questions on your website", '<a href="/en/assistant/">AI assistant</a>, from $49 per month', "Reads only the public pages of your site"),
 ("Intake and standard letters", "Custom tool, $99 per month", "You get a draft, you review and send it"),
])}<!--/juridisch-->
"""
EN_NOT = f"""{M}
<h2 id="tasks">How can a notary office use AI safely?</h2>
<p>Look at how much confidential information each task involves. The less there is, the easier it is to start:</p>
{tabel(("Task", "Confidential information", "What fits"), [
 ("Website questions about process, documents and fees", "Almost none", '<a href="/en/assistant/">AI assistant</a>, from $49 per month. It reads only the public pages of your site'),
 ("Calls during a signing", "Name, number and subject", '<a href="/en/phone-assistant/">Phone assistant</a>, $99.95 per month. No recording, transcript deleted after 30 days'),
 ("New requests in one overview, standard letters", "More, so put agreements in writing first", "Custom tool, $99 per month. You get a draft, your staff checks it"),
 ("Drafting deeds, file research", "Everything", "Software made for notaries. We don't offer this"),
])}<h2>Five questions to ask any AI vendor</h2>
<ol class="stappen"><li><strong>Where is the data stored?</strong> And where does the language model behind it run?</li><li><strong>How long is it kept?</strong> Ask for a number of days or months.</li><li><strong>Is it used to train the model?</strong> Have the answer put in the contract.</li><li><strong>Who else processes the data?</strong> Ask for a data processing agreement that lists them.</li><li><strong>How do you leave?</strong> You want to take your data with you and have it deleted.</li></ol>
<p>Ask us too, before you buy anything. The fact that someone calls a notary about a will is already confidential. Rules differ by country, so check what your own professional body says about AI.</p>
<!--/juridisch-->
"""

FAQ = {
"adv": [
 ("Mag een advocaat ChatGPT gebruiken?", "Dat is niet verboden, maar je geheimhoudingsplicht blijft gelden. Deel geen gegevens die naar een cliënt of zaak te herleiden zijn, tenzij vaststaat wat er met de invoer gebeurt. De NOvA adviseert om vast te leggen welke tools op kantoor zijn toegestaan en om elk resultaat zelf te controleren."),
 ("Moet ik mijn cliënt vertellen dat ik AI gebruik?", "De NOvA adviseert van wel: neem een vaste alinea over AI-gebruik op in je opdrachtbevestiging of algemene voorwaarden. In sommige gevallen raadt de NOvA aan om vooraf toestemming te vragen, bijvoorbeeld als een publiek model met zaakgegevens wordt getraind."),
],
"not": [
 ("Mag een notaris ChatGPT gebruiken?", "De KNB raadt gratis, algemene AI-tools nu af. Je weet niet wat er met je invoer gebeurt en je schendt mogelijk je geheimhoudingsplicht. Zet er dus geen gegevens uit een dossier in."),
 ("Kan een notariskantoor een chatbot op de website zetten?", "Ja. De KNB noemt een chatbot met veelgestelde vragen als voorbeeld. Laat hem alleen openbare informatie gebruiken, zoals je werkwijze, benodigde stukken en tarieven, en stuur persoonlijke vragen door naar een medewerker."),
],
"law": [
 ("Is an AI receptionist confidential enough for a law firm?", "That depends on what it asks and where the data goes. Our assistant asks for a name, a number and the subject, does not record calls and deletes transcripts after 30 days. Ask every vendor, including us, where the data is processed and put it in a contract before you start."),
 ("Do I need client consent to use AI?", "According to ABA Formal Opinion 512, you need informed consent before you enter client information into a tool that learns from it. If you use such a tool without any client information, you don't need it. Check the rules of your own state or country as well."),
],
"nots": [
 ("Can a notary use ChatGPT?", "Don't put anything from a client file into a free, general AI tool. You usually can't tell what happens to what you enter. For a general text without client details, such as a page about your opening hours, it is less of a problem."),
],
}

def pagina(fn, anker, blok, faq, vervang, extra, datum):
    s = open(fn, encoding="utf8").read()
    if M in s:
        print("al gedaan", fn); return
    for o, n in vervang:
        assert s.count(o) >= 1, (fn, o[:60])
        s = s.replace(o, n)
    assert s.count(anker) == 1, (fn, anker)
    i = s.index(anker)
    s = s[:i] + blok + s[i:]
    i = s.index("</div>", s.index('<div class="faq">'))
    s = s[:i] + "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq) + s[i:]
    s, n = re.subn(r'<time datetime="[^"]*">[^<]*</time>', f'<time datetime="{D}">{datum}</time>', s, count=1)
    assert n == 1, fn
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    d = json.loads(m.group(1))
    for x in d["@graph"]:
        if x["@type"] == "FAQPage":
            x["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]
        if x["@type"] == "Article":
            x["dateModified"] = D
            x.update(extra)
    s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False) + s[m.end(1):]
    open(fn, "w", encoding="utf8").write(s)
    print("schreef", fn)

if __name__ == "__main__":
    h = "AI voor advocaten: wat mag, wat werkt en wat kost het?"
    ds = "Mag je als advocaat AI gebruiken? De regels van de NOvA op een rij, welke AI bij welk werk past en wat het kost. Telefoonassistent vanaf €99,95 per maand."
    pagina("ai-voor-advocaten/index.html", "<!--assistent-blok-1-->", NL_ADV, FAQ["adv"], [
        ("<title>AI voor advocaten | ToolMatch</title>", "<title>AI voor advocaten: wat mag en wat werkt | ToolMatch</title>"),
        ("AI voor advocaten: telefoon, intake en vragen zonder gedoe", h),
        ("AI voor advocatenkantoren: een telefoonassistent die opneemt als jij in de rechtszaal staat, een assistent op je site en hulp bij intake. Vanaf €99,95 p/m.", ds),
    ], {"headline": h, "description": ds}, "24 december 2026")
    h = "AI voor notarissen: wat kan veilig in het notariaat?"
    ds = "AI in het notariaat: wat de KNB adviseert, welke taken veilig kunnen en welke vragen je een leverancier stelt. Telefoonassistent vanaf €99,95 per maand."
    pagina("ai-voor-notarissen/index.html", "<!--assistent-blok-1-->", NL_NOT, FAQ["not"], [
        ("<title>AI voor notarissen | ToolMatch</title>", "<title>AI voor notarissen en het notariaat | ToolMatch</title>"),
        ("AI voor notarissen: telefoon, afspraken en vragen zonder gedoe", h),
        ("AI voor notariskantoren: een telefoonassistent die opneemt tijdens een passeerafspraak en een assistent op je site voor vragen over kosten. Vanaf €99,95 p/m.", ds),
    ], {"headline": h, "description": ds}, "24 december 2026")
    h = "AI for law firms: AI receptionist, intake and the rules"
    pagina("en/ai-for-law-firms/index.html", "<h2>Do I need to be technical?</h2>", EN_LAW, FAQ["law"], [
        ("AI for law firms: phone, intake and client questions", h),
        ("AI for law firms: a phone assistant that answers while you are in court, a website assistant for questions about your practice and intake. From $99.95/month.",
         "AI for law firms: what an AI receptionist does, what the ABA says about using AI, and which tool fits which work. Phone assistant from $99.95 per month."),
    ], {"headline": h}, "24 December 2026")
    pagina("en/ai-for-notaries/index.html", "<h2>Do I need to be technical?</h2>", EN_NOT, FAQ["nots"], [], {}, "24 December 2026")

    s = open("sitemap.xml", encoding="utf8").read()
    for u in ("/ai-voor-advocaten/", "/ai-voor-notarissen/", "/en/ai-for-law-firms/", "/en/ai-for-notaries/"):
        s, n = re.subn(r"(<loc>https://toolmatch\.nl" + re.escape(u) + r"</loc><lastmod>)[^<]*", r"\g<1>" + D, s)
        assert n == 1, u
    open("sitemap.xml", "w", encoding="utf8").write(s)
    s = open("llms.txt", encoding="utf8").read()
    for u, t in [("ai-voor-advocaten/", "wat de NOvA adviseert over AI, welke AI bij welk werk past, vragen aan een leverancier"),
                 ("ai-voor-notarissen/", "wat de KNB adviseert over AI in het notariaat, veilige taken, vragen aan een leverancier"),
                 ("en/ai-for-law-firms/", "AI receptionist for law firms, what ABA Formal Opinion 512 says, which AI fits which work"),
                 ("en/ai-for-notaries/", "how a notary office can use AI safely, questions to ask a vendor")]:
        s = s.replace(f"(https://toolmatch.nl/{u})\n", f"(https://toolmatch.nl/{u}): {t}\n")
    open("llms.txt", "w", encoding="utf8").write(s)

    # Exacte ankers vanaf verwante pagina's (alinea na de kop over zakelijke mail; branche-opsomming)
    for fn, kop, n in [
        ("muse-whatsapp/index.html", "Koppel je zakelijke mail niet zomaar</h2>", ' Heb je een beroepsgeheim? Lees dan wat de regels zijn voor <a href="/ai-voor-advocaten/#regels">AI voor advocaten</a> en <a href="/ai-voor-notarissen/#regels">AI in het notariaat</a>.'),
        ("en/muse-whatsapp/index.html", "Think twice before connecting your work email</h2>", ' Bound by professional confidentiality? See the rules on <a href="/en/ai-for-law-firms/#rules">AI for law firms</a>.'),
    ]:
        s = open(fn, encoding="utf8").read()
        if n in s: continue
        i = s.index("</p>", s.index(kop))
        s = s[:i] + n + s[i:]
        open(fn, "w", encoding="utf8").write(s)
    fn = "en/virtual-receptionist/index.html"
    s = open(fn, encoding="utf8").read()
    o, n = "law and notary offices", '<a href="/en/ai-for-law-firms/#ai-receptionist">law firms</a> and <a href="/en/ai-for-notaries/">notary offices</a>'
    if n not in s:
        assert s.count(o) == 1
        open(fn, "w", encoding="utf8").write(s.replace(o, n))
