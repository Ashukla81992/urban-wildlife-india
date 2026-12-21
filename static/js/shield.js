/**
 * Image protection — Urban Wildlife India
 *
 * A web page can never fully stop screenshots or a determined copier; this
 * script makes casual saving and copying hard and deters screen capture:
 *  1. No right-click menu, drag, long-press or text selection on photo surfaces.
 *  2. Save, view-source, print and DevTools shortcuts are blocked.
 *  3. Print Screen clears the clipboard and covers the page.
 *  4. The page is veiled while the window is not focused (tab switch, snipping
 *     tools, screen-capture overlays that steal focus).
 *  5. Printing is disabled in CSS (@media print).
 * Photos themselves are CSS backgrounds behind a transparent shield and carry
 * a visible signature watermark.
 */
(function () {
  "use strict";

  var SURFACES = [
    "img", ".img-shield", ".tile", ".photo-stage", ".lightbox",
    ".hero-slides", ".group-card", ".term-card", ".tile-img", ".lb-img",
  ].join(",");

  function onSurface(el) { return el && el.closest && el.closest(SURFACES); }

  var body = document.body;
  var veilTimer;
  function veil(ms) {
    body.classList.add("veiled");
    clearTimeout(veilTimer);
    if (ms) veilTimer = setTimeout(unveil, ms);
  }
  function unveil() { body.classList.remove("veiled"); }

  /* 1 ── Context menu, drag, selection, long-press */
  document.addEventListener("contextmenu", function (e) { if (onSurface(e.target)) e.preventDefault(); });
  document.addEventListener("dragstart", function (e) { if (onSurface(e.target)) e.preventDefault(); });
  document.addEventListener("selectstart", function (e) { if (onSurface(e.target)) e.preventDefault(); });
  document.addEventListener("copy", function (e) {
    if (onSurface(e.target) || onSurface(document.activeElement)) {
      e.preventDefault();
      if (e.clipboardData) e.clipboardData.setData("text/plain", "© Urban Wildlife India. All rights reserved.");
    }
  });

  /* 2 ── Keyboard shortcuts */
  document.addEventListener("keydown", function (e) {
    var ctrl = e.ctrlKey || e.metaKey;
    var k = (e.key || "").toLowerCase();
    if (k === "printscreen") { clip(); veil(1500); return; }
    var blocked =
      k === "f12" ||
      (ctrl && (k === "s" || k === "u" || k === "p")) ||
      (ctrl && e.shiftKey && (k === "i" || k === "c" || k === "j" || k === "s")) ||
      // macOS screenshot combos (Cmd+Shift+3/4/5) — we can only react, not stop them
      (e.metaKey && e.shiftKey && (k === "3" || k === "4" || k === "5"));
    if (blocked) {
      e.preventDefault();
      if (e.metaKey && e.shiftKey) veil(1500);
    }
  });
  document.addEventListener("keyup", function (e) {
    if ((e.key || "").toLowerCase() === "printscreen") { clip(); veil(1500); }
  });

  /* 3 ── Overwrite the clipboard after Print Screen */
  function clip() {
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText("© Urban Wildlife India. Screenshots of these photographs are not permitted.");
      }
    } catch (err) { /* ignore */ }
  }

  /* 4 ── Veil while the page is not focused */
  window.addEventListener("blur", function () { veil(); });
  window.addEventListener("focus", unveil);
  document.addEventListener("visibilitychange", function () {
    if (document.hidden) veil(); else unveil();
  });
  document.addEventListener("click", function (e) {
    if (e.target.closest && e.target.closest(".privacy-veil")) unveil();
  });

  /* 5 ── Print */
  window.addEventListener("beforeprint", function () { veil(); });
  window.addEventListener("afterprint", unveil);
})();
