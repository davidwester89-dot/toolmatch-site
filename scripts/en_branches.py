#!/usr/bin/env python3
"""Engelse branche-/nichepagina's (Dave 17-12-2026: EN loopt parallel aan NL).
Draai vanuit repo-root: python3 scripts/en_branches.py
Hergebruikt head/header/article/try_box/STEPS_EN uit scripts/en_pages.py en
zet op de NL-tegenhanger hreflang-links + de taalknop naar de EN-pagina."""
import re, json

src = open("scripts/en_pages.py", encoding="utf8").read()
src = re.sub(r"(?m)^home\(\);.*$", "", src)
ns = {"__name__": "en_branches"}
exec(src, ns)
BASE = ns["BASE"]
exec(open("scripts/yt_embed.py", encoding="utf8").read())
D, DL = "2026-12-17", "17 December 2026"

PHONE_COST = "The phone assistant costs $99.95 per month or $999.50 per year, with 300 call minutes per month."
PACKS = "You can also combine a website and AI: a website is $49 per month, an AI assistant adds $30 and a phone assistant another $70."

# slug_nl, slug_en, crumb (also footer/link name), data
P = []
def page(**k): P.append(k)

page(nl="/ai-voor-bakkers/", en="/en/ai-for-bakeries/", name="Bakeries", sing="bakery",
     title="AI for bakeries: phone, orders and questions without the hassle",
     desc="AI for bakeries: a phone assistant that takes orders, a website assistant for allergen questions and social posts of your fresh bakes. From $99.95 per month.",
     answer="A baker has dough on their hands at six and a full shop at eight. AI takes over the work around it: a phone assistant that answers and takes orders, an assistant on your website that answers questions about allergens and opening hours, and social posts of today's fresh bakes. You keep baking.",
     helps=[("Answering the phone", "The phone assistant takes orders for bread, cakes and catering with name, pick-up day and number."),
            ("Questions on your website", "Opening hours, allergens, gluten-free options and holiday hours, in the evening too."),
            ("Social posts", "From a photo of your display case to an Instagram or Facebook post in your own tone."),
            ("Orders in one place", "Orders from email and phone as an overview per pick-up day.")],
     video=("bakery-en.mp4", "poster-bakery-en.jpg"), vtext="Your hands are full and the phone rings. The phone assistant answers with the name of your bakery and takes the order.",
     topic="opening hours, allergens and cake orders",
     save="Say 40 calls come in each week while you are busy baking. Half of them go unanswered, and some of those callers order somewhere else. If a few of those orders a week still come in, the phone assistant has paid for itself.",
     faq=[("Does the phone assistant really answer the phone?", "Yes. You turn on call forwarding when you don't answer or the line is busy. The assistant answers with the name of your bakery, says it is a digital assistant and takes the order or question with name and number."),
          ("Can it take cake orders?", "It notes the request: type of cake, number of people, text, pick-up day and phone number. You confirm the order yourself, so it never promises something you can't deliver."),
          ("Does the assistant know which allergens are in a product?", "Only if you give it that information. We add your own allergen list. If something isn't in it, it says so honestly and notes the question for you."),
          ("Do I keep my own phone number?", "Yes. Your number stays the same. Only calls you don't answer go to the assistant."),
          ("What does it cost for a bakery?", PHONE_COST + " The AI assistant on your website starts at $49 per month. A custom tool for orders or social posts starts at $99 per month."),
          ("Does it work early in the morning and on weekends?", "Yes. The assistant answers day and night. After every call you get a short summary by email and you call back when it suits you.")])

page(nl="/ai-voor-horeca/", en="/en/ai-for-restaurants/", name="Restaurants", sing="restaurant",
     title="AI for restaurants and cafés: bookings, reviews and group quotes",
     desc="AI for restaurants: a phone assistant that takes bookings and answers questions, plus review replies and event quotes in your tone. From $99.95/month.",
     answer="An AI tool for restaurants and cafés answers questions about bookings, opening hours and groups, writes replies to reviews and drafts quotes for parties and business dinners, all in the tone of your place. You or your manager stay in charge and approve what goes out.",
     helps=[("Answering the phone", "The phone assistant takes booking requests with date, time, number of guests and phone number, also during the dinner rush."),
            ("Questions on your website", "Opening hours, menu, dietary needs, terrace and group options, day and night."),
            ("Review replies", "A friendly draft reply to every Google review, in your tone, that you approve with one click."),
            ("Group and event quotes", "From a request to a quote with menu, price per person and terms.")],
     video=("restaurant-en.mp4", "poster-restaurant-en.jpg"), vtext="The kitchen is busy and the phone rings. The phone assistant answers with the name of your restaurant and takes the booking request.",
     topic="opening hours, the menu and group bookings",
     save="Say you miss 30 calls a week during service. If a handful of those were tables for four, that is quickly several hundred dollars a week in missed revenue. The phone assistant catches those calls and you call back when service is over.",
     faq=[("Does it make bookings in my reservation system?", "It takes the booking request with all details and sends it to you. You confirm it. With Pro we can connect it to your reservation system."),
          ("Can it answer questions about dietary needs?", "Yes, using the information you give it, such as your menu and allergen list. If something isn't in it, it says so and notes the question."),
          ("Does it reply to reviews by itself?", "No. It writes a draft reply in your tone. You read it and post it."),
          ("Do I keep my own phone number?", "Yes. Only calls you don't answer go to the assistant."),
          ("What does it cost for a restaurant?", PHONE_COST + " The AI assistant on your website starts at $49 per month. A custom tool for group quotes starts at $99 per month."),
          ("Can it speak with foreign guests?", "Yes. The website assistant replies in the language the guest writes in. The phone assistant can be set up in the language of your guests.")])

