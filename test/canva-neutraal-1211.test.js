import { revisieDatum, normaliseerStijl, normaliseerStijlEnFeiten } from './nuchter-datums-helper.mjs'; // Exacte latere stijlrevisie; geen ranking- of datumgate uitgezet.
// CTA-neutralisatie: Canva, Power Automate, Copilot en Power BI (12-11)
// plus twaalf vendors zonder betaalde route (16-11). Knoppen worden gewone bronlinks.
// Ranking, teksten en prijzen blijven gelijk. Lopende/aanvraagbare merken (o.a. Zapier, n8n,
// HubSpot, Make) bleven knoppen tot 17-11; sinds 17-11 heeft alleen een goedgekeurde partnerlink nog een knop
// (zie onbetaald-neutraal-1711.test.js). Cal.com, Metricool, SimplyBook.me en Gemini krijgen in 17-11 een partnerlink.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { join } from 'node:path';
import { match, VRAGEN } from '../js/lib/match.js';
import { TOOLS } from '../js/lib/tools.js';
import { PARTNERLINKS, PARTNERLINKS_PAGINA, uitgaand, NEUTRAAL_NAAM, bronTekst } from '../js/lib/partnerlinks.js';

const ROOT = new URL('..', import.meta.url).pathname;
const skip = /^(\.git|node_modules|scripts|test|_site)$/;
const walk = (d) => readdirSync(d).flatMap((f) => {
  const p = join(d, f);
  if (skip.test(f)) return [];
  return statSync(p).isDirectory() ? walk(p) : [p];
});
const rel = (f) => f.slice(ROOT.length).replace(/^\//, '');
const CTA_ATTR = /class="[^"]*\bbtn\b|role="button"|data-cta=|data-vendor=|rel="[^"]*\bsponsored\b|[?&](utm_|ref=|pc=)/i;

function anchors(src, re) {
  return [...src.matchAll(re)].map((m) => m[0]);
}

const CANVA_A = /<a\b[^>]*href="(https:\/\/(?:www\.)?canva\.com[^"]*)"[^>]*>/gi;
const PA_A = /<a\b[^>]*href="(https:\/\/www\.microsoft\.com\/nl-nl\/power-platform\/products\/power-automate[^"]*)"[^>]*>/gi;
const COPILOT_A = /<a\b[^>]*href="(https:\/\/www\.microsoft\.com\/nl-nl\/microsoft-365\/copilot\/business[^"]*)"[^>]*>/gi;
const POWERBI_A = /<a\b[^>]*href="(https:\/\/www\.microsoft\.com\/nl-nl\/power-platform\/products\/power-bi[^"]*)"[^>]*>/gi;
const PARENT_NEUTRAAL = 'fdf037cb6b514f4d7170afc2cb89659d86716d62';

// Alleen de gedeelde layout komt bovenop de historische byte-pin: mobiele nav (18-11),
// de cookiemuur en het footerblok "Ook van ons". Prijzen, links, metadata en datums blijven byte-exact.
const NET = `    <div class="net">
      <p class="fh">Ook van ons</p>
      <ul>
        <li><a href="https://boekhoudmatch.nl/" rel="noopener">Boekhoud<b>Match</b>.nl</a> <span>· Boekhoudprogramma kiezen</span></li>
        <li><a href="https://shopmatch.nl/" rel="noopener">Shop<b>Match</b>.nl</a> <span>· Webshopplatform kiezen</span></li>
        <li><a href="https://warmtepompenmatch.nl/" rel="noopener">Warmtepompen<b>Match</b>.nl</a> <span>· Warmtepomp kiezen</span></li>
        <li><a href="https://thuisaccumatch.nl/" rel="noopener">Thuisaccu<b>Match</b>.nl</a> <span>· Thuisaccu kiezen</span></li>
        <li><a href="https://kassamatch.nl/" rel="noopener">Kassa<b>Match</b>.nl</a> <span>· Kassasysteem kiezen</span></li>
        <li><a href="https://verduurzaammatch.nl/" rel="noopener">Verduurzaam<b>Match</b>.nl</a> <span>· Huis verduurzamen</span></li>
        <li><a href="https://simracingmatch.com/" rel="noopener">Simracing<b>Match</b>.com</a> <span>· Simrace-setup kiezen</span></li>
      </ul>
    </div>
`;
const metMobielMenu = (html) => html
  .replace('<link rel="stylesheet" href="/style.css">\n', '<link rel="stylesheet" href="/style.css">\n<script src="/js/nav.js" defer></script>\n')
  .replace('    <nav class="main" aria-label="Hoofdmenu">', '    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="main-menu" hidden>Menu</button>\n    <nav class="main" id="main-menu" aria-label="Hoofdmenu">')
  .replace('          <li><a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a></li>\n        </ul>\n      </nav>\n    </div>\n    <p class="fine">', '          <li><a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a></li>\n        </ul>\n      </nav>\n    </div>\n' + NET + '    <p class="fine">');
