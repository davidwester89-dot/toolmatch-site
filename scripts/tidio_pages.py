#!/usr/bin/env python3
"""Vergelijkingspagina AI-assistent vs Tidio, NL + EN (19-12-2026, nachtrun).
Hergebruikt page() uit platform_pages.py. Prijzen Tidio uit tidio.com/pricing, opgehaald 18/19-12-2026:
Starter $390/jaar (~$33 p/m, 50 AI+menselijke gesprekken), Growth vanaf $750/jaar (~$63 p/m, 100 tot 1.000 gesprekken),
Plus vanaf $300 p/m + gebruik, Premium op aanvraag (vanaf 3.000 Lyro-gesprekken); gratis plan 50 menselijke gesprekken
+ eenmalig 50 Lyro-gesprekken; 7 dagen proef zonder creditcard. Maandelijks betalen is duurder (jaar = '2 maanden gratis').
Elk kwartaal hercontroleren. Draai vanuit repo-root: python3 scripts/tidio_pages.py"""
import re
src = open("scripts/platform_pages.py", encoding="utf8").read()
exec(src[:src.index("# ---------------- NL")])

def fix_datum(fn, oud, nieuw):
    s = open(fn, encoding="utf8").read().replace(oud, nieuw).replace('"2026-12-12"', '"2026-12-19"').replace('datetime="2026-12-12"', 'datetime="2026-12-19"')
    open(fn, "w", encoding="utf8").write(s)

# ---------------- NL ----------------
NL_TABEL = """  <h2>Tidio en de AI-assistent naast elkaar</h2><div class="tabel"><table><thead><tr><th></th><th>AI-assistent van ToolMatch</th><th>Tidio (december 2026)</th></tr></thead><tbody>
<tr><td>Instapprijs per jaar</td><td>€490 per jaar, 500 gesprekken per maand</td><td>$390 per jaar, 50 gesprekken per maand (Starter)</td></tr>
<tr><td>Middenpakket</td><td>€89 per maand, 1.500 gesprekken</td><td>Vanaf $750 per jaar, 100 tot 1.000 gesprekken (Growth)</td></tr>
<tr><td>Groot pakket</td><td>€129 per maand, 4.000 gesprekken, zonder vermelding van de aanbieder</td><td>Plus vanaf $300 per maand plus gebruik; Premium op aanvraag</td></tr>
<tr><td>Gratis</td><td>Direct proberen met je eigen site, zonder account. Jaarabonnement: eerste maand gratis</td><td>Gratis plan met 50 gesprekken met een medewerker; 50 AI-gesprekken eenmalig. 7 dagen proef</td></tr>
<tr><td>Instellen</td><td>Webadres invullen, hij leest je site zelf in</td><td>Chatwidget, inbox en AI-agent Lyro zelf inrichten</td></tr>
<tr><td>Live chat met een medewerker</td><td>Nee: kan hij een vraag niet beantwoorden, dan laat de bezoeker naam en mail of telefoon achter</td><td>Ja, met gedeelde inbox</td></tr>
<tr><td>Valuta en factuur</td><td>Euro, Nederlandse factuur met btw</td><td>Dollar</td></tr>
</tbody></table></div>
  <h2>Wanneer is Tidio de betere keuze?</h2><p>Wil je zelf live chatten met bezoekers, berichten uit meerdere kanalen in één inbox en een gratis plan om mee te beginnen, dan is Tidio een sterk pakket. Wil je vooral een assistent die zonder instelwerk vragen beantwoordt, in het Nederlands, met een factuur in euro en genoeg gesprekken voor een drukke maand, dan past de AI-assistent van ToolMatch beter.</p>
  <h2>Wat de AI-assistent anders doet</h2><ul><li><strong>Ruimer in gesprekken.</strong> Voor €490 per jaar heb je 500 gesprekken per maand. Het Starter-pakket van Tidio telt 50 gesprekken per maand voor $390 per jaar.</li><li><strong>Nul instelwerk.</strong> Vul je webadres in en binnen een minuut stel je je eerste vraag. Pas je je site aan, dan leest hij die vanzelf opnieuw in.</li><li><strong>Verzint geen prijzen.</strong> Bedragen, tijden en telefoonnummers noemt hij alleen als ze letterlijk op je site staan.</li><li><strong>Vragen worden klanten.</strong> Kan hij iets niet beantwoorden, dan laat de bezoeker naam en mail of telefoon achter. Dat krijg je meteen in je mail.</li><li><strong>Leert elke week bij.</strong> Je krijgt een korte mail met de vragen die hij niet wist. Vul het antwoord in en hij weet het voortaan.</li></ul>
  <p>Ook vergeleken: <a href="/assistent/chatbase-alternatief/">Chatbase-alternatief</a>.</p>
"""
NL_STAPPEN = [("Maak je assistent.", 'Vul je webadres in op <a href="/assistent/">de assistentpagina</a> en stel de vragen die je klanten nu in Tidio stellen.'),
              ("Vergelijk de antwoorden.", "Kijk of hij de juiste informatie geeft en eerlijk zegt wat hij niet weet."),
              ("Wissel de code om.", 'Kies een pakket, haal de Tidio-code van je site en plak onze ene regel code. Op <a href="/assistent/wordpress/">WordPress</a> kan het met onze gratis plugin, voor <a href="/assistent/shopify/">Shopify</a> staat er een eigen handleiding.')]
