// Victory Wall: fills every [data-wall] element with approved photos from
// data/victories.json (newest first). data-limit caps how many show.
// The "wall" style shows each photo at its own shape, like prints on the gym wall; "strip" is an
// even grid for the home page. With no photos yet, sample tiles hold the spot.
(function () {
  var walls = document.querySelectorAll("[data-wall]");
  if (!walls.length) return;

  var SAMPLES = [
    { img: "/img/tank-cheer.webp", c: "#1b3a5c" },
    { text: "Your win here", c: "#c8a84b" },
    { img: "/img/hoodie-power-walk.webp", c: "#2e8b84" },
    { text: "First 5K", c: "#2e6da4" },
    { img: "/img/ex-kettlebell-swing.webp", c: "#e07b2e" },
    { text: "New PR", c: "#1b3a5c" },
    { text: "Back on the trail", c: "#155e58" },
    { img: "/img/say-lets-get-after-it.webp", c: "#c8a84b" },
    { text: "Your win here", c: "#2e6da4" },
    { img: "/img/beanie-crossed-arms.webp", c: "#132b45" },
    { text: "Stronger every week", c: "#e07b2e" },
    { text: "Finish line", c: "#2e8b84" }
  ];

  // One lightbox for the page.
  var box = document.createElement("dialog");
  box.className = "lightbox";
  box.innerHTML = '<button class="lb-close" aria-label="Close">×</button><img alt="">';
  document.body.appendChild(box);
  var boxImg = box.querySelector("img");
  box.addEventListener("click", function () { box.close(); });

  function tile(p, i, style) {
    var b = document.createElement("button");
    b.type = "button";
    b.className = "vt";
    var img = document.createElement("img");
    img.src = "/" + p.src;
    img.alt = "A Balance member's victory";
    img.loading = i < 8 ? "eager" : "lazy";
    img.width = p.w; img.height = p.h;
    img.onerror = function () { b.remove(); };
    b.appendChild(img);
    b.setAttribute("aria-label", "Enlarge victory photo");
    b.addEventListener("click", function () {
      boxImg.src = img.src;
      box.showModal();
    });
    return b;
  }

  function sample(s, i, style) {
    var d = document.createElement("div");
    d.className = "vt sample";
    if (style === "wall" && i % 3 === 1) d.className += " wide";
    d.style.background = s.c;
    if (s.img) {
      var img = document.createElement("img");
      img.src = s.img; img.alt = ""; img.loading = "lazy";
      d.appendChild(img);
    } else {
      d.appendChild(document.createTextNode(s.text));
    }
    d.setAttribute("aria-hidden", "true");
    return d;
  }

  function fill(list) {
    walls.forEach(function (w) {
      var style = w.getAttribute("data-wall");
      var limit = parseInt(w.getAttribute("data-limit"), 10) || 1e9;
      w.textContent = "";
      if (list.length) {
        list.slice(0, limit).forEach(function (p, i) { w.appendChild(tile(p, i, style)); });
        w.classList.remove("empty");
      } else {
        SAMPLES.slice(0, limit).forEach(function (s, i) { w.appendChild(sample(s, i, style)); });
        w.classList.add("empty");
      }
      var count = document.querySelector("[data-wall-count]");
      if (count && list.length) count.textContent = list.length + (list.length === 1 ? " victory" : " victories") + " and counting";
    });
  }

  fetch("/data/victories.json", { cache: "no-cache" })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (d) { fill(d.photos || []); })
    .catch(function () { fill([]); });
})();