page(nl="/ai-voor-kappers-en-salons/", en="/en/ai-for-hair-salons/", name="Hair and beauty salons", sing="salon",
     title="AI for hair and beauty salons: phone, messages and social posts",
     desc="AI for hair and beauty salons: a phone assistant for appointment requests, draft replies to messages and social posts in your style. From $99.95 per month.",
     answer="An AI tool for a hair or beauty salon drafts replies to messages about prices and opening hours, creates social posts in your style and writes reminders for clients who haven't been in for a while. You check it and press send. That keeps the book full while you are at the chair.",
     helps=[("Answering the phone", "The phone assistant takes appointment requests with name, treatment, preferred time and number, while you are cutting."),
            ("Answering messages", "Draft replies to questions by email or on your site about prices, treatments and opening hours."),
            ("Social posts", "From a photo and two words to an Instagram or Facebook post in the right tone."),
            ("Bringing clients back", "A personal message for clients who haven't been in for three months.")],
     video=("hairsalon-en.mp4", "poster-hairsalon-en.jpg"), vtext="You are with a client and the phone rings. The phone assistant answers with the name of your salon and takes the appointment request.",
     topic="prices, treatments and appointments",
     save="Say you miss 25 calls a week while you are with a client. If a few of those were new bookings, you lose hundreds of dollars a month. The phone assistant takes them for you, and you call back between clients.",
     faq=[("Can it book directly in my booking system?", "It takes the request and sends it to you, or refers the caller to your online booking link. With Pro we can connect it to your booking system."),
          ("Does it know my prices?", "Only the prices you give it. It never makes up a price."),
          ("Do I keep my own phone number?", "Yes. Only calls you don't answer go to the assistant."),
          ("Does it say that it is AI?", "Yes. It introduces itself as a digital assistant. That is fair to your clients and required in many countries."),
          ("What does it cost for a salon?", PHONE_COST + " The AI assistant on your website starts at $49 per month. A custom tool for social posts or reminders starts at $99 per month."),
          ("Does it work in the evening and on weekends?", "Yes. It answers day and night, and after every call you get a short summary by email.")])

page(nl="/ai-voor-autobedrijven/", en="/en/ai-for-auto-repair-shops/", stitle="AI for auto repair shops: phone, quotes and listings", name="Auto repair shops and dealers", sing="garage",
     title="AI for auto repair shops and car dealers: phone, quotes and listings",
     desc="AI for garages and car dealers: a phone assistant for service requests, listing copy for used cars and repair orders in plain language. From $99.95 per month.",
     answer="An AI tool for a garage or car dealer writes used-car listings from the specs of a car, explains repair orders to the customer in plain language and answers questions about servicing, inspections and test drives. The tool works with your own data and you approve everything before it goes online or to the customer.",
     helps=[("Answering the phone", "The phone assistant takes service and repair requests with name, car, issue and number, while you are under a car."),
            ("Listing copy", "From a list of specs to a clear, honest listing for your website and car marketplaces."),
            ("Repair orders in plain language", "A short explanation for the customer of what was done and why."),
            ("Questions on your website", "Servicing, inspections, test drives and opening hours, in the evening too.")],
     video=("garage-en.mp4", "poster-garage-en.jpg"), vtext="You are under a car and the phone rings. The phone assistant answers with the name of your garage and takes the request.",
     topic="servicing, test drives and opening hours",
     save="Say 35 calls a week come in while you are in the workshop. Every missed call can be a service job or a test drive. If the assistant catches just two extra jobs a month, it has paid for itself.",
     faq=[("Can it give a price for a repair?", "Only fixed prices you give it, such as a standard service. For everything else it takes the request and you call back with a price."),
          ("Can it schedule appointments?", "It takes the request with preferred day and time. You confirm the appointment. With Pro we can connect it to your scheduling system."),
          ("Do I keep my own phone number?", "Yes. Only calls you don't answer go to the assistant."),
          ("Does it write listings for every car?", "Yes, from the specs you enter. You check the facts before it goes online."),
          ("What does it cost for a garage?", PHONE_COST + " The AI assistant on your website starts at $49 per month. A custom tool for listings starts at $99 per month."),
          ("Does it say that it is AI?", "Yes. It introduces itself as a digital assistant and never makes things up.")])

