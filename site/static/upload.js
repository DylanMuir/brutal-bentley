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
  // Cloudflare Turnstile, when the site has a widget (site/config.json turnstile_sitekey): a check that a
  // person is sending, shown with the form and required by the photo service.
  var sitekey = window.SITE && window.SITE.turnstileSitekey;
  var tsBox = sec.querySelector(".upload-turnstile"), tsWidget = null, tsLoading = false;
  function loadTurnstile() {
    if (!sitekey || !tsBox || tsWidget !== null || tsLoading) return;
    tsLoading = true;
    window.bbTurnstileReady = function () {
      tsWidget = window.turnstile.render(tsBox, { sitekey: sitekey, action: "upload" });
    };
    var s = document.createElement("script");
    s.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=bbTurnstileReady";
    s.async = true;
    document.head.appendChild(s);
  }

  if (!endpoint) {
    statusEl.textContent = "Photo submissions are not open yet. You can still check a photo's location here.";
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

  var isIOS = /iPhone|iPad|iPod/.test(navigator.userAgent) ||
    (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1); // iPadOS reports as a Mac
  // Phones and tablets open their camera for capture="environment". Desktop browsers
  // (Safari, Chrome, Firefox, Edge on macOS and Windows) ignore it and show a file
  // dialog, so there we run the camera in the page with getUserMedia instead.
  var nativeCapture = isIOS || /Android/.test(navigator.userAgent);
  var liveCamera = !nativeCapture && window.isSecureContext &&
    !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia);

  function useFile(f, source, devicePromise) {
    file = f;
    exifPos = null; devicePos = null;
    statusEl.textContent = "";
    preview.hidden = false;
    fields.hidden = false;
    loadTurnstile();
    var img = preview.querySelector("img");
    img.src = URL.createObjectURL(file);
    geoEl.className = "upload-geo";
    geoEl.textContent = "Checking where the photo was taken...";
    readExif(file).then(function (p) {
      exifPos = p;
      if (p) return;
      // In-page camera shots never carry EXIF, and phone browsers often strip location
      // from camera shots, so for those use where the device is now.
      if (source === "live") return devicePromise.then(function (d) { devicePos = d; });
      if (source === "camera") return askDevice().then(function (d) { devicePos = d; });
    }).then(function () {
      judge();
      if (!exifPos && !devicePos && source === "library" && isIOS) {
        geoEl.textContent += " On iPhone and iPad, tap Options at the top of the photo picker and turn on Location to include it.";
      }
    });
    form.querySelector("button[type=submit]").disabled = !endpoint;
    preview.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }

  var camInput = sec.querySelector("input[capture]");
  sec.querySelectorAll("[data-pick]").forEach(function (input) {
    var label = input.closest("label");
    // The labels act as buttons, so make them work from the keyboard too.
    label.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); label.click(); }
    });
    input.addEventListener("change", function () {
      if (!input.files || !input.files[0]) return;
      useFile(input.files[0], input === camInput ? "camera" : "library");
      input.value = "";
    });
  });

  // ---- in-page camera for desktop browsers
  var cam = null, stream = null, devices = [], devIdx = 0, camDevice = null;

  function stopStream() {
    if (stream) stream.getTracks().forEach(function (t) { t.stop(); });
    stream = null;
  }

  function buildCam() {
    var d = document.createElement("dialog");
    d.className = "cam";
    d.setAttribute("aria-label", "Camera");
    d.innerHTML = '<div class="cam-frame"><video playsinline muted autoplay></video></div>' +
      '<p class="cam-msg" aria-live="polite"></p>' +
      '<div class="cam-bar">' +
      '<button type="button" class="btn btn-ghost" data-cam="cancel">Cancel</button>' +
      '<button type="button" class="btn btn-ghost" data-cam="switch" hidden>Switch camera</button>' +
      '<button type="button" class="btn btn-ghost" data-cam="file" hidden>Choose a file instead</button>' +
      '<button type="button" class="btn cam-shutter" data-cam="shoot" disabled>Take photo</button></div>';
    document.body.appendChild(d);
    d.addEventListener("close", stopStream);
    d.querySelector("[data-cam=cancel]").addEventListener("click", function () { d.close(); });
    d.querySelector("[data-cam=file]").addEventListener("click", function () { d.close(); camInput.click(); });
    d.querySelector("[data-cam=switch]").addEventListener("click", function () {
      devIdx = (devIdx + 1) % devices.length;
      startStream(devices[devIdx].deviceId);
    });
    d.querySelector("[data-cam=shoot]").addEventListener("click", shoot);
    return d;
  }

  function camMsg(text, offerFile) {
    cam.querySelector(".cam-msg").textContent = text;
    cam.querySelector("[data-cam=file]").hidden = !offerFile;
  }

  function startStream(deviceId) {
    stopStream();
    var shutter = cam.querySelector("[data-cam=shoot]");
    shutter.disabled = true;
    camMsg("Starting the camera...");
    var video = { width: { ideal: 4096 }, height: { ideal: 3072 } };
    if (deviceId) video.deviceId = { exact: deviceId };
    else video.facingMode = { ideal: "environment" };
    return navigator.mediaDevices.getUserMedia({ video: video, audio: false }).then(function (s) {
      if (!cam.open) { s.getTracks().forEach(function (t) { t.stop(); }); return; }
      stream = s;
      var v = cam.querySelector("video");
      v.srcObject = s;
      return v.play().catch(function () {}).then(function () {
        shutter.disabled = false;
        camMsg("");
        shutter.focus();
        // Device labels are only readable once the camera is allowed.
        return navigator.mediaDevices.enumerateDevices().then(function (all) {
          devices = all.filter(function (x) { return x.kind === "videoinput"; });
          var cur = s.getVideoTracks()[0].getSettings().deviceId;
          devIdx = Math.max(0, devices.findIndex(function (x) { return x.deviceId === cur; }));
          cam.querySelector("[data-cam=switch]").hidden = devices.length < 2;
        });
      });
    }).catch(function (err) {
      var blocked = err && (err.name === "NotAllowedError" || err.name === "SecurityError");
      camMsg(blocked
        ? "Camera access is blocked for this site. Allow the camera in your browser's site settings (and, on a Mac, in System Settings > Privacy & Security > Camera), or choose a file instead."
        : "No camera could be started on this device. You can choose a file instead.", true);
    });
  }

  function openCamera() {
    if (!cam) cam = buildCam();
    cam.showModal();
    // Ask for location now, while the visitor is lining up the shot: the photo itself will have none.
    camDevice = askDevice();
    startStream(null);
  }

  function shoot() {
    var v = cam.querySelector("video");
    if (!v.videoWidth) return;
    var c = document.createElement("canvas");
    c.width = v.videoWidth; c.height = v.videoHeight;
    c.getContext("2d").drawImage(v, 0, 0);
    c.toBlob(function (blob) {
      if (!blob) { camMsg("Sorry, the photo could not be taken. Please try again."); return; }
      var name = "camera-" + new Date().toISOString().replace(/[:.]/g, "-") + ".jpg";
      var f = new File([blob], name, { type: "image/jpeg", lastModified: Date.now() });
      cam.close();
      useFile(f, "live", camDevice);
    }, "image/jpeg", 0.92);
  }

  if (liveCamera && camInput) {
    camInput.closest("label").addEventListener("click", function (e) {
      if (e.target === camInput) return; // "Choose a file instead" clicks the input itself
      e.preventDefault();
      openCamera();
    });
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!file) return;
    if (!endpoint) { statusEl.textContent = "Photo submissions are not open yet."; return; }
    if (!form.licence.checked) { statusEl.textContent = "Please confirm you own the photo and agree to the photo terms."; return; }
    var token = "";
    if (sitekey) {
      token = tsWidget !== null && window.turnstile ? window.turnstile.getResponse(tsWidget) : "";
      if (!token) { statusEl.textContent = "Please complete the check below the terms, then send again."; return; }
    }
    var fd = new FormData();
    fd.append("photo", file, file.name || "photo.jpg");
    fd.append("kind", sec.dataset.kind);
    fd.append("subject", sec.dataset.id);
    fd.append("credit", form.credit.value.trim());
    fd.append("licence", form.licence.value);
    if (devicePos) { fd.append("device_lat", devicePos.lat); fd.append("device_lon", devicePos.lon); fd.append("device_acc", devicePos.acc); }
    if (token) fd.append("cf-turnstile-response", token);
    var btn = form.querySelector("button[type=submit]");
    btn.disabled = true;
    statusEl.textContent = "Sending...";
    fetch(endpoint.replace(/\/$/, "") + "/upload", { method: "POST", body: fd })
      .then(function (r) {
        if (r.ok) return r.json();
        return r.text().then(function (t) {
          var e = new Error(t || r.status);
          e.status = r.status;
          // 429 (too many, or this month's allowance used), 507 (library full), 503 (busy): the
          // server's own sentence says what to do, so show it as it is.
          e.final = (r.status === 429 || r.status === 507 || r.status === 503) && !!t;
          throw e;
        });
      })
      .then(function () {
        statusEl.textContent = "Thank you. Your photo is in the review queue and will appear here once it has been checked.";
        fields.hidden = true;
      })
      .catch(function (err) {
        statusEl.textContent = err.final ? err.message : "Sorry, that did not send (" + err.message + "). Please try again.";
        btn.disabled = err.status === 507;
        // A token works once: get a fresh one for the next try.
        if (tsWidget !== null && window.turnstile) window.turnstile.reset(tsWidget);
      });
  });
})();
