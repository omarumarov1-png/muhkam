// glass-fx.js: the Polyglot skin's moving parts: the dock's liquid lens,
// bursts on correct answers and Poly the mascot. Purely visual;
// never touches app state.
(() => {
  "use strict";
  const root = document.documentElement;
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  const COLORS = ["#2f5bff", "#7da0ff", "#0f9d6b", "#f58a1f"];

  root.classList.add("gx");
  const themeMeta = document.querySelector('meta[name="theme-color"]');
  function syncChrome() { if (themeMeta) themeMeta.content = root.getAttribute("data-theme") === "dark" ? "#07080b" : "#f3f5f9"; }
  syncChrome();
  new MutationObserver(syncChrome).observe(root, { attributes: true, attributeFilter: ["data-theme"] });

  // ---- dock: a liquid lens that flows to the tab you tap ----
  function buildDock() {
    const bar = document.getElementById("tabbar");
    if (!bar || bar.querySelector(".gx-lens")) return;
    const lens = document.createElement("span");
    lens.className = "gx-lens"; lens.setAttribute("aria-hidden", "true");
    bar.prepend(lens);
    let cur = null;
    const place = animate => {
      const b = bar.querySelector(".tabbar-btn.active");
      lens.style.display = b ? "" : "none";
      if (!b || !b.offsetWidth) return;
      const to = { l: b.offsetLeft, w: b.offsetWidth };
      if (cur && cur.l === to.l && cur.w === to.w) return;
      const from = cur; cur = to;
      lens.style.left = to.l + "px"; lens.style.width = to.w + "px";
      if (!animate || !from || reduce.matches || !lens.animate) return;
      const l = Math.min(from.l, to.l), w = Math.max(from.l + from.w, to.l + to.w) - l;
      lens.animate([
        { left: from.l + "px", width: from.w + "px", transform: "scaleY(1)", easing: "cubic-bezier(.4,0,.6,1)" },
        { left: l + "px", width: w + "px", transform: "scaleY(.86)", offset: .4, easing: "cubic-bezier(.2,.8,.3,1)" },
        { left: to.l + "px", width: to.w + "px", transform: "scaleY(1.04)", offset: .78 },
        { left: to.l + "px", width: to.w + "px", transform: "scaleY(1)" },
      ], { duration: 520 });
    };
    new MutationObserver(() => place(true)).observe(bar, { attributes: true, subtree: true, attributeFilter: ["class"] });
    const fit = () => { cur = null; place(false); };
    if (window.ResizeObserver) new ResizeObserver(fit).observe(bar); else window.addEventListener("resize", fit);
    fit();
  }

  // ---- the melted photo behind the app: 20 pixels wide, so it costs nothing ----
  // Keep each spot's hue but give all of them the same clean light, so a
  // grey harbour or a dark forest still makes a luminous background.
  function melt(cx, img) {
    cx.drawImage(img, 0, 0, 20, 28);
    const im = cx.getImageData(0, 0, 20, 28), d = im.data;
    for (let i = 0; i < d.length; i += 4) {
      const r = d[i] / 255, g = d[i + 1] / 255, b = d[i + 2] / 255, max = Math.max(r, g, b), c = max - Math.min(r, g, b);
      let h = 225; // greys lean to the app's blue
      if (c > .06) h = 60 * (max === r ? ((g - b) / c + 6) % 6 : max === g ? (b - r) / c + 2 : (r - g) / c + 4);
      const s = .72, l = .5 + .2 * max, k = n => { const q = (n + h / 30) % 12; return 255 * (l - s * Math.min(l, 1 - l) * Math.max(-1, Math.min(q - 3, 9 - q, 1))); };
      d[i] = k(0); d[i + 1] = k(8); d[i + 2] = k(4);
    }
    cx.putImageData(im, 0, 0);
  }
  function ambient(img) {
    let box = document.querySelector(".gx-amb");
    if (!box) { box = document.createElement("div"); box.className = "gx-amb"; box.setAttribute("aria-hidden", "true"); box.innerHTML = '<canvas width="20" height="28"></canvas>'; document.body.prepend(box); }
    const paint = () => {
      if (!img.naturalWidth || box.dataset.src === img.src) return;
      try { melt(box.firstChild.getContext("2d"), img); box.dataset.src = img.src; box.classList.add("on"); } catch (e) { /* decoration only */ }
    };
    if (img.complete) paint(); else img.addEventListener("load", paint, { once: true });
  }

  // ---- refraction: floating glass bends what passes behind its rim ----
  // Chromium (Android, Windows, Linux, macOS, ChromeOS) can run an SVG filter
  // on the backdrop. Safari and Firefox can't, and keep blur + rim light.
  const brands = (navigator.userAgentData && navigator.userAgentData.brands) || [];
  const canBend = brands.some(b => b.brand === "Chromium") && !(navigator.deviceMemory && navigator.deviceMemory < 4)
    && !window.matchMedia("(prefers-reduced-transparency: reduce)").matches;
  const lensIds = new Map();
  let lensHost = null;
  function lensFor(w, h, r) {
    const key = w + "x" + h + "r" + r;
    if (lensIds.has(key)) return lensIds.get(key);
    const cv = document.createElement("canvas"); cv.width = w; cv.height = h;
    const cx = cv.getContext("2d"), im = cx.createImageData(w, h), edge = Math.min(r, 26);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const px = x + .5, py = y + .5;
      const ax = Math.max(r, Math.min(w - r, px)), ay = Math.max(r, Math.min(h - r, py));
      let dx = px - ax, dy = py - ay, inside;
      if (dx || dy) { const d = Math.hypot(dx, dy); inside = r - d; dx /= d; dy /= d; }
      else { const l = px, t = py, m = Math.min(l, w - px, t, h - py); inside = m; dx = m === l ? -1 : m === w - px ? 1 : 0; dy = dx ? 0 : m === t ? -1 : 1; }
      const k = Math.pow(Math.max(0, Math.min(1, 1 - inside / edge)), 2.2), i = (y * w + x) * 4;
      im.data[i] = 128 - 127 * k * dx; im.data[i + 1] = 128 - 127 * k * dy; im.data[i + 2] = 128; im.data[i + 3] = 255;
    }
    cx.putImageData(im, 0, 0);
    if (!lensHost) { lensHost = document.createElement("div"); lensHost.setAttribute("aria-hidden", "true"); lensHost.style.cssText = "position:absolute;width:0;height:0;overflow:hidden"; document.body.appendChild(lensHost); }
    if (lensIds.size > 40) { lensIds.clear(); lensHost.textContent = ""; }
    const id = "gxl" + key, s = Math.min(edge * 3, h * 1.1);
    // red, green and blue bend by slightly different amounts, as in real glass
    const ch = (n, scale, m) => `<feDisplacementMap in="SourceGraphic" in2="m" scale="${scale}" xChannelSelector="R" yChannelSelector="G"/><feColorMatrix values="${m}" result="${n}"/>`;
    lensHost.insertAdjacentHTML("beforeend", `<svg width="0" height="0"><filter id="${id}" filterUnits="userSpaceOnUse" primitiveUnits="userSpaceOnUse" x="0" y="0" width="${w}" height="${h}" color-interpolation-filters="sRGB"><feImage href="${cv.toDataURL()}" x="0" y="0" width="${w}" height="${h}" preserveAspectRatio="none" result="m"/>${ch("r", s, "1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0")}${ch("g", s * .92, "0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 1 0")}${ch("b", s * .84, "0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 1 0")}<feBlend in="r" in2="g" mode="screen" result="rg"/><feBlend in="rg" in2="b" mode="screen"/></filter></svg>`);
    lensIds.set(key, id);
    return id;
  }
  // ---- slow device? watch the first real scrolls and drop to lighter glass ----
  let lite = false;
  try { lite = sessionStorage.getItem("gx-lite") === "1"; } catch (e) { /* private mode */ }
  function goLite() {
    lite = true; root.classList.add("gx-lite");
    try { sessionStorage.setItem("gx-lite", "1"); } catch (e) { /* private mode */ }
    document.querySelectorAll(BENDABLE).forEach(el => el.style.removeProperty("backdrop-filter"));
  }
  function watchScroll() {
    if (lite) return goLite();
    let last = 0, n = 0, sum = 0, live = 0, looping = false;
    const tick = t => {
      if (lite || n >= 90 || t - live > 160) { looping = false; last = 0; if (n >= 90 && sum / n > 38) goLite(); if (n >= 90) window.removeEventListener("scroll", on); return; }
      if (last && t - last < 400) { sum += t - last; n++; }
      last = t; requestAnimationFrame(tick);
    };
    const on = () => { live = performance.now(); if (!looping) { looping = true; requestAnimationFrame(tick); } };
    setTimeout(() => window.addEventListener("scroll", on, { passive: true }), 2500);
  }
  const BENDABLE = ".tabbar, .chapter-hero, .unit-bar, .topbar .brand, .stats > .stat, .menu-toggle, .exit-btn";
  const watched = new WeakSet(), waits = new WeakMap();
  const sizer = canBend && window.ResizeObserver ? new ResizeObserver(es => es.forEach(e => { const el = e.target; clearTimeout(waits.get(el)); waits.set(el, setTimeout(() => bend(el), watched.has(el) && el.style.backdropFilter ? 140 : 0)); })) : null;
  function bend(el) {
    const w = el.offsetWidth, h = el.offsetHeight;
    if (lite || !w || !h) return;
    const r = Math.floor(Math.min(parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0, w / 2, h / 2));
    const soft = el.classList.contains("chapter-hero") ? 9 : el.classList.contains("tabbar") || el.classList.contains("unit-bar") ? 4 : 3;
    el.style.setProperty("backdrop-filter", `blur(${soft}px) url(#${lensFor(w, h, r)}) saturate(1.6)`, "important");
  }
  function glaze(node) {
    if (!(node instanceof Element)) return;
    if (sizer) [node.matches(BENDABLE) ? node : null, ...node.querySelectorAll(BENDABLE)].forEach(el => { if (el && !watched.has(el)) { watched.add(el); sizer.observe(el); } });
    const img = node.matches(".course-photo-hero img") ? node : node.querySelector(".course-photo-hero img");
    if (img) ambient(img);
  }

  let layer = null;
  function fxLayer() {
    if (!layer || !layer.isConnected) { layer = document.createElement("div"); layer.className = "gx-fx"; layer.setAttribute("aria-hidden", "true"); document.body.appendChild(layer); }
    return layer;
  }
  function burst(x, y, n = 10, spread = 140) {
    if (reduce.matches || !root.classList.contains("gx")) return;
    const L = fxLayer();
    for (let i = 0; i < n; i++) {
      const a = (Math.PI * 2 * i) / n + Math.random() * 0.5, d = spread * (0.5 + Math.random() * 0.7);
      const el = document.createElement("i");
      el.style.cssText = `--x:${x}px;--y:${y}px;--s:${6 + Math.random() * 9}px;--c:${COLORS[i % COLORS.length]};--dx:${Math.cos(a) * d}px;--dy:${Math.sin(a) * d}px;--rot:${(Math.random() - 0.5) * 540}deg;--t:${0.7 + Math.random() * 0.5}s`;
      L.appendChild(el);
      setTimeout(() => el.remove(), 1400);
    }
  }
  function confetti(n = 36) {
    if (reduce.matches || !root.classList.contains("gx")) return;
    const L = fxLayer();
    for (let i = 0; i < n; i++) {
      const el = document.createElement("i");
      el.className = "fall";
      el.style.cssText = `--x:${Math.random() * 100}vw;--y:0px;--s:${7 + Math.random() * 10}px;--c:${COLORS[i % COLORS.length]};--dx:${(Math.random() - 0.5) * 160}px;--rot:${(Math.random() - 0.5) * 900}deg;--t:${2 + Math.random() * 1.6}s;animation-delay:${Math.random() * 0.6}s`;
      L.appendChild(el);
      setTimeout(() => el.remove(), 4600);
    }
  }

  // ---- Poly: the logo itself, with a face where the open centre was ----
  function poly(mood = "idle", size = 96) {
    const eye = x => mood === "cheer"
      ? `<path d="M${x - 5} 35q5-7 10 0" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>`
      : `<rect x="${x - 3}" y="27" width="6" height="12" rx="3" fill="#fff"/>`;
    const mouth = {
      idle: "M46 50q8 5 16 0", happy: "M44 48q10 10 20 0", sad: "M46 53q8-6 16 0",
    }[mood];
    return `<svg class="poly-mascot ${mood}" viewBox="12.69 6 82.62 82.62" width="${size}" height="${size}" aria-hidden="true"><g class="pm-body"><path d="M22 38A32 32 0 1 1 54 70A32 32 0 0 0 25.41 87.63A1.8 1.8 0 0 1 22 86.82Z" fill="currentColor"/>
      <g class="pm-eyes">${eye(43)}${eye(65)}</g>${mouth ? `<path d="${mouth}" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>` : '<path d="M43 46h22q-1 12-11 12t-11-12z" fill="#fff"/>'}</g></svg>`;
  }
  function decorate(node) {
    if (!(node instanceof Element) || !root.classList.contains("gx")) return;
    // answer panel: Poly reacts
    const fbs = [...(node.matches && node.matches(".feedback") ? [node] : []), ...(node.querySelectorAll ? node.querySelectorAll(".feedback") : [])];
    fbs.forEach(fb => {
      const icon = fb.querySelector(".feedback-icon");
      if (!icon) return;
      const mood = fb.classList.contains("correct") ? "happy" : fb.classList.contains("incorrect") ? "sad" : "";
      if (!mood || icon.dataset.poly === mood) return;
      icon.dataset.poly = mood; icon.classList.add("has-poly"); icon.innerHTML = poly(mood, 56);
    });
    // results: Poly celebrates instead of the old medal
    const sums = [...(node.matches && node.matches(".summary") ? [node] : []), ...(node.querySelectorAll ? node.querySelectorAll(".summary") : [])];
    sums.forEach(sum => {
      const medal = sum.querySelector(":scope > svg.medal");
      if (!medal || sum.querySelector(".poly-mascot")) return;
      const h = sum.querySelector("h2"); const sad = h && /Not this time/.test(h.textContent);
      const wrap = document.createElement("div"); wrap.className = "poly-stage";
      wrap.innerHTML = poly(sad ? "sad" : "cheer", 150);
      medal.replaceWith(wrap);
    });
  }
  window.PolyglotFX = { burst, confetti, poly };

  // react to the app's own DOM changes: correct answers and finished lessons
  const seen = new WeakSet();
  function scan(node) {
    if (!(node instanceof Element)) return;
    const hits = [];
    if (node.matches(".option.correct, .match-card.matched, .feedback.correct")) hits.push(node);
    node.querySelectorAll && node.querySelectorAll(".summary").forEach(s => { if (!seen.has(s)) { seen.add(s); setTimeout(() => confetti(), 150); } });
    if (node.matches(".summary") && !seen.has(node)) { seen.add(node); setTimeout(() => confetti(), 150); }
    hits.forEach(h => {
      if (seen.has(h)) return; seen.add(h);
      const target = h.matches(".feedback") ? h.querySelector(".feedback-icon") || h : h;
      const r = target.getBoundingClientRect();
      if (r.width) burst(r.left + r.width / 2, r.top + r.height / 2, h.matches(".feedback") ? 12 : 8, h.matches(".feedback") ? 120 : 90);
    });
  }
  function start() {
    buildDock();
    decorate(document.body);
    glaze(document.body);
    watchScroll();
    new MutationObserver(muts => {
      for (const m of muts) {
        if (m.type === "attributes") { scan(m.target); decorate(m.target); }
        else m.addedNodes.forEach(n => { scan(n); decorate(n); glaze(n); });
      }
    }).observe(document.body, { subtree: true, childList: true, attributes: true, attributeFilter: ["class"] });
  }
  if (document.body) start(); else document.addEventListener("DOMContentLoaded", start);
})();
