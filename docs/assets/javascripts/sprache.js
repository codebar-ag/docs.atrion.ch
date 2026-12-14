// Sprachumschalter: öffnet dieselbe Seite in der anderen Sprache statt deren Startseite.
// Die Pfade sind in allen Sprachen gleich; nur der Präfix (/, /en/, /fr/, /it/) wechselt.
(function () {
  var praefix = { de: "/", en: "/en/", fr: "/fr/", it: "/it/" };
  function relativ() {
    var pfad = location.pathname;
    var eigene = praefix[document.documentElement.lang] || "/";
    return pfad.indexOf(eigene) === 0 ? pfad.slice(eigene.length) : pfad.replace(/^\//, "");
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest(".md-select a[hreflang]");
    if (!a || !praefix[a.getAttribute("hreflang")]) return;
    e.preventDefault();
    e.stopPropagation();
    location.href = praefix[a.getAttribute("hreflang")] + relativ() + location.hash;
  }, true);
})();
