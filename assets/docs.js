// Avatar Live — the guide: its contents on a phone, the place in the page, the search, large pictures, copying.
(function () {
  "use strict";
  var all = function (q, from) { return [].slice.call((from || document).querySelectorAll(q)); };
  var svg = function (d) { return '<svg class="i" viewBox="0 0 24 24" aria-hidden="true">' + d + "</svg>"; };
  var CLOSE = svg('<path d="M6 6l12 12M18 6L6 18"/>'), FIND = svg('<circle cx="10.8" cy="10.8" r="6.3"/><path d="M15.5 15.5L20.5 20.5"/>');

  // The contents slide in from the left on a narrow screen.
  var side = document.getElementById("side"), open = document.querySelector("[data-side-toggle]");
  function contents(on) { side.classList.toggle("open", on); open.setAttribute("aria-expanded", String(on)); if (on) { var c = side.querySelector("[aria-current]"); if (c) c.scrollIntoView({ block: "center" }); } }
  if (side && open) {
    open.addEventListener("click", function () { contents(!side.classList.contains("open")); });
    document.querySelector("[data-side-close]").addEventListener("click", function () { contents(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && side.classList.contains("open")) { contents(false); open.focus(); } });
    var here = side.querySelector("[aria-current]");
    if (here && here.offsetTop > side.clientHeight - 80) side.scrollTop = here.offsetTop - side.clientHeight / 2;
  }

  // "On this page" follows the reading.
  var links = all(".toc a");
  if (links.length) {
    var heads = links.map(function (a) { return document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1))); });
    var wait = false, spy = function () {
      wait = false;
      var at = 0;
      heads.forEach(function (h, i) { if (h && h.getBoundingClientRect().top <= 140) at = i; });
      if (scrollY + innerHeight >= document.documentElement.scrollHeight - 4) at = links.length - 1;
      links.forEach(function (a, i) { if (a.classList.toggle("on", i === at) && i === at) { var t = a.closest(".toc"); if (a.offsetTop < t.scrollTop + 60 || a.offsetTop > t.scrollTop + t.clientHeight - 60) t.scrollTop = a.offsetTop - t.clientHeight / 2; } });
    };
    addEventListener("scroll", function () { if (!wait) { wait = true; requestAnimationFrame(spy); } }, { passive: true });
    spy();
  }

  // An address into a folded part (an old version) opens it first.
  function unfold() {
    var to; try { to = document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (e) {}
    var fold = to && to.closest("details");
    if (fold && !fold.open) { fold.open = true; to.scrollIntoView({ behavior: "instant" }); }
  }
  addEventListener("hashchange", unfold); unfold();
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (a && a.getAttribute("href") === location.hash) unfold();
    var small = a && a.closest(".toc-small"); if (small) small.open = false;
    all(".tabs-small[open]").forEach(function (d) { if (!d.contains(e.target)) d.open = false; });
  });

  all("[data-copy]").forEach(function (b) {
    var words = b.textContent;
    b.addEventListener("click", function () {
      navigator.clipboard.writeText(b.parentNode.querySelector("pre").textContent.trim()).then(function () {
        b.textContent = b.dataset.done; setTimeout(function () { b.textContent = words; }, 1600);
      });
    });
  });

  // A picture opens large over the page; without a dialog it opens as a file, as its link says.
  if (window.HTMLDialogElement) document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a.zoom");
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault();
    var d = document.createElement("dialog"), img = document.createElement("img"), x = document.createElement("button");
    d.className = "look"; img.src = a.href; img.alt = a.querySelector("img").alt; x.type = "button"; x.innerHTML = CLOSE; x.setAttribute("aria-label", document.documentElement.lang === "ko" ? "닫기" : "Close");
    d.appendChild(img); d.appendChild(x); document.body.appendChild(d);
    d.addEventListener("click", function () { d.close(); });
    d.addEventListener("close", function () { d.remove(); a.focus(); });
    d.showModal();
  });

  // The search: one file with the words of every page of this language, read when it is first opened.
  var starts = all("[data-search]");
  if (!starts.length || !window.HTMLDialogElement) return;
  var words = JSON.parse(document.getElementById("find-words").textContent), box, input, list, pages, at = -1;
  var fold = function (s) { return s.normalize("NFKC").toLowerCase(); };
  var esc = function (s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  function make() {
    box = document.createElement("dialog"); box.className = "find"; box.setAttribute("aria-label", words.search);
    box.innerHTML = '<div class="find-top">' + FIND + '<input type="search" autocomplete="off" spellcheck="false" placeholder="' + esc(words.search) + '" aria-label="' + esc(words.search) + '"><button class="find-x" type="button" aria-label="' + esc(words.close) + '">' + CLOSE + '</button></div><div class="find-list" aria-live="polite"></div>';
    document.body.appendChild(box);
    input = box.querySelector("input"); list = box.querySelector(".find-list");
    box.querySelector(".find-x").addEventListener("click", function () { box.close(); });
    box.addEventListener("click", function (e) { if (e.target === box) box.close(); if (e.target.closest("a")) box.close(); });
    input.addEventListener("input", look);
    input.addEventListener("keydown", function (e) {
      var rows = all("a", list);
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault(); if (!rows.length) return;
        at = (at + (e.key === "ArrowDown" ? 1 : -1) + rows.length) % rows.length;
        rows.forEach(function (r, i) { r.classList.toggle("on", i === at); }); rows[at].scrollIntoView({ block: "nearest" });
      } else if (e.key === "Enter" && !e.isComposing && rows.length) { e.preventDefault(); rows[Math.max(at, 0)].click(); }
    });
  }
  function start() {
    if (!box) make();
    if (!pages) fetch("search.json?v=" + words.v).then(function (r) { return r.json(); }).then(function (rows) {
      pages = [];
      rows.forEach(function (p) { p[5].forEach(function (s, i) { pages.push({ page: p[0], title: p[1], icon: p[2], where: p[3], id: s[0], head: s[1], text: s[2], ft: fold(p[1]), fh: fold(s[1]), fx: fold(s[2]), fk: fold(p[4] + " " + p[3]), first: i === 0 }); }); });
      look();
    });
    box.showModal(); input.select(); look();
  }
  function count(hay, needle) { var n = 0, i = -1; while ((i = hay.indexOf(needle, i + 1)) >= 0 && n < 5) n++; return n; }
  function mark(s, terms) {
    var f = fold(s); if (f.length !== s.length) return esc(s);
    var on = []; terms.forEach(function (t) { var i = -1; while ((i = f.indexOf(t, i + 1)) >= 0) for (var k = 0; k < t.length; k++) on[i + k] = 1; });
    var out = "", open = false;
    for (var i = 0; i < s.length; i++) { if (!!on[i] !== open) { out += open ? "</mark>" : "<mark>"; open = !open; } out += esc(s[i]); }
    return out + (open ? "</mark>" : "");
  }
  function look() {
    at = -1;
    var terms = fold(input.value).split(/\s+/).filter(Boolean);
    if (!terms.length) { list.innerHTML = '<p class="find-empty">' + esc(words.hint) + "</p>"; return; }
    if (!pages) return;
    var found = [];
    pages.forEach(function (s) {
      var score = 0;
      for (var i = 0; i < terms.length; i++) {
        var t = terms[i], n = (s.first ? 40 : 4) * (s.ft.indexOf(t) >= 0) + (s.first ? 24 : 0) * (s.fk.indexOf(t) >= 0) + 22 * (s.fh.indexOf(t) >= 0) + 8 * (s.fh === t) + 2 * count(s.fx, t);
        if (!n) return; score += n;
      }
      found.push([score, s]);
    });
    found.sort(function (a, b) { return b[0] - a[0]; });
    var per = {}, rows = found.filter(function (f) { per[f[1].page] = (per[f[1].page] || 0) + 1; return per[f[1].page] <= 3; }).slice(0, 14);
    list.innerHTML = rows.length ? rows.map(function (f) {
      var s = f[1], i = Math.min.apply(null, terms.map(function (t) { var k = s.fx.indexOf(t); return k < 0 ? 1e9 : k; })), from = i > 1e8 ? 0 : Math.max(0, i - 36), bit = (from ? "…" : "") + s.text.slice(from, from + 150);
      return '<a href="' + s.page + ".html" + (s.id ? "#" + encodeURIComponent(s.id) : "") + '"><img class="appicon" src="../assets/icons/' + ({ Help: "App", License: "App" }[s.icon] || s.icon) + '.webp" alt=""><b>' + mark(s.title, terms) + (s.head ? "<i>›</i>" + mark(s.head, terms) : "") + "</b><span>" + mark(bit, terms) + "</span></a>";
    }).join("") : '<p class="find-empty">' + esc(words.none) + "</p>";
  }
  starts.forEach(function (b) { b.addEventListener("click", start); });
  addEventListener("keydown", function (e) {
    if ((e.key.toLowerCase() === "k" && (e.ctrlKey || e.metaKey)) || (e.key === "/" && !/^(INPUT|TEXTAREA)$/.test((document.activeElement || {}).tagName))) { e.preventDefault(); if (!box || !box.open) start(); }
  });
})();
