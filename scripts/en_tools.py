#!/usr/bin/env python3
"""Engelse toolpagina's (Dave 17-12-2026: EN loopt parallel aan NL): prijscalculator, klantportaal, social posts.
Draai vanuit repo-root: python3 scripts/en_tools.py  (JS: scripts/js_en.py maakt calc-en.js, portal-en.js, social-en.js)."""
import re

src = open("scripts/en_pages.py", encoding="utf8").read()
src = re.sub(r"(?m)^home\(\);.*$", "", src)
ns = {"__name__": "en_tools"}
exec(src, ns)
D, DL = "2026-12-17", "17 December 2026"

def nl_css(path):
    s = open(path.strip("/") + "/index.html", encoding="utf8").read().split("</head>")[0]
    return "".join(re.findall(r"<style>.*?</style>", s, re.S))

def nl_pair(nl, en):
    B = ns["BASE"]; fn = nl.strip("/") + "/index.html"
    s = open(fn, encoding="utf8").read()
    links = (f'<link rel="alternate" hreflang="nl" href="{B}{nl}">\n<link rel="alternate" hreflang="en" href="{B}{en}">\n'
             f'<link rel="alternate" hreflang="x-default" href="{B}{nl}">\n')
    if f'hreflang="en" href="{B}' not in s:
        s = re.sub(r'(<link rel="canonical"[^>]*>\n)', lambda m: m.group(1) + links, s, count=1); assert links in s, fn
    s = s.replace('<a class="lang" href="/en/"', f'<a class="lang" href="{en}"')
    open(fn, "w", encoding="utf8").write(s)

CTA = lambda anchor: f'<div class="pcta"><a class="btn" href="#{anchor}">Try it now</a><a class="btn ghost" href="/en/#request">Request a custom demo</a></div>'
DEMO_CTA = '<div class="demo-cta"{st}><p><strong>{q}</strong> {t}</p><a class="btn" href="/en/#request">Request a free demo</a></div>'

def app_ld(name, path):
    return {"@type": "WebPage", "name": name, "url": ns["BASE"] + path, "inLanguage": "en", "isAccessibleForFree": True}

