/* Visitors' approved photos on a tour page.
   The build writes the page's approved photos from the photo library into
   <script id="library-photos">. If the photo backend is reachable, photos approved since the
   last build are fetched and added too, so they show before the next build.
   The photo service sorts each approved photo as an interior or exterior view and rates
   its quality from 1 to 5 (with Claude, or by hand in the review page). Only high-quality
   photos (4 or 5) are used here:
   - the hero is picked at random on each visit from the exterior views with the page's top
     rating (all the 5s, or the 4s if there are no 5s); a hero it replaces moves to the gallery;
   - the rest fill the text sections that have no photo, alternating interior and exterior
     views where both exist;
   - every high-quality photo also appears in the Gallery. */
(function () {
  var endpoint = window.SITE && window.SITE.uploadEndpoint;
  var sec = document.querySelector(".upload");
  if (!sec) return;
  var ROOT = (window.SITE && window.SITE.root) || "";
  var name = sec.dataset.name;
  var built = [];
  try { built = JSON.parse((document.getElementById("library-photos") || {}).textContent || "[]"); } catch (e) {}

  if (!endpoint) { place(built); return; }
  fetch(endpoint.replace(/\/$/, "") + "/photos?kind=" + encodeURIComponent(sec.dataset.kind) + "&subject=" + encodeURIComponent(sec.dataset.id))
    .then(function (r) { return r.ok ? r.json() : { photos: [] }; })
    .then(function (d) {
      var seen = {};
      built.forEach(function (p) { seen[p.id] = 1; });
      place(built.concat((d.photos || []).filter(function (p) { return p.high && !seen[p.id]; })));
    })
    .catch(function () { place(built); });

  function place(photos) {
    if (!photos.length) return;
    var rest = photos.slice();

    // Hero: a random pick from the top-rated exteriors, so the page changes between visits.
    var ext = rest.filter(function (p) { return p.view === "exterior"; });
    var top = ext.length ? Math.max.apply(null, ext.map(function (p) { return p.quality; })) : 0;
    var pool = ext.filter(function (p) { return p.quality === top; });
    var hero = pool.length ? pool[Math.floor(Math.random() * pool.length)] : null;
    if (hero) { rest.splice(rest.indexOf(hero), 1); setHero(hero); }

    // Inline: empty text sections, alternating views, starting with the view the hero is not.
    var queues = { interior: [], exterior: [] };
    rest.forEach(function (p) { (queues[p.view] || queues.exterior).push(p); });
    var want = hero ? "interior" : (queues.exterior.length ? "exterior" : "interior");
    var slots = [].slice.call(document.querySelectorAll(".prose-sec .cols")).filter(function (c) { return !c.querySelector("figure"); });
    slots.forEach(function (cols, n) {
      var other = want === "interior" ? "exterior" : "interior";
      var p = queues[want].shift() || queues[other].shift();
      if (!p) return;
      cols.insertAdjacentHTML("afterbegin", figure(p, "inline" + (n % 2 ? " flip" : "")));
      want = p.view === "interior" ? "exterior" : "interior";
    });

    // Gallery: every high-quality photo.
    var gal = document.querySelector("#gallery");
    if (gal) {
      gal.querySelector(".grid").insertAdjacentHTML("beforeend", photos.map(function (p) { return figure(p, ""); }).join(""));
      gal.hidden = false;
    }
  }

  function setHero(p) {
    var h = document.querySelector("section.hero");
    if (!h) return;
    var old = h.querySelector(".hero-img");
    var oldCap = h.querySelector(".hero-cap");
    // Keep the photo it replaces: move it into the gallery with its credit.
    if (old) {
      var img = old.querySelector("img");
      var gal = document.querySelector("#gallery .grid");
      if (img && gal) {
        gal.insertAdjacentHTML("afterbegin", '<figure><div class="img"><img src="' + esc(img.src) + '" alt="' + esc(img.alt) +
          '" loading="lazy"></div><figcaption>' + (oldCap ? oldCap.innerHTML.replace(/<span class="tinted-note">.*?<\/span>/, "") : "") + "</figcaption></figure>");
      }
      old.remove();
    }
    if (oldCap) oldCap.remove();
    h.insertAdjacentHTML("afterbegin", '<div class="hero-img duo"><img src="' + esc(p.url) + '" alt="' + esc(alt(p)) +
      '" fetchpriority="high"><span class="scrim"></span></div>');
    h.insertAdjacentHTML("beforeend", '<p class="hero-cap">' + caption(p) + ' <span class="tinted-note">Shown tinted.</span></p>');
    h.classList.add("has-img");
  }

  function figure(p, cls) {
    return '<figure class="' + cls + '"><div class="img"><img src="' + esc(p.url) + '" alt="' + esc(alt(p)) +
      '" loading="lazy" decoding="async"></div><figcaption>' + caption(p) + "</figcaption></figure>";
  }
  function alt(p) {
    return "Visitor photograph of " + name + (p.view === "interior" ? ", inside" : "");
  }
  function caption(p) {
    // The service publishes only the year a visitor's photo was taken.
    var when = p.taken_at ? ", " + String(p.taken_at).slice(0, 4) : "";
    return (p.credit ? "Photo: " + esc(p.credit) + when + ", sent in by a visitor" : "Photo sent in by a visitor" + when) +
      ', <a href="https://creativecommons.org/licenses/by-nc/4.0/">CC BY-NC 4.0</a> (<a href="' + ROOT + 'about/index.html#photo-terms">photo terms</a>).';
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
  }
})();
