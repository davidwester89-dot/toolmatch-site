// Cookiebanner en Google Analytics 4 voor toolmatch.nl (Metings-ID hieronder; data-ga op <body> overschrijft hem).
// De banner staat in de HTML (geen muur, niets inert). gtag.js wordt pas geladen na "Accepteren".
// Logica: ./lib/consent.js (getest). Eerste bezoek: Escape sluit niet. Na een keuze mag Escape wel.
import { createConsent } from './lib/consent.js';

const body = document.body;
const GA_ID = 'G-Y7V72FDMBZ';
const gaId = (body && body.dataset && body.dataset.ga) || GA_ID;
let store;
try { store = window.localStorage; } catch { store = { getItem: () => null, setItem() {} }; }

const consent = createConsent({
  gaId, storage: store, doc: document, win: window, hostname: location.hostname,
  load(src) {
    const s = document.createElement('script');
    s.async = true;
    s.src = src;
    (document.head || body).append(s);
  },
});

/** Stuur een event naar Analytics, alleen als de bezoeker toestemming gaf. Geen persoonsgegevens of invoer meegeven. */
export const track = (name, params) => consent.track(name, params);

const BASE = (body && body.dataset && body.dataset.base) || '';
const TOOLS = { '/keuzehulp/': 'keuzehulp' };

let banner = null;
let returnFocus = null;

function htmlRoot() {
  return document.documentElement || null;
}

function setClass(name, on) {
  const h = htmlRoot();
  if (h && h.classList) h.classList.toggle(name, !!on);
}

// Banner, geen muur: niets wordt inert. Alleen ruimte onderaan zodat de footer bereikbaar blijft.
function lockPage() {
  setClass('consent-open', true);
  const h = htmlRoot();
  if (banner && h && h.style) h.style.setProperty('--consent-h', `${banner.offsetHeight}px`);
}

function unlockPage() {
  setClass('consent-open', false);
  if (!body || !body.querySelectorAll) return;
  for (const el of body.querySelectorAll('[inert]')) {
    try { el.inert = false; } catch { /* teststub */ }
  }
}

function close() {
  if (!banner || banner.hidden) return;
  banner.hidden = true;
  setClass('consent-known', true);
  unlockPage();
  const wasInside = banner.contains(document.activeElement) || document.activeElement === body;
  if (returnFocus && returnFocus.focus && document.contains(returnFocus)) returnFocus.focus();
  else if (wasInside) {
    const m = document.getElementById('inhoud');
    if (m && m.focus) {
      if (!m.hasAttribute('tabindex')) m.setAttribute('tabindex', '-1');
      m.focus({ preventScroll: true });
    }
  }
  returnFocus = null;
}

function choose(ok) {
  if (ok) consent.accept(); else consent.reject();
  const msg = document.querySelector && document.querySelector('.consent-status');
  if (msg) msg.textContent = ok ? 'Bedankt, statistieken staan aan.' : 'Alleen essentiële cookies. Statistieken staan uit.';
  close();
}

function onKey(e) {
  // Opnieuw geopend (er is al een keuze): Escape sluit. Eerste bezoek: Escape doet niets; de banner blokkeert ook niets.
  if (!banner || banner.hidden || e.key !== 'Escape' || consent.choice() == null) return;
  e.preventDefault();
  close();
}

function ensureStatus() {
  if (!body || !body.append) return;
  if (body.querySelector && body.querySelector('.consent-status')) return;
  const status = document.createElement('p');
  status.className = 'consent-status sr';
  status.setAttribute('role', 'status');
  body.append(status);
}

function wire(el) {
  if (!el || el.dataset && el.dataset.wired) return;
  el.addEventListener('click', (e) => {
    const t = e.target;
    const b = t && t.closest ? t.closest('button[data-c]') : null;
    if (b) choose(b.dataset.c === 'yes');
  });
  if (el.dataset) el.dataset.wired = '1';
}

