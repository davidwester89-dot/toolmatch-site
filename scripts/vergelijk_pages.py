#!/usr/bin/env python3
"""Vergelijkingspagina AI-assistent vs Chatbase, NL + EN (13-12-2026).
Hergebruikt page() uit platform_pages.py. Prijzen Chatbase gecontroleerd op chatbase.co/pricing 13-12-2026.
Draai vanuit repo-root: python3 scripts/vergelijk_pages.py"""
import re
src = open("scripts/platform_pages.py", encoding="utf8").read()
exec(src[:src.index("# ---------------- NL")])
D = "2026-12-13"

def fix_datum(fn, oud, nieuw):
    s = open(fn, encoding="utf8").read().replace(oud, nieuw).replace('"2026-12-12"', '"2026-12-13"').replace('datetime="2026-12-12"', 'datetime="2026-12-13"')
    open(fn, "w", encoding="utf8").write(s)

# ---------------- NL ----------------
NL_TABEL = """  <h2>Chatbase en de AI-assistent naast elkaar</h2><div class="tabel"><table><thead><tr><th></th><th>AI-assistent van ToolMatch</th><th>Chatbase (december 2026)</th></tr></thead><tbody>
<tr><td>Instapprijs</td><td>€49 per maand, of €490 per jaar</td><td>$40 per maand, of $32 per maand per jaar (Hobby)</td></tr>
<tr><td>Middenpakket</td><td>€89 per maand, 1.500 gesprekken</td><td>$150 per maand, 4.000 berichtcredits (Basic)</td></tr>
<tr><td>Zonder vermelding van de aanbieder</td><td>Inbegrepen in Premium (€129 per maand)</td><td>Extra $99 per maand</td></tr>
<tr><td>Proberen</td><td>Direct met je eigen site, zonder account. Jaarabonnement: eerste maand gratis</td><td>7 dagen proefperiode</td></tr>
<tr><td>Instellen</td><td>Webadres invullen, hij leest je site zelf in</td><td>Bronnen toevoegen en instellen in een Engelstalig dashboard</td></tr>
<tr><td>Valuta en factuur</td><td>Euro, Nederlandse factuur met btw</td><td>Dollar</td></tr>
<tr><td>Onbeantwoorde vragen</td><td>Elke week een mail met vragen die hij niet wist</td><td>Zelf terugzoeken in het dashboard</td></tr>
<tr><td>Gesprekken</td><td>Opgeslagen in de EU, na 12 maanden gewist</td><td>Zie voorwaarden van Chatbase</td></tr>
</tbody></table></div>
  <h2>Wanneer is Chatbase de betere keuze?</h2><p>Als je zelf graag aan de knoppen zit, veel verschillende bronnen wilt koppelen en een Engelstalige omgeving geen bezwaar is, is Chatbase een sterk platform. Het Hobby-pakket is in dollars ook iets goedkoper dan onze Basis. Wil je vooral dat het werkt zonder instelwerk, in het Nederlands, met een factuur in euro en een assistent die geen bedragen verzint, dan past de AI-assistent van ToolMatch beter.</p>
  <h2>Wat de AI-assistent anders doet</h2><ul><li><strong>Nul instelwerk.</strong> Vul je webadres in en binnen een minuut stel je je eerste vraag. Pas je je site aan, dan leest hij die vanzelf opnieuw in.</li><li><strong>Verzint geen prijzen.</strong> Bedragen, tijden en telefoonnummers noemt hij alleen als ze letterlijk op je site staan. Weet hij het niet, dan zegt hij dat eerlijk.</li><li><strong>Vragen worden klanten.</strong> Kan hij iets niet beantwoorden, dan laat de bezoeker naam en mail of telefoon achter. Dat krijg je meteen in je mail.</li><li><strong>Leert elke week bij.</strong> Je krijgt een korte mail met de vragen die hij niet wist. Vul het antwoord in en hij weet het voortaan.</li><li><strong>Spreekt je klant aan zoals jij.</strong> Gebruik je u op je site, dan doet de assistent dat ook. Kleur en logo komen van je eigen website.</li></ul>
  <p>Ook vergeleken: <a href="/assistent/tidio-alternatief/">Tidio-alternatief</a>.</p>
"""
NL_STAPPEN = [("Maak je assistent.", 'Vul je webadres in op <a href="/assistent/">de assistentpagina</a> en stel dezelfde vragen die je in Chatbase test.'),
              ("Vergelijk de antwoorden.", "Kijk of hij de juiste informatie geeft en eerlijk zegt wat hij niet weet."),
              ("Wissel de code om.", 'Kies een pakket, haal de Chatbase-code van je site en plak onze ene regel code. Op <a href="/assistent/wordpress/">WordPress</a> kan het met onze gratis plugin.')]
