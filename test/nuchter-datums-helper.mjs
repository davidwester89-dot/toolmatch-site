// Onafhankelijke verwachting voor de stijlrelease van 18 november 2026.
export const STIJL_PADEN = new Set([
  "/ai-afbeeldingen-en-ontwerp/",
  "/ai-assistenten/",
  "/ai-chatbot-website/",
  "/ai-data-analyse/",
  "/ai-mail-en-offertes/",
  "/ai-notuleren/",
  "/ai-presentatie-maken/",
  "/ai-tekst-schrijven/",
  "/ai-vertalen/",
  "/ai-website-maken/",
  "/automatiseren-zonder-code/",
  "/gids/ai-act-ondernemers/",
  "/gids/ai-beleid-opstellen/",
  "/gids/ai-gebruiken-in-je-bedrijf/",
  "/gids/ai-veilig-gebruiken/",
  "/gids/canva-voor-ondernemers/",
  "/keuzehulp/",
  "/online-afspraken-plannen/",
  "/vergelijken/chatgpt-vs-claude/",
  "/vergelijken/chatgpt-vs-copilot/",
  "/websitebezoekers-herkennen/"
]);
// 19-11: Trengo-partnerlink (twee pagina's) + Canva-gids (privacy-URL-fix, body al in b9e47c3). Hub /gids/ blijft 10-11.
// Extra: inlinks naar /boekingssysteem-salon/ tillen /online-afspraken-plannen/ (keuzehulp stond al op 19-11 via Trengo).
export const TRENGO_DATUM = '2026-11-19';
export const TRENGO_PADEN = new Set(['/ai-chatbot-website/', '/keuzehulp/', '/gids/canva-voor-ondernemers/']);
export const LATERE_REVISIE = {
  '/online-afspraken-plannen/': '2026-12-02', // 19-11 salon-inlink; 2-12 AEO + CRO Golf 2
  '/websitebezoekers-herkennen/': '2026-12-02', // 2-12 AEO + CRO Golf 2
  // 2-12 partners eerst (Dave): categoriepagina's met een partnertool en de pagina's met tekst over de volgorde.
  '/ai-assistenten/': '2026-12-02', '/ai-chatbot-website/': '2026-12-02', '/ai-mail-en-offertes/': '2026-12-02',
  '/social-media-inplannen/': '2026-12-02', '/': '2026-12-02', '/over/': '2026-12-02', '/partnerlinks/': '2026-12-02',
  // 2-12 sitecheck: partnerzin kort ('Sommige links zijn partnerlinks.').
  '/ai-presentatie-maken/': '2026-12-03', '/ai-website-maken/': '2026-12-03', '/automatiseren-zonder-code/': '2026-12-03', '/vergelijken/zapier-vs-make-vs-n8n/': '2026-12-03',
};
// 3-12 stijlregel euroteken met spatie (Dave): bodywijziging op deze pagina's.
for (const p of ['/', '/ai-afbeeldingen-en-ontwerp/', '/ai-assistenten/', '/ai-chatbot-website/', '/ai-data-analyse/', '/ai-mail-en-offertes/', '/ai-notuleren/', '/ai-tekst-schrijven/', '/ai-vertalen/', '/gids/wat-kosten-ai-abonnementen/', '/online-afspraken-plannen/', '/social-media-inplannen/', '/vergelijken/chatgpt-vs-claude/', '/vergelijken/chatgpt-vs-copilot/', '/vergelijken/chatgpt-vs-gemini/', '/websitebezoekers-herkennen/']) LATERE_REVISIE[p] = '2026-12-03';
// 3-12 partnerblog NordVPN: nieuwe gids, kaart op hub /gids/ en inlink op ai-veilig-gebruiken (bodywijziging).
LATERE_REVISIE['/gids/'] = '2026-12-03'; LATERE_REVISIE['/gids/ai-veilig-gebruiken/'] = '2026-12-03';
// 4-12 partnerblog Leadinfo prijs: kaart op hub /gids/ en inlinks op websitebezoekers-herkennen en crm-klein-bedrijf (bodywijziging).
for (const p of ['/gids/', '/websitebezoekers-herkennen/', '/crm-klein-bedrijf/']) LATERE_REVISIE[p] = '2026-12-04';
// 4-12 kruisbestuiving naar aitoolmatch.nl: eigen sectie vóór 'Verder lezen' (bodywijziging).
for (const p of ['/ai-chatbot-website/', '/ai-mail-en-offertes/', '/automatiseren-zonder-code/', '/ai-assistenten/']) LATERE_REVISIE[p] = '2026-12-04';
// 6-12 SEO/AEO-ronde: direct antwoord als lead op /social-media-inplannen/ (bodywijziging).
LATERE_REVISIE['/social-media-inplannen/'] = '2026-12-06';
// 6-12 auteursnamen (Dave): byline 'Door <naam>' i.p.v. 'Redactie ToolMatch' (bodywijziging op deze pagina's).
export const AUTEUR_TEST = new Set(['/', '/keuzehulp/', '/over/', '/partnerlinks/', '/disclaimer/', '/privacy/', '/ai-assistenten/', '/ai-mail-en-offertes/', '/ai-notuleren/', '/crm-klein-bedrijf/', '/online-afspraken-plannen/', '/ai-afbeeldingen-en-ontwerp/', '/automatiseren-zonder-code/', '/ai-chatbot-website/', '/ai-data-analyse/', '/vergelijken/chatgpt-vs-copilot/', '/vergelijken/chatgpt-vs-gemini/', '/vergelijken/chatgpt-vs-claude/', '/vergelijken/zapier-vs-make-vs-n8n/', '/vergelijken/', '/gids/ai-gebruiken-in-je-bedrijf/', '/gids/ai-veilig-gebruiken/', '/gids/ai-act-ondernemers/', '/gids/ai-beleid-opstellen/', '/gids/wat-kosten-ai-abonnementen/', '/ai-vertalen/', '/gids/prompts-voor-ondernemers/', '/gids/', '/ai-website-maken/', '/ai-presentatie-maken/', '/gids/canva-voor-ondernemers/', '/boekingssysteem-salon/', '/gids/nordvpn-voor-ondernemers/', '/gids/leadinfo-prijs/']);
for (const p of AUTEUR_TEST) LATERE_REVISIE[p] = '2026-12-06';
export const revisieDatum = (pad, vorige) => {
  const kandidaten = [vorige, STIJL_PADEN.has(pad) ? '2026-11-18' : null, TRENGO_PADEN.has(pad) ? TRENGO_DATUM : null, LATERE_REVISIE[pad]].filter(Boolean);
  return kandidaten.sort().at(-1);
};
export const revisieDatumZichtbaar = (pad, vorige) => {
  const d = revisieDatum(pad, vorige);
  const [y, m, day] = d.split('-');
  const maanden = ['januari','februari','maart','april','mei','juni','juli','augustus','september','oktober','november','december'];
  return `${Number(day)} ${maanden[Number(m) - 1]} ${y}`;
};

