// L7 19-11: Canva-gids (privacy-URL-fix, body al in b9e47c3), Trengo-pagina's,
// plus /boekingssysteem-salon/ en inlink op /online-afspraken-plannen/.
// datePublished Canva blijft 10-11. Hub /gids/ niet tillen.
import { test } from 'node:test';
import { AUTEUR_TEST, revisieDatum } from './nuchter-datums-helper.mjs';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const PAD = '/gids/canva-voor-ondernemers/';
const D = '2026-11-19';
const VERWACHT_1911 = new Set(['/keuzehulp/', PAD, '/boekingssysteem-salon/']); // /online-afspraken-plannen/ sinds Golf 2 op 2-12; /ai-chatbot-website/ sinds partners eerst 2-12

test('Canva-gids: datePublished blijft 10-11; dateModified, bijgewerkt en lastmod zijn 19-11', () => {
  const h = readFileSync('gids/canva-voor-ondernemers/index.html', 'utf8');
  assert.match(h, /"datePublished": "2026-11-10",\s*"dateModified": "2026-12-16"/); // inlink Metricool-gids 16-12; auteursnamen 6-12
  assert.match(h, /bijgewerkt op <time datetime="2026-12-16">16 december 2026<\/time>/);
  const sm = readFileSync('sitemap.xml', 'utf8');
  assert.ok(sm.includes(`<loc>https://toolmatch.nl${PAD}</loc><lastmod>${AUTEUR_TEST.has(PAD) ? revisieDatum(PAD, '2026-12-06') : D}</lastmod>`)); // auteursnamen 6-12
});

test('L7 19-11: lastmod 19-11 alleen op de gewijzigde pagina’s (Canva, Trengo, salon + inlink); hub /gids/ blijft 10-11', () => {
  const sm = readFileSync('sitemap.xml', 'utf8');
  const last19 = [...sm.matchAll(/<loc>https:\/\/toolmatch\.nl([^<]*)<\/loc><lastmod>2026-11-19<\/lastmod>/g)].map((m) => m[1]);
  assert.deepEqual(last19.sort(), [...VERWACHT_1911].filter((p) => !AUTEUR_TEST.has(p)).sort()); // auteursnamen 6-12 tillen verder
  assert.ok(sm.includes(`<loc>https://toolmatch.nl/gids/</loc><lastmod>${revisieDatum('/gids/', '2026-11-10')}</lastmod>`));
  const hub = readFileSync('gids/index.html', 'utf8');
  assert.match(hub, new RegExp(`"dateModified": "${revisieDatum('/gids/', '2026-11-10')}"`));
  assert.doesNotMatch(hub, /datetime="2026-11-19"/);
});