page(nl="/ai-voor-makelaars/", en="/en/ai-for-real-estate-agents/", name="Real estate agents", sing="agency",
     title="AI for real estate agents: listings, viewings and the phone",
     desc="AI for real estate agents: a phone assistant for viewing requests, property descriptions from your notes and draft replies to buyers. From $99.95 per month.",
     answer="An AI tool for real estate agents turns your notes from a property visit into a complete listing for property portals, your own site and social media, in the tone of your agency. It drafts replies to buyer questions, takes viewing requests and turns your voice notes into a neat report for the seller. You check the facts and send.",
     helps=[("Answering the phone", "The phone assistant takes viewing requests with name, property, preferred time and number, while you are showing a home."),
            ("Property descriptions", "From notes and a few photos to a listing for portals, your site and social media."),
            ("Buyer questions", "Draft replies about price, availability and viewings, based on the listing."),
            ("Seller reports", "Your voice notes after a viewing as a short, clear report for the seller.")],
     video=("real-estate-en.mp4", "poster-real-estate-en.jpg"), vtext="You are at a viewing and the phone rings. The phone assistant answers with the name of your agency and takes the request.",
     topic="listings, viewings and availability",
     save="Say you write 6 listings a month and each one takes 90 minutes. With the tool you check a draft in 20 minutes. That saves 7 hours a month, and every missed call during a viewing is caught as well.",
     faq=[("Does it make up facts about a property?", "No. It only uses your notes and the details you enter. You check every listing before it goes online."),
          ("Can it schedule viewings?", "It takes the request with preferred times. You confirm. With Pro we can connect it to your calendar."),
          ("Do I keep my own phone number?", "Yes. Only calls you don't answer go to the assistant."),
          ("Can it write in other languages?", "Yes. Listings and replies can be written in English, Spanish, German, French and other languages for foreign buyers."),
          ("What does it cost for an agency?", PHONE_COST + " A custom tool for listings starts at $99 per month. The AI assistant on your website starts at $49 per month."),
          ("Does it say that it is AI?", "Yes. It introduces itself as a digital assistant.")])

page(nl="/ai-voor-advocaten/", en="/en/ai-for-law-firms/", name="Law firms", sing="firm",
     title="AI for law firms: phone, intake and client questions",
     desc="AI for law firms: a phone assistant that answers while you are in court, a website assistant for questions about your practice and intake. From $99.95/month.",
     answer="A lawyer is in court at ten and has a client meeting at two. Meanwhile the phone rings. AI takes over the work around it: a phone assistant that answers and writes down each question, an assistant on your website that answers questions about how you work and when you can be reached, and help with intake. You stay with your case.",
     helps=[("Answering the phone", "The phone assistant notes who is calling, the subject and a callback number, even when you are in court."),
            ("Questions on your website", "How you work, practice areas, availability and how a first meeting goes, in the evening too."),
            ("Intake in one place", "A new request from email or phone as a short overview, ready for your first assessment."),
            ("Letters and summaries", "A first draft of a standard letter or a summary of a long document, which you review.")],
     video=("lawyer-en.mp4", "poster-lawyer-en.jpg"), vtext="You are in court and the phone rings. The phone assistant answers with the name of your firm and notes the question.",
     topic="your practice areas, availability and first meetings",
     save="Say 30 calls a week come in while you are in court or with a client. Every missed call can be a new matter. If the assistant catches one extra client a month, it pays for itself many times over.",
     faq=[("Does the assistant give legal advice?", "No. It never gives legal advice. It notes the question and a callback number, and explains how a first meeting with you works."),
          ("What about confidentiality?", "Calls are not recorded. You receive a short summary by email and transcripts are deleted after 30 days."),
          ("Do I keep my own phone number?", "Yes. Only calls you don't answer go to the assistant."),
          ("Can it help with intake?", "Yes. A custom tool turns requests from email and phone into a short intake overview that you review."),
          ("What does it cost for a law firm?", PHONE_COST + " The AI assistant on your website starts at $49 per month. A custom intake tool starts at $99 per month."),
          ("Does it say that it is AI?", "Yes. It introduces itself as a digital assistant and never makes things up.")])

