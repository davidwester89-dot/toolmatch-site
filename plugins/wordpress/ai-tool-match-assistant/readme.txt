=== AI Tool Match Chatbot – AI Assistant for Customer Support & Leads ===
Contributors: aitoolmatch
Tags: ai chatbot, chatbot, live chat, customer support, woocommerce
Requires at least: 5.8
Tested up to: 7.2
Requires PHP: 7.4
Stable tag: 1.0.3
License: GPLv2 or later
License URI: https://www.gnu.org/licenses/gpl-2.0.html

AI chatbot that answers visitors 24/7 from your website and the fixed answers you add. No API key, no made-up prices. Turns questions into leads.

== Description ==

**AI Tool Match is an AI chatbot for WordPress that is ready in one minute.** Enter your web address, and your AI assistant reads your site and starts answering customer questions about opening hours, prices, shipping, returns, bookings and services, day and night.

No OpenAI API key. No documents to upload. No chatbot flows to build. Just install, paste your assistant code, done.

= Why site owners choose this AI chatbot =

* **Ready in 1 minute, zero setup.** The assistant learns from the public pages of your website automatically. You don't write prompts, build flows or upload PDFs.
* **Never makes things up.** Prices, delivery times, phone numbers and addresses are only mentioned when they are literally on your site. If the answer isn't there, the chatbot says so honestly instead of guessing.
* **Turns questions into leads.** When it can't answer, the visitor leaves a name and email or phone number. You get the lead in your inbox right away.
* **Gets smarter every week.** A weekly email shows the questions it couldn't answer. Add a fixed answer in your portal once and the assistant uses it from then on, next to your website content.
* **Always up to date.** Change a page and the assistant reads your site again automatically.
* **Matches your brand.** Colours and logo are taken from your website.
* **Speaks your visitors' language.** It replies in the language the visitor writes in: English, Dutch, German, French, Spanish and many more.
* **No API key or token costs.** Everything is included in one fixed monthly price.
* **Privacy first and GDPR ready.** Conversations are stored in the EU and deleted automatically after 12 months. Visitors always see they are chatting with an AI. A data processing agreement is included.
* **Fast and isolated.** About 15 KB, loads asynchronously and runs in its own shadow DOM, so it won't slow down your pages or clash with your theme.

= Perfect for =

* **WooCommerce stores:** answer questions about shipping, delivery times, returns, sizes and stock, and keep shoppers from leaving.
* **Salons, clinics and studios:** treatments, prices, opening hours and how to book.
* **Restaurants, cafés, hotels and B&Bs:** menu, allergens, opening hours and reservations.
* **Service businesses:** contractors, cleaning, real estate, agencies. Turn website visitors into quote requests.
* **Web agencies:** add an AI assistant to your clients' WordPress sites in minutes.

= How it works =

1. Install and activate the plugin.
2. Go to **Settings > AI Assistant** and click **Create my assistant**. Try it on your own site for free, no account needed.
3. Choose a plan, paste your 10-character assistant code and click Save. The AI chatbot now appears on every page.

Works with every theme and page builder, including Elementor, Divi, Beaver Builder, Gutenberg/block themes and WooCommerce.

= Pricing =

Try it free on your own website first. Plans include all features, hosting and AI usage:

* **Basic:** $49 / €49 per month, 500 conversations
* **Plus:** $89 / €89 per month, 1,500 conversations, fixed answers and a monthly report
* **Premium:** $129 / €129 per month, 4,000 conversations, no branding and priority support