const gedeeldeMuur = (huidig) => {
  const csp = huidig.match(/<meta http-equiv="Content-Security-Policy"[^>]*>/)[0];
  const stub = huidig.match(/<script>\(function\(\)\{[\s\S]*?\}\)\(\);<\/script>/)[0];
  const foot = huidig.indexOf('</footer>\n');
  const mod = huidig.indexOf('<script type="module"', foot);
  return { csp, stub, wall: huidig.slice(foot + '</footer>\n'.length, mod) };
};
const metGedeeldeLayout = (html, huidig) => {
  const g = gedeeldeMuur(huidig);
  return metMobielMenu(html)
    .replace(/<meta http-equiv="Content-Security-Policy"[^>]*>/, g.csp)
    .replace('<script src="/js/nav.js" defer></script>\n', `<script src="/js/nav.js" defer></script>\n${g.stub}\n`)
    .replace('</footer>\n', `</footer>\n${g.wall}`)
    .replace(/<div class="net">[\s\S]*?<\/ul>\n    <\/div>/, () => (huidig.match(/<div class="net">[\s\S]*?<\/ul>\n    <\/div>/) || [''])[0]); // audit 6-12: netwerkfooter alleen verwant + Matchcheck
};

const ZAPIER_GO = '<p class="go"><a class="btn ghost" href="https://zapier.com/" rel="noopener" target="_blank" data-vendor="zapier" data-cta="outbound" aria-label="Naar de site van Zapier (opent in een nieuw tabblad)">Naar de site van Zapier</a></p>';
const N8N_GO = '<p class="go"><a class="btn ghost" href="https://n8n.io/" rel="noopener" target="_blank" data-vendor="n8n" data-cta="outbound" aria-label="Naar de site van n8n (opent in een nieuw tabblad)">Naar de site van n8n</a></p>';

test('Canva, Power Automate, Copilot, Power BI en de 12 vendors van 16-11 staan niet in PARTNERLINKS en krijgen geen partner-uitgang', () => {
  const ids = ['canva', 'powerautomate', 'copilot', 'powerbi', 'chatgpt', 'claude', 'lechat', 'deepl', 'lookerstudio', 'googlecloudtranslate', 'calendly', 'acuity', 'albacross', 'intercom', 'wordpress', 'notuly'];
  for (const id of ids) {
    assert.equal(PARTNERLINKS[id], undefined, id);
    assert.equal(PARTNERLINKS_PAGINA[id], undefined, id);
  }
  const canva = TOOLS.find((t) => t.id === 'canva');
  const pa = TOOLS.find((t) => t.id === 'powerautomate');
  const copilot = TOOLS.find((t) => t.id === 'copilot');
  const powerbi = TOOLS.find((t) => t.id === 'powerbi');
  assert.equal(canva.url, 'https://www.canva.com/');
  assert.equal(canva.prijs, 'Pro: € 12 per maand; € 110 per jaar voor één persoon');
  assert.equal(pa.naam, 'Power Automate');
  assert.equal(pa.url, 'https://www.microsoft.com/nl-nl/power-platform/products/power-automate');
  assert.equal(pa.prijs, 'Premium: € 13,00 per gebruiker per maand bij jaarbetaling (excl. btw)');
  assert.equal(copilot.naam, 'Copilot Business');
  assert.equal(copilot.url, 'https://www.microsoft.com/nl-nl/microsoft-365/copilot/business');
  assert.equal(powerbi.naam, 'Power BI');
  assert.equal(powerbi.url, 'https://www.microsoft.com/nl-nl/power-platform/products/power-bi');
  const chatgpt = TOOLS.find((t) => t.id === 'chatgpt');
  const claude = TOOLS.find((t) => t.id === 'claude');
  const lechat = TOOLS.find((t) => t.id === 'lechat');
  const deepl = TOOLS.find((t) => t.id === 'deepl');
  const looker = TOOLS.find((t) => t.id === 'lookerstudio');
  const gct = TOOLS.find((t) => t.id === 'googlecloudtranslate');
  const calendly = TOOLS.find((t) => t.id === 'calendly');
  const acuity = TOOLS.find((t) => t.id === 'acuity');
  const intercom = TOOLS.find((t) => t.id === 'intercom');
  const notuly = TOOLS.find((t) => t.id === 'notuly');
  assert.equal(chatgpt.url, 'https://chatgpt.com/');
  assert.equal(claude.url, 'https://claude.com/');
  assert.equal(lechat.url, 'https://mistral.ai/');
  assert.equal(deepl.url, 'https://www.deepl.com/');
  assert.equal(looker.url, 'https://lookerstudio.google.com/');
  assert.equal(gct.url, 'https://cloud.google.com/translate');
  assert.equal(calendly.url, 'https://calendly.com/');
  assert.equal(acuity.url, 'https://acuityscheduling.com/');
  assert.equal(intercom.url, 'https://www.intercom.com/');
  assert.equal(notuly.url, 'https://notuly.nl/');
  for (const t of [canva, pa, copilot, powerbi, chatgpt, claude, lechat, deepl, looker, gct, calendly, acuity, intercom, notuly]) {
    const o = uitgaand(t);
    assert.equal(o.partner, false, t.id);
    assert.equal(o.href, t.url, t.id);
    assert.equal(o.rel, 'noopener', t.id);
  }
});