page(nl="/ai-voor-fysiotherapeuten/", en="/en/ai-for-physiotherapists/", name="Physiotherapists", sing="practice",
     title="AI for physiotherapists: phone, appointments and questions",
     desc="AI for physiotherapists: a phone assistant for appointment requests during treatments and a website assistant for insurance questions. From $99.95/month.",
     answer="A physiotherapist spends the whole day with patients and can't answer the phone during a treatment. AI takes over the work around it: a phone assistant that answers and notes appointment requests, an assistant on your website that answers questions about treatments and insurance, and help with new registrations. You stay with your patient.",
     helps=[("Answering the phone", "The phone assistant notes who is calling, the complaint in a few words and a callback number, while you are treating."),
            ("Questions on your website", "Treatments, insurance cover, referrals and opening hours, in the evening too."),
            ("Registrations in one place", "New patients from email and phone as a short overview, ready for your schedule."),
            ("Exercise sheets and explanations", "A first draft of an exercise sheet or an explanation in plain language, which you review.")],
     video=("physio-en.mp4", "poster-physio-en.jpg"), vtext="You are with a patient and the phone rings. The phone assistant answers with the name of your practice and notes the appointment request.",
     topic="treatments, insurance and opening hours",
     save="Say 40 calls a week come in while you are treating. Half go to voicemail, and some of those patients book elsewhere. If the assistant keeps a few new patients a month, it has paid for itself.",
     faq=[("Does the assistant give medical advice?", "No. It never gives medical advice. In an emergency it refers the caller to their doctor or the emergency number."),
          ("What about privacy?", "Calls are not recorded. You receive a short summary by email and transcripts are deleted after 30 days."),
          ("Do I keep my own phone number?", "Yes. Only calls you don't answer go to the assistant."),
          ("Can it book in my scheduling system?", "It takes the request with preferred times and you confirm. With Pro we can connect it to your system."),
          ("What does it cost for a practice?", PHONE_COST + " The AI assistant on your website starts at $49 per month."),
          ("Does it say that it is AI?", "Yes. It introduces itself as a digital assistant and never makes things up.")])

page(nl="/ai-voor-hoveniers/", en="/en/ai-for-landscapers/", stitle="AI for landscapers: phone, job requests and quotes", name="Landscapers", sing="landscaping business",
     title="AI for landscapers and garden designers: phone, job requests and quotes",
     desc="AI for landscapers: a phone assistant that takes job requests while you work in a garden, and a website assistant for questions. From $99.95 per month.",
     answer="A landscaper spends the whole day in a garden, gloves on and a wheelbarrow full of soil. Meanwhile the phone rings. AI takes over the work around it: a phone assistant that answers and notes job requests, an assistant on your website that answers questions about design, maintenance and scheduling, and help with quotes. You keep working.",
     helps=[("Answering the phone", "The phone assistant notes who is calling, what the job is, the address and a callback number, while your hands are in the soil."),
            ("Questions on your website", "Garden design, maintenance, planting, paving and when you have room in your schedule, in the evening too."),
            ("Quotes from your notes", "From a few lines after a garden visit to a neat quote with your prices per square meter and per meter."),
            ("Job requests in one place", "New jobs from email and phone as a short overview, ready for your schedule.")],
     video=("landscaper-en.mp4", "poster-landscaper-en.jpg"), vtext="You are working in a garden with your hands full and the phone rings. The phone assistant answers with the name of your business and notes the job request.",
     topic="garden design, maintenance and scheduling",
     save="Say 25 calls a week come in while you are working in a garden. Some of them are new jobs, like a garden design or a new fence. If the assistant brings in one extra job a month, it has paid for itself.",
     faq=[("Does the phone assistant really answer the phone?", "Yes. You turn on call forwarding when you don't answer or the line is busy. The assistant answers with the name of your business, says it is a digital assistant and notes the request with name, address and number."),
          ("Does it give prices?", "Only fixed prices you give it, such as a call-out fee or hourly maintenance rate. For everything else it notes the request and you call back with a price."),
          ("Can it schedule a garden visit?", "It notes the preferred day and address. You confirm the appointment, so your schedule stays right."),
          ("Do I keep my own phone number?", "Yes. Only calls you don't answer go to the assistant."),
          ("What does it cost for a landscaper?", PHONE_COST + " The AI assistant on your website starts at $49 per month. A quote tool with your prices starts at $99 per month."),
          ("Does it work in the evening and on weekends?", "Yes. It answers day and night, and after every call you get a short summary by email.")])