Pay yearly and you pay for 10 months, and the first month is free. Excl. VAT/sales tax. See [aitoolmatch.nl/en/assistant](https://aitoolmatch.nl/en/assistant/?utm_source=wordpress.org&utm_medium=readme).

= In het Nederlands =

**Nederlandse AI-chatbot voor je WordPress-site.** De assistent leest je eigen website en beantwoordt vragen van bezoekers dag en nacht, in het Nederlands of in de taal van de bezoeker. Hij verzint geen prijzen of tijden, stuurt leads direct naar je mail en bewaart gesprekken in de EU (AVG, verwerkersovereenkomst inbegrepen). Vanaf €49 per maand, eerst gratis uitproberen op [aitoolmatch.nl/assistent](https://aitoolmatch.nl/assistent/?utm_source=wordpress.org&utm_medium=readme). De instellingenpagina van de plugin is in het Nederlands.

== External services ==

This plugin connects to the AI Tool Match assistant service to show the chat window. This is required for the plugin to work.

* On every front-end page, the visitor's browser loads the widget script from `https://aitoolmatch.nl/assistent/w.js`.
* The widget loads your assistant's settings and sends the questions a visitor types, plus a random conversation id, to `https://assistent.aitoolmatch.nl`. If a visitor chooses to leave contact details, those are sent too so they can be emailed to you.
* Nothing is loaded until you enter an assistant code. No data is sent from your WordPress admin.

The service is provided by AI Tool Match: [Terms](https://aitoolmatch.nl/algemene-voorwaarden/) · [Privacy policy](https://aitoolmatch.nl/privacy.html)

== Installation ==

1. In WordPress go to **Plugins > Add New Plugin**, search for "AI Tool Match" and click **Install Now**, then **Activate**. Or upload the zip under Plugins > Add New Plugin > Upload Plugin.
2. Go to **Settings > AI Assistant**.
3. Click **Create my assistant** if you don't have one yet, or paste your assistant code and click **Save**.

== Frequently Asked Questions ==

= Do I need an OpenAI or ChatGPT API key? =

No. The AI, hosting and usage are included in your plan. There are no token costs and nothing to configure.

= Is there a free trial? =

Yes. You can try the assistant on your own website for free, without an account. With a yearly plan the first month is also free and you can cancel during that month at no cost.

= Where does the chatbot get its answers? =

From two sources only: the public pages of your own website and the fixed answers you add in your portal. It doesn't use general internet knowledge to answer questions about your business.

= Will it make up prices, opening hours or policies? =

No. Amounts, times, phone numbers and addresses that are not literally on your site are left out. If it doesn't know, it asks the visitor to leave their details so you can follow up.

= Does it work with WooCommerce? =

Yes. It answers shopper questions about shipping, delivery times, returns, sizes and product details using the information on your store.

= Which languages does it speak? =

It answers in the language the visitor writes in, such as English, Dutch, German, French and Spanish. The plugin settings page is available in English and Dutch.

= Will it slow down my site? =

No. The script is about 15 KB, loads asynchronously after your page and doesn't depend on jQuery.

= Can I see the conversations and leads? =

Yes. Leads are emailed to you straight away, and in your portal you can read conversations and add fixed answers.

= Is it GDPR compliant? =

Conversations are stored in the EU and deleted automatically after 12 months. Visitors always see they are talking to an AI assistant, and a data processing agreement is included with every plan.

= Can I hide the chatbot on mobile or open it automatically? =

Yes, both are options on the settings page.

== Screenshots ==

1. The AI assistant answering customer questions on a website.
2. When the answer isn't on the site, it says so and collects the visitor's contact details.
3. Leads arrive in your inbox right away.
4. The settings page in WordPress.

== Changelog ==

= 1.0.3 =
* New plugin name: AI Tool Match Chatbot.
* Clearer description of where answers come from (website content plus your fixed answers).

= 1.0.2 =
* Plugin Check fixes (script version, plugin name, translations via WordPress.org).

= 1.0.1 =
* Dutch translation of the settings page.
* Improved readme.

= 1.0.0 =
* First release.

== Upgrade Notice ==

= 1.0.3 =
New name and clearer description. No code changes.

= 1.0.2 =
Small code quality fixes.

= 1.0.1 =
Adds a Dutch translation of the settings page.
