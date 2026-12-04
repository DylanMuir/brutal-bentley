/* Campus map (home page, full-screen map) and the small location maps on tour pages. */
(function () {
  if (!window.L) return;
  var ROOT = (window.SITE && window.SITE.root) || "";
  var TILE = "https://tile.openstreetmap.org/{z}/{x}/{y}.png";
  var ATTR = '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>';
  var ACCENT = "#c2431f", INK = "#111", OTHER = "#b9b4aa";
  var dataPromise = null;

  function data() {
    if (!dataPromise) dataPromise = fetch(ROOT + "assets/map-data.json").then(function (r) { return r.json(); });
    return dataPromise;
  }

  function base(el, opts) {
    var map = L.map(el, Object.assign({ zoomSnap: 0.25, scrollWheelZoom: false, maxZoom: 19 }, opts || {}));
    L.tileLayer(TILE, { maxZoom: 19, attribution: ATTR }).addTo(map);
    map.on("focus click", function () { map.scrollWheelZoom.enable(); });
    map.on("blur mouseout", function () { map.scrollWheelZoom.disable(); });
    return map;
  }

  function go(href) { window.location.href = ROOT + href; }

  function campusMap(el) {
    var map = base(el, { scrollWheelZoom: el.classList.contains("full") });
    // Frame the main campus (Technology Park sits off to the east).
    map.fitBounds(L.latLngBounds([-32.0095, 115.8850], [-31.9990, 115.8990]));
    data().then(function (d) {
      var group = L.featureGroup().addTo(map);
      d.footprints.forEach(function (f) {
        var b = f.n && d.buildings[f.n];
        var poly = L.polygon(f.c, {
          color: b ? INK : OTHER, weight: 1, fillColor: b ? INK : OTHER,
          fillOpacity: b ? 0.82 : 0.5, interactive: !!b
        }).addTo(group);
        if (b) {
          poly.bindTooltip("<small>Building " + f.n + "</small>" + escapeHtml(b.name), { className: "map-tip", sticky: true, direction: "top", offset: [0, -8] });
          poly.on("mouseover", function () { poly.setStyle({ fillColor: ACCENT, color: ACCENT }); });
          poly.on("mouseout", function () { poly.setStyle({ fillColor: INK, color: INK }); });
          poly.on("click", function () { go(b.href); });
        }
      });
      // Number labels at building centres once zoomed in.
      var labels = L.layerGroup();
      Object.keys(d.buildings).forEach(function (n) {
        var b = d.buildings[n];
        if (b.lat == null) return;
        L.tooltip({ permanent: true, direction: "center", className: "num-label", interactive: false })
          .setLatLng([b.lat, b.lon]).setContent(n).addTo(labels);
      });
      function toggleLabels() { if (map.getZoom() >= 17.5) labels.addTo(map); else labels.remove(); }
      map.on("zoomend", toggleLabels);
      d.artworks.forEach(function (a) {
        var m = L.circleMarker([a.lat, a.lon], {
          radius: 7, color: "#fff", weight: 2, fillColor: a.status === "current" ? ACCENT : "#8a7a70", fillOpacity: 1
        }).addTo(map);
        m.bindTooltip("<small>" + escapeHtml((a.type || "artwork") + (a.artist && a.type !== "garden" ? ", " + a.artist : "")) + "</small>" + escapeHtml(a.title),
          { className: "map-tip", direction: "top", offset: [0, -8] });
        m.on("click", function () { go(a.href); });
      });
      if (d.bounds) map.fitBounds(d.bounds, { padding: [20, 20] });
      toggleLabels();
    });
  }

  function miniMap(el) {
    var lat = parseFloat(el.dataset.lat), lon = parseFloat(el.dataset.lon);
    var map = base(el, { zoomControl: true });
    map.setView([lat, lon], 17.5);
    data().then(function (d) {
      var num = el.dataset.num;
      d.footprints.forEach(function (f) {
        var mine = num && f.n === num;
        var b = f.n && d.buildings[f.n];
        var poly = L.polygon(f.c, {
          color: mine ? ACCENT : (b ? INK : OTHER), weight: 1,
          fillColor: mine ? ACCENT : (b ? INK : OTHER), fillOpacity: mine ? 0.95 : 0.45, interactive: !!b && !mine
        }).addTo(map);
        if (b && !mine) {
          poly.bindTooltip("<small>Building " + f.n + "</small>" + escapeHtml(b.name), { className: "map-tip", sticky: true });
          poly.on("click", function () { go(b.href); });
        }
      });
      d.artworks.forEach(function (a) {
        var mine = el.dataset.art === a.id;
        var m = L.circleMarker([a.lat, a.lon], { radius: mine ? 10 : 6, color: "#fff", weight: 2, fillColor: mine ? ACCENT : INK, fillOpacity: 1 }).addTo(map);
        m.bindTooltip(escapeHtml(a.title), { className: "map-tip", direction: "top" });
        if (!mine) m.on("click", function () { go(a.href); });
      });
    });
  }

  function escapeHtml(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
  }

  document.querySelectorAll(".campus-map").forEach(campusMap);
  document.querySelectorAll(".minimap").forEach(miniMap);
})();
