// Voorbeelddashboard op /dashboard-laten-maken/ en /en/small-business-dashboard/: wisselen van bedrijf en het bedrag per maand tonen. Er wordt niets verstuurd.
(function () {
  var D = document.getElementById("dashboard"); if (!D) return;
  var tabs = [].slice.call(D.querySelectorAll("[role=tab]")), gemeten = 0;
  function kies(t, focus) {
    tabs.forEach(function (x) { var aan = x === t; x.setAttribute("aria-selected", aan); x.tabIndex = aan ? 0 : -1; document.getElementById(x.getAttribute("aria-controls")).hidden = !aan; });
    if (focus) t.focus();
    if (!gemeten && window.ktStap) { gemeten = 1; window.ktStap("dashboard-voorbeeld"); }
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { kies(t); });
    t.addEventListener("keydown", function (e) { var s = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0; if (s) { e.preventDefault(); kies(tabs[(i + s + tabs.length) % tabs.length], true); } });
  });
  [].forEach.call(D.querySelectorAll(".db-g"), function (g) {
    var z = g.parentNode.querySelector(".db-z"), vast = z.textContent;
    function toon(e) { var li = e.target.closest("li"); if (!li) return; [].forEach.call(g.children, function (x) { x.classList.toggle("op", x === li); }); z.textContent = li.dataset.z; }
    function terug() { [].forEach.call(g.children, function (x) { x.classList.remove("op"); }); z.textContent = vast; }
    g.addEventListener("pointerover", toon); g.addEventListener("focusin", toon); g.addEventListener("click", toon);
    g.addEventListener("pointerleave", function (e) { if (e.pointerType === "mouse") terug(); }); g.addEventListener("focusout", terug);
  });
})();
