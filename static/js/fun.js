/**
 * Fun layer — Urban Wildlife India
 * Scroll reveals, a scroll progress bar, fireflies over the hero, count-up stats
 * and a gentle 3D tilt on group cards. Nothing runs for reduced-motion users.
 */
(function () {
  "use strict";
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Scroll progress bar */
  var bar = document.querySelector(".scroll-progress");
  if (bar) {
    var tick = false;
    var update = function () {
      var h = document.documentElement.scrollHeight - innerHeight;
      bar.style.setProperty("--p", h > 0 ? Math.min(1, scrollY / h).toFixed(4) : 0);
      tick = false;
    };
    addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }

  if (still) return;

  /* Scroll reveal for tiles, cards, sections */
  var targets = document.querySelectorAll(
    ".bento .tile, .group-card, .colour-pill, .term-card, .spotlight, .stats > div, .section-head, .photo-info > *"
  );
  if ("IntersectionObserver" in window && targets.length) {
    var seen = new IntersectionObserver(function (entries) {
      // stagger the items that appear together
      var batch = entries.filter(function (e) { return e.isIntersecting; });
      batch.forEach(function (e, i) {
        e.target.style.setProperty("--delay", Math.min(i * 0.06, 0.5) + "s");
        e.target.classList.add("in");
        seen.unobserve(e.target);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    targets.forEach(function (el) {
      if (el.getBoundingClientRect().top < innerHeight * 0.92) return; // already on screen: no flash
      el.classList.add("reveal");
      el.style.setProperty("--rot", (Math.random() * 4 - 2).toFixed(2) + "deg");
      seen.observe(el);
    });
    // tiles re-shown by the filters should not stay invisible
    document.addEventListener("click", function (e) {
      if (e.target.closest && e.target.closest(".filterbar")) {
        setTimeout(function () {
          document.querySelectorAll(".bento .tile.reveal:not(.in)").forEach(function (t) {
            if (t.getBoundingClientRect().top < innerHeight) t.classList.add("in");
          });
        }, 50);
      }
    });
  }

  /* Fireflies */
  var ff = document.querySelector(".fireflies");
  if (ff) {
    var colours = ["#fff27a", "#b8f24a", "#2ee6c5", "#ffc93c"];
    var n = innerWidth < 640 ? 14 : 28;
    for (var i = 0; i < n; i++) {
      var s = document.createElement("span");
      var st = s.style;
      st.setProperty("--x", (Math.random() * 100).toFixed(1) + "%");
      st.setProperty("--y", (20 + Math.random() * 75).toFixed(1) + "%");
      st.setProperty("--s", (3 + Math.random() * 4).toFixed(1) + "px");
      st.setProperty("--d", (6 + Math.random() * 8).toFixed(1) + "s");
      st.setProperty("--delay", (-Math.random() * 10).toFixed(1) + "s");
      st.setProperty("--dx", (Math.random() * 120 - 60).toFixed(0) + "px");
      st.setProperty("--dy", (Math.random() * -90 - 10).toFixed(0) + "px");
      st.setProperty("--fc", colours[i % colours.length]);
      ff.appendChild(s);
    }
  }

  /* Count-up stats */
  var nums = document.querySelectorAll("[data-count]");
  if (nums.length && "IntersectionObserver" in window) {
    var counter = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        counter.unobserve(e.target);
        var el = e.target, end = parseInt(el.dataset.count, 10) || 0, t0 = performance.now(), dur = 1400;
        (function step(t) {
          var k = Math.min(1, (t - t0) / dur);
          el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3)));
          if (k < 1) requestAnimationFrame(step);
        })(t0);
      });
    }, { threshold: 0.5 });
    nums.forEach(function (n) { n.textContent = "0"; counter.observe(n); });
  }

  /* 3D tilt on group cards (mouse only) */
  if (window.matchMedia("(hover: hover)").matches) {
    document.querySelectorAll(".tilt").forEach(function (card) {
      card.addEventListener("mousemove", function (e) {
        var r = card.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        card.style.transform = "perspective(700px) rotateY(" + (x * 12).toFixed(2) + "deg) rotateX(" + (-y * 12).toFixed(2) + "deg) translateY(-4px)";
      });
      card.addEventListener("mouseleave", function () { card.style.transform = ""; });
    });
  }
})();
