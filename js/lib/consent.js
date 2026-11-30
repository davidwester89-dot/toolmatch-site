// Toestemming voor statistieken (Google Analytics 4). Pure logica, getest in test/consent.test.js.
// - Zonder toestemming wordt gtag.js nooit geladen (geen verzoek naar Google).
// - De keuze staat 12 maanden in localStorage én in een first-party cookie, met versie en datum.
//   Ontbreekt de ene, dan geldt de andere. Na 12 maanden of bij een nieuwe versie vragen we opnieuw.
// - Consent Mode v2: standaard alles denied; analytics_storage wordt pas 'granted' na Accepteren, daarna laden we gtag.js.
// - Alleen essentieel: status 'denied', _ga-cookies wissen en Analytics stoppen. De keuze-cookie blijft staan.

export const CONSENT_KEY = 'tm-consent';
export const CONSENT_COOKIE = 'tm-consent';
export const CONSENT_VERSION = 2;
export const MAX_AGE_DAYS = 365;
export const GA_ID_RE = /^G-[A-Z0-9]{4,20}$/;

function safeGet(storage) {
  try { return storage.getItem(CONSENT_KEY); } catch { return null; }
}

/** Ruwe cookie-waarde (zonder decode) of null. */
export function readCookieRaw(doc, name = CONSENT_COOKIE) {
  const raw = String((doc && doc.cookie) || '');
  for (const part of raw.split(';')) {
    const i = part.indexOf('=');
    if (i < 0) continue;
    if (part.slice(0, i).trim() === name) return part.slice(i + 1).trim();
  }
  return null;
}

function decodeCookieValue(raw) {
  if (raw == null || raw === '') return null;
  let text = String(raw);
  if (text.includes('%')) {
    try { text = decodeURIComponent(text); } catch { /* laat de ruwe tekst staan */ }
  }
  return text;
}

/** Geldige keuze of null (ontbrekend, andere versie, kapot, ouder dan 12 maanden of te ver in de toekomst). */
export function parseConsent(raw, now = new Date()) {
  if (!raw) return null;
  let c;
  try { c = JSON.parse(raw); } catch { return null; }
  if (!c || c.v !== CONSENT_VERSION || (c.choice !== 'granted' && c.choice !== 'denied')) return null;
  const t = Date.parse(c.date);
  if (!Number.isFinite(t) || now.getTime() - t > MAX_AGE_DAYS * 864e5 || t - now.getTime() > 864e5) return null;
  return c;
}

/**
 * Lees de opgeslagen keuze. Eerst localStorage, daarna de first-party cookie als de opslag leeg of ongeldig is.
 * @param {Storage} storage
 * @param {Date} [now]
 * @param {Document} [doc]
 */
export function readConsent(storage, now = new Date(), doc = null) {
  const fromStore = parseConsent(safeGet(storage), now);
  if (fromStore) return fromStore;
  if (!doc) return null;
  return parseConsent(decodeCookieValue(readCookieRaw(doc, CONSENT_COOKIE)), now);
}

/** SameSite=Lax, Secure, Path=/, Max-Age=365 dagen. De waarde is hetzelfde JSON als in localStorage. */
export function writeConsentCookie(doc, json) {
  if (!doc) return;
  const maxAge = MAX_AGE_DAYS * 86400;
  doc.cookie = `${CONSENT_COOKIE}=${encodeURIComponent(json)}; Max-Age=${maxAge}; Path=/; SameSite=Lax; Secure`;
}

export function saveConsent(storage, choice, now = new Date(), doc = null) {
  const c = { v: CONSENT_VERSION, choice, date: now.toISOString() };
  const json = JSON.stringify(c);
  try { storage.setItem(CONSENT_KEY, json); } catch { /* opslag geblokkeerd: keuze geldt via de cookie, of alleen deze pagina */ }
  writeConsentCookie(doc, json);
  return c;
}

/** Wis alle Google Analytics-cookies (_ga, _ga_<id>, _gid, _gat*) op dit domein en het hoofddomein. De keuze-cookie blijft. */
export function clearGaCookies(doc, hostname) {
  const names = String(doc.cookie || '').split(';').map((s) => s.split('=')[0].trim()).filter((n) => /^_g(a|id|at)/.test(n));
  const parts = hostname.split('.');
  const domains = ['', hostname];
  for (let i = 1; i < parts.length - 1; i++) domains.push(parts.slice(i).join('.'));
  for (const n of names) {
    for (const d of domains) {
      doc.cookie = `${n}=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/${d ? `; domain=.${d}` : ''}`;
    }
  }
  return names;
}

/** URL zonder querystring en hash: tools zetten invoer (zoals omzet) in de adresbalk; die gaat nooit naar Google. */
export function cleanUrl(href) {
  if (!href) return '';
  try { const u = new URL(href); return u.origin + u.pathname; } catch { return ''; }
}

