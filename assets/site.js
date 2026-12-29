// Avatar Live — the bar, the languages, light and dark, and the films. Every page can be read without this file.
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");
  var still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var all = function (q, from) { return [].slice.call((from || document).querySelectorAll(q)); };

  // Light and dark: the system's until someone picks one here; kept in this browser.
  var theme = document.querySelector("[data-theme-toggle]");
  if (theme) theme.addEventListener("click", function () {
    var now = doc.dataset.theme || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    doc.dataset.theme = now === "dark" ? "light" : "dark";
    try { localStorage.setItem("al-theme", doc.dataset.theme); } catch (e) {}
  });

  // The menu under the bar on a phone.
  var more = document.querySelector("[data-nav-toggle]"), sheet = document.getElementById("nav-sheet");
  function menu(open) { more.setAttribute("aria-expanded", String(open)); sheet.classList.toggle("open", open); }
  if (more && sheet) {
    more.addEventListener("click", function () { menu(more.getAttribute("aria-expanded") !== "true"); });
    sheet.addEventListener("click", function (e) { if (e.target.closest("a")) menu(false); });
  }
  document.addEventListener("click", function (e) {
    all("details.nav-lang[open]").forEach(function (d) { if (!d.contains(e.target)) d.open = false; });
    if (sheet && sheet.classList.contains("open") && !e.target.closest(".nav")) menu(false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    all("details.nav-lang[open]").forEach(function (d) { d.open = false; d.querySelector("summary").focus(); });
    if (sheet && sheet.classList.contains("open")) { menu(false); more.focus(); }
  });

  // The footer's lists are closed on a phone and open beside each other on a wide screen.
  var wide = matchMedia("(min-width: 834px)");
  function columns() { all(".foot-col").forEach(function (d) { d.open = wide.matches; }); }
  columns(); wide.addEventListener("change", columns);

  // Films: a film gets its files when it comes near the screen, plays while it is seen, and has a button that stops it.
  // With reduced motion nothing plays by itself: the still picture stays until the button is pressed.
  var ICONS = { pause: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="6" width="3.6" height="12" rx="1.2"/><rect x="13.4" y="6" width="3.6" height="12" rx="1.2"/></svg>',
    play: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M8.6 6.7v10.6c0 .8.9 1.3 1.6.9l8.2-5.3c.6-.4.6-1.3 0-1.7l-8.2-5.3c-.7-.5-1.6 0-1.6.8z"/></svg>' };
  function fetchFilm(v) {
    if (v.dataset.ready) return;
    v.dataset.ready = "1";
    var tall = matchMedia("(max-width: 734px)").matches && v.querySelector("source[data-tall]");
    all("source", v).forEach(function (s) {
      if (tall && !s.hasAttribute("data-tall")) { s.remove(); return; }
      if (!tall && s.hasAttribute("data-tall")) { s.remove(); return; }
      s.src = s.dataset.src;
    });
    v.preload = "auto"; v.load();
  }
  function play(v) { fetchFilm(v); var p = v.play(); if (p && p.catch) p.catch(function () {}); }
  function button(v, group) {  // one button for all the films of its group
    var b = document.createElement("button");
    b.type = "button"; b.className = "film-btn";
    function show() { var on = !v.dataset.stopped; b.innerHTML = ICONS[on ? "pause" : "play"]; b.setAttribute("aria-label", v.dataset[on ? "pause" : "play"]); b.classList.toggle("stopped", !on); }
    b.addEventListener("click", function () {
      var on = v.dataset.stopped; group.forEach(function (f) { if (on) { delete f.dataset.stopped; play(f); } else { f.dataset.stopped = "1"; f.pause(); } });
      show();
    });
    show(); v.parentNode.insertBefore(b, v.nextSibling);
  }
  var films = all("video.loop");
  films.forEach(function (v) { if (still) v.dataset.stopped = "1"; var one = v.closest("[data-one-button]"); if (!one || !one.querySelector(".wall") && one.querySelector("video.loop") === v) button(v, one ? all("video.loop", one) : [v]); });

  // Cards whose pictures run past: they run while they are seen, and one button beside the arrows stops everything in the shelf.
  all(".shelf").forEach(function (shelf) {
    var walls = all(".wall", shelf), nav = shelf.querySelector(".shelf-nav"), on = !still, words = document.querySelector("video.loop");
    if (!walls.length || !nav || !words) return;
    var b = document.createElement("button");
    b.type = "button"; b.className = "shelf-stop"; nav.insertBefore(b, nav.firstChild);
    function show() { b.innerHTML = ICONS[on ? "pause" : "play"]; b.setAttribute("aria-label", words.dataset[on ? "pause" : "play"]); shelf.classList.toggle("running", on); }
    b.addEventListener("click", function () {
      on = !on; show();
      all("video.loop", shelf).forEach(function (v) { if (on) { delete v.dataset.stopped; play(v); } else { v.dataset.stopped = "1"; v.pause(); } });
    });
    show();
    if (!("IntersectionObserver" in window)) return;
    new IntersectionObserver(function (l, o) { if (l[0].isIntersecting) { o.disconnect(); all(".wall img", shelf).forEach(function (i) { i.loading = "eager"; }); } }, { rootMargin: "60% 0px" }).observe(shelf);
    var seen = new IntersectionObserver(function (l) { l.forEach(function (e) { e.target.classList.toggle("seen", e.isIntersecting); }); }, { threshold: .15 });
    walls.forEach(function (w) { seen.observe(w); });
  });
  if (films.length && "IntersectionObserver" in window) {
    var near = new IntersectionObserver(function (list) { list.forEach(function (e) { if (e.isIntersecting && !still) { fetchFilm(e.target); near.unobserve(e.target); } }); }, { rootMargin: "60% 0px" });
    var seen = new IntersectionObserver(function (list) { list.forEach(function (e) { var v = e.target; if (e.isIntersecting && !v.dataset.stopped) play(v); else v.pause(); }); }, { threshold: .15 });
    films.forEach(function (v) { near.observe(v); seen.observe(v); });
  }
})();