page(nl="/ai-voor-notarissen/", en="/en/ai-for-notaries/", stitle="AI for notaries: phone, appointments and questions", name="Notaries", sing="notary office",
     title="AI for notaries: phone, appointments and client questions without the hassle",
     desc="AI for notary offices: a phone assistant that answers while you are at a signing, plus a website assistant for process questions. From $99.95 per month.",
     answer="A notary sits down for a property signing at ten and has a will consultation at twelve. Meanwhile the phone rings. AI takes over the work around it: a phone assistant that answers and writes down each question, an assistant on your website that answers questions about process, documents and fees, and help with intake. You stay with your client.",
     helps=[("Answering the phone", "The phone assistant notes who is calling, the subject (property, will, incorporation) and a callback number, even while you are at a signing."),
            ("Questions on your website", "How it works, which documents are needed, indicative fees and how to reach you, in the evening too."),
            ("Intake in one place", "A new request from email or phone as a short overview, ready for your staff."),
            ("Letters and checklists", "A first draft of a standard letter or a list of required documents, which you review.")],
     video=("", ""), vtext="You are at a signing and the phone rings. The phone assistant answers with the name of your office and notes the question with name and number.",
     topic="process, documents and fees",
     save="Say 40 calls a week come in while you or your associate are at a signing. Some of them are new files, like a property purchase or a will. If the assistant brings in one extra file a month, it has paid for itself.",
     faq=[("Does the phone assistant really answer the phone?", "Yes. You turn on call forwarding when you don't answer or the line is busy. The assistant answers with the name of your office, says it is a digital assistant and notes the question with name and number."),
          ("Does the assistant give legal advice?", "No. It only notes who is calling, what it is about and how to call back. Questions on substance are kept for you or your staff."),
          ("What about confidentiality?", "Calls are not recorded. You get a short summary by email after each call and the transcript is deleted after 30 days. The assistant only asks for what is needed to call back."),
          ("Do I keep my own phone number?", "Yes. Only calls you don't answer go to the assistant."),
          ("What does it cost for a notary office?", PHONE_COST + " The AI assistant on your website starts at $49 per month. A custom intake tool starts at $99 per month."),
          ("Does it work in the evening and on weekends?", "Yes. It answers day and night, and after every call you get a short summary by email.")])

page(nl="/ai-voor-installateurs/", en="/en/ai-for-hvac-and-plumbing/", name="HVAC and plumbing", sing="business",
     title="AI for HVAC companies and plumbers: quotes from site notes",
     desc="AI for HVAC and plumbing contractors: turn site visit notes into a professional quote with your own price list and hourly rate in minutes. From $99 per month.",
     answer="An AI tool for HVAC and plumbing contractors turns your notes from a site visit into a professional quote, with your own price list, hourly rate and a clear explanation of rebates and tax. You check and send. A quote goes from an hour of typing to a few minutes, without switching software.",
     helps=[("Quotes from site notes", "Type or dictate what you saw. The tool turns it into line items with parts, labor and total."),
            ("Clear explanations", "A short, honest explanation for the customer of the system, rebates and next steps."),
            ("Customer emails", "Draft replies to questions about scheduling, maintenance and follow-ups."),
            ("Maintenance reminders", "A friendly reminder to customers whose system is due for service.")],
     video=None, topic="services, scheduling and maintenance",
     save="Say you write 8 quotes a week and each one takes 45 minutes. With the tool you check a draft in about 10 minutes. That saves almost 5 hours a week, and because you reply faster, you win more jobs.",
     faq=[("Will the AI make up prices?", "No. It only uses your own price list and hourly rate. If a price is missing, it writes [fill in price]."),
          ("Do I need new software?", "No. The tool writes the quote as a PDF in your house style or prepares it in the software you already use."),
          ("Can I dictate a quote on my phone?", "Yes. Speak a few lines after the site visit and the tool turns it into a quote."),
          ("Can I edit the quote?", "Yes. The tool makes a draft. You change what you want and send it yourself."),
          ("What does it cost?", "Start: $99 per month. Integration with your accounting or CRM: Pro, $249 per month. Prices exclude tax."),
          ("How soon will it be live?", "A Start tool is live within 5 working days after you approve the demo.")])

