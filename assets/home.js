// Avatar Live — the homepage's scenes. Everything is readable and shown without this file.
(function () {
  "use strict";
  var all = function (q, from) { return [].slice.call((from || document).querySelectorAll(q)); };
  var still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  function once(el, at, run) {
    if (!("IntersectionObserver" in window)) return run();
    var o = new IntersectionObserver(function (l) { if (l[0].isIntersecting) { o.disconnect(); run(); } }, { threshold: at }); o.observe(el);
  }

  var rising = all(".ch-head, .stage, .figure, .shelf, .lamp-face, .app, .plan");
  if (!still && "IntersectionObserver" in window) {
    var up = new IntersectionObserver(function (l) { l.forEach(function (e) { if (e.isIntersecting) { up.unobserve(e.target); e.target.classList.add("in"); } }); }, { rootMargin: "0px 0px -8% 0px" });
    rising.forEach(function (el) { el.classList.add("rise"); up.observe(el); });
  }

  // Two pictures with a line between: the line is a range input, so keys and touch work by themselves.
  all("[data-compare]").forEach(function (box) {
    var input = box.querySelector("input"), a = box.querySelector(".tag-a"), b = box.querySelector(".tag-b"), touched = false;
    function put(v) {
      var x = v / 100 * box.offsetWidth;
      box.style.setProperty("--at", v + "%");
      a.classList.toggle("off", x - 20 < a.offsetLeft + a.offsetWidth); // the handle has reached the word, whose picture is nearly gone
      b.classList.toggle("off", x + 20 > b.offsetLeft);
    }
    input.addEventListener("input", function () { touched = true; put(input.value); });
    if (!still) once(box, .6, function () {
      var t0 = performance.now();
      (function step(t) {
        if (touched) return;
        var p = Math.min((t - t0) / 2400, 1), v = 50 + 32 * Math.sin(p * Math.PI * 2) * (1 - p * .2);
        put(v); input.value = v; if (p < 1) requestAnimationFrame(step); else { put(50); input.value = 50; }
      })(t0);
    });
  });

  // The outfit: the file drops, the new clothes are on, and the dots change their colour.
  all("[data-dress]").forEach(function (box) {
    var looks = all(":scope > div[class^=look-]", box), dots = all("[data-look]", box), wait;
    function show(n) { looks.forEach(function (d, i) { d.toggleAttribute("data-on", i === n || (n > 0 && i === 1)); }); dots.forEach(function (d) { d.setAttribute("aria-pressed", String(+d.dataset.look === n)); }); }
    function run() {
      clearTimeout(wait); show(0);
      if (still) return show(1);
      box.classList.remove("drop"); void box.offsetWidth; box.classList.add("drop");
      wait = setTimeout(function () { show(1); }, 1250);
    }
    dots.forEach(function (d) { d.addEventListener("click", function () { clearTimeout(wait); show(+d.dataset.look); }); });
    box.querySelector("[data-again]").addEventListener("click", run);
    once(box, .55, run);
  });

  // The light on the map: 36 pictures, one for every ten degrees around the avatar.
  all("[data-lamp]").forEach(function (box) {
    var urls = box.dataset.frames.split(" "), img = box.querySelector(".lamp-face img"), map = box.querySelector(".map-in"), kept = [], at = 32, held = 40, busy = false;
    img.removeAttribute("srcset");
    function put(deg) {
      deg = (Math.round(deg) + 360) % 360; held = deg; map.style.setProperty("--a", deg + "deg");
      var step = Math.round(deg / 10) % 36, n = (36 - step) % 36;  // the map counts from the camera to the right, the pictures go round clockwise as seen from above
      map.setAttribute("aria-valuenow", step * 10);
      if (n !== at) { at = n; img.src = urls[n]; }
    }
    function angle(e) { var r = map.getBoundingClientRect(); return Math.atan2(e.clientX - r.left - r.width / 2, e.clientY - r.top - r.height / 2) * 180 / Math.PI; }
    map.addEventListener("pointerdown", function (e) { busy = true; map.setPointerCapture(e.pointerId); put(angle(e)); });
    map.addEventListener("pointermove", function (e) { if (map.hasPointerCapture(e.pointerId)) put(angle(e)); });
    map.addEventListener("keydown", function (e) { var d = { ArrowRight: 10, ArrowUp: 10, ArrowLeft: -10, ArrowDown: -10 }[e.key]; if (d) { e.preventDefault(); busy = true; put(Math.round(held / 10) * 10 + d); } });
    once(box, .01, function () { urls.forEach(function (u) { var i = new Image(); i.src = u; kept.push(i); }); });
    if (!still) once(box, .6, function () {
      Promise.all(kept.map(function (i) { return i.decode().catch(function () {}); })).then(function () {
        var t0 = performance.now();
        (function step(t) { if (busy) return; var p = Math.min((t - t0) / 5200, 1); put(40 + 360 * (p < .5 ? 2 * p * p : 1 - Math.pow(2 - 2 * p, 2) / 2)); if (p < 1) requestAnimationFrame(step); })(t0);
      });
    });
  });

  all("[data-ask]").forEach(function (box) {
    var b = box.querySelector("[data-apply]");
    b.addEventListener("click", function () { b.textContent = b.dataset[box.classList.toggle("done") ? "againText" : "applyText"]; });
  });

  // Three avatars side by side; on a phone they are moved sideways one by one, and the middle one is first.
  all("[data-row]").forEach(function (row) {
    var stop = all("i", row), wide = false;
    function fit() {
      var is = row.scrollWidth > row.clientWidth + 8;
      if (is && !wide) row.scrollLeft = stop[1].offsetLeft - stop[0].offsetLeft + (stop[1].offsetWidth - stop[0].offsetWidth) / 2;
      wide = is; if (is) row.tabIndex = 0; else row.removeAttribute("tabindex");
    }
    addEventListener("resize", fit); fit();
  });

  // The cards that are leafed through: the two buttons move by one card, and stand still at the ends.
  all("[data-shelf]").forEach(function (box) {
    var row = box.querySelector(".shelf-in"), buttons = all("[data-by]", box), cards = all(".card", box);
    function ends() {
      var most = row.scrollWidth - row.clientWidth; box.classList.toggle("whole", most < 8);
      buttons[0].disabled = row.scrollLeft < 8; buttons[1].disabled = row.scrollLeft > most - 8;
    }
    buttons.forEach(function (b) { b.addEventListener("click", function () {
      var step = cards.length > 1 ? cards[1].offsetLeft - cards[0].offsetLeft : row.clientWidth;
      row.scrollBy({ left: step * b.dataset.by, behavior: still ? "auto" : "smooth" });
    }); });
    row.addEventListener("scroll", ends, { passive: true }); addEventListener("resize", ends); ends();
  });

  // The price list is printed as the page moves: one line for every step. Low windows and reduced motion get the whole paper at once.
  all("[data-roll]").forEach(function (roll) {
    var printer = roll.querySelector(".printer"), paper = roll.querySelector(".paper"), section = roll.closest(".value"), words = section.querySelector(".value-left"), stops = [], high = 0, last = -1;
    if (still) return;
    function measure() {
      section.classList.remove("printing-page"); roll.classList.remove("printing", "torn"); roll.style.height = printer.style.top = printer.style.position = ""; last = -1;
      var room = document.documentElement.clientHeight - 48; high = printer.offsetHeight;
      if (high + 16 > room) return void (stops = []);
      stops = all("h3, li, .paper-sum, .paper-engines", paper).map(function (e) { return e.offsetTop + e.offsetHeight + 4; }); stops.push(paper.offsetHeight + 14);
      section.classList.add("printing-page"); roll.classList.add("printing");
      section.style.setProperty("--words", words.offsetHeight + "px");
      printer.style.position = "sticky"; printer.style.top = 48 + Math.max(0, (room - high) / 2) + "px";
      roll.style.height = high + 540 + "px"; step();
    }
    function step() {
      if (!stops.length) return;
      var top = roll.getBoundingClientRect().top - parseFloat(printer.style.top), from = document.documentElement.clientHeight * (innerWidth < 834 ? 1 : .62), p = (from - top) / (from + 440), n = Math.max(0, Math.min(stops.length - 1, Math.floor(p * stops.length)));
      if (n === last) return; last = n;
      roll.style.setProperty("--in", paper.offsetHeight + 14 - stops[n] + "px"); roll.classList.toggle("torn", n === stops.length - 1);
    }
    addEventListener("scroll", step, { passive: true }); addEventListener("resize", measure); measure();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);
  });

  // A DLC card's pictures take turns while it is seen.
  if (!still && "IntersectionObserver" in window) all("[data-turn]").forEach(function (box) {
    var list = all(":scope > div", box), n = 0, timer;
    if (list.length < 2) return;
    new IntersectionObserver(function (l) {
      clearInterval(timer);
      if (l[0].isIntersecting) timer = setInterval(function () { n = (n + 1) % list.length; list.forEach(function (d, i) { d.toggleAttribute("data-on", i === n); }); }, 2600);
    }, { threshold: .3 }).observe(box);
  });
})();
