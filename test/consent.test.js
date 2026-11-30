import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createConsent, readConsent, saveConsent, cleanUrl, cleanParams, CONSENT_KEY, CONSENT_COOKIE, CONSENT_VERSION } from '../js/lib/consent.js';

const mem = () => { const m = new Map(); return { getItem: (k) => m.get(k) ?? null, setItem: (k, v) => m.set(k, String(v)), m }; };
const jar = () => {
  const map = new Map();
  let last = '';
  return {
    referrer: '',
    get cookie() { return [...map].map(([k, v]) => `${k}=${v}`).join('; '); },
    set cookie(s) {
      last = s;
      const [pair, ...attrs] = s.split(';');
      const i = pair.indexOf('=');
      const name = pair.slice(0, i).trim();
      const value = pair.slice(i + 1);
      const drop = attrs.some((a) => /expires=Thu, 01 Jan 1970/i.test(a) || /Max-Age=0/.test(a));
      if (drop) map.delete(name); else map.set(name, value);
    },
    last: () => last,
  };
};
const setup = (storage = mem(), doc = jar()) => {
  const loads = []; const win = { location: { href: 'https://toolmatch.nl/keuzehulp/?doel=data' } };
  const c = createConsent({ gaId: 'G-Y7V72FDMBZ', storage, doc, win, hostname: 'toolmatch.nl', load: (s) => loads.push(s) });
  return { c, loads, win, storage, doc };
};
const cmds = (win) => [...(win.dataLayer || [])].map((a) => [...a]);

test('zonder keuze: melding tonen, niets laden, geen events', () => {
  const { c, loads } = setup();
  assert.equal(c.init(), true); assert.equal(loads.length, 0); assert.equal(c.track('quiz_complete', {}), false);
});

test('Weigeren: opgeslagen als denied, niets geladen, melding niet opnieuw', () => {
  const s = mem(); const a = setup(s);
  a.c.init(); a.c.reject();
  assert.equal(JSON.parse(s.getItem(CONSENT_KEY)).choice, 'denied'); assert.equal(a.loads.length, 0);
  const b = setup(s); assert.equal(b.c.init(), false); assert.equal(b.loads.length, 0); assert.equal(b.c.track('x', {}), false);
});

test('Accepteren laadt gtag één keer en stuurt dan events', () => {
  const { c, loads, win } = setup();
  c.init(); c.accept();
  assert.equal(loads.length, 1); assert.match(loads[0], /googletagmanager\.com\/gtag\/js\?id=G-Y7V72FDMBZ/);
  assert.equal(c.track('quiz_complete', { doel: 'data' }), true);
  const all = cmds(win);
  const def = all.filter((a) => a[0] === 'consent' && a[1] === 'default');
  const upd = all.filter((a) => a[0] === 'consent' && a[1] === 'update');
  assert.equal(def.length, 1);
  assert.deepEqual(def[0][2], { analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
  assert.equal(upd[0][2].analytics_storage, 'granted');
  assert.ok(all.indexOf(def[0]) < all.indexOf(upd[0]));
  assert.equal(all.some((a) => a[0] === 'consent' && a[1] === 'default' && a[2].analytics_storage === 'granted'), false);
});

test('keuze 12 maanden in localStorage en first-party cookie, versie 2', () => {
  assert.equal(CONSENT_VERSION, 2);
  const s = mem(); const { c, doc } = setup(s);
  c.reject();
  const stored = JSON.parse(s.getItem(CONSENT_KEY));
  assert.equal(stored.choice, 'denied');
  assert.equal(stored.v, 2);
  const raw = doc.last();
  assert.match(raw, new RegExp(`^${CONSENT_COOKIE}=`));
  assert.match(raw, /Max-Age=31536000/);
  assert.match(raw, /Path=\//);
  assert.match(raw, /SameSite=Lax/);
  assert.match(raw, /Secure/);
  const json = JSON.parse(decodeURIComponent(raw.split(';')[0].slice(CONSENT_COOKIE.length + 1)));
  assert.deepEqual(json, stored);
  assert.equal(doc.cookie.includes('_ga'), false);
});

test('cookie vult localStorage aan en andersom; versie 1 telt niet', () => {
  const now = new Date('2026-11-30T12:00:00Z');
  const rec = { v: 2, choice: 'granted', date: now.toISOString() };
  const onlyCookie = jar();
  onlyCookie.cookie = `${CONSENT_COOKIE}=${encodeURIComponent(JSON.stringify(rec))}`;
  const empty = mem();
  assert.equal(readConsent(empty, now, onlyCookie).choice, 'granted');
  const { c, loads, storage } = setup(empty, onlyCookie);
  assert.equal(c.init(), false);
  assert.equal(loads.length, 1);
  assert.equal(JSON.parse(storage.getItem(CONSENT_KEY)).choice, 'granted');

  const onlyStore = mem();
  saveConsent(onlyStore, 'denied', now);
  const bare = jar();
  assert.equal(readConsent(onlyStore, now, bare).choice, 'denied');
  const again = setup(onlyStore, bare);
  assert.equal(again.c.init(), false);
  assert.equal(again.loads.length, 0);
  assert.match(bare.cookie, new RegExp(`^${CONSENT_COOKIE}=`));

  const oud = mem();
  oud.setItem(CONSENT_KEY, JSON.stringify({ v: 1, choice: 'granted', date: now.toISOString() }));
  assert.equal(readConsent(oud, now), null);
  const stale = setup(oud);
  assert.equal(stale.c.init(), true);
  assert.equal(stale.loads.length, 0);
});

test('keuze verloopt na 12 maanden; ongeldige data telt niet', () => {
  const s = mem(); saveConsent(s, 'granted', new Date('2025-01-01T00:00:00Z'));
  assert.equal(readConsent(s, new Date('2026-10-20T00:00:00Z')), null);
  s.setItem(CONSENT_KEY, '{kapot'); assert.equal(readConsent(s), null);
});

test('URL zonder querystring, alleen korte tekstparameters', () => {
  assert.equal(cleanUrl('https://toolmatch.nl/keuzehulp/?doel=data#resultaat'), 'https://toolmatch.nl/keuzehulp/');
  assert.deepEqual(cleanParams({ a: 'x', n: 5, e: '' }), { a: 'x' });
});
