#!/usr/bin/env python3
"""Maakt de pdf's van de voorwaarden: algemene-voorwaarden/algemene-voorwaarden-toolmatch.pdf uit scripts/algemene-voorwaarden.md
en en/terms/terms-and-conditions-toolmatch.pdf uit scripts/terms-and-conditions.md (zelfde opmaak als versie 4),
en in dezelfde opmaak de pdf's van de verwerkersovereenkomst."""
import re, html, pathlib
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

R = pathlib.Path(__file__).resolve().parent.parent
TALEN = {
    "nl": dict(bron="scripts/algemene-voorwaarden.md", pdf="algemene-voorwaarden/algemene-voorwaarden-toolmatch.pdf", kop="Algemene voorwaarden", versie="Versie", artikel="Artikel", pagina="Pagina", onder="Matchcheck (eenmanszaak) &nbsp;·&nbsp; KvK 42213411 &nbsp;·&nbsp; Nederland"),
    "en": dict(bron="scripts/terms-and-conditions.md", pdf="en/terms/terms-and-conditions-toolmatch.pdf", kop="Terms and conditions", versie="Version", artikel="Article", pagina="Page", onder="Matchcheck (sole proprietorship) &nbsp;·&nbsp; KvK 42213411 &nbsp;·&nbsp; The Netherlands"),
}
TALEN["avg-nl"] = dict(TALEN["nl"], bron="scripts/verwerkersovereenkomst.md", pdf="verwerkersovereenkomst/verwerkersovereenkomst-toolmatch.pdf", kop="Verwerkersovereenkomst")
TALEN["avg-en"] = dict(TALEN["en"], bron="scripts/data-processing-agreement.md", pdf="en/data-processing-agreement/data-processing-agreement-toolmatch.pdf", kop="Data processing agreement")
NAVY, GRIJS = HexColor("#1A365D"), HexColor("#5a6776")
titel = ParagraphStyle("titel", fontName="Helvetica-Bold", fontSize=18, leading=28, alignment=TA_CENTER, textColor=NAVY)
onder = ParagraphStyle("onder", fontName="Helvetica", fontSize=10, leading=14, alignment=TA_CENTER, textColor=GRIJS)
kop = ParagraphStyle("kop", fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=NAVY, spaceBefore=13, spaceAfter=5, keepWithNext=True)
tekst = ParagraphStyle("tekst", fontName="Helvetica", fontSize=9.5, leading=13, alignment=TA_JUSTIFY, spaceAfter=5)
punt = ParagraphStyle("punt", parent=tekst, alignment=TA_LEFT, leftIndent=12, spaceAfter=1)

def inline(t):
    t = html.escape(t, quote=False).replace("€", "&euro;")
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)

def maak(t):
    md = (R / t["bron"]).read_text(encoding="utf-8")
    versie, datum = re.match(rf"{t['versie']} (\d+), ([^.]+)\.", md.split("\n")[2]).groups()
    blok, lijst = [Paragraph(t["kop"], titel), Paragraph("ToolMatch", titel), Spacer(1, 4),
                   Paragraph(f"{t['versie']} {versie} &nbsp;·&nbsp; {datum}", onder), Paragraph(t["onder"], onder), Spacer(1, 8)], False
    for regel in md[md.find(f"## {t['artikel']} 1."):].split("\n"):
        r = regel.rstrip()
        if r.startswith("- "):
            blok.append(Paragraph("• " + inline(r[2:]), punt)); lijst = True; continue
        if lijst: blok.append(Spacer(1, 4)); lijst = False
        if not r or r == "---": continue
        m = re.match(rf"## ({t['artikel']} \d+\. .*)", r)
        blok.append(Paragraph(inline(m.group(1)), kop) if m else Paragraph(inline(r), tekst))

    def voet(c, d):
        c.saveState(); c.setFont("Helvetica", 7.5); c.setFillColor(GRIJS)
        c.drawCentredString(A4[0] / 2, 28, f"{t['kop']} ToolMatch  ·  {t['versie']} {versie}  ·  {datum}  ·  {t['pagina']} {d.page}")
        c.restoreState()

    uit = R / t["pdf"]
    doc = SimpleDocTemplate(str(uit), pagesize=A4, leftMargin=57, rightMargin=57, topMargin=48, bottomMargin=56,
                            title=f"{t['kop']} ToolMatch", author="ToolMatch / Matchcheck", subject=f"{t['kop']} – {t['versie'].lower()} {versie}")
    doc.build(blok, onFirstPage=voet, onLaterPages=voet)
    print("geschreven", t["pdf"], uit.stat().st_size, "bytes")
    return uit

nl = maak(TALEN["nl"])
(nl.parent / "algemene-voorwaarden-ai-tool-match.pdf").write_bytes(nl.read_bytes())  # oud adres, staat in verstuurde mails
for t in ("en", "avg-nl", "avg-en"): maak(TALEN[t])