test('ranking ongewijzigd: beeld, automatiseren, schrijven en data', () => {
  const toolsNow = readFileSync(join(ROOT, 'js/lib/tools.js'), 'utf8');
  const matchNow = readFileSync(join(ROOT, 'js/lib/match.js'), 'utf8');
  const toolsParent = execFileSync('git', ['show', `${PARENT_NEUTRAAL}:js/lib/tools.js`], { cwd: ROOT, encoding: 'utf8' });
  const matchParent = execFileSync('git', ['show', `${PARENT_NEUTRAAL}:js/lib/match.js`], { cwd: ROOT, encoding: 'utf8' });
  assert.equal(normaliseerStijlEnFeiten(toolsNow), normaliseerStijlEnFeiten(toolsParent), 'tools.js wijkt af van parent (op de SimplyBook-prijsclaim na)');
  assert.equal(normaliseerStijl(matchNow), normaliseerStijl(matchParent), 'match.js wijkt af van parent');
  assert.deepEqual(match({ doel: 'beeld' }).map((r) => r.tool.id), ['canva', 'pitch', 'chatgpt', 'lechat']);
  assert.deepEqual(match({ doel: 'automatiseren' }).map((r) => r.tool.id), ['zapier', 'make', 'n8n', 'powerautomate']);
  assert.deepEqual(match({ doel: 'schrijven' }).map((r) => r.tool.id), ['chatgpt', 'claude', 'deepl', 'lechat', 'copilot', 'gemini']);
  assert.deepEqual(match({ doel: 'data' }).map((r) => r.tool.id), ['lookerstudio', 'powerbi', 'chatgpt', 'copilot']);
  const alle = [];
  const ks = Object.keys(VRAGEN);
  (function rec(i, a) {
    if (i === ks.length) return alle.push({ ...a });
    for (const v of VRAGEN[ks[i]]) rec(i + 1, { ...a, [ks[i]]: v });
  })(0, {});
  const volgorde = () => alle.map((a) => match(a).map((r) => r.tool.id).join());
  const basis = volgorde();
  const savedC = PARTNERLINKS.canva;
  const savedP = PARTNERLINKS.powerautomate;
  PARTNERLINKS.canva = 'https://www.canva.com/?ref=should-not-count';
  PARTNERLINKS.powerautomate = 'https://www.microsoft.com/nl-nl/power-platform/products/power-automate?ref=should-not-count';
  try { assert.deepEqual(volgorde(), basis); }
  finally {
    if (savedC === undefined) delete PARTNERLINKS.canva; else PARTNERLINKS.canva = savedC;
    if (savedP === undefined) delete PARTNERLINKS.powerautomate; else PARTNERLINKS.powerautomate = savedP;
  }
});

