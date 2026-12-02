import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { execSync } from 'node:child_process';
import { join } from 'node:path';
import { createHash } from 'node:crypto';

const ROOT = new URL('..', import.meta.url).pathname;
execSync('python3 scripts/build.py', { cwd: ROOT });
const walk = (d) => readdirSync(d).flatMap((f) => { const p = join(d, f); if (/^(\.git|node_modules|scripts|test|_site)$/.test(f)) return []; return statSync(p).isDirectory() ? walk(p) : [p]; });
const pages = walk(ROOT).filter((f) => f.endsWith('.html') && !/google[0-9a-f]+\.html$/.test(f) && f !== join(ROOT, 'blog/index.html'));
const read = (f) => readFileSync(f, 'utf8');
const url = (f) => '/' + f.slice(ROOT.length).replace(/index\.html$/, '').replace(/^\//, '');

test('alle pagina’s bestaan', () => {
  for (const p of ['index.html', 'keuzehulp/index.html', 'contact/index.html', 'disclaimer/index.html', 'partnerlinks/index.html', 'over/index.html', 'privacy/index.html', '404.html'])
    assert.ok(existsSync(join(ROOT, p)), p);
});

test('per pagina: title ≤60, meta ≤155, canonical, één h1, lang nl, viewport', () => {
  for (const f of pages) {
    const h = read(f);
    const t = h.match(/<title>([^<]*)<\/title>/)[1]; assert.ok(t.length <= 60, `${f} title ${t.length}`);
    const d = h.match(/<meta name="description" content="([^"]*)"/)[1]; assert.ok(d.length <= 155 && d.length >= 70, `${f} meta ${d.length}`);
    assert.equal((h.match(/<h1[\s>]/g) || []).length, 1, f);
    assert.ok(h.includes('<html lang="nl">') && h.includes('name="viewport"'));
    if (!f.endsWith('404.html')) assert.ok(h.includes(`<link rel="canonical" href="https://toolmatch.nl${url(f)}">`), f);
  }
});

test('koppen in de juiste volgorde (geen sprong van h1 naar h3)', () => {
  for (const f of pages) {
    const lv = [...read(f).matchAll(/<h([1-6])[\s>]/g)].map((m) => +m[1]);
    for (let i = 1; i < lv.length; i++) assert.ok(lv[i] <= lv[i - 1] + 1, `${f}: h${lv[i - 1]} -> h${lv[i]}`);
  }
});

// Persoonsnamen die nergens op de site mogen staan. Base64, zodat de namen zelf niet in de repo staan.
const NAMEN = new RegExp(['RGF2ZQ==', 'V2VzdFxi'].map((b) => Buffer.from(b, 'base64').toString()).join('|'));
// Ook de achternaam en de gecombineerde schrijfwijze, hoofdletterongevoelig.
// Achternaam alleen als heel woord (dus niet 'Westerse'); de gecombineerde schrijfwijze zonder woordgrens (vangt ook e-mail en handles).
const [ACHTER, COMBI] = ['V2VzdGVy', 'ZGF2aWR3ZXN0ZXI='].map((b) => Buffer.from(b, 'base64').toString());
const NAMEN_I = new RegExp(`\\b${ACHTER}\\b|${COMBI}`, 'i');

test('namencheck: heel woord voor de achternaam, gecombineerde schrijfwijze overal', () => {
  const h = (s) => createHash('sha256').update(s).digest('hex').slice(0, 12);
  assert.deepEqual([ACHTER, COMBI].map(h), ['bf620972f397', 'b3f7d0818bac'], 'base64 decodeert niet naar de bedoelde namen');
  for (const w of ['Westerse', 'westerling']) assert.ok(!NAMEN_I.test(w), w + ' mag niet matchen');
  for (const w of [ACHTER, ACHTER.toLowerCase(), COMBI + '89']) assert.ok(NAMEN_I.test(w), 'moet matchen');
});

test('huisregels: geen concept, geen gmail, geen persoonsnamen; footer met rechten en info@', () => {
  for (const f of pages) {
    const h = read(f);
    assert.ok(!/concept/i.test(h), f + ' concept'); assert.ok(!/@gmail|gmail\.com/i.test(h), f + ' gmail-adres');
    assert.ok(!NAMEN.test(h) && !NAMEN_I.test(h), f + ' persoonsnaam');
    assert.ok(h.includes('alle rechten voorbehouden') && h.includes('mailto:info@toolmatch.nl'), f + ' footer');
    for (const p of ['/contact/', '/disclaimer/', '/partnerlinks/', '/privacy/', '/keuzehulp/']) assert.ok(h.includes(`href="${p}"`), f + ' ' + p);
  }
});

test('GA alleen via consent.js (geen gtag inline), JSON-LD geldig', () => {
  for (const f of pages) {
    const h = read(f);
    assert.ok(!/googletagmanager\.com\/gtag/.test(h), f);
    assert.ok(/<script type="module" src="\/js\/(consent|keuzehulp)\.js"><\/script>/.test(h), f);
    for (const m of h.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) JSON.parse(m[1]);
  }
  assert.ok(read(join(ROOT, 'js/consent.js')).includes("'G-Y7V72FDMBZ'"));
  assert.ok(read(join(ROOT, 'js/keuzehulp.js')).includes("from './consent.js'"));
});

