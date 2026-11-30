// Cookiemuur en Google Analytics 4 voor toolmatch.nl (Metings-ID hieronder; data-ga op <body> overschrijft hem).
// De muur staat in de HTML (role="dialog"). gtag.js wordt pas geladen na "Accepteren".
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

function isWallChrome(el) {
  return el === banner || !!(el && el.classList && el.classList.contains('consent-status'));
}

function pageRoots() {
  if (!body || !body.children) return [];
  return [...body.children].filter((el) => !isWallChrome(el));
}

function lockPage() {
  setClass('consent-open', true);
  for (const el of pageRoots()) {
    try { el.inert = true; } catch { /* oude browser of teststub */ }
  }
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

function focusables() {
  if (!banner || !banner.querySelectorAll) return [];
  return [...banner.querySelectorAll('a[href], button:not([disabled])')].filter((el) => !el.hasAttribute || !el.hasAttribute('disabled'));
}

function onKey(e) {
  if (!banner || banner.hidden) return;
  if (e.key === 'Escape') {
    e.preventDefault();
    // Eerste bezoek: niet wegklikken zonder keuze. Na een keuze (opnieuw geopend) wel.
    if (consent.choice() != null) close();
    return;
  }
  if (e.key !== 'Tab') return;
  const f = focusables();
  if (!f.length) return;
  const first = f[0];
  const last = f[f.length - 1];
  const active = document.activeElement;
  if (e.shiftKey && (active === first || !banner.contains(active))) { e.preventDefault(); last.focus(); }
  else if (!e.shiftKey && active === last) { e.preventDefault(); first.focus(); }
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
  const el = document.createElement('div');
  el.id = 'consent';
  el.className = 'consent';
  el.setAttribute('role', 'dialog');
  el.setAttribute('aria-modal', 'true');
  el.setAttribute('aria-labelledby', 'consent-name consent-title');
  el.setAttribute('aria-describedby', 'consent-text');
  el.innerHTML = '<div class="consent-in"><div class="consent-brand"><svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="11" fill="#0f6e6e"/><path d="M11 21.5l6 6 12-13" fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M31 4.5l1.3 3.2 3.2 1.3-3.2 1.3L31 13.5l-1.3-3.2L26.5 9l3.2-1.3z" fill="#f0a83c"/></svg><span id="consent-name" class="consent-name">Tool<b>Match</b></span></div><h2 id="consent-title">Cookies</h2>'
    + '<p id="consent-text">We gebruiken cookies om bezoeken te meten en de site te verbeteren. <a href="' + BASE + '/privacy/#cookies">Privacy en cookies</a></p>'
    + '<div class="consent-btns"><button type="button" class="consent-btn" data-c="yes">Accepteren</button>'
    + '<button type="button" class="consent-btn consent-essential" data-c="no">Alleen essentieel</button></div></div>';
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
    if (consent.init()) open(false);
    else hideWall();
    document.addEventListener('click', (e) => {
      const t = e.target && e.target.closest ? e.target.closest('[data-consent-open], a[data-vendor], a[data-tool]') : null;
      if (!t) return;
      if (t.matches && t.matches('[data-consent-open]')) { e.preventDefault(); open(true); return; }
      if (t.dataset && t.dataset.vendor) track('vendor_click', { vendor: t.dataset.vendor, page: location.pathname, position: t.dataset.pos, cta_type: t.dataset.cta });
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
