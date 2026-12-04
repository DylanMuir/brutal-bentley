/* Campus map (home page, full-screen map) and the small location maps on tour pages.
   On touch screens a tap opens a label with an "Open" button instead of leaving the
   map at once, and maps embedded in a page do not grab one-finger scrolling. */
(function () {
  if (!window.L) return;
  var ROOT = (window.SITE && window.SITE.root) || "";
  var TILE = "https://tile.openstreetmap.org/{z}/{x}/{y}.png";
  var ATTR = '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>';
  var ACCENT = "#c2431f", INK = "#111", OTHER = "#b9b4aa";
  var TOUCH = window.matchMedia && window.matchMedia("(hover: none), (pointer: coarse)").matches;
  var dataPromise = null;

  function data() {
    if (!dataPromise) dataPromise = fetch(ROOT + "assets/map-data.json?v=" + ((window.SITE && window.SITE.v) || "")).then(function (r) { return r.json(); });
    return dataPromise;
  }

  function base(el, opts, embedded) {
    var o = Object.assign({ zoomSnap: 0.25, scrollWheelZoom: false, maxZoom: 19 }, opts || {});
    // A map inside a scrolling page must not trap the thumb: pan with two fingers only.
    if (embedded && TOUCH) o.dragging = false;
    var map = L.map(el, o);
    L.tileLayer(TILE, { maxZoom: 19, attribution: ATTR }).addTo(map);
    if (!TOUCH) {
      map.on("focus click", function () { map.scrollWheelZoom.enable(); });
      map.on("blur mouseout", function () { map.scrollWheelZoom.disable(); });
    }
    if (embedded && TOUCH) twoFingerPan(map, el);
    return map;
  }

  // Leaflet has no two-finger-pan mode, so enable dragging only while two fingers are down.
  function twoFingerPan(map, el) {
    el.addEventListener("touchstart", function (e) {
      if (e.touches.length >= 2) map.dragging.enable();
    }, { passive: true });
    el.addEventListener("touchend", function (e) {
      if (e.touches.length === 0) map.dragging.disable();
    }, { passive: true });
  }

  function go(href) { window.location.href = ROOT + href; }

  // Desktop: hover label, click opens. Touch: tap shows a popup with an Open button.
  function link(layer, label, sub, href) {
    if (TOUCH) {
      layer.bindPopup('<div class="map-pop"><small>' + escapeHtml(sub) + "</small><b>" + escapeHtml(label) +
        '</b><a class="btn" href="' + ROOT + href + '">Open the tour</a></div>', { closeButton: true, autoPanPadding: [20, 20] });
    } else {
      layer.bindTooltip("<small>" + escapeHtml(sub) + "</small>" + escapeHtml(label), { className: "map-tip", sticky: true, direction: "top", offset: [0, -8] });
      layer.on("click", function () { go(href); });
    }
  }

  function campusMap(el) {
    var full = el.classList.contains("full");
    var map = base(el, { scrollWheelZoom: full && !TOUCH }, !full);
    // Frame the Bentley campus (Technology Park sits off to the east).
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
          link(poly, b.name, "Building " + f.n, b.href);
          if (!TOUCH) {
            poly.on("mouseover", function () { poly.setStyle({ fillColor: ACCENT, color: ACCENT }); });
            poly.on("mouseout", function () { poly.setStyle({ fillColor: INK, color: INK }); });
          }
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
          radius: TOUCH ? 9 : 7, color: "#fff", weight: 2, fillColor: a.status === "current" ? ACCENT : "#8a7a70", fillOpacity: 1
        }).addTo(map);
        link(m, a.title, (a.type || "artwork") + (a.artist && a.type !== "garden" ? ", " + a.artist : ""), a.href);
      });
      if (d.bounds) map.fitBounds(d.bounds, { padding: [20, 20] });
      toggleLabels();
      if (full) locator(map, el, d);
    });
    if (!full && TOUCH) {
      var hint = document.createElement("div");
      hint.className = "map-overlay";
      hint.innerHTML = '<a class="btn" href="' + ROOT + 'map/index.html">Open the full map</a>';
      el.appendChild(hint);
    }
  }

  // "Near me": your position on the map and the closest buildings and artworks.
  function locator(map, el, d) {
    if (!navigator.geolocation) return;
    var box = document.createElement("div");
    box.className = "locate-btn";
    box.innerHTML = '<button type="button">Near me</button>';
    el.appendChild(box);
    L.DomEvent.disableClickPropagation(box);
    var btn = box.querySelector("button");
    var panel = null, dot = null, ring = null, watch = null, first = true;

    var places = [];
    Object.keys(d.buildings).forEach(function (n) {
      var b = d.buildings[n];
      if (b.lat != null) places.push({ lat: b.lat, lon: b.lon, t: b.name, s: "Building " + n, href: b.href });
    });
    d.artworks.forEach(function (a) { places.push({ lat: a.lat, lon: a.lon, t: a.title, s: a.type === "garden" ? "Garden" : "Artwork", href: a.href }); });

    function metres(a1, o1, a2, o2) {
      var R = 6371000, r = Math.PI / 180, dp = (a2 - a1) * r, dl = (o2 - o1) * r;
      var h = Math.sin(dp / 2) * Math.sin(dp / 2) + Math.cos(a1 * r) * Math.cos(a2 * r) * Math.sin(dl / 2) * Math.sin(dl / 2);
      return 2 * R * Math.asin(Math.sqrt(h));
    }
    function fmt(m) { return m < 1000 ? Math.round(m / 5) * 5 + " m" : (m / 1000).toFixed(1) + " km"; }

    function update(pos) {
      var ll = [pos.coords.latitude, pos.coords.longitude];
      if (!dot) {
        dot = L.marker(ll, { icon: L.divIcon({ className: "", html: '<div class="me-dot"></div>', iconSize: [18, 18] }), interactive: false, zIndexOffset: 1000 }).addTo(map);
        ring = L.circle(ll, { radius: pos.coords.accuracy, color: "#2a6fdb", weight: 1, fillOpacity: 0.08, interactive: false }).addTo(map);
      } else { dot.setLatLng(ll); ring.setLatLng(ll).setRadius(pos.coords.accuracy); }
      var near = places.map(function (p) { return Object.assign({ d: metres(ll[0], ll[1], p.lat, p.lon) }, p); })
        .sort(function (a, b) { return a.d - b.d; }).slice(0, 6);
      if (first) {
        first = false;
        if (near[0].d < 3000) map.setView(ll, 18); else map.panTo(ll);
      }
      if (!panel) {
        panel = document.createElement("div");
        panel.className = "near-panel";
        el.appendChild(panel);
        L.DomEvent.disableClickPropagation(panel);
        L.DomEvent.disableScrollPropagation(panel);
      }
      var far = near[0].d > 3000;
      panel.innerHTML = '<h3>' + (far ? "You are off campus. Closest:" : "Closest to you") + ' <button type="button" aria-label="Hide list">&times;</button></h3><ol>' +
        near.map(function (p) {
          return '<li><a href="' + ROOT + p.href + '"><span class="t"><small>' + escapeHtml(p.s) + "</small>" + escapeHtml(p.t) +
            '</span><span class="d">' + fmt(p.d) + "</span></a></li>";
        }).join("") + "</ol>";
      panel.querySelector("h3 button").onclick = function () { panel.hidden = true; };
    }

    function start() {
      btn.classList.add("on");
      btn.textContent = "Finding you...";
      watch = navigator.geolocation.watchPosition(function (pos) {
        btn.textContent = "Near me";
        if (panel) panel.hidden = false;
        update(pos);
      }, function () {
        btn.classList.remove("on");
        btn.textContent = "Location unavailable";
        watch = null;
      }, { enableHighAccuracy: true, maximumAge: 10000, timeout: 20000 });
    }
    btn.addEventListener("click", function () {
      if (watch === null) start();
      else if (panel) { panel.hidden = !panel.hidden; if (dot) map.setView(dot.getLatLng(), Math.max(map.getZoom(), 18)); }
    });
    if (location.hash === "#locate") start();
    window.addEventListener("hashchange", function () { if (location.hash === "#locate" && watch === null) start(); });
  }

  function miniMap(el) {
    var lat = parseFloat(el.dataset.lat), lon = parseFloat(el.dataset.lon);
    var map = base(el, { zoomControl: true }, true);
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
        if (b && !mine) link(poly, b.name, "Building " + f.n, b.href);
      });
      d.artworks.forEach(function (a) {
        var mine = el.dataset.art === a.id;
        var m = L.circleMarker([a.lat, a.lon], { radius: mine ? 10 : (TOUCH ? 8 : 6), color: "#fff", weight: 2, fillColor: mine ? ACCENT : INK, fillOpacity: 1, interactive: !mine }).addTo(map);
        if (!mine) link(m, a.title, a.type === "garden" ? "Garden" : "Artwork", a.href);
      });
    });
  }

  function escapeHtml(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
  }

  document.querySelectorAll(".campus-map").forEach(campusMap);
  document.querySelectorAll(".minimap").forEach(miniMap);
})();