test('sitewide: geen Canva-CTA of sponsored Canva-link, wel neutrale bronlinks', () => {
  const files = walk(ROOT).filter((f) => /\.(html|js)$/.test(f));
  const gevonden = [];
  const fout = [];
  for (const f of files) {
    const src = readFileSync(f, 'utf8');
    const tags = anchors(src, CANVA_A);
    if (!tags.length) continue;
    gevonden.push(rel(f));
    for (const tag of tags) {
      if (CTA_ATTR.test(tag) || /Naar de site van Canva/i.test(tag)) fout.push(`${rel(f)}: ${tag}`);
    }
  }
  assert.equal(fout.join('\n'), '', fout.join('\n'));
  for (const verplicht of [
    'ai-afbeeldingen-en-ontwerp/index.html',
    'ai-presentatie-maken/index.html',
    'keuzehulp/index.html',
    'gids/canva-voor-ondernemers/index.html',
  ]) assert.ok(gevonden.includes(verplicht), 'bronlink ontbreekt in ' + verplicht);

  const ontwerp = readFileSync(join(ROOT, 'ai-afbeeldingen-en-ontwerp/index.html'), 'utf8');
  const presentatie = readFileSync(join(ROOT, 'ai-presentatie-maken/index.html'), 'utf8');
  const khJs = readFileSync(join(ROOT, 'js/keuzehulp.js'), 'utf8');
  const canvaKart = ontwerp.slice(ontwerp.indexOf('<article class="res tool" id="canva">'), ontwerp.indexOf('</article>', ontwerp.indexOf('id="canva"')));
  assert.match(canvaKart, /<p class="go"><a href="https:\/\/www\.canva\.com\/" rel="noopener">Canva<\/a><\/p>/);
  assert.doesNotMatch(canvaKart, /Naar de site van Canva|data-vendor="canva"|data-cta=|class="btn/);
  assert.match(presentatie, /<a href="https:\/\/www\.canva\.com\/" rel="noopener">Canva<\/a>/);
  assert.match(presentatie, /<a href="https:\/\/www\.microsoft\.com\/nl-nl\/microsoft-365\/copilot\/business" rel="noopener">Copilot Business<\/a>/);
  assert.doesNotMatch(presentatie, /data-vendor="copilot"/);
  assert.match(presentatie, /class="btn ghost"[^>]*data-vendor="gemini"/);
  assert.doesNotMatch(presentatie.match(/<a href="https:\/\/www\.canva\.com\/"[^>]*>/)[0], /btn|data-vendor|data-cta|sponsored/);
  // 17-11: de runtime kiest op o.partner; zonder partnerlink altijd een neutrale bronlink. De 16 merken van 12-11/16-11 tonen alleen de naam.
  assert.match(khJs, /\$\{!o\.partner \? `<p class="go"><a href="\$\{esc\(t\.url\)\}" rel="noopener">\$\{esc\(bronTekst\(t\)\)\}<\/a><\/p>`/);
  for (const id of ['canva', 'powerautomate', 'copilot', 'powerbi', 'chatgpt', 'claude', 'lechat', 'deepl', 'lookerstudio', 'googlecloudtranslate', 'calendly', 'acuity', 'albacross', 'intercom', 'wordpress', 'notuly']) {
    assert.ok(NEUTRAAL_NAAM.includes(id), 'keuzehulp-runtime mist ' + id);
    const t = TOOLS.find((x) => x.id === id);
    if (t) assert.equal(bronTekst(t), t.naam, id);
  }
  assert.match(khJs, /Naar de site van \$\{esc\(t\.vendor \|\| t\.naam\)\}/);
});

test('Power Automate: keuzehulp-uitslag en categoriepagina zijn neutrale bronlinks, geen CTA/sponsored', () => {
  const files = walk(ROOT).filter((f) => /\.(html|js)$/.test(f));
  const fout = [];
  const gevonden = [];
  for (const f of files) {
    const src = readFileSync(f, 'utf8');
    const tags = anchors(src, PA_A);
    if (!tags.length) continue;
    gevonden.push(rel(f));
    for (const tag of tags) {
      if (CTA_ATTR.test(tag) || /Naar de site van Microsoft/i.test(tag)) fout.push(`${rel(f)}: ${tag}`);
    }
  }
  assert.equal(fout.join('\n'), '', fout.join('\n'));
  assert.ok(gevonden.includes('automatiseren-zonder-code/index.html'));
  assert.ok(gevonden.includes('keuzehulp/index.html'));

  const auto = readFileSync(join(ROOT, 'automatiseren-zonder-code/index.html'), 'utf8');
  const paKart = auto.slice(auto.indexOf('<article class="res tool" id="powerautomate">'), auto.indexOf('</article>', auto.indexOf('id="powerautomate"')));
  assert.match(paKart, /<p class="go"><a href="https:\/\/www\.microsoft\.com\/nl-nl\/power-platform\/products\/power-automate" rel="noopener">Power Automate<\/a><\/p>/);
  assert.doesNotMatch(paKart, /Naar de site van Microsoft|data-vendor="powerautomate"|data-cta=|class="btn/);
  // Bronlink naar de prijspagina blijft een gewone bron (geen knop).
  assert.match(paKart, /href="https:\/\/www\.microsoft\.com\/nl-nl\/power-platform\/products\/power-automate\/pricing" rel="noopener"/);
});


test('Copilot en Power BI: keuzehulp en kaarten zijn neutrale bronlinks, geen CTA/sponsored', () => {
  const files = walk(ROOT).filter((f) => /\.(html|js)$/.test(f));
  const fout = [];
  const gevondenC = [];
  const gevondenB = [];
  for (const f of files) {
    const src = readFileSync(f, 'utf8');
    const cTags = anchors(src, COPILOT_A);
    if (cTags.length) {
      gevondenC.push(rel(f));
      for (const tag of cTags) {
        if (CTA_ATTR.test(tag) || /Naar de site van Microsoft/i.test(tag)) fout.push(`${rel(f)}: ${tag}`);
      }
    }
    const bTags = anchors(src, POWERBI_A);
    if (bTags.length) {
      gevondenB.push(rel(f));
      for (const tag of bTags) {
        if (CTA_ATTR.test(tag) || /Naar de site van Microsoft/i.test(tag)) fout.push(`${rel(f)}: ${tag}`);
      }
    }
  }
  assert.equal(fout.join('\n'), '', fout.join('\n'));
  for (const verplicht of [
    'ai-assistenten/index.html',
    'ai-data-analyse/index.html',
    'ai-mail-en-offertes/index.html',
    'ai-presentatie-maken/index.html',
    'keuzehulp/index.html',
  ]) assert.ok(gevondenC.includes(verplicht), 'Copilot-bronlink ontbreekt in ' + verplicht);
  assert.ok(gevondenB.includes('ai-data-analyse/index.html'), 'Power BI-bronlink ontbreekt op data-analyse');
  assert.ok(gevondenB.includes('keuzehulp/index.html'), 'Power BI-bronlink ontbreekt in keuzehulp-tabel');

  const kaart = (html, id) => html.slice(html.indexOf(`<article class="res tool" id="${id}">`), html.indexOf('</article>', html.indexOf(`id="${id}"`)));
  const assistenten = readFileSync(join(ROOT, 'ai-assistenten/index.html'), 'utf8');
  const mail = readFileSync(join(ROOT, 'ai-mail-en-offertes/index.html'), 'utf8');
  const data = readFileSync(join(ROOT, 'ai-data-analyse/index.html'), 'utf8');
  const presentatie = readFileSync(join(ROOT, 'ai-presentatie-maken/index.html'), 'utf8');
  const copilotGo = /<p class="go"><a href="https:\/\/www\.microsoft\.com\/nl-nl\/microsoft-365\/copilot\/business" rel="noopener">Copilot Business<\/a><\/p>/;
  assert.match(kaart(assistenten, 'copilot'), copilotGo);
  assert.match(kaart(mail, 'copilot'), copilotGo);
  assert.match(kaart(data, 'copilot'), copilotGo);
  assert.doesNotMatch(kaart(assistenten, 'copilot'), /Naar de site van Microsoft|data-vendor="copilot"|data-cta=|class="btn/);
  assert.match(kaart(data, 'powerbi'), /<p class="go"><a href="https:\/\/www\.microsoft\.com\/nl-nl\/power-platform\/products\/power-bi" rel="noopener">Power BI<\/a><\/p>/);
  assert.doesNotMatch(kaart(data, 'powerbi'), /Naar de site van Microsoft|data-vendor="powerbi"|data-cta=|class="btn/);
  assert.match(kaart(data, 'powerbi'), /href="https:\/\/www\.microsoft\.com\/nl-nl\/power-platform\/products\/power-bi\/pricing" rel="noopener"/);
  assert.match(presentatie, /<a href="https:\/\/www\.microsoft\.com\/nl-nl\/microsoft-365\/copilot\/business" rel="noopener">Copilot Business<\/a>/);
  assert.match(presentatie, /class="btn ghost"[^>]*data-vendor="gemini"/);
});

test('Zapier- en n8n-knoppen waren byte-gelijk tot 17-11; sinds 17-11 neutrale bronlink (geen goedgekeurde partnerlink); Make-partnerlink blijft', () => {
  const auto = readFileSync(join(ROOT, 'automatiseren-zonder-code/index.html'), 'utf8');
  const vs = readFileSync(join(ROOT, 'vergelijken/zapier-vs-make-vs-n8n/index.html'), 'utf8');
  const khJs = readFileSync(join(ROOT, 'js/keuzehulp.js'), 'utf8');
  const parentVs = execFileSync('git', ['show', `${PARENT_NEUTRAAL}:vergelijken/zapier-vs-make-vs-n8n/index.html`], { cwd: ROOT, encoding: 'utf8' });
  const parentAuto = execFileSync('git', ['show', `${PARENT_NEUTRAAL}:automatiseren-zonder-code/index.html`], { cwd: ROOT, encoding: 'utf8' });
  const zapierParent = (parentAuto.match(/<p class="go"><a class="btn ghost" href="https:\/\/zapier\.com\/"[^<]+<\/a><\/p>/) || [])[0];
  const n8nParent = (parentAuto.match(/<p class="go"><a class="btn ghost" href="https:\/\/n8n\.io\/"[^<]+<\/a><\/p>/) || [])[0];
  assert.equal(zapierParent, ZAPIER_GO);
  assert.equal(n8nParent, N8N_GO);
  assert.ok(!auto.includes(ZAPIER_GO) && !auto.includes(N8N_GO), 'Zapier/n8n-knop terug op /automatiseren-zonder-code/');
  assert.ok(auto.includes('<p class="go"><a href="https://zapier.com/" rel="noopener">Bron: Zapier</a></p>'));
  assert.ok(auto.includes('<p class="go"><a href="https://n8n.io/" rel="noopener">Bron: n8n</a></p>'));
  assert.equal((auto.match(/data-vendor="(zapier|n8n)"/g) || []).length, 0);
  // Hele vergelijkingspagina blijft byte-gelijk, afgezien van nav, cookiemuur en het footerblok.
  // 2-12 sitecheck: partnerzin kort en datum 2-12; verder byte-gelijk.
  const nootKort = (h0) => { const h = h0.replace(/€(?=\d)/g, '€ '); /* stijlregel € 25, 3-12 */ return h.replaceAll('Sommige links zijn partnerlinks; dat verandert de volgorde nooit.', 'Sommige links zijn partnerlinks.').replaceAll('"dateModified": "2026-11-10"', '"dateModified": "2026-12-03"').replaceAll('bijgewerkt op 10 november 2026', 'bijgewerkt op 3 december 2026'); };
  // Auteursnamen 6-12: byline, schema-auteur en datum terug naar de vorige stand; verder byte-gelijk.
  // Favicon-tags 13-12: .ico en apple-touch-icon erbij; verder byte-gelijk.
  // 15-12: inlink naar de Make-gids en datum 15-12 terug naar de vorige stand.
  const vsOud = vs.replace(' Hoe je met Make begint, staat in <a href="/gids/make-voor-ondernemers/">Make voor ondernemers</a>.', '').replaceAll('2026-12-15', '2026-12-06').replaceAll('15 december 2026', '6 december 2026').replace('<link rel="icon" href="/favicon.ico" sizes="32x32">\n', '').replace('<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n', '').replace(/Door (?:Martijn Kuipers|Iris van den Berg|Stefan Koster) · /g, 'Redactie ToolMatch · ').replace(/"author": \{\n(\s*)"@type": "Person",\n\s*"name": "[^"]+"\n(\s*)\}/, (m, a, b) => `"author": {\n${a}"@type": "Organization",\n${a}"name": "Redactie ToolMatch",\n${a}"@id": "https://toolmatch.nl/#organization"\n${b}}`).replaceAll('2026-12-06', '2026-12-03').replaceAll('6 december 2026', '3 december 2026');
  assert.equal(vsOud, metGedeeldeLayout(nootKort(parentVs).replace(' Door Redactie ToolMatch.</p>', '</p>'), vsOud));
  assert.match(vs, /pc=toolmatch/);
  assert.match(vs, /"dateModified": "2026-12-15"/); // inlink Make-gids 15-12
  // Keuzehulp: geen uitzondering per merk; Zapier en n8n vallen onder !o.partner (bronlink).
  assert.doesNotMatch(khJs, /t\.id === 'zapier'|t\.id === 'n8n'|includes\('zapier'|includes\('n8n'/);
  assert.equal(uitgaand(TOOLS.find((t) => t.id === 'zapier')).partner, false);
  assert.equal(uitgaand(TOOLS.find((t) => t.id === 'n8n')).partner, false);
  assert.equal(PARTNERLINKS.zapier, undefined);
  assert.equal(PARTNERLINKS.n8n, undefined);
  assert.equal(PARTNERLINKS.make, 'https://www.make.com/en/register?pc=toolmatch');
});

test('L7: automatiseren 17-11 (Zapier/n8n-bronlink); gids, /gids/ en vs-Make blijven 10-11', () => {
  const sm = readFileSync(join(ROOT, 'sitemap.xml'), 'utf8');
  assert.ok(sm.includes(`<loc>https://toolmatch.nl/automatiseren-zonder-code/</loc><lastmod>2026-12-15</lastmod>`)); // 15-12 inlink Make-gids; 4-12 aitoolmatch-sectie // auteursnamen 6-12
  for (const p of ['/gids/canva-voor-ondernemers/', '/gids/', '/vergelijken/zapier-vs-make-vs-n8n/', '/vergelijken/']) {
    assert.ok(sm.includes(`<loc>https://toolmatch.nl${p}</loc><lastmod>${revisieDatum(p, '2026-11-10')}</lastmod>`), p);
  }
  const auto = readFileSync(join(ROOT, 'automatiseren-zonder-code/index.html'), 'utf8');
  assert.match(auto, /"dateModified": "2026-12-15"/); // 15-12 inlink Make-gids
  assert.match(auto, /bijgewerkt op 15 december 2026/);
  const gids = readFileSync(join(ROOT, 'gids/canva-voor-ondernemers/index.html'), 'utf8');
  const d = revisieDatum('/gids/canva-voor-ondernemers/', '2026-11-18');
  assert.match(gids, new RegExp(`"datePublished": "2026-11-10",\\s*"dateModified": "${d}"`));
});

test('L7: pagina\'s van de 12 vendors (16-11) staan sinds de onbetaald-neutraal-hash op 17-11 (eigen bodywijziging of zelfde push); hubs niet gelift', () => {
  const sm = readFileSync(join(ROOT, 'sitemap.xml'), 'utf8');
  const pages = ['/ai-afbeeldingen-en-ontwerp/', '/ai-data-analyse/', '/ai-vertalen/', '/ai-tekst-schrijven/', '/ai-chatbot-website/', '/ai-notuleren/', '/ai-website-maken/', '/websitebezoekers-herkennen/'];
  for (const p of pages) {
    assert.ok(sm.includes(`<loc>https://toolmatch.nl${p}</loc><lastmod>${revisieDatum(p, '2026-11-16')}</lastmod>`), p);
  }
  const a = readFileSync(join(ROOT, 'ai-afbeeldingen-en-ontwerp/index.html'), 'utf8');
  assert.match(a, /"dateModified": "2026-12-06"/); // auteursnamen 6-12
  assert.match(a, /bijgewerkt op 6 december 2026/); // auteursnamen 6-12
  for (const f of ['ai-data-analyse/index.html', 'ai-vertalen/index.html', 'ai-notuleren/index.html']) { // ai-tekst-schrijven: audit 6-12, zie verder-lezen.test.js
    const h = readFileSync(join(ROOT, f), 'utf8');
    const aeo = f.startsWith('ai-data-analyse'); // AEO 22-12: extra FAQ
    assert.match(h, aeo ? /"dateModified": "2026-12-22"/ : /"dateModified": "2026-12-06"/, f); // auteursnamen 6-12
    assert.match(h, aeo ? /bijgewerkt op 22 december 2026/ : /bijgewerkt op 6 december 2026/, f); // auteursnamen 6-12
  }
  const chatbot = readFileSync(join(ROOT, 'ai-chatbot-website/index.html'), 'utf8');
  assert.match(chatbot, /"dateModified": "2026-12-17"/); // inlink Trengo-gids 17-12; auteursnamen 6-12 // partners eerst 2-12; 4-12 aitoolmatch-sectie
  assert.match(chatbot, /bijgewerkt op 17 december 2026/); // inlink Trengo-gids 17-12; auteursnamen 6-12
  const site = readFileSync(join(ROOT, 'ai-website-maken/index.html'), 'utf8');
  assert.match(site, /"datePublished": "2026-10-27",\s*"dateModified": "2026-12-17"/); // inlink Hostinger vs Wix 17-12; auteursnamen 6-12
  assert.match(site, /bijgewerkt op 17 december 2026/); // inlink Hostinger vs Wix 17-12; auteursnamen 6-12
  const leads = readFileSync(join(ROOT, 'websitebezoekers-herkennen/index.html'), 'utf8');
  assert.match(leads, /"dateModified": "2026-12-22"/); // 21-12 zoekvolume (title/H1/FAQ); eerder 6-12 audit (H2 zoekterm)
  assert.match(leads, /bijgewerkt op 22 december 2026/);
});

const V12 = [
  { id: 'chatgpt', re: /<a\b[^>]*href="(https:\/\/chatgpt\.com\/[^"]*)"[^>]*>/gi, pages: ['ai-afbeeldingen-en-ontwerp/index.html', 'ai-assistenten/index.html', 'ai-data-analyse/index.html', 'ai-mail-en-offertes/index.html', 'ai-tekst-schrijven/index.html', 'ai-vertalen/index.html', 'keuzehulp/index.html'], go: '<p class="go"><a href="https://chatgpt.com/" rel="noopener">ChatGPT</a></p>', label: /Naar de site van OpenAI/i },
  { id: 'claude', re: /<a\b[^>]*href="(https:\/\/claude\.com\/[^"]*)"[^>]*>/gi, pages: ['ai-assistenten/index.html', 'ai-mail-en-offertes/index.html', 'ai-tekst-schrijven/index.html', 'keuzehulp/index.html'], go: '<p class="go"><a href="https://claude.com/" rel="noopener">Claude (Anthropic)</a></p>', label: /Naar de site van Anthropic/i },
  { id: 'lechat', re: /<a\b[^>]*href="(https:\/\/mistral\.ai\/[^"]*)"[^>]*>/gi, pages: ['ai-afbeeldingen-en-ontwerp/index.html', 'ai-assistenten/index.html', 'ai-tekst-schrijven/index.html', 'ai-vertalen/index.html', 'keuzehulp/index.html'], go: '<p class="go"><a href="https://mistral.ai/" rel="noopener">Le Chat (Mistral AI)</a></p>', label: /Naar de site van Mistral AI/i },
  { id: 'deepl', re: /<a\b[^>]*href="(https:\/\/www\.deepl\.com\/[^"]*)"[^>]*>/gi, pages: ['ai-tekst-schrijven/index.html', 'ai-vertalen/index.html', 'keuzehulp/index.html'], go: '<p class="go"><a href="https://www.deepl.com/" rel="noopener">DeepL</a></p>', label: /Naar de site van DeepL/i },
  { id: 'lookerstudio', re: /<a\b[^>]*href="(https:\/\/lookerstudio\.google\.com\/[^"]*)"[^>]*>/gi, pages: ['ai-data-analyse/index.html'], go: '<p class="go"><a href="https://lookerstudio.google.com/" rel="noopener">Looker Studio</a></p>', label: /Naar de site van Google/i },
  { id: 'googlecloudtranslate', re: /<a\b[^>]*href="(https:\/\/cloud\.google\.com\/translate[^"]*)"[^>]*>/gi, pages: ['ai-vertalen/index.html'], go: '<p class="go"><a href="https://cloud.google.com/translate" rel="noopener">Google Cloud Translation</a></p>', label: /Naar de site van Google/i },
  { id: 'calendly', re: /<a\b[^>]*href="(https:\/\/calendly\.com\/[^"]*)"[^>]*>/gi, pages: ['online-afspraken-plannen/index.html'], go: '<p class="go"><a href="https://calendly.com/" rel="noopener">Calendly</a></p>', label: /Naar de site van Calendly/i },
  { id: 'acuity', re: /<a\b[^>]*href="(https:\/\/acuityscheduling\.com\/[^"]*)"[^>]*>/gi, pages: ['online-afspraken-plannen/index.html'], go: '<p class="go"><a href="https://acuityscheduling.com/" rel="noopener">Acuity Scheduling</a></p>', label: /Naar de site van Acuity Scheduling/i },
  { id: 'albacross', re: /<a\b[^>]*href="(https:\/\/www\.albacross\.com\/[^"]*)"[^>]*>/gi, pages: ['websitebezoekers-herkennen/index.html'], go: '<p class="go"><a href="https://www.albacross.com/" rel="noopener">Albacross</a></p>', label: /Naar de site van Albacross/i },
  { id: 'intercom', re: /<a\b[^>]*href="(https:\/\/www\.intercom\.com\/[^"]*)"[^>]*>/gi, pages: ['ai-chatbot-website/index.html', 'keuzehulp/index.html'], go: '<p class="go"><a href="https://www.intercom.com/" rel="noopener">Intercom</a></p>', label: /Naar de site van Intercom/i },
  { id: 'wordpress', re: /<a\b[^>]*href="(https:\/\/nl\.wordpress\.org\/[^"]*)"[^>]*>/gi, pages: ['ai-website-maken/index.html'], go: '<p class="go"><a href="https://nl.wordpress.org/" rel="noopener">WordPress.org</a></p>', label: /Naar de site van WordPress\.org/i },
  { id: 'notuly', re: /<a\b[^>]*href="(https:\/\/notuly\.nl\/[^"]*)"[^>]*>/gi, pages: ['ai-notuleren/index.html'], go: '<p class="go"><a href="https://notuly.nl/" rel="noopener">Notuly</a></p>', label: /Naar de site van Notuly/i },
];

