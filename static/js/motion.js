/**
 * Motion — Urban Wildlife India
 * Few, slow, eased moves: photos are revealed like a curtain lifting as they
 * scroll into view, text settles in, and the header turns solid once you
 * leave the hero. Nothing moves for visitors who ask for reduced motion.
 */
(function () {
  "use strict";
  var body = document.body;

  /* Header: solid after the first bit of scrolling */
  var ticking = false;
  function onScroll() {
    body.classList.toggle("scrolled", scrollY > 40);
    ticking = false;
  }
  addEventListener("scroll", function () {
    if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
  }, { passive: true });
  onScroll();

  var root = document.documentElement;
  /* Spotlight callout lines: drawn in pixels so they stay 1px wide */
  var hsSvg = document.querySelector(".hs-lines");
  function layoutLines() {
    if (!hsSvg) return;
    var w = hsSvg.clientWidth, h = hsSvg.clientHeight;
    hsSvg.setAttribute("viewBox", "0 0 " + w + " " + h);
    hsSvg.querySelectorAll("line").forEach(function (l) {
      l.setAttribute("x1", l.dataset.x1 * w / 100); l.setAttribute("y1", l.dataset.y1 * h / 100);
      l.setAttribute("x2", l.dataset.x2 * w / 100); l.setAttribute("y2", l.dataset.y2 * h / 100);
    });
  }
  layoutLines(); addEventListener("resize", layoutLines);

  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) { root.classList.add("ready", "no-intro"); return; }

  /* Reveals. A clipped element has no visible area, so IntersectionObserver
     never sees it; a light scroll check on the pending ones is used instead. */
  var pending = [];
  function cue(list, cls) {
    document.querySelectorAll(list).forEach(function (el) { el.classList.add(cls); pending.push(el); });
  }
  cue(".bento .tile, .gc-plate, .term-card", "cue");
  cue(".section-head, .spot-copy, .stats > div, .colour-pill, .photo-info > *, .footer-inner > *, .ethic-head", "fade-cue");
  cue(".ethic-steps li", "fade-cue");

  var checking = false;
  function check() {
    checking = false;
    var edge = innerHeight * 0.94, n = 0, keep = [];
    for (var i = 0; i < pending.length; i++) {
      var el = pending[i], r = el.getBoundingClientRect();
      if (r.width === 0 && r.height === 0) { keep.push(el); continue; }   /* filtered out */
      if (r.top < edge && r.bottom > 0) {
        el.style.setProperty("--delay", Math.min(n * 0.07, 0.42).toFixed(2) + "s");
        el.classList.add("in"); n++;
      } else if (r.bottom <= 0) {
        el.classList.add("in");          /* already scrolled past: just show it */
      } else keep.push(el);
    }
    pending = keep;
  }
  function queue() { if (!checking) { checking = true; requestAnimationFrame(check); } }
  addEventListener("scroll", queue, { passive: true });
  addEventListener("resize", queue);
  /* Filters reshuffle the grid: look again once they have run */
  document.addEventListener("click", function (e) {
    if (e.target.closest && e.target.closest(".filterbar")) setTimeout(queue, 60);
  });
  document.addEventListener("input", function () { setTimeout(queue, 200); });
  document.addEventListener("change", function () { setTimeout(queue, 60); });
  addEventListener("hashchange", function () { setTimeout(queue, 60); });
  queue();

  /* ── Aperture: eight blades around a hole; t = 0 closed, 1 fully open ── */
  var NS = "http://www.w3.org/2000/svg";
  function buildIris(svg, gradient) {
    if (!svg) return null;
    svg.setAttribute("viewBox", "-100 -100 200 200");
    svg.setAttribute("preserveAspectRatio", "xMidYMid slice");
    if (gradient) svg.innerHTML = '<defs><linearGradient id="bladeFill" x1="0" y1="0" x2="1" y2="1">' +
      '<stop offset="0" stop-color="#17191d"/><stop offset=".55" stop-color="#0b0c0e"/><stop offset="1" stop-color="#202328"/></linearGradient></defs>';
    var blades = [];
    for (var i = 0; i < 8; i++) { var pg = document.createElementNS(NS, "polygon"); svg.appendChild(pg); blades.push(pg); }
    svg._blades = blades; drawIris(svg, 0); return svg;
  }
  function drawIris(svg, t) {
    var n = 8, r = t * 150, Ro = 320, tw = (1 - t) * 1.1, pts;
    for (var i = 0; i < n; i++) {
      var a0 = i * 2 * Math.PI / n, a1 = (i + 1) * 2 * Math.PI / n;
      pts = [
        [r * Math.cos(a0 + tw), r * Math.sin(a0 + tw)],
        [r * Math.cos(a1 + tw), r * Math.sin(a1 + tw)],
        [Ro * Math.cos(a1 + .35), Ro * Math.sin(a1 + .35)],
        [Ro * Math.cos(a0 + .35), Ro * Math.sin(a0 + .35)]
      ];
      svg._blades[i].setAttribute("points", pts.map(function (p) { return p[0].toFixed(2) + "," + p[1].toFixed(2); }).join(" "));
    }
  }
  function tween(dur, fn, done) {
    var t0 = performance.now();
    (function step(t) { var k = Math.min(1, (t - t0) / dur); fn(k); if (k < 1) requestAnimationFrame(step); else if (done) done(); })(t0);
  }
  function openIris(svg, dur, done) {
    if (!svg) { if (done) done(); return; }
    tween(dur, function (k) { drawIris(svg, 1 - Math.pow(1 - k, 3)); }, done);
  }
  var introIris = buildIris(document.querySelector(".intro .iris"), true);

  /* ── Intro: count to 100, then open the shutter (once per visit) ── */
  var intro = document.querySelector(".intro");
  function ready() { root.classList.add("ready"); }
  var seenIntro = false;
  try { seenIntro = sessionStorage.getItem("uwi-intro") === "1"; } catch (e) {}
  if (intro && !seenIntro) {
    try { sessionStorage.setItem("uwi-intro", "1"); } catch (e) {}
    var count = intro.querySelector(".intro-count"), t0 = performance.now(), dur = 1300;
    (function step(t) {
      var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      count.textContent = String(Math.round(e * 100)).padStart(2, "0");
      intro.style.setProperty("--p", e.toFixed(3));
      if (k < 1) return requestAnimationFrame(step);
      setTimeout(function () {
        intro.classList.add("done");
        openIris(introIris, 1000, function () { intro.classList.add("gone"); });
        setTimeout(ready, 350);
      }, 220);
    })(t0);
  } else {
    root.classList.add("no-intro");
    requestAnimationFrame(function () { requestAnimationFrame(ready); });
  }

  /* ── Split words into letters that rise in one after another ── */
  document.querySelectorAll(".split").forEach(function (el, w) {
    var text = el.textContent; el.textContent = ""; el.setAttribute("aria-label", text);
    Array.prototype.forEach.call(text, function (c, i) {
      var s = document.createElement("span"); s.className = "ch"; s.setAttribute("aria-hidden", "true");
      s.textContent = c === " " ? "\u00a0" : c; s.style.setProperty("--i", i); s.style.setProperty("--d0", "350ms");
      el.appendChild(s);
    });
  });

  var fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  var wide = function () { return innerWidth > 640; };

  /* ── Light that follows the pointer: hero glow and card reflections ── */
  var hero = document.querySelector(".hero-slides");
  var mouse = { x: innerWidth / 2, y: innerHeight / 2 }, cur = { x: mouse.x, y: mouse.y };
  addEventListener("pointermove", function (e) {
    mouse.x = e.clientX; mouse.y = e.clientY;
    var card = e.target.closest && e.target.closest(".tile, .gc-plate, .term-card");
    if (card) {
      var r = card.getBoundingClientRect();
      card.style.setProperty("--lx", (e.clientX - r.left) + "px");
      card.style.setProperty("--ly", (e.clientY - r.top) + "px");
    }
    if (hero && e.clientY < hero.getBoundingClientRect().bottom) {
      hero.style.setProperty("--mx", e.clientX + "px");
      hero.style.setProperty("--my", (e.clientY - hero.getBoundingClientRect().top) + "px");
    }
  }, { passive: true });

  /* ── Cursor ring: grows on links, says "View" on photos ── */
  var ring = document.querySelector(".cursor");
  if (ring && fine) {
    document.addEventListener("pointerover", function (e) {
      var t = e.target;
      ring.classList.toggle("view", !!t.closest(".tile, .reel-card, .group-card, .term-card, .spot-frame"));
      ring.classList.toggle("link", !ring.classList.contains("view") && !!t.closest("a, button, select, input, label"));
    });
    document.addEventListener("pointerleave", function () { ring.classList.add("hide"); });
    document.addEventListener("pointerenter", function () { ring.classList.remove("hide"); });
  }

  /* ── Magnetic buttons ── */
  if (fine) document.querySelectorAll(".btn-solid, .btn-ghost").forEach(function (b) {
    b.addEventListener("pointermove", function (e) {
      var r = b.getBoundingClientRect();
      b.style.transform = "translate(" + ((e.clientX - r.left - r.width / 2) * .18).toFixed(1) + "px," + ((e.clientY - r.top - r.height / 2) * .3).toFixed(1) + "px)";
    });
    b.addEventListener("pointerleave", function () { b.style.transform = ""; });
    b.style.transition = "transform .5s cubic-bezier(.16,1,.3,1), color .5s";
  });

  /* ── Count-up for the stats ── */
  var nums = document.querySelectorAll("[data-count]"), counted = false;

  /* ── One frame loop for everything tied to scroll ── */
  var band = document.querySelector(".marquee-track"), bandX = 0, lastY = scrollY, vel = 0, dir = 1;
  var reel = document.querySelector(".reel"), track = reel && reel.querySelector(".reel-track"),
      cards = reel ? reel.querySelectorAll(".reel-card") : [], rp = reel && reel.querySelector(".reel-progress");
  var spot = document.querySelector(".spot-frame"), spotStage = spot && spot.querySelector(".spot-stage");
  var stats = document.querySelector(".stats");

  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function frame() {
    var y = scrollY, dy = y - lastY; lastY = y;
    vel += (dy - vel) * 0.1; if (dy) dir = dy > 0 ? 1 : -1;

    if (band) {
      var half = band.scrollWidth / 2;
      bandX -= (0.6 + Math.min(Math.abs(vel) * 0.5, 14)) * dir;
      if (bandX <= -half) bandX += half; if (bandX > 0) bandX -= half;
      band.style.transform = "translate3d(" + bandX.toFixed(1) + "px,0,0) skewX(" + clamp(-vel * 0.15, -8, 8).toFixed(2) + "deg)";
    }

    if (reel && wide()) {
      var r = reel.getBoundingClientRect(), span = r.height - innerHeight;
      var p = clamp(-r.top / span, 0, 1), dist = track.scrollWidth - innerWidth;
      track.style.transform = "translate3d(" + (-p * Math.max(dist, 0)).toFixed(1) + "px,0,0)";
      if (rp) rp.style.setProperty("--rp", p.toFixed(3));
      if (r.top < innerHeight && r.bottom > 0) cards.forEach(function (c) {
        var cr = c.getBoundingClientRect(), off = ((cr.left + cr.width / 2) - innerWidth / 2) / innerWidth;
        c.style.setProperty("--ry", (off * -14).toFixed(2) + "deg");
        c.style.setProperty("--sc", (1 - Math.min(Math.abs(off) * .12, .08)).toFixed(3));
        c.firstElementChild.style.setProperty("--px", (off * -40).toFixed(1) + "px");
      });
    }

    if (spot) {
      var sr = spot.getBoundingClientRect(), q = clamp((innerHeight - sr.top) / (innerHeight * .9), 0, 1);
      spot.style.setProperty("--ci", ((1 - q) * 14).toFixed(2) + "%");
      if (spotStage) spotStage.style.setProperty("--ss", (1.18 - q * .18).toFixed(3));
      if (sr.top < innerHeight * .55) spot.classList.add("live");
    }

    if (stats && !counted && stats.getBoundingClientRect().top < innerHeight * .85) {
      counted = true;
      nums.forEach(function (el) {
        var end = parseInt(el.dataset.count, 10) || 0, t0 = performance.now();
        (function step(t) {
          var k = Math.min(1, (t - t0) / 1600);
          el.textContent = Math.round(end * (1 - Math.pow(1 - k, 4)));
          if (k < 1) requestAnimationFrame(step);
        })(t0);
      });
    }

    if (ring && fine) {
      cur.x += (mouse.x - cur.x) * 0.2; cur.y += (mouse.y - cur.y) * 0.2;
      ring.style.setProperty("--cx", cur.x.toFixed(1) + "px");
      ring.style.setProperty("--cy", cur.y.toFixed(1) + "px");
    }
    requestAnimationFrame(frame);
  }
  nums.forEach(function (n) { n.textContent = "0"; });
  requestAnimationFrame(frame);

  /* ── Camera moves on the hero: shutter blink, flash and a focus lock ── */
  if (hero) {
    var blink = buildIris(hero.querySelector(".blink"), false);
    var flash = document.createElement("div"); flash.className = "flash"; flash.setAttribute("aria-hidden", "true"); hero.appendChild(flash);
    var focus = hero.querySelector(".vf-focus"), frameNo = hero.querySelector(".vf-frame");
    var lock = function () {
      if (!focus) return;
      focus.classList.remove("lock"); void focus.offsetWidth;
      focus.style.left = (40 + Math.random() * 30).toFixed(1) + "%"; focus.style.top = (38 + Math.random() * 22).toFixed(1) + "%";
      focus.classList.add("lock");
    };
    document.addEventListener("uwi:slide", function (e) {
      if (frameNo) frameNo.textContent = String(e.detail + 1).padStart(2, "0");
      if (blink) {
        drawIris(blink, 1); blink.classList.add("on");
        tween(170, function (k) { drawIris(blink, 1 - k); }, function () {
          flash.classList.remove("on"); void flash.offsetWidth; flash.classList.add("on");
          tween(320, function (k) { drawIris(blink, 1 - Math.pow(1 - k, 3)); }, function () { blink.classList.remove("on"); });
        });
      }
      setTimeout(lock, 450);
    });
    var firstLock = setInterval(function () { if (root.classList.contains("ready")) { clearInterval(firstLock); setTimeout(lock, 900); } }, 100);
  }

  /* Cursor squeezes like a shutter button on click */
  if (ring && fine) document.addEventListener("pointerdown", function () {
    ring.classList.remove("click"); void ring.offsetWidth; ring.classList.add("click");
  });
})();