page(nl="/ai-voor-aannemers/", en="/en/ai-for-contractors/", name="Contractors", sing="business",
     title="AI for contractors: quotes, change orders and handover reports",
     desc="AI for contractors and builders: turn notes, photos and voice memos into quotes, change orders and handover reports with your own prices. From $99 per month.",
     answer="An AI tool for contractors turns your notes, photos and voice memos into a quote, change order or handover report. It calculates with your own prices and hourly rates, and you check everything before it goes to the customer. That way the paperwork doesn't pile up until the weekend.",
     helps=[("Quotes from a voice memo", "Describe what you saw at the customer's. The tool turns it into line items with materials, hours and total."),
            ("Change orders on the spot", "A photo and two sentences become a neat change order the customer signs digitally."),
            ("Handover reports", "From photos and short notes to a report with open items per room."),
            ("Customer updates", "A short message to the customer about scheduling or delays, in your tone.")],
     video=None, topic="your services, scheduling and quotes",
     save="Say you write 5 quotes and 3 change orders a week, at 45 minutes each. With the tool each one takes about 10 minutes to check. That saves over 4 hours a week, time you can spend on site.",
     faq=[("Will the AI make up prices?", "No. It only calculates with your own prices and hourly rates. Missing prices are marked so you can fill them in."),
          ("Can customers sign a change order digitally?", "Yes. The change order gets a link where the customer approves it with a signature."),
          ("Do I need new software?", "No. The tool works next to what you already use, or connects to it with Pro."),
          ("Can I use it on site?", "Yes. It works on your phone: dictate, take a photo and the draft is ready."),
          ("What does it cost?", "Start: $99 per month. With integrations: Pro, $249 per month. Prices exclude tax."),
          ("How soon will it be live?", "A Start tool is live within 5 working days after you approve the demo.")])

page(nl="/ai-voor-administratiekantoren/", en="/en/ai-for-accounting-firms/", stitle="AI for accounting firms: inbox, receipts and reminders", name="Accounting firms", sing="firm",
     title="AI for accounting and bookkeeping firms: inbox, receipts and reminders",
     desc="AI for accounting firms: read receipts and invoices, sort the inbox per client, draft replies and send reminders for missing documents. From $99 per month.",
     answer="An AI tool for an accounting or bookkeeping firm reads receipts and invoices, sorts the inbox per client and subject, and prepares draft replies to recurring questions. It sends personal reminders for missing documents and summarizes annual figures in plain language. A team member checks everything before it is sent or booked.",
     helps=[("Receipts and invoices", "Reads date, amount, tax and supplier and prepares the entry for your software."),
            ("Inbox per client", "Sorts incoming email per client and subject, with a draft reply to standard questions."),
            ("Reminders for missing documents", "A personal, friendly reminder per client of what is still missing."),
            ("Figures in plain language", "A short explanation of the annual or quarterly figures your client actually understands.")],
     video=None, topic="your services, deadlines and fees",
     save="Say your team spends 10 hours a week chasing documents and answering the same questions. If the tool prepares half of that, you win back 5 hours a week, more than 200 hours a year.",
     faq=[("Does the tool book entries by itself?", "No. It prepares the entry and a person checks and books it."),
          ("Which software does it work with?", "It prepares data for common accounting software. With Pro we connect it directly where an integration exists."),
          ("What about client privacy?", "The AI account is in your name, data is used only for your work and we don't use it to train models."),
          ("Can it answer client questions?", "It writes draft replies to recurring questions. A team member approves them."),
          ("What does it cost?", "Start: $99 per month. With integrations: Pro, $249 per month. Prices exclude tax."),
          ("Is there a phone assistant too?", "Yes. " + PHONE_COST)])

page(nl="/ai-voor-schoonmaakbedrijven/", en="/en/ai-for-cleaning-companies/", stitle="AI for cleaning companies: quotes and work instructions", name="Cleaning companies", sing="business",
     title="AI for cleaning companies: quotes per square foot and work instructions",
     desc="AI for cleaning companies: quotes based on area, frequency and type of space, clear work instructions per site and replies to customers. From $99 per month.",
     answer="An AI tool for cleaning companies writes quotes based on square footage, frequency and type of space, writes clear work instructions per site and answers recurring customer questions. It calculates with your rates, and you check every quote before it is sent.",
     helps=[("Quotes in minutes", "From area, frequency and type of space to a quote with your rates and terms."),
            ("Work instructions", "A clear instruction per site for your team, in their own language if needed."),
            ("Customer questions", "Draft replies about scheduling, extra jobs and invoices."),
            ("Answering the phone", "The phone assistant takes requests for new quotes with name, address and number.")],
     video=None, topic="your services, rates and scheduling",
     save="Say you write 6 quotes a week at 40 minutes each. With the tool you check a draft in 10 minutes. That saves 3 hours a week, and customers get their quote the same day.",
     faq=[("Will the AI make up prices?", "No. It only uses your own rates. Missing prices are marked."),
          ("Can work instructions be in other languages?", "Yes. Instructions can be written in the languages your team speaks."),
          ("Do I need new software?", "No. The quote comes as a PDF in your house style or in the software you already use."),
          ("Can I edit the quote?", "Yes. You always check, change and send it yourself."),
          ("What does it cost?", "Start: $99 per month. With integrations: Pro, $249 per month. " + PHONE_COST),
          ("How soon will it be live?", "A Start tool is live within 5 working days after you approve the demo.")])

