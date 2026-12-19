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

  // ---- Poly, the mascot: the logo's front speech bubble with a face ----
  let polyN = 0;
  function poly(mood = "idle", size = 96) {
    const id = "pm" + (++polyN);
    const mouth = {
      idle: '<path d="M41 62q9 7 18 0" fill="none" stroke="#2a1d6e" stroke-width="4" stroke-linecap="round"/>',
      happy: '<path d="M38 58q12 14 24 0z" fill="#2a1d6e"/><path d="M43 63q7 4 14 0" fill="#ff7aa5"/>',
      cheer: '<ellipse cx="50" cy="62" rx="10" ry="9" fill="#2a1d6e"/><ellipse cx="50" cy="66" rx="6" ry="4" fill="#ff7aa5"/>',
      sad: '<path d="M41 66q9 -7 18 0" fill="none" stroke="#2a1d6e" stroke-width="4" stroke-linecap="round"/><path class="pm-tear" d="M70 50q4 7 0 9q-4 -2 0 -9z" fill="#8fd3ff"/>',
    }[mood] || "";
    const brows = mood === "sad" ? '<path d="M30 34l12 4M70 34l-12 4" stroke="#2a1d6e" stroke-width="3.5" stroke-linecap="round"/>' : "";
    return `<svg class="poly-mascot ${mood}" viewBox="0 0 100 100" width="${size}" height="${size}" aria-hidden="true">
      <defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b3fd8"/><stop offset=".6" stop-color="#7b4cf0"/><stop offset="1" stop-color="#ff4f8b"/></linearGradient></defs>
      <g class="pm-body">
        <rect x="56" y="6" width="38" height="28" rx="10" fill="#ff6a45" class="pm-back"/><circle cx="68" cy="20" r="2.6" fill="#fff"/><circle cx="76" cy="20" r="2.6" fill="#fff"/><circle cx="84" cy="20" r="2.6" fill="#fff"/>
        <path d="M24 22h46a16 16 0 0 1 16 16v26a16 16 0 0 1-16 16H34l-16 13v-14A16 16 0 0 1 8 64V38a16 16 0 0 1 16-16z" fill="url(#${id})"/>
        <ellipse cx="26" cy="58" rx="6" ry="3.5" fill="#ff9dc0" opacity=".55"/><ellipse cx="74" cy="58" rx="6" ry="3.5" fill="#ff9dc0" opacity=".55"/>
        <g class="pm-eyes"><ellipse cx="37" cy="45" rx="7.5" ry="9" fill="#fff"/><ellipse cx="63" cy="45" rx="7.5" ry="9" fill="#fff"/>
          <circle class="pm-pupil" cx="38.5" cy="47" r="4.2" fill="#1b1442"/><circle class="pm-pupil" cx="64.5" cy="47" r="4.2" fill="#1b1442"/>
          <circle cx="40" cy="44.5" r="1.5" fill="#fff"/><circle cx="66" cy="44.5" r="1.5" fill="#fff"/></g>
        ${brows}${mouth}
      </g></svg>`;
  }
  const hour = () => new Date().getHours();
  const greeting = () => hour() < 5 ? "Up late?" : hour() < 12 ? "Good morning!" : hour() < 18 ? "Good afternoon!" : "Good evening!";
  function decorate(node) {
    if (!(node instanceof Element) || !root.classList.contains("tx")) return;
    // home: Poly greets above the continue card
    const heroes = [...(node.matches && node.matches(".chapter-hero") ? [node] : []), ...(node.querySelectorAll ? node.querySelectorAll(".chapter-hero") : [])];
    heroes.forEach(hero => {
      if (hero.previousElementSibling && hero.previousElementSibling.classList.contains("poly-greet")) return;
      const num = (hero.querySelector(".chapter-hero-num") || {}).textContent || "";
      const streak = parseInt((document.querySelector(".stats .stat") || {}).textContent, 10) || 0;
      const line = hero.classList.contains("chapter-hero--complete") ? "You finished this chapter. Onward!"
        : streak > 1 ? `${streak} days in a row. Keep the streak alive with lesson ${num.trim()}!`
        : /^\d+$/.test(num.trim()) ? `Ready for lesson ${num.trim()}? It only takes a few minutes.` : "Let's learn something new today.";
      const g = document.createElement("div");
      g.className = "poly-greet";
      g.innerHTML = `${poly("happy", 74)}<div class="poly-say"><b>${greeting()}</b><span>${line}</span></div>`;
      hero.parentNode.insertBefore(g, hero);
    });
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
  window.TesseraFX = { burst, confetti, poly };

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
    decorate(document.body);
    new MutationObserver(muts => {
      for (const m of muts) {
        if (m.type === "attributes") { scan(m.target); decorate(m.target); }
        else m.addedNodes.forEach(n => { scan(n); decorate(n); });
      }
    }).observe(document.body, { subtree: true, childList: true, attributes: true, attributeFilter: ["class"] });
  }
  if (document.body) start(); else document.addEventListener("DOMContentLoaded", start);
})();
