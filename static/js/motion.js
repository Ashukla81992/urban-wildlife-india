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

  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  /* Reveals. A clipped element has no visible area, so IntersectionObserver
     never sees it; a light scroll check on the pending ones is used instead. */
  var pending = [];
  function cue(list, cls) {
    document.querySelectorAll(list).forEach(function (el) { el.classList.add(cls); pending.push(el); });
  }
  cue(".bento .tile, .gc-plate, .spot-frame, .term-card", "cue");
  cue(".section-head, .spot-copy, .stats > div, .colour-pill, .photo-info > *, .footer-inner > *", "fade-cue");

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
})();