test('twaalf vendors 16-11: keuzehulp en kaarten zijn neutrale bronlinks, geen CTA/sponsored', () => {
  const files = walk(ROOT).filter((f) => /\.(html|js)$/.test(f));
  const fout = [];
  for (const v of V12) {
    const gevonden = [];
    for (const f of files) {
      const src = readFileSync(f, 'utf8');
      const tags = anchors(src, v.re);
      if (!tags.length) continue;
      gevonden.push(rel(f));
      for (const tag of tags) {
        if (CTA_ATTR.test(tag) || v.label.test(tag)) fout.push(`${v.id} ${rel(f)}: ${tag}`);
      }
    }
    for (const verplicht of v.pages) assert.ok(gevonden.includes(verplicht), v.id + ' bronlink ontbreekt in ' + verplicht);
    if (v.go) {
      for (const verplicht of v.pages) {
        if (verplicht === 'keuzehulp/index.html') continue;
        const html = readFileSync(join(ROOT, verplicht), 'utf8');
        assert.ok(html.includes(v.go), v.id + ' go-link ontbreekt in ' + verplicht);
        assert.doesNotMatch(html, new RegExp(`data-vendor="${v.id}"`));
      }
    }
  }
  assert.equal(fout.join('\n'), '', fout.join('\n'));
});

