// tessera-fx.js — the Polyglot skin's moving parts: theme flag, living
// background, button ripples, tile bursts on correct answers and tile
// confetti when a lesson ends. Purely visual; never touches app state.
(() => {
  "use strict";
  const root = document.documentElement;
  const darkMq = window.matchMedia("(prefers-color-scheme: dark)");
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  const COLORS = ["#3b3fd8", "#7b4cf0", "#ff6a45", "#0fa38c", "#f2b02a", "#ff4f8b"];
  const SHAPES = ["", "c", "d"];

  function syncTheme() {
    const t = root.getAttribute("data-theme");
    // every theme wears the Polyglot skin; Night and Book get their own palettes
    root.classList.add("tx");
    root.classList.toggle("tx-night", t === "night");
    root.classList.toggle("tx-book", t === "book");
    root.classList.toggle("tx-dark", t === "night" || t === "dark" || (!t && darkMq.matches));
  }
  syncTheme();
  new MutationObserver(syncTheme).observe(root, { attributes: true, attributeFilter: ["data-theme"] });
  darkMq.addEventListener && darkMq.addEventListener("change", syncTheme);

  function buildBg() {
    if (document.querySelector(".tx-bg")) return;
    const bg = document.createElement("div");
    bg.className = "tx-bg"; bg.setAttribute("aria-hidden", "true");
    let html = '<span class="blob b1"></span><span class="blob b2"></span><span class="blob b3"></span><span class="blob b4"></span><span class="grid"></span>';
    const spots = [[6, 14], [84, 9], [92, 38], [4, 52], [78, 66], [14, 84], [55, 92], [40, 6], [66, 28], [24, 34], [88, 86], [48, 58]];
    spots.forEach(([x, y], i) => {
      const s = 10 + ((i * 7) % 20);
      html += `<span class="tx-t ${SHAPES[i % 3]}" style="--x:${x}%;--y:${y}%;--s:${s}px;--c:${COLORS[i % COLORS.length]};--d:${14 + (i % 5) * 4}s;--dl:-${i * 1.7}s;--mx:${(i % 2 ? 1 : -1) * (12 + i * 3)}px;--my:${-20 - (i % 4) * 12}px;--r:${(i % 2 ? 1 : -1) * (20 + i * 9)}deg"></span>`;
    });
    bg.innerHTML = html;
    document.body.prepend(bg);
    // gentle parallax: pointer on desktop, scroll everywhere
    let px = 0, py = 0, sy = 0, raf = 0;
    const apply = () => { raf = 0; bg.style.transform = `translate3d(${px}px, ${py - sy * 0.04}px, 0)`; };
    const queue = () => { if (!raf) raf = requestAnimationFrame(apply); };
    window.addEventListener("pointermove", e => { if (reduce.matches || e.pointerType !== "mouse") return; px = (e.clientX / innerWidth - 0.5) * -18; py = (e.clientY / innerHeight - 0.5) * -18; queue(); }, { passive: true });
    window.addEventListener("scroll", () => { if (reduce.matches) return; sy = Math.min(scrollY, 2000); queue(); }, { passive: true });
  }

  let layer = null;
  function fxLayer() {
    if (!layer || !layer.isConnected) { layer = document.createElement("div"); layer.className = "tx-fx"; layer.setAttribute("aria-hidden", "true"); document.body.appendChild(layer); }
    return layer;
  }
  function burst(x, y, n = 18, spread = 140) {
    if (reduce.matches || !root.classList.contains("tx")) return;
    const L = fxLayer();
    for (let i = 0; i < n; i++) {
      const a = (Math.PI * 2 * i) / n + Math.random() * 0.5, d = spread * (0.5 + Math.random() * 0.7);
      const el = document.createElement("i");
      el.className = SHAPES[i % 3];
      el.style.cssText = `--x:${x}px;--y:${y}px;--s:${6 + Math.random() * 9}px;--c:${COLORS[i % COLORS.length]};--dx:${Math.cos(a) * d}px;--dy:${Math.sin(a) * d}px;--rot:${(Math.random() - 0.5) * 540}deg;--t:${0.7 + Math.random() * 0.5}s`;
      L.appendChild(el);
      setTimeout(() => el.remove(), 1400);
    }
  }
  function confetti(n = 70) {
    if (reduce.matches || !root.classList.contains("tx")) return;
    const L = fxLayer();
    for (let i = 0; i < n; i++) {
      const el = document.createElement("i");
      el.className = SHAPES[i % 3] + " fall";
      el.style.cssText = `--x:${Math.random() * 100}vw;--y:0px;--s:${7 + Math.random() * 10}px;--c:${COLORS[i % COLORS.length]};--dx:${(Math.random() - 0.5) * 160}px;--rot:${(Math.random() - 0.5) * 900}deg;--t:${2 + Math.random() * 1.6}s;animation-delay:${Math.random() * 0.6}s`;
      L.appendChild(el);
      setTimeout(() => el.remove(), 4600);
    }
  }
  window.TesseraFX = { burst, confetti };

  // ripple on primary buttons
  document.addEventListener("pointerdown", e => {
    const b = e.target.closest && e.target.closest(".btn-primary");
    if (!b || reduce.matches || !root.classList.contains("tx")) return;
    const r = b.getBoundingClientRect(), s = Math.max(r.width, r.height) / 2;
    const el = document.createElement("span");
    el.className = "tx-ripple";
    el.style.cssText = `width:${s}px;height:${s}px;left:${e.clientX - r.left - s / 2}px;top:${e.clientY - r.top - s / 2}px`;
    b.appendChild(el); setTimeout(() => el.remove(), 650);
  }, { passive: true });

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
      if (r.width) burst(r.left + r.width / 2, r.top + r.height / 2, h.matches(".feedback") ? 22 : 14, h.matches(".feedback") ? 120 : 90);
    });
  }
  function start() {
    buildBg();
    new MutationObserver(muts => {
      for (const m of muts) {
        if (m.type === "attributes") scan(m.target);
        else m.addedNodes.forEach(scan);
      }
    }).observe(document.body, { subtree: true, childList: true, attributes: true, attributeFilter: ["class"] });
  }
  if (document.body) start(); else document.addEventListener("DOMContentLoaded", start);
})();