# ---------------- price calculator ----------------
def calculator():
    p = "/en/price-calculator-for-your-website/"; ns["PAIRS"][p] = "/prijscalculator-website/"
    demo = '''  <form id="calc" class="demo calc" aria-label="Price calculator demo" onsubmit="return false">
    <div class="modi" role="group" aria-label="Choose an example business"><button type="button" data-br="schoonmaak" aria-pressed="true">🧽 Cleaning</button><button type="button" data-br="schilder" aria-pressed="false">🖌️ Painter</button><button type="button" data-br="hovenier" aria-pressed="false">🌳 Landscaper</button></div>
    <div class="cgrid" id="calc-velden"></div>
    <details><summary>Adjust the business's rates</summary><div class="cgrid" id="calc-tarief" style="margin-top:10px"></div></details>
    <div id="calc-uit" aria-live="polite"></div>
    <div class="acties"><button class="btn" type="button" id="calc-offerte">Create the quote</button></div>
    <p class="note">The quote text is written with AI. Don't use real customer data. We store nothing.</p>
  </form>
  <div id="offerte" hidden>
    <div class="offbox">
      <h3>Quote</h3><p class="nr" id="off-nr"></p>
      <pre id="off-tekst"></pre>
      <form class="akk" id="akkoord" novalidate>
        <label for="ak-naam">Your name</label><input type="text" id="ak-naam" name="naam" autocomplete="off">
        <label>Your signature</label><canvas id="sig" aria-label="Sign here"></canvas>
        <div class="rij"><button type="button" class="wis" id="sig-wis">Clear signature</button></div>
        <label class="rij" style="color:#222;font-size:14px"><input type="checkbox" name="ok" style="width:20px;height:20px"> I approve this quote</label>
        <button class="btn" type="submit">Approve</button>
        <p class="msg" id="ak-msg" role="status"></p>
      </form>
      <div class="bewijs" id="bewijs" hidden aria-live="polite">
        <p><b>✓ Approval recorded</b></p>
        <p>By <strong id="bw-naam"></strong> on <span id="bw-tijd"></span></p>
        <img id="bw-sig" alt="Signature">
        <p>Verification code <strong id="bw-code"></strong></p>
      </div>
    </div>
''' + DEMO_CTA.format(st="", q="Want this on your own website, with your rates and branding?", t="A free demo for your business within 48 hours.") + "\n  </div>\n"
    body = nl_css("/prijscalculator-website/") + demo + '''
  <h2>What does a price calculator do for your business?</h2>
  <p>Many customers drop out when they first have to fill in a form and then wait days for a price. With a calculator they see the cost right away. Whoever still sends a request already knows the price and is serious. That saves you calls, calculations and quotes that never turn into work.</p>
  <ul><li><strong>More requests.</strong> A price on your site lowers the threshold, in the evening and on weekends too.</li><li><strong>Better requests.</strong> You get the measurements, wishes and an approval in one go.</li><li><strong>Less calculating.</strong> The calculator uses your rates and standards, the same way every time.</li><li><strong>Faster approval.</strong> The customer signs online and you schedule the job.</li></ul>
  ''' + CTA("calc") + '''
  <h2>How it works</h2>
  <ol class="stappen"><li><strong>The customer answers a few questions.</strong> For example area, number of windows or how often per week.</li><li><strong>The calculator uses your rates.</strong> Hourly rate, standards, fixed items and tax, exactly the way you calculate.</li><li><strong>AI writes the quote.</strong> A neat text in your tone, with all items and terms.</li><li><strong>The customer approves online.</strong> Name, signature and a tick. You get the quote and the proof of approval by email.</li></ol>
  <h2>Examples by industry</h2>
  <div class="tabel"><table><thead><tr><th>Industry</th><th>What the customer enters</th><th>What the calculator uses</th></tr></thead><tbody>
  <tr><td>Cleaning company</td><td>Area, times per week, restrooms</td><td>Area per hour, hourly rate, window cleaning</td></tr>
  <tr><td>Painter</td><td>Wall area, window frames, coats</td><td>Price per m² per coat, price per frame, repairs</td></tr>
  <tr><td>Landscaper</td><td>Paving, lawn, meters of fence</td><td>Price per m², per meter, removal</td></tr>
  <tr><td>Movers</td><td>Number of rooms, floor, distance</td><td>Volume, crew, mileage</td></tr>
  <tr><td>Rentals</td><td>Product, number of days, delivery</td><td>Day rate, deposit, transport</td></tr>
  </tbody></table></div>
  <p>Want to turn loose notes into an AI quote yourself? Try the <a href="/en/try-ai-free/">free AI tool</a> or read more about <a href="/en/automate-quotes-with-ai/">automating quotes with AI</a>.</p>
  <h2>Online approval: what is recorded?</h2>
  <p>With an approval we record the full quote text, the customer's name, the signature, date and time, and a verification code calculated from that data. If a single character of the quote changes later, the code no longer matches. Customer and business both get a PDF copy, so you can always show what was agreed.</p>
  <h2>Price calculator or quote form?</h2>
  <div class="tabel"><table><thead><tr><th></th><th>Quote form</th><th>Price calculator with approval</th></tr></thead><tbody>
  <tr><td>Price for the customer</td><td>After days, by email</td><td>Right away on screen</td></tr>
  <tr><td>Your work</td><td>Calling, calculating, typing quotes</td><td>Checking and scheduling</td></tr>
  <tr><td>Approval</td><td>Email, print, scan</td><td>Online, with signature</td></tr>
  <tr><td>Quality of requests</td><td>Many price shoppers</td><td>Customers who already know the price</td></tr>
  </tbody></table></div>
  <p>A price calculator is part of the Start plan ($99 per month) when it uses one price list. Integrations with your calendar or accounting fall under Pro ($249 per month). See <a href="/en/ai-tool-pricing/">all plans and prices</a>. No good website yet? A calculator also fits in a site from the <a href="/en/website-builder/">website builder</a>.</p>
'''
    faq = [("Can customers really calculate the price themselves?", "Yes. The calculator uses your own rates and standards. The customer enters a few details and sees the price right away."),
           ("Is an online approval with a signature valid?", "In most countries an approval with name, signature, date and time is a valid agreement for ordinary jobs. For large contracts, check the rules in your country."),
           ("Can I use my own rates?", "Yes. In the custom version the calculator uses your exact rates, standards, fixed items and tax."),
           ("Does it work on my existing website?", "Yes. You add one line of code, or we do it for you. It works with WordPress, Shopify, Wix, Squarespace and custom sites."),
           ("What does a price calculator cost?", "Start: $99 per month with one price list. With integrations: Pro, $249 per month. Prices exclude tax."),
           ("Is my data stored in this demo?", "No. The demo calculates in your browser and nothing is stored.")]
    ns["article"](p, "Price calculator", "Price calculator for your website with online approval",
        "Let customers calculate the price themselves, get a neat quote and approve it online with a signature. Try the free price calculator demo.",
        "A price calculator for your website, with online approval",
        "With a price calculator on your website, customers calculate what the job costs themselves, get a neat quote right away and approve it online with their name and signature. You get a warm request with proof of approval, without emailing back and forth. Try it below with a cleaning company, painter or landscaper.",
        body, faq, "article", extra_ld=app_ld("Price calculator with online approval (demo)", p), scripts='<script src="/calc-en.js?v=1" defer></script>\n', d=D, dl=DL)
    nl_pair("/prijscalculator-website/", p)

