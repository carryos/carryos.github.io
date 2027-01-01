/* OS tabs on the home page, copy buttons on guide pages */
(function () {
  var tabs = document.querySelectorAll(".tabs button");
  function show(os) {
    tabs.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.os === os); });
    document.querySelectorAll("[data-panel]").forEach(function (p) { p.hidden = p.dataset.panel !== os; });
    var manual = document.querySelector(".manual");
    if (manual) manual.hidden = os === "win";
  }
  tabs.forEach(function (b) { b.addEventListener("click", function () { show(b.dataset.os); }); });
  if (tabs.length) show(/Mac/.test(navigator.platform) ? "mac" : /Linux/.test(navigator.platform) ? "lin" : "win");
  var words = { tr: ["Kopyala", "Kopyalandı"], de: ["Kopieren", "Kopiert"], es: ["Copiar", "Copiado"] }[document.documentElement.lang] || ["Copy", "Copied"];
  document.querySelectorAll(".doc pre").forEach(function (pre) {
    var text = pre.textContent, b = document.createElement("button");
    b.type = "button"; b.textContent = words[0];
    b.onclick = function () { navigator.clipboard.writeText(text.replace(/^#.*\n/gm, "")).then(function () { b.textContent = words[1]; }); };
    pre.appendChild(b);
  });
})();

/* guide pages: close the language menu on outside click or Esc (the home page does this in main.js) */
(function () {
  var menu = document.querySelector(".doc .langs");
  if (!menu) return;
  document.addEventListener("click", function (e) { if (!menu.contains(e.target)) menu.open = false; });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") menu.open = false; });
})();

/* language: keep guide links in the chosen language, remember the switch */
(function () {
  function links() {
    var l = document.documentElement.lang, dir = /^(tr|de|es)$/.test(l) ? l + "/" : "";
    document.querySelectorAll('a[href^="pages/"]').forEach(function (a) {
      a.setAttribute("href", a.getAttribute("href").replace(/^pages\/((tr|de|es)\/)?/, "pages/" + dir));
    });
  }
  if (document.querySelector(".langs")) {
    links();
    new MutationObserver(links).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  }
  document.querySelectorAll(".langs a").forEach(function (a) {
    a.addEventListener("click", function () { try { localStorage.setItem("carryos-lang", a.dataset.lang); } catch (e) {} });
  });
  var nav = document.getElementById("navLinks");
  if (!nav) return;
  var glide = document.createElement("span"), hover = null;
  glide.className = "glide"; nav.appendChild(glide);
  function move() {
    var a = hover || (window.scrollY > 300 && nav.querySelector("a.on"));
    if (!a || a.classList.contains("guide-pill")) { glide.style.opacity = 0; return; }
    glide.style.opacity = 1; glide.style.width = a.offsetWidth + "px"; glide.style.height = a.offsetHeight + "px";
    glide.style.translate = a.offsetLeft + "px " + a.offsetTop + "px";
  }
  nav.querySelectorAll("a").forEach(function (a) {
    a.addEventListener("mouseenter", function () { hover = a; move(); });
    new MutationObserver(move).observe(a, { attributes: true, attributeFilter: ["class"] });
  });
  nav.addEventListener("mouseleave", function () { hover = null; move(); });
  window.addEventListener("scroll", move, { passive: true });
})();
