/* ToolMatch voorbeeld "next level" (x1): intro, woordanimatie, lichtkegel, rollende band, bouwtekening, horizontale projecten, cursor */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var stil = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fijn = matchMedia("(pointer: fine)").matches;
  var body = document.body;
  var esc = function (t) { return String(t).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  var klem = function (v, a, b) { return Math.max(a, Math.min(b, v)); };

  /* woorden in de kop los zetten */
  $$(".split").forEach(function (el) {
    var i = 0;
    (function loop(n) {
      Array.prototype.slice.call(n.childNodes).forEach(function (c) {
        if (c.nodeType === 3 && /^[.,!?:;]+$/.test(c.textContent) && c.previousSibling && c.previousSibling.nodeType === 1) {
          var ws = c.previousSibling.querySelectorAll(".w > span"), lw = ws[ws.length - 1];
          if (lw) { var pt = document.createElement("span"); pt.textContent = c.textContent; pt.style.color = getComputedStyle(el).color; lw.appendChild(pt); n.removeChild(c); return; }
        }
        if (c.nodeType === 3) {
          var f = document.createDocumentFragment();
          c.textContent.split(/(\s+)/).forEach(function (w) {
            if (!w) return;
            if (/^\s+$/.test(w)) { f.appendChild(document.createTextNode(" ")); return; }
            var o = document.createElement("span"), s = document.createElement("span");
            o.className = "w"; s.textContent = w; s.style.transitionDelay = (0.15 + i++ * 0.07) + "s";
            o.appendChild(s); f.appendChild(o);
          });
          n.replaceChild(f, c);
        } else if (c.nodeType === 1) loop(c);
      });
    })(el);
  });

  /* intro */
  var intro = $(".intro");
  function start() { body.classList.add("klaar"); }
  if (intro && !stil) {
    var tel = $(".i-tel", intro), t0 = performance.now(), duur = 1100;
    (function tik(t) {
      var p = klem((t - t0) / duur, 0, 1), e = 1 - Math.pow(1 - p, 3);
      tel.textContent = String(Math.round(e * 100)).padStart(2, "0");
      if (p < 1) requestAnimationFrame(tik);
      else { intro.classList.add("weg"); setTimeout(start, 350); setTimeout(function () { intro.remove(); }, 1400); }
    })(t0);
  } else { if (intro) intro.remove(); start(); }

  /* verschijnen */
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("zie"); io.unobserve(e.target); } });
  }, { threshold: 0.15 });
  $$(".rv").forEach(function (el) { el.style.transitionDelay = (el.getAttribute("data-d") || 0) + "ms"; io.observe(el); });

  /* licht of donker per sectie */
  var kleurEl = $$("[data-kleur]");
  function kleur() {
    var m = innerHeight / 2;
    for (var i = 0; i < kleurEl.length; i++) { var r = kleurEl[i].getBoundingClientRect(); if (r.top <= m && r.bottom > m) { body.classList.toggle("licht", kleurEl[i].hasAttribute("data-licht")); return; } }
  }

  /* lichtkegel in de hero */
  var hero = $(".hero");
  if (hero && fijn && !stil) hero.addEventListener("mousemove", function (e) {
    var r = hero.getBoundingClientRect();
    hero.style.setProperty("--mx", (e.clientX - r.left) + "px");
    hero.style.setProperty("--my", (e.clientY - r.top) + "px");
  });

  /* magnetische knoppen */
  if (fijn && !stil) $$(".mag").forEach(function (b) {
    b.addEventListener("mousemove", function (e) {
      var r = b.getBoundingClientRect(), x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2;
      b.style.transform = "translate(" + x * 0.28 + "px," + y * 0.38 + "px)";
    });
    b.addEventListener("mouseleave", function () { b.style.transform = ""; });
  });

  /* cursor */
  if (fijn && !stil) {
    var c1 = document.createElement("div"), c2 = document.createElement("div");
    c1.className = "cur"; c2.className = "cur-r"; body.appendChild(c1); body.appendChild(c2); body.classList.add("cursor");
    var mx = innerWidth / 2, my = innerHeight / 2, rx = mx, ry = my;
    addEventListener("mousemove", function (e) {
      mx = e.clientX; my = e.clientY; c1.style.transform = "translate(" + mx + "px," + my + "px)";
      var d = e.target.closest && e.target.closest("[data-cursor]"), k = e.target.closest && e.target.closest("a,button,label,input,textarea");
      c2.classList.toggle("groot", !!d); c2.textContent = d ? d.getAttribute("data-cursor") : "";
      c2.classList.toggle("knop", !d && !!k);
    });
    (function volg() { rx += (mx - rx) * 0.18; ry += (my - ry) * 0.18; c2.style.transform = "translate(" + rx + "px," + ry + "px)"; requestAnimationFrame(volg); })();
  }

  /* keuzes: bouwtekening, lijst, chips en teller */
  var namen = {}, kies = [];
  $$(".lijst [data-k]").forEach(function (b) { namen[b.getAttribute("data-k")] = $("b", b).textContent; });
  var telEl = $("header .tel"), keuze = $(".keuze"), chips = $(".chips");
  Object.keys(namen).forEach(function (k) {
    var b = document.createElement("button"); b.type = "button"; b.setAttribute("data-k", k); b.setAttribute("aria-pressed", "false"); b.textContent = namen[k];
    chips.appendChild(b);
  });
  function teken() {
    $$("[data-k]").forEach(function (el) {
      var aan = kies.indexOf(el.getAttribute("data-k")) > -1;
      el.classList.toggle("aan", aan);
      if (el.tagName === "BUTTON") el.setAttribute("aria-pressed", aan ? "true" : "false");
      if (el.parentNode && el.parentNode.tagName === "LI") el.parentNode.classList.toggle("aan", aan);
    });
    if (telEl) {
      telEl.textContent = kies.length; telEl.classList.toggle("aan", kies.length > 0);
      telEl.classList.remove("pop"); void telEl.offsetWidth; if (kies.length) telEl.classList.add("pop");
    }
    if (keuze) {
      keuze.classList.toggle("zie", kies.length > 0);
      $("span", keuze).textContent = kies.length ? kies.length + " gekozen: " + kies.map(function (k) { return namen[k]; }).join(", ") : "";
    }
  }
  function wissel(k) { var i = kies.indexOf(k); if (i > -1) kies.splice(i, 1); else kies.push(k); teken(); }
  document.addEventListener("click", function (e) {
    var el = e.target.closest("[data-k]");
    if (el && !el.closest(".mail")) { e.preventDefault(); wissel(el.getAttribute("data-k")); }
  });
  $$(".lijst [data-k], .punt").forEach(function (b) {
    var k = b.getAttribute("data-k"), deel = $('.deel[data-k="' + k + '"]');
    if (!deel) return;
    b.addEventListener("mouseenter", function () { deel.classList.add("licht"); });
    b.addEventListener("mouseleave", function () { deel.classList.remove("licht"); });
    b.addEventListener("focus", function () { deel.classList.add("licht"); });
    b.addEventListener("blur", function () { deel.classList.remove("licht"); });
  });
  var huis = $(".huis");
  if (huis) {
    $$("path", huis).forEach(function (p, i) { p.setAttribute("pathLength", "1"); p.style.transitionDelay = (i * 0.045) + "s"; });
    $$(".punt", huis).forEach(function (p, i) { var d = (0.9 + i * 0.08) + "s"; p.style.transitionDelay = d + "," + d + ",0s,0s"; });
    new IntersectionObserver(function (es, o) { es.forEach(function (e) { if (e.isIntersecting) { huis.classList.add("teken"); o.disconnect(); } }); }, { threshold: 0.3 }).observe(huis);
  }

  /* projecten: horizontaal scrollen, lichtbak */
  var pin = $(".pin"), spoor = $(".spoor"), balk = $(".balk i"), teller = $(".werk .teller");
  var kaarten = spoor ? $$("button", spoor) : [];
  var breed = function () { return innerWidth > 900 && !stil; };
  function maat() {
    if (!pin) return;
    if (breed()) pin.style.setProperty("--h", (spoor.scrollWidth - innerWidth + innerHeight + 80) + "px");
    else pin.style.removeProperty("--h");
  }
  addEventListener("resize", maat); addEventListener("load", maat); maat();
  var fotos = kaarten.map(function (b) { var im = $("img", b); return im ? im.src : ""; }), bak = $(".lichtbak"), cur = 0;
  function open(i) { cur = (i + fotos.length) % fotos.length; $("img", bak).src = fotos[cur]; $(".nr", bak).textContent = (cur + 1) + " / " + fotos.length; bak.classList.add("op"); bak.setAttribute("aria-hidden", "false"); $(".sluit", bak).focus(); }
  function dicht() { bak.classList.remove("op"); bak.setAttribute("aria-hidden", "true"); }
  kaarten.forEach(function (b) { b.addEventListener("click", function () { open(kaarten.indexOf(b)); }); });
  /* beeld van de klantsite dat niet meer laadt: het logo wordt de naam, een foto valt weg (nooit een leeg kader) */
  function kapot(im) {
    var logo = im.closest(".logo"), k = im.closest(".spoor button"), top = im.closest(".beeld"), i = kaarten.indexOf(k);
    if (logo) {
      var as = $("#assistent"), naam = (as && as.getAttribute("data-naam")) || im.alt || "";
      logo.className = "logo woord"; logo.innerHTML = '<span class="m">' + esc(naam.charAt(0).toUpperCase()) + "</span><b>" + esc(naam) + "</b>";
    } else if (i > -1) {
      kaarten.splice(i, 1); fotos.splice(i, 1); k.remove();
      if (!kaarten.length) { $(".werk").style.display = "none"; $$('a[href="#projecten"]').forEach(function (a) { a.style.display = "none"; }); pin = null; return; }
      kaarten.forEach(function (b, n) { b.setAttribute("aria-label", "Foto " + (n + 1) + " groot bekijken"); $(".nr", b).textContent = String(n + 1).padStart(2, "0"); });
      if (teller) teller.textContent = "01 / " + String(kaarten.length).padStart(2, "0");
      maat();
    } else if (top) { top.classList.add("leeg"); im.style.display = "none"; }
  }
  $$(".logo img, .spoor img, .hero .beeld img").forEach(function (im) {
    if (im.complete && !im.naturalWidth) kapot(im); else im.addEventListener("error", function () { kapot(im); });
  });
  if (bak) {
    $(".sluit", bak).addEventListener("click", dicht);
    $(".lv", bak).addEventListener("click", function () { open(cur - 1); });
    $(".lvv", bak).addEventListener("click", function () { open(cur + 1); });
    bak.addEventListener("click", function (e) { if (e.target === bak) dicht(); });
    addEventListener("keydown", function (e) { if (!bak.classList.contains("op")) return; if (e.key === "Escape") dicht(); if (e.key === "ArrowLeft") open(cur - 1); if (e.key === "ArrowRight") open(cur + 1); });
  }

  /* alles wat met scrollen meebeweegt */
  var rollen = $$(".rol"), rolX = rollen.map(function () { return 0; }), vorigY = scrollY, snel = 0, richting = 1;
  var vorigDh = -1, demo = $(".demo"), header = $("header.nav"), beeld = $(".hero .beeld"), stappen = $$(".stappen li"), slot = $(".slot .groot");
  rollen.forEach(function (r) { r.innerHTML += r.innerHTML; });
  function frame() {
    var y = scrollY, dy = y - vorigY; vorigY = y;
    if (dy) richting = dy > 0 ? 1 : -1;
    snel += (Math.abs(dy) - snel) * 0.1;
    var dh = demo ? demo.offsetHeight : 0; if (dh !== vorigDh) { vorigDh = dh; document.documentElement.style.setProperty("--dh", dh + "px"); }
    if (header) { header.style.top = Math.max(0, dh - y) + "px"; header.classList.toggle("vast", y > 40); if (Math.abs(dy) > 2) header.classList.toggle("verstop", dy > 0 && y > 500); }
    if (!stil) {
      if (beeld && y < innerHeight * 1.2) beeld.style.transform = "translate3d(0," + (y * 0.28) + "px,0)";
      rollen.forEach(function (r, i) {
        var w = r.scrollWidth / 2, v = (0.6 + snel * 0.25) * richting * (i % 2 ? -1 : 1);
        rolX[i] = (rolX[i] - v) % w; if (rolX[i] > 0) rolX[i] -= w;
        r.style.transform = "translate3d(" + rolX[i] + "px,0,0)";
      });
      if (pin && breed()) {
        var r = pin.getBoundingClientRect(), loop = pin.offsetHeight - innerHeight, p = klem(-r.top / loop, 0, 1);
        var afstand = spoor.scrollWidth - innerWidth + 48;
        spoor.style.transform = "translate3d(" + (-p * afstand) + "px,0,0)";
        if (balk) balk.parentNode.style.setProperty("--p", p.toFixed(4));
        kaarten.forEach(function (b) {
          var q = b.getBoundingClientRect(), m = (q.left + q.width / 2 - innerWidth / 2) / innerWidth;
          var im = b.firstElementChild; if (im) im.style.transform = "translate3d(" + (m * -9) + "%,0,0)";
        });
        if (teller) teller.textContent = String(Math.min(kaarten.length, 1 + Math.floor(p * kaarten.length * 0.999))).padStart(2, "0") + " / " + String(kaarten.length).padStart(2, "0");
      }
      if (slot) { var s = slot.getBoundingClientRect(), t = klem(1 - (s.top - innerHeight * 0.2) / innerHeight, 0, 1); slot.style.setProperty("--s", (0.72 + 0.28 * t).toFixed(3)); }
    }
    kleur();
    stappen.forEach(function (li) { li.classList.toggle("aan", li.getBoundingClientRect().top < innerHeight * 0.62); });
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  /* aanvraag */
  var form = $(".aanvraag form"), kaart = $(".aanvraag .kaart"), brief = $(".brief");
  var sch = $("#sch"), out = sch && $("output[for=sch]");
  function schuif() { var p = (sch.value - sch.min) / (sch.max - sch.min) * 100; sch.style.setProperty("--v", p + "%"); var v = +sch.value; out.textContent = (v >= 10000 ? v.toLocaleString("nl-NL") : String(v)) + (sch.getAttribute("data-suf") || ""); }
  if (sch) { sch.addEventListener("input", schuif); schuif(); }
  if (form) form.addEventListener("submit", function (e) {
    e.preventDefault();
    var naam = form.naam.value.trim(), mail = form.mail.value.trim(), fout = $(".fout", form);
    var msg = !kies.length ? "Kies eerst wat je nodig hebt." : !naam ? "Vul je naam in." : !/^\S+@\S+\.\S+$/.test(mail) ? "Vul een geldig e-mailadres in." : "";
    fout.hidden = !msg; fout.textContent = msg; if (msg) return;
    var soort = (form.querySelector("input[name=soort]:checked") || {}).value || "";
    var lijst = kies.map(function (k) { return namen[k]; });
    $(".mail", brief).innerHTML = "<h4>Nieuwe aanvraag: " + esc(lijst.join(", ").toLowerCase()) + "</h4><dl>" +
      "<div><dt>Van</dt><dd>" + esc(naam) + " (" + esc(mail) + ")</dd></div>" +
      "<div><dt>Nodig</dt><dd>" + esc(lijst.join(", ")) + "</dd></div>" +
      "<div><dt>" + esc($("legend", form.querySelector(".rij").closest("fieldset")).textContent.replace("?", "")) + "</dt><dd>" + esc(soort) + "</dd></div>" +
      (sch ? "<div><dt>" + esc($("label[for=sch]").firstChild.textContent.trim()) + "</dt><dd>" + esc(out.textContent) + "</dd></div>" : "") +
      (form.extra.value.trim() ? "<div><dt>Opmerking</dt><dd>" + esc(form.extra.value.trim()) + "</dd></div>" : "") + "</dl>";
    kaart.classList.add("vlieg");
    setTimeout(function () { kaart.hidden = true; brief.hidden = false; void brief.offsetWidth; brief.classList.add("zie"); brief.focus({ preventScroll: true }); }, stil ? 0 : 650);
  });
  if (brief) $(".link", brief).addEventListener("click", function () {
    brief.classList.remove("zie"); brief.hidden = true; kaart.hidden = false; void kaart.offsetWidth; kaart.classList.remove("vlieg");
  });
  teken();
})();