# ---------------- client portal ----------------
def portal():
    p = "/en/client-portal/"; ns["PAIRS"][p] = "/klantportaal-laten-maken/"
    demo = '''  <div class="pcta"><a class="btn" href="#portaal">Try the portal</a><a class="btn ghost" href="/en/#request">Request a custom demo</a></div>
  <div id="portaal" aria-label="Client portal demo">
    <div class="wl"><span>Branding:</span><input type="text" id="wl-naam" value="Northside Builders" maxlength="30" aria-label="Business name">
      <div class="kl" role="radiogroup" aria-label="Color"><label style="background:#2b6cb0"><input type="radio" name="wl-kleur" value="#2b6cb0" checked aria-label="Blue"></label><label style="background:#1d7a3a"><input type="radio" name="wl-kleur" value="#1d7a3a" aria-label="Green"></label><label style="background:#b4441f"><input type="radio" name="wl-kleur" value="#b4441f" aria-label="Orange"></label><label style="background:#5b2a86"><input type="radio" name="wl-kleur" value="#5b2a86" aria-label="Purple"></label><label style="background:#222"><input type="radio" name="wl-kleur" value="#222222" aria-label="Black"></label></div></div>
    <div class="phead"><i id="p-logo">N</i><b id="p-naam">Northside Builders</b><span>Sample project · New website</span></div>
    <div class="ptabs" role="tablist"><button type="button" role="tab" data-tab="voortgang" aria-selected="true">Progress</button><button type="button" role="tab" data-tab="bestanden" aria-selected="false">Files</button><button type="button" role="tab" data-tab="tickets" aria-selected="false">Tickets</button></div>
    <div class="ptab" id="t-voortgang"></div><div class="ptab" id="t-bestanden" hidden></div><div class="ptab" id="t-tickets" hidden></div>
  </div>
  <p class="note">This is an example with made-up data. Nothing is sent or stored.</p>
''' + DEMO_CTA.format(st="", q="A portal in your branding, for your clients?", t="A free demo with your logo and project phases within 48 hours.") + "\n"
    body = nl_css("/klantportaal-laten-maken/") + demo + '''
  <h2>What is a client portal?</h2>
  <p>A client portal is a private, secure place where your client sees the progress of their project, finds files, gives feedback and asks questions. No more loose emails, chat messages and attachments, just everything in one place. Your client signs in with a link in their email and only sees their own project.</p>
  <ul><li><strong>Fewer emails and calls.</strong> Clients see for themselves how far along it is and what they need to respond to.</li><li><strong>Approval per phase.</strong> Every approval is recorded with date and time. No discussion afterwards.</li><li><strong>All files together.</strong> Drawings, quotes, photos and the handover in fixed folders.</li><li><strong>Tickets instead of loose questions.</strong> Questions, bugs and requests with priority and status.</li><li><strong>In your branding.</strong> Your name, logo and colors, on your own domain.</li></ul>
  <h2>Who is a client portal for?</h2>
  <div class="tabel"><table><thead><tr><th>Industry</th><th>Phases in the portal</th><th>What the client does there</th></tr></thead><tbody>
  <tr><td>Contractor or remodeler</td><td>Design, permit, build, handover</td><td>Approve drawings, approve change orders, report punch-list items</td></tr>
  <tr><td>Web agency or designer</td><td>Design, build, testing, launch</td><td>Feedback per phase, deliver copy, report bugs</td></tr>
  <tr><td>Accounting firm</td><td>Documents, processing, review, filing</td><td>Upload receipts, answer questions, approve the return</td></tr>
  <tr><td>Interiors and kitchens</td><td>Design, order, installation</td><td>Approve the design, follow the delivery date, ask a service question</td></tr>
  </tbody></table></div>
  ''' + CTA("portaal") + '''
  <h2>Where is the AI in the portal?</h2>
  <p>The portal itself is overview and structure. AI helps where it saves time:</p>
  <ul><li><strong>Sorting tickets.</strong> A new ticket automatically gets a type and priority, plus a suggested reply.</li><li><strong>Summaries.</strong> Long client feedback becomes a short list of action points for your team.</li><li><strong>Status updates.</strong> At the end of the week a short update per client, ready to send.</li></ul>
  <p>As with our other tools, the AI makes drafts. You or your team decide what goes to the client. Read more about <a href="/en/automate-customer-service-with-ai/">automating customer service</a>.</p>
  <h2>Secure and yours</h2>
  <p>Your client signs in with a one-time link in their email, without a password that can leak. Each client only sees their own project. The portal runs on your own domain, for example portal.yourbusiness.com.</p>
  <h2>Example: what does a client portal save?</h2>
  <p>Say you have 12 active projects and each client emails or calls about twice a week about status, a file or an approval. At 5 minutes per contact that is 2 hours a week. When clients see progress and files themselves in the portal, often less than half of that remains. That is over 50 hours a year, and every approval is recorded with date and time.</p>
  <h2>What does a client portal cost?</h2>
  <p>A client portal with phases, files and tickets is part of the Pro plan: $249 per month. Want to connect it to your scheduling, accounting or CRM software, or work with several teams and permissions? Then it is Ultra: from $590 per month. Prices exclude tax. You see a free demo in your own branding first. See <a href="/en/ai-tool-pricing/">all plans and prices</a>, or combine it with a <a href="/en/price-calculator-for-your-website/">price calculator with online approval</a>.</p>
'''
    faq = [("What is a client portal?", "A private place where your client sees project progress, approves phases, finds files and asks questions as tickets, in your branding."),
           ("Do my clients need a password?", "No. They sign in with a one-time link in their email and only see their own project."),
           ("Can it run on my own domain?", "Yes. The portal runs on your own domain, with your name, logo and colors."),
           ("Can I connect it to my other software?", "Yes. With Ultra we connect the portal to your scheduling, accounting or CRM software where an integration exists."),
           ("What does it cost?", "Pro: $249 per month for phases, files and tickets. Ultra with integrations: from $590 per month. Prices exclude tax."),
           ("Is my data stored in this demo?", "No. The demo runs in your browser with made-up data. Nothing is sent or stored.")]
    ns["article"](p, "Client portal", "Client portal software for small business | ToolMatch",
        "A client portal where clients see progress, approve phases, find files and create tickets, in your branding and on your own domain. Try the free demo.",
        "A client portal for your business, in your own branding",
        "A client portal is one place where your client sees progress, approves phases, finds files and asks questions as tickets. In your branding, on your own domain, and with AI that sorts tickets and prepares updates. Try how it works below.",
        body, faq, "article", extra_ld=app_ld("Client portal (demo)", p), scripts='<script src="/portal-en.js?v=1" defer></script>\n', d=D, dl=DL)
    nl_pair("/klantportaal-laten-maken/", p)