page("nl", "/assistent/tidio-alternatief/", "/en/assistant/tidio-alternative/", "Tidio-alternatief",
     "Tidio-alternatief in het Nederlands, in euro | ToolMatch",
     "Nederlands alternatief voor Tidio? Vergelijk prijzen en gesprekken. AI-assistent vanaf €49 per maand, 500 gesprekken, zonder instelwerk, gratis proberen.",
     "Tidio-alternatief: de AI-assistent in het Nederlands", "Maarten Schouten",
     "Zoek je een alternatief voor Tidio dat in het Nederlands werkt en in euro factureert? De AI-assistent van ToolMatch leest je website zelf in en beantwoordt vragen van klanten met je eigen informatie. Hij kost vanaf €49 per maand voor 500 gesprekken, of €490 per jaar met de eerste maand gratis. Het Starter-pakket van Tidio kost $390 per jaar voor 50 gesprekken per maand.",
     NL_TABEL + "  <h2>Overstappen van Tidio in drie stappen</h2>" + ol(NL_STAPPEN),
     [("Is er een Nederlands alternatief voor Tidio?", 'Ja. De <a href="/assistent/">AI-assistent van ToolMatch</a> werkt volledig in het Nederlands, factureert in euro met btw en bewaart gesprekken in de EU. Je probeert hem gratis met je eigen website.'),
      ("Wat kost Tidio per maand?", "Volgens de prijspagina van Tidio (december 2026) kost Starter $390 per jaar, ongeveer $33 per maand, voor 50 gesprekken per maand. Growth begint bij $750 per jaar, Plus bij $300 per maand plus gebruik. Maandelijks betalen is duurder dan per jaar."),
      ("Is de AI-assistent goedkoper dan Tidio?", "Per gesprek wel. Onze Basis kost €490 per jaar voor 500 gesprekken per maand, het Starter-pakket van Tidio $390 per jaar voor 50 gesprekken. Tidio heeft wel een gratis plan en live chat met een medewerker; dat hebben wij niet."),
      ("Kan ik live blijven chatten zoals in Tidio?", "Nee. De assistent beantwoordt vragen zelf. Weet hij het antwoord niet, dan laat de bezoeker naam en mail of telefoon achter en krijg jij dat direct in je mail."),
      ("Werkt het op mijn webshop?", 'Ja. Op elke site waar je een regel code kunt plakken: WordPress, WooCommerce, Shopify, Wix, Lightspeed, JouwWeb en maatwerk. Zie de handleiding voor <a href="/assistent/shopify/">Shopify</a>.')],
     [(re.sub(r"<[^>]+>", "", n), re.sub(r"<[^>]+>", "", x)) for n, x in NL_STAPPEN])
fix_datum("assistent/tidio-alternatief/index.html", "12 december 2026", "19 december 2026")