function build() {
  const el = document.createElement('section');
  el.id = 'consent';
  el.className = 'consent';
  el.setAttribute('aria-labelledby', 'consent-title');
  el.setAttribute('aria-describedby', 'consent-text');
  el.innerHTML = '<div class="consent-in"><p id="consent-text"><strong id="consent-title">Cookies</strong> Mogen we bezoeken meten met Google Analytics? Zonder toestemming plaatsen we geen statistiekcookies. <a href="' + BASE + '/privacy/#cookies">Privacy en cookies</a></p>'
    + '<div class="consent-btns"><button type="button" class="consent-btn" data-c="no">Alleen essentieel</button>'
    + '<button type="button" class="consent-btn" data-c="yes">Accepteren</button></div></div>';
  wire(el);
  if (body && body.append) body.append(el);
  return el;
}

function open(focus) {
  banner = banner || (document.getElementById && document.getElementById('consent')) || build();
  if (!banner) return;
  wire(banner);
  ensureStatus();
  banner.hidden = false;
  lockPage();
  const c = consent.choice();
  if (banner.querySelectorAll) {
    banner.querySelectorAll('button[data-c]').forEach((b) => {
      b.setAttribute('aria-pressed', String((b.dataset.c === 'yes' && c === 'granted') || (b.dataset.c === 'no' && c === 'denied')));
    });
  }
  // Alleen bij opnieuw openen (footer) de focus verplaatsen. Eerste bezoek laat de focus met rust;
  // de knoppen staan wel in de tabvolgorde.
  if (focus) {
    returnFocus = document.activeElement;
    const btn = banner.querySelector && banner.querySelector('button');
    if (btn && btn.focus) btn.focus();
  }
}

function hideWall() {
  banner = banner || (document.getElementById && document.getElementById('consent'));
  if (banner) banner.hidden = true;
  setClass('consent-known', true);
  unlockPage();
}

if (body) {
  banner = document.getElementById && document.getElementById('consent');
  if (banner) wire(banner);
  ensureStatus();
  if (!consent.enabled) hideWall();
  else {
    document.addEventListener('keydown', onKey);
    if (typeof window !== 'undefined' && typeof window.addEventListener === 'function') window.addEventListener('resize', () => { if (banner && !banner.hidden) lockPage(); });
    if (consent.init()) open(false);
    else hideWall();
    document.addEventListener('click', (e) => {
      const t = e.target && e.target.closest ? e.target.closest('[data-consent-open], a[data-vendor], a[data-tool]') : null;
      if (!t) return;
      if (t.matches && t.matches('[data-consent-open]')) { e.preventDefault(); open(true); return; }
      if (t.dataset && t.dataset.vendor) track('vendor_click', { vendor: t.dataset.vendor, page: location.pathname, position: t.dataset.pos, cta_type: t.dataset.cta });
      // anonieme klikteller (geen cookies/IP; telt ook zonder toestemming): alleen site, pagina en partner
      if (t.dataset && t.dataset.vendor) try { fetch('https://klikteller.matchteller.workers.dev/', { method: 'POST', body: JSON.stringify({ s: 'tm', p: location.pathname, l: t.dataset.vendor }), keepalive: true, credentials: 'omit', mode: 'no-cors', headers: { 'Content-Type': 'text/plain' } }).catch(function () {}); } catch (err) {}
      if (t.dataset && t.dataset.tool) track('calculator_use', { tool_name: t.dataset.tool });
    });
    const tool = TOOLS[location.pathname];
    const form = document.getElementById('form');
    if (tool && form) {
      let used = false;
      const once = (e) => { if (used || !e.isTrusted) return; used = true; track('calculator_use', { tool_name: tool }); };
      form.addEventListener('input', once);
      form.addEventListener('change', once);
      form.addEventListener('click', (e) => { if (e.target.closest && e.target.closest('button')) once(e); });
    }
  }
}