# ---------------- social posts ----------------
def social():
    p = "/en/social-media-posts-with-ai/"; ns["PAIRS"][p] = "/social-media-posts-maken/"
    demo = '''  <form id="soc" class="demo soc" aria-label="Social posts demo" novalidate>
    <div class="vbs" role="group" aria-label="Pick an example"><span>Example:</span><button type="button" data-vb="bakker">Bakery</button><button type="button" data-vb="schilder">Painter</button><button type="button" data-vb="salon">Salon</button><button type="button" data-vb="garage">Garage</button></div>
    <div class="cgrid">
      <div class="f"><label for="soc-naam">Business name</label><input type="text" id="soc-naam" name="naam" maxlength="40" placeholder="E.g. Northside Bakery"></div>
      <div class="f"><label for="soc-branche">Industry</label><select id="soc-branche" name="branche"><option>Bakery</option><option>Painter</option><option>Hair / beauty salon</option><option>Garage</option><option>Contractor</option><option>Landscaper</option><option>Restaurant</option><option>Shop</option><option>Professional services</option></select></div>
      <div class="f"><label for="soc-toon">Tone</label><select id="soc-toon" name="toon"><option>Friendly</option><option>Professional</option><option>Enthusiastic</option></select></div>
      <div class="kl" role="radiogroup" aria-label="Brand color"><span>Color:</span><label style="background:#2b6cb0"><input type="radio" name="kleur" value="#2b6cb0" checked aria-label="Blue"></label><label style="background:#1d7a3a"><input type="radio" name="kleur" value="#1d7a3a" aria-label="Green"></label><label style="background:#b4441f"><input type="radio" name="kleur" value="#b4441f" aria-label="Orange"></label><label style="background:#c2185b"><input type="radio" name="kleur" value="#c2185b" aria-label="Pink"></label><label style="background:#222222"><input type="radio" name="kleur" value="#222222" aria-label="Black"></label></div>
    </div>
    <textarea name="onderwerp" id="soc-ond" maxlength="600" aria-label="What is the post about" placeholder="What is the post about? E.g. new opening hours, a promotion or a job you just finished"></textarea>
    <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="acties"><button class="btn" type="submit">Create my posts</button></div>
    <p class="hint" id="soc-hint" role="alert" hidden></p>
    <p class="note">The posts are written with AI. We store nothing.</p>
    <div id="soc-uit" hidden aria-live="polite"><div class="posts"></div>
      ''' + DEMO_CTA.format(st=' style="margin-top:14px"', q="Posts in your branding every week, ready to schedule?", t="A free demo with your logo and topics within 48 hours.") + '''</div>
  </form>
'''
    body = nl_css("/social-media-posts-maken/") + demo + '''
  <h2>Why social media takes so much time</h2>
  <p>Posting something looks quick, but every time you have to think of what to say, put it in the right tone, choose an image and write it differently for each channel. For a small business it often slips. Yet the businesses that regularly show what they do stay top of mind and are found more often on Google.</p>
  <p>With this tool you type in a few words what it is about. The AI turns it into three posts, each suited to its channel, in your own branding.</p>
  ''' + CTA("soc") + '''
  <h2>What does the tool create?</h2>
  <ul><li><strong>Facebook.</strong> A short, personal post with a clear call to action, such as calling, ordering or dropping by.</li><li><strong>Instagram.</strong> A catchy first line, an image in your colors and fitting hashtags.</li><li><strong>Google Business Profile.</strong> A business update that helps you get found on Google Maps.</li></ul>
  <p>In the custom version the tool learns from your own earlier posts, uses your logo and font, and puts your own photos in the image. You approve every post before it is scheduled.</p>
  <h2>Post ideas by industry</h2>
  <div class="tabel"><table><thead><tr><th>Industry</th><th>What you can post about</th></tr></thead><tbody>
  <tr><td>Bakery or butcher</td><td>Seasonal products, holidays, ordering for the weekend</td></tr>
  <tr><td>Painter, contractor, landscaper</td><td>Before and after of a job, open slots in the schedule, seasonal tips</td></tr>
  <tr><td>Hair or beauty salon</td><td>New treatment, new colleague, open slots this week</td></tr>
  <tr><td>Garage</td><td>Winter tires, inspection reminders, used car of the week</td></tr>
  <tr><td>Restaurant</td><td>New menu, group menu, events</td></tr>
  <tr><td>Professional services</td><td>Client deadlines, new rules, a short tip</td></tr>
  </tbody></table></div>
  <h2>From loose idea to a fixed schedule</h2>
  <ol class="stappen"><li><strong>You send topics.</strong> A few words a week is enough, or a photo with a sentence.</li><li><strong>The AI writes the posts.</strong> In your tone, for each channel, with an image in your branding.</li><li><strong>You approve.</strong> Adjust with one click or a short comment.</li><li><strong>Scheduling.</strong> Posts go out when your customers are most likely to look.</li></ol>
  <p>A tool that writes posts in your branding is part of the Start plan ($99 per month). With automatic scheduling and several channels it is Pro ($249 per month). See <a href="/en/ai-tool-pricing/">all plans and prices</a>, or try the <a href="/en/try-ai-free/">free AI tool for quotes and customer emails</a>.</p>
  <h2>Honest about AI</h2>
  <p>The AI doesn't make up promotions, prices or facts. What isn't in your topic doesn't end up in the post. Images that look real and are made with AI should be recognizable as such; we take care of that in the custom version.</p>
'''
    faq = [("Can I create social media posts with AI for free?", "Yes. With this demo you create three posts for Facebook, Instagram and your Google Business Profile for free. No account needed."),
           ("Can I copy the posts right away?", "No. The demo shows what the tool can do. In the custom version you get posts in your own branding, ready to schedule."),
           ("Does the AI write in my own style?", "In the custom version, yes: the tool learns from your earlier posts and the copy on your website, so it sounds like you."),
           ("Can the tool create images too?", "Yes. In the custom version the tool puts your own photos and logo in a fixed template in your branding."),
           ("Are posts published automatically?", "Only if you want. By default you approve every post first. Automatic scheduling is possible with an integration to your channels."),
           ("Is my text stored?", "No. Your topic only goes to the AI model to create the posts and is not stored afterwards.")]
    ns["article"](p, "Social media posts", "AI social media post generator for business | ToolMatch",
        "Create social media posts with AI for Facebook, Instagram and Google Business Profile, in your own colors. Type a topic and see three posts right away. Free.",
        "Create social media posts with AI, in your own branding",
        "Type in a few words what your post is about. The AI turns it into three posts: for Facebook, Instagram and your Google Business Profile, in the tone and colors of your business. Free, no account needed, and we store nothing.",
        body, faq, "article", extra_ld=app_ld("Social media posts with AI (demo)", p), scripts='<script src="/social-en.js?v=1" defer></script>\n', d=D, dl=DL)
    nl_pair("/social-media-posts-maken/", p)

if __name__ == "__main__":
    calculator(); portal(); social()