page("nl", "/assistent/chatbase-alternatief/", "/en/assistant/chatbase-alternative/", "Chatbase-alternatief",
     "Chatbase-alternatief in het Nederlands, in euro | ToolMatch",
     "Op zoek naar een Nederlands alternatief voor Chatbase? Vergelijk prijzen en functies. AI-assistent vanaf €49 per maand, zonder instelwerk, gratis proberen.",
     "Chatbase-alternatief: de AI-assistent in het Nederlands", "Maarten Schouten",
     "Zoek je een alternatief voor Chatbase dat in het Nederlands werkt en in euro factureert? De AI-assistent van ToolMatch leest je website zelf in, beantwoordt vragen van klanten met je eigen informatie en verzint geen prijzen. Hij kost vanaf €49 per maand, of €490 per jaar met de eerste maand gratis.",
     NL_TABEL + "  <h2>Overstappen van Chatbase in drie stappen</h2>" + ol(NL_STAPPEN),
     [("Is er een Nederlands alternatief voor Chatbase?", 'Ja. De <a href="/assistent/">AI-assistent van ToolMatch</a> werkt volledig in het Nederlands, factureert in euro met btw en bewaart gesprekken in de EU. Je probeert hem gratis met je eigen website.'),
      ("Is de AI-assistent goedkoper dan Chatbase?", "Het instappakket van Chatbase kost $40 per maand, onze Basis €49. Bij het middenpakket en zonder vermelding van de aanbieder ben je bij ons voordeliger: Plus kost €89 per maand, Chatbase Basic $150, en het weghalen van de Chatbase-vermelding kost daar $99 per maand extra."),
      ("Kan ik mijn Chatbase-instellingen meenemen?", "Dat hoeft niet. De assistent leest je website zelf in. Antwoorden die niet op je site staan, vul je aan via de weekmail met open vragen."),
      ("Werkt het op dezelfde websites als Chatbase?", "Ja. Op elke site waar je een regel code kunt plakken: WordPress, WooCommerce, Shopify, Wix, Squarespace, Lightspeed, JouwWeb en maatwerk."),
      ("Hoe snel kan ik overstappen?", "Uitproberen kan direct. Na je bestelling vervang je de Chatbase-code door onze ene regel code en staat de assistent live.")],
     [(re.sub(r"<[^>]+>", "", n), re.sub(r"<[^>]+>", "", x)) for n, x in NL_STAPPEN])
fix_datum("assistent/chatbase-alternatief/index.html", "12 december 2026", "13 december 2026")