/** Alleen korte, niet-persoonlijke waarden in events: strings (max 100 tekens), geen getallen of invoer. */
export function cleanParams(params = {}) {
  const out = {};
  for (const [k, v] of Object.entries(params)) if (typeof v === 'string' && v) out[k] = v.slice(0, 100);
  return out;
}

/** De vlag zelf blijft in de browser; alleen traffic_type gaat na toestemming mee naar GA. */
export const INTERN_KEY = 'bm_intern';

export function syncInternFlag(storage, href) {
  let v = null;
  try { v = new URL(href).searchParams.get('intern'); } catch { return; }
  try {
    if (v === '1') storage.setItem(INTERN_KEY, '1');
    else if (v === '0') storage.removeItem(INTERN_KEY);
  } catch { /* opslag geblokkeerd: geen markering */ }
}

export function isInternal(storage) {
  try { return storage.getItem(INTERN_KEY) === '1'; } catch { return false; }
}

const DENIED = { analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' };

/**
 * Toestemmingsbeheer. Afhankelijkheden worden meegegeven zodat het testbaar is zonder browser.
 * @param {{gaId:string, storage:Storage, doc:Document, win:object, hostname:string, load:(src:string)=>void, now?:()=>Date}} o
 */
export function createConsent({ gaId, storage, doc, win, hostname, load, now = () => new Date() }) {
  const enabled = GA_ID_RE.test(gaId || '');
  let loaded = false;
  let active = false;
  syncInternFlag(storage, win.location && win.location.href);

  function gtag() { (win.dataLayer = win.dataLayer || []).push(arguments); }

  /** Ontbrekende kopie aanvullen, zonder de datum te verversen. */
  function syncStores(rec) {
    if (!rec) return;
    const fromLs = parseConsent(safeGet(storage), now());
    const fromCk = doc ? parseConsent(decodeCookieValue(readCookieRaw(doc, CONSENT_COOKIE)), now()) : null;
    if (fromLs && !fromCk) writeConsentCookie(doc, JSON.stringify(fromLs));
    if (fromCk && !fromLs) {
      try { storage.setItem(CONSENT_KEY, JSON.stringify(fromCk)); } catch { /* alleen de cookie onthoudt de keuze */ }
    }
  }

  function start() {
    if (!enabled) return;
    win[`ga-disable-${gaId}`] = false;
    active = true;
    win.gtag = win.gtag || gtag;
    if (loaded) { gtag('consent', 'update', { analytics_storage: 'granted' }); return; }
    loaded = true;
    // Standaard denied (nooit al granted). Daarna pas de update, en dan pas gtag.js.
    gtag('consent', 'default', DENIED);
    gtag('set', 'ads_data_redaction', true);
    gtag('set', 'url_passthrough', false);
    gtag('consent', 'update', { analytics_storage: 'granted' });
    gtag('js', now());
    // Schone URL voor alle hits (ook latere events), nooit de invoer uit de querystring.
    const page = { page_location: cleanUrl(win.location && win.location.href), page_referrer: cleanUrl(doc.referrer) };
    gtag('set', page);
    gtag('config', gaId, {
      ...page,
      allow_google_signals: false,
      allow_ad_personalization_signals: false,
      cookie_expires: MAX_AGE_DAYS * 86400,
      cookie_flags: 'SameSite=Lax;Secure',
      ...(isInternal(storage) ? { traffic_type: 'internal' } : {}),
    });
    load(`https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(gaId)}`);
  }

  function stop() {
    active = false;
    if (enabled) win[`ga-disable-${gaId}`] = true;
    if (loaded) gtag('consent', 'update', { analytics_storage: 'denied' });
    clearGaCookies(doc, hostname);
  }

  return {
    enabled,
    get loaded() { return loaded; },
    get active() { return active; },
    /** Keuze van de bezoeker: 'granted', 'denied' of null (nog niet gekozen / verlopen). */
    choice() {
      if (!enabled) return null;
      const rec = readConsent(storage, now(), doc);
      syncStores(rec);
      return rec?.choice ?? null;
    },
    /** Bij het laden van een pagina: alleen starten als er een geldige toestemming is. True = muur tonen. */
    init() {
      if (!enabled) return false;
      const c = this.choice();
      if (c === 'granted') start();
      else clearGaCookies(doc, hostname);
      return c === null;
    },
    accept() { if (!enabled) return; saveConsent(storage, 'granted', now(), doc); start(); },
    reject() { if (!enabled) return; saveConsent(storage, 'denied', now(), doc); stop(); },
    /** Event naar GA, alleen na toestemming. */
    track(name, params) {
      if (!active) return false;
      gtag('event', name, cleanParams(params));
      return true;
    },
  };
}
