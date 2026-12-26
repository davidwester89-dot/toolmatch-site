# -*- coding: utf-8 -*-
"""Gratis contentkalender 2027 in Excel, NL + EN, voor /contentkalender/ en /en/content-calendar-template/ (Dave 26-12-2026).
Draai vanuit de repo-root: python3 scripts/contentkalender_xlsx.py. Daarna de formules laten berekenen (LibreOffice).
De site linkt nergens naar de bestanden: bezoekers krijgen ze per mail via scripts/workers/tm-kalender.js."""
import os
from datetime import date, timedelta as td
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

J = 2027


def nde(maand, wd, n):
    """n-de weekdag (ma=0) van een maand; n=-1 is de laatste."""
    if n > 0:
        d = date(J, maand, 1)
        return d + td((wd - d.weekday()) % 7 + 7 * (n - 1))
    d = date(J + maand // 12, maand % 12 + 1, 1) - td(1)
    return d - td((d.weekday() - wd) % 7)


def pasen(y):
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    m = (32 + 2 * e + 2 * i - h - k) % 7
    n = (a + 11 * h + 22 * m) // 451
    x = h + m - 7 * n + 114
    return date(y, x // 31, x % 31 + 1)


P = pasen(J)
D = lambda m, d: date(J, m, d)
DAGEN_NL = sorted([
    (D(1, 1), 'Nieuwjaarsdag', 'Wens je klanten een goed begin en noem je openingstijden'), (nde(1, 0, 3), 'Blue Monday', 'Deel iets vrolijks van je werk'),
    (P - td(49), 'Carnaval (t/m dinsdag)', 'Laat weten of je open bent'), (D(2, 14), 'Valentijnsdag', 'Bedank een vaste klant'),
    (D(3, 1), 'Complimentendag', 'Geef een collega of klant een compliment'), (D(3, 8), 'Internationale Vrouwendag', 'Stel een vrouw uit je team voor'),
    (D(3, 10), 'Suikerfeest (rond deze dag)', 'Wens klanten en collega’s een fijn feest'), (D(3, 20), 'Begin van de lente', 'Tip voor het voorjaar'),
    (P - td(2), 'Goede Vrijdag', 'Noem je openingstijden'), (P, 'Eerste paasdag en begin zomertijd', 'Herinner aan de klok: een uur vooruit'), (P + td(1), 'Tweede paasdag', 'Noem je openingstijden'),
    (nde(4, 3, 3), 'Secretaressedag', 'Zet de collega van kantoor in het zonnetje'), (D(4, 22), 'Dag van de Aarde', 'Laat zien wat je hergebruikt of bespaart'), (D(4, 27), 'Koningsdag', 'Iets oranjes op de zaak'),
    (D(5, 4), 'Dodenherdenking', 'Plan deze dag liever niets'), (D(5, 5), 'Bevrijdingsdag', 'Noem je openingstijden'), (P + td(39), 'Hemelvaartsdag', 'Ben je vrijdag open?'),
    (nde(5, 6, 2), 'Moederdag', 'Cadeau-idee of een familieverhaal'), (P + td(49), 'Eerste pinksterdag', 'Noem je openingstijden'), (P + td(50), 'Tweede pinksterdag', 'Noem je openingstijden'),
    (nde(6, 6, 3), 'Vaderdag', 'Cadeau-idee of een familieverhaal'), (D(6, 21), 'Begin van de zomer', 'Tip voor warme dagen'),
    (D(7, 1), 'Keti Koti', 'Sta stil bij deze dag'), (D(8, 1), 'Zomervakantie', 'Noem je vakantiesluiting en planning na de zomer'),
    (nde(9, 5, 2), 'Open Monumentendag', 'Laat iets ouds zien dat je opknapte'), (nde(9, 1, 3), 'Prinsjesdag', 'Leg uit wat er voor je klanten verandert'), (D(9, 23), 'Begin van de herfst', 'Tip voor het najaar'), (nde(9, 5, 4), 'Burendag', 'Doe iets samen met een bedrijf in de buurt'),
    (D(10, 1), 'Dag van de Koffie', 'Foto van de koffiepauze'), (D(10, 4), 'Dierendag', 'Stel het huisdier van de zaak voor'), (D(10, 5), 'Dag van de Leraar', 'Bedank iemand van wie jij het vak leerde'), (D(10, 10), 'Dag van de Duurzaamheid', 'Laat een duurzame keuze zien'),
    (D(10, 31), 'Halloween en begin wintertijd', 'Herinner aan de klok: een uur terug'), (D(11, 11), 'Sint-Maarten', 'Foto van lampionnen in de buurt'), (nde(11, 3, 4) + td(1), 'Black Friday', 'Aanbieding, of leg uit waarom je niet meedoet'), (nde(11, 3, 4) + td(4), 'Cyber Monday', 'Aanbieding in je webshop'),
    (D(12, 5), 'Pakjesavond', 'Schrijf een kort gedicht over je werk'), (D(12, 22), 'Begin van de winter', 'Tip voor koude dagen'), (D(12, 25), 'Eerste kerstdag', 'Kerstwens met een foto van je team'), (D(12, 26), 'Tweede kerstdag', 'Noem je openingstijden'), (D(12, 31), 'Oudjaarsdag', 'Je mooiste werk van dit jaar'),
])
DAGEN_EN = sorted([
    (D(1, 1), 'New Year’s Day', 'Wish customers well and share your hours'), (nde(1, 0, 3), 'Martin Luther King Jr. Day', 'Share your hours'),
    (D(2, 14), 'Valentine’s Day', 'Thank a loyal customer'), (nde(2, 0, 3), 'Presidents’ Day', 'Share your hours'), (D(3, 8), 'International Women’s Day', 'Introduce a woman on your team'),
    (nde(3, 6, 2), 'Daylight saving time starts', 'Remind people to change their clocks'), (D(3, 17), 'St. Patrick’s Day', 'Something green at work'), (D(3, 20), 'First day of spring', 'A spring tip'), (P, 'Easter Sunday', 'Share your hours'),
    (D(4, 22), 'Earth Day', 'Show what you reuse or save'), (nde(5, 6, 2), 'Mother’s Day', 'A gift idea or family story'), (nde(5, 0, -1), 'Memorial Day', 'Share your hours'),
    (D(6, 19), 'Juneteenth', 'Share your hours'), (nde(6, 6, 3), 'Father’s Day', 'A gift idea or family story'), (D(6, 21), 'First day of summer', 'A tip for hot days'), (D(7, 4), 'Independence Day', 'Share your hours'),
    (nde(9, 0, 1), 'Labor Day', 'Thank your team'), (D(9, 23), 'First day of fall', 'A fall tip'), (D(10, 1), 'International Coffee Day', 'A photo of your coffee break'), (nde(10, 0, 2), 'Columbus Day / Indigenous Peoples’ Day', 'Share your hours'), (D(10, 31), 'Halloween', 'Decorate your shop or van'),
    (nde(11, 6, 1), 'Daylight saving time ends', 'Remind people to change their clocks'), (D(11, 11), 'Veterans Day', 'Thank a veteran you know'), (nde(11, 3, 4), 'Thanksgiving', 'Say what you’re thankful for'), (nde(11, 3, 4) + td(1), 'Black Friday', 'An offer, or why you don’t join in'), (nde(11, 3, 4) + td(2), 'Small Business Saturday', 'Invite people to shop local'), (nde(11, 3, 4) + td(4), 'Cyber Monday', 'An offer in your online store'), (nde(11, 3, 4) + td(5), 'Giving Tuesday', 'Share a cause you support'),
    (D(12, 21), 'First day of winter', 'A tip for cold days'), (D(12, 24), 'Christmas Eve', 'Share your holiday hours'), (D(12, 25), 'Christmas Day', 'A holiday wish with a team photo'), (D(12, 31), 'New Year’s Eve', 'Your best work of the year'),
])

GROEN, DONKER, LICHT, INVUL = '1D7A3A', '121315', 'EEF6F0', 'FFFBE6'
lijn = Side(style='thin', color='D9DED9')
RAND = Border(bottom=lijn)
F = lambda **k: Font(name='Arial', **{'size': 10, **k})


def kop(ws, rij, namen):
    for i, n in enumerate(namen, 1):
        c = ws.cell(rij, i, n)
        c.font, c.fill = F(bold=True, color='FFFFFF'), PatternFill('solid', fgColor=GROEN)
        c.alignment = Alignment(vertical='center')
    ws.row_dimensions[rij].height = 24


def titel(ws, t, sub):
    ws.sheet_view.showGridLines = False
    ws['A1'], ws['A2'] = t, sub
    ws['A1'].font, ws['A2'].font = F(bold=True, size=16, color=DONKER), F(color='5B635D')
    ws.row_dimensions[1].height = 28


def maak(nl, uit):
    t = lambda a, b: a if nl else b
    dagen = DAGEN_NL if nl else DAGEN_EN
    kal, inh, ovz, idee, hlp = t(('Kalender', 'Inhaakdagen', 'Overzicht', 'Ideeën', 'Uitleg'), ('Calendar', 'Key dates', 'Overview', 'Ideas', 'How to use'))
    datf = t('dd-mm-yyyy', 'mmm d, yyyy')
    wb = Workbook()
    # Uitleg
    u = wb.active; u.title = hlp
    titel(u, t('Contentkalender 2027', 'Content calendar 2027'), t('Gratis van ToolMatch', 'Free from ToolMatch'))
    stappen = t(
        ['Ga naar het tabblad Kalender. Voor elke dinsdag en donderdag in 2027 staat een regel klaar.', 'Vul de gele kolommen in. Kanaal, thema en status kies je uit een lijst.', 'Andere dagen? Pas de datum aan. De dag en de inhaakdag veranderen vanzelf mee.', 'De laatste kolom laat zien welke inhaakdag binnen een week valt. De lijst op het tabblad Inhaakdagen kun je aanvullen, houd hem wel op datum.', 'Bij Overzicht zie je per maand hoeveel berichten je hebt gepland en geplaatst.', 'De eerste regel in de kalender is een voorbeeld. Die mag je overschrijven.'],
        ['Go to the Calendar tab. There is a row for every Tuesday and Thursday in 2027.', 'Fill in the yellow columns. Pick channel, theme and status from a list.', 'Other days? Change the date. The day and key date update by themselves.', 'The last column shows which key date falls within a week. You can add to the list on the Key dates tab, but keep it sorted by date.', 'Overview shows how many posts you planned and published each month.', 'The first row in the calendar is an example. You can overwrite it.'])
    for i, s in enumerate(stappen, 1):
        u.cell(3 + i, 1, i).font = F(bold=True, color=GROEN, size=11)
        c = u.cell(3 + i, 2, s); c.font = F(size=11); c.alignment = Alignment(wrap_text=True, vertical='top')
        u.cell(3 + i, 1).alignment = Alignment(vertical='top', horizontal='center'); u.row_dimensions[3 + i].height = 34
    u['B11'] = t('Liever dat wij de berichten maken? Bekijk toolmatch.nl/social-media-uitbesteden', 'Want us to create the posts? See toolmatch.nl/en/social-media-packages')
    u['B11'].hyperlink = t('https://toolmatch.nl/social-media-uitbesteden/', 'https://toolmatch.nl/en/social-media-packages/') + '?utm_source=contentkalender&utm_medium=download'
    u['B11'].font = F(size=11, underline='single', color=GROEN)
    u.column_dimensions['A'].width, u.column_dimensions['B'].width = 6, 92
    u['A1'].alignment = u['A2'].alignment = Alignment(horizontal='left')
    # Kalender
    k = wb.create_sheet(kal)
    titel(k, t('Contentkalender 2027', 'Content calendar 2027'), t('Vul de gele kolommen in', 'Fill in the yellow columns'))
    kop(k, 4, t(['Datum', 'Dag', 'Tijd', 'Kanaal', 'Thema', 'Onderwerp', 'Tekst', 'Beeld', 'Status', 'Inhaakdag binnen een week'], ['Date', 'Day', 'Time', 'Channel', 'Theme', 'Topic', 'Copy', 'Image', 'Status', 'Key date within a week']))
    data = [d for d in (D(1, 1) + td(i) for i in range(365)) if d.weekday() in (1, 3)]
    n, eind = len(dagen), 4 + len(data)
    ind = "'%s'!$A$5:$A$%d" % (inh, 4 + n + 30)
    inn = "'%s'!$C$5:$C$%d" % (inh, 4 + n + 30)
    wk = ','.join('"%s"' % x for x in t(['ma', 'di', 'wo', 'do', 'vr', 'za', 'zo'], ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']))
    vb = t([None, None, None, 'Instagram + Facebook', 'Ons werk', 'Binnen schilderen in de winter', 'Buiten is het te koud om te schilderen. Binnen niet. Welke kamer wil jij aanpakken?', 'Foto van een net geschilderde kamer', 'Idee'],
           [None, None, None, 'Instagram + Facebook', 'Our work', 'Painting indoors in winter', 'It’s too cold to paint outside. Inside is fine. Which room would you start with?', 'Photo of a freshly painted room', 'Idea'])
    from datetime import time
    for i, d in enumerate(data):
        r = 5 + i
        k.cell(r, 1, d).number_format = datf
        k.cell(r, 2, '=IF(A%d="","",CHOOSE(WEEKDAY(A%d,2),%s))' % (r, r, wk))
        k.cell(r, 3, time(18) if d.weekday() == 1 else time(9)).number_format = t('hh:mm', 'h:mm AM/PM')
        pos = 'COUNTIF(%s,"<"&A%d)+1' % (ind, r)
        k.cell(r, 10, '=IF(A%d="","",IFERROR(IF(AND(INDEX(%s,%s)>0,INDEX(%s,%s)<=A%d+6),INDEX(%s,%s),""),""))' % (r, ind, pos, ind, pos, r, inn, pos))
        for c in range(1, 11):
            x = k.cell(r, c); x.font, x.border = F(), RAND
            x.alignment = Alignment(vertical='top', wrap_text=c in (6, 7, 8, 10), horizontal='left')
            if c in (1, 3, 4, 5, 6, 7, 8, 9): x.fill = PatternFill('solid', fgColor=INVUL)
            if i == 0 and c > 3 and c < 10: x.value = vb[c - 1]
        k.row_dimensions[r].height = 42 if i == 0 else 28
    for kol, b in zip('ABCDEFGHIJ', (13, 7, 10, 22, 16, 32, 48, 30, 13, 34)): k.column_dimensions[kol].width = b
    k.freeze_panes = 'C5'; k.auto_filter.ref = 'A4:J%d' % eind
    status = t(['Idee', 'Geschreven', 'Ingepland', 'Geplaatst'], ['Idea', 'Written', 'Scheduled', 'Published'])
    lijsten = {'D': ['Instagram', 'Facebook', 'Instagram + Facebook', 'LinkedIn', 'TikTok', 'Google'], 'E': t(['Ons werk', 'Tips', 'Ons team', 'Vraag van klant', 'Aanbod'], ['Our work', 'Tips', 'Our team', 'Customer question', 'Offer']), 'I': status}
    for kol, l in lijsten.items():
        dv = DataValidation(type='list', formula1='"%s"' % ','.join(l), allow_blank=True, showErrorMessage=False); k.add_data_validation(dv); dv.add('%s5:%s%d' % (kol, kol, eind))
    for s, kl in zip(status, ('E7E9E7', 'FCE8B8', 'CFE3FA', 'C9EBD3')):
        k.conditional_formatting.add('I5:I%d' % eind, FormulaRule(formula=['$I5="%s"' % s], fill=PatternFill('solid', bgColor=kl)))
    k.page_setup.orientation, k.page_setup.fitToHeight, k.sheet_properties.pageSetUpPr.fitToPage = 'landscape', 0, True
    k.print_title_rows = '4:4'
    # Inhaakdagen
    h = wb.create_sheet(inh)
    titel(h, t('Inhaakdagen 2027', 'Key dates 2027'), t('Kies er een paar die bij je bedrijf passen', 'Pick a few that suit your business'))
    kop(h, 4, t(['Datum', 'Dag', 'Inhaakdag', 'Idee voor een bericht'], ['Date', 'Day', 'Key date', 'Post idea']))
    for i, (d, naam, tip) in enumerate(dagen):
        r = 5 + i
        for c, v in enumerate((d, '=IF(A%d="","",CHOOSE(WEEKDAY(A%d,2),%s))' % (r, r, wk), naam, tip), 1):
            x = h.cell(r, c, v); x.font, x.border, x.alignment = F(bold=c == 3), RAND, Alignment(horizontal='left', vertical='center')
        h.cell(r, 1).number_format = datf; h.row_dimensions[r].height = 20
    for kol, b in zip('ABCD', (13, 7, 40, 58)): h.column_dimensions[kol].width = b
    h.freeze_panes = 'A5'
    # Overzicht
    o = wb.create_sheet(ovz)
    titel(o, t('Overzicht per maand', 'Overview by month'), t('Telt vanzelf mee met de kalender', 'Counts along with the calendar'))
    kop(o, 4, [t('Maand', 'Month')] + [t('Met onderwerp', 'With a topic')] + status)
    mnd = t(['januari', 'februari', 'maart', 'april', 'mei', 'juni', 'juli', 'augustus', 'september', 'oktober', 'november', 'december'], ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'])
    kd, ko, ks = ["'%s'!$%s$5:$%s$%d" % (kal, c, c, eind) for c in 'AFI']
    for m in range(1, 13):
        r = 4 + m
        o.cell(r, 1, mnd[m - 1])
        rng = '%s,">="&DATE(2027,%d,1),%s,"<"&DATE(2027,%d,1)' % (kd, m, kd, m + 1)
        o.cell(r, 2, '=COUNTIFS(%s,%s,"?*")' % (rng, ko))
        for c in range(3, 7): o.cell(r, c, '=COUNTIFS(%s,%s,%s$4)' % (rng, ks, 'CDEF'[c - 3]))
    o.cell(17, 1, t('Totaal', 'Total'))
    for c in range(2, 7): o.cell(17, c, '=SUM(%s5:%s16)' % ('ABCDEF'[c - 1], 'ABCDEF'[c - 1]))
    for r in range(5, 18):
        for c in range(1, 7):
            x = o.cell(r, c); x.font, x.border, x.alignment = F(bold=r == 17), RAND, Alignment(horizontal='left')
            if r == 17: x.fill = PatternFill('solid', fgColor=LICHT)
    for kol in 'ABCDEF': o.column_dimensions[kol].width = 16
    # Ideeën
    e = wb.create_sheet(idee)
    titel(e, t('20 ideeën voor berichten', '20 post ideas'), t('Zet je favorieten in de kalender', 'Put your favorites in the calendar'))
    kop(e, 4, t(['Thema', 'Idee'], ['Theme', 'Idea']))
    th = lijsten['E']
    ideeen = t(
        [(0, 'Voor en na: twee foto’s van dezelfde klus'), (0, 'Een detail waar je trots op bent'), (0, 'Een klus die anders liep dan gedacht'), (0, 'Je werkplek aan het begin van de dag'), (1, 'Een fout die je vaak ziet en hoe je hem voorkomt'), (1, 'Drie dingen om op te letten voor je iemand belt'), (1, 'Onderhoudstip voor dit seizoen'), (1, 'Wat je zelf kunt doen en wat beter niet'), (2, 'Stel een collega voor'), (2, 'Wat zit er in je bus of tas?'), (2, 'Hoe je met dit werk begon'), (2, 'Een dag mee in vijf foto’s'), (3, 'De vraag die je deze week kreeg, met antwoord'), (3, 'Wat kost het ongeveer en waar hangt dat van af?'), (3, 'Hoe lang duurt het?'), (3, 'Laat volgers kiezen: kleur A of B?'), (4, 'Wanneer je weer plek hebt in de planning'), (4, 'Iets nieuws dat je nu ook doet'), (4, 'In welke plaatsen je werkt'), (4, 'Hoe een afspraak bij jou verloopt')],
        [(0, 'Before and after: two photos of the same job'), (0, 'A detail you’re proud of'), (0, 'A job that went differently than planned'), (0, 'Your workspace at the start of the day'), (1, 'A common mistake and how to avoid it'), (1, 'Three things to check before you call someone'), (1, 'A maintenance tip for this season'), (1, 'What you can do yourself and what you shouldn’t'), (2, 'Introduce a colleague'), (2, 'What’s in your van or bag?'), (2, 'How you started in this line of work'), (2, 'A day at work in five photos'), (3, 'The question you got this week, answered'), (3, 'What it roughly costs and what that depends on'), (3, 'How long does it take?'), (3, 'Let followers choose: color A or B?'), (4, 'When you have openings again'), (4, 'Something new you now offer'), (4, 'The areas you work in'), (4, 'How an appointment with you works')])
    for i, (a, b) in enumerate(ideeen):
        for c, v in enumerate((th[a], b), 1):
            x = e.cell(5 + i, c, v); x.font, x.border = F(bold=c == 1), RAND
        e.row_dimensions[5 + i].height = 20
    e.column_dimensions['A'].width, e.column_dimensions['B'].width = 20, 70
    for ws in wb:
        ws.sheet_properties.tabColor = GROEN
        ws.page_setup.paperSize = 9 if nl else 1
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight, ws.sheet_properties.pageSetUpPr.fitToPage = 1, 0, True
    wb._sheets = [wb[x] for x in (kal, inh, idee, ovz, hlp)]; wb.active = 0
    for ws in wb: ws.sheet_view.tabSelected = ws.title == kal
    wb.properties.creator = 'ToolMatch'; wb.properties.title = t('Contentkalender 2027', 'Content calendar template 2027')
    os.makedirs(os.path.dirname(uit), exist_ok=True); wb.save(uit); print(uit, len(data), n)


if __name__ == '__main__':
    maak(True, 'media/kalender-bestand-7f3kq9/contentkalender-2027.xlsx')
    maak(False, 'media/kalender-bestand-7f3kq9/content-calendar-template-2027.xlsx')
