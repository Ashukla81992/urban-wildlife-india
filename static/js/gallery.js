/**
 * Gallery — Urban Wildlife India
 *  - lazy-loads tile backgrounds
 *  - filter bar: search, animal group, colour, place, sort (state kept in the URL hash)
 *  - lightbox over the tiles that are currently visible
 *  - home page hero slideshow
 *  - mobile nav toggle
 */
(function () {
  "use strict";

  /* ── Lazy backgrounds ─────────────────────────────────────────── */
  function paint(tile) {
    if (tile.dataset.painted) return;
    tile.dataset.painted = "1";
    var src = tile.dataset.bg;
    var img = new Image();
    img.onload = function () {
      var layer = tile.querySelector(".tile-img");
      if (layer) layer.style.backgroundImage = "url('" + src + "')";
      tile.classList.add("loaded");
    };
    img.src = src;
  }

  function initLazy() {
    var tiles = document.querySelectorAll(".tile[data-bg]");
    if (!tiles.length) return;
    if (!("IntersectionObserver" in window)) { tiles.forEach(paint); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { paint(e.target); io.unobserve(e.target); }
      });
    }, { rootMargin: "600px 0px" });
    tiles.forEach(function (t) { io.observe(t); });
  }

  /* ── Filters ─────────────────────────────────────────────────── */
  function initFilters() {
    var bar = document.getElementById("filterbar");
    var grid = document.getElementById("wildlife-gallery");
    if (!bar || !grid) return;

    var tiles = Array.prototype.slice.call(grid.querySelectorAll(".tile"));
    tiles.forEach(function (t, i) { t.dataset.order = i; });
    var q = document.getElementById("fb-q");
    var place = document.getElementById("fb-place");
    var sort = document.getElementById("fb-sort");
    var clear = document.getElementById("fb-clear");
    var count = document.getElementById("fb-count");
    var empty = document.getElementById("empty-state");
    var chips = bar.querySelectorAll(".chip");
    var swatches = bar.querySelectorAll(".swatch");

    var state = { q: "", group: "", colours: [], place: "", sort: "new" };

    function readHash() {
      var h = new URLSearchParams(location.hash.replace(/^#/, ""));
      state.q = h.get("q") || "";
      state.group = h.get("group") || "";
      state.colours = (h.get("colour") || "").split(",").filter(Boolean);
      state.place = h.get("place") || "";
      state.sort = h.get("sort") || "new";
    }

    function writeHash() {
      var h = new URLSearchParams();
      if (state.q) h.set("q", state.q);
      if (state.group) h.set("group", state.group);
      if (state.colours.length) h.set("colour", state.colours.join(","));
      if (state.place) h.set("place", state.place);
      if (state.sort !== "new") h.set("sort", state.sort);
      var s = h.toString();
      history.replaceState(null, "", s ? "#" + s : location.pathname + location.search);
    }

    function syncControls() {
      q.value = state.q;
      place.value = state.place;
      sort.value = state.sort;
      chips.forEach(function (c) { c.classList.toggle("active", c.dataset.group === state.group); });
      swatches.forEach(function (s) { s.classList.toggle("active", state.colours.indexOf(s.dataset.colour) > -1); });
    }

    function has(list, v) { return (" " + (list || "") + " ").indexOf(" " + v + " ") > -1; }

    function apply() {
      var term = state.q.trim().toLowerCase();
      var shown = 0;
      tiles.forEach(function (t) {
        var ok = true;
        if (term && (t.dataset.search || "").indexOf(term) === -1) ok = false;
        if (ok && state.group && !has(t.dataset.groups, state.group)) ok = false;
        if (ok && state.place && !has(t.dataset.places, state.place)) ok = false;
        if (ok && state.colours.length) {
          ok = state.colours.every(function (c) { return has(t.dataset.colours, c); });
        }
        t.classList.toggle("hidden", !ok);
        if (ok) shown++;
      });

      var sorted = tiles.slice();
      if (state.sort === "old") sorted.sort(function (a, b) { return a.dataset.ts - b.dataset.ts; });
      else if (state.sort === "az") sorted.sort(function (a, b) {
        return (a.dataset.species || a.dataset.title).localeCompare(b.dataset.species || b.dataset.title);
      });
      else if (state.sort === "shuffle") {
        for (var i = sorted.length - 1; i > 0; i--) {
          var j = Math.floor(Math.random() * (i + 1)); var x = sorted[i]; sorted[i] = sorted[j]; sorted[j] = x;
        }
      } else sorted.sort(function (a, b) { return a.dataset.order - b.dataset.order; });
      sorted.forEach(function (t) { grid.appendChild(t); });

      count.textContent = shown + (shown === 1 ? " photo" : " photos");
      var active = term || state.group || state.place || state.colours.length;
      clear.hidden = !active;
      if (empty) empty.hidden = shown !== 0;
      writeHash();
    }

    var debounce;
    q.addEventListener("input", function () {
      clearTimeout(debounce);
      debounce = setTimeout(function () { state.q = q.value; apply(); }, 120);
    });
    place.addEventListener("change", function () { state.place = place.value; apply(); });
    sort.addEventListener("change", function () { state.sort = sort.value; apply(); });
    chips.forEach(function (c) {
      c.addEventListener("click", function () { state.group = c.dataset.group; syncControls(); apply(); });
    });
    swatches.forEach(function (s) {
      s.addEventListener("click", function () {
        var c = s.dataset.colour, i = state.colours.indexOf(c);
        if (i > -1) state.colours.splice(i, 1); else state.colours.push(c);
        syncControls(); apply();
      });
    });
    clear.addEventListener("click", function () {
      state.q = ""; state.group = ""; state.colours = []; state.place = "";
      syncControls(); apply();
    });
    window.addEventListener("hashchange", function () { readHash(); syncControls(); apply(); });

    readHash(); syncControls(); apply();
  }

  /* ── Lightbox ────────────────────────────────────────────────── */
  function initLightbox() {
    var lb = document.getElementById("lightbox");
    if (!lb) return;
    var img = lb.querySelector(".lb-img");
    var el = function (s) { return lb.querySelector(s); };
    var list = [], idx = 0, lastFocus = null;

    function visibleTiles() {
      return Array.prototype.slice.call(document.querySelectorAll(".bento .tile:not(.hidden)"));
    }

    function show(i) {
      if (!list.length) return;
      idx = (i + list.length) % list.length;
      var t = list[idx], d = t.dataset;
      img.classList.add("loading");
      var pre = new Image();
      pre.onload = function () {
        img.style.backgroundImage = "url('" + d.full + "')";
        img.classList.remove("loading");
      };
      pre.src = d.full;
      el(".lb-group").textContent = d.groupname || "";
      el(".lb-title").textContent = d.title || "";
      el(".lb-sci").textContent = [d.species, d.sci].filter(Boolean).join(" · ");
      el(".lb-caption").textContent = d.caption || "";
      el(".lb-meta").textContent = [d.place, d.date].filter(Boolean).join(" · ");
      var more = el(".lb-more");
      if (d.nolink) more.hidden = true; else { more.hidden = false; more.href = t.getAttribute("href"); }
      el(".lb-counter").textContent = (idx + 1) + " / " + list.length;
      // warm the neighbours
      [idx + 1, idx - 1].forEach(function (n) {
        var nt = list[(n + list.length) % list.length];
        if (nt) (new Image()).src = nt.dataset.full;
      });
    }

    function open(tile) {
      list = visibleTiles();
      lastFocus = tile;
      lb.hidden = false;
      document.body.classList.add("lb-open");
      show(list.indexOf(tile));
      el(".lb-close").focus();
    }

    function close() {
      lb.hidden = true;
      document.body.classList.remove("lb-open");
      img.style.backgroundImage = "";
      if (lastFocus) lastFocus.focus();
    }

    document.addEventListener("click", function (e) {
      var tile = e.target.closest(".bento .tile");
      if (!tile || e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      open(tile);
    });
    el(".lb-close").addEventListener("click", close);
    el(".lb-prev").addEventListener("click", function () { show(idx - 1); });
    el(".lb-next").addEventListener("click", function () { show(idx + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) {
      if (lb.hidden) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowRight") show(idx + 1);
      else if (e.key === "ArrowLeft") show(idx - 1);
    });

    var sx = null, sy = null;
    lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
    lb.addEventListener("touchend", function (e) {
      if (sx === null) return;
      var dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) show(idx + (dx < 0 ? 1 : -1));
      else if (dy > 90 && Math.abs(dy) > Math.abs(dx)) close();
      sx = sy = null;
    });
  }

  /* ── Hero slideshow ──────────────────────────────────────────── */
  function initSlides() {
    var root = document.querySelector(".hero-slides");
    if (!root) return;
    var slides = root.querySelectorAll(".slide");
    var caps = root.querySelectorAll(".slide-caption .sc");
    var dotsBox = root.querySelector(".slide-dots");
    if (slides.length < 2) return;
    var cur = 0, timer;
    var dots = [];
    slides.forEach(function (_, i) {
      var b = document.createElement("button");
      b.setAttribute("aria-label", "Show photo " + (i + 1));
      b.innerHTML = "<span>" + String(i + 1).padStart(2, "0") + "</span>";
      b.addEventListener("click", function () { go(i); restart(); });
      dotsBox.appendChild(b); dots.push(b);
    });
    var roll = root.querySelector(".hn-roll");
    var prev = root.querySelector(".ht-prev"), next = root.querySelector(".ht-next");
    if (prev) prev.addEventListener("click", function () { go(cur - 1); restart(); });
    if (next) next.addEventListener("click", function () { go(cur + 1); restart(); });
    function go(n) {
      slides[cur].classList.remove("active");
      if (caps[cur]) caps[cur].classList.remove("active");
      dots[cur].classList.remove("active");
      cur = (n + slides.length) % slides.length;
      slides[cur].classList.add("active");
      if (caps[cur]) caps[cur].classList.add("active");
      dots[cur].classList.add("active");
      if (roll) roll.style.transform = "translateY(" + (-cur * 100 / slides.length) + "%)";
      document.dispatchEvent(new CustomEvent("uwi:slide", { detail: cur }));
    }
    function restart() { clearInterval(timer); timer = setInterval(function () { go(cur + 1); }, 6500); }
    dots[0].classList.add("active");
    if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) restart();
  }

  /* ── Mobile nav ──────────────────────────────────────────────── */
  function initNav() {
    var btn = document.querySelector(".nav-toggle");
    var links = document.querySelector(".nav-links");
    if (!btn || !links) return;
    btn.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  function init() { initLazy(); initFilters(); initLightbox(); initSlides(); initNav(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
