/**
 * Site editor — Urban Wildlife India
 *
 * Edits a photo's front matter and story straight in the GitHub repository.
 * Reading the photo list needs nothing; saving needs a GitHub token with write
 * access to the repository, so only the owner can change the site.
 * Every value from GitHub is put on the page with textContent / .value, never as HTML.
 */
(function () {
  "use strict";

  var CFG = window.AD_CONFIG || {};
  var API = "https://api.github.com";
  var KEY = "uwi-editor-token";
  var $ = function (id) { return document.getElementById(id); };

  var token = localStorage.getItem(KEY) || sessionStorage.getItem(KEY) || "";
  var live = JSON.parse($("ad-data").textContent || "[]");
  var liveByPath = {};
  live.forEach(function (it) { liveByPath[it.path] = it; });
  var all = [];          // every photo file in the repo: {path, title, species, thumb, live}
  var current = null;    // {path, sha, fm: [lines], body}

  /* ── GitHub helpers ─────────────────────────────────────────── */
  function gh(path, opts) {
    opts = opts || {};
    var headers = { Accept: "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28" };
    if (token) headers.Authorization = "Bearer " + token;
    if (opts.body) headers["Content-Type"] = "application/json";
    return fetch(API + path, { method: opts.method || "GET", headers: headers, body: opts.body })
      .then(function (r) {
        return r.json().catch(function () { return {}; }).then(function (j) {
          if (!r.ok) { var e = new Error(j.message || ("GitHub error " + r.status)); e.status = r.status; throw e; }
          return j;
        });
      });
  }
  function b64decode(s) {
    var bin = atob(s.replace(/\n/g, ""));
    var bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    return new TextDecoder().decode(bytes);
  }
  function b64encode(str) {
    var bytes = new TextEncoder().encode(str), bin = "";
    for (var i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
    return btoa(bin);
  }

  /* ── Sign in ────────────────────────────────────────────────── */
  function signIn(t, remember) {
    token = t;
    return gh("/repos/" + CFG.repo).then(function (repo) {
      if (!repo.permissions || !repo.permissions.push) throw new Error("This token cannot write to " + CFG.repo + ".");
      (remember ? localStorage : sessionStorage).setItem(KEY, t);
      return gh("/user").catch(function () { return {}; });
    }).then(function (user) {
      $("ad-user").textContent = user.login ? "Signed in as " + user.login : "Signed in";
      $("ad-signout").hidden = false;
      $("ad-login").hidden = true;
      $("ad-app").hidden = false;
      return loadTree();
    });
  }

  function signOut() {
    localStorage.removeItem(KEY); sessionStorage.removeItem(KEY);
    token = ""; location.reload();
  }

  $("ad-form-login").addEventListener("submit", function (e) {
    e.preventDefault();
    var msg = $("ad-login-msg");
    msg.textContent = "Checking…";
    signIn($("ad-token").value.trim(), $("ad-remember").checked).then(function () { msg.textContent = ""; })
      .catch(function (err) { token = ""; msg.textContent = err.status === 401 ? "That token was not accepted." : err.message; });
  });
  $("ad-signout").addEventListener("click", signOut);

  /* ── Photo list ─────────────────────────────────────────────── */
  function loadTree() {
    $("ad-count").textContent = "Loading…";
    return gh("/repos/" + CFG.repo + "/git/trees/" + encodeURIComponent(CFG.branch) + "?recursive=1").then(function (tree) {
      var re = /^content\/(gallery|moments)\/[^/]+\/index\.md$/;
      all = tree.tree.filter(function (n) { return re.test(n.path); }).map(function (n) {
        var l = liveByPath[n.path];
        var dir = n.path.replace(/index\.md$/, "");
        return {
          path: n.path,
          slug: dir.split("/")[2],
          title: l ? l.title : dir.split("/")[2],
          species: l ? l.species : "",
          thumb: l && l.thumb ? l.thumb : "https://raw.githubusercontent.com/" + CFG.repo + "/" + CFG.branch + "/" + encodeURI(dir) + "cover.webp",
          url: l ? l.url : "",
          spotlight: !!(l && l.spotlight),
          live: !!l,
        };
      });
      render();
    });
  }

  function render() {
    var q = $("ad-q").value.trim().toLowerCase();
    var show = $("ad-show").value;
    var grid = $("ad-grid");
    grid.textContent = "";
    var n = 0;
    all.forEach(function (it) {
      if (show === "live" && !it.live) return;
      if (show === "hidden" && it.live) return;
      if (q && (it.title + " " + it.species + " " + it.slug).toLowerCase().indexOf(q) === -1) return;
      n++;
      var card = document.createElement("button");
      card.type = "button";
      card.className = "ad-card" + (it.live ? "" : " is-hidden");
      var img = document.createElement("span");
      img.className = "ad-thumb";
      img.dataset.src = it.thumb;
      var t = document.createElement("strong"); t.textContent = it.title;
      var s = document.createElement("small"); s.textContent = it.live ? (it.species || it.slug) : "Hidden · " + it.slug;
      card.appendChild(img); card.appendChild(t); card.appendChild(s);
      card.addEventListener("click", function () { openEditor(it); });
      grid.appendChild(card);
    });
    $("ad-count").textContent = n + " photos";
    lazy();
  }
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (e.isIntersecting) { e.target.style.backgroundImage = "url('" + e.target.dataset.src + "')"; io.unobserve(e.target); }
    });
  }, { rootMargin: "400px" }) : null;
  function lazy() {
    document.querySelectorAll(".ad-thumb").forEach(function (el) {
      if (io) io.observe(el); else el.style.backgroundImage = "url('" + el.dataset.src + "')";
    });
  }
  $("ad-q").addEventListener("input", render);
  $("ad-show").addEventListener("change", render);

  /* ── Front matter (simple YAML: one key per line) ───────────── */
  function parse(text) {
    var m = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/);
    if (!m) return { fm: [], body: text };
    return { fm: m[1].split(/\r?\n/), body: m[2].replace(/^\n+/, "") };
  }
  function getRaw(fm, key) {
    var re = new RegExp("^" + key + ":\\s*(.*)$");
    for (var i = 0; i < fm.length; i++) { var m = fm[i].match(re); if (m) return m[1]; }
    return null;
  }
  function getStr(fm, key) {
    var v = getRaw(fm, key);
    if (v === null || v === "") return "";
    try { if (v[0] === '"') return JSON.parse(v); } catch (e) { /* fall through */ }
    return v.replace(/^'(.*)'$/, "$1");
  }
  function getList(fm, key) {
    var v = getRaw(fm, key);
    if (!v) return [];
    try { return JSON.parse(v); } catch (e) { return v.replace(/^\[|\]$/g, "").split(",").map(function (x) { return x.trim().replace(/^["']|["']$/g, ""); }).filter(Boolean); }
  }
  function setLine(fm, key, value) {
    var re = new RegExp("^" + key + ":");
    var line = key + ": " + value;
    for (var i = 0; i < fm.length; i++) if (re.test(fm[i])) { fm[i] = line; return; }
    var at = fm.findIndex(function (l) { return /^draft:/.test(l); });
    if (at === -1) fm.push(line); else fm.splice(at, 0, line);
  }
  function removeLine(fm, key) {
    var re = new RegExp("^" + key + ":");
    for (var i = fm.length - 1; i >= 0; i--) if (re.test(fm[i])) fm.splice(i, 1);
  }
  var q = function (s) { return JSON.stringify(s || ""); };
  var list = function (arr) { return JSON.stringify(arr.filter(Boolean)); };

  /* ── Editor ─────────────────────────────────────────────────── */
  var form = $("ad-edit");
  function field(name) { return form.elements[name]; }

  function openEditor(it) {
    $("ad-modal").hidden = false;
    $("ad-edit-msg").textContent = "Loading…";
    $("ad-path").textContent = it.path;
    $("ad-img").style.backgroundImage = "url('" + it.thumb + "')";
    $("ad-save").disabled = true;
    var isMoment = it.path.indexOf("content/moments/") === 0;
    form.classList.toggle("is-moment", isMoment);
    gh("/repos/" + CFG.repo + "/contents/" + encodeURI(it.path) + "?ref=" + encodeURIComponent(CFG.branch)).then(function (f) {
      var p = parse(b64decode(f.content));
      current = { item: it, path: it.path, sha: f.sha, fm: p.fm, body: p.body };
      var fm = p.fm;
      ["title", "common_name", "scientific_name", "location", "caption"].forEach(function (k) { field(k).value = getStr(fm, k); });
      field("places").value = getList(fm, "places").join(", ");
      field("animals").value = getList(fm, "animals").join(", ");
      field("categories").value = getList(fm, "categories")[0] || "Birds";
      var cols = getList(fm, "colours");
      form.querySelectorAll('input[name="colours"]').forEach(function (c) { c.checked = cols.indexOf(c.value) > -1; });
      field("draft").checked = getRaw(fm, "draft") === "true";
      field("featured").checked = getRaw(fm, "featured") === "true";
      field("featured_order").value = getRaw(fm, "featured_order") || "";
      field("spotlight").checked = getRaw(fm, "spotlight") === "true";
      field("body").value = p.body.trim();
      $("ad-edit-msg").textContent = "";
      $("ad-save").disabled = false;
      field("title").focus();
    }).catch(function (err) { $("ad-edit-msg").textContent = err.message; });
  }

  function closeEditor() { $("ad-modal").hidden = true; current = null; }
  $("ad-cancel").addEventListener("click", closeEditor);
  $("ad-modal").addEventListener("click", function (e) { if (e.target === $("ad-modal")) closeEditor(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !$("ad-modal").hidden) closeEditor(); });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!current) return;
    var fm = current.fm.slice();
    var isMoment = current.path.indexOf("content/moments/") === 0;
    setLine(fm, "title", q(field("title").value.trim()));
    setLine(fm, "caption", q(field("caption").value.trim()));
    if (!isMoment) {
      setLine(fm, "common_name", q(field("common_name").value.trim()));
      setLine(fm, "scientific_name", q(field("scientific_name").value.trim()));
      var sci = field("scientific_name").value.trim();
      setLine(fm, "species", q(field("common_name").value.trim() + (sci ? " (" + sci + ")" : "")));
      setLine(fm, "location", q(field("location").value.trim()));
      setLine(fm, "places", list(field("places").value.split(",").map(function (s) { return s.trim(); })));
      setLine(fm, "animals", list(field("animals").value.split(",").map(function (s) { return s.trim(); })));
      setLine(fm, "categories", list([field("categories").value]));
      var cols = [];
      form.querySelectorAll('input[name="colours"]:checked').forEach(function (c) { cols.push(c.value); });
      setLine(fm, "colours", list(cols));
      if (field("featured").checked) {
        setLine(fm, "featured", "true");
        setLine(fm, "featured_order", String(parseInt(field("featured_order").value, 10) || 50));
      } else { removeLine(fm, "featured"); removeLine(fm, "featured_order"); }
      if (field("spotlight").checked) setLine(fm, "spotlight", "true"); else removeLine(fm, "spotlight");
    }
    setLine(fm, "draft", field("draft").checked ? "true" : "false");
    var text = "---\n" + fm.join("\n") + "\n---\n" + field("body").value.trim() + "\n";

    var msg = $("ad-edit-msg");
    msg.textContent = "Saving…";
    $("ad-save").disabled = true;
    gh("/repos/" + CFG.repo + "/contents/" + encodeURI(current.path), {
      method: "PUT",
      body: JSON.stringify({
        message: "Edit " + current.item.slug + " in the site editor",
        content: b64encode(text),
        sha: current.sha,
        branch: CFG.branch,
      }),
    }).then(function (res) {
      current.sha = res.content.sha;
      current.fm = fm;
      current.item.title = field("title").value.trim();
      current.item.species = field("common_name").value.trim();
      msg.textContent = "Saved. The live site updates in a few minutes.";
      $("ad-save").disabled = false;
      var me = current.item;
      me.spotlight = field("spotlight").checked;
      render();
      if (me.spotlight) return clearOtherSpotlights(me);
    }).then(function (moved) {
      if (moved) msg.textContent += " The Spotlight moved here from " + moved + ".";
    }).catch(function (err) {
      $("ad-save").disabled = false;
      msg.textContent = err.status === 409 ? "This photo changed on GitHub since you opened it. Close and open it again." : "Not saved: " + err.message;
    });
  });

  // Only one photo is the Spotlight: untick it on any other photo.
  function clearOtherSpotlights(me) {
    var others = all.filter(function (it) { return it.spotlight && it !== me; });
    return others.reduce(function (chain, it) {
      return chain.then(function (done) {
        var url = "/repos/" + CFG.repo + "/contents/" + encodeURI(it.path);
        return gh(url + "?ref=" + encodeURIComponent(CFG.branch)).then(function (f) {
          var p = parse(b64decode(f.content));
          removeLine(p.fm, "spotlight");
          var text = "---\n" + p.fm.join("\n") + "\n---\n" + p.body.trim() + "\n";
          return gh(url, { method: "PUT", body: JSON.stringify({
            message: "Move the Spotlight away from " + it.slug, content: b64encode(text), sha: f.sha, branch: CFG.branch }) });
        }).then(function () { it.spotlight = false; return (done ? done + ", " : "") + it.title; });
      });
    }, Promise.resolve(""));
  }

  /* ── Start ──────────────────────────────────────────────────── */
  if (token) {
    signIn(token, !!localStorage.getItem(KEY)).catch(function () {
      localStorage.removeItem(KEY); sessionStorage.removeItem(KEY); token = "";
    });
  }
})();
