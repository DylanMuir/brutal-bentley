/* "Add a photo" on tour pages.
   Reads the photo's GPS position (EXIF) in the browser to tell the visitor
   whether it looks right, then sends it to the review queue. The server repeats
   the location check on the original file; nothing here is trusted. */
(function () {
  var sec = document.querySelector(".upload");
  if (!sec) return;
  var form = sec.querySelector("form");
  var preview = sec.querySelector(".upload-preview");
  var fields = sec.querySelector(".upload-fields");
  var geoEl = sec.querySelector(".upload-geo");
  var statusEl = sec.querySelector(".upload-status");
  var endpoint = window.SITE && window.SITE.uploadEndpoint;
  var lat = parseFloat(sec.dataset.lat), lon = parseFloat(sec.dataset.lon), radius = parseFloat(sec.dataset.radius);
  var file = null, exifPos = null, devicePos = null;

  if (!endpoint) {
    statusEl.textContent = "Photo submissions are not open yet. You can still check a photo's location here.";
  } else {
    showApproved();
  }

  // Photos sent in by visitors and approved, shown above the upload form.
  function showApproved() {
    var box = document.querySelector(".visitor-photos");
    if (!box) return;
    var base = endpoint.replace(/\/$/, "");
    fetch(base + "/photos?kind=" + encodeURIComponent(sec.dataset.kind) + "&subject=" + encodeURIComponent(sec.dataset.id))
      .then(function (r) { return r.ok ? r.json() : { photos: [] }; })
      .then(function (d) {
        if (!d.photos || !d.photos.length) return;
        box.querySelector(".grid").innerHTML = d.photos.map(function (p) {
          var when = p.taken_at ? ", " + new Date(p.taken_at).getFullYear() : "";
          var who = p.credit ? esc(p.credit) : "A visitor";
          return '<figure><div class="img"><img src="' + esc(p.url) + '" alt="Visitor photograph of ' + esc(sec.dataset.name) +
            '" loading="lazy"></div><figcaption>Photo: ' + who + when + ', <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</figcaption></figure>';
        }).join("");
        box.hidden = false;
      })
      .catch(function () {});
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
  }

  function metres(a1, o1, a2, o2) {
    var R = 6371000, r = Math.PI / 180;
    var dp = (a2 - a1) * r, dl = (o2 - o1) * r;
    var h = Math.sin(dp / 2) * Math.sin(dp / 2) + Math.cos(a1 * r) * Math.cos(a2 * r) * Math.sin(dl / 2) * Math.sin(dl / 2);
    return 2 * R * Math.asin(Math.sqrt(h));
  }
  function fmt(m) { return m < 1000 ? Math.round(m) + " m" : (m / 1000).toFixed(1) + " km"; }

  function judge() {
    var pos = exifPos || devicePos;
    geoEl.className = "upload-geo";
    if (!pos) {
      geoEl.textContent = "This photo has no location data, so it will be reviewed by hand.";
      return;
    }
    var src = exifPos ? "The photo was taken" : "Your device is";
    if (isNaN(lat)) {
      geoEl.textContent = src + " at " + pos.lat.toFixed(5) + ", " + pos.lon.toFixed(5) + ". This page has no mapped position to check against.";
      return;
    }
    var d = metres(pos.lat, pos.lon, lat, lon);
    if (d <= radius) {
      geoEl.classList.add("ok");
      geoEl.textContent = src + " about " + fmt(d) + " from " + sec.dataset.name + ". Looks right.";
    } else {
      geoEl.classList.add("far");
      geoEl.textContent = src + " about " + fmt(d) + " from " + sec.dataset.name + ", which is further than expected. You can still send it, but it will be held for a location check.";
    }
  }

  function readExif(f) {
    if (!window.exifr) return Promise.resolve(null);
    return window.exifr.gps(f).then(function (g) {
      return g && isFinite(g.latitude) ? { lat: g.latitude, lon: g.longitude } : null;
    }).catch(function () { return null; });
  }

  function askDevice() {
    return new Promise(function (resolve) {
      if (!navigator.geolocation) return resolve(null);
      navigator.geolocation.getCurrentPosition(function (p) {
        resolve({ lat: p.coords.latitude, lon: p.coords.longitude, acc: p.coords.accuracy });
      }, function () { resolve(null); }, { enableHighAccuracy: true, timeout: 10000, maximumAge: 60000 });
    });
  }

  sec.querySelectorAll("[data-pick]").forEach(function (input) {
    input.addEventListener("change", function () {
      if (!input.files || !input.files[0]) return;
      file = input.files[0];
      exifPos = null; devicePos = null;
      statusEl.textContent = "";
      preview.hidden = false;
      fields.hidden = false;
      var img = preview.querySelector("img");
      img.src = URL.createObjectURL(file);
      geoEl.className = "upload-geo";
      geoEl.textContent = "Checking where the photo was taken...";
      var fromCamera = input.hasAttribute("capture");
      readExif(file).then(function (p) {
        exifPos = p;
        // Phone browsers often strip location from camera shots, so ask the device instead.
        if (!p && fromCamera) return askDevice().then(function (d) { devicePos = d; });
      }).then(judge);
      form.querySelector("button[type=submit]").disabled = !endpoint;
    });
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!file) return;
    if (!endpoint) { statusEl.textContent = "Photo submissions are not open yet."; return; }
    if (!form.licence.checked) { statusEl.textContent = "Please confirm you took the photo and agree to the licence."; return; }
    var fd = new FormData();
    fd.append("photo", file, file.name || "photo.jpg");
    fd.append("kind", sec.dataset.kind);
    fd.append("subject", sec.dataset.id);
    fd.append("credit", form.credit.value.trim());
    fd.append("licence", "CC-BY-4.0");
    if (exifPos) { fd.append("client_exif_lat", exifPos.lat); fd.append("client_exif_lon", exifPos.lon); }
    if (devicePos) { fd.append("device_lat", devicePos.lat); fd.append("device_lon", devicePos.lon); fd.append("device_acc", devicePos.acc); }
    var btn = form.querySelector("button[type=submit]");
    btn.disabled = true;
    statusEl.textContent = "Sending...";
    fetch(endpoint.replace(/\/$/, "") + "/upload", { method: "POST", body: fd })
      .then(function (r) { return r.ok ? r.json() : r.text().then(function (t) { throw new Error(t || r.status); }); })
      .then(function () {
        statusEl.textContent = "Thank you. Your photo is in the review queue and will appear here once it has been checked.";
        fields.hidden = true;
      })
      .catch(function (err) {
        statusEl.textContent = "Sorry, that did not send (" + err.message + "). Please try again.";
        btn.disabled = false;
      });
  });
})();
