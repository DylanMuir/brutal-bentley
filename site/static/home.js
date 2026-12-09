/* Home page: pick a fresh random selection from the richest pages on every visit. */
(function () {
  var pool = window.SITE && window.SITE.data ? window.SITE.data("home-pool") : null;
  if (!pool) return;
  function shuffle(a) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
  }
  document.querySelectorAll(".cards[data-pool]").forEach(function (el) {
    var items = shuffle(pool[el.dataset.pool] || []).slice(0, parseInt(el.dataset.count || "4", 10));
    // Building numbers use the face of Curtin's building signs (class bnum).
    var bn = el.dataset.pool === "buildings" ? " bnum" : "";
    el.innerHTML = items.map(function (c) {
      var t = pool.tints[c.tint] || pool.tints.services;
      var style = "--tint-dark:" + t[0] + ";--tint-light:" + t[1];
      var visual = c.img
        ? '<div class="img duo"><img src="' + esc(c.img) + '" alt="" loading="lazy"></div>'
        : '<div class="noimg"><span class="' + (c.num ? bn.trim() : "") + '">' + esc(c.num || c.title.charAt(0)) + "</span></div>";
      return '<a class="card" style="' + style + '" href="' + esc(c.href) + '">' + visual +
        (c.num ? '<span class="n' + bn + '">' + esc(c.num) + "</span>" : "") +
        "<h3>" + esc(c.title) + "</h3>" +
        (c.meta ? '<p class="meta">' + c.meta + "</p>" : "") +
        '<p class="blurb">' + esc(c.blurb) + "</p></a>";
    }).join("");
  });
})();
