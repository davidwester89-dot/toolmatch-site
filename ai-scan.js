/* AI-scan: bundelt de vragenlijst tot één tekst in het veld taak; app.js verstuurt het formulier. */
(function () {
  var f = document.getElementById("form"); if (!f) return;
  var en = document.documentElement.lang === "en";
  var KOP = en
    ? {bezigheid: "Business", mensen: "People", site: "Website", waarde: "Value of an hour", nooit: "Keep doing ourselves", keer: "x a week", min: "min each", taak: "Task"}
    : {bezigheid: "Bedrijf doet", mensen: "Mensen", site: "Website", waarde: "Waarde van een uur", nooit: "Blijven we zelf doen", keer: "x per week", min: "min per keer", taak: "Taak"};
  f.addEventListener("formdata", function (e) {
    var d = e.formData, r = [], pak = function (k) { var v = String(d.get(k) || "").trim(); d.delete(k); return v; };
    ["bezigheid", "mensen"].forEach(function (k) { var v = pak(k); if (v) r.push(KOP[k] + ": " + v); });
    [1, 2, 3].forEach(function (i) {
      var t = pak("t" + i), k = pak("k" + i), m = pak("m" + i);
      if (t) r.push(KOP.taak + " " + i + ": " + t + " (" + (k || "?") + " " + KOP.keer + ", " + (m || "?") + " " + KOP.min + ")");
    });
    ["site", "waarde", "nooit"].forEach(function (k) { var v = pak(k); if (v) r.push(KOP[k] + ": " + v); });
    d.set("taak", r.join("\n"));
  });
  // Naar het eerste veld dat nog mist
  f.addEventListener("submit", function () { if (!f.checkValidity()) { var x = f.querySelector("input:invalid,select:invalid,textarea:invalid"); if (x) x.focus(); } });
  var gestart = false;
  f.addEventListener("input", function () { if (gestart) return; gestart = true; if (window.ktStap) window.ktStap("aiscan-start"); });
})();
