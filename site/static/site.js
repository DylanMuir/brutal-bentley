/* Page settings written by the build (site/build.py) as JSON, so the pages need no inline script and
   the Content-Security-Policy in _headers can forbid it. Loaded in <head>, before every other script. */
(function () {
  var el = document.getElementById("site-config");
  try { window.SITE = el ? JSON.parse(el.textContent) : {}; } catch (e) { window.SITE = {}; }
  /* Other JSON blocks on the page, by id: window.SITE.data("tour-items"). */
  window.SITE.data = function (id) {
    var b = document.getElementById(id);
    try { return b ? JSON.parse(b.textContent) : null; } catch (e) { return null; }
  };
})();