# ---------------- EN ----------------
EN_TABEL = """  <h2>Chatbase and the AI assistant side by side</h2><div class="tabel"><table><thead><tr><th></th><th>ToolMatch assistant</th><th>Chatbase (December 2026)</th></tr></thead><tbody>
<tr><td>Entry price</td><td>$49 per month, or $490 per year</td><td>$40 per month, or $32 per month billed yearly (Hobby)</td></tr>
<tr><td>Mid plan</td><td>$89 per month, 1,500 conversations</td><td>$150 per month, 4,000 message credits (Basic)</td></tr>
<tr><td>Without provider branding</td><td>Included in Premium ($129 per month)</td><td>Extra $99 per month</td></tr>
<tr><td>Trying it</td><td>Instantly with your own site, no account. Yearly plan: first month free</td><td>7-day trial</td></tr>
<tr><td>Set-up</td><td>Enter your web address, it reads your site itself</td><td>Add and configure sources in the dashboard</td></tr>
<tr><td>Unanswered questions</td><td>A weekly email with questions it couldn't answer</td><td>Look them up yourself in the dashboard</td></tr>
<tr><td>Conversations</td><td>Stored in the EU, deleted after 12 months</td><td>See Chatbase's terms</td></tr>
</tbody></table></div>
  <h2>When is Chatbase the better choice?</h2><p>If you like to fine-tune everything yourself and connect many different sources, Chatbase is a strong platform, and its Hobby plan is a little cheaper than our Basic. If you mainly want something that works without set-up, never makes up prices and turns unanswered questions into leads, the ToolMatch assistant is the better fit.</p>
  <h2>What the AI assistant does differently</h2><ul><li><strong>Zero set-up.</strong> Enter your web address and ask your first question within a minute. Change your site and it reads it again automatically.</li><li><strong>Never makes up prices.</strong> It only mentions amounts, times and phone numbers that are literally on your site. If it doesn't know, it says so.</li><li><strong>Questions become customers.</strong> When it can't answer, the visitor leaves a name and email or phone number, which you get by email right away.</li><li><strong>Learns every week.</strong> You get a short email with the questions it didn't know. Add the answer and it knows from then on.</li><li><strong>Your look and tone.</strong> Colors and logo come from your own website.</li></ul>
  <p>Also compared: <a href="/en/assistant/tidio-alternative/">Tidio alternative</a>.</p>
"""
EN_STEPS = [("Create your assistant.", 'Enter your web address on <a href="/en/assistant/">the assistant page</a> and ask the same questions you test in Chatbase.'),
            ("Compare the answers.", "Check that it gives the right information and is honest about what it doesn't know."),
            ("Swap the code.", 'Choose a plan, remove the Chatbase code from your site and paste our single line of code. On <a href="/en/assistant/wordpress/">WordPress</a> you can use our free plugin.')]
page("en", "/en/assistant/chatbase-alternative/", "/assistent/chatbase-alternatief/", "Chatbase alternative",
     "Chatbase alternative with zero set-up, from $49/month",
     "Looking for a Chatbase alternative? Compare prices and features. An AI assistant that reads your site itself, from $49 per month. Try it free on your own site.",
     "A Chatbase alternative with zero set-up", "Joris Veenstra",
     "Looking for an alternative to Chatbase? The ToolMatch assistant reads your website by itself, answers customer questions with your own information and never makes up prices. It costs from $49 per month, or $490 per year with the first month free.",
     EN_TABEL + "  <h2>Switching from Chatbase in three steps</h2>" + ol(EN_STEPS),
     [("What is a good alternative to Chatbase?", 'The <a href="/en/assistant/">ToolMatch assistant</a> is built for small businesses that want a chatbot without set-up work. You try it free with your own website, without an account.'),
      ("Is it cheaper than Chatbase?", "Chatbase's entry plan is $40 per month, our Basic is $49. On the mid plan and without branding you pay less with us: Plus is $89 per month, Chatbase Basic $150, and removing the Chatbase branding costs an extra $99 per month there."),
      ("Can I bring my Chatbase settings?", "There is no need. The assistant reads your website itself. Answers that aren't on your site can be added through the weekly email with open questions."),
      ("Does it work on the same websites?", "Yes. On any site where you can paste one line of code: WordPress, WooCommerce, Shopify, Wix, Squarespace, Webflow and custom sites."),
      ("How quickly can I switch?", "You can try it right away. After ordering, replace the Chatbase code with our single line and the assistant is live.")],
     [(re.sub(r"<[^>]+>", "", n), re.sub(r"<[^>]+>", "", x)) for n, x in EN_STEPS])
fix_datum("en/assistant/chatbase-alternative/index.html", "12 December 2026", "13 December 2026")