test('cookiebanner in de layout, buiten main, Consent Mode standaard denied', () => {
  const h = read(join(ROOT, 'index.html'));
  const main = h.slice(h.indexOf('<main'), h.indexOf('</main>'));
  assert.equal(main.includes('id="consent"'), false);
  // Cookiebanner (2-12-2026), geen muur: geen dialoog, aria-modal of inert.
  assert.doesNotMatch(h, /role="dialog"|aria-modal|\binert\b/);
  assert.match(h, /<section id="consent" class="consent" aria-labelledby="consent-title"/);
  assert.match(h, />Accepteren</);
  assert.match(h, />Alleen essentieel</);
  assert.equal(h.includes('>Weigeren<'), false);
  const src = (h.match(/<script>(\(function\(\)\{[\s\S]*?\}\)\(\);)<\/script>/) || [])[1];
  assert.ok(src, 'inline consent-stub ontbreekt');
  assert.match(src, /analytics_storage:'denied'/);
  assert.match(src, /ad_storage:'denied'/);
  assert.match(src, /ad_user_data:'denied'/);
  assert.match(src, /ad_personalization:'denied'/);
  assert.equal(src.includes("analytics_storage:'granted'"), false);
  const hash = createHash('sha256').update(src).digest('base64');
  assert.ok(h.includes(`'sha256-${hash}'`), 'CSP-hash dekt de inline stub niet');
  assert.equal(read(join(ROOT, 'style.css')).includes('has-consent'), false);
  const priv = read(join(ROOT, 'privacy/index.html'));
  assert.match(priv, /Alleen essentieel/);
  assert.match(priv, /tm-consent/);
  assert.equal(priv.includes('(geen cookie)'), false);
  assert.equal(priv.includes('Weigeren'), false);
});

test('cookiebanner: Alleen essentieel en Accepteren even groot, zelfde class, op alle pagina\'s', () => {
  for (const f of pages) {
    const h = read(f);
    if (!h.includes('id="consent"')) continue;
    assert.match(h, /<button type="button" class="consent-btn" data-c="no">Alleen essentieel<\/button>\s*<button type="button" class="consent-btn" data-c="yes">Accepteren<\/button>/, f);
  }
  const css = read(join(ROOT, 'style.css'));
  assert.match(css, /\.consent \.consent-btn\{[^}]*min-height:48px/);
  assert.equal(/consent-essential/.test(css), false);
  assert.equal(/setAttribute\('inert'|\.inert = true|'Tab'/.test(read(join(ROOT, 'js/consent.js'))), false);
});

test('externe links: noopener; partnerlinks nooit zonder sponsored', () => {
  for (const f of pages) for (const m of read(f).matchAll(/<a [^>]*href="https?:\/\/(?!toolmatch\.nl)[^"]*"[^>]*>/g)) {
    assert.ok(/rel="[^"]*noopener/.test(m[0]), f + ' ' + m[0]);
    if (/data-cta="partner"/.test(m[0])) assert.ok(/sponsored nofollow/.test(m[0]));
  }
});

test('partnerlinks: rel exact "sponsored nofollow noopener" en p.pnoot direct na het blok', () => {
  let n = 0;
  for (const f of pages) {
    const h = read(f);
    for (const m of h.matchAll(/<a\s[^>]*rel="([^"]*\bsponsored\b[^"]*)"[^>]*>/g)) {
      n++;
      assert.equal(m[1], 'sponsored nofollow noopener', f + ' ' + m[0]);
      const afterA = h.indexOf('</a>', m.index) + 4;
      const rest = h.slice(afterA);
      const noot = rest.search(/<p class="pnoot">/);
      const nextH2 = rest.search(/<h2\b/);
      assert.ok(noot >= 0 && (nextH2 < 0 || noot < nextH2), f + ': pnoot ontbreekt vóór de volgende kop na de partnerlink');
    }
  }
  assert.ok(n >= 1, 'geen enkele partnerlink gevonden');
});

test('sitemap en robots: alle indexeerbare pagina’s, geen 404', () => {
  const sm = read(join(ROOT, 'sitemap.xml'));
  for (const f of pages) if (!f.endsWith('404.html')) assert.ok(sm.includes(`<loc>https://toolmatch.nl${url(f)}</loc>`), f);
  assert.ok(!sm.includes('404'));
  assert.ok(read(join(ROOT, 'robots.txt')).includes('Sitemap: https://toolmatch.nl/sitemap.xml'));
  assert.match(read(join(ROOT, '404.html')), /noindex/);
});

test('verificatiebestand, IndexNow-sleutel en CNAME blijven staan', () => {
  assert.equal(read(join(ROOT, 'google78d915054efb904d.html')), 'google-site-verification: google78d915054efb904d.html');
  assert.equal(read(join(ROOT, '8815e9457be69edb8e23cf7f4e3a5486.txt')), '8815e9457be69edb8e23cf7f4e3a5486');
  assert.equal(read(join(ROOT, 'CNAME')).trim(), 'toolmatch.nl');
});

test('kopteksten van de eigenaar blijven staan', () => {
  const h = read(join(ROOT, 'index.html'));
  assert.ok(h.includes('<h2 id="h-zo">Zo vergelijken wij</h2>'));
  assert.ok(h.includes('5 vragen voordat je een AI-tool kiest'));
});