page(nl="/ai-voor-transportbedrijven/", en="/en/ai-for-transport-companies/", stitle="AI for transport companies: quotes, orders and updates", name="Transport and logistics", sing="business",
     title="AI for transport and logistics companies: quotes, orders and updates",
     desc="AI for transport companies: trip quotes with your rates, orders from email and PDF into your schedule and delivery updates for customers. From $99 per month.",
     answer="An AI tool for a transport company turns a request into a trip quote with your rates, takes orders from email and PDF into your schedule and prepares a proposal for the route planning. It drafts replies to questions like 'where is my delivery?' and sends customers an update when there is a delay. The planner stays in charge.",
     helps=[("Trip quotes", "From a request to a quote with distance, rates and surcharges."),
            ("Orders from email and PDF", "Reads the order and puts it in your schedule, ready to check."),
            ("Delivery updates", "A short update to the customer when a delivery is late."),
            ("Customer questions", "Draft replies to 'where is my delivery?' and other recurring questions.")],
     video=None, topic="your services, rates and delivery times",
     save="Say your planners type in 60 orders a week at 5 minutes each. If the tool prepares them, that saves 5 hours a week, with fewer typing errors.",
     faq=[("Does it plan the routes by itself?", "It prepares a proposal. The planner decides."),
          ("Which systems does it work with?", "With Pro we connect it to your TMS or planning software where an integration exists."),
          ("Will it make up rates?", "No. It only uses your own rates and surcharges."),
          ("Can it write in other languages?", "Yes. Updates and replies can be written in the customer's language."),
          ("What does it cost?", "Start: $99 per month. With integrations: Pro, $249 per month. Prices exclude tax."),
          ("Is there a phone assistant too?", "Yes. " + PHONE_COST)])

page(nl="/ai-voor-webshops/", en="/en/ai-for-online-stores/", name="Online stores", sing="store",
     title="AI for online stores: product descriptions and customer service",
     desc="AI for online stores: product descriptions in your style, answers to customer questions and return emails. Works with Shopify and WooCommerce. From $49/month.",
     answer="An AI tool for your online store writes product descriptions in your style, answers common customer questions and drafts emails for returns and shipping. It works with your own product data from Shopify, WooCommerce or other platforms, so you get more products online and spend less time in your inbox.",
     helps=[("Product descriptions", "From a line of specs to a selling description with title, text and meta description for Google."),
            ("Customer service", "Draft replies to questions about delivery time, sizes and returns, based on your terms."),
            ("Chatbot on your site", "Answers questions day and night and passes difficult ones on to you."),
            ("Translation", "Your copy in German, French, Spanish or other languages, so you can sell across borders.")],
     video=None, topic="delivery, returns and sizes",
     save="Say you add 50 products a month at 15 minutes each, and answer 60 customer emails a week. With the tool both take a fraction of the time. That quickly saves 5 to 10 hours a week.",
     faq=[("Does it work with Shopify and WooCommerce?", "Yes. The assistant works on any site. A custom tool can read product data from Shopify, WooCommerce and other platforms."),
          ("Will it make up product details?", "No. It only uses your own product data. You check before publishing."),
          ("Can it answer order status questions?", "With Pro we connect it to your store so it can look up order status."),
          ("Can it write in other languages?", "Yes. Descriptions and replies can be written in most major languages."),
          ("What does it cost?", "The AI assistant on your website starts at $49 per month. A custom tool for product descriptions starts at $99 per month."),
          ("Is there a phone assistant too?", "Yes. " + PHONE_COST)])

page(nl="/ai-automatisering-mkb/", en="/en/ai-automation-for-small-business/", stitle="AI automation for small business: examples and costs", name="AI automation for small businesses", sing="business",
     title="AI automation for small business: examples, tools and costs",
     desc="AI automation for small business: 5 examples, which AI tools a small business really needs, what it costs and where to start with a free demo.",
     answer="AI automation for a small business means letting AI prepare the repetitive work: answering the phone, drafting quotes, replying to emails and answering customer questions on your website. A person stays in charge and approves what goes out. Most businesses start with one task and win back several hours a week.",
     helps=[("Answering the phone", "A phone assistant that answers missed calls and takes requests with name and number."),
            ("Quotes", "From notes to a professional quote with your own prices."),
            ("Emails and messages", "Draft replies to recurring questions, in your tone."),
            ("Questions on your website", "An assistant that answers with the information on your own site, day and night.")],
     video=None, topic="your products, prices and opening hours",
     save="Say you spend 8 hours a week on quotes, emails and the same questions. If AI prepares half of that, you win back 4 hours a week, more than 200 hours a year.",
     faq=[("Where should I start?", "With the task that costs you the most time and repeats most often. Often that is the phone, quotes or customer questions."),
          ("Do I need technical knowledge?", "No. We set everything up. You check and approve."),
          ("Will the AI make mistakes?", "It prepares drafts that a person checks. We test with your own examples before going live."),
          ("Which tasks should not be automated?", "Anything that assesses people or gives medical, legal or financial advice. That belongs with a person."),
          ("What does it cost?", "The AI assistant from $49 per month, the phone assistant $99.95 per month, a custom tool from $99 per month. Prices exclude tax."),
          ("Do you work with businesses outside the Netherlands?", "Yes. Everything happens online, in English, with prices in US dollars.")])


