/* Interactieve voorbeeldsites koude mail (batch 12+, 31-12-2026). Werkt op de opbouw van voorbeelden12.py. Er wordt niets verstuurd: de aanvraag toont hoe hij bij het bedrijf binnenkomt. */
(function () {
  var $ = function (s, o) { return (o || document).querySelector(s); }, $$ = function (s, o) { return [].slice.call((o || document).querySelectorAll(s)); };
  var stil = matchMedia('(prefers-reduced-motion:reduce)').matches, gekozen = {};
  var naamVan = {}; $$('.kaarten .kaart').forEach(function (k) { naamVan[k.dataset.k] = $('h3', k).textContent; });
  /* verschijnen */
  if ('IntersectionObserver' in window && !stil) {
    var io = new IntersectionObserver(function (e) { e.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('zie'); io.unobserve(x.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    $$('.rv').forEach(function (el, i) { el.style.transitionDelay = (el.dataset.d || 0) + 'ms'; io.observe(el); });
  } else $$('.rv').forEach(function (el) { el.classList.add('zie'); });
  /* hero: foto zoomt mee met scrollen, of de fotokaart kantelt mee met de muis */
  var hb = $('.hero .beeld img'), hero = $('.hero');
  function zoom() { if (hb && !stil) { var t = Math.min(1, Math.max(0, scrollY / (hero.offsetHeight || 1))); hb.style.setProperty('--z', (1.04 + t * .12).toFixed(4)); } }
  var fk = $('.hero.smal .foto img');
  if (fk && !stil) hero.addEventListener('mousemove', function (e) { var r = hero.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5; fk.style.setProperty('--ry', (x * 14 - 4).toFixed(2) + 'deg'); fk.style.setProperty('--rx', (-y * 10 + 2).toFixed(2) + 'deg'); });
  /* diensten kiezen */
  var tel = $('.nav .tel'), keuze = $('.keuze');
  function toon() {
    var l = Object.keys(naamVan).filter(function (k) { return gekozen[k]; });
    $$('.kaarten .kaart').forEach(function (k) { var a = !!gekozen[k.dataset.k], b = $('.voeg', k); k.classList.toggle('aan', a); b.setAttribute('aria-pressed', a); b.textContent = a ? '✓ Op je lijst' : '+ Op mijn lijst'; });
    $$('.chips input').forEach(function (i) { i.checked = !!gekozen[i.value]; });
    if (tel) { tel.hidden = !l.length; tel.textContent = l.length; }
    if (keuze) { keuze.classList.toggle('zie', !!l.length); $('span', keuze).textContent = l.length + ' gekozen: ' + l.map(function (k) { return naamVan[k]; }).join(', '); }
  }
  function wissel(k, aan) { gekozen[k] = aan == null ? !gekozen[k] : aan; toon(); }
  $$('.kaarten .kaart').forEach(function (k) {
    k.addEventListener('click', function () { wissel(k.dataset.k); });
    k.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); wissel(k.dataset.k); } });
  });
  var chips = $('.chips');
  if (chips) Object.keys(naamVan).forEach(function (k) { var l = document.createElement('label'), i = document.createElement('input'), s = document.createElement('span'); i.type = 'checkbox'; i.value = k; s.textContent = naamVan[k]; l.appendChild(i); l.appendChild(s); i.addEventListener('change', function () { wissel(k, i.checked); }); chips.appendChild(l); });
  toon();
  /* projecten: schuiven, slepen en groot bekijken */
  var strook = $('.strook');
  if (strook) {
    var stap = function () { var b = $('button', strook); return b ? b.offsetWidth + 18 : 400; };
    var v = $('.pijlen .vorige'), n = $('.pijlen .volgende');
    if (v) v.addEventListener('click', function () { strook.scrollBy({ left: -stap(), behavior: stil ? 'auto' : 'smooth' }); });
    if (n) n.addEventListener('click', function () { strook.scrollBy({ left: stap(), behavior: stil ? 'auto' : 'smooth' }); });
    var sx = 0, sl = 0, sleept = false, bewogen = 0;
    strook.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; sleept = true; bewogen = 0; sx = e.clientX; sl = strook.scrollLeft; strook.style.scrollSnapType = 'none'; });
    addEventListener('pointermove', function (e) { if (!sleept) return; bewogen = Math.max(bewogen, Math.abs(e.clientX - sx)); strook.scrollLeft = sl - (e.clientX - sx); });
    addEventListener('pointerup', function () { if (!sleept) return; sleept = false; strook.style.scrollSnapType = ''; });
    var fotos = $$('button', strook).map(function (b) { return $('img', b).src; }), bak = $('.lichtbak'), cur = 0;
    function open(i) { cur = (i + fotos.length) % fotos.length; $('img', bak).src = fotos[cur]; $('.nr', bak).textContent = (cur + 1) + ' / ' + fotos.length; bak.hidden = false; $('.sluit', bak).focus(); }
    $$('button', strook).forEach(function (b, i) { b.addEventListener('click', function (e) { if (bewogen > 6) { e.preventDefault(); return; } open(i); }); });
    if (bak) {
      $('.sluit', bak).addEventListener('click', function () { bak.hidden = true; });
      $('.lv', bak).addEventListener('click', function () { open(cur - 1); });
      $('.lvv', bak).addEventListener('click', function () { open(cur + 1); });
      bak.addEventListener('click', function (e) { if (e.target === bak) bak.hidden = true; });
      addEventListener('keydown', function (e) { if (bak.hidden) return; if (e.key === 'Escape') bak.hidden = true; if (e.key === 'ArrowLeft') open(cur - 1); if (e.key === 'ArrowRight') open(cur + 1); });
    }
  }
  /* werkwijze: de lijn loopt vol tijdens het scrollen */
  var lijn = $('.lijn'), stappen = $$('.stappen li');
  function vul() { if (!lijn) return; var r = lijn.getBoundingClientRect(), t = stil ? 1 : Math.min(1, Math.max(0, (innerHeight * .9 - r.top) / (innerHeight * .55))); lijn.style.setProperty('--p', (1 - t).toFixed(3)); stappen.forEach(function (li, i) { li.classList.toggle('aan', t >= i / stappen.length + .05 || innerWidth < 900); }); }
  /* aanvraag */
  var sch = $('#sch'), uit = $('.schuif output');
  function nl(v) { v = +v; return v >= 10000 ? v.toLocaleString('nl-NL') : String(v); }
  if (sch) { var z = function () { uit.textContent = nl(sch.value) + (sch.dataset.suf || ''); sch.style.setProperty('--v', (sch.value - sch.min) / (sch.max - sch.min)); }; sch.addEventListener('input', z); z(); }
  var form = $('#aanvraag form'), brief = $('.brief'), fout = $('.fout');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var l = Object.keys(naamVan).filter(function (k) { return gekozen[k]; }), nm = form.naam.value.trim(), m = form.mail.value.trim();
    var f = !l.length ? 'Kies eerst wat je nodig hebt.' : !nm ? 'Vul je naam in.' : !/^\S+@\S+\.\S+$/.test(m) ? 'Vul een geldig e-mailadres in.' : '';
    fout.hidden = !f; fout.textContent = f; if (f) return;
    var rg = $('.rij input:checked', form), lg = $('.rij', form) && $('legend', $('.rij', form).parentNode);
    var r = [['Van', nm + ' (' + m + ')'], ['Nodig', l.map(function (k) { return naamVan[k]; }).join(', ')]];
    if (rg && lg) r.push([lg.textContent.replace(/\?$/, ''), rg.value]);
    if (sch) r.push([$('.schuif label').firstChild.textContent.trim(), nl(sch.value) + (sch.dataset.suf || '')]);
    if (form.extra.value.trim()) r.push(['Opmerking', form.extra.value.trim()]);
    var d = $('.mail'); d.textContent = '';
    var h = document.createElement('p'); h.className = 'ond'; h.textContent = 'Nieuwe aanvraag: ' + l.map(function (k) { return naamVan[k].toLowerCase(); }).join(', '); d.appendChild(h);
    r.forEach(function (x) { var p = document.createElement('p'), b = document.createElement('b'); b.textContent = x[0]; p.appendChild(b); p.appendChild(document.createTextNode(x[1])); d.appendChild(p); });
    form.hidden = true; brief.hidden = false; brief.focus({ preventScroll: true }); $('#aanvraag').scrollIntoView({ behavior: stil ? 'auto' : 'smooth' });
  });
  if (brief) $('.link', brief).addEventListener('click', function () { brief.hidden = true; form.hidden = false; });
  var plan = 0; function lus() { plan = 0; zoom(); vul(); }
  addEventListener('scroll', function () { if (!plan) plan = requestAnimationFrame(lus); }, { passive: true });
  addEventListener('resize', lus); lus();
})();
