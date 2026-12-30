// The private design button (30 Dec 2026). Loaded only on a device that has opened the front page with ?designs once.
// It changes the view on that device only. What visitors see is set in design.txt (choose_front_page.bat).
(function () {
  var N = ["Present top", "Yellow programme", "Drive-in at dusk", "Film strip", "Red cinema", "Theatre curtain", "Pink newspaper", "Popcorn", "Clapper", "Black and gold, raised"];
  var F = document.getElementById("front"), live = +F.dataset.live, now = live, L = localStorage;
  var css = document.createElement("style");
  css.textContent = "#nsd{position:fixed;right:12px;bottom:12px;z-index:99;font:600 15px system-ui,sans-serif;color:#111;max-width:calc(100vw - 24px)}#nsd button{font:inherit;color:#111;background:#fff;border:2px solid #111;border-radius:6px;min-height:44px;padding:0 14px;cursor:pointer}#nsd button:focus-visible{outline:3px solid #06f}#nsd .p{background:#fff;border:2px solid #111;border-radius:8px;padding:12px;margin-bottom:8px;width:290px;max-width:100%;box-sizing:border-box;max-height:70vh;overflow:auto}#nsd .p[hidden]{display:none}#nsd .p button{display:block;width:100%;text-align:left;margin-top:6px}#nsd [aria-pressed=true]{background:#111;color:#fff}#nsd p{margin:0;font-weight:400;font-size:14px;line-height:1.4}#nsd .r{display:flex;gap:6px;justify-content:flex-end}";
  document.head.appendChild(css);
  var box = document.createElement("div"); box.id = "nsd";
  box.innerHTML = '<div class="p" hidden><p>Only you see this. Visitors see number ' + live + ", " + N[live] + ".</p>" +
    N.map(function (n, i) { return '<button type="button" data-k="' + i + '">' + i + " " + n + "</button>"; }).join("") + "</div>" +
    '<div class="r"><button type="button" data-s="-1" aria-label="Previous design">&larr;</button><button type="button" data-o aria-expanded="false"></button><button type="button" data-s="1" aria-label="Next design">&rarr;</button></div>';
  document.body.appendChild(box);
  var panel = box.querySelector(".p"), open = box.querySelector("[data-o]");
  function mark() {
    open.textContent = "Design " + now + ": " + N[now];
    box.querySelectorAll("[data-k]").forEach(function (b) { b.setAttribute("aria-pressed", +b.dataset.k === now); });
  }
  window.nsFront = function (k, html) { if (k !== now) return; F.innerHTML = html; nsFill(); };
  function show(k) {
    now = (k + N.length) % N.length; L.setItem("nsdn", now); mark();
    var s = document.createElement("script"); s.src = "_shared/front/" + now + ".js"; s.onload = function () { s.remove(); }; document.head.appendChild(s);
  }
  box.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    if (b.dataset.k) show(+b.dataset.k); else if (b.dataset.s) show(now + +b.dataset.s);
    else { panel.hidden = !panel.hidden; open.setAttribute("aria-expanded", !panel.hidden); }
  });
  var last = L.getItem("nsdn"); mark(); if (last !== null && +last !== live) show(+last);
})();