def li_helps(h):
    return "<ul>" + "".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in h) + "</ul>"

def video_html(p):
    if not p["video"]: return ""
    mp4, poster = p["video"]
    vid = (f'<video controls playsinline preload="none" poster="/media/telefoonassistent/{poster}" width="1280" height="720" aria-label="Video: the phone assistant for a {p["sing"]}" style="display:block;width:100%;max-width:760px;height:auto;margin:18px auto 8px;border-radius:16px;background:#000"><source src="/media/telefoonassistent/{mp4}" type="video/mp4"></video>\n') if mp4 else ""
    return (f'<!--telefoon-video-->\n  <section class="telvid" aria-label="Phone assistant for {p["name"].lower()}"><h2>Phone assistant for your {p["sing"]}</h2>'
            f'<p>{p["vtext"]} The <a href="/en/phone-assistant/">phone assistant</a> starts at $99.95 per month.</p>\n'
            + yt_embed(vid) +
            f'<div class="pcta"><a class="btn" href="/en/phone-assistant/#aanvragen">Hear your own phone assistant</a></div></section>\n')

def others(cur):
    return ('  <h2>Other industries</h2><p>' +
            " · ".join(f'<a href="{p["en"]}">{p["name"]}</a>' for p in P if p["en"] != cur and not p["en"].endswith("small-business/")) + "</p>\n")

def seo_title(p):
    # <title> max 65 tekens; H1 blijft p["title"]
    t = p.get("stitle") or p["title"]
    return t + " | ToolMatch" if len(t) + 16 <= 65 else t

def build(p):
    body = (f"  <h2>Where does AI help {'an' if p['sing'][0] in 'aeiou' else 'a'} {p['sing']}?</h2>{li_helps(p['helps'])}\n"
            + video_html(p)
            + f"  <h2>Do I need to be technical?</h2><p>No. We set everything up with you. For the phone assistant you only turn on call forwarding on your phone; your number, email and website stay as they are.</p>\n"
            + f"  <h2>What does it cost?</h2><p>{PACKS} {PHONE_COST} The AI assistant for your website starts at $49 per month. A custom tool is in the Start plan: $99 per month. Prices exclude tax, nothing upfront.</p>\n"
            + ns["try_box"]("en-" + p["en"].strip("/").split("/")[-1], p["topic"])
            + f"  <h2>How much does it save?</h2><p>{p['save']}</p>\n"
            + ns["STEPS_EN"] + "\n" + others(p["en"]))
    ld = {"@type": "Service", "serviceType": "AI tools for " + p["name"].lower(), "provider": {"@type": "Organization", "name": "ToolMatch", "url": BASE + "/en/"},
          "areaServed": "Worldwide", "offers": [{"@type": "Offer", "name": "Phone assistant", "price": "99.95", "priceCurrency": "USD"}, {"@type": "Offer", "name": "AI assistant", "price": "49", "priceCurrency": "USD"}, {"@type": "Offer", "name": "Start", "price": "99", "priceCurrency": "USD"}]}
    top = '<div class="pcta"><a class="btn" href="/en/#request">Request a free demo</a><a class="btn ghost" href="/en/phone-assistant/">Hear the phone assistant</a></div>'
    ns["article"](p["en"], p["name"], seo_title(p), p["desc"], p["title"], p["answer"], body, p["faq"], "article",
                  extra_ld=ld, top_cta=top, d=D, dl=DL)

def nl_pair(p):
    fn = p["nl"].strip("/") + "/index.html"
    s = open(fn, encoding="utf8").read()
    links = (f'<link rel="alternate" hreflang="nl" href="{BASE}{p["nl"]}">\n<link rel="alternate" hreflang="en" href="{BASE}{p["en"]}">\n'
             f'<link rel="alternate" hreflang="x-default" href="{BASE}{p["nl"]}">\n')
    if 'hreflang="en" href="' + BASE not in s:
        s = re.sub(r'(<link rel="canonical"[^>]*>\n)', lambda m: m.group(1) + links, s, count=1)
        assert links in s, fn
    s = s.replace('<a class="lang" href="/en/"', f'<a class="lang" href="{p["en"]}"')
    open(fn, "w", encoding="utf8").write(s)

if __name__ == "__main__":
    for p in P:
        ns["PAIRS"][p["en"]] = p["nl"]
    for p in P:
        build(p); nl_pair(p)