const STIJL_REGELS = new Map([
  [
    "    eu: null, privacy: 'Volgens de aanbieder worden je gegevens niet gebruikt om AI te trainen. Engels is de hoofdtaal; andere talen zijn in bèta.',",
    "    eu: null, privacy: 'De aanbieder geeft aan je gegevens niet te gebruiken om AI te trainen. Engels is de hoofdtaal; andere talen zijn in bèta.',"
  ],
  [
    "    eu: null, dpa: 'ja', privacy: 'Volgens Microsoft worden prompts en antwoorden niet gebruikt om de taalmodellen te trainen; het Microsoft-addendum voor gegevensbescherming (DPA) is van toepassing.',",
    "    eu: null, dpa: 'ja', privacy: 'Microsoft geeft aan prompts en antwoorden niet te gebruiken om de taalmodellen te trainen; het Microsoft-addendum voor gegevensbescherming (DPA) is van toepassing.',"
  ],
  [
    "    eu: null, privacy: 'Bij de abonnementen voor particulieren (Free, Pro, Max) kun je modeltraining op je gesprekken uitzetten (opt-out). Bij de zakelijke abonnementen traint Anthropic volgens de prijspagina standaard niet op je inhoud.',",
    "    eu: null, privacy: 'Bij de abonnementen voor particulieren (Free, Pro, Max) kun je modeltraining op je gesprekken uitzetten (opt-out). Bij de zakelijke abonnementen traint Anthropic standaard niet op je inhoud.',"
  ],
  [
    "    if (tool.eu === 'ja') { score += 2; plus.push('Gegevens staan volgens de aanbieder in de EU'); }",
    "    if (tool.eu === 'ja') { score += 2; plus.push('De aanbieder geeft opslag in de EU op'); }"
  ],
  [
    "    else if (tool.eu === 'deels') { score += 1; plus.push('Gegevens worden volgens de aanbieder vooral in de EU verwerkt'); }",
    "    else if (tool.eu === 'deels') { score += 1; plus.push('De aanbieder geeft vooral verwerking in de EU op'); }"
  ]
]);
export const normaliseerStijl = (code) => code.split('\n').map((regel) => STIJL_REGELS.get(regel) || regel).join('\n');
// SimplyBook-prijsclaim 16-11: Payments/Deposits/Tips staan bij Basic, niet vanaf Standard.
// Normaliseer alleen die ene prijsregel zodat ranking-tests match.js strikt blijven toetsen.
const SIMPLYBOOK_PRIJS_OUD = "Basic; betalingen en aanbetalingen vanaf Standard (de bedragen zie je op de prijspagina van SimplyBook.me)";
const SIMPLYBOOK_PRIJS_NIEUW = "Basic; betalingen, aanbetalingen en fooien bij het Basic-plan (de bedragen zie je op de prijspagina van SimplyBook.me)";
// Stijlregel 3-12-2026 (Dave): euroteken met spatie (€ 25). Geen feitelijke of rankingwijziging, dus hier gelijkgetrokken.
export const normaliseerSimplybookPrijs = (code) => code.replaceAll(SIMPLYBOOK_PRIJS_OUD, SIMPLYBOOK_PRIJS_NIEUW).replace(/€ (?=\d)/g, '€');
export const normaliseerStijlEnFeiten = (code) => normaliseerSimplybookPrijs(normaliseerStijl(code));
// 6-12 audit: exacte zoekterm als H2 (websitebezoekers) en AI Tool Match-blok + title (ai-tekst-schrijven), bodywijziging.
LATERE_REVISIE['/websitebezoekers-herkennen/'] = '2026-12-06';
LATERE_REVISIE['/ai-tekst-schrijven/'] = '2026-12-06';
// 12-12 AITM-prijs in de kruislink (€950 -> €895): bodywijziging op deze twee pagina's.
LATERE_REVISIE['/ai-mail-en-offertes/'] = '2026-12-12';
LATERE_REVISIE['/ai-tekst-schrijven/'] = '2026-12-12';
// 14-12 partnerblog SimplyBook.me prijzen: kaart op hub /gids/, inlinks op salon en afspraken, gratis plan 10 boekingen (bodywijziging).
for (const p of ['/gids/', '/boekingssysteem-salon/', '/online-afspraken-plannen/', '/gids/simplybook-prijzen/']) LATERE_REVISIE[p] = '2026-12-14';
// 14-12 taalronde: "€ 895" in de AITM-kruislink en "voor maximaal" (Leadinfo, NordVPN), bodywijziging.
for (const p of ['/ai-mail-en-offertes/', '/ai-tekst-schrijven/', '/gids/leadinfo-prijs/', '/gids/nordvpn-voor-ondernemers/']) LATERE_REVISIE[p] = '2026-12-14';
// 15-12 partnerblogs Make + Gemini in Google Workspace: hubkaarten op /gids/ en inlinks (bodywijziging).
for (const p of ['/gids/', '/automatiseren-zonder-code/', '/vergelijken/zapier-vs-make-vs-n8n/', '/ai-assistenten/', '/vergelijken/chatgpt-vs-gemini/', '/gids/wat-kosten-ai-abonnementen/', '/gids/make-voor-ondernemers/', '/gids/gemini-google-workspace-prijs/']) LATERE_REVISIE[p] = '2026-12-15';
// 16-12 partnerblogs Cal.com + Metricool: hubkaarten op /gids/ en inlinks (bodywijziging).
for (const p of ['/gids/', '/online-afspraken-plannen/', '/social-media-inplannen/', '/gids/canva-voor-ondernemers/', '/gids/cal-com-gratis-of-betaald/', '/gids/metricool-prijzen/']) LATERE_REVISIE[p] = '2026-12-16';
// 17-12 partnerblogs Trengo + Hostinger vs Wix: hubkaarten op /gids/ en inlinks (bodywijziging).
for (const p of ['/gids/', '/ai-chatbot-website/', '/ai-website-maken/', '/gids/trengo-prijzen/', '/gids/hostinger-vs-wix/']) LATERE_REVISIE[p] = '2026-12-17';
LATERE_REVISIE['/gids/trengo-prijzen/'] = '2026-12-18'; // taalronde 18-12
LATERE_REVISIE['/gids/gemini-google-workspace-prijs/'] = '2026-12-19'; // taalronde 19-12
LATERE_REVISIE['/gids/leadinfo-prijs/'] = '2026-12-20'; // taalronde 20-12
LATERE_REVISIE['/websitebezoekers-herkennen/'] = '2026-12-21'; // zoekvolume 21-12
// 21-12 zoekvolume: gids Wat is een CRM-systeem, hubkaart op /gids/ en inlink op /crm-klein-bedrijf/ (bodywijziging).
for (const p of ['/gids/', '/crm-klein-bedrijf/', '/gids/wat-is-een-crm-systeem/']) LATERE_REVISIE[p] = '2026-12-21';
LATERE_REVISIE['/gids/wat-is-een-crm-systeem/'] = '2026-12-22'; // taalronde 22-12
for (const p of ['/ai-mail-en-offertes/', '/ai-tekst-schrijven/']) LATERE_REVISIE[p] = '2026-12-22'; // AITM-prijs in de kruislink: vanaf € 99 per maand (Dave 22-12)
// 22-12 AEO: FAQ-antwoorden op vragen uit GSC (bodywijziging).
for (const p of ['/websitebezoekers-herkennen/', '/ai-data-analyse/']) LATERE_REVISIE[p] = '2026-12-22';
for (const p of ['/ai-mail-en-offertes/', '/websitebezoekers-herkennen/']) LATERE_REVISIE[p] = '2026-12-23'; // taalronde 23-12
for (const p of ['/ai-assistenten/', '/online-afspraken-plannen/']) LATERE_REVISIE[p] = '2026-12-24'; // taalronde 24-12
LATERE_REVISIE['/gids/ai-act-ondernemers/'] = '2026-12-25'; // taalronde 25-12