# ---------------- EN ----------------
EN_TABEL = """  <h2>Tidio and the AI assistant side by side</h2><div class="tabel"><table><thead><tr><th></th><th>ToolMatch assistant</th><th>Tidio (December 2026)</th></tr></thead><tbody>
<tr><td>Entry price per year</td><td>$490 per year, 500 conversations a month</td><td>$390 per year, 50 conversations a month (Starter)</td></tr>
<tr><td>Mid plan</td><td>$89 per month, 1,500 conversations</td><td>From $750 per year, 100 to 1,000 conversations (Growth)</td></tr>
<tr><td>Large plan</td><td>$129 per month, 4,000 conversations, without provider branding</td><td>Plus from $300 per month plus usage; Premium on request</td></tr>
<tr><td>Free</td><td>Try it instantly with your own site, no account. Yearly plan: first month free</td><td>Free plan with 50 human conversations; 50 AI conversations one-off. 7-day trial</td></tr>
<tr><td>Set-up</td><td>Enter your web address, it reads your site itself</td><td>Configure the chat widget, inbox and Lyro AI agent yourself</td></tr>
<tr><td>Live chat with an agent</td><td>No: when it can't answer, the visitor leaves a name and email or phone number</td><td>Yes, with a shared inbox</td></tr>
</tbody></table></div>
  <h2>When is Tidio the better choice?</h2><p>If you want to live chat with visitors yourself, handle several channels in one inbox and start on a free plan, Tidio is a strong package. If you mainly want an assistant that answers questions without set-up and has enough conversations for a busy month, the ToolMatch assistant is the better fit.</p>
  <h2>What the AI assistant does differently</h2><ul><li><strong>More conversations.</strong> $490 per year gets you 500 conversations a month. Tidio's Starter plan includes 50 a month for $390 per year.</li><li><strong>Zero set-up.</strong> Enter your web address and ask your first question within a minute. Change your site and it reads it again automatically.</li><li><strong>Never makes up prices.</strong> It only mentions amounts, times and phone numbers that are literally on your site.</li><li><strong>Questions become customers.</strong> When it can't answer, the visitor leaves a name and email or phone number, which you get by email right away.</li><li><strong>Learns every week.</strong> You get a short email with the questions it didn't know. Add the answer and it knows from then on.</li></ul>
  <p>Also compared: <a href="/en/assistant/chatbase-alternative/">Chatbase alternative</a>.</p>
"""
EN_STEPS = [("Create your assistant.", 'Enter your web address on <a href="/en/assistant/">the assistant page</a> and ask the questions your customers ask in Tidio today.'),
            ("Compare the answers.", "Check that it gives the right information and is honest about what it doesn't know."),
            ("Swap the code.", 'Choose a plan, remove the Tidio code from your site and paste our single line of code. On <a href="/en/assistant/wordpress/">WordPress</a> you can use our free plugin.')]
page("en", "/en/assistant/tidio-alternative/", "/assistent/tidio-alternatief/", "Tidio alternative",
     "Tidio alternative: 500 AI conversations from $49/month",
     "Looking for a Tidio alternative? Compare prices and conversations. An AI assistant that reads your site itself, 500 conversations from $49 a month. Try it free.",
     "A Tidio alternative with zero set-up", "Joris Veenstra",
     "Looking for an alternative to Tidio? The ToolMatch assistant reads your website by itself and answers customer questions with your own information. It costs from $49 per month for 500 conversations, or $490 per year with the first month free. Tidio's Starter plan is $390 per year for 50 conversations a month.",
     EN_TABEL + "  <h2>Switching from Tidio in three steps</h2>" + ol(EN_STEPS),
     [("What is a good alternative to Tidio?", 'The <a href="/en/assistant/">ToolMatch assistant</a> is built for small businesses that want an AI chatbot without set-up work. You try it free with your own website, without an account.'),
      ("How much does Tidio cost per month?", "According to Tidio's pricing page (December 2026), Starter is $390 per year, about $33 a month, for 50 conversations a month. Growth starts at $750 per year, Plus at $300 per month plus usage. Paying monthly costs more than paying yearly."),
      ("Is it cheaper than Tidio?", "Per conversation, yes. Our Basic is $490 per year for 500 conversations a month, Tidio Starter $390 per year for 50. Tidio does have a free plan and live chat with an agent, which we don't."),
      ("Can I keep live chatting like in Tidio?", "No. The assistant answers questions itself. When it doesn't know, the visitor leaves a name and email or phone number and you get it by email right away."),
      ("Does it work on my online store?", "Yes. On any site where you can paste one line of code: WordPress, WooCommerce, Shopify, Wix, Squarespace, Webflow and custom sites.")],
     [(re.sub(r"<[^>]+>", "", n), re.sub(r"<[^>]+>", "", x)) for n, x in EN_STEPS])
fix_datum("en/assistant/tidio-alternative/index.html", "12 December 2026", "19 December 2026")