// Sinds 17-11 alleen de betaalde knoppen (Make, Hostinger, Wix); lopende/aanvraagbare merken zijn neutrale bronlinks (onbetaald-neutraal-1711.test.js).
const KEEP_VENDORS = ['make', 'hostinger', 'wix'];

test('Make/Hostinger/Wix: knoppen byte-gelijk aan parent', () => {
  const files = walk(ROOT).filter((f) => f.endsWith('index.html'));
  const re = new RegExp(`<a\\b[^>]*data-vendor="(${KEEP_VENDORS.join('|')})"[^>]*>[\\s\\S]*?</a>`, 'g');
  const diffs = [];
  for (const f of files) {
    const relF = rel(f);
    let parent;
    try { parent = execFileSync('git', ['show', `${PARENT_NEUTRAAL}:${relF}`], { cwd: ROOT, encoding: 'utf8' }); }
    catch { continue; }
    const now = readFileSync(f, 'utf8');
    const a = parent.match(re) || [];
    const b = now.match(re) || [];
    if (a.join('\n') !== b.join('\n')) diffs.push(relF + '\n  parent: ' + a.join(' | ') + '\n  now: ' + b.join(' | '));
  }
  assert.equal(diffs.join('\n'), '', diffs.join('\n'));
  assert.equal(PARTNERLINKS.make, 'https://www.make.com/en/register?pc=toolmatch');
  assert.equal(PARTNERLINKS_PAGINA.hostinger, 'https://jf79.net/c/?si=16780&li=1722914&wi=440699&ws=&dl=nl%2Fwebsite-maken-met-ai');
  assert.equal(PARTNERLINKS_PAGINA.wix, 'https://wix.pxf.io/c/7989613/2152480/25616?trafcat=wsb');
  const parentPl = execFileSync('git', ['show', `${PARENT_NEUTRAAL}:js/lib/partnerlinks.js`], { cwd: ROOT, encoding: 'utf8' });
  const nowPl = readFileSync(join(ROOT, 'js/lib/partnerlinks.js'), 'utf8');
  const pagina = (s) => (s.match(/export const PARTNERLINKS_PAGINA = \{[\s\S]*?\};/) || [])[0];
  const zonderNieuw = (s) => s.replace(/  nordvpn: '[^']+',\n/, '').replace(/  leadinfo: '[^']+',\n/, ''); // NordVPN en Leadinfo erbij 3-12 (partnerblogs, Daisycon 20609)
  assert.equal(zonderNieuw(pagina(nowPl)), zonderNieuw(pagina(parentPl)), 'PARTNERLINKS_PAGINA (Hostinger/Wix) ongewijzigd');
  assert.match(parentPl, /make: 'https:\/\/www\.make\.com\/en\/register\?pc=toolmatch'/);
});
