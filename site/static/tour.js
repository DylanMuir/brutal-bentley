/* Bentley campus tour: collect a stamp for each building and artwork you visit.
   State lives in one cookie in this browser (no accounts, nothing on a server):
     bb_tour = 1|<start yyyymmdd>|<name, URI-encoded>|<key>.<day>~<key>.<day>...
   where key is "b" + building number or "a" + artwork id, and day is the number
   of days after the start date (base 36) on which the stamp was collected. */
(function () {
  var NAME = "bb_tour";
  var site = window.SITE || {};
  var rootUrl = new URL(site.root || "./", location.href);
  var cookiePath = rootUrl.pathname;
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }

  // ------------------------------------------------------------ dates
  function ymd(d) { return d.getFullYear() * 10000 + (d.getMonth() + 1) * 100 + d.getDate(); }
  function fromYmd(n) { return new Date(Math.floor(n / 10000), Math.floor(n / 100) % 100 - 1, n % 100); }
  function dayIndex(start, d) { return Math.round((new Date(d.getFullYear(), d.getMonth(), d.getDate()) - fromYmd(start)) / 864e5); }
  function dateOf(start, i) { var d = fromYmd(start); d.setDate(d.getDate() + i); return d; }
  function fmtDate(d) { return d.getDate() + " " + MONTHS[d.getMonth()] + " " + d.getFullYear(); }

  // ------------------------------------------------------------ cookie
  function readCookie() {
    var m = document.cookie.match(new RegExp("(?:^|;\\s*)" + NAME + "=([^;]*)"));
    if (!m) return null;
    var p = m[1].split("|");
    if (p[0] !== "1" || p.length < 4) return null;
    var st = { start: parseInt(p[1], 10), name: "", stamps: {}, order: [] };
    try { st.name = decodeURIComponent(p[2]); } catch (e) { st.name = ""; }
    if (!st.start) return null;
    p[3].split("~").forEach(function (e) {
      var i = e.lastIndexOf(".");
      if (i < 1) return;
      var k = e.slice(0, i), d = parseInt(e.slice(i + 1), 36);
      if (isNaN(d) || k in st.stamps) return;
      st.stamps[k] = d;
      st.order.push(k);
    });
    return st;
  }
  function writeCookie(st) {
    var entries = st.order.map(function (k) { return k + "." + st.stamps[k].toString(36); });
    var v = ["1", st.start, encodeURIComponent(st.name || ""), entries.join("~")].join("|");
    var secure = location.protocol === "https:" ? "; Secure" : "";
    // Two years; refreshed every time a stamp is added.
    document.cookie = NAME + "=" + v + "; Max-Age=63072000; Path=" + cookiePath + "; SameSite=Lax" + secure;
  }
  function clearCookie() {
    document.cookie = NAME + "=; Max-Age=0; Path=" + cookiePath + "; SameSite=Lax";
  }
  function cookiesWork() {
    if (navigator.cookieEnabled === false) return false;
    document.cookie = "bb_test=1; Path=" + cookiePath + "; SameSite=Lax";
    var ok = /(?:^|;\s*)bb_test=1/.test(document.cookie);
    document.cookie = "bb_test=; Max-Age=0; Path=" + cookiePath + "; SameSite=Lax";
    return ok;
  }

  var state = readCookie();

  // ------------------------------------------------------------ stamp drawing
  var uid = 0;
  function hash(s) {
    var h = 2166136261;
    for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); }
    return h >>> 0;
  }
  /* item: {k: "b"|"a", id, num, title, sub, ink}. date: Date or null for a blank. */
  function stampSVG(item, date, extraClass) {
    var u = "s" + (++uid);
    var h = hash(item.k + item.id);
    var rot = (h % 25) - 12;               // a hand-pressed stamp is never quite straight
    var seed = h % 997;
    var num = String(item.num || "");
    var isB = item.k === "b";
    var numSize = num.length <= 2 ? 104 : num.length === 3 ? 84 : 64;
    var centre;
    if (num) {
      centre = '<text class="st-num' + (isB ? " bnum" : "") + '" x="100" y="' + (100 + numSize * 0.36).toFixed(1) + '" text-anchor="middle" font-size="' + numSize + '">' + esc(num) + "</text>";
    } else {
      centre = '<path transform="translate(100 100) scale(2.2) translate(-100 -110)" d="M100 88 L106 104 L123 104 L109 114 L114 131 L100 121 L86 131 L91 114 L77 104 L94 104 Z" stroke="none"/>';
    }
    var outer = isB
      ? '<circle cx="100" cy="100" r="94" fill="none" stroke-width="5"/><circle cx="100" cy="100" r="87" fill="none" stroke-width="1.4"/>'
      : '<circle cx="100" cy="100" r="94" fill="none" stroke-width="6" stroke-dasharray="1.6 3.4"/><circle cx="100" cy="100" r="88" fill="none" stroke-width="2.2"/>';
    return '<svg class="stamp ' + (extraClass || "") + '" viewBox="0 0 200 200" role="img" aria-label="' +
      esc("Stamp: " + item.title + (date ? ", collected " + fmtDate(date) : "")) + '" style="--rot:' + rot + 'deg;color:' + esc(item.ink || "#b3361f") + '">' +
      "<defs>" +
      '<filter id="f' + u + '" x="-6%" y="-6%" width="112%" height="112%">' +
      '<feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="' + seed + '" result="w"/>' +
      '<feDisplacementMap in="SourceGraphic" in2="w" scale="2.6" xChannelSelector="R" yChannelSelector="G" result="d"/>' +
      '<feTurbulence type="fractalNoise" baseFrequency="0.22" numOctaves="3" seed="' + (seed + 7) + '" result="n"/>' +
      '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -4.5 3.15" result="m"/>' +
      '<feComposite in="d" in2="m" operator="in"/>' +
      "</filter>" +
      "</defs>" +
      '<g filter="url(#f' + u + ')" fill="currentColor" stroke="currentColor">' + outer +
      '<g stroke="none">' + centre + "</g>" +
      "</g></svg>";
  }

  function emptySlot(item) {
    return '<span class="slot-empty" aria-hidden="true"><span class="' + (item.k === "b" ? "bnum" : "") + '">' + esc(item.num || "") + "</span></span>";
  }

  function count() { return state ? state.order.length : 0; }

  // ------------------------------------------------------------ nav badge
  function updateBadges() {
    document.querySelectorAll("[data-tour-count]").forEach(function (el) {
      el.textContent = state && count() ? String(count()) : "";
      el.hidden = !(state && count());
    });
  }

  // ------------------------------------------------------------ start-a-tour dialog
  var dialog;
  function openStart(onStart) {
    if (!dialog) {
      dialog = document.createElement("dialog");
      dialog.className = "tour-dialog";
      dialog.innerHTML =
        '<form method="dialog" class="tour-form">' +
        '<p class="kicker">Bentley campus tour</p>' +
        '<h2>Start a tour</h2>' +
        '<p>Walk the campus and collect an ink stamp for every building and artwork you visit. Your stamps fill a card that you can come back to over days or months.</p>' +
        '<div class="cookie-note" role="note"><strong>This needs a cookie.</strong> ' +
        'Your tour is saved in a cookie in this browser. It holds only your stamps, the dates you collected them and the name below. ' +
        'There is no account: if you clear your cookies, or use another browser or device, your stamps will not be there.</div>' +
        '<label>Name on your stamp card <span class="opt">(optional)</span><input type="text" name="name" maxlength="40" autocomplete="given-name"></label>' +
        '<p class="tour-err" aria-live="polite"></p>' +
        '<div class="tour-actions"><button class="btn" value="start">Accept the cookie and start</button>' +
        '<button class="btn btn-ghost" value="cancel" formnovalidate>Not now</button></div>' +
        "</form>";
      document.body.appendChild(dialog);
    }
    var form = dialog.querySelector("form");
    var err = dialog.querySelector(".tour-err");
    err.textContent = "";
    form.onsubmit = function (ev) {
      var btn = ev.submitter;
      if (!btn || btn.value !== "start") return;      // "Not now" just closes
      ev.preventDefault();
      if (!cookiesWork()) {
        err.textContent = "This browser is blocking cookies for this site, so a tour cannot be saved. Allow cookies and try again.";
        return;
      }
      state = { start: ymd(new Date()), name: form.elements.name.value.trim().replace(/[|]/g, ""), stamps: {}, order: [] };
      writeCookie(state);
      dialog.close();
      updateBadges();
      if (onStart) onStart();
      document.dispatchEvent(new CustomEvent("tour:change"));
    };
    if (dialog.showModal) dialog.showModal(); else dialog.setAttribute("open", "");
    form.elements.name.focus();
  }

  function collect(item) {
    var key = item.k + item.id;
    state = readCookie() || state;  // another tab may have added stamps
    if (!state) return null;
    if (!(key in state.stamps)) {
      state.stamps[key] = Math.max(0, dayIndex(state.start, new Date()));
      state.order.push(key);
      writeCookie(state);
      if (!readCookie()) return null;
    }
    updateBadges();
    return dateOf(state.start, state.stamps[key]);
  }

  // ------------------------------------------------------------ collect block on tour pages
  function initCollect() {
    var sec = document.querySelector(".collect[data-key]");
    if (!sec) return;
    var item = { k: sec.dataset.kind, id: sec.dataset.id, num: sec.dataset.num, title: sec.dataset.title, sub: sec.dataset.sub, ink: sec.dataset.ink };
    var key = item.k + item.id;
    var slot = sec.querySelector(".collect-slot");
    var msg = sec.querySelector(".collect-msg");
    var btn = sec.querySelector(".collect-btn");
    var noun = item.k === "b" ? "building" : (item.sub || "artwork").toLowerCase();

    function render(justNow) {
      if (state && key in state.stamps) {
        var d = dateOf(state.start, state.stamps[key]);
        slot.innerHTML = stampSVG(item, d, justNow ? "pressed" : "");
        msg.innerHTML = (justNow ? "Stamped. " : "Collected on " + esc(fmtDate(d)) + ". ") +
          "You have " + count() + " of " + sec.dataset.total + " stamps.";
        btn.hidden = true;
      } else {
        slot.innerHTML = emptySlot(item);
        msg.textContent = state
          ? "Seen this " + noun + "? Collect its stamp for your tour card."
          : "Seen this " + noun + "? Start a tour to collect its stamp.";
        btn.hidden = false;
        btn.textContent = "Collect stamp";
      }
    }
    btn.addEventListener("click", function () {
      function go() {
        var d = collect(item);
        if (!d) { msg.textContent = "The stamp could not be saved. Check that this browser allows cookies."; return; }
        render(true);
      }
      if (state) go(); else openStart(go);
    });
    document.addEventListener("tour:change", function () { render(false); });
    render(false);
  }

  // ------------------------------------------------------------ the stamp card (tour page)
  function initCard() {
    var card = document.querySelector(".tour-card");
    var data = window.SITE && window.SITE.data ? window.SITE.data("tour-items") : null;
    if (!card || !data) return;
    var head = document.querySelector(".tour-status");
    var total = data.buildings.length + data.artworks.length;

    function grid(items) {
      return items.map(function (it) {
        var key = it.k + it.id;
        var got = state && key in state.stamps;
        var d = got ? dateOf(state.start, state.stamps[key]) : null;
        return '<li class="' + (got ? "got" : "") + '"><a href="' + esc(it.href) + '">' +
          '<span class="slot">' + (got ? stampSVG(it, d) : emptySlot(it)) + "</span>" +
          '<span class="slot-t">' + esc(it.title) + "</span>" +
          (got ? '<span class="slot-d">' + esc(fmtDate(d)) + "</span>" : "") + "</a></li>";
      }).join("");
    }
    function got(items) { return state ? items.filter(function (it) { return (it.k + it.id) in state.stamps; }).length : 0; }

    function render() {
      card.querySelector('[data-grid="buildings"]').innerHTML = grid(data.buildings);
      card.querySelector('[data-grid="artworks"]').innerHTML = grid(data.artworks);
      card.querySelector('[data-got="buildings"]').textContent = got(data.buildings) + " of " + data.buildings.length;
      card.querySelector('[data-got="artworks"]').textContent = got(data.artworks) + " of " + data.artworks.length;
      if (state) {
        var who = state.name ? esc(state.name) + "’s tour" : "Your tour";
        head.innerHTML = '<p class="kicker">' + who + ", started " + esc(fmtDate(fromYmd(state.start))) + "</p>" +
          '<p class="tour-big"><span>' + count() + "</span> of " + total + " stamps</p>" +
          '<p class="tour-note">Open any building or artwork page and press <strong>Collect stamp</strong> when you are there.</p>';
      } else {
        head.innerHTML = '<p class="tour-big"><span>0</span> of ' + total + " stamps</p>" +
          '<p class="tour-note">Your card is empty. Start a tour, then collect a stamp on each building and artwork page as you walk the Bentley campus.</p>' +
          '<button class="btn tour-start">Start a tour</button>';
        head.querySelector(".tour-start").addEventListener("click", function () { openStart(); });
      }
      var end = document.querySelector(".tour-end");
      if (end) end.hidden = !state;
    }

    var endBtn = document.querySelector(".tour-end button");
    if (endBtn) {
      endBtn.addEventListener("click", function () {
        if (endBtn.dataset.armed) {
          clearCookie();
          state = null;
          updateBadges();
          delete endBtn.dataset.armed;
          endBtn.textContent = "End tour and clear stamps";
          render();
          return;
        }
        endBtn.dataset.armed = "1";
        endBtn.textContent = "Press again to clear all " + count() + " stamps";
      });
    }
    document.addEventListener("tour:change", render);
    render();
  }

  updateBadges();
  initCollect();
  initCard();
  window.BentleyTour = { stampSVG: stampSVG };
})();
