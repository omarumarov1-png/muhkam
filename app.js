(() => {
  "use strict";

  const THEME_KEY = "muhkam-theme";
  const ACTIVE_COURSE_KEY = "muhkam-active-course";
  const DATA_VERSION = "1798300000";
  const MAX_MISSED = 150;
  const REVISION_SIZE = 20;
  const SRS_MIN_EASE = 1.3;
  const SRS_DAY_MS = 86400000;
  const ADVANCE_DELAY_CORRECT = 900;
  const ADVANCE_DELAY_WRONG = 2000;

  // `group` drives the course-picker's sections, and matches this
  // project's real distinction, not a cosmetic one: "established" is the
  // set of pre-existing courses; "world" is a major, mainstream-taught
  // language built from scratch for this project (e.g. Spanish) -- NOT
  // "underserved", which specifically means a language mainstream apps
  // don't teach and would be a false claim for a language like Spanish;
  // "underserved" is every course built from scratch for a language
  // mainstream apps don't teach. `accent` cycles
  // through a curated palette (see the --course-accent-* tokens in
  // style.css) purely so the picker's cards are visually distinguishable
  // at a glance -- it carries no other meaning.
  const COURSES = [
    { id: "arabic", file: "data/courses.json", audioManifest: "data/audio-arabic/manifest.json", legacyProgressKey: "muhkam-progress-v2", label: "Arabic — العربية", native: "العربية", en: "Arabic", flag: "العربية", group: "established", accent: "gold" },
    { id: "tajik", file: "data/courses-tajik.json", audioManifest: "data/audio-tajik/manifest.json", label: "Tajik — Тоҷикӣ", native: "Тоҷикӣ", en: "Tajik", flag: "Тоҷикӣ", group: "established", accent: "teal" },
    { id: "hebrew", file: "data/courses-hebrew.json", audioManifest: "data/audio-hebrew/manifest.json", label: "Hebrew — עברית", native: "עברית", en: "Hebrew", flag: "עברית", group: "established", accent: "indigo" },
    { id: "kazakh", file: "data/courses-kazakh.json", audioManifest: "data/audio-kazakh/manifest.json", label: "Kazakh — Қазақша", native: "Қазақша", en: "Kazakh", flag: "Қазақша", group: "established", accent: "sage" },
    { id: "chinese", file: "data/courses-chinese.json", audioManifest: "data/audio-chinese/manifest.json", label: "Chinese (Pinyin) — Zhōngwén", native: "Zhōngwén", en: "Chinese (Pinyin)", flag: "Zhōngwén", group: "established", accent: "rust" },
    { id: "uzbek", file: "data/courses-uzbek.json", audioManifest: "data/audio-uzbek/manifest.json", label: "Uzbek — Oʻzbekcha", native: "Oʻzbekcha", en: "Uzbek", flag: "Oʻzbekcha", group: "underserved", accent: "gold" },
    { id: "chechen", file: "data/courses-chechen.json", audioManifest: "data/audio-chechen/manifest.json", label: "Chechen — Нохчийн", native: "Нохчийн", en: "Chechen", flag: "Нохчийн", group: "underserved", accent: "maroon" },
    { id: "avar", file: "data/courses-avar.json", audioManifest: "data/audio-avar/manifest.json", label: "Avar — МагӀарул мацӏ", native: "МагӀарул мацӏ", en: "Avar", flag: "МагӀарул мацӏ", group: "underserved", accent: "teal" },
    { id: "ossetian", file: "data/courses-ossetian.json", audioManifest: "data/audio-ossetian/manifest.json", label: "Ossetian — Ирон ӕвзаг", native: "Ирон ӕвзаг", en: "Ossetian", flag: "Ирон ӕвзаг", group: "underserved", accent: "indigo" },
    { id: "kabardian", file: "data/courses-kabardian.json", label: "Kabardian — Адыгэбзэ", native: "Адыгэбзэ", en: "Kabardian", flag: "Адыгэбзэ", group: "underserved", accent: "sage" },
    { id: "kumyk", file: "data/courses-kumyk.json", audioManifest: "data/audio-kumyk/manifest.json", label: "Kumyk — Къумукъ тил", native: "Къумукъ тил", en: "Kumyk", flag: "Къумукъ тил", group: "underserved", accent: "gold" },
    { id: "dari", file: "data/courses-dari.json", audioManifest: "data/audio-dari/manifest.json", label: "Dari — دری", native: "دری", en: "Dari", flag: "دری", group: "underserved", accent: "sage" },
    { id: "pashto", file: "data/courses-pashto.json", audioManifest: "data/audio-pashto/manifest.json", label: "Pashto — پښتو", native: "پښتو", en: "Pashto", flag: "پښتو", group: "underserved", accent: "rust" },
    { id: "turkmen", file: "data/courses-turkmen.json", audioManifest: "data/audio-turkmen/manifest.json", label: "Turkmen — Türkmençe", native: "Türkmençe", en: "Turkmen", flag: "Türkmençe", group: "underserved", accent: "maroon" },
    { id: "urdu", file: "data/courses-urdu.json", audioManifest: "data/audio-urdu/manifest.json", label: "Urdu — اردو", native: "اردو", en: "Urdu", flag: "اردو", group: "underserved", accent: "gold" },
    { id: "emirati", file: "data/courses-emirati.json", audioManifest: "data/audio-emirati/manifest.json", label: "Khaleeji Arabic (Gulf) — خليجي", native: "خليجي", en: "Khaleeji Arabic (Gulf)", flag: "خليجي", group: "underserved", accent: "indigo" },
    { id: "syrian", file: "data/courses-syrian.json", audioManifest: "data/audio-syrian/manifest.json", label: "Syrian Arabic — شامي", native: "شامي", en: "Syrian Arabic", flag: "شامي", group: "underserved", accent: "maroon" },
    { id: "spanish", file: "data/courses-spanish.json", audioManifest: "data/audio-spanish/manifest.json", label: "Spanish — Español", native: "Español", en: "Spanish", flag: "Español", group: "world", accent: "gold" },
    { id: "french", file: "data/courses-french.json", audioManifest: "data/audio-french/manifest.json", label: "French — Français", native: "Français", en: "French", flag: "Français", group: "world", accent: "indigo" },
    // Italian: bundled Microsoft neural audio (Isabella/Elsa/Diego/Giuseppe). Same shape as the Spanish course.
    { id: "italian", file: "data/courses-italian.json", audioManifest: "data/audio-italian/manifest.json", label: "Italian — Italiano", native: "Italiano", en: "Italian", flag: "Italiano", group: "world", accent: "sage" },
    { id: "german", file: "data/courses-german.json", audioManifest: "data/audio-german/manifest.json", label: "German — Deutsch", native: "Deutsch", en: "German", flag: "Deutsch", group: "world", accent: "rust" },
    { id: "greek", file: "data/courses-greek.json", audioManifest: "data/audio-greek/manifest.json", label: "Greek — Ελληνικά", native: "Ελληνικά", en: "Greek", flag: "Ελληνικά", group: "world", accent: "indigo" },
    { id: "turkish", file: "data/courses-turkish.json", audioManifest: "data/audio-turkish/manifest.json", label: "Turkish — Türkçe", native: "Türkçe", en: "Turkish", flag: "Türkçe", group: "world", accent: "teal" },
    // Georgian: bundled Microsoft neural audio (Eka/Giorgi) -- no Apple/on-device Georgian voice exists. "underserved": mainstream apps don't teach it.
    { id: "georgian", file: "data/courses-georgian.json", audioManifest: "data/audio-georgian/manifest.json", label: "Georgian — ქართული", native: "ქართული", en: "Georgian", flag: "ქართული", group: "underserved", accent: "rust" },
    { id: "tatar", file: "data/courses-tatar.json", audioManifest: "data/audio-tatar/manifest.json", label: "Tatar — Татарча", native: "Татарча", en: "Tatar", flag: "Татарча", group: "underserved", accent: "sage" },
    // Maltese: Semitic grammar in Latin script; bundled Microsoft neural audio (Grace/Joseph). Same shape as the Spanish course.
    { id: "maltese", file: "data/courses-maltese.json", audioManifest: "data/audio-maltese/manifest.json", label: "Maltese — Malti", native: "Malti", en: "Maltese", flag: "Malti", group: "underserved", accent: "maroon" },
  ];

  // A small shared icon set (currentColor throughout, so each one just
  // inherits whatever color/state its container already sets) used in
  // place of emoji across the app -- emoji render inconsistently across
  // platforms/fonts, these don't.
  const ICON_FLAME = `<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M12 2c1 3-2.5 4-2.5 7a2.5 2.5 0 005 0c0-1.2-.6-2-1-2.8 2.3 1 4 3.4 4 6.3a5.5 5.5 0 01-11 0C6.5 8 9 5.5 12 2z" fill="currentColor"/></svg>`;
  const ICON_SPEAKER = `<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" style="vertical-align:-2px"><path d="M4 9v6h4l5 4V5L8 9H4z" fill="currentColor"/><path d="M16.5 9a3.5 3.5 0 010 6M19 6.5a7 7 0 010 11" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>`;
  const ICON_STOP = `<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" style="vertical-align:-2px"><rect x="5" y="5" width="14" height="14" rx="2" fill="currentColor"/></svg>`;
  const ICON_SLOW = `<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 12a8 8 0 1116 0 8 8 0 01-16 0z" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M12 8v4l2.6 2.6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.5 12h1.5M20 12h1.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="1 2.4"/></svg>`;
  const ICON_CLOUD = `<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" style="vertical-align:-2px"><path d="M7 18a4 4 0 01-.5-7.97A5 5 0 0116.9 9.1 3.5 3.5 0 0116.5 16H7z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>`;
  const ICON_BOLT = `<svg viewBox="0 0 24 24" width="12" height="12" aria-hidden="true" style="vertical-align:-1px"><path d="M13 2L4 14h6l-1 8 9-12h-6l1-8z" fill="currentColor"/></svg>`;
  const ICON_CHECK_BIG = `<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 12.5l5.5 5.5L20 6.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  const ICON_X_BIG = `<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>`;

  // iOS Safari keeps a tapped <button> focused, which makes the
  // button:focus-visible gold ring (meant for keyboard nav) stick around
  // on the last-tapped tile/option even though the user just touched it.
  // event.detail is 0 for a keyboard-triggered click and >=1 for a real
  // pointer/touch click, so this only blurs (removes the ring) on taps.
  document.addEventListener("click", e => {
    const btn = e.target.closest("button");
    if (btn && e.detail !== 0) btn.blur();
  });

  const screenEl = document.getElementById("screen");
  const streakEl = document.getElementById("streakCount");
  const xpEl = document.getElementById("xpCount");
  const wordsEl = document.getElementById("wordsCount");
  const wordsStatEl = document.getElementById("wordsStat");
  const mistakesEl = document.getElementById("mistakesCount");
  const mistakesStatEl = document.getElementById("mistakesStat");
  const practiceEl = document.getElementById("practiceCount");
  const practiceStatEl = document.getElementById("practiceStat");
  const themeToggleEl = document.getElementById("themeToggle");
  const soundToggleEl = document.getElementById("soundToggle");
  const courseToggleEl = document.getElementById("courseToggle");
  const mobileMenuEl = document.getElementById("mobileMenu");
  const menuToggleBtnEl = document.getElementById("menuToggleBtn");
  const mobileMenuPanelEl = document.getElementById("mobileMenuPanel");
  const hoardModal = document.getElementById("hoardModal");
  const dialogueModal = document.getElementById("dialogueModal");
  const courseModal = document.getElementById("courseModal");

  // ---------- theme ----------
  // Two themes: Day ("light") and Night ("dark"). With no choice saved, the
  // device decides. index.html sets the attribute before first paint.
  const darkMq = window.matchMedia("(prefers-color-scheme: dark)");
  function savedTheme() {
    const t = localStorage.getItem(THEME_KEY);
    // the retired Book and black Night themes map to their nearest survivor
    return t === "book" ? "light" : t === "night" ? "dark" : t === "light" || t === "dark" ? t : null;
  }
  function applyTheme(t) {
    document.documentElement.setAttribute("data-theme", t);
    const label = themeToggleEl && themeToggleEl.querySelector(".menu-label");
    if (label) label.textContent = t === "dark" ? "Switch to Day" : "Switch to Night";
  }
  function initTheme() {
    applyTheme(savedTheme() || (darkMq.matches ? "dark" : "light"));
    darkMq.addEventListener && darkMq.addEventListener("change", () => { if (!savedTheme()) applyTheme(darkMq.matches ? "dark" : "light"); });
  }

  function toggleTheme() {
    const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
    applyTheme(next);
    localStorage.setItem(THEME_KEY, next);
  }

  // The app already works fully offline (course JSON + bundled audio are
  // both runtime-cached by the service worker) but never showed the user
  // whether they actually were offline -- this is the only UI surface for
  // that state.
  function wireOfflineIndicator() {
    const pill = document.getElementById("offlinePill");
    if (!pill) return;
    const update = () => pill.classList.toggle("hidden", navigator.onLine);
    window.addEventListener("online", update);
    window.addEventListener("offline", update);
    update();
  }

  // Pull-to-refresh on the roadmap only -- mid-lesson (session is non-null
  // the whole time a lesson/review is in progress) a stray downward drag
  // re-syncing and re-rendering out from under the learner would lose
  // their place, not help them. Same gesture/damping as Wird's port of
  // this same idea -- see the comment there for the full reasoning.
  function wirePullToRefresh() {
    const indicator = document.getElementById("pullIndicator");
    if (!indicator) return;
    const THRESHOLD = 68;
    let startY = null, pulling = false, refreshing = false;
    document.addEventListener("touchstart", e => {
      if (session !== null || window.scrollY > 0 || refreshing) { startY = null; return; }
      startY = e.touches[0].clientY;
      pulling = false;
    }, { passive: true });
    document.addEventListener("touchmove", e => {
      if (startY === null || refreshing) return;
      const dy = e.touches[0].clientY - startY;
      if (dy <= 0) { pulling = false; indicator.style.transform = ""; indicator.classList.remove("armed"); return; }
      if (window.scrollY > 0) return;
      pulling = true;
      const dist = Math.min(THRESHOLD * 1.6, dy * 0.5);
      indicator.style.transform = `translateY(${dist}px)`;
      indicator.classList.toggle("armed", dist >= THRESHOLD);
    }, { passive: true });
    document.addEventListener("touchend", async () => {
      if (!pulling) { startY = null; return; }
      pulling = false;
      const armed = indicator.classList.contains("armed");
      if (!armed) { indicator.style.transform = ""; startY = null; return; }
      refreshing = true;
      indicator.classList.add("spinning");
      indicator.style.transform = `translateY(${THRESHOLD}px)`;
      try { await syncFromCloud(); } catch (e) { /* offline or signed out -- pull-to-refresh just becomes a no-op */ }
      if (session === null) renderHome();
      indicator.classList.remove("spinning", "armed");
      indicator.style.transform = "";
      refreshing = false;
      startY = null;
    });
  }

  initTheme();

  // ---------- sound ----------
  const SOUND_KEY = "muhkam-sound";
  let soundEnabled = localStorage.getItem(SOUND_KEY) !== "off";
  let audioCtx = null;

  function updateSoundToggleUI() {
    soundToggleEl.classList.toggle("muted", !soundEnabled);
  }

  function toggleSound() {
    soundEnabled = !soundEnabled;
    localStorage.setItem(SOUND_KEY, soundEnabled ? "on" : "off");
    updateSoundToggleUI();
  }

  // ---------- word-order exercises on/off ----------
  // Tile-arranging exercises ("Build the sentence" word-bank and "Listen and
  // tap the words in order" listening-tap) are the slowest to practise, so
  // they can be switched off. A per-device preference (like theme/sound),
  // default on; applied whenever a lesson / review / practice session is
  // BUILT, so an in-progress session is never reshuffled underneath you.
  const WORD_ORDER_KEY = "muhkam-word-order";
  const WORD_ORDER_TYPES = ["word-bank", "listening-tap"];
  let wordOrderOn = true;
  try { wordOrderOn = localStorage.getItem(WORD_ORDER_KEY) !== "off"; } catch (e) { /* storage blocked -- default on */ }
  function isWordOrderExercise(ex) { return !!ex && WORD_ORDER_TYPES.includes(ex.type); }
  // Listening items are only served when they can actually be heard: a
  // bundled recording, or a device voice for the language. A course with no
  // TTS anywhere (Kabardian) would otherwise show unplayable "listen" cards.
  function canHear(ex) {
    if (!ex || (ex.type !== "listening" && ex.type !== "listening-tap")) return true;
    if (typeof manifestEntry !== "function") return true;
    const t = (course && course.lang === "zh" && ex.nativeHanzi) || ex.native;
    return !!(manifestEntry(t) || _preferredVoiceTarget);
  }
  function exerciseAllowed(ex) { return (wordOrderOn || !isWordOrderExercise(ex)) && canHear(ex); }
  // Practice / mistakes-review pools: strictly drop word-order items while
  // the toggle is off (they stay in missedBank / srs untouched and come
  // back as soon as it's switched on again).
  function withoutWordOrder(items, getEx) {
    return items.filter(it => exerciseAllowed(getEx(it)));
  }
  // Lessons: same filter, but if it would leave nothing, the full lesson is
  // kept -- an empty lesson can't be completed (and silently auto-completing
  // one would skip practice the learner never did).
  function lessonWithoutWordOrder(items, getEx) {
    const kept = withoutWordOrder(items, getEx);
    return kept.length ? kept : items;
  }
  function updateWordOrderToggleUI() {
    const el = document.getElementById("wordOrderToggle");
    if (!el) return;
    const label = `Word order exercises: ${wordOrderOn ? "On" : "Off"}`;
    el.classList.toggle("off", !wordOrderOn);
    el.setAttribute("aria-pressed", String(wordOrderOn));
    el.title = label;
    el.setAttribute("aria-label", label);
    const st = el.querySelector(".menu-state");
    if (st) st.textContent = wordOrderOn ? "On" : "Off";
  }
  let _woToastTimer = null;
  function toggleWordOrder() {
    wordOrderOn = !wordOrderOn;
    try { localStorage.setItem(WORD_ORDER_KEY, wordOrderOn ? "on" : "off"); } catch (e) { /* applies for this visit anyway */ }
    updateWordOrderToggleUI();
    if (progress) refreshTopStats();
    let t = document.getElementById("wordOrderToast");
    if (!t) {
      t = document.createElement("div");
      t.id = "wordOrderToast"; t.className = "streak-toast wo-toast"; t.setAttribute("role", "status");
      document.body.appendChild(t);
    }
    const midSession = session && screenEl.querySelector(".lesson-bar");
    t.innerHTML = `<span class="streak-toast-text"><b>Word order exercises ${wordOrderOn ? "on" : "off"}</b>${wordOrderOn ? "" : " — shorter lessons"}${midSession ? "<br><span class=\"wo-toast-sub\">Takes effect from the next lesson.</span>" : ""}</span>`;
    requestAnimationFrame(() => t.classList.add("show"));
    clearTimeout(_woToastTimer);
    _woToastTimer = setTimeout(() => t.classList.remove("show"), 2800);
  }

  function getAudioCtx() {
    if (!audioCtx) {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return null;
      audioCtx = new Ctx();
    }
    if (audioCtx.state === "suspended") audioCtx.resume();
    return audioCtx;
  }
  // resume() is async; scheduling a tone via ctx.currentTime before it
  // actually resolves means the tone gets scheduled into a context that
  // isn't running yet and never actually plays. iOS suspends the context
  // again after any idle gap, so this bites every sound, not just the
  // first — callers must wait for the real resume before scheduling.
  let _lastAudioError = null;
  function withRunningAudioCtx(fn) {
    const ctx = getAudioCtx();
    if (!ctx) { _lastAudioError = "AudioContext unavailable"; return; }
    const run = () => {
      try { fn(ctx); _lastAudioError = null; }
      catch (e) { _lastAudioError = e.message || String(e); }
    };
    if (ctx.state === "suspended") ctx.resume().then(run).catch(e => { _lastAudioError = "resume failed: " + (e.message || e); });
    else run();
  }
  // Mobile browsers suspend AudioContext until a genuine user gesture
  // unlocks it; warm it up on the very first tap anywhere on the page so
  // the first real sound effect (an answer tap) isn't the one that's dropped.
  document.addEventListener("pointerdown", getAudioCtx, { once: true, passive: true });

  // iOS Safari leaves the speech engine "asleep" until it's spoken from
  // inside a real user gesture at least once; a silent, near-empty
  // utterance on the very first tap wakes it up so the first real answer
  // isn't the one that gets silently dropped.
  function warmSpeech() {
    if (!("speechSynthesis" in window)) return;
    try {
      const u = new SpeechSynthesisUtterance(" ");
      u.volume = 0;
      window.speechSynthesis.speak(u);
    } catch (e) { /* speech unavailable */ }
  }
  document.addEventListener("pointerdown", warmSpeech, { once: true, passive: true });

  function playTone(ctx, freq, startOffset, duration, gainPeak) {
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = "sine";
    osc.frequency.value = freq;
    const t0 = ctx.currentTime + startOffset;
    gain.gain.setValueAtTime(0.0001, t0);
    gain.gain.exponentialRampToValueAtTime(gainPeak, t0 + 0.02);
    gain.gain.exponentialRampToValueAtTime(0.0001, t0 + duration);
    osc.connect(gain);
    gain.connect(ctx.destination);
    osc.start(t0);
    osc.stop(t0 + duration + 0.03);
  }

  // A soft rising chord for seals, level-ups and milestones.
  function playSealSound() {
    if (!soundEnabled) return;
    try {
      withRunningAudioCtx(ctx => {
        [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => playTone(ctx, f, i * 0.09, 0.5, 0.12));
      });
    } catch (e) { /* audio unavailable */ }
  }
  function playCorrectSound() {
    if (!soundEnabled) return;
    withRunningAudioCtx(ctx => {
      playTone(ctx, 659.25, 0, 0.14, 0.16);
      playTone(ctx, 987.77, 0.08, 0.22, 0.14);
    });
  }

  // Soft wooden tick for taps on tiles/options, and a short fanfare at the end of a lesson.
  function playTapSound() {
    if (!soundEnabled) return;
    try { withRunningAudioCtx(ctx => playTone(ctx, 1318.5, 0, 0.05, 0.05)); } catch (e) {}
  }
  function playFinishSound() {
    if (!soundEnabled) return;
    try {
      withRunningAudioCtx(ctx => {
        [[523.25, 0], [659.25, 0.12], [783.99, 0.24], [1046.5, 0.36], [783.99, 0.52], [1046.5, 0.64]].forEach(([f, o]) => playTone(ctx, f, o, 0.28, 0.11));
      });
    } catch (e) {}
  }
  document.addEventListener("pointerdown", e => {
    const b = e.target.closest && e.target.closest(".tile, .match-card, .option:not(:disabled), .tabbar-btn, .path-node:not(.locked), .goal-choice, .hub-card");
    if (b) { playTapSound(); haptic(6); }
  }, { passive: true });

  function playIncorrectSound() {
    if (!soundEnabled) return;
    withRunningAudioCtx(ctx => {
      playTone(ctx, 207.65, 0, 0.24, 0.13);
      playTone(ctx, 174.61, 0.06, 0.3, 0.11);
    });
  }
  // No iOS Safari support at all (silently a no-op there); Android needs a
  // real user gesture, which every call site here already has (an answer
  // tap, a celebration triggered by one). Not gated on soundEnabled --
  // muting sound effects isn't the same preference as wanting no vibration.
  function haptic(pattern) {
    try { if (navigator.vibrate) navigator.vibrate(pattern); } catch (e) { /* unsupported or blocked -- silently skip */ }
  }

  // ---------- text-to-speech ----------
  // Free browser/OS voices only. English is universally available; Arabic
  // has decent free voices on most platforms (Chrome/Edge/macOS). No browser
  // or OS ships a real Tajik voice, so for Tajik we fall back to a Farsi
  // voice reading a hand-checked Farsi equivalent (Tajik and Iranian Farsi
  // are the same spoken language) — but only where that equivalent exists
  // in the data (`ex.farsi`); we never guess or mechanically transliterate,
  // since a wrong-sounding "approximation" would teach bad pronunciation.
  const VOICE_RANK_EN = [
    /Google US English/i,
    /Microsoft (Aria|Jenny|Emma).*(Natural|Online)/i,
    /Samantha/i,
    /Microsoft Zira/i,
    /Ava|Nicky|Zoe/i,
    /Microsoft (David|Mark)/i,
  ];
  const VOICE_RANK_BY_LANG = {
    ar: [
      /Google العربية/i,
      /Microsoft (Hamed|Naayf).*(Natural|Online)/i,
      /Majed/i,
      /Tarik/i,
    ],
    fa: [
      /Google فارسی/i,
      /Microsoft (Dilara|Farid).*(Natural|Online)/i,
      /Negar/i,
    ],
    tg: [],
    he: [
      /Carmit.*(Enhanced|Premium)/i,
      /Carmit/i,
      /Google עברית/i,
      /Microsoft (Asaf|Avri).*(Natural|Online)/i,
    ],
    kk: [],
    // Turkish has much better platform TTS support than Kazakh/Tajik --
    // iOS/macOS ship Apple's own "Yelda" voice, Edge has Microsoft's
    // Emel/Ahmet neural voices, and Chrome/Android carry a Google Türkçe
    // voice -- so unlike kk/tg this course relies entirely on the device's
    // own speechSynthesis (no bundled audio), same mechanism as Kazakh, but
    // ranked so the best available voice wins where a device offers more
    // than one.
    tr: [
      /Microsoft (Emel|Ahmet).*(Natural|Online)/i,
      /Yelda/i,
      /Google Türkçe/i,
    ],
    // Mandarin (mainland) voices are widely available across platforms,
    // unlike Tajik/Kazakh -- ranked by typical naturalness. `.lang` prefix
    // matching ("zh") already covers zh-CN/zh-TW/zh-HK; the name patterns
    // below specifically favour mainland/Mandarin voices over Cantonese or
    // Taiwanese ones where a device offers a choice.
    zh: [
      // Edge's neural voices (Natural/Online) are meaningfully more natural-
      // sounding than Chrome's older Google Mandarin voice or the classic
      // Windows/macOS voices below, so they're ranked first when present.
      /Microsoft Xiaoxiao.*(Natural|Online)/i,
      /Microsoft Yunxi.*(Natural|Online)/i,
      /Microsoft Xiaoyi.*(Natural|Online)/i,
      /Google 普通话（中国大陆）/i,
      /Tingting/i,
      /Ting-Ting/i,
      /Microsoft Huihui/i,
    ],
  };
  let _voices = [];
  let _preferredVoiceEn = null;
  let _preferredVoiceTarget = null;
  let _preferredVoiceFa = null;
  function pickVoice(langPrefix, rankList) {
    const pool = _voices.filter(v => v.lang.toLowerCase().startsWith(langPrefix));
    for (const pattern of rankList) {
      const match = pool.find(v => pattern.test(v.name));
      if (match) return match;
    }
    return pool[0] || null;
  }
  function refreshVoices() {
    if (!("speechSynthesis" in window)) return;
    _voices = window.speechSynthesis.getVoices() || [];
    _preferredVoiceEn = pickVoice("en", VOICE_RANK_EN);
    _preferredVoiceTarget = course ? pickVoice(course.lang, VOICE_RANK_BY_LANG[course.lang] || []) : null;
    _preferredVoiceFa = course && course.lang === "tg" ? pickVoice("fa", VOICE_RANK_BY_LANG.fa) : null;
  }
  if ("speechSynthesis" in window) {
    // Don't call refreshVoices() here — `course` isn't assigned yet at this
    // point in module init (it's declared later with `let`, so referencing
    // it now would throw). loadCourseData() calls refreshVoices() once
    // course is actually set; this handler covers async voice-list loads.
    window.speechSynthesis.onvoiceschanged = refreshVoices;
  }
  // Many mobile browsers (Android Chrome especially, but also iOS Safari on
  // a cold load) return an empty voice list on the first synchronous
  // getVoices() call and never reliably fire onvoiceschanged (a long-standing
  // Chromium bug) — unlike most desktop browsers, where onvoiceschanged
  // alone is enough. Poll for up to ~9s after each course load as a
  // cross-platform fallback so voices that load in late still get picked
  // up instead of leaving TTS permanently silent on some devices.
  let _voicePollAttempts = 0;
  function voicesReady() {
    if (!_preferredVoiceEn) return false;
    if (course && course.lang === "tg") return !!(_preferredVoiceTarget || _preferredVoiceFa);
    return !!_preferredVoiceTarget;
  }
  function pollVoicesUntilFound() {
    if (!("speechSynthesis" in window)) return;
    refreshVoices();
    if (voicesReady() || _voicePollAttempts >= 30) return;
    _voicePollAttempts++;
    setTimeout(pollVoicesUntilFound, 300);
  }
  const SPEECH_RATE = 0.85;
  const SPEECH_RATE_SLOW = 0.55;
  let _currentUtterance = null;
  let _speakToken = 0;
  // Pre-generated audio (currently only Uzbek): text -> {file, voice}, loaded
  // from the active course's audioManifest path if it declares one. Some
  // languages here (Uzbek, and previously Kazakh/Tajik) have no usable
  // browser speechSynthesis voice at all, so without bundled audio their
  // target-language text would simply never be spoken -- see resolveSpeech().
  let audioManifest = {};
  let _currentBundledAudio = null;
  // Stops whichever audio source a reading passage happens to be using —
  // bundled .m4a playback (Urdu/Dari/Uzbek etc., no browser voice) or real
  // speechSynthesis (languages with one) — since a passage can switch
  // between the two paragraph-to-paragraph depending on what's available.
  // ONE shared <audio> element for every bundled recording. iOS Safari (and
  // the installed PWA) only lets an element play outside a fresh tap once that
  // SAME element has been played inside a tap; a new Audio() per sentence
  // therefore went silent as soon as playback was chained (reading passages,
  // "you, then the speaker", replay after a timer). The first tap anywhere
  // plays a 0.1 s silent clip on it, after which it may play at any time.
  const _player = new Audio();
  const _recPlayer = new Audio(); // the learner's own recording ("you, then the speaker")
  _player.preload = "auto";
  const SILENT_CLIP = "data:audio/mpeg;base64,SUQzBAAAAAAAI1RTU0UAAAAPAAADTGF2ZjYyLjEyLjEwMgAAAAAAAAAAAAAA//NwwAAAAAAAAAAAAEluZm8AAAAPAAAABgAAAykAWlpaWlpaWlpaWlpaWlpaWnt7e3t7e3t7e3t7e3t7e3t7nJycnJycnJycnJycnJycnL29vb29vb29vb29vb29vb293t7e3t7e3t7e3t7e3t7e3t7/////////////////////AAAAAExhdmM2Mi4yOAAAAAAAAAAAAAAAACQCowAAAAAAAAMpEpf5vwAAAAAAAAAAAAAAAAD/80DEAAAAA0gAAAAATEFNRTQuMFVVVVVVVVVVVVVVVUxBTUU0LjBVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVf/zQsRbAAADSAAAAABVVVVVVVVVVVVVVVVVVVVVVVVVVUxBTUU0LjBVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVf/zQMSkAAADSAAAAABVVVVVVVVVVVVVVVVVVVVVVVVVTEFNRTQuMFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVV//NCxKMAAANIAAAAAFVVVVVVVVVVVVVVVVVVVVVVVVVVTEFNRTQuMFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVV//NAxKQAAANIAAAAAFVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVX/80LEowAAA0gAAAAAVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVU=";
  let _playerUnlocked = false, _playSeq = 0, _playWatchdog = null;
  function unlockPlayer() {
    if (_playerUnlocked || _currentBundledAudio) return;
    _playerUnlocked = true;
    try {
      _player.src = SILENT_CLIP;
      const p = _player.play();
      if (p && p.catch) p.catch(() => { _playerUnlocked = false; });
    } catch (e) { _playerUnlocked = false; }
  }
  document.addEventListener("pointerdown", unlockPlayer, { passive: true });
  document.addEventListener("keydown", unlockPlayer, { passive: true });
  // Manifest lookups tolerate invisible differences (NFC/NFD, doubled or
  // non-breaking spaces, stray edge whitespace) between the text on screen
  // and the text the recording was made for.
  const normSpeech = t => String(t || "").normalize("NFC").replace(/[\s ​]+/g, " ").trim();
  let _normManifest = new Map();
  function setAudioManifest(m) {
    audioManifest = m || {};
    _normManifest = new Map();
    for (const k of Object.keys(audioManifest)) _normManifest.set(normSpeech(k), manifestEntry(k));
  }
  function manifestEntry(text) {
    if (!text) return null;
    return audioManifest[text] || _normManifest.get(normSpeech(text)) || null;
  }
  function stopBundledAudio() {
    _playSeq++;
    clearTimeout(_playWatchdog);
    if (_currentBundledAudio) { try { _currentBundledAudio.pause(); } catch (e) {} _currentBundledAudio = null; }
  }
  // Stops whichever audio source a reading passage happens to be using.
  function stopPassageAudio() {
    if ("speechSynthesis" in window) window.speechSynthesis.cancel();
    stopBundledAudio();
  }
  // Plays one bundled recording. onEnd ALWAYS fires exactly once (ended,
  // failed, or stalled -- a watchdog sized to the clip's own length), so a
  // lesson can never hang waiting for audio; it never fires for a clip that
  // was interrupted by a newer one or stopped on purpose.
  function playBundledAudio(entry, onEnd, onError, speed) {
    stopBundledAudio();
    const seq = _playSeq;
    const meta = COURSES.find(c => c.id === activeCourseId);
    const dir = (meta && meta.audioManifest) ? meta.audioManifest.replace(/manifest\.json$/, "") : "data/audio-uzbek/";
    // A downloaded (offline) copy is preferred over a network request.
    const cachedUrl = _audioBlobUrls.get(audioFileId(activeCourseId, entry.file));
    const url = cachedUrl || `${dir}${entry.file}`;
    const a = _player;
    _currentBundledAudio = a;
    _playerUnlocked = true;
    let settled = false, retried = false;
    const rate = speed || 1;
    const done = err => {
      if (settled || seq !== _playSeq) return;
      settled = true;
      clearTimeout(_playWatchdog);
      if (_currentBundledAudio === a) _currentBundledAudio = null;
      if (err && onError) onError(err);
      if (onEnd) onEnd();
    };
    const arm = ms => { clearTimeout(_playWatchdog); _playWatchdog = setTimeout(() => done(settled ? null : (a.currentTime > 0 ? null : "bundled-audio-stalled")), ms); };
    const start = src => {
      a.src = src;
      a.defaultPlaybackRate = rate;
      a.playbackRate = rate;
      try { a.preservesPitch = true; a.webkitPreservesPitch = true; } catch (e) {}
      arm(12000); // loading budget; replaced by the real length once known
      const p = a.play();
      if (p && p.catch) p.catch(err => {
        if (seq !== _playSeq || settled) return;
        if (err && err.name === "AbortError") return; // superseded by a newer clip
        if (err && err.name === "NotAllowedError") { done("blocked"); return; }
        fail();
      });
    };
    function fail() {
      if (seq !== _playSeq || settled) return;
      if (!retried) { // one immediate retry, bypassing any bad cached copy
        retried = true;
        start(cachedUrl ? `${dir}${entry.file}` : `${url}${url.includes("?") ? "&" : "?"}r=${Date.now()}`);
        return;
      }
      done("bundled-audio-failed");
    }
    a.onended = () => done();
    a.onerror = () => fail();
    a.onloadedmetadata = () => { if (seq === _playSeq && isFinite(a.duration) && a.duration > 0) arm(a.duration * 1000 / rate + 3000); };
    start(url);
  }
  function speak(text, voice, onEnd, rate, onError) {
    if (!soundEnabled) { if (onEnd) onEnd(); return; }
    // A bundled recording always wins over the device voice, at any speed:
    // slow replay is the same file at 0.75x with the pitch kept.
    const bundled = manifestEntry(text);
    if (bundled) {
      if (window.speechSynthesis && (window.speechSynthesis.speaking || window.speechSynthesis.pending)) {
        window.speechSynthesis.cancel();
      }
      playBundledAudio(bundled, onEnd, onError, rate && rate !== SPEECH_RATE ? 0.75 : 1);
      return;
    }
    if (!("speechSynthesis" in window) || !voice) { if (onEnd) onEnd(); return; }
    const token = ++_speakToken;
    let settled = false;
    try {
      // Calling cancel() immediately before speak() is a well-known iOS
      // Safari trap: the following speak() can get silently dropped. Only
      // cancel when something is actually queued/playing.
      if (window.speechSynthesis.speaking || window.speechSynthesis.pending) {
        window.speechSynthesis.cancel();
      }
      const u = new SpeechSynthesisUtterance(text);
      u.lang = voice.lang;
      u.voice = voice;
      u.rate = rate || SPEECH_RATE;
      u.onend = () => { settled = true; if (onEnd) onEnd(); };
      u.onerror = e => {
        settled = true;
        if (onError) onError((e && e.error) || "unknown");
        if (onEnd) onEnd();
      };
      _currentUtterance = u; // keep a live reference — some browsers silently
      // drop speech if the utterance is garbage-collected before it plays
      window.speechSynthesis.speak(u);
      // Some Android builds silently drop an utterance entirely — no error
      // event, no end event, nothing ever plays. A watchdog distinguishes
      // that "silent drop" case from a real, still-loading voice so the UI
      // can say something more useful than nothing happening at all.
      // Scaled to the utterance's own estimated length (same estimate the
      // feedback timer bar already uses, which bakes in a 1s buffer) rather
      // than a flat 4s -- a affected device used to stall for a full 4
      // seconds after even a two-word answer; short utterances now recover
      // much faster, longer ones still get proportionally more room.
      setTimeout(() => {
        if (settled || token !== _speakToken) return;
        if (onError) onError("silent-timeout");
        if (onEnd) onEnd();
      }, Math.max(1500, speechDurationMs(text)));
    } catch (e) {
      if (onError) onError(e.message || String(e));
      if (onEnd) onEnd();
    }
  }
  // Resolves what to actually speak for a target-language answer: the real
  // target voice+text if one exists (Arabic, or a Tajik voice on the rare
  // device that has one), else a Farsi voice reading ex.farsi if both are
  // available, else nothing.
  function resolveSpeech(isEnglish, text, ex) {
    // One last synchronous re-scan in case the background poll gave up
    // before this particular device finished loading its voice list.
    if (!_preferredVoiceEn && !_preferredVoiceTarget && !_preferredVoiceFa) refreshVoices();
    if (isEnglish) return _preferredVoiceEn ? { text, voice: _preferredVoiceEn } : null;
    // bundled recording first: same voice on every device, works with no installed voice
    if (manifestEntry(text)) return { text, voice: null };
    if (_preferredVoiceTarget) return { text, voice: _preferredVoiceTarget };
    // No browser voice for this target language -- bundled audio (Uzbek)
    // still counts as speakable even with voice: null, since speak() checks
    // the manifest before it ever looks at the voice argument.
    if (manifestEntry(text)) return { text, voice: null };
    if (ex && ex.farsi && _preferredVoiceFa) return { text: ex.farsi, voice: _preferredVoiceFa };
    return null;
  }
  // Estimate for the feedback timer bar's animation-duration only (cosmetic;
  // the actual advance is driven by the real TTS "end" event below).
  function speechDurationMs(text) {
    if (!text) return 0;
    const words = text.trim().split(/\s+/).filter(Boolean).length;
    return (words / (2.3 * SPEECH_RATE)) * 1000 + 1000;
  }
  function visualDelay(correct, spoken) {
    const base = correct ? ADVANCE_DELAY_CORRECT : ADVANCE_DELAY_WRONG;
    return Math.max(base, speechDurationMs(spoken && spoken.text));
  }
  // Advance the instant the spoken answer finishes playing — no estimate, no
  // added pause, synced exactly to the real TTS "end" event. Falls back to
  // the fixed delay only when there's nothing to speak or audio is off, so
  // the learner still gets a moment to read.
  function advanceAfterSpeech(spoken, fallbackDelay) {
    if (!spoken) { scheduleAdvance(fallbackDelay); return; }
    // Sound off: speak() reports "ended" instantly, which used to advance with
    // zero delay so the feedback flashed and vanished. Give the same reading
    // time the feedback timer bar animates (visualDelay) instead.
    if (!soundEnabled) { scheduleAdvance(Math.max(fallbackDelay, speechDurationMs(spoken.text))); return; }
    speak(spoken.text, spoken.voice, () => scheduleAdvance(0));
  }
  // Chinese displays pinyin only (no Hanzi shown to the learner anywhere),
  // but a zh-CN voice fed literal pinyin text generally won't pronounce it
  // as real Mandarin -- it needs the actual Hanzi. Exercises for this course
  // carry a hidden Hanzi twin of whatever field is on screen, consulted only
  // here/in the audio-stage helpers below, never rendered to the DOM.
  function hanziIfChinese(pinyinText, hanziText) {
    return (course.lang === "zh" && hanziText) || pinyinText;
  }
  // Always surface the target-language (Arabic/Tajik/Chinese) text, never
  // English — the whole point of the audio is reinforcing target
  // pronunciation. Which field holds that text depends on direction: when
  // the target language is the shown prompt (${lang}-en), speak the prompt;
  // when it's the expected answer (en-${lang}), speak that. Comprehension
  // questions have no target-language text tied to the specific answer, so
  // they get no audio.
  function targetLangText(ex) {
    if (!ex || ex.type === "matching" || (ex.type === "multiple-choice" && !ex.options && !ex.prompt)) return "";
    try { return targetLangTextRaw(ex); } catch (e) { return ""; }
  }
  function targetLangTextRaw(ex) {
    if (ex.type === "comprehension") return null;
    const targetIsPrompt = ex.direction === `${course.lang}-en`;
    if (ex.type === "word-bank") {
      return targetIsPrompt
        ? hanziIfChinese(ex.prompt, ex.promptHanzi)
        : hanziIfChinese(ex.answer.join(" "), ex.answerHanzi);
    }
    return targetIsPrompt
      ? hanziIfChinese(ex.prompt, ex.promptHanzi)
      : hanziIfChinese(ex.options[ex.answerIndex], ex.optionsHanzi && ex.optionsHanzi[ex.answerIndex]);
  }

  let course = null;
  let activeCourseId = localStorage.getItem(ACTIVE_COURSE_KEY) || COURSES[0].id;
  if (!COURSES.some(c => c.id === activeCourseId)) activeCourseId = COURSES[0].id;
  let unitExtras = new Map(); // unit id -> its optional practice lesson
  let flatLessons = []; // [{ ...lesson, levelId }] in course order
  let exerciseIndex = new Map(); // gid -> { lesson, exercise }

  let progress = null;
  let session = null; // active lesson/review session state
  let advanceTimer = null;
  let currentLevelId = null;

  function scheduleAdvance(delay) {
    advanceTimer = setTimeout(() => {
      advanceTimer = null;
      renderExercise();
    }, delay);
  }

  function cancelAdvance() {
    if (advanceTimer) { clearTimeout(advanceTimer); advanceTimer = null; }
  }

  // ---------- persistence ----------
  function progressKeyFor(courseId) {
    const meta = COURSES.find(c => c.id === courseId);
    return (meta && meta.legacyProgressKey) || `muhkam-progress-v2-${courseId}`;
  }

  function progressKey() {
    return progressKeyFor(activeCourseId);
  }

  function loadProgress() {
    try {
      const raw = localStorage.getItem(progressKey());
      if (raw) {
        const parsed = JSON.parse(raw);
        if (!parsed.srs) parsed.srs = {};
        return parsed;
      }
    } catch (e) { /* corrupt storage, fall through to defaults */ }
    return { xp: 0, streak: 0, lastActiveDate: null, completedLessons: [], missedBank: [], wordHoard: [], srs: {} };
  }

  function saveProgress() {
    localStorage.setItem(progressKey(), JSON.stringify(progress));
    if (window.CloudSync && window.CloudSync.user) {
      window.CloudSync.pushProgress(buildProgressPayload());
    }
  }

  // ---------- cross-device sync (manual code + cloud) ----------
  function buildProgressPayload() {
    const courses = {};
    COURSES.forEach(meta => {
      const raw = localStorage.getItem(progressKeyFor(meta.id));
      if (raw) {
        try { courses[meta.id] = JSON.parse(raw); } catch (e) { /* skip corrupt entry */ }
      }
    });
    return { version: 1, exportedAt: new Date().toISOString(), courses };
  }

  // Merge, not overwrite: this ran as a flat overwrite for a while, which
  // meant every boot while signed in pulled whatever was in the cloud and
  // silently replaced local progress with it outright -- including
  // progress made THIS session that just hadn't reached the 800ms debounced
  // push yet (completing an exercise, then reloading or closing the tab
  // quickly, before it caught up), and any real progress made on a device
  // that had gone a while without syncing. Same reasoning as Wird's card
  // merge: keep whichever side represents more actual study investment,
  // never pick a side wholesale.
  // Per-gid: keep whichever side has reviewed the card more (higher reps),
  // tie-broken by the later due date -- same "more study investment wins"
  // reasoning as the other fields here, just applied per-card instead of
  // to a whole list.
  function mergeSrs(a, b) {
    const merged = Object.assign({}, a || {});
    Object.keys(b || {}).forEach(gid => {
      const cur = merged[gid];
      const incoming = b[gid];
      if (!cur) { merged[gid] = incoming; return; }
      if (incoming.reps > cur.reps || (incoming.reps === cur.reps && incoming.due > cur.due)) {
        merged[gid] = incoming;
      }
    });
    return merged;
  }

  function mergeDayXp(a, b) {
    if (!a) return b; if (!b) return a;
    if (a.date === b.date) return { date: a.date, xp: Math.max(a.xp || 0, b.xp || 0) };
    return new Date(a.date).getTime() > new Date(b.date).getTime() ? a : b;
  }
  function mergeProgress(local, remote) {
    if (!local) return remote;
    if (!remote) return local;
    const union = (a, b) => Array.from(new Set([...(a || []), ...(b || [])]));
    // toDateString() (e.g. "Mon Aug 09 2026") puts the weekday first, so
    // comparing those strings directly is not chronological order -- parse
    // back to real Date objects to find which side is actually more recent.
    const localTime = local.lastActiveDate ? new Date(local.lastActiveDate).getTime() : 0;
    const remoteTime = remote.lastActiveDate ? new Date(remote.lastActiveDate).getTime() : 0;
    // Base is remote-then-local (so any field neither of the two blocks
    // below knows about -- e.g. migratedSplitIdsV1, or anything added
    // later -- survives the merge instead of silently vanishing, with
    // local's own copy of it preferred when both sides have one) --
    // MAX_MISSED-capped 6 fields below then override with the real merge.
    return Object.assign({}, remote, local, {
      xp: Math.max(local.xp || 0, remote.xp || 0),
      streak: Math.max(local.streak || 0, remote.streak || 0),
      lastActiveDate: remoteTime > localTime ? remote.lastActiveDate : local.lastActiveDate,
      completedLessons: union(local.completedLessons, remote.completedLessons),
      // capped queue -- union first so nothing genuinely unresolved on
      // either side is lost, then trim from the front (oldest) same as
      // the live eviction in afterAnswer().
      missedBank: union(local.missedBank, remote.missedBank).slice(-MAX_MISSED),
      wordHoard: union(local.wordHoard, remote.wordHoard),
      celebratedLevels: union(local.celebratedLevels, remote.celebratedLevels),
      legendary: union(local.legendary, remote.legendary),
      placementSeen: !!(local.placementSeen || remote.placementSeen),
      wordSrs: Object.assign({}, remote.wordSrs || {}, local.wordSrs || {}),
      stats: (local.stats && remote.stats) ? (JSON.stringify(local.stats).length >= JSON.stringify(remote.stats).length ? local.stats : remote.stats) : (local.stats || remote.stats),
      srs: mergeSrs(local.srs, remote.srs),
      dayXp: mergeDayXp(local.dayXp, remote.dayXp),
      xpByDay: (() => { const o = Object.assign({}, remote.xpByDay || {}); Object.entries(local.xpByDay || {}).forEach(([k, v]) => { o[k] = Math.max(o[k] || 0, v); }); return o; })(),
      activeDays: union(local.activeDays, remote.activeDays).slice(-90),
      perfectLessons: union(local.perfectLessons, remote.perfectLessons),
      storiesDone: union(local.storiesDone, remote.storiesDone),
      chestsOpened: union(local.chestsOpened, remote.chestsOpened),
    });
  }

  // Returns the number of courses written, or throws on invalid/unreadable input.
  function applyProgressPayload(payload) {
    if (!payload || typeof payload.courses !== "object") throw new Error("Not a valid sync payload");
    let count = 0;
    Object.keys(payload.courses).forEach(courseId => {
      let localCourse = null;
      try { localCourse = JSON.parse(localStorage.getItem(progressKeyFor(courseId)) || "null"); } catch (e) { /* corrupt local -- remote wins for this course */ }
      const merged = mergeProgress(localCourse, payload.courses[courseId]);
      localStorage.setItem(progressKeyFor(courseId), JSON.stringify(merged));
      count++;
    });
    return count;
  }

  const STREAK_MILESTONES = [3, 7, 14, 30, 50, 100, 200, 365];
  function updateStreakOnCompletion() {
    const today = new Date().toDateString();
    if (progress.lastActiveDate !== today) {
      const yesterday = new Date(Date.now() - 86400000).toDateString();
      progress.streak = progress.lastActiveDate === yesterday ? progress.streak + 1 : 1;
      progress.lastActiveDate = today;
      progress.activeDays = (progress.activeDays || []).filter(d => d !== today).concat(today).slice(-90);
      // The lastActiveDate guard above only lets this branch run once per
      // real calendar day, and streak either increments by exactly 1 or
      // resets to 1 -- so hitting an exact milestone value only ever
      // happens once per streak run, no separate "already shown" flag needed.
      if (STREAK_MILESTONES.includes(progress.streak)) showStreakMilestoneToast(progress.streak);
    }
    saveProgress();
  }
  // A brief, self-dismissing toast rather than a full modal -- a streak
  // milestone is a nice nudge, not something that should block the flow
  // back to the roadmap the way a level-complete celebration does.
  function showStreakMilestoneToast(days) {
    const ov = document.createElement("div");
    ov.className = "milestone-overlay";
    ov.innerHTML = `
      <div class="milestone-card" role="dialog" aria-modal="true">
        <div class="milestone-lamp">${ICON_FLAME}</div>
        <div class="milestone-num">${days}</div>
        <h3>${days}-day streak!</h3>
        <p>Your lamp has stayed lit ${days} days in a row. Keep it burning tomorrow.</p>
        ${weekStripHtml()}
        <button class="btn btn-primary btn-block" id="milestoneOk">Continue</button>
      </div>`;
    document.body.appendChild(ov);
    haptic([15, 30, 15, 30, 40]);
    playSealSound();
    fireConfetti();
    const close = () => ov.remove();
    ov.querySelector("#milestoneOk").addEventListener("click", close);
    ov.addEventListener("click", ev => { if (ev.target === ov) close(); });
  }
  // The last 7 days, each a small star: gold when that day had a lesson.
  function weekStripHtml() {
    const days = new Set(progress.activeDays || []);
    const out = [];
    for (let i = 6; i >= 0; i--) {
      const d = new Date(Date.now() - i * 86400000);
      const on = days.has(d.toDateString());
      out.push(`<span class="week-day ${on ? "on" : ""} ${i === 0 ? "today" : ""}"><svg viewBox="0 0 32 32" aria-hidden="true"><polygon points="16,1 20.4,5.4 26.6,5.4 26.6,11.6 31,16 26.6,20.4 26.6,26.6 20.4,26.6 16,31 11.6,26.6 5.4,26.6 5.4,20.4 1,16 5.4,11.6 5.4,5.4 11.6,5.4"/></svg><b>${d.toLocaleDateString("en", { weekday: "narrow" })}</b></span>`);
    }
    return `<div class="week-strip" aria-label="Last 7 days">${out.join("")}</div>`;
  }


  // Animates every [data-count] element's textContent from 0 up to its
  // target integer -- purely decorative, so a reduced-motion preference
  // just snaps straight to the final value instead of skipping it.
  function animateCountUps(container) {
    const els = container.querySelectorAll("[data-count]");
    const reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    els.forEach(el => {
      const target = Number(el.dataset.count) || 0;
      if (reduce || target === 0) { el.textContent = target; return; }
      const duration = Math.min(900, 250 + target * 12);
      const start = performance.now();
      function tick(now) {
        const p = Math.min(1, (now - start) / duration);
        const eased = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(eased * target);
        if (p < 1) requestAnimationFrame(tick);
      }
      requestAnimationFrame(tick);
    });
  }

  function refreshTopStats() {
    streakEl.textContent = progress.streak;
    streakEl.parentElement.classList.toggle("has-streak", progress.streak > 0);
    xpEl.textContent = progress.xp;
    wordsEl.textContent = progress.wordHoard.length;
    // Toggle on: unchanged behaviour (raw missed count). Toggle off: the
    // number a review session would actually play.
    const reviewable = wordOrderOn ? progress.missedBank.length : reviewableMissed().length;
    mistakesEl.textContent = reviewable;
    mistakesStatEl.classList.toggle("hidden", reviewable === 0);
    const poolSize = revisionPool().length;
    practiceEl.textContent = poolSize;
    practiceStatEl.classList.toggle("hidden", poolSize === 0);
  }

  // ---------- helpers ----------
  function shuffled(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function nativeTokens(s) {
    return s.trim().replace(/[.,!?;:،؟!""«»—–]/g, "").split(/\s+/).filter(Boolean);
  }

  // A finished lesson "fades" (like a cracked skill) once its review cards
  // have been due for more than three days -- tapping it re-runs the lesson.
  function lessonNeedsRefresh(lesson) {
    const srs = progress.srs || {};
    const limit = Date.now() - 3 * 86400000;
    for (let i = 0; i < (lesson.exercises || []).length; i++) {
      if (lesson.exercises[i].retired) continue;
      const c = srs[exGid(lesson, lesson.exercises[i], i)];
      if (c && c.due < limit) return true;
    }
    return false;
  }

  // Saved id of an exercise (review cards, mistakes). A course rebuilt into a
  // unit path (Arabic) reuses exercises in new lessons; those carry their
  // original id in `gid`, so nothing the learner has saved is lost.
  function exGid(lesson, ex, i) { return (ex && ex.gid) || `${lesson.id}:${i}`; }

  function isLessonUnlocked(flatIndex) {
    if (flatIndex === 0 || flatLessons[flatIndex].free) return true;
    let prev = flatIndex - 1;
    while (prev > 0 && flatLessons[prev].free) prev--; // library readings never block the path
    return progress.completedLessons.includes(flatLessons[prev].id);
  }

  function harvestWords(ex) {
    let words = [];
    if (ex.type === "word-bank") words = ex.answer;
    else if (ex.type === "multiple-choice" && ex.direction === `${course.lang}-en`) {
      words = nativeTokens(ex.prompt);
    }
    let added = 0;
    words.forEach(w => {
      if (!progress.wordHoard.includes(w)) { progress.wordHoard.push(w); added++; }
    });
    if (added) refreshTopStats();
  }

  // Lessons with 25 exercises were split into shorter "-p1"/"-p2" parts
  // (12/13 exercises each), which changes their id. A learner's
  // completedLessons list still has the old, now-nonexistent ids, so every
  // one of those lessons silently reads as "not done" — worse, since this
  // course unlocks sequentially, everything after the first broken id also
  // reads as locked and the roadmap looks reset. This recovers it: any old
  // id that isn't in the current course but has a "-p1"/"-p2" descendant
  // gets replaced by that descendant, crediting the learner for what they
  // already finished. Runs once per course (flagged), then saves.
  function migrateSplitLessonIds() {
    if (progress.migratedSplitIdsV1) return;
    const allIds = new Set(flatLessons.map(l => l.id));
    flatLessons.forEach(l => (l.from || []).forEach(id => allIds.add(id)));
    const migrated = [];
    (progress.completedLessons || []).forEach(oldId => {
      if (allIds.has(oldId)) { migrated.push(oldId); return; }
      const p1 = `${oldId}-p1`, p2 = `${oldId}-p2`;
      if (allIds.has(p1)) migrated.push(p1);
      if (allIds.has(p2)) migrated.push(p2);
    });
    progress.completedLessons = Array.from(new Set(migrated));
    progress.migratedSplitIdsV1 = true;
    saveProgress();
  }

  // Unit path (course.pathVersion): a new lesson counts as done when every old
  // lesson its sentences came from was done. Safe to run any number of times,
  // so progress synced later from another device is carried over too.
  function carryOverToPath() {
    if (!course || !course.pathVersion) return;
    const done = new Set(progress.completedLessons || []);
    const add = flatLessons.filter(l => l.from && l.from.length && !done.has(l.id) && l.from.every(id => done.has(id))).map(l => l.id);
    if (!add.length) return;
    progress.completedLessons.push(...add);
    saveProgress();
  }

  // ---------- offline downloads ----------
  // Two IndexedDB stores, deliberately separate from progress (which stays
  // in localStorage + Firestore, untouched by any of this): "courseData"
  // holds one record per course (the compiled JSON + its audio manifest,
  // written automatically on every successful online load -- cheap, since
  // course JSON tops out around 9MB even for the biggest course), and
  // "audioFiles" holds one blob per bundled audio file, populated only by
  // an explicit downloadCourse() call since those can run to ~170MB for a
  // course. courseData.audioDownloaded distinguishes "just seen once
  // online" (JSON cached, badge shows nothing) from "explicitly downloaded"
  // (badge shows done) -- a course with no audioManifest at all (Fusha,
  // Chechen, Ossetian, ...) counts as fully downloaded the moment its JSON
  // is cached, since there's nothing else to fetch for it.
  const OFFLINE_DB_NAME = "muhkam-offline-v1";
  let _offlineDbPromise = null;
  function openOfflineDb() {
    if (_offlineDbPromise) return _offlineDbPromise;
    _offlineDbPromise = new Promise((resolve, reject) => {
      const req = indexedDB.open(OFFLINE_DB_NAME, 1);
      req.onupgradeneeded = () => {
        const db = req.result;
        if (!db.objectStoreNames.contains("courseData")) {
          db.createObjectStore("courseData", { keyPath: "courseId" });
        }
        if (!db.objectStoreNames.contains("audioFiles")) {
          db.createObjectStore("audioFiles", { keyPath: "id" }).createIndex("courseId", "courseId");
        }
      };
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => reject(req.error);
    });
    return _offlineDbPromise;
  }
  function idbStore(name, mode) {
    return openOfflineDb().then(db => db.transaction(name, mode).objectStore(name));
  }
  function idbPut(name, record) {
    return idbStore(name, "readwrite").then(store => new Promise((resolve, reject) => {
      const req = store.put(record);
      req.onsuccess = () => resolve();
      req.onerror = () => reject(req.error);
    }));
  }
  function idbGet(name, key) {
    return idbStore(name, "readonly").then(store => new Promise((resolve, reject) => {
      const req = store.get(key);
      req.onsuccess = () => resolve(req.result || null);
      req.onerror = () => reject(req.error);
    }));
  }
  function idbDelete(name, key) {
    return idbStore(name, "readwrite").then(store => new Promise((resolve, reject) => {
      const req = store.delete(key);
      req.onsuccess = () => resolve();
      req.onerror = () => reject(req.error);
    }));
  }
  function idbGetAllByCourse(name, courseId) {
    return idbStore(name, "readonly").then(store => new Promise((resolve, reject) => {
      const req = store.index("courseId").getAll(courseId);
      req.onsuccess = () => resolve(req.result || []);
      req.onerror = () => reject(req.error);
    }));
  }
  function idbGetAll(name) {
    return idbStore(name, "readonly").then(store => new Promise((resolve, reject) => {
      const req = store.getAll();
      req.onsuccess = () => resolve(req.result || []);
      req.onerror = () => reject(req.error);
    }));
  }
  function audioFileId(courseId, file) { return `${courseId}|${file}`; }

  const _downloadedCourses = new Set();
  const _audioBlobUrls = new Map(); // "courseId|file" -> object URL
  const _downloadState = new Map(); // courseId -> { total, done, active }
  const _downloadListeners = new Set();
  let _hydrateDownloadedPromise = null;
  let _courseSizes = null; // courseId -> { jsonBytes, audioBytes }, fetched once
  let _armedForDelete = null; // courseId currently showing "tap again to remove"

  function onDownloadProgress(fn) { _downloadListeners.add(fn); return () => _downloadListeners.delete(fn); }
  function notifyDownloadProgress(courseId) {
    _downloadListeners.forEach(fn => fn(courseId, _downloadState.get(courseId) || null));
  }

  function formatBytes(bytes) {
    if (!bytes) return "0 MB";
    const mb = bytes / 1024 / 1024;
    return mb < 1 ? "< 1 MB" : `${mb < 10 ? mb.toFixed(1) : Math.round(mb)} MB`;
  }
  function courseSizeBytes(courseId) {
    const s = _courseSizes && _courseSizes[courseId];
    return s ? s.jsonBytes + s.audioBytes : 0;
  }
  function loadCourseSizes() {
    if (_courseSizes) return Promise.resolve(_courseSizes);
    return fetch(`data/course-sizes.json?v=${DATA_VERSION}`, { cache: "no-cache" })
      .then(r => r.ok ? r.json() : {})
      .then(json => { _courseSizes = json; return json; })
      .catch(() => { _courseSizes = {}; return _courseSizes; });
  }

  // Called once, lazily, before the course picker's first render each
  // session -- IndexedDB has no cheap "list downloaded courses" query, so
  // this is the one place that pays for a full courseData scan.
  function hydrateDownloadedCourses() {
    if (_hydrateDownloadedPromise) return _hydrateDownloadedPromise;
    _hydrateDownloadedPromise = Promise.all([
      idbGetAll("courseData").then(records => {
        records.forEach(r => { if (r.audioDownloaded) _downloadedCourses.add(r.courseId); });
      }).catch(() => {}),
      loadCourseSizes(),
    ]);
    return _hydrateDownloadedPromise;
  }

  // Populates the in-memory blob-URL map from whatever's already in
  // IndexedDB for this course, so playBundledAudio can stay fully
  // synchronous (no async IDB round-trip in the hot path) -- same reasoning
  // as Wird's cachedBlobFor. Safe to call for a course with nothing
  // downloaded yet; it just resolves having warmed zero entries.
  async function warmCourseAudioFromIdb(courseId) {
    const records = await idbGetAllByCourse("audioFiles", courseId).catch(() => []);
    records.forEach(r => {
      const key = audioFileId(courseId, r.file);
      if (!_audioBlobUrls.has(key)) _audioBlobUrls.set(key, URL.createObjectURL(r.blob));
    });
  }

  // One retry per file, matching playBundledAudio's retry-once pattern --
  // a single transient network blip shouldn't fail an otherwise-fine
  // download. Skips the fetch entirely for a file already sitting in
  // IndexedDB, so re-tapping download after a partial failure only pulls
  // what's actually missing instead of re-fetching everything.
  async function downloadOneFile(courseId, dir, file) {
    const id = audioFileId(courseId, file);
    if (await idbGet("audioFiles", id).catch(() => null)) return true;
    for (let attempt = 0; attempt < 2; attempt++) {
      try {
        const r = await fetch(`${dir}${file}`);
        if (r.ok) {
          const blob = await r.blob();
          await idbPut("audioFiles", { id, courseId, file, blob, bytes: blob.size, cachedAt: Date.now() });
          return true;
        }
      } catch (e) { /* try once more, then give up on this file */ }
    }
    return false;
  }

  async function downloadCourse(courseId) {
    const meta = COURSES.find(c => c.id === courseId);
    if (!meta) return;
    const bust = `v=${DATA_VERSION}`;
    const withVersion = url => url + (url.includes("?") ? "&" : "?") + bust;
    try {
      const res = await fetch(withVersion(meta.file), { cache: "no-cache" });
      if (!res.ok) throw new Error("Failed to load course data");
      const data = await res.json();
      let manifestJson = {};
      if (meta.audioManifest) {
        const mRes = await fetch(withVersion(meta.audioManifest), { cache: "no-cache" }).catch(() => null);
        if (mRes && mRes.ok) manifestJson = await mRes.json().catch(() => ({}));
      }

      const files = Array.from(new Set(Object.values(manifestJson).map(e => e.file)));
      _downloadState.set(courseId, { total: files.length, done: 0, failed: 0, active: true });
      notifyDownloadProgress(courseId);

      if (files.length) {
        const dir = meta.audioManifest.replace(/manifest\.json$/, "");
        const CONCURRENCY = 6;
        let idx = 0;
        const worker = async () => {
          while (idx < files.length) {
            const file = files[idx++];
            const ok = await downloadOneFile(courseId, dir, file);
            const state = _downloadState.get(courseId);
            state.done++;
            if (!ok) state.failed++;
            notifyDownloadProgress(courseId);
          }
        };
        await Promise.all(Array.from({ length: Math.min(CONCURRENCY, files.length) }, worker));
      }

      const finalState = _downloadState.get(courseId);
      const allAudioPresent = finalState.failed === 0;
      await idbPut("courseData", { courseId, data, audioManifest: manifestJson, cachedAt: Date.now(), audioDownloaded: allAudioPresent });
      _downloadState.set(courseId, { ...finalState, active: false });
      notifyDownloadProgress(courseId);
      if (allAudioPresent) {
        _downloadedCourses.add(courseId);
        if (courseId === activeCourseId) await warmCourseAudioFromIdb(courseId);
      } else {
        throw new Error(`${finalState.failed} of ${finalState.total} audio files failed -- tap again to retry just those`);
      }
    } catch (err) {
      // The one invariant that must hold no matter what fails: the button
      // can never be left stuck showing "downloading" forever. This is
      // exactly the bug a real device hit -- a fetch or IndexedDB error
      // partway through left _downloadState.active permanently true, so
      // the spinner just spun forever with no way out except a reload.
      const prior = _downloadState.get(courseId) || { total: 0, done: 0, failed: 0 };
      const quotaExceeded = err && (err.name === "QuotaExceededError" || /quota/i.test(err.message || ""));
      _downloadState.set(courseId, { ...prior, active: false, error: quotaExceeded ? "Not enough storage on this device" : (err.message || "Download failed") });
      notifyDownloadProgress(courseId);
      throw err;
    }
  }

  async function deleteCourseDownload(courseId) {
    const meta = COURSES.find(c => c.id === courseId);
    const records = await idbGetAllByCourse("audioFiles", courseId).catch(() => []);
    await Promise.all(records.map(r => idbDelete("audioFiles", r.id)));
    records.forEach(r => {
      const key = audioFileId(courseId, r.file);
      const url = _audioBlobUrls.get(key);
      if (url) { URL.revokeObjectURL(url); _audioBlobUrls.delete(key); }
    });
    // A course with no bundled audio has nothing meaningful to "keep
    // cached but not downloaded" -- deleting its download means forgetting
    // it entirely. A course WITH audio keeps its (small) JSON cached so a
    // later offline open still shows the roadmap, just without sound;
    // only the audioDownloaded flag flips off.
    if (meta && meta.audioManifest) {
      const rec = await idbGet("courseData", courseId).catch(() => null);
      if (rec) await idbPut("courseData", { ...rec, audioDownloaded: false });
    } else {
      await idbDelete("courseData", courseId);
    }
    _downloadedCourses.delete(courseId);
    _downloadState.delete(courseId);
    notifyDownloadProgress(courseId);
  }

  // ---------- boot ----------
  async function loadCourseData(courseId) {
    const meta = COURSES.find(c => c.id === courseId) || COURSES[0];
    const bust = `v=${DATA_VERSION}`;
    const withVersion = url => url + (url.includes("?") ? "&" : "?") + bust;
    let data, manifestJson;
    try {
      if (!navigator.onLine) throw new Error("Offline");
      const [res, manifestRes] = await Promise.all([
        fetch(withVersion(meta.file), { cache: "no-cache" }),
        meta.audioManifest ? fetch(withVersion(meta.audioManifest), { cache: "no-cache" }).catch(() => null) : Promise.resolve(null),
      ]);
      if (!res.ok) throw new Error("Failed to load course data");
      data = await res.json();
      manifestJson = (manifestRes && manifestRes.ok) ? await manifestRes.json().catch(() => ({})) : {};
      // Fire-and-forget write-through: keeps this course's JSON warm for a
      // future offline open even if the learner never taps "download" --
      // never preserves a false audioDownloaded=true from a stale record.
      idbGet("courseData", courseId).then(existing => idbPut("courseData", {
        courseId, data, audioManifest: manifestJson, cachedAt: Date.now(),
        audioDownloaded: (existing && existing.audioDownloaded) || !meta.audioManifest,
      })).catch(() => {});
    } catch (networkErr) {
      const cached = await idbGet("courseData", courseId).catch(() => null);
      if (!cached) throw networkErr;
      data = cached.data;
      manifestJson = cached.audioManifest || {};
    }
    course = data.course;
    course.id = meta.id;
    setAudioManifest(manifestJson);
    warmCourseAudioFromIdb(courseId).catch(() => {});
    _voicePollAttempts = 0;
    pollVoicesUntilFound();

    flatLessons = [];
    exerciseIndex = new Map();
    unitExtras = new Map();
    course.levels.forEach(level => {
      level.lessons.forEach(lesson => {
        // Optional practice sits outside the path: it never blocks or counts.
        if (lesson.optional) unitExtras.set(lesson.unit, { ...lesson, levelId: level.id });
        else flatLessons.push({ ...lesson, levelId: level.id });
        // "retired" exercises keep their slot so saved `lesson:index` ids (SRS,
        // mistakes) still point at the same exercise; they are just never served.
        lesson.exercises.forEach((ex, i) => {
          if (ex.retired) return;
          const gid = exGid(lesson, ex, i);
          if (!exerciseIndex.has(gid)) exerciseIndex.set(gid, { lesson, exercise: ex });
        });
      });
    });

    document.documentElement.style.setProperty("--font-native", course.fontNative || "var(--font-arabic)");
    document.title = `Polyglot — ${course.title}`;
    const courseToggleLabel = document.getElementById("courseToggleLabel");
    if (courseToggleLabel) courseToggleLabel.textContent = course.flag || course.languageName || course.id;
    const hoardNativeLabel = document.getElementById("hoardNativeLabel");
    if (hoardNativeLabel) hoardNativeLabel.textContent = (course.uiStrings && course.uiStrings.wordHoard) || "";
  }

  async function switchCourse(courseId) {
    if (courseId === activeCourseId) return;
    cancelAdvance();
    session = null;
    activeCourseId = courseId;
    localStorage.setItem(ACTIVE_COURSE_KEY, courseId);
    currentLevelId = null;
    await loadCourseData(courseId);
    progress = loadProgress();
    migrateSplitLessonIds();
    refreshTopStats();
    renderHome();
  }

  // Pulls the cloud copy and merges it into local progress for every
  // course. Shared by boot() (runs once automatically) and the "Sync now"
  // button, which exists because a device only ever auto-pulls once, at
  // boot -- progress made on another device afterward never shows up here
  // until either a full reload or an explicit manual sync.
  async function syncFromCloud() {
    if (!(window.CloudSync && window.CloudSync.user)) return { found: false };
    const remote = await window.CloudSync.pullProgress();
    let found = false, lessonsInCloud = 0;
    if (remote && remote.courses) {
      found = true;
      lessonsInCloud = Object.keys(remote.courses)
        .reduce((n, id) => n + ((remote.courses[id].completedLessons || []).length), 0);
      applyProgressPayload(remote);
      progress = loadProgress();
    }
    // Always push the merged result back up, not only when the cloud had
    // nothing at all. A cloud document can exist with a courses object
    // that's empty or missing this course entirely (e.g. a push from this
    // account genuinely never landed) -- pulling alone would silently
    // leave that gap in place until the next lesson happens to trigger a
    // save, which is exactly the state a "Sync now" tap is supposed to fix
    // immediately.
    //
    // Awaited (not fire-and-forget): a caller reporting "uploaded" to the
    // user needs that to mean the write actually happened, not just that
    // it was scheduled -- the previous version said "uploaded too" the
    // instant the debounced write was queued, which could show success
    // right before that same write silently failed 800ms later.
    await window.CloudSync.pushProgressNow(buildProgressPayload());
    return { found, lessonsInCloud };
  }

  // Reachable only when the active course has never been loaded on this
  // device before (so there's nothing in IndexedDB to fall back to) AND
  // there's no network to fetch it fresh. Before offline downloads existed,
  // this exact situation was structurally impossible to reach -- the old
  // sw.js kill switch meant the app itself never even opened offline, so
  // boot() never got the chance to hang here. Now that the shell loads
  // offline, this needs its own message instead of leaving the learner
  // staring at unfilled "0" placeholders with no explanation.
  function renderOfflineBootFailure() {
    screenEl.innerHTML = `
      <div class="summary">
        <h2>No connection</h2>
        <p>This course hasn't been downloaded for offline use yet, and there's no connection to load it fresh. Reconnect, or open a different course you've already downloaded.</p>
        <button class="btn btn-primary" id="offlineRetryBtn">Try again</button>
      </div>
    `;
    document.getElementById("offlineRetryBtn").addEventListener("click", () => window.location.reload());
  }

  async function boot() {
    try {
      await loadCourseData(activeCourseId);
    } catch (e) {
      renderOfflineBootFailure();
      wireGlobalUi();
      return;
    }
    progress = loadProgress();
    if (window.CloudSync && window.CloudSync.user) {
      try { await syncFromCloud(); } catch (e) { /* offline — continue with local progress */ }
    }
    migrateSplitLessonIds();
    refreshTopStats();
    updateSoundToggleUI();
    renderHome();
    wireGlobalUi();
  }

  // Reads a course's saved progress straight from localStorage without
  // switching to it or loading its (potentially uncached) course JSON --
  // the course picker needs this for every course at once just to render,
  // so it has to stay cheap. Returns null for a course that's never been
  // opened (no progress key written yet) so the caller can show "Not
  // started" instead of a misleading "0 lessons".
  function readCourseStats(courseId) {
    try {
      const raw = localStorage.getItem(progressKeyFor(courseId));
      if (!raw) return null;
      const p = JSON.parse(raw);
      const lessonsDone = (p.completedLessons || []).length;
      if (lessonsDone === 0 && !(p.xp > 0)) return null;
      return { lessonsDone, streak: p.streak || 0, xp: p.xp || 0 };
    } catch (e) {
      return null; // corrupt entry for that course -- treat as not started
    }
  }

  const COURSE_SECTIONS = [
    { group: "established", title: "Languages" },
    { group: "world", title: "World Languages" },
    { group: "underserved", title: "Underserved Languages" },
    { group: "devotional", title: "Devotional Texts" },
  ];

  const DL_ICON = {
    none: `<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M12 4v11m0 0l-4-4m4 4l4-4M5 19h14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
    downloading: `<svg class="course-card-dl-spin" viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2.2" stroke-dasharray="34 20" stroke-linecap="round"/></svg>`,
    done: `<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M5 12.5l4.3 4.3L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
    error: `<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M12 8v5M12 16.2v.1" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>`,
    armed: `<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M5 7h14M9 7V5a1 1 0 011-1h4a1 1 0 011 1v2m-9 0l1 12a1 1 0 001 1h8a1 1 0 001-1l1-12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
  };
  // "active" (spinner still spinning) is only ever momentary -- the real
  // state that must survive a failure is read straight off _downloadState
  // rather than a separate flag, so there's exactly one source of truth
  // for "is this course's download stuck/broken/done" and the button can
  // never end up frozen on the spinner (the bug a real device hit).
  function courseDlState(courseId) {
    const st = _downloadState.get(courseId);
    if (st && st.active) return "downloading";
    if (st && st.error) return "error";
    if (_armedForDelete === courseId) return "armed";
    return _downloadedCourses.has(courseId) ? "done" : "none";
  }
  function courseDlProgressPct(courseId) {
    const st = _downloadState.get(courseId);
    if (!st || !st.total) return 0;
    return Math.round((st.done / st.total) * 100);
  }
  function courseDlLabel(courseId, dlState) {
    const dlSt = _downloadState.get(courseId);
    const size = formatBytes(courseSizeBytes(courseId));
    if (dlState === "armed") return "Tap again to remove this download";
    if (dlState === "done") return `Downloaded (${size}) — tap to remove`;
    if (dlState === "downloading") return `Downloading for offline (${courseDlProgressPct(courseId)}%)`;
    if (dlState === "error") return `Download failed: ${dlSt && dlSt.error} — tap to retry`;
    return `Download for offline (${size})`;
  }
  function courseDlSideText(courseId, dlState) {
    if (dlState === "downloading") return `${courseDlProgressPct(courseId)}%`;
    if (dlState === "none" || dlState === "done") return formatBytes(courseSizeBytes(courseId));
    return "";
  }
  function courseCardHtml(meta) {
    const s = meta.id === activeCourseId ? { lessonsDone: progress.completedLessons.length, streak: progress.streak, xp: progress.xp } : readCourseStats(meta.id);
    const total = (_courseSizes && _courseSizes[meta.id] && _courseSizes[meta.id].lessons) || 0;
    const cardPct = s && total ? Math.min(100, Math.round((s.lessonsDone / total) * 100)) : 0;
    const statsHtml = s
      ? `<span class="course-card-progress" aria-label="${cardPct}% complete"><span class="course-card-progress-fill" style="width:${Math.max(cardPct, 2)}%"></span></span>
        <span class="course-card-pct">${s.lessonsDone}/${total || "?"} lessons</span>
        <span class="course-card-stats">
          <span class="course-card-pill">${s.xp} XP</span>
          ${s.streak > 0 ? `<span class="course-card-pill course-card-pill--streak">${s.streak}${ICON_FLAME}</span>` : ""}
        </span>`
      : `<span class="course-card-empty">Not started — tap to begin</span>`;
    const dlState = courseDlState(meta.id);
    const dlLabel = courseDlLabel(meta.id, dlState);
    return `
      <div class="course-card course-card--${meta.accent} ${meta.id === activeCourseId ? "active" : ""}">
        ${meta.id === activeCourseId ? `<span class="atlas-now">Learning now</span>` : ""}
        <span class="course-card-photo" aria-hidden="true"><img src="${coursePhoto(meta.id)}" alt="" loading="lazy" decoding="async" onerror="this.parentNode.remove()"></span>
        <button class="course-card-main" data-course="${meta.id}">
          <span class="course-card-native" dir="auto">${meta.native}</span>
          <span class="course-card-en">${meta.en}</span>
          ${statsHtml}
        </button>
        <button type="button" class="course-card-dl" data-course-dl="${meta.id}" data-dl-state="${dlState}" aria-label="${dlLabel}" title="${dlLabel}">
          ${DL_ICON[dlState] || DL_ICON.done}
        </button>
        <span class="course-card-dl-pct" data-dl-pct="${meta.id}">${courseDlSideText(meta.id, dlState)}</span>
        <div class="course-card-dl-bar" data-dl-bar="${meta.id}" style="width:${dlState === "downloading" ? courseDlProgressPct(meta.id) : 0}%"></div>
      </div>
    `;
  }

  // The course "Atlas": languages grouped by where they're spoken, each
  // region opened by a landscape; search + region chips jump/filter.
  const REGIONS = [
    { id: "europe", name: "Europe & the Americas", blurb: "Romance, Germanic and Semitic voices of the Mediterranean and beyond", photo: "land-14", ids: ["spanish", "french", "italian", "german", "maltese", "greek"] },
    { id: "caucasus", name: "The Caucasus", blurb: "Mountain languages between the Black Sea and the Caspian", photo: "land-1", ids: ["georgian", "chechen", "avar", "kabardian", "ossetian", "kumyk"] },
    { id: "turkic", name: "Anatolia, the Volga & Central Asia", blurb: "Along the Silk Road, from the Bosphorus to the steppe", photo: "land-12", ids: ["turkish", "tatar", "kazakh", "uzbek", "turkmen", "tajik"] },
    { id: "mideast", name: "The Middle East", blurb: "Arabic in its many voices, and Hebrew", photo: "land-5", ids: ["arabic", "syrian", "emirati", "hebrew"] },
    { id: "southasia", name: "Afghanistan & South Asia", blurb: "Persian, Pashto and Urdu, from Kabul to Lahore", photo: "land-3", ids: ["dari", "pashto", "urdu"] },
    { id: "eastasia", name: "East Asia", blurb: "Mandarin, through pinyin", photo: "land-4", ids: ["chinese"] },
  ];
  function regionCourses(r) { return r.ids.map(id => COURSES.find(c => c.id === id)).filter(Boolean); }
  function atlasRegions() {
    const placed = new Set(REGIONS.flatMap(r => r.ids));
    const rest = COURSES.filter(c => !placed.has(c.id));
    return rest.length ? [...REGIONS, { id: "more", name: "More languages", blurb: "", photo: "land-2", ids: rest.map(c => c.id) }] : REGIONS;
  }

  async function renderCoursePicker() {
    await hydrateDownloadedCourses();
    const list = document.getElementById("courseList");
    const regions = atlasRegions().filter(r => regionCourses(r).length);
    const total = COURSES.length;
    list.innerHTML = `
      <div class="atlas-intro">
        <div class="atlas-search"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M20 20l-3.5-3.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
          <input type="search" id="atlasSearch" placeholder="Search ${total} languages" autocomplete="off" aria-label="Search languages"></div>
        <nav class="atlas-chips" aria-label="Regions">${regions.map(r => `<button type="button" class="atlas-chip" data-region="${r.id}"><img src="img/photo/${r.photo}.webp" alt="" loading="lazy">${r.name.replace(/^The /, "")}<b>${regionCourses(r).length}</b></button>`).join("")}</nav>
      </div>
      ${regions.map((r, i) => `
        <section class="course-section atlas-region" id="region-${r.id}" style="--ri:${i}">
          <header class="atlas-banner">
            <img src="img/photo/${r.photo}.webp" alt="" loading="lazy" decoding="async">
            <div class="atlas-banner-text"><h4 class="course-section-title">${r.name}</h4>${r.blurb ? `<p>${r.blurb}</p>` : ""}</div>
            <span class="atlas-count">${regionCourses(r).length}</span>
          </header>
          <div class="course-grid atlas-grid">${regionCourses(r).map(courseCardHtml).join("")}</div>
        </section>`).join("")}
      <p class="atlas-empty hidden" id="atlasEmpty">No language matches that search.</p>
    `;
    list.querySelectorAll(".atlas-chip").forEach(chip => chip.addEventListener("click", () => {
      const sec = document.getElementById("region-" + chip.dataset.region);
      if (sec) sec.scrollIntoView({ behavior: "smooth", block: "start" });
    }));
    const search = document.getElementById("atlasSearch");
    search.addEventListener("input", () => {
      const q = search.value.trim().toLowerCase();
      let any = false;
      list.querySelectorAll(".atlas-region").forEach(sec => {
        const regionName = sec.querySelector(".course-section-title").textContent.toLowerCase();
        let shown = 0;
        sec.querySelectorAll(".course-card").forEach(card => {
          const hit = !q || card.textContent.toLowerCase().includes(q) || regionName.includes(q);
          card.classList.toggle("hidden", !hit); if (hit) shown++;
        });
        sec.classList.toggle("hidden", !shown); if (shown) any = true;
      });
      document.getElementById("atlasEmpty").classList.toggle("hidden", any);
    });
    renderDownloadsSummary();
    list.querySelectorAll(".course-card-main").forEach(btn => {
      btn.addEventListener("click", async () => {
        const id = btn.dataset.course;
        courseModal.classList.add("hidden");
        await switchCourse(id);
      });
    });
    list.querySelectorAll(".course-card-dl").forEach(btn => {
      btn.addEventListener("click", async (e) => {
        e.stopPropagation();
        const id = btn.dataset.courseDl;
        const state = courseDlState(id);
        if (state === "downloading") return;
        // Deleting a download is a real loss (could be 100+ MB re-fetched
        // later) -- a stray tap shouldn't be able to do it in one motion.
        // First tap on a completed download arms it; the SAME tap target
        // has to be tapped again within 3s to actually delete.
        if (state === "done") {
          _armedForDelete = id;
          refreshCourseDlButton(id);
          clearTimeout(_disarmTimer);
          _disarmTimer = setTimeout(() => {
            if (_armedForDelete === id) { _armedForDelete = null; refreshCourseDlButton(id); }
          }, 3000);
          return;
        }
        if (state === "armed") {
          clearTimeout(_disarmTimer);
          _armedForDelete = null;
        }
        const unsub = onDownloadProgress((cid) => { if (cid === id) refreshCourseDlButton(id); });
        try {
          if (state === "armed") {
            await deleteCourseDownload(id);
          } else {
            await downloadCourse(id);
          }
        } catch (err) {
          console.warn("Course download failed", err);
        } finally {
          unsub();
          refreshCourseDlButton(id);
          renderDownloadsSummary();
        }
      });
    });
  }

  let _disarmTimer = null;

  function refreshCourseDlButton(courseId) {
    const btn = document.querySelector(`.course-card-dl[data-course-dl="${courseId}"]`);
    if (!btn) return;
    const dlState = courseDlState(courseId);
    const dlLabel = courseDlLabel(courseId, dlState);
    btn.dataset.dlState = dlState;
    btn.setAttribute("aria-label", dlLabel);
    btn.setAttribute("title", dlLabel);
    btn.innerHTML = DL_ICON[dlState] || DL_ICON.done;
    const pctEl = document.querySelector(`.course-card-dl-pct[data-dl-pct="${courseId}"]`);
    if (pctEl) pctEl.textContent = courseDlSideText(courseId, dlState);
    const barEl = document.querySelector(`.course-card-dl-bar[data-dl-bar="${courseId}"]`);
    if (barEl) barEl.style.width = `${dlState === "downloading" ? courseDlProgressPct(courseId) : 0}%`;
  }

  async function renderDownloadsSummary() {
    const el = document.getElementById("downloadsSummary");
    if (!el) return;
    const downloadedBytes = Array.from(_downloadedCourses).reduce((sum, id) => sum + courseSizeBytes(id), 0);
    let quotaText = "";
    if (navigator.storage && navigator.storage.estimate) {
      try {
        const { usage, quota } = await navigator.storage.estimate();
        if (typeof quota === "number" && quota > 0) {
          quotaText = ` · ${formatBytes(quota - usage)} free on this device`;
        }
      } catch (e) { /* estimate() unsupported or denied -- just skip the free-space part */ }
    }
    el.textContent = _downloadedCourses.size
      ? `${_downloadedCourses.size} course${_downloadedCourses.size === 1 ? "" : "s"} downloaded (${formatBytes(downloadedBytes)})${quotaText}`
      : `No courses downloaded yet${quotaText}`;
  }

  function wireGlobalUi() {
    wireTabbar();
    themeToggleEl.addEventListener("click", toggleTheme);
    soundToggleEl.addEventListener("click", toggleSound);
    const wordOrderToggleEl = document.getElementById("wordOrderToggle");
    if (wordOrderToggleEl) wordOrderToggleEl.addEventListener("click", toggleWordOrder);
    updateWordOrderToggleUI();
    wireOfflineIndicator();
    wirePullToRefresh();
    const testSoundBtn = document.getElementById("testSoundBtn");
    if (testSoundBtn) {
      testSoundBtn.addEventListener("click", () => {
        playCorrectSound();
        setTimeout(() => {
          const diagEl = document.getElementById("audioDiagnostic");
          if (!diagEl) return;
          if (_lastAudioError) {
            diagEl.textContent = `Playback error: ${_lastAudioError}`;
            return;
          }
          // On iPhone/iPad, the physical silent switch mutes generated sound
          // effects like this one (a real iOS behavior, not a bug) — but not
          // spoken audio, which is why voice playback still works either way.
          diagEl.textContent = "If you didn't hear it: on iPhone/iPad, check the side silent-mode switch — it mutes short sound effects, though voice playback still works either way.";
        }, 250);
      });
    }

    const syncNowBtn = document.getElementById("syncNowBtn");
    const syncStatusEl = document.getElementById("syncStatus");
    if (syncNowBtn) {
      syncNowBtn.addEventListener("click", async () => {
        if (!(window.CloudSync && window.CloudSync.user)) {
          if (syncStatusEl) syncStatusEl.textContent = "Not signed in.";
          return;
        }
        syncNowBtn.disabled = true;
        if (syncStatusEl) syncStatusEl.textContent = "Syncing…";
        try {
          const result = await syncFromCloud();
          refreshTopStats();
          renderHome();
          if (syncStatusEl) {
            syncStatusEl.textContent = result.found
              ? `Synced — found ${result.lessonsInCloud} completed lesson(s) in the cloud; this device's progress was uploaded too.`
              : "The cloud had no saved progress for this account — this device's progress was uploaded.";
          }
        } catch (e) {
          // Show the real reason (e.g. Firestore's own error code, like
          // "permission-denied") instead of a generic guess -- a security
          // rules problem and a network blip look identical to the user
          // otherwise, and only one of them is fixed by "try again later".
          if (syncStatusEl) syncStatusEl.textContent = `Sync failed: ${(e && (e.code || e.message)) || "unknown error"}`;
        } finally {
          syncNowBtn.disabled = false;
        }
      });
    }

    courseToggleEl.addEventListener("click", async () => {
      await renderCoursePicker();
      courseModal.classList.remove("hidden");
    });
    document.getElementById("courseClose").addEventListener("click", () => {
      courseModal.classList.add("hidden");
    });
    courseModal.addEventListener("click", e => {
      if (e.target === courseModal) courseModal.classList.add("hidden");
    });

    wordsStatEl.addEventListener("click", () => {
      renderHoard();
      hoardModal.classList.remove("hidden");
    });

    mistakesStatEl.addEventListener("click", () => {
      if (progress.missedBank.length === 0) return;
      cancelAdvance();
      startReview();
    });

    practiceStatEl.addEventListener("click", () => {
      cancelAdvance();
      startRevision();
    });

    function closeMobileMenu() {
      mobileMenuPanelEl.classList.remove("open");
      menuToggleBtnEl.setAttribute("aria-expanded", "false");
    }
    menuToggleBtnEl.addEventListener("click", () => {
      const nowOpen = mobileMenuPanelEl.classList.toggle("open");
      menuToggleBtnEl.setAttribute("aria-expanded", String(nowOpen));
    });
    mobileMenuPanelEl.querySelectorAll("button").forEach(btn => {
      btn.addEventListener("click", closeMobileMenu);
    });
    document.addEventListener("click", e => {
      if (mobileMenuPanelEl.classList.contains("open") && !mobileMenuEl.contains(e.target)) {
        closeMobileMenu();
      }
    });

    document.getElementById("hoardClose").addEventListener("click", () => {
      hoardModal.classList.add("hidden");
    });
    hoardModal.addEventListener("click", e => {
      if (e.target === hoardModal) hoardModal.classList.add("hidden");
    });

    document.getElementById("dialogueClose").addEventListener("click", () => {
      dialogueModal.classList.add("hidden");
    });
    dialogueModal.addEventListener("click", e => {
      if (e.target === dialogueModal) dialogueModal.classList.add("hidden");
    });

    document.addEventListener("keydown", e => {
      if (advanceTimer && e.key === "Enter") { e.preventDefault(); cancelAdvance(); renderExercise(); return; }
      if (e.key === "Enter") { const cb = document.getElementById("checkBtn"); if (cb && !cb.disabled) { e.preventDefault(); cb.click(); return; } }
      if (/^[1-4]$/.test(e.key)) {
        const opts = Array.from(document.querySelectorAll(".options .option:not(:disabled)"));
        const opt = opts[Number(e.key) - 1];
        if (opt) opt.click();
      }
    });
  }

  function renderHoard() {
    const list = document.getElementById("hoardList");
    if (progress.wordHoard.length === 0) {
      list.removeAttribute("dir");
      list.innerHTML = `
        <div class="hoard-empty">
          <svg class="hoard-empty-icon" viewBox="0 0 48 48" width="40" height="40" aria-hidden="true">
            <path d="M40 8c-11 0-25 8-29 23-1.2 4.3 1.6 7.4 5.4 6 15-5.6 23.6-19.6 23.6-29z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>
            <path d="M17 29 8 40" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
          </svg>
          <p>No words collected yet — answer exercises correctly to fill your hoard.</p>
        </div>
      `;
      return;
    }
    list.setAttribute("dir", course.dir);
    const withAudio = new Set(progress.wordHoard.filter(w => manifestEntry(w)));
    list.innerHTML = `<p class="hoard-count" dir="ltr"><b>${progress.wordHoard.length}</b> words · tap one to hear it and see it in use</p>` + progress.wordHoard.slice().reverse()
      .map((w, i) => `<button class="hoard-word tap-word ${withAudio.has(w) ? "has-audio" : ""}" style="--d:${Math.min(i, 40) * 18}ms" dir="${course.dir}" lang="${course.lang}">${w}</button>`).join("");
  }

  function showDialogue(topic) {
    document.getElementById("dialogueTitle").innerHTML = `${topic.title}`;
    const sub = dialogueModal.querySelector(".modal-sub"); if (sub) sub.hidden = false;
    document.getElementById("dialogueList").innerHTML = topic.dialogue.map(turn => `
      <div class="dialogue-turn">
        <span class="dialogue-speaker">${turn.sp}</span>
        <p class="dialogue-native" dir="${course.dir}" lang="${course.lang}">${turn.native}</p>
        <p class="dialogue-en">${turn.en}</p>
      </div>
    `).join("");
    dialogueModal.classList.remove("hidden");
  }

  // Chapter notes: the grammar topic behind a chapter, shown in the same
  // modal as the lesson dialogues but with the rule, pattern and fact too.
  function showChapterNotes(topic) {
    if (!topic) return;
    const esc = s => String(s || "");
    document.getElementById("dialogueTitle").innerHTML = esc(topic.title);
    const sub = dialogueModal.querySelector(".modal-sub"); if (sub) sub.hidden = true;
    const dlg = (topic.dialogue || []).map(turn => `
      <div class="dialogue-turn">
        <span class="dialogue-speaker">${turn.sp}</span>
        <p class="dialogue-native" dir="${course.dir}" lang="${course.lang}">${turn.native}</p>
        <p class="dialogue-en">${turn.en}</p>
      </div>`).join("");
    document.getElementById("dialogueList").innerHTML = `
      ${topic.pattern ? `<div class="notes-pattern" dir="auto">${esc(topic.pattern)}</div>` : ""}
      ${topic.explanation ? `<p class="notes-expl">${esc(topic.explanation)}</p>` : ""}
      ${topic.fact ? `<p class="notes-fact"><b>Did you know?</b> ${esc(topic.fact)}</p>` : ""}
      ${dlg ? `<div class="notes-dialogue-label">Dialogue</div>${dlg}` : ""}`;
    dialogueModal.classList.remove("hidden");
  }




  // ======== Learning strategies (each can be switched off in Me → How you learn) ========
  const LEARN_KEY = "muhkam-learn-settings";
  // Only preferences that depend on taste or situation are switchable;
  // the learning method itself (word-level review, interleaving, examples
  // before rules, mistake explanations, lenient checking, mastery, weak
  // spots) is always on.
  const LEARN_FEATURES = [
    { k: "recall", name: "Type the answer", desc: "Later in a lesson some questions ask you to type the translation instead of picking it. Turn off if typing is awkward right now." },
    { k: "listenFirst", name: "Listen first", desc: "New phrases play before you see them; tap to reveal the text. Turn off if you can't use sound." },
    { k: "shadow", name: "Say it aloud", desc: "A button to record yourself repeating a new phrase and compare with the speaker." },
    { k: "roleplay", name: "Play a role in stories", desc: "In stories you choose the second speaker's lines yourself instead of just reading them." },
    { k: "warmup", name: "Daily warm-up", desc: "Your first lesson of the day starts with 5 quick review cards." },
  ];
  function learnSettings() { try { return JSON.parse(localStorage.getItem(LEARN_KEY) || "{}") || {}; } catch (e) { return {}; } }
  const SWITCHABLE = new Set(["recall", "listenFirst", "shadow", "roleplay", "warmup"]);
  function featureOn(k) { return !SWITCHABLE.has(k) || learnSettings()[k] !== false; }
  function setFeature(k, on) { const s = learnSettings(); if (on) delete s[k]; else s[k] = false; try { localStorage.setItem(LEARN_KEY, JSON.stringify(s)); } catch (e) {} }
  function learnSettingsHtml() {
    return `<section class="profile-section" id="learnSettings">
      <h3>How you learn</h3>
      <p class="profile-sub">These are on by default. Switch off any that don't suit you.</p>
      <div class="learn-list">
        ${LEARN_FEATURES.map(f => `
          <label class="learn-row">
            <span class="learn-text"><b>${f.name}</b><span>${f.desc}</span></span>
            <input type="checkbox" class="learn-toggle" data-k="${f.k}" ${featureOn(f.k) ? "checked" : ""}>
            <span class="learn-switch" aria-hidden="true"></span>
          </label>`).join("")}
      </div>
    </section>`;
  }

  // --- #8 lenient comparison ---
  const CONTRACTIONS = { "i'm": "i am", "you're": "you are", "we're": "we are", "they're": "they are", "he's": "he is", "she's": "she is", "it's": "it is", "that's": "that is", "what's": "what is", "there's": "there is", "where's": "where is", "who's": "who is", "isn't": "is not", "aren't": "are not", "wasn't": "was not", "weren't": "were not", "don't": "do not", "doesn't": "does not", "didn't": "did not", "can't": "cannot", "won't": "will not", "i've": "i have", "you've": "you have", "we've": "we have", "they've": "they have", "i'll": "i will", "you'll": "you will", "we'll": "we will", "i'd": "i would", "let's": "let us", "haven't": "have not", "hasn't": "has not", "couldn't": "could not", "shouldn't": "should not", "wouldn't": "would not" };
  function normAnswer(s, lenient) {
    let x = String(s || "").toLowerCase().replace(/[’`]/g, "'").replace(/[.,!?;:"«»()\-–—]/g, " ").replace(/\s+/g, " ").trim();
    if (!lenient) return x;
    x = x.split(" ").map(w => CONTRACTIONS[w] || w).join(" ").replace(/\bcan not\b/g, "cannot");
    x = x.split(" ").filter(w => !["a", "an", "the"].includes(w)).join(" ");
    return x.replace(/'/g, "");
  }
  function editDistance(a, b) {
    const m = a.length, n = b.length; if (!m) return n; if (!n) return m;
    let prev = Array.from({ length: n + 1 }, (_, j) => j);
    for (let i = 1; i <= m; i++) {
      const cur = [i];
      for (let j = 1; j <= n; j++) cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      prev = cur;
    }
    return prev[n];
  }
  // every English rendering the course gives this native sentence
  function acceptedTranslations(native, main) {
    const out = new Set([main]);
    const key = native.replace(/\s+/g, " ").trim();
    flatLessons.forEach(l => (l.exercises || []).forEach(e => {
      if (e.type === "multiple-choice" && e.direction === `${course.lang}-en` && e.prompt && e.prompt.replace(/\s+/g, " ").trim() === key) out.add(e.options[e.answerIndex]);
      if (e.type === "word-bank" && e.direction === `en-${course.lang}` && Array.isArray(e.answer) && e.answer.join(" ") === key) out.add(e.prompt);
    }));
    return [...out];
  }
  function checkTyped(typed, accepted) {
    const lenient = featureOn("lenient");
    const t = normAnswer(typed, lenient);
    if (!t) return { ok: false };
    for (const a of accepted) { if (t === normAnswer(a, lenient)) return { ok: true, exact: true, match: a }; }
    if (lenient) {
      for (const a of accepted) {
        const n = normAnswer(a, true);
        if (editDistance(t, n) <= Math.max(1, Math.floor(n.length / 12))) return { ok: true, typo: true, match: a };
      }
    }
    return { ok: false };
  }

  // --- #1 typed recall ---
  function shouldType(ex) {
    if (!featureOn("recall") || !session || session.mode !== "lesson") return false;
    if (ex._typeDecided) return ex._typed;
    ex._typeDecided = true;
    ex._typed = ex.type === "multiple-choice" && ex.direction === `${course.lang}-en` && !!ex.prompt
      && session.solved.size >= Math.floor(session.total / 2) && (session.typedCount || 0) < 3;
    if (ex._typed) session.typedCount = (session.typedCount || 0) + 1;
    return ex._typed;
  }
  function renderTyped(ex) {
    const answer = ex.options[ex.answerIndex];
    const accepted = acceptedTranslations(ex.prompt, answer);
    renderLessonChrome(`
      ${grammarPanel()}
      <div class="card">
        <p class="q-kicker">Type the translation</p>
        ${promptBlock(ex)}
        <textarea class="typed-input" id="typedInput" rows="2" autocomplete="off" autocapitalize="sentences" spellcheck="false" placeholder="Type in English"></textarea>
        <div class="typed-actions">
          <button class="typed-hint" id="typedHint" type="button">Hint</button>
          <button class="btn btn-primary check-btn" id="checkBtn" disabled>Check</button>
        </div>
        <div id="feedbackSlot"></div>
      </div>`);
    wireTranslitToggle(); wireGrammarPanel();
    const inp = document.getElementById("typedInput"), chk = document.getElementById("checkBtn");
    let hints = 0;
    setTimeout(() => inp.focus(), 50);
    inp.addEventListener("input", () => { chk.disabled = !inp.value.trim(); });
    inp.addEventListener("keydown", e => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); if (!chk.disabled) chk.click(); } });
    document.getElementById("typedHint").addEventListener("click", () => {
      hints++;
      const words = answer.split(" ");
      inp.placeholder = words.map((w, i) => i < hints * 2 ? w : w[0] + "…").join(" ");
    });
    chk.addEventListener("click", () => {
      chk.disabled = true; inp.disabled = true; document.getElementById("typedHint").disabled = true;
      const res = checkTyped(inp.value, accepted);
      inp.classList.add(res.ok ? "ok" : "bad");
      afterAnswer(res.ok);
      const spokenText = targetLangText(ex);
      const spoken = spokenText ? resolveSpeech(false, spokenText, ex) : null;
      const note = res.ok && res.typo ? `Almost perfect, watch the spelling: <b>${res.match}</b>` : res.ok && res.match !== answer && !res.exact ? "" : "";
      document.getElementById("feedbackSlot").innerHTML = renderFeedback(res.ok, `Correct answer: ${answer}`, { spoken, delay: visualDelay(res.ok, spoken) + (res.typo ? 1200 : 0), why: res.ok ? note : (featureOn("why") ? `You typed: “${inp.value.trim()}”` : "") });
      if (spoken) wireFeedbackReplay(spoken);
      advanceAfterSpeech(spoken, (res.ok ? ADVANCE_DELAY_CORRECT : ADVANCE_DELAY_WRONG) + (res.typo ? 1200 : 0));
    });
  }

  // --- #7 explanations ---
  function counterpartOf(text) {
    const k = String(text || "").replace(/\s+/g, " ").trim();
    for (const l of flatLessons) for (const pr of lessonPairs(l)) {
      if (pr.en === k) return { native: pr.native, en: pr.en, dir: "en" };
      if (pr.native.replace(/\s+/g, " ").trim() === k) return { native: pr.native, en: pr.en, dir: "native" };
    }
    return null;
  }
  function explainChoice(ex, picked) {
    if (!featureOn("why")) return "";
    const c = counterpartOf(picked);
    if (!c) return `You picked “${picked}”.`;
    return c.dir === "en"
      ? `“${picked}” would be <span dir="${course.dir}" lang="${course.lang}"><b>${c.native}</b></span>, a different sentence.`
      : `<span dir="${course.dir}" lang="${course.lang}"><b>${picked}</b></span> means “${c.en}”.`;
  }
  function explainOrder(words, answer) {
    if (!featureOn("why")) return "";
    const need = answer.slice(), have = words.slice();
    const missing = [], extra = [];
    need.forEach(w => { const i = have.indexOf(w); if (i >= 0) have.splice(i, 1); else missing.push(w); });
    extra.push(...have);
    if (!missing.length && !extra.length) return "You had all the right words: only the order was off.";
    const parts = [];
    if (missing.length) parts.push(`missing <b>${missing.join(", ")}</b>`);
    if (extra.length) parts.push(`not needed: <b>${extra.join(", ")}</b>`);
    return parts.join(" · ").replace(/^./, c => c.toUpperCase()) + ".";
  }

  // --- #2 word-level SRS ---
  function updateWordSrs(ex, correct) {
    const text = targetLangText(ex);
    if (!text) return;
    progress.wordSrs = progress.wordSrs || {};
    const today = new Date().toDateString();
    nativeTokens(text).map(w => w.toLocaleLowerCase()).forEach(w => {
      const s = progress.wordSrs[w] || { ivl: 0, due: 0, day: "" };
      if (correct) {
        if (s.day !== today) { s.ivl = s.ivl ? Math.min(120, Math.round(s.ivl * 2.2)) : 1; s.day = today; }
      } else { s.ivl = 0; s.day = today; }
      s.due = Date.now() + s.ivl * 86400000;
      progress.wordSrs[w] = s;
    });
  }
  function dueWordCount(text) {
    if (!text || !progress.wordSrs) return 0;
    const now = Date.now();
    return nativeTokens(text).filter(w => { const s = progress.wordSrs[w.toLocaleLowerCase()]; return s && s.due <= now; }).length;
  }

  // --- #9 mastery ---
  function lessonMastery(lesson) {
    const gids = lesson.exercises.map((ex, i) => ex.retired ? null : exGid(lesson, ex, i)).filter(Boolean);
    if (!gids.length) return 1;
    return gids.filter(g => (progress.srs[g] && progress.srs[g].days >= 2)).length / gids.length;
  }

  // --- #12 weak spots ---
  const TYPE_LABEL = { "multiple-choice": "Picking the meaning", "word-bank": "Building sentences", "listening": "Listening", "listening-tap": "Listen and build", "fill-blank": "Filling the gap", "matching": "Matching pairs", "comprehension": "Reading", "typed": "Typing translations" };
  function recordStat(ex, correct) {
    progress.stats = progress.stats || { type: {}, topic: {} };
    const ty = ex._typed ? "typed" : ex.type;
    const T = progress.stats.type[ty] = progress.stats.type[ty] || { r: 0, w: 0 };
    correct ? T.r++ : T.w++;
    const l = ex._sourceLesson;
    if (l) {
      const tk = l.topicId && course.grammarTopics && course.grammarTopics[l.topicId] ? "t:" + l.topicId : "s:" + String(l.title || "").replace(/\s*\d+\s*$/, "");
      const P = progress.stats.topic[tk] = progress.stats.topic[tk] || { r: 0, w: 0 };
      correct ? P.r++ : P.w++;
    }
  }
  function weakSpots() {
    const st = progress.stats; if (!st) return [];
    const rows = [];
    Object.entries(st.type || {}).forEach(([k, v]) => { const n = v.r + v.w; if (n >= 6) rows.push({ kind: "type", key: k, label: TYPE_LABEL[k] || k, acc: v.r / n, n }); });
    Object.entries(st.topic || {}).forEach(([k, v]) => {
      const n = v.r + v.w; if (n < 6) return;
      const label = k.startsWith("t:") ? course.grammarTopics[k.slice(2)].title : k.slice(2);
      rows.push({ kind: "topic", key: k, label, acc: v.r / n, n });
    });
    return rows.filter(r => r.acc < 0.92).sort((a, b) => a.acc - b.acc).slice(0, 4);
  }
  function weakSpotsHtml() {
    if (!featureOn("weakspots")) return "";
    const rows = weakSpots();
    return `<section class="profile-section">
      <h3>Weak spots</h3>
      ${rows.length ? `<div class="weak-list">${rows.map((r, i) => `
        <div class="weak-row">
          <div class="weak-text"><b>${r.label}</b><span>${Math.round(r.acc * 100)}% right · ${r.n} answers · ${r.kind === "type" ? "question type" : "topic"}</span>
            <span class="weak-bar"><span style="width:${Math.round(r.acc * 100)}%"></span></span></div>
          <button class="btn weak-train" data-i="${i}">Train</button>
        </div>`).join("")}</div>` : `<p class="profile-sub">Nothing stands out yet. Answer a few more questions and your weakest topics will show up here.</p>`}
    </section>`;
  }
  function trainWeak(r) {
    let pool = revisionPool();
    if (r.kind === "type") pool = pool.filter(it => r.key === "typed" ? it.ex.type === "multiple-choice" && it.ex.direction === `${course.lang}-en` : it.ex.type === r.key);
    else pool = pool.filter(it => { const l = it.lesson; const tk = l.topicId && course.grammarTopics && course.grammarTopics[l.topicId] ? "t:" + l.topicId : "s:" + String(l.title || "").replace(/\s*\d+\s*$/, ""); return tk === r.key; });
    if (!pool.length) return showSoftToast("No finished exercises for that yet.");
    const picked = shuffled(pool).slice(0, 10);
    session = {
      lesson: { id: "__revision__", title: `Training: ${r.label}`, titleNative: "" }, mode: "revision",
      queue: picked.map((it, i) => buildQueueItem(exerciseIndex.get(it.gid).exercise, it.gid, i, it.lesson)),
      total: picked.length, solved: new Set(), mistakes: 0, combo: 0, startedAt: Date.now(),
    };
    renderExercise();
  }

  // --- #6 notice the pattern ---
  function noticeTopicFor(lesson) {
    if (!featureOn("notice") || !lesson.topicId || !course.grammarTopics || !course.grammarTopics[lesson.topicId]) return null;
    const seenTopic = flatLessons.some(l => l.topicId === lesson.topicId && l.id !== lesson.id && progress.completedLessons.includes(l.id));
    if (seenTopic || progress.completedLessons.includes(lesson.id)) return null;
    const tp = course.grammarTopics[lesson.topicId];
    return tp.pattern || tp.explanation ? tp : null;
  }
  function renderNoticeCard() {
    session.noticeShown = true;
    const tp = session.noticeTopic;
    const ex = lessonPairs(session.lesson).slice(0, 3);
    renderLessonChrome(`
      <div class="card notice-card ex-slide-in">
        <p class="q-kicker">Did you notice?</p>
        <h3 class="notice-title">${tp.title}</h3>
        ${ex.length ? `<div class="notice-ex">${ex.map(pr => `<p><span dir="${course.dir}" lang="${course.lang}">${pr.native}</span><small>${pr.en}</small></p>`).join("")}</div>` : ""}
        ${tp.pattern ? `<div class="notes-pattern" dir="${/[A-Za-z]/.test(tp.pattern) ? "ltr" : "auto"}">${/[A-Za-z]/.test(tp.pattern) ? isolateRtl(tp.pattern) : tp.pattern}</div>` : ""}
        ${tp.explanation ? `<p class="notes-expl">${isolateRtl(tp.explanation)}</p>` : ""}
        <button class="btn btn-primary btn-block" id="noticeOk">Got it</button>
      </div>`);
    document.getElementById("noticeOk").addEventListener("click", renderExercise);
  }

  // --- #5 shadowing ---
  let _rec = null;
  async function recordShadow(btn, native) {
    if (_rec) { _rec.stop(); return; }
    if (!navigator.mediaDevices || !window.MediaRecorder) { showSoftToast("Recording isn't supported in this browser."); return; }
    let stream;
    try { stream = await navigator.mediaDevices.getUserMedia({ audio: true }); } catch (e) { showSoftToast("Microphone access was blocked."); return; }
    const chunks = [];
    const mr = new MediaRecorder(stream); _rec = mr;
    btn.classList.add("rec"); btn.querySelector("span").textContent = "Stop";
    const auto = setTimeout(() => { if (mr.state === "recording") mr.stop(); }, 6000);
    mr.ondataavailable = e => chunks.push(e.data);
    mr.onstop = () => {
      clearTimeout(auto); _rec = null; stream.getTracks().forEach(tr => tr.stop());
      btn.classList.remove("rec"); btn.querySelector("span").textContent = "Say it again";
      const url = URL.createObjectURL(new Blob(chunks, { type: mr.mimeType || "audio/webm" }));
      // one reused element (Android Chrome caps live media players per page;
      // a fresh Audio() per take eventually silenced the whole app)
      const a = _recPlayer;
      a.onended = () => { a.removeAttribute("src"); a.load(); URL.revokeObjectURL(url); setTimeout(() => { const sp = resolveSpeech(false, native, null); if (sp) speak(sp.text, sp.voice); }, 350); };
      a.src = url;
      a.play().catch(() => {});
      const cmp = document.getElementById("shadowNote"); if (cmp) cmp.textContent = "You, then the speaker. Compare the rhythm and sounds.";
    };
    mr.start();
  }

  // ---- Placement: first visit to a course, "new or already know some?" ----
  const PLACE_PER_LEVEL = 4;
  function maybeOfferPlacement() {
    if (progress.completedLessons.length || progress.placementSeen || !course.levels || course.levels.length < 2) return false;
    progress.placementSeen = true; saveProgress();
    const sheet = document.createElement("div");
    sheet.className = "jump-sheet"; sheet.id = "placeSheet";
    sheet.innerHTML = `
      <div class="jump-card place-sheet" role="dialog" aria-modal="true">
        ${PATH_STAR.replace('class="path-star"', 'class="jump-star"')}
        <h3>Welcome to ${(COURSES.find(c => c.id === activeCourseId) || {}).en || course.title || "your new course"}</h3>
        <p>Where would you like to start?</p>
        <button class="place-choice" id="placeNew"><b>I'm new to this language</b><span>Start from the very first lesson</span></button>
        <button class="place-choice" id="placeTest"><b>I already know some</b><span>A short test (about ${Math.min(course.levels.length, 6) * PLACE_PER_LEVEL} questions) finds your level</span></button>
      </div>`;
    document.body.appendChild(sheet);
    sheet.querySelector("#placeNew").addEventListener("click", () => sheet.remove());
    sheet.querySelector("#placeTest").addEventListener("click", () => { sheet.remove(); startPlacement(); });
    return true;
  }
  function startPlacement() {
    const levels = course.levels.slice(0, 6);
    const queue = [];
    levels.forEach((lv, li) => {
      const pool = [];
      flatLessons.filter(l => l.levelId === lv.id && !l.readingPassage).forEach(l => l.exercises.forEach((ex, i) => {
        if (exerciseAllowed(ex) && ex.type === "multiple-choice") pool.push({ ex, gid: exGid(l, ex, i), l });
      }));
      shuffled(pool).slice(0, PLACE_PER_LEVEL).forEach(it => queue.push({ ...buildQueueItem(it.ex, it.gid, queue.length, it.l), _synthetic: true, _placeLvl: li }));
    });
    if (!queue.length) return;
    session = {
      lesson: { id: "__placement__", title: "Placement test", titleNative: "" },
      mode: "placement", placeLevels: levels.map(l => l.id), placeMiss: {}, placementStop: null,
      inkMax: 99, queue, total: queue.length, solved: new Set(), mistakes: 0, combo: 0, startedAt: Date.now(),
    };
    setTab("lesson");
    renderExercise();
  }
  function renderPlacementResult() {
    const stopAt = session.placementStop != null ? session.placementStop : session.placeLevels.length;
    const passed = session.placeLevels.slice(0, stopAt);
    if (!session.summarized) {
      session.summarized = true;
      flatLessons.filter(l => passed.includes(l.levelId)).forEach(l => { if (!progress.completedLessons.includes(l.id)) progress.completedLessons.push(l.id); });
      saveProgress(); refreshTopStats();
    }
    const startLv = course.levels.find(l => l.id === (session.placeLevels[stopAt] || session.placeLevels[session.placeLevels.length - 1]));
    session = null;
    screenEl.innerHTML = `
      <div class="summary">
        ${PATH_SEAL.replace('width="84" height="70"', 'width="120" height="100"').replace('<svg', '<svg class="story-done-seal"')}
        <h2>${passed.length ? `You start at ${startLv ? startLv.id.toUpperCase() : "the top"}` : "Start from the beginning"}</h2>
        <p>${passed.length ? `${passed.map(id => id.toUpperCase()).join(", ")} marked as done. You can still open any lesson there.` : "That's fine: the first lessons go quickly."}</p>
        <button class="btn btn-primary" id="placeHome">Continue</button>
      </div>`;
    playSealSound();
    document.getElementById("placeHome").addEventListener("click", () => {
      if (startLv) currentLevelId = startLv.id;
      renderHome();
    });
  }

  // ======== Stories, tap-to-translate, double XP, daily quests, chests ========
  // Sentence pairs a lesson already teaches (native prompt -> English answer
  // of its multiple-choice items). Stories and word hints are built from
  // these, so they never invent text the course doesn't contain.
  function lessonPairs(lesson) {
    const out = [], seen = new Set();
    (lesson.exercises || []).forEach(ex => {
      if (ex.type === "multiple-choice" && ex.direction === `${course.lang}-en` && ex.options && ex.prompt && !seen.has(ex.prompt)) {
        seen.add(ex.prompt); out.push({ native: ex.prompt, en: ex.options[ex.answerIndex] });
      }
    });
    return out;
  }
  const _normWord = w => (w || "").toLocaleLowerCase().replace(/^[^\p{L}\p{M}]+|[^\p{L}\p{M}]+$/gu, "");
  let _wordIndex = null, _wordIndexCourse = null;
  function wordIndex() {
    if (_wordIndex && _wordIndexCourse === activeCourseId) return _wordIndex;
    _wordIndex = new Map(); _wordIndexCourse = activeCourseId;
    flatLessons.forEach(l => lessonPairs(l).forEach(pr => {
      pr.native.split(/\s+/).forEach(w => {
        const k = _normWord(w); if (!k) return;
        const arr = _wordIndex.get(k) || [];
        if (arr.length < 6) arr.push(pr);
        _wordIndex.set(k, arr);
      });
    }));
    _wordIndex.forEach(arr => arr.sort((a, b) => a.native.length - b.native.length));
    return _wordIndex;
  }
  function tapWordsHtml(text) {
    return String(text).split(/(\s+)/).map(tok => /\s+/.test(tok) || !_normWord(tok) ? tok : `<span class="tap-word" tabindex="0">${tok}</span>`).join("");
  }
  function showWordHint(el) {
    document.querySelectorAll(".word-hint").forEach(n => n.remove());
    const key = _normWord(el.textContent);
    // never show the sentence being asked about (that would give the answer away)
    const host = el.closest(".prompt-native, .story-native");
    const current = host ? host.textContent.replace(/\s+/g, " ").trim() : "";
    const hits = (wordIndex().get(key) || []).filter(h => h.native.replace(/\s+/g, " ").trim() !== current);
    const exact = hits.find(h => _normWord(h.native) === key);
    const ex = hits.filter(h => h !== exact).slice(0, 2);
    const tip = document.createElement("div");
    tip.className = "word-hint";
    tip.innerHTML = exact
      ? `<b>${exact.en}</b>`
      : ex.length ? ex.map(h => `<span class="wh-ex" dir="${course.dir}">${h.native}</span><span class="wh-en">${h.en}</span>`).join("")
      : `<span class="wh-en">No other example in this course yet</span>`;
    document.body.appendChild(tip);
    const r = el.getBoundingClientRect();
    const w = Math.min(280, window.innerWidth - 24);
    tip.style.maxWidth = w + "px";
    const left = Math.max(12, Math.min(window.innerWidth - w - 12, r.left + r.width / 2 - w / 2));
    tip.style.left = left + "px";
    tip.style.top = (window.scrollY + r.bottom + 8) + "px";
    el.classList.add("tapped");
    const sp = resolveSpeech(false, el.textContent.trim(), null);
    if (sp && manifestEntry(sp.text)) speak(sp.text, sp.voice);
    setTimeout(() => {
      const off = e => { if (!tip.contains(e.target) && e.target !== el) { tip.remove(); el.classList.remove("tapped"); document.removeEventListener("pointerdown", off, true); } };
      document.addEventListener("pointerdown", off, true);
    }, 0);
  }
  document.addEventListener("click", e => { const w = e.target.closest && e.target.closest(".tap-word"); if (w) showWordHint(w); });

  // Double XP: a global (cross-course) 15-minute boost won from chests.
  const DOUBLE_KEY = "muhkam-double-xp-until";
  function doubleXpLeft() { try { return Math.max(0, parseInt(localStorage.getItem(DOUBLE_KEY) || "0", 10) - Date.now()); } catch (e) { return 0; } }
  function grantDoubleXp(min) { try { localStorage.setItem(DOUBLE_KEY, String(Math.max(Date.now(), Date.now() + doubleXpLeft()) + min * 60000)); } catch (e) {} }
  function xpMult() { return doubleXpLeft() > 0 ? 2 : 1; }
  function doubleXpBadgeHtml() {
    const ms = doubleXpLeft(); if (!ms) return "";
    const m = Math.ceil(ms / 60000);
    return `<div class="double-xp-badge"><b>2× XP</b><span>${m} min left</span></div>`;
  }

  // Daily quests: three per day, picked from a pool by the date.
  const QUEST_POOL = [
    { id: "lessons", text: "Finish 2 lessons", key: "lessons", goal: 2 },
    { id: "xp", text: "Earn 40 XP", key: "xp", goal: 40 },
    { id: "perfect", text: "Finish a lesson with no mistakes", key: "perfect", goal: 1 },
    { id: "combo", text: "Get 8 answers right in a row", key: "combo", goal: 8 },
    { id: "review", text: "Do a review or practice session", key: "reviews", goal: 1 },
    { id: "story", text: "Read a story", key: "stories", goal: 1 },
  ];
  function questDay() {
    const today = new Date().toDateString();
    if (!progress.quests || progress.quests.date !== today) progress.quests = { date: today, lessons: 0, xp: 0, perfect: 0, combo: 0, reviews: 0, stories: 0, claimed: [] };
    return progress.quests;
  }
  function todaysQuests() {
    const d = new Date(); let h = d.getFullYear() * 400 + d.getMonth() * 31 + d.getDate();
    const pool = QUEST_POOL.slice(); const out = [];
    while (out.length < 3) { h = (h * 9301 + 49297) % 233280; out.push(pool.splice(h % pool.length, 1)[0]); }
    return out;
  }
  function bumpQuests(delta) {
    const q = questDay();
    Object.keys(delta).forEach(k => { if (k === "combo") q.combo = Math.max(q.combo, delta.combo || 0); else q[k] = (q[k] || 0) + (delta[k] || 0); });
    const done = [];
    todaysQuests().forEach(qs => {
      if ((q[qs.key] || 0) >= qs.goal && !q.claimed.includes(qs.id)) { q.claimed.push(qs.id); progress.xp += 5; addDayXp(5); done.push(qs); }
    });
    done.forEach((qs, i) => setTimeout(() => showSoftToast(`Quest complete: ${qs.text} · +5 XP`), 400 + i * 2800));
  }
  function questsHtml() {
    const q = questDay();
    return `
      <div class="quests">
        <div class="quests-head"><b>Daily quests</b><span>${todaysQuests().filter(s => q.claimed.includes(s.id)).length}/3</span></div>
        ${todaysQuests().map(s => {
          const v = Math.min(s.goal, q[s.key] || 0);
          const got = q.claimed.includes(s.id);
          return `<div class="quest ${got ? "done" : ""}">
            <span class="quest-icon">${got ? PATH_ICON_CHECK : PATH_STAR}</span>
            <div class="quest-body"><span>${s.text}</span><span class="quest-bar"><span style="width:${Math.round(v / s.goal * 100)}%"></span></span></div>
            <span class="quest-count">${v}/${s.goal}</span>
          </div>`;
        }).join("")}
      </div>`;
  }

  // Chests: a sealed chapter's seal can be opened once for a reward.
  function openChest(key) {
    progress.chestsOpened = progress.chestsOpened || [];
    if (progress.chestsOpened.includes(key)) return;
    progress.chestsOpened.push(key);
    progress.xp += 20; addDayXp(20); grantDoubleXp(15);
    saveProgress(); refreshTopStats();
    const ov = document.createElement("div");
    ov.className = "milestone-overlay";
    ov.innerHTML = `
      <div class="milestone-card chest-card" role="dialog" aria-modal="true">
        <div class="chest-anim">${PATH_SEAL.replace('width="84" height="70"', 'width="140" height="116"')}</div>
        <h3>The seal opens!</h3>
        <p><b>+20 XP</b> and <b>double XP for 15 minutes</b>. Make them count.</p>
        <button class="btn btn-primary btn-block" id="chestOk">Collect</button>
      </div>`;
    document.body.appendChild(ov);
    playSealSound(); fireConfetti(); haptic([20, 40, 20]);
    const close = () => { ov.remove(); renderHome(); };
    ov.querySelector("#chestOk").addEventListener("click", close);
  }

  // Stories: a short two-voice dialogue made of the chapter's own sentences,
  // read line by line with audio, then three comprehension questions.
  function chapterStoryKey(ch) { return "story:" + ch.lessons[0].id; }
  function buildStory(ch) {
    const lines = [];
    ch.lessons.forEach(l => lessonPairs(l).slice(0, 2).forEach(pr => lines.push(pr)));
    const pick = lines.slice(0, 8);
    const pool = lines.length >= 4 ? lines : flatLessons.flatMap(l => lessonPairs(l)).slice(0, 40);
    const qs = shuffled(pick).slice(0, 3).map((line, qi) => {
      const wrong = shuffled(pool.filter(o => o.en !== line.en)).slice(0, 3).map(o => o.en);
      const options = shuffled([line.en, ...wrong]);
      return { line, options, answer: options.indexOf(line.en), listen: qi === 1 && !!manifestEntry(line.native) };
    });
    return { lines: pick, qs };
  }
  let story = null;
  function startStory(ch) {
    const s = buildStory(ch);
    if (s.lines.length < 3) return;
    session = null;
    story = { ...s, key: chapterStoryKey(ch), title: ch.stem, idx: 0, q: -1, mistakes: 0 };
    setTab("lesson");
    renderStory();
  }
  function renderStory() {
    const st = story;
    const roleTurn = featureOn("roleplay") && st.q < 0 && st.idx % 2 === 1 && !(st.played || {})[st.idx];
    if (roleTurn && !st.roleOpts) {
      const others = shuffled(st.lines.filter((l, i) => i !== st.idx)).slice(0, 2).map(l => l.native);
      st.roleOpts = shuffled([st.lines[st.idx].native, ...others]);
    }
    const shown = st.lines.slice(0, roleTurn ? st.idx : st.idx + 1);
    const total = st.lines.length + st.qs.length;
    const pos = st.q < 0 ? st.idx + 1 : st.lines.length + st.q;
    const pct = Math.round(pos / total * 100);
    const inQuestions = st.q >= 0;
    const q = inQuestions ? st.qs[st.q] : null;
    screenEl.innerHTML = `
      <div class="lesson-bar">
        <button class="exit-btn" id="storyExit" aria-label="Leave story"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>
        <div class="progress-track"><div class="progress-fill" style="width:${pct}%"></div></div>
      </div>
      <div class="story">
        <div class="story-head"><span class="story-eyebrow">Story</span><h2>${st.title}</h2></div>
        <div class="story-lines">
          ${shown.map((ln, i) => `
            <div class="story-line ${i % 2 ? "b" : "a"} ${i === st.idx && !inQuestions ? "new" : ""}">
              <span class="story-avatar" aria-hidden="true">${PATH_STAR}</span>
              <div class="story-bubble">
                <button class="story-say" data-i="${i}" aria-label="Play line">${ICON_SPEAKER}</button>
                <p class="story-native" dir="${course.dir}" lang="${course.lang}">${tapWordsHtml(ln.native)}</p>
                <details class="story-tr"><summary>Translation</summary><p>${ln.en}</p></details>
              </div>
            </div>`).join("")}
        </div>
        ${inQuestions ? `
          <div class="card story-q ex-slide-in">
            <p class="q-kicker">${q.listen ? "Listen: what did they say?" : "What does this line mean?"}</p>
            ${q.listen ? `<button class="intro-say story-listen" id="storyListen" aria-label="Play again">${ICON_SPEAKER}</button>` : `<p class="prompt-native" dir="${course.dir}" lang="${course.lang}">${q.line.native}</p>`}
            <div class="options">${q.options.map((o, i) => `<button class="option" data-i="${i}"><span class="option-letter">${OPTION_LETTERS[i]}</span><span class="option-text">${o}</span></button>`).join("")}</div>
            <div id="feedbackSlot"></div>
          </div>` : roleTurn ? `
          <div class="card story-q role-q ex-slide-in">
            <p class="q-kicker">Your turn: what do you say?</p>
            <p class="role-hint">${st.lines[st.idx].en}</p>
            <div class="options">${st.roleOpts.map((o, i) => `<button class="option role-opt" data-i="${i}"><span class="option-letter">${OPTION_LETTERS[i]}</span><span class="option-text" dir="${course.dir}" lang="${course.lang}">${o}</span></button>`).join("")}</div>
          </div>` : `<button class="btn btn-primary btn-block story-next" id="storyNext">${st.idx < st.lines.length - 1 ? "Continue" : "Questions"}</button>`}
      </div>`;
    const say = i => { const sp = resolveSpeech(false, st.lines[i].native, null); if (sp) speak(sp.text, sp.voice); };
    screenEl.querySelectorAll(".story-say").forEach(b => b.addEventListener("click", () => say(+b.dataset.i)));
    document.getElementById("storyExit").addEventListener("click", () => { story = null; renderHome(); });
    if (roleTurn) {
      screenEl.querySelectorAll(".role-opt").forEach(b => b.addEventListener("click", () => {
        const ok = st.roleOpts[+b.dataset.i] === st.lines[st.idx].native;
        if (!ok) { b.classList.add("incorrect"); b.disabled = true; playIncorrectSound(); return; }
        b.classList.add("correct"); playCorrectSound();
        st.played = st.played || {}; st.played[st.idx] = true; st.roleOpts = null;
        setTimeout(() => { if (story === st) renderStory(); }, 500);
      }));
    } else if (!inQuestions) {
      say(st.idx);
      const last = screenEl.querySelector(".story-line.new"); if (last) last.scrollIntoView({ block: "nearest", behavior: "smooth" });
      document.getElementById("storyNext").addEventListener("click", () => {
        if (st.idx < st.lines.length - 1) st.idx++; else st.q = 0;
        renderStory();
      });
    } else {
      if (q.listen) {
        const play = () => { const sp = resolveSpeech(false, q.line.native, null); if (sp) speak(sp.text, sp.voice); };
        play(); document.getElementById("storyListen").addEventListener("click", play);
      }
      screenEl.querySelectorAll(".option").forEach(b => b.addEventListener("click", () => {
        const ok = +b.dataset.i === q.answer;
        screenEl.querySelectorAll(".option").forEach(o => { o.disabled = true; if (+o.dataset.i === q.answer) o.classList.add("correct"); });
        if (!ok) { b.classList.add("incorrect"); st.mistakes++; }
        ok ? playCorrectSound() : playIncorrectSound();
        document.getElementById("feedbackSlot").innerHTML = renderFeedback(ok, `Correct answer: ${q.options[q.answer]}`, { delay: ok ? 1200 : 2200 });
        setTimeout(() => { if (!story) return; if (st.q < st.qs.length - 1) { st.q++; renderStory(); } else finishStory(); }, ok ? 1300 : 2300);
      }));
    }
  }
  function finishStory() {
    const st = story; story = null;
    progress.storiesDone = progress.storiesDone || [];
    const first = !progress.storiesDone.includes(st.key);
    if (first) progress.storiesDone.push(st.key);
    const xp = (first ? 15 : 5) * xpMult();
    progress.xp += xp; addDayXp(xp);
    updateStreakOnCompletion();
    bumpQuests({ stories: 1, xp });
    saveProgress(); refreshTopStats();
    screenEl.innerHTML = `
      <div class="summary">
        ${PATH_SEAL.replace('width="84" height="70"', 'width="120" height="100"').replace('<svg', '<svg class="story-done-seal"')}
        <h2>Story complete</h2>
        <p>${st.title}</p>
        <div class="summary-cards">
          <div class="summary-card gold"><span class="lbl">XP</span><span class="num">+${xp}</span></div>
          <div class="summary-card teal"><span class="lbl">Questions</span><span class="num">${st.qs.length - Math.min(st.mistakes, st.qs.length)}/${st.qs.length}</span></div>
          <div class="summary-card ink"><span class="lbl">Lines</span><span class="num">${st.lines.length}</span></div>
        </div>
        <button class="btn btn-primary" id="storyHome">Continue</button>
      </div>`;
    playSealSound();
    document.getElementById("storyHome").addEventListener("click", renderHome);
  }


  // ---- Reminders: installed app + Chrome/Android periodic background sync ----
  // The service worker can't read localStorage, so the page mirrors the one
  // fact it needs (was a lesson done today?) into Cache Storage.
  const REMIND_KEY = "muhkam-reminders";
  function remindersOn() { try { return localStorage.getItem(REMIND_KEY) === "1"; } catch (e) { return false; } }
  function saveReminderState() {
    if (!remindersOn() || !("caches" in window)) return;
    const body = JSON.stringify({ lastActive: progress.lastActiveDate || "", streak: progress.streak || 0, course: (COURSES.find(c => c.id === activeCourseId) || {}).en || "" });
    caches.open("muhkam-state").then(c => c.put("/__muhkam_state", new Response(body, { headers: { "Content-Type": "application/json" } }))).catch(() => {});
  }
  async function toggleReminders() {
    if (remindersOn()) { try { localStorage.removeItem(REMIND_KEY); } catch (e) {} showSoftToast("Reminders off"); return renderProfile(); }
    if (!("Notification" in window) || !("serviceWorker" in navigator)) { showSoftToast("This browser can't show reminders."); return; }
    const perm = await Notification.requestPermission();
    if (perm !== "granted") { showSoftToast("Notifications are blocked for Polyglot."); return; }
    try { localStorage.setItem(REMIND_KEY, "1"); } catch (e) {}
    saveReminderState();
    let periodic = false;
    try {
      const reg = await navigator.serviceWorker.ready;
      if (reg.periodicSync) { await reg.periodicSync.register("muhkam-reminder", { minInterval: 12 * 60 * 60 * 1000 }); periodic = true; }
      reg.showNotification("Polyglot reminders are on", { body: "We'll nudge you when you haven't reached today's goal yet.", icon: "icons/icon-192.png", tag: "muhkam-hello" });
    } catch (e) {}
    showSoftToast(periodic ? "Reminders on" : "Reminders on (works best in the installed app on Android)");
    renderProfile();
  }

  // ---- Shareable streak card (PNG) ----
  async function shareStreakCard() {
    const W = 1080, H = 1350, cv = document.createElement("canvas");
    cv.width = W; cv.height = H;
    const g = cv.getContext("2d");
    const F = '-apple-system, "Segoe UI", Roboto, "Noto Sans", sans-serif';
    const bg = g.createLinearGradient(0, 0, 0, H);
    bg.addColorStop(0, "#4b78ff"); bg.addColorStop(1, "#1a3bd8");
    g.fillStyle = bg; g.fillRect(0, 0, W, H);
    g.textAlign = "center"; g.textBaseline = "alphabetic"; g.fillStyle = "#fff";
    g.font = `700 340px ${F}`; g.fillText(String(progress.streak || 0), W / 2, 560);
    g.font = `600 76px ${F}`; g.fillText("day streak", W / 2, 680);
    const meta = COURSES.find(c => c.id === activeCourseId) || {};
    const done = flatLessons.filter(l => progress.completedLessons.includes(l.id)).length;
    g.fillStyle = "rgba(255,255,255,.86)"; g.font = `400 48px ${F}`;
    g.fillText(`Learning ${meta.en || course.title}`, W / 2, 800);
    g.fillText(`${progress.xp} XP, ${done} lessons`, W / 2, 870);
    // the logo, drawn from the same path as index.html
    g.save(); g.translate(W / 2 - 54 * 1.5, 1030); g.scale(1.5, 1.5); g.fillStyle = "#fff";
    g.fill(new Path2D("M22 38A32 32 0 1 1 54 70A32 32 0 0 0 25.41 87.63A1.8 1.8 0 0 1 22 86.82ZM41.5 38a12.5 12.5 0 1 0 25 0a12.5 12.5 0 1 0-25 0Z"), "evenodd"); g.restore();
    g.fillStyle = "#fff"; g.font = `600 52px ${F}`; g.fillText("Polyglot", W / 2, 1240);
    g.fillStyle = "rgba(255,255,255,.8)"; g.font = `400 32px ${F}`; g.fillText("omarumarov1-png.github.io/muhkam", W / 2, 1295);
    const blob = await new Promise(r => cv.toBlob(r, "image/png"));
    if (!blob) return;
    const file = new File([blob], `muhkam-streak-${progress.streak || 0}.png`, { type: "image/png" });
    try {
      if (navigator.canShare && navigator.canShare({ files: [file] })) { await navigator.share({ files: [file], title: "My Polyglot streak" }); return; }
    } catch (e) { if (e && e.name === "AbortError") return; }
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = file.name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  }

  // ---- Practice hub (Review tab) ----
  function startListeningDrill() {
    const pool = revisionPool().filter(it => /^listening/.test(it.ex.type));
    if (!pool.length) return showSoftToast("Finish a few lessons first: listening drills use what you've learned.");
    const picked = shuffled(pool).slice(0, 10);
    session = {
      lesson: { id: "__revision__", title: "Listening drill", titleNative: "" },
      mode: "revision",
      queue: picked.map((it, i) => buildQueueItem(exerciseIndex.get(it.gid).exercise, it.gid, i, it.lesson)),
      total: picked.length, solved: new Set(), mistakes: 0, combo: 0, startedAt: Date.now(),
    };
    renderExercise();
  }
  function renderPracticeHub() {
    session = null;
    setTab("review");
    const now = Date.now();
    const pool = revisionPool();
    const due = pool.filter(it => { const s = progress.srs[it.gid]; return !s || s.due <= now; }).length;
    const listen = pool.filter(it => /^listening/.test(it.ex.type)).length;
    const miss = progress.missedBank.length;
    const words = (progress.wordHoard || []).length;
    const card = (id, cls, title, sub, n, on) => `
      <button class="hub-card ${cls}" id="${id}" ${on ? "" : "disabled"}>
        <span class="hub-icon">${PATH_STAR}</span>
        <span class="hub-text"><b>${title}</b><span>${sub}</span></span>
        ${n != null ? `<span class="hub-n">${n}</span>` : ""}
      </button>`;
    screenEl.innerHTML = `
      <div class="hub">
        <h2>Practice</h2>
        <p class="profile-sub">Keep what you've learned fresh.</p>
        ${card("hubMistakes", "red", "Fix your mistakes", miss ? "Questions you missed, until you get them right" : "No mistakes waiting. Nice!", miss || null, miss > 0)}
        ${card("hubSmart", "blue", "Smart review", due ? `${due} cards due for review` : "Mixed review of finished lessons", pool.length ? Math.min(due, REVISION_SIZE) || null : null, pool.length > 0)}
        ${card("hubListen", "teal", "Listening drill", "10 listening questions from finished lessons", null, listen > 0)}
        ${(() => { const f = flatLessons.filter(l => progress.completedLessons.includes(l.id) && lessonNeedsRefresh(l)); return card("hubFaded", "purple", "Refresh faded lessons", f.length ? `Lessons you haven't revisited in a while: ${f.slice(0, 2).map(l => l.title).join(", ")}${f.length > 2 ? "…" : ""}` : "Nothing has faded yet", f.length || null, f.length > 0); })()}
        ${card("hubWords", "gold", "Your words", "Every word you've collected, with audio", words || null, words > 0)}
        ${!pool.length ? `<p class="hub-empty">Finish your first lesson and practice opens up here.</p>` : ""}
      </div>`;
    applyScreenFadeIn();
    const on = (id, fn) => { const el = document.getElementById(id); if (el) el.addEventListener("click", fn); };
    on("hubMistakes", () => { cancelAdvance(); startReview(); });
    on("hubSmart", () => { cancelAdvance(); startRevision(); });
    on("hubListen", () => { cancelAdvance(); startListeningDrill(); });
    on("hubFaded", () => { const f = flatLessons.filter(l => progress.completedLessons.includes(l.id) && lessonNeedsRefresh(l)); if (f.length) { cancelAdvance(); startLesson(f[0]); } });
    on("hubWords", () => document.getElementById("wordsStat").click());
  }

  // ---- Profile ("Me" tab) ----
  function chapterSealsEarned() {
    const stemOf = s => (s || "").replace(/\s*\d+\s*$/, "").trim();
    let seals = 0;
    if (course.units) return Object.keys(course.units).filter(u => { const ls = flatLessons.filter(l => l.unit === u); return ls.length && ls.every(l => progress.completedLessons.includes(l.id)); }).length;
    course.levels.forEach(lv => {
      const ls = flatLessons.filter(l => l.levelId === lv.id && !l.readingPassage && /\d+\s*$/.test(l.title || ""));
      let i = 0;
      while (i < ls.length) {
        let j = i; const st = stemOf(ls[i].title);
        while (j + 1 < ls.length && stemOf(ls[j + 1].title) === st) j++;
        if (j > i && ls.slice(i, j + 1).every(l => progress.completedLessons.includes(l.id))) seals++;
        i = j + 1;
      }
    });
    return seals;
  }
  function achievements() {
    const allXp = COURSES.reduce((s, c) => s + ((c.id === activeCourseId ? progress.xp : (readCourseStats(c.id) || {}).xp) || 0), 0);
    const done = progress.completedLessons.length;
    const seals = chapterSealsEarned();
    const words = (progress.wordHoard || []).length;
    const perfect = (progress.perfectLessons || []).length;
    const levels = (progress.celebratedLevels || []).length;
    const days = (progress.activeDays || []).length;
    return [
      { id: "first", name: "First Step", desc: "Finish your first lesson", got: done >= 1, glyph: "1" },
      { id: "ten", name: "Ten Stars", desc: "Finish 10 lessons", got: done >= 10, glyph: "10" },
      { id: "hundred", name: "Centurion", desc: "Finish 100 lessons", got: done >= 100, glyph: "100" },
      { id: "seal", name: "Sealed", desc: "Earn a chapter seal", got: seals >= 1, glyph: "✦" },
      { id: "perfect", name: "Flawless", desc: "A lesson with no mistakes", got: perfect >= 1, glyph: "✓" },
      { id: "perfect10", name: "Calligrapher", desc: "10 flawless lessons", got: perfect >= 10, glyph: "✒" },
      { id: "words100", name: "Word Hoard", desc: "Collect 100 words", got: words >= 100, glyph: "Aa" },
      { id: "week", name: "Lamp Keeper", desc: "A 7-day streak", got: progress.streak >= 7, glyph: "7" },
      { id: "month", name: "Eternal Flame", desc: "A 30-day streak", got: progress.streak >= 30, glyph: "30" },
      { id: "xp1000", name: "Scholar", desc: "1,000 XP across courses", got: allXp >= 1000, glyph: "1k" },
      { id: "level", name: "Level Master", desc: "Complete a whole level", got: levels >= 1, glyph: "★" },
      { id: "days30", name: "Regular", desc: "Study on 30 different days", got: days >= 30, glyph: "☾" },
    ];
  }
  function renderProfile() {
    session = null;
    setTab("me");
    const meta = COURSES.find(c => c.id === activeCourseId) || {};
    const done = flatLessons.filter(l => progress.completedLessons.includes(l.id)).length;
    const total = flatLessons.length || 1;
    const goal = dailyGoal();
    const xpToday = todayXp();
    const levels = course.levels.filter(lv => flatLessons.some(l => l.levelId === lv.id)).map(lv => {
      const ls = flatLessons.filter(l => l.levelId === lv.id);
      const d = ls.filter(l => progress.completedLessons.includes(l.id)).length;
      return { lv, d, n: ls.length };
    });
    const others = COURSES.filter(c => c.id !== activeCourseId).map(c => ({ c, s: readCourseStats(c.id) })).filter(x => x.s).sort((a, b) => b.s.xp - a.s.xp).slice(0, 6);
    screenEl.innerHTML = `
      <div class="profile">
        <div class="profile-hero">
          ${PATH_SEAL.replace('width="84" height="70"', 'width="96" height="80"')}
          <h2>${meta.en || course.title}</h2>
          <span class="profile-native" dir="auto">${meta.native || ""}</span>
          <div class="profile-bar"><span style="width:${Math.max(2, Math.round(done / total * 100))}%"></span></div>
          <span class="profile-bar-label">${done} of ${total} lessons · ${Math.round(done / total * 100)}%</span>
        </div>
        <div class="profile-grid">
          <div class="profile-stat"><span class="ps-icon lamp">${ICON_FLAME}</span><b data-count="${progress.streak}">0</b><span>day streak</span></div>
          <div class="profile-stat"><span class="ps-icon star">${PATH_STAR}</span><b data-count="${progress.xp}">0</b><span>total XP</span></div>
          <div class="profile-stat"><span class="ps-icon seal">${PATH_SEAL}</span><b data-count="${chapterSealsEarned()}">0</b><span>chapter seals</span></div>
          <div class="profile-stat"><span class="ps-icon word"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h11a3 3 0 013 3v15l-3-2-3 2-3-2-3 2-3-2V6a3 3 0 013-3zM8 8h8M8 12h6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span><b data-count="${(progress.wordHoard || []).length}">0</b><span>words collected</span></div>
        </div>
        <div class="profile-actions">
          <button class="btn btn-primary" id="shareStreak">Share my streak</button>
          <button class="btn remind-btn ${remindersOn() ? "on" : ""}" id="toggleRemind">${remindersOn() ? "Reminders: on" : "Daily reminder"}</button>
          <button class="btn remind-btn find-level" id="findLevel">Find my level</button>
        </div>
        <section class="profile-section">
          <h3>This week</h3>
          ${weekStripHtml()}
          ${weekXpChartHtml()}
        </section>
        ${weakSpotsHtml()}
        <section class="profile-section">
          <h3>Achievements <span class="ach-count">${achievements().filter(a => a.got).length}/${achievements().length}</span></h3>
          <div class="ach-grid">
            ${achievements().map(a => `
              <div class="ach ${a.got ? "got" : ""}" title="${a.desc}">
                <span class="ach-medal"><svg viewBox="0 0 60 60" aria-hidden="true"><g class="ach-petals">${[0,45,90,135,180,225,270,315].map(r => `<ellipse cx="30" cy="10" rx="4.5" ry="9" transform="rotate(${r} 30 30)"/>`).join("")}</g><circle class="ach-disc" cx="30" cy="30" r="18"/></svg><b>${a.glyph}</b></span>
                <span class="ach-name">${a.name}</span>
                <span class="ach-desc">${a.desc}</span>
              </div>`).join("")}
          </div>
        </section>
        <section class="profile-section">
          <h3>Daily goal</h3>
          <p class="profile-sub">${xpToday >= goal ? "You reached today's goal." : `${goal - xpToday} XP to today's goal.`}</p>
          <div class="goal-choices">
            ${GOAL_CHOICES.map(g => `<button class="goal-choice ${g.xp === goal ? "active" : ""}" data-goal="${g.xp}"><b>${g.name}</b><span>${g.xp} XP a day</span></button>`).join("")}
          </div>
        </section>
        <section class="profile-section">
          <h3>Levels</h3>
          <div class="profile-levels">
            ${levels.map(({ lv, d, n }) => `
              <button class="profile-level ${d === n ? "complete" : ""}" data-level="${lv.id}">
                <span class="pl-badge">${lv.cefr || lv.label}</span>
                <span class="pl-name">${lv.label}</span>
                <span class="pl-bar"><span style="width:${Math.round(d / n * 100)}%"></span></span>
                <span class="pl-count">${d}/${n}</span>
              </button>`).join("")}
          </div>
        </section>
        ${learnSettingsHtml()}
        ${others.length ? `<section class="profile-section">
          <h3>Your other courses</h3>
          <div class="profile-others">
            ${others.map(({ c, s }) => `<button class="profile-other" data-course="${c.id}"><span dir="auto">${c.native}</span><span>${s.xp} XP · ${s.lessonsDone} lessons</span></button>`).join("")}
          </div>
        </section>` : ""}
      </div>`;
    applyScreenFadeIn();
    animateCountUps(screenEl);
    screenEl.querySelectorAll(".goal-choice").forEach(b => b.addEventListener("click", () => {
      try { localStorage.setItem(GOAL_KEY, b.dataset.goal); } catch (e) {}
      renderProfile();
    }));
    screenEl.querySelectorAll(".profile-level").forEach(b => b.addEventListener("click", () => { currentLevelId = b.dataset.level; renderLevelRoadmap(); }));
    screenEl.querySelectorAll(".profile-other").forEach(b => b.addEventListener("click", () => switchCourse(b.dataset.course)));
    document.getElementById("shareStreak").addEventListener("click", shareStreakCard);
    document.getElementById("toggleRemind").addEventListener("click", toggleReminders);
    screenEl.querySelectorAll(".learn-toggle").forEach(cb => cb.addEventListener("change", () => { setFeature(cb.dataset.k, cb.checked); showSoftToast(`${LEARN_FEATURES.find(f => f.k === cb.dataset.k).name}: ${cb.checked ? "on" : "off"}`); }));
    const ws = weakSpots();
    screenEl.querySelectorAll(".weak-train").forEach(b => b.addEventListener("click", () => { cancelAdvance(); trainWeak(ws[+b.dataset.i]); }));
    document.getElementById("findLevel").addEventListener("click", () => { cancelAdvance(); startPlacement(); });
  }

  // Guidebook: a full page per chapter written for someone who has never
  // studied a language: what you'll be able to do, the phrases with audio
  // and word-by-word hints, the grammar in plain words with every technical
  // term explained, a short conversation, and a self-check.
  const GLOSSARY = [
    [/\bpronouns?\b/i, "pronoun", "a short word that stands for a person or thing: I, you, he, she, we, they."],
    [/\bnouns?\b/i, "noun", "a word for a thing, person or place: book, mother, city."],
    [/\bverbs?\b/i, "verb", "an action or state word: go, eat, be, have."],
    [/\badjectives?\b/i, "adjective", "a describing word: big, red, new."],
    [/\badverbs?\b/i, "adverb", "a word that says how, when or where: quickly, today, here."],
    [/\bsuffix(es)?\b/i, "suffix", "a small piece added to the END of a word to change its meaning: book → books."],
    [/\bprefix(es)?\b/i, "prefix", "a small piece added to the START of a word: do → undo."],
    [/\bendings?\b/i, "ending", "the last letters of a word, which often change to show who, when or how many."],
    [/\bplural\b/i, "plural", "more than one: book → books."],
    [/\bsingular\b/i, "singular", "just one: one book."],
    [/\btense\b/i, "tense", "the form of a verb that shows WHEN: past (I went), present (I go), future (I will go)."],
    [/\bpast\b/i, "past", "something that already happened: yesterday I ate."],
    [/\bfuture\b/i, "future", "something that will happen: tomorrow I will eat."],
    [/\binfinitive\b/i, "infinitive", "the dictionary form of a verb, like 'to eat'."],
    [/\bconjugat/i, "conjugation", "changing a verb's form to match the person: I am, you are, she is."],
    [/\bcases?\b/i, "case", "a form of a noun that shows its role in the sentence (who does it, to whom, where…), usually made with an ending."],
    [/\bdative\b/i, "dative", "the 'to / for' form: give it TO my mother."],
    [/\baccusative\b/i, "accusative", "the form for the thing that receives the action: I read THE BOOK."],
    [/\bgenitive\b/i, "genitive", "the 'of / 's' form: my friend's house, the door OF the house."],
    [/\blocative\b/i, "locative", "the 'in / at / on' form: IN the city."],
    [/\bablative\b/i, "ablative", "the 'from' form: FROM the city."],
    [/\bnominative\b/i, "nominative", "the basic form, used for the one who does the action."],
    [/\bpossessive\b/i, "possessive", "showing who something belongs to: my, your, his."],
    [/\barticles?\b/i, "article", "a little word before a noun: 'a', 'an', 'the'. Many languages don't have them."],
    [/\bgender\b/i, "gender", "a grammar group (masculine / feminine / neuter) that words belong to; it changes other words' endings."],
    [/\bmasculine\b/i, "masculine", "one of the grammar genders; it's a label for word-endings, not always about men."],
    [/\bfeminine\b/i, "feminine", "one of the grammar genders; it's a label for word-endings, not always about women."],
    [/\bvowel harmony\b/i, "vowel harmony", "endings change their vowel to sound like the word they're added to (soft words take soft endings)."],
    [/\bvowels?\b/i, "vowel", "an open sound like a, e, i, o, u."],
    [/\bconsonants?\b/i, "consonant", "a sound made by closing part of your mouth: b, t, k, s."],
    [/\bsubject\b/i, "subject", "who or what does the action: SHE reads."],
    [/\bpredicate\b/i, "predicate", "what is said about the subject: in 'I am a student', 'a student' is the predicate."],
    [/\bmood\b/i, "mood", "a verb form that shows the speaker's attitude: a fact, a wish, a command or an 'if'."],
    [/\bsubjunctive\b/i, "subjunctive", "a verb form for wishes, possibilities and 'should': I want that he GO."],
    [/\bezafe\b/i, "ezafe", "a small linking sound (-и in Tajik, -e in Persian) joining a noun to the word that describes it."],
    [/\bconditional\b/i, "conditional", "an 'if …' sentence and the verb forms used in it."],
    [/\bcomparative\b/i, "comparative", "the 'more' form: bigger, more beautiful."],
    [/\bsuperlative\b/i, "superlative", "the 'most' form: biggest, most beautiful."],
    [/\bobject\b/i, "object", "who or what receives the action: she reads A BOOK."],
    [/\bword order\b/i, "word order", "the order words come in. English says 'I read books'; many languages say 'I books read'."],
    [/\bnegat/i, "negative", "a 'not' sentence: I do NOT know."],
    [/\bimperative\b/i, "imperative", "a command or request: Come! Sit down!"],
    [/\bcopula\b/i, "copula", "the linking word 'to be' (am, is, are)."],
    [/\bparticles?\b/i, "particle", "a tiny word that adds a shade of meaning (a question, emphasis, politeness) but doesn't change form."],
    [/\bpostpositions?\b/i, "postposition", "like an English preposition (in, on, with) but it comes AFTER the word."],
    [/\bprepositions?\b/i, "preposition", "a small word showing place or relation: in, on, with, to."],
    [/\bauxiliar/i, "auxiliary verb", "a helper verb used with another verb: I HAVE eaten, she WILL come."],
    [/\bparticiple\b/i, "participle", "a verb form used like an adjective or to build tenses: written, writing."],
    [/\bstem\b/i, "stem", "the core of a word that endings are added to."],
    [/\broot\b/i, "root", "the basic core of a word that carries its main meaning; related words share it."],
    [/\bformal\b/i, "formal", "the polite way of speaking to strangers, elders or in official places."],
    [/\binformal\b/i, "informal", "the relaxed way of speaking to friends and family."],
  ];
  // Keep right-to-left words (Urdu, Arabic, Hebrew…) in their own direction
  // inside an English sentence, so mixed lines read in the right order.
  function isolateRtl(s) {
    return String(s || "").replace(/[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF](?:[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF\u200c\s،؟۔]*[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF؟۔])?/g, m => `<bdi dir="rtl">${m}</bdi>`);
  }
  function glossaryFor(text) {
    const seen = new Set(), out = [];
    GLOSSARY.forEach(([re, term, def]) => { if (re.test(text) && !seen.has(term)) { seen.add(term); out.push({ term, def }); } });
    return out.slice(0, 10);
  }
  // The unit's own grammar topic; failing that, the most recent topic taught
  // earlier in the same level (most courses attach a topic to one lesson and
  // keep using it in the lessons after).
  function guideTopicsOf(ch) {
    const has = id => id && course.grammarTopics && course.grammarTopics[id];
    const ids = [...new Set(ch.lessons.map(l => l.topicId).filter(has))].slice(0, 3);
    if (ids.length) return ids.map(id => ({ ...course.grammarTopics[id], own: true }));
    const one = guideTopicOf(ch);
    return one ? [one] : [];
  }
  function guideTopicOf(ch) {
    const has = id => id && course.grammarTopics && course.grammarTopics[id];
    const tid = ch.lessons.map(l => l.topicId).find(has);
    if (tid) return { ...course.grammarTopics[tid], own: true };
    const first = flatLessons.indexOf(ch.lessons[0]);
    for (let i = first - 1; i >= 0; i--) {
      const l = flatLessons[i];
      if (l.levelId !== ch.lessons[0].levelId) break;
      // alphabet / script topics describe letters, not grammar to keep using
      if (has(l.topicId) && !/script|letter|alphabet|alef/i.test(l.topicId + " " + course.grammarTopics[l.topicId].title)) return { ...course.grammarTopics[l.topicId], own: false };
    }
    return null;
  }
  let _guideReturn = null;
  function showGuidebook(ch) {
    if (!ch) return;
    session = null; story = null;
    const topics = guideTopicsOf(ch);
    const topic = topics[0] || null;
    const phrases = [];
    const seen = new Set();
    ch.lessons.forEach(l => lessonPairs(l).forEach(pr => { if (!seen.has(pr.native) && phrases.length < 12) { seen.add(pr.native); phrases.push(pr); } }));
    const done = ch.lessons.filter(l => progress.completedLessons.includes(l.id)).length;
    const plain = topics.map(tp => [tp.pattern, tp.explanation, tp.fact].filter(Boolean).join(" ")).join(" ");
    const gloss = glossaryFor(plain);
    const dialogue = (() => { const d = topics.flatMap(tp => (tp.dialogue || []).slice(0, topics.length > 1 ? 2 : 6)); return d.length ? d : null; })();
    const check = shuffled(phrases).slice(0, 3);
    const langName = course.languageName || course.title;
    setTab("lesson");
    window.scrollTo(0, 0);
    screenEl.innerHTML = `
      <div class="guide">
        <div class="guide-top">
          <button class="exit-btn" id="guideBack" aria-label="Back to the path"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
          <span class="guide-eyebrow">Guidebook</span>
        </div>
        <header class="guide-hero">
          <span class="guide-emblem">${chapterEmblem(ch.stem)}</span>
          <h2>${ch.stem}</h2>
          ${ch.native ? `<p class="guide-native" dir="auto">${ch.native}</p>` : ""}
          <p class="guide-goal">In this chapter you'll learn <b>${phrases.length} key phrases</b>${topic && topic.own ? (topics.length > 1 ? ` and ${topics.length} grammar ideas` : ` and one grammar idea: <b>${topic.title}</b>`) : ""}. ${done ? `You've done ${done} of ${ch.lessons.length} lessons.` : "Read this first, or come back whenever you're stuck."}</p>
        </header>

        <section class="guide-sec">
          <h3><span class="gs-num">1</span> Key phrases</h3>
          <p class="guide-help">Tap the speaker to hear a phrase, the turtle to hear it slowly. Tap any ${langName} word to see where else it appears.</p>
          <div class="guide-phrases">${phrases.map((pr, i) => `
            <div class="guide-phrase">
              <div class="gp-btns"><button class="gp-say" data-i="${i}" aria-label="Play">${ICON_SPEAKER}</button><button class="gp-slow" data-i="${i}" aria-label="Play slowly" title="Slowly">${ICON_SLOW}</button></div>
              <div class="gp-body"><span class="gp-native" dir="${course.dir}" lang="${course.lang}">${tapWordsHtml(pr.native)}</span><span class="gp-en">${pr.en}</span></div>
            </div>`).join("")}</div>
        </section>

        ${topic ? `<section class="guide-sec">
          <h3><span class="gs-num">2</span> ${topic.own ? "How it works" : "Grammar you're still using"}</h3>
          ${topic.own ? "" : `<p class="guide-help">This unit keeps practising grammar from a little earlier: <b>${topic.title}</b>.</p>`}
          ${topics.map((tp, ti) => `
          ${topics.length > 1 ? `<h4 class="guide-sub">${ti + 1}. ${tp.title}</h4>` : ""}
          ${tp.pattern ? `<div class="guide-pattern"><span>The pattern</span><div dir="${/[A-Za-z]/.test(tp.pattern) ? "ltr" : "auto"}">${/[A-Za-z]/.test(tp.pattern) ? isolateRtl(tp.pattern) : tp.pattern}</div></div>` : ""}
          ${tp.explanation ? `<p class="guide-expl">${isolateRtl(tp.explanation)}</p>` : ""}
          ${tp.fact ? `<p class="guide-fact"><b>Good to know</b> ${isolateRtl(tp.fact)}</p>` : ""}`).join("")}
          ${gloss.length ? `<details class="guide-gloss" open><summary>New to grammar words? Here's what they mean</summary>
            <dl>${gloss.map(g => `<div><dt>${g.term}</dt><dd>${g.def}</dd></div>`).join("")}</dl></details>` : ""}
        </section>` : ""}

        ${dialogue ? `<section class="guide-sec">
          <h3><span class="gs-num">${topic ? 3 : 2}</span> See it in a conversation</h3>
          <div class="guide-dialogue">${dialogue.map((d, i) => `
            <div class="gd-line ${i % 2 ? "b" : "a"}">
              <span class="gd-sp">${d.sp}</span>
              <button class="gd-say" data-t="${encodeURIComponent(d.native)}" aria-label="Play">${ICON_SPEAKER}</button>
              <p class="gd-native" dir="${course.dir}" lang="${course.lang}">${d.native}</p>
              <p class="gd-en">${d.en}</p>
            </div>`).join("")}</div>
        </section>` : ""}

        ${check.length >= 2 ? `<section class="guide-sec">
          <h3><span class="gs-num">${1 + (topic ? 1 : 0) + (dialogue ? 1 : 0) + 1}</span> Check yourself</h3>
          <p class="guide-help">Say what each phrase means, then tap the card to check.</p>
          <div class="guide-check">${check.map(pr => `
            <button class="gc-card"><span class="gc-front" dir="${course.dir}" lang="${course.lang}">${pr.native}</span><span class="gc-back">${pr.en}</span></button>`).join("")}</div>
        </section>` : ""}

        <section class="guide-sec guide-tips">
          <h3>Tips that help</h3>
          <ul>
            <li><b>Say every phrase out loud.</b> Your mouth needs practice as much as your memory.</li>
            <li><b>Don't translate word by word.</b> Learn whole phrases first; the grammar makes sense later.</li>
            <li><b>Mistakes are how you learn.</b> A wrong answer comes back later, so it sticks.</li>
            <li><b>A little every day</b> beats a lot once a week.</li>
          </ul>
        </section>

        <button class="btn btn-primary btn-block" id="guideStart">${done < ch.lessons.length ? "Start practising" : "Back to the path"}</button>
      </div>`;
    applyScreenFadeIn();
    const sayText = (txt, slow) => { const sp = resolveSpeech(false, txt, null); if (!sp) return; speak(sp.text, sp.voice, null, slow ? SPEECH_RATE_SLOW : undefined); };
    screenEl.querySelectorAll(".gp-say").forEach(b => b.addEventListener("click", () => sayText(phrases[+b.dataset.i].native)));
    screenEl.querySelectorAll(".gp-slow").forEach(b => b.addEventListener("click", () => sayText(phrases[+b.dataset.i].native, true)));
    screenEl.querySelectorAll(".gd-say").forEach(b => b.addEventListener("click", () => sayText(decodeURIComponent(b.dataset.t))));
    screenEl.querySelectorAll(".gc-card").forEach(b => b.addEventListener("click", () => b.classList.toggle("flipped")));
    document.getElementById("guideBack").addEventListener("click", renderHome);
    document.getElementById("guideStart").addEventListener("click", () => {
      const next = ch.lessons.find(l => !progress.completedLessons.includes(l.id) && isLessonUnlocked(flatLessons.indexOf(l)));
      if (next) startLesson(next); else renderHome();
    });
  }

  // Bottom tab bar (phones): Path / Review / Word hoard / Course. Hidden
  // while a lesson is on screen so the exercise has the whole height.
  function setTab(name) {
    document.body.classList.toggle("in-lesson", name === "lesson");
    document.querySelectorAll(".tabbar-btn").forEach(b => b.classList.toggle("active", b.dataset.tab === name));
    if (_unitScroll) _unitScroll();
  }
  function wireTabbar() {
    const bar = document.getElementById("tabbar");
    if (!bar || bar.dataset.wired) return;
    bar.dataset.wired = "1";
    bar.addEventListener("click", e => {
      const btn = e.target.closest(".tabbar-btn");
      if (!btn) return;
      const tab = btn.dataset.tab;
      if (tab === "path") { session = null; renderHome(); }
      else if (tab === "words") document.getElementById("wordsStat").click();
      else if (tab === "course") document.getElementById("courseToggle").click();
      else if (tab === "me") renderProfile();
      else if (tab === "review") renderPracticeHub();
      // the chapter bar only re-checks on scroll; a tab switch swaps the screen without one
      if (_unitScroll) _unitScroll();
    });
  }
  function showSoftToast(text) {
    const toast = document.createElement("div");
    toast.className = "streak-toast";
    toast.innerHTML = `<span class="streak-toast-text">${text}</span>`;
    document.body.appendChild(toast);
    requestAnimationFrame(() => toast.classList.add("show"));
    setTimeout(() => { toast.classList.remove("show"); setTimeout(() => toast.remove(), 400); }, 2600);
  }

  // ---------- HOME ----------
  function waveformBars(pct, count = 14) {
    const filled = Math.round((pct / 100) * count);
    let html = "";
    for (let i = 0; i < count; i++) {
      const h = 8 + Math.round(Math.sin((i / count) * Math.PI) * 22);
      // Starts at height:0 -- growGrowthWaveform() below animates each bar
      // up to its real data-h shortly after mount, using the height
      // transition .waveform .bar already has for its progress-color
      // change, just triggered on mount instead.
      html += `<div class="bar${i < filled ? " filled" : ""}" data-h="${h}" style="height:0"></div>`;
    }
    return html;
  }
  // Staggers each bar's grow-in so the waveform sweeps up left-to-right
  // rather than popping in all at once. Skipped under reduced-motion --
  // bars just render at their real height immediately in that case, since
  // the inline height:0 from waveformBars() would otherwise leave them
  // permanently flat.
  function growWaveform(container) {
    const bars = container.querySelectorAll(".waveform .bar");
    const reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    bars.forEach((bar, i) => {
      if (reduce) { bar.style.height = bar.dataset.h + "px"; return; }
      setTimeout(() => { bar.style.height = bar.dataset.h + "px"; }, 20 + i * 22);
    });
  }

  // The level whose roadmap should show by default: the one containing the
  // first unlocked-but-not-yet-completed lesson (i.e. "where the user is"),
  // falling back to the first level with lessons.
  function pickDefaultLevel() {
    for (const level of course.levels) {
      const levelLessons = flatLessons.filter(l => l.levelId === level.id);
      if (!levelLessons.length) continue;
      const hasCurrent = levelLessons.some(l => !progress.completedLessons.includes(l.id) && isLessonUnlocked(flatLessons.indexOf(l)));
      if (hasCurrent) return level.id;
    }
    const firstBuilt = course.levels.find(lv => flatLessons.some(l => l.levelId === lv.id));
    return firstBuilt ? firstBuilt.id : course.levels[0].id;
  }

  function renderHome() {
    if (!currentLevelId || !course.levels.some(l => l.id === currentLevelId)) {
      currentLevelId = pickDefaultLevel();
    }
    carryOverToPath();
    renderLevelRoadmap();
    maybeOfferPlacement();
    saveReminderState();
  }

  // Scoped to the roadmap and the lesson-summary screen only -- the actual
  // per-exercise re-renders inside a lesson happen every ~1-2 seconds and
  // already have their own feedback-state animation, so fading the whole
  // screen on every one of those would be noisy rather than smooth.
  function applyScreenFadeIn() {
    screenEl.classList.remove("screen-fade-in");
    void screenEl.offsetWidth;
    screenEl.classList.add("screen-fade-in");
  }

  // currentColor so each icon automatically matches its node's own state
  // color (ink-soft when locked, maroon when unlocked, the paper tone when
  // done-on-gold-fill) without needing a separate CSS rule per state.
  const TRAIL_ICON_LOCK = `<svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 11V7.6a4 4 0 018 0V11" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>`;
  const TRAIL_ICON_CHECK = `<svg viewBox="0 0 24 24" width="23" height="23" aria-hidden="true"><path d="M5 12.5l4.3 4.3L19 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  const TRAIL_ICON_FLAG = `<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M6.5 3v18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M6.5 4.2h10.5l-2.8 3.8 2.8 3.8H6.5z" fill="currentColor" opacity="0.9"/></svg>`;
  const TRAIL_ICON_TROPHY = `<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true" style="vertical-align:-2px"><path d="M7 4h10v4a5 5 0 01-10 0V4z" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M7 5H4v1.5A3.5 3.5 0 007.5 10M17 5h3v1.5A3.5 3.5 0 0116.5 10" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M12 12.5v3M9 19h6M10 19c-.3-1.5-.3-2.3 0-3.5M14 19c.3-1.5.3-2.3 0-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>`;

  const PATH_STAR = `<svg class="path-star" viewBox="0 0 32 34" aria-hidden="true"><polygon class="path-star-shadow" transform="translate(0 2.6)" points="16,1 20.4,5.4 26.6,5.4 26.6,11.6 31,16 26.6,20.4 26.6,26.6 20.4,26.6 16,31 11.6,26.6 5.4,26.6 5.4,20.4 1,16 5.4,11.6 5.4,5.4 11.6,5.4"/><polygon class="path-star-face" points="16,1 20.4,5.4 26.6,5.4 26.6,11.6 31,16 26.6,20.4 26.6,26.6 20.4,26.6 16,31 11.6,26.6 5.4,26.6 5.4,20.4 1,16 5.4,11.6 5.4,5.4 11.6,5.4"/></svg>`;
  const PATH_ICON_CHECK = `<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path d="M5 12.5l4.3 4.3L19 7" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  const PATH_ICON_LOCK = `<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2.2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 11V7.6a4 4 0 018 0V11" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>`;
  // Illustrated (filled) node glyphs: trophy for a chapter finale, open book
  // for readings, dumbbell for a faded lesson that wants practice, crown for perfect.
  const NODE_TROPHY = `<svg viewBox="0 0 32 32" width="36" height="36" aria-hidden="true"><path d="M9 5h14v6a7 7 0 01-14 0z" fill="currentColor"/><path d="M9 7H5.5a1 1 0 00-1 1c0 3.6 2.2 5.8 5.2 6.2M23 7h3.5a1 1 0 011 1c0 3.6-2.2 5.8-5.2 6.2" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><path d="M14 17.5h4v4h-4z" fill="currentColor"/><path d="M10.5 25.5a2 2 0 012-2h7a2 2 0 012 2V27h-11z" fill="currentColor"/><path d="M12.5 8.5v3" stroke="rgba(255,255,255,.55)" stroke-width="2" stroke-linecap="round"/></svg>`;
  const NODE_BOOK = `<svg viewBox="0 0 32 32" width="36" height="36" aria-hidden="true"><path d="M3.5 7.5c4-1.6 8.3-1.4 12.5 1.2v17c-4.2-2.6-8.5-2.8-12.5-1.2z" fill="currentColor"/><path d="M28.5 7.5c-4-1.6-8.3-1.4-12.5 1.2v17c4.2-2.6 8.5-2.8 12.5-1.2z" fill="currentColor" opacity=".78"/><path d="M7 12c2-.5 4-.3 6 .6M7 16c2-.5 4-.3 6 .6M19 12.6c2-.9 4-1.1 6-.6M19 16.6c2-.9 4-1.1 6-.6" stroke="rgba(0,0,0,.18)" stroke-width="1.4" stroke-linecap="round" fill="none"/></svg>`;
  const NODE_DUMBBELL = `<svg viewBox="0 0 32 32" width="34" height="34" aria-hidden="true"><rect x="3" y="11" width="5" height="10" rx="1.6" fill="currentColor"/><rect x="24" y="11" width="5" height="10" rx="1.6" fill="currentColor"/><rect x="7" y="8.5" width="4.5" height="15" rx="1.6" fill="currentColor"/><rect x="20.5" y="8.5" width="4.5" height="15" rx="1.6" fill="currentColor"/><rect x="11" y="14.5" width="10" height="3" rx="1.2" fill="currentColor"/></svg>`;
  const NODE_CROWN = `<svg viewBox="0 0 32 32" width="34" height="34" aria-hidden="true"><path d="M5 24l-1.5-13 7 5.5L16 7l5.5 9.5 7-5.5L27 24z" fill="currentColor"/><rect x="5" y="25" width="22" height="3" rx="1.2" fill="currentColor"/><circle cx="16" cy="18.5" r="2" fill="rgba(0,0,0,.2)"/></svg>`;
  const PATH_ICON_BOOK = `<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M4 5c3-1 6-1 8 1 2-2 5-2 8-1v14c-3-1-6-1-8 1-2-2-5-2-8-1z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M12 6v14" stroke="currentColor" stroke-width="2"/></svg>`;
  const PATH_SEAL = `<svg viewBox="0 0 96 80" width="84" height="70" aria-hidden="true"><circle class="seal-disc" cx="48" cy="40" r="32"/><circle class="seal-ring" cx="48" cy="40" r="23" fill="none" stroke-width="1.6" stroke-dasharray="3 4"/><polygon class="seal-star" transform="translate(36 28) scale(0.75)" points="16,1 20.4,5.4 26.6,5.4 26.6,11.6 31,16 26.6,20.4 26.6,26.6 20.4,26.6 16,31 11.6,26.6 5.4,26.6 5.4,20.4 1,16 5.4,11.6 5.4,5.4 11.6,5.4"/></svg>`;
  // Small line emblems for chapter dividers, picked by keywords in the
  // chapter's English title.
  const EMBLEMS = [
    [/greet|hello|polite|welcome/i, '<path d="M8 21v-6.5a2 2 0 014 0V11a2 2 0 014 0v1.5a2 2 0 014 0V16c0 3-2 5-5 5h-3c-2 0-4-1-4-3"/><path d="M6 8c1-2 3-3 5-3"/>'],
    [/family|kin|mother|father|parent|child/i, '<circle cx="9" cy="8" r="2.5"/><circle cx="16" cy="9.5" r="2"/><path d="M4.5 19c.5-3.5 2.3-5.5 4.5-5.5s4 2 4.5 5.5M13 19c.4-2.6 1.6-4 3-4s2.6 1.4 3 4"/>'],
    [/home|house|room|flat|apartment/i, '<path d="M4 11l8-6.5 8 6.5"/><path d="M6.5 9.5V19h11V9.5"/><path d="M10.5 19v-5h3v5"/>'],
    [/food|drink|cook|meal|café|tea|eat|restaurant/i, '<path d="M6 10h11v3a5.5 5.5 0 01-11 0z"/><path d="M17 11h1.5a2 2 0 010 4H17"/><path d="M9 4.5c0 1.5 1 1.5 1 3M12.5 4.5c0 1.5 1 1.5 1 3"/>'],
    [/read|book|story|stories|tale|literature|poem/i, '<path d="M4 6c3-1 6-1 8 1 2-2 5-2 8-1v12c-3-1-6-1-8 1-2-2-5-2-8-1z"/><path d="M12 7v12"/>'],
    [/travel|trip|road|direction|transport|getting around|city|town/i, '<path d="M12 21s-6-5.6-6-10a6 6 0 0112 0c0 4.4-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/>'],
    [/weather|nature|season|winter|summer|sky|forest/i, '<circle cx="9" cy="9" r="3"/><path d="M9 3v1.5M3 9h1.5M4.8 4.8l1 1M13.2 4.8l-1 1"/><path d="M10 19h8a3 3 0 00.4-6 4 4 0 00-7.6-1A3.5 3.5 0 0010 19z"/>'],
    [/work|job|office|business|money|shop|wealth/i, '<rect x="4" y="8" width="16" height="11" rx="2"/><path d="M9 8V6a1.5 1.5 0 011.5-1.5h3A1.5 1.5 0 0115 6v2M4 13h16"/>'],
    [/school|study|studying|learn|language|letter|word|knowledge/i, '<path d="M3 9l9-4.5L21 9l-9 4.5z"/><path d="M7 11v4.5c2.8 2 7.2 2 10 0V11"/>'],
    [/number|time|day|week|date|clock/i, '<circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2"/>'],
    [/feel|love|heart|friend|people|emotion/i, '<path d="M12 19.5s-7-4.3-7-9.4A3.6 3.6 0 0112 8a3.6 3.6 0 017 2.1c0 5.1-7 9.4-7 9.4z"/>'],
    [/sport|game|play|health|body/i, '<circle cx="12" cy="12" r="8"/><path d="M12 4c2.5 2.3 2.5 13.7 0 16M4 12c2.3-2.5 13.7-2.5 16 0"/>'],
    [/proverb|wisdom|saying|faith|custom|culture|history|society/i, '<path d="M12 3l2.2 4.6 5 .6-3.7 3.5 1 5L12 14.3 7.5 16.7l1-5L4.8 8.2l5-.6z"/>'],
  ];
  // Real photos: one per course (its country/city) and two per chapter theme,
  // picked by the same keyword families as the emblems. Files in img/photo/.
  const PHOTO_THEMES = [
    [/greet|hello|polite|welcome/i, "greet"], [/family|kin|mother|father|parent|child/i, "family"],
    [/home|house|room|flat|apartment/i, "home"], [/food|drink|cook|meal|café|tea|eat|restaurant|market/i, "food"],
    [/read|book|story|stories|tale|literature|poem/i, "read"], [/travel|trip|road|direction|transport|getting around|city|town/i, "travel"],
    [/weather|nature|season|winter|summer|sky|forest/i, "weather"], [/work|job|office|business|money|shop|wealth/i, "work"],
    [/school|study|studying|learn|language|letter|word|knowledge/i, "school"], [/number|time|day|week|date|clock/i, "time"],
    [/feel|love|heart|friend|people|emotion/i, "feel"], [/sport|game|play|health|body/i, "sport"],
    [/proverb|wisdom|saying|faith|custom|culture|history|society/i, "culture"],
  ];
  const photoHash = s => { let h = 7; for (const c of String(s || "")) h = (h * 31 + c.charCodeAt(0)) | 0; return Math.abs(h); };
  const LANDSCAPES = 16;
  function chapterPhoto(title) {
    const hit = PHOTO_THEMES.find(([re]) => re.test(title || ""));
    const h = photoHash(title);
    // Unthemed chapters, and every third themed one, get a landscape.
    if (!hit || h % 3 === 0) return `img/photo/land-${(h >> 2) % LANDSCAPES + 1}.webp`;
    return `img/photo/theme-${hit[1]}-${(h >> 3) % 2 + 1}.webp`;
  }
  const coursePhoto = id => `img/photo/course-${id}.webp`;

  function chapterEmblem(title) {
    const hit = EMBLEMS.find(([re]) => re.test(title || ""));
    const body = hit ? hit[1] : '<polygon points="12,2.5 14.8,6.4 19.6,6 18.4,10.6 21.5,14.3 17.1,16.2 16.4,21 12,18.8 7.6,21 6.9,16.2 2.5,14.3 5.6,10.6 4.4,6 9.2,6.4"/>';
    return `<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">${body}</svg>`;
  }

  const GOAL_KEY = "muhkam-daily-goal";
  const GOAL_CHOICES = [{ xp: 10, name: "Casual" }, { xp: 20, name: "Regular" }, { xp: 30, name: "Serious" }, { xp: 50, name: "Intense" }];
  function dailyGoal() {
    const v = parseInt(localStorage.getItem(GOAL_KEY) || "30", 10);
    return GOAL_CHOICES.some(g => g.xp === v) ? v : 30;
  }
  function todayXp() {
    const today = new Date().toDateString();
    return progress.dayXp && progress.dayXp.date === today ? progress.dayXp.xp : 0;
  }
  function addDayXp(n) {
    const today = new Date().toDateString();
    if (!progress.dayXp || progress.dayXp.date !== today) progress.dayXp = { date: today, xp: 0 };
    progress.dayXp.xp += n;
    const k = new Date().toISOString().slice(0, 10);
    progress.xpByDay = progress.xpByDay || {};
    progress.xpByDay[k] = (progress.xpByDay[k] || 0) + n;
    const keys = Object.keys(progress.xpByDay).sort();
    while (keys.length > 60) delete progress.xpByDay[keys.shift()];
  }
  function weekXpChartHtml() {
    const days = [];
    for (let i = 6; i >= 0; i--) {
      const d = new Date(); d.setDate(d.getDate() - i);
      days.push({ k: d.toISOString().slice(0, 10), l: d.toLocaleDateString("en", { weekday: "narrow" }), today: i === 0 });
    }
    const vals = days.map(d => (progress.xpByDay || {})[d.k] || 0);
    const max = Math.max(dailyGoal(), ...vals);
    const total = vals.reduce((a, b) => a + b, 0);
    return `<div class="xp-chart" role="img" aria-label="XP over the last 7 days: ${total} total">
      <div class="xp-chart-head"><b>${total} XP</b><span>last 7 days</span></div>
      <div class="xp-bars">
        <span class="xp-goal-line" style="bottom:calc(20px + (100% - 20px) * ${(dailyGoal() / max).toFixed(3)});margin:0"></span>
        ${days.map((d, i) => `<div class="xp-col ${d.today ? "today" : ""}"><span class="xp-val">${vals[i] || ""}</span><span class="xp-bar ${vals[i] >= dailyGoal() ? "met" : ""}" style="height:${Math.max(vals[i] ? 6 : 2, Math.round(vals[i] / max * 100))}%"></span><span class="xp-day">${d.l}</span></div>`).join("")}
      </div>
    </div>`;
  }
  function dailyGoalHtml() {
    const xp = todayXp();
    const pct = Math.min(1, xp / dailyGoal());
    const C = 119.4;
    return `
      <div class="lamp-goal ${pct >= 1 ? "lit" : ""}">
        <svg viewBox="0 0 48 48" width="48" height="48" aria-hidden="true"><circle cx="24" cy="24" r="19" fill="none" class="lamp-goal-track" stroke-width="6"/><circle cx="24" cy="24" r="19" fill="none" class="lamp-goal-fill" stroke-width="6" stroke-dasharray="${C}" stroke-dashoffset="${(C * (1 - pct)).toFixed(1)}" stroke-linecap="round" transform="rotate(-90 24 24)"/><path d="M24 16.5c2.4 2.8 3.3 4.6 3.3 6.3a3.3 3.3 0 01-6.6 0c0-1.7.9-3.5 3.3-6.3z" class="lamp-goal-flame"/></svg>
        <div class="lamp-goal-text">
          <b>${pct >= 1 ? "Daily goal reached" : "Daily goal"}</b>
          <span>${Math.min(xp, dailyGoal())} / ${dailyGoal()} XP</span>
        </div>
      </div>`;
  }

  // A book, not a game board: instead of a path of circles to climb, the
  // level opens on a "continue reading" hero for wherever you actually
  // are, with the rest of the chapter laid out below as a real table of
  // contents -- numbered, titled, a status mark per row, nothing to
  // navigate along. Replaces the old circle-and-rail trail entirely.
  // Each chapter gets its own colour from the Muhkam palette (Duolingo colours
  // its units); done/current stars and the divider take it on.
  const UNIT_COLORS = [["#2f5bff", "#1a3be0"], ["#0a8fd6", "#066a9f"], ["#7a45ff", "#5a28d6"], ["#d633a8", "#a31f7e"], ["#0a9f86", "#067462"], ["#f0553a", "#bd3820"], ["#4b46e8", "#332fb8"]];
  let _pathChapters = [];
  let _unitScroll = null;
  function setupUnitBar() {
    let bar = document.getElementById("unitBar");
    if (!bar) {
      bar = document.createElement("div");
      bar.id = "unitBar"; bar.className = "unit-bar hidden";
      bar.innerHTML = `<div class="unit-bar-text"><span class="unit-bar-eyebrow"></span><b class="unit-bar-title"></b><span class="unit-bar-prog"><span></span></span></div><button class="unit-bar-guide" type="button">Guidebook</button>`;
      document.body.appendChild(bar);
      bar.querySelector(".unit-bar-guide").addEventListener("click", () => {
        const ch = _pathChapters[+bar.dataset.ch]; if (ch) showGuidebook(ch);
      });
    }
    if (_unitScroll) window.removeEventListener("scroll", _unitScroll);
    _unitScroll = () => {
      if (session || story || !document.querySelector(".path")) { bar.classList.add("hidden"); return; }
      let cur = null;
      document.querySelectorAll(".path-chapter[data-ch]").forEach(sec => { if (sec.getBoundingClientRect().top < 90) cur = sec; });
      if (!cur || !_pathChapters[+cur.dataset.ch] || _pathChapters[+cur.dataset.ch].single) { bar.classList.add("hidden"); return; }
      const i = +cur.dataset.ch, ch = _pathChapters[i];
      bar.dataset.ch = i;
      bar.style.setProperty("--unit", UNIT_COLORS[i % UNIT_COLORS.length][0]);
      bar.style.setProperty("--unit-deep", UNIT_COLORS[i % UNIT_COLORS.length][1]);
      bar.querySelector(".unit-bar-eyebrow").textContent = `Chapter ${i + 1}`;
      bar.querySelector(".unit-bar-title").textContent = ch.stem;
      const dn = ch.lessons.filter(l => progress.completedLessons.includes(l.id)).length;
      bar.querySelector(".unit-bar-eyebrow").textContent = `Chapter ${i + 1} · ${dn}/${ch.lessons.length}`;
      bar.querySelector(".unit-bar-prog span").style.width = Math.round(dn / ch.lessons.length * 100) + "%";
      bar.classList.remove("hidden");
    };
    window.addEventListener("scroll", _unitScroll, { passive: true });
    _unitScroll();
  }

  function renderLevelRoadmap() {
    const totalLessons = flatLessons.length;
    const doneLessons = flatLessons.filter(l => progress.completedLessons.includes(l.id)).length;
    const overallPct = totalLessons ? Math.round((doneLessons / totalLessons) * 100) : 0;

    const level = course.levels.find(l => l.id === currentLevelId);
    const builtLevels = course.levels.filter(lv => flatLessons.some(l => l.levelId === lv.id));
    const builtIdx = builtLevels.findIndex(lv => lv.id === currentLevelId);
    const prevLevel = builtIdx > 0 ? builtLevels[builtIdx - 1] : null;
    const nextLevel = builtIdx >= 0 && builtIdx < builtLevels.length - 1 ? builtLevels[builtIdx + 1] : null;

    const levelLessons = flatLessons.filter(l => l.levelId === level.id);
    const levelDone = levelLessons.filter(l => progress.completedLessons.includes(l.id)).length;
    const levelComplete = levelLessons.length > 0 && levelDone === levelLessons.length;

    // Every completed level gets its one-time confetti celebration (see
    // checkLevelComplete/showLevelCompleteCelebration), but that moment
    // passes and progress.celebratedLevels was never shown anywhere again
    // afterward -- no way to look back at what you'd actually finished.
    const trophyLevels = (progress.celebratedLevels || [])
      .map(id => course.levels.find(lv => lv.id === id))
      .filter(Boolean);

    let currentLesson = null;
    for (const lesson of levelLessons) {
      const flatIndex = flatLessons.indexOf(lesson);
      const done = progress.completedLessons.includes(lesson.id);
      if (!done && isLessonUnlocked(flatIndex)) { currentLesson = lesson; break; }
    }

    let heroHtml = "";
    if (currentLesson) {
      heroHtml = `
        <div class="chapter-hero">
          <div class="chapter-hero-eyebrow">Continue where you left off</div>
          <div class="chapter-hero-main">
            <div class="chapter-hero-num">${currentLesson.number}</div>
            <div class="chapter-hero-text">
              <h3>${currentLesson.title}</h3>
              ${currentLesson.titleNative ? `<span class="chapter-hero-native" dir="auto">${currentLesson.titleNative}</span>` : ""}
            </div>
          </div>
          <button class="btn btn-primary btn-block" id="heroStartBtn" data-lesson="${currentLesson.id}">Begin Lesson</button>
        </div>
      `;
    } else if (levelComplete) {
      heroHtml = `
        <div class="chapter-hero chapter-hero--complete">
          <div class="chapter-hero-eyebrow">Chapter complete</div>
          <div class="chapter-hero-main">
            <div class="chapter-hero-num">${TRAIL_ICON_FLAG}</div>
            <div class="chapter-hero-text">
              <h3>Every lesson here is finished.</h3>
              ${nextLevel ? `<span class="chapter-hero-native">Onward to ${nextLevel.cefr} — ${nextLevel.label}</span>` : `<span class="chapter-hero-native">More chapters are on the way.</span>`}
            </div>
          </div>
          ${nextLevel ? `<button class="btn btn-primary btn-block" id="heroNextLevelBtn">Start ${nextLevel.cefr}</button>` : ""}
        </div>
      `;
    }

    const indexRowsHtml = levelLessons.map(lesson => {
      const flatIndex = flatLessons.indexOf(lesson);
      const unlocked = isLessonUnlocked(flatIndex);
      const done = progress.completedLessons.includes(lesson.id);
      const isCurrent = !!currentLesson && lesson.id === currentLesson.id;
      const stateClass = done ? "done" : isCurrent ? "current" : unlocked ? "unlocked" : "locked";
      const status = done ? TRAIL_ICON_CHECK : isCurrent ? `<span class="index-dot"></span>` : !unlocked ? TRAIL_ICON_LOCK : "";
      return `
        <button class="chapter-index-row ${stateClass}" data-lesson="${lesson.id}" ${unlocked ? "" : "disabled"}>
          <span class="index-num">${lesson.number}</span>
          <span class="index-text"><span class="index-title">${lesson.title}</span><span class="index-native" dir="auto">${lesson.titleNative || ""}</span></span>
          <span class="index-status">${status}</span>
        </button>
      `;
    }).join("");

    // Muhkam x Duolingo path: lessons grouped into chapters (consecutive
    // lessons sharing a title stem, "Greetings 1..4"), each chapter opened by
    // an illuminated band and closed by a seal; lessons are 8-point stars
    // zig-zagging down the page.
    const stemOf = s => (s || "").replace(/\s*\d+\s*$/, "").trim();
    // Chapter key: a numbered title stem ("Greetings 1..4"), else the
    // grammar topic, else the title itself. Courses whose lessons all have
    // unique titles (Hebrew letters, Arabic alphabet) would otherwise get a
    // one-star "chapter" per lesson, so short runs are merged into chapters
    // of about five lessons.
    const keyOf = l => l.unit ? "u:" + l.unit
      : l.readingPassage ? "§reading"
      : /\d+\s*$/.test(l.title || "") ? "s:" + stemOf(l.title)
      // topicAuto = a grammar note attached to a themed lesson (Arabic); it must not regroup the path
      : l.topicId && !l.topicAuto ? "t:" + l.topicId : "s:" + (l.title || "");
    let runs = [];
    levelLessons.forEach(lesson => {
      const key = keyOf(lesson);
      const last = runs[runs.length - 1];
      if (last && last.key === key) last.lessons.push(lesson);
      // a reading slipped in between lessons (Arabic, Tajik) stays inside the
      // unit around it instead of breaking it into one-lesson chapters
      else if (key === "§reading" && last) { last.lessons.push(lesson); last.hasReading = true; }
      else runs.push({ key, lessons: [lesson] });
    });
    // re-join a topic that a reading split ("verbs, reading, verbs")
    runs = runs.reduce((acc, r) => { const p = acc[acc.length - 1]; if (p && p.key === r.key) p.lessons.push(...r.lessons); else acc.push(r); return acc; }, []);
    // very long topics become several units of ~6
    runs = runs.flatMap(r => {
      if (r.lessons.length <= 10 || r.key === "§reading") return [r];
      const parts = [];
      for (let i = 0; i < r.lessons.length; i += 6) parts.push({ key: r.key, lessons: r.lessons.slice(i, i + 6), part: parts.length + 1 });
      if (parts.length > 1 && parts[parts.length - 1].lessons.length < 3) { const tail = parts.pop(); parts[parts.length - 1].lessons.push(...tail.lessons); }
      return parts;
    });
    const chapters = [];
    let pool = [];
    const flushPool = () => {
      while (pool.length) {
        const take = pool.splice(0, pool.length <= 7 ? pool.length : 5);
        // Courses with a unique title per lesson: name the unit after its
        // first lesson ("Waking Up"), like a Duolingo unit.
        const lead = take.find(l => !l.readingPassage) || take[0];
        const clean = s => String(s || "").replace(/\s*\(Part \d+\)\s*$/i, "").replace(/^(Grammar|Conversation|Practice|Review):\s*/i, "").trim();
        chapters.push({ stem: clean(lead.title) || `Lessons ${take[0].number}–${take[take.length - 1].number}`, native: clean(lead.titleNative), lessons: take, merged: true });
      }
    };
    runs.forEach(run => {
      const unit = run.key.startsWith("u:") && course.units && course.units[run.lessons[0].unit];
      if (unit) {
        flushPool();
        chapters.push({ stem: unit.title, native: unit.native, lessons: run.lessons, unit: run.lessons[0].unit, pattern: unit.pattern });
      } else if (run.lessons.length >= 3 || run.key === "§reading") {
        flushPool();
        const l0 = run.lessons[0];
        chapters.push(run.key === "§reading"
          ? { stem: "Reading", native: "", lessons: run.lessons }
          : { stem: (run.key.startsWith("s:") ? stemOf(l0.title) : (course.grammarTopics && course.grammarTopics[l0.topicId] ? course.grammarTopics[l0.topicId].title : stemOf(l0.title))) + (run.part > 1 ? ` ${run.part}` : ""),
              native: run.key.startsWith("s:") ? stemOf(l0.titleNative) : "", lessons: run.lessons });
      } else pool.push(...run.lessons);
    });
    flushPool();
    // Levels with no numbered lesson families (alphabet levels: Hebrew and
    // Arabic letters) read best as one uninterrupted path.
    // Alphabet levels (Hebrew, Georgian, Pashto letters) read best as one
    // uninterrupted path; every other level is split into units.
    const alphaRe = /alphabet|\bletters?\b|alef|vowel|nikkud|niqqud|harakat|consonant|reading practice|^practice:/i;
    const alphabetLevel = /letter|alphabet|script|alef/i.test(`${level.id} ${level.label || ""} ${level.title || ""}`)
      || levelLessons.filter(l => alphaRe.test(l.title || "")).length >= levelLessons.length * 0.5;
    if (alphabetLevel && chapters.length > 1) {
      const all = chapters.flatMap(c => c.lessons);
      chapters.length = 0;
      chapters.push({ stem: "", native: "", lessons: all, single: true });
    }
    const ZIG = [0, -1, -2, -1, 0, 1, 2, 1];
    _pathChapters = chapters;
    const chapterTopic = ch => {
      const l = ch.lessons.find(x => x.topicId && course.grammarTopics && course.grammarTopics[x.topicId]);
      return l ? l.topicId : "";
    };
    let nodeNo = 0;
    const pathHtml = chapters.map((ch, ci) => {
      const chDone = ch.lessons.every(l => progress.completedLessons.includes(l.id));
      const nodes = ch.lessons.map(lesson => {
        const flatIndex = flatLessons.indexOf(lesson);
        const unlocked = isLessonUnlocked(flatIndex);
        const done = progress.completedLessons.includes(lesson.id);
        const isCurrent = !!currentLesson && lesson.id === currentLesson.id;
        const state = done ? "done" : isCurrent ? "current" : unlocked ? "unlocked" : "locked";
        const perfect = done && (progress.perfectLessons || []).includes(lesson.id);
        const faded = done && lessonNeedsRefresh(lesson);
        const legendary = (progress.legendary || []).includes("leg:" + ch.lessons[0].id);
        const half = done && featureOn("mastery") && !lesson.readingPassage && lessonMastery(lesson) < 0.8;
        const fx = lesson.id === _justCompletedId ? "just-done" : (isCurrent && _justCompletedId ? "just-unlocked" : "");
        const finale = !ch.single && ch.lessons.length > 2 && lesson === ch.lessons[ch.lessons.length - 1];
        const kind = finale ? "finale" : lesson.readingPassage ? "reading" : "";
        const inner = done
          ? (faded ? NODE_DUMBBELL : finale ? NODE_TROPHY : perfect ? NODE_CROWN : PATH_ICON_CHECK)
          : !unlocked ? (finale ? NODE_TROPHY : PATH_ICON_LOCK)
          : finale ? NODE_TROPHY : lesson.readingPassage ? NODE_BOOK : `<span class="path-num">${lesson.number}</span>`;
        const shift = ZIG[nodeNo++ % ZIG.length];
        const label = `${lesson.title}${lesson.titleNative ? " · " + lesson.titleNative : ""}`;
        return `
          <div class="path-step" style="--zig:${shift}">
            ${isCurrent ? `<span class="path-begin">Begin</span>` : ""}
            <button class="path-node ${state} ${kind} ${half ? "half" : ""} ${legendary ? "legendary" : ""} ${perfect ? "perfect" : ""} ${faded ? "faded" : ""} ${fx}" data-lesson="${lesson.id}" ${unlocked ? "" : `data-jump="1"`} title="${label}" aria-label="${label}${done ? " (done)" : !unlocked ? " (locked)" : ""}">
              ${PATH_STAR}<span class="path-inner">${inner}</span>
            </button>
            ${isCurrent ? `<span class="path-caption" dir="auto">${lesson.title}</span>` : ""}
          </div>`;
      }).join("");
      return `
        <section class="path-chapter" data-ch="${ci}" style="--unit:${UNIT_COLORS[ci % UNIT_COLORS.length][0]};--unit-deep:${UNIT_COLORS[ci % UNIT_COLORS.length][1]}">
          ${ch.single ? "" : `<span class="path-art ${ci % 2 ? "left" : "right"}" aria-hidden="true">${chapterEmblem(ch.stem)}</span>`}
          ${ch.single ? "" : `
          <div class="cd-photo" aria-hidden="true"><img src="${chapterPhoto(ch.stem)}" alt="" loading="lazy" decoding="async" onload="this.classList.add('in')"></div>
          <div class="chapter-divider">
            <span class="cd-line" aria-hidden="true"></span>
            <div class="cd-label">
              <span class="cd-emblem" aria-hidden="true">${chapterEmblem(ch.stem)}</span>
              <span class="cd-title">${ch.stem}</span>
              ${ch.native ? `<span class="cd-native" dir="auto">${ch.native}</span>` : ""}
              ${ch.pattern && ch.pattern.length ? `<span class="cd-pattern" dir="auto" style="display:block;opacity:.7;font-size:.85rem;margin-top:.2rem">${ch.pattern.join(" + ")}</span>` : ""}
              <span class="cd-meta">${ch.lessons.filter(l => progress.completedLessons.includes(l.id)).length}/${ch.lessons.length}${chDone ? "" : ` · <button class="chapter-skip-btn" data-first="${ch.lessons[0].id}" data-last="${ch.lessons[ch.lessons.length - 1].id}">Skip</button>`}${lessonPairs(ch.lessons[0]).length || chapterTopic(ch) ? ` · <button class="chapter-notes-btn" data-ch="${ci}" aria-label="Guidebook for ${ch.stem}">Guidebook</button>` : ""}${ch.unit && unitExtras.has(ch.unit) && ch.lessons.some(l => progress.completedLessons.includes(l.id)) ? ` · <button class="chapter-notes-btn chapter-extra-btn" data-unit="${ch.unit}">More practice</button>` : ""}</span>
            </div>
            <span class="cd-line" aria-hidden="true"></span>
          </div>`}
          <div class="path-steps">${nodes}</div>
          ${!ch.single && ch.stem !== "Reading" && ch.lessons.length >= 3 && buildStory(ch).lines.length >= 3 ? (() => {
            const sdone = (progress.storiesDone || []).includes(chapterStoryKey(ch));
            return `<div class="path-step"><button class="story-node ${chDone ? (sdone ? "done" : "ready") : "locked"}" data-story="${ch.lessons[0].id}" ${chDone ? "" : "disabled"} aria-label="Story: ${ch.stem}${chDone ? "" : " (finish the chapter to unlock)"}">
              <svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true"><path d="M6 4h10a2 2 0 012 2v12a2 2 0 01-2 2H8a2 2 0 01-2-2z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M9 8.5h6M9 12h6M9 15.5h4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
            </button><span class="story-node-label">${sdone ? "Story read" : "Story"}</span></div>`;
          })() : ""}
          ${ch.lessons.length > 1 ? (() => {
            const ckey = "chest:" + ch.lessons[0].id;
            const ready = chDone && !(progress.chestsOpened || []).includes(ckey);
            return ready
              ? `<button class="path-seal earned chest-ready" data-chest="${ckey}" aria-label="Open the chapter seal">${PATH_SEAL}<span class="chest-label">Open me!</span></button>`
              : `<div class="path-seal ${chDone ? "earned" : ""}" title="${chDone ? "Chapter seal earned" : "Chapter seal"}">${PATH_SEAL}</div>`;
          })() : ""}
          ${!ch.single && chDone ? `<div class="path-step legendary-step">${(progress.legendary || []).includes("leg:" + ch.lessons[0].id)
            ? `<span class="legendary-tag">Legendary</span>`
            : `<button class="legendary-btn" data-first="${ch.lessons[0].id}" data-last="${ch.lessons[ch.lessons.length - 1].id}">Go Legendary</button>`}</div>` : ""}
        </section>`;
    }).join("");

    const levelSkipHtml = (!levelComplete && levelLessons.length > 4)
      ? `<button class="jump-link" id="jumpLevelBtn">Know ${level.cefr || "this level"} already? Test out of the whole level</button>` : "";
    const cMeta = COURSES.find(c => c.id === activeCourseId) || {};
    const photoHero = `
      <div class="course-photo-hero" aria-hidden="true">
        <img src="${coursePhoto(activeCourseId)}" alt="" decoding="async" onload="this.classList.add('in')" onerror="this.parentNode.remove()">
        <div class="cph-text"><span class="cph-native" dir="auto">${cMeta.native || ""}</span><span class="cph-level">${level.cefr || ""}${level.label ? " · " + level.label : ""}</span></div>
      </div>`;
    screenEl.innerHTML = `
      ${photoHero}
      ${levelLessons.length ? heroHtml : ""}
      ${levelLessons.length ? levelSkipHtml : ""}
      <div class="level-progress-card">
        <div class="progress-ring" aria-hidden="true"><svg viewBox="0 0 84 84"><circle class="ring-track" cx="42" cy="42" r="36" fill="none" stroke-width="7"/><circle class="ring-fill" cx="42" cy="42" r="36" fill="none" stroke-width="7" stroke-linecap="round" transform="rotate(-90 42 42)" stroke-dasharray="${(overallPct / 100 * 226.2).toFixed(1)} 226.2"/><polygon class="ring-star" points="42.00,22.00 47.86,27.86 56.14,27.86 56.14,36.14 62.00,42.00 56.14,47.86 56.14,56.14 47.86,56.14 42.00,62.00 36.14,56.14 27.86,56.14 27.86,47.86 22.00,42.00 27.86,36.14 27.86,27.86 36.14,27.86" stroke-width="1.4"/><circle class="ring-dot" cx="42" cy="42" r="5"/></svg></div>
        <div class="waveform">${waveformBars(overallPct)}</div>
        <div class="level-progress-info">
          <div class="pct"><b data-count="${overallPct}">0</b>%</div>
          <div class="label">Overall progress</div>
          <div class="count">${doneLessons} / ${totalLessons} lessons</div>
        </div>
      </div>
      ${trophyLevels.length ? `
        <div class="level-trophies">
          ${trophyLevels.map(lv => `<button class="level-trophy" data-level="${lv.id}" title="${lv.label}${lv.labelNative ? ` · ${lv.labelNative}` : ""} — completed">${TRAIL_ICON_TROPHY} ${lv.cefr}</button>`).join("")}
        </div>
      ` : ""}
      <div class="roadmap-header">
        <button class="roadmap-arrow" id="prevLevelBtn" ${prevLevel ? "" : "disabled"} aria-label="Previous level">‹</button>
        <div class="roadmap-level-info">
          <span class="level-badge">${level.cefr}</span>
          <h2>${level.label}${level.labelNative ? ` &middot; ${level.labelNative}` : ""}</h2>
          <span class="level-count">${levelLessons.length ? `${levelDone}/${levelLessons.length}` : "coming soon"}</span>
        </div>
        <button class="roadmap-arrow" id="nextLevelNavBtn" ${nextLevel ? "" : "disabled"} aria-label="Next level">›</button>
      </div>
      ${!levelLessons.length
        ? `<div class="level-locked-note">Lessons for ${level.cefr} are still being prepared and will appear here soon.</div>`
        : `${doubleXpBadgeHtml()}
           ${dailyGoalHtml()}
           ${questsHtml()}
           <div class="path">${pathHtml}</div>`
      }
    `;
    applyScreenFadeIn();
    growWaveform(screenEl);
    animateCountUps(screenEl);

    document.querySelectorAll(".level-trophy").forEach(btn => {
      btn.addEventListener("click", () => { currentLevelId = btn.dataset.level; renderLevelRoadmap(); });
    });
    document.getElementById("prevLevelBtn").addEventListener("click", () => {
      if (!prevLevel) return;
      currentLevelId = prevLevel.id;
      renderLevelRoadmap();
    });
    document.getElementById("nextLevelNavBtn").addEventListener("click", () => {
      if (!nextLevel) return;
      currentLevelId = nextLevel.id;
      renderLevelRoadmap();
    });
    const heroNextLevelBtn = document.getElementById("heroNextLevelBtn");
    if (heroNextLevelBtn) {
      heroNextLevelBtn.addEventListener("click", () => {
        if (!nextLevel) return;
        currentLevelId = nextLevel.id;
        renderLevelRoadmap();
      });
    }
    const heroStartBtn = document.getElementById("heroStartBtn");
    if (heroStartBtn) {
      heroStartBtn.addEventListener("click", () => {
        const lesson = flatLessons.find(l => l.id === heroStartBtn.dataset.lesson);
        if (lesson) startLesson(lesson);
      });
    }
    screenEl.querySelectorAll(".story-node:not(:disabled)").forEach(btn => btn.addEventListener("click", () => {
      const ch = chapters.find(c => c.lessons[0].id === btn.dataset.story);
      if (ch) startStory(ch);
    }));
    screenEl.querySelectorAll(".legendary-btn").forEach(btn => btn.addEventListener("click", () => {
      const a = flatLessons.findIndex(l => l.id === btn.dataset.first), b = flatLessons.findIndex(l => l.id === btn.dataset.last);
      if (a >= 0 && b >= a) offerJump("legendary", flatLessons[b], flatLessons.slice(a, b + 1));
    }));
    screenEl.querySelectorAll(".chest-ready").forEach(btn => btn.addEventListener("click", () => openChest(btn.dataset.chest)));
    screenEl.querySelectorAll(".chapter-extra-btn").forEach(btn => {
      btn.addEventListener("click", () => { const l = unitExtras.get(btn.dataset.unit); if (l) { cancelAdvance(); startLesson(l); } });
    });
    screenEl.querySelectorAll(".chapter-notes-btn:not(.chapter-extra-btn)").forEach(btn => {
      btn.addEventListener("click", () => showGuidebook(chapters[+btn.dataset.ch]));
    });
    setTab("path");
    _justCompletedId = null;
    document.body.dataset.level = level.id;
    setupUnitBar();
    const curNode = screenEl.querySelector(".path-node.current");
    void curNode;
    screenEl.querySelectorAll(".path-node").forEach(row => {
      row.addEventListener("click", () => {
        const lesson = flatLessons.find(l => l.id === row.dataset.lesson);
        if (!lesson) return;
        if (row.dataset.jump) offerJump("lesson", lesson);
        else startLesson(lesson);
      });
    });
    screenEl.querySelectorAll(".chapter-skip-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        const a = flatLessons.findIndex(l => l.id === btn.dataset.first);
        const b = flatLessons.findIndex(l => l.id === btn.dataset.last);
        if (a >= 0 && b >= a) offerJump("chapter", flatLessons[b], flatLessons.slice(a, b + 1));
      });
    });
    const jumpLevelBtn = document.getElementById("jumpLevelBtn");
    if (jumpLevelBtn) jumpLevelBtn.addEventListener("click", () => offerJump("level", levelLessons[levelLessons.length - 1], levelLessons));
  }

  // ---------- LESSON / REVIEW ----------
  function buildQueueItem(ex, gid, idx, sourceLesson) {
    return { ...ex, _idx: idx, _gid: gid, _sourceLesson: sourceLesson };
  }

  // Every sentence an exercise is "about" (its prompt, its native text, the
  // word-bank answer, the correct option). Exercises sharing any of these
  // drill the same sentence.
  function sentenceKeys(ex) {
    const keys = [];
    const add = s => { if (typeof s === "string" && s.trim()) keys.push(s.trim().toLowerCase()); };
    add(ex.prompt); add(ex.native);
    if (Array.isArray(ex.answer)) add(ex.answer.join(" ")); else add(ex.answer);
    if (ex.type === "multiple-choice" && ex.options) add(ex.options[ex.answerIndex]);
    return keys;
  }

  // Duolingo-style order: lessons are compiled sentence by sentence (MC,
  // build, listen for sentence 1, then sentence 2…), which played the same
  // sentence 3-4 times back to back. Group exercises by sentence, then deal
  // them out randomly so the same sentence never comes twice in a row. Within
  // a sentence the compiled order (recognise before produce) is kept.
  function spreadBySentence(items) {
    const parent = items.map((_, i) => i);
    const find = i => (parent[i] === i ? i : (parent[i] = find(parent[i])));
    const owner = new Map();
    items.forEach((it, i) => sentenceKeys(it).forEach(k => {
      if (owner.has(k)) parent[find(i)] = find(owner.get(k)); else owner.set(k, i);
    }));
    const groups = new Map();
    items.forEach((it, i) => {
      const g = find(i);
      if (!groups.has(g)) groups.set(g, []);
      groups.get(g).push(it);
    });
    const groupOf = new Map();
    groups.forEach((members, g) => members.forEach(it => groupOf.set(it, g)));
    // Deal a few times and keep the order with the fewest same-sentence neighbours
    // (a single deal can still end with one sentence's leftovers side by side).
    let best = null, bestAdj = Infinity;
    for (let attempt = 0; attempt < 8 && bestAdj > 0; attempt++) {
      const order = dealOnce(Array.from(groups.values()).map(g => g.slice()));
      let adj = 0;
      for (let i = 1; i < order.length; i++) if (groupOf.get(order[i]) === groupOf.get(order[i - 1])) adj++;
      if (adj < bestAdj) { best = order; bestAdj = adj; }
    }
    return best;
  }
  function dealOnce(left) {
    const out = [];
    let last = null;
    while (left.length) {
      // Prefer the biggest remaining groups (so they don't pile up at the
      // end), pick randomly among them, never the group just played.
      const choices = left.filter(g => g !== last || left.length === 1);
      const most = Math.max(...choices.map(g => g.length));
      const top = choices.filter(g => g.length >= most - 1);
      const g = top[Math.floor(Math.random() * top.length)];
      out.push(g.shift());
      last = g;
      if (!g.length) left.splice(left.indexOf(g), 1);
    }
    return out;
  }

  // A few quick review questions from lessons already finished, mixed in at
  // random spots, so every lesson also brings back earlier sentences.
  const LESSON_REVIEW_MIX = 3;
  const REVIEW_TYPES = new Set(["multiple-choice", "listening", "fill-blank"]);
  function lessonReviewItems(lesson) {
    const pool = revisionPool().filter(it => it.lesson.id !== lesson.id && REVIEW_TYPES.has(it.ex.type));
    if (!pool.length) return [];
    // due cards first, but shuffle the front of the queue so it's not the same 3 every time
    let picks;
    if (featureOn("wordSrs") && progress.wordSrs) {
      const scored = pool.map(it => ({ it, s: dueWordCount(targetLangText(it.ex)) })).filter(x => x.s > 0);
      picks = shuffled(scored.sort((a, b) => b.s - a.s).slice(0, 12)).map(x => x.it).slice(0, LESSON_REVIEW_MIX);
      if (picks.length < LESSON_REVIEW_MIX) picks = picks.concat(shuffled(srsOrderedPool(pool).slice(0, 24)).filter(it => !picks.includes(it)).slice(0, LESSON_REVIEW_MIX - picks.length));
    } else {
      picks = shuffled(srsOrderedPool(pool).slice(0, 24)).slice(0, LESSON_REVIEW_MIX);
    }
    if (featureOn("interleave")) {
      const stemOf2 = l => String(l.title || "").replace(/\s*\d+\s*$/, "");
      const older = pool.filter(it => stemOf2(it.lesson) !== stemOf2(lesson) && flatLessons.indexOf(it.lesson) < flatLessons.indexOf(lesson) && !picks.includes(it));
      picks = picks.concat(shuffled(older).slice(0, 2));
    }
    return picks.map((it, i) =>
      buildQueueItem(exerciseIndex.get(it.gid).exercise, it.gid, 100000 + i, it.lesson));
  }

  // MSA (Fusha) is the opposite on purpose: the learner wants each sentence
  // drilled several times in a row. Its lessons alternate between sentences
  // (each seen only 1-3 times, far apart), so regroup every sentence into a
  // block -- pick the meaning, hear it, build it, then its other exercises --
  // and generate the missing steps from the lesson's own sentence/translation
  // pairs (every MSA sentence has recorded audio).
  const REPEAT_COURSES = new Set(["arabic"]);
  const BLOCK_RANK = { "multiple-choice": 0, "listening": 1, "fill-blank": 2, "word-bank": 3, "listening-tap": 4 };
  function repeatBySentence(items, lesson) {
    const norm = s => (s || "").replace(/[.,،؟?!:؛"«»]/g, "").replace(/\s+/g, " ").trim();
    const sentences = new Map();
    const loose = [];
    const pairOf = ex => {
      const right = ex.options ? ex.options[ex.answerIndex] : null;
      if (ex.type === "multiple-choice") return ex.direction && ex.direction.endsWith("-en") ? [ex.prompt, right] : [right, ex.prompt];
      if (ex.type === "word-bank") return ex.direction && ex.direction.startsWith("en-") ? [ex.answer.join(" "), ex.prompt] : [ex.prompt, null];
      if (ex.type === "listening") return [ex.native, right];
      if (ex.type === "listening-tap" || ex.type === "fill-blank") return [ex.native, null];
      return [null, null];
    };
    items.forEach(it => {
      const [ar, en] = pairOf(it);
      if (!ar) { loose.push(it); return; }
      const k = norm(ar);
      if (!sentences.has(k)) sentences.set(k, { ar, en: null, exs: [] });
      const s = sentences.get(k);
      if (en && !s.en) s.en = en;
      if (it.type === "listening" || it.type === "listening-tap" || it.type === "fill-blank") s.ar = it.native; // the exact recorded text
      s.exs.push(it);
    });
    const enPool = Array.from(sentences.values()).map(s => s.en).filter(Boolean);
    let n = 0;
    const synth = ex => ({ ...buildQueueItem(ex, `${lesson.id}:rep-${n}`, 50000 + n++, lesson), _synthetic: true });
    const optionsFor = en => {
      const others = shuffled(enPool.filter(e => e !== en)).slice(0, 3);
      if (others.length < 3) return null;
      const options = shuffled(others.concat(en));
      return { options, answerIndex: options.indexOf(en) };
    };
    const out = [];
    sentences.forEach(s => {
      const have = new Set(s.exs.map(e => e.type));
      const block = s.exs.slice();
      if (s.en) {
        const o1 = optionsFor(s.en), o2 = optionsFor(s.en);
        if (!have.has("multiple-choice") && o1) block.push(synth({ type: "multiple-choice", direction: "ar-en", prompt: s.ar, ...o1 }));
        if (!have.has("listening") && o2) block.push(synth({ type: "listening", native: s.ar, ...o2 }));
        const words = s.ar.split(/\s+/).filter(Boolean);
        const wb = { type: "word-bank", direction: "en-ar", prompt: s.en, bank: shuffled(words), answer: words };
        if (!have.has("word-bank") && words.length > 1 && exerciseAllowed(wb)) block.push(synth(wb));
      }
      block.sort((a, b) => (BLOCK_RANK[a.type] ?? 9) - (BLOCK_RANK[b.type] ?? 9));
      out.push(...block);
    });
    return out.concat(loose);
  }

  function startLesson(lesson) {
    // _idx/gid keep each exercise's ORIGINAL position, so filtering out
    // word-order items never changes which exercise a gid / SRS card means.
    let queue = lessonWithoutWordOrder(
      lesson.exercises.map((ex, i) => buildQueueItem(ex, exGid(lesson, ex, i), i, lesson)).filter(item => !item.retired),
      item => item);
    // Reading lessons keep their questions in story order.
    if (!lesson.readingPassage && queue.length > 2) {
      // Optional practice: a short set, exercises never answered before first.
      if (lesson.optional) queue = shuffled(queue).sort((a, b) => (progress.srs[a._gid] ? 1 : 0) - (progress.srs[b._gid] ? 1 : 0)).slice(0, 15);
      const mixed = lesson.optional || lesson.kind === "checkpoint";
      queue = REPEAT_COURSES.has(activeCourseId) && !mixed ? repeatBySentence(queue, lesson) : spreadBySentence(queue);
      if (!mixed) lessonReviewItems(lesson).forEach(item => {
        const at = 2 + Math.floor(Math.random() * (queue.length - 1));
        queue.splice(at, 0, item);
      });
    }
    const fresh = !progress.completedLessons.includes(lesson.id) && !lesson.readingPassage && !lesson.optional && lesson.kind !== "checkpoint";
    const todayStr = new Date().toDateString();
    if (featureOn("warmup") && progress.warmupDate !== todayStr && !lesson.readingPassage) {
      const now = Date.now();
      const due = revisionPool().filter(it => REVIEW_TYPES.has(it.ex.type) && it.lesson.id !== lesson.id && (!progress.srs[it.gid] || progress.srs[it.gid].due <= now));
      if (due.length >= 5) {
        progress.warmupDate = todayStr;
        const warm = shuffled(srsOrderedPool(due).slice(0, 15)).slice(0, 5).map((it, i) => ({ ...buildQueueItem(exerciseIndex.get(it.gid).exercise, it.gid, 200000 + i, it.lesson), _warm: true }));
        queue = warm.concat(queue);
      }
    }
    session = {
      noticeTopic: noticeTopicFor(lesson),
      intro: fresh ? lessonPairs(lesson).slice(0, 4) : [],
      introIdx: 0,
      lesson,
      mode: "lesson",
      queue,
      total: queue.length,
      solved: new Set(),
      mistakes: 0,
      combo: 0,
      startedAt: Date.now(),
    };
    renderExercise();
  }

  // Missed exercises that a review session would actually play (respects
  // the word-order toggle).
  function reviewableMissed() {
    const gids = progress.missedBank.filter(gid => exerciseIndex.has(gid));
    return withoutWordOrder(gids, gid => exerciseIndex.get(gid).exercise);
  }

  // ---- Jump ahead (Duolingo-style test-out) ----
  // kind: "lesson" (unlock a locked lesson), "chapter" (skip a chapter) or
  // "level" (skip the whole level). Passing = at most 3 mistakes (3 drops of
  // ink); the 4th mistake ends the test. A pass marks every lesson of this
  // level up to the target (inclusive for chapter/level, exclusive for a
  // single lesson, which becomes the current one) as completed.
  const JUMP_INK = 3;
  function offerJump(kind, target, scope) {
    const old = document.getElementById("jumpSheet"); if (old) old.remove();
    const what = kind === "lesson" ? `Jump to lesson ${target.number}?` : kind === "chapter" ? "Skip this chapter?" : kind === "legendary" ? "Go Legendary?" : "Test out of the whole level?";
    const body = kind === "lesson"
      ? `Pass a short test on <b>${target.title}</b> to unlock it. Every lesson before it will count as done.`
      : kind === "chapter" ? `Pass a short test on this chapter's lessons and they'll all count as done.`
      : kind === "legendary" ? `A harder test on this whole chapter: 16 questions, no grammar notes, only 2 drops of ink. Pass it and the chapter's stars turn legendary purple.`
      : `A test drawn from every lesson in this level. Pass it and the whole level counts as done.`;
    const sheet = document.createElement("div");
    sheet.className = "jump-sheet"; sheet.id = "jumpSheet";
    sheet.innerHTML = `
      <div class="jump-card" role="dialog" aria-modal="true" aria-labelledby="jumpTitle">
        ${PATH_STAR.replace('class="path-star"', 'class="jump-star"')}
        <h3 id="jumpTitle">${what}</h3>
        <p>${body}</p>
        <p class="jump-rule">You have ${kind === "legendary" ? 2 : JUMP_INK} drops of ink: mistake number ${kind === "legendary" ? 3 : JUMP_INK + 1} ends the test.</p>
        <button class="btn btn-primary btn-block" id="jumpGo">Start test</button>
        <button class="btn btn-ghost btn-block" id="jumpCancel">Not now</button>
      </div>`;
    document.body.appendChild(sheet);
    const close = () => sheet.remove();
    sheet.addEventListener("click", e => { if (e.target === sheet) close(); });
    document.getElementById("jumpCancel").addEventListener("click", close);
    document.getElementById("jumpGo").addEventListener("click", () => { close(); startJumpTest(kind, target, scope || [target]); });
  }
  function startJumpTest(kind, target, scope) {
    const pool = [];
    scope.filter(l => !l.readingPassage).forEach(l => l.exercises.forEach((ex, i) => {
      if (!ex.retired && exerciseAllowed(ex) && ex.type !== "comprehension") pool.push(buildQueueItem(ex, exGid(l, ex, i), pool.length, l));
    }));
    if (!pool.length) return;
    const want = kind === "lesson" ? 10 : kind === "chapter" ? 14 : kind === "legendary" ? 16 : 18;
    let queue = spreadBySentence(shuffled(pool)).slice(0, want);
    queue = queue.map((q, i) => ({ ...q, _idx: i, _synthetic: true }));
    const level = flatLessons.filter(l => l.levelId === target.levelId);
    const upto = level.indexOf(target) + (kind === "lesson" ? 0 : 1);
    session = {
      lesson: { id: "__jump__", title: kind === "lesson" ? `Jump to lesson ${target.number}` : kind === "chapter" ? "Chapter test" : kind === "legendary" ? "Legendary challenge" : "Level test", titleNative: target.titleNative || "", levelId: target.levelId },
      mode: "jump",
      jumpKind: kind,
      legendKey: kind === "legendary" ? "leg:" + scope[0].id : null,
      noGrammar: kind === "legendary",
      jumpMark: kind === "legendary" ? [] : level.slice(0, Math.max(0, upto)).map(l => l.id),
      inkMax: kind === "legendary" ? 2 : JUMP_INK,
      queue,
      total: queue.length,
      solved: new Set(),
      mistakes: 0,
      combo: 0,
      startedAt: Date.now(),
    };
    renderExercise();
  }

  function startReview() {
    const gids = reviewableMissed();
    if (gids.length === 0) return;
    session = {
      lesson: { id: "__review__", title: "Review Session", titleNative: (course.uiStrings && course.uiStrings.review) || "" },
      mode: "mistakes",
      queue: gids.map((gid, i) => buildQueueItem(exerciseIndex.get(gid).exercise, gid, i, exerciseIndex.get(gid).lesson)),
      total: gids.length,
      solved: new Set(),
      mistakes: 0,
      combo: 0,
      startedAt: Date.now(),
    };
    renderExercise();
  }

  // Every exercise from already-completed lessons, available to draw from for
  // revision practice — used both to size the top-bar counter and to build
  // the shuffled subset a revision session actually plays.
  function revisionPool() {
    const completedLessons = flatLessons.filter(l => progress.completedLessons.includes(l.id));
    const pool = [];
    completedLessons.forEach(lesson => {
      lesson.exercises.forEach((ex, i) => { if (!ex.retired) pool.push({ gid: exGid(lesson, ex, i), lesson, ex }); });
    });
    return withoutWordOrder(pool, item => item.ex);
  }

  // Spaced-repetition ordering over the revision pool: items never reviewed
  // yet, or whose SM-2-style `due` date has passed, sort to the front
  // (most-overdue first); everything not yet due is shuffled behind them.
  // Practice always draws from this ordering, so the cards genuinely due
  // for review surface first instead of getting diluted into a uniform
  // random pick across every completed exercise.
  function srsOrderedPool(pool) {
    const now = Date.now();
    const due = [];
    const notDue = [];
    pool.forEach(item => {
      const s = progress.srs[item.gid];
      if (!s || s.due <= now) due.push(item); else notDue.push(item);
    });
    due.sort((a, b) => {
      const sa = progress.srs[a.gid], sb = progress.srs[b.gid];
      return (sa ? sa.due : 0) - (sb ? sb.due : 0);
    });
    return due.concat(shuffled(notDue));
  }

  // Pools every exercise from already-completed lessons and pulls a subset
  // prioritized by spaced-repetition due date (see srsOrderedPool) — cards
  // due for review come first, with not-yet-due cards shuffled in behind
  // them to fill out the session when fewer than REVISION_SIZE are due.
  function startRevision() {
    const pool = revisionPool();
    if (pool.length === 0) return;
    const ordered = srsOrderedPool(pool);
    const picked = ordered.slice(0, Math.min(REVISION_SIZE, ordered.length));
    session = {
      lesson: { id: "__revision__", title: "Practice", titleNative: (course.uiStrings && course.uiStrings.revision) || "" },
      mode: "revision",
      queue: picked.map((item, i) => buildQueueItem(exerciseIndex.get(item.gid).exercise, item.gid, i, item.lesson)),
      total: picked.length,
      solved: new Set(),
      mistakes: 0,
      combo: 0,
      startedAt: Date.now(),
    };
    renderExercise();
  }

  function currentExercise() {
    return session.queue[0];
  }

  // Ink instead of hearts: every lesson starts with a full inkwell of 5
  // drops and each mistake spends one. Running dry never locks you out
  // (wrong answers still come back around) -- ink left at the end is what
  // turns into bonus XP on the summary.
  const INK_DROPS = 5;
  function inkLeft() { return Math.max(0, ((session && session.inkMax) || INK_DROPS) - ((session && session.mistakes) || 0)); }
  function inkBadgeHtml() {
    const left = inkLeft();
    return `<span class="ink-badge ${left === 0 ? "dry" : ""}" title="Ink: each mistake spends a drop; ink left at the end becomes bonus XP"><svg viewBox="0 0 20 24" width="18" height="21" aria-hidden="true"><path d="M10 2c3 5 7 9 7 13a7 7 0 01-14 0c0-4 4-8 7-13z" fill="currentColor"/><path d="M7 15.5a3 3 0 002.6 3" fill="none" stroke="var(--paper-raised)" stroke-width="1.6" stroke-linecap="round"/></svg><b>${left}</b></span>`;
  }

  function renderLessonChrome(bodyHtml) {
    if (_passagePlaying) {
      _passageToken++;
      stopPassageAudio();
      _passagePlaying = false;
    }
    setTab("lesson");
    const pct = Math.round((session.solved.size / session.total) * 100);
    const combo = session.combo >= 2 ? `<span class="combo-badge">&times;${session.combo}</span>` : "";

    screenEl.innerHTML = `
      <div class="lesson-bar">
        <button class="exit-btn" id="exitBtn" aria-label="Exit lesson"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>
        <div class="progress-track"><div class="progress-fill" style="width:${pct}%"></div></div>
        ${combo}
        ${inkBadgeHtml()}
      </div>
      ${bodyHtml}
    `;
    const card = screenEl.querySelector(".card");
    if (card) card.classList.add("ex-slide-in");
    document.getElementById("exitBtn").addEventListener("click", () => {
      cancelAdvance();
      if (_passagePlaying) { _passageToken++; stopPassageAudio(); _passagePlaying = false; }
      session = null;
      renderHome();
    });
  }

  // The global 1-4 number-key shortcut (picks the Nth .options .option --
  // see wireGlobalUi's keydown handler) had no visible hint anywhere.
  // Hidden on touch-only devices via the same hover:hover+pointer:fine
  // gate Wird uses for its own arrow-key hint.
  function kbdHintHtml() {
    return `<div class="kbd-hint"><kbd>1</kbd><kbd>2</kbd><kbd>3</kbd><kbd>4</kbd> to pick &nbsp;&middot;&nbsp; <kbd>&crarr;</kbd> to continue</div>`;
  }
  function kicker(ex) {
    if (ex._warm) return "Warm-up · " + kickerBase(ex);
    return kickerBase(ex);
  }
  function kickerBase(ex) {
    if (ex.type === "word-bank") return `Build the sentence in ${course.languageName || course.title}`;
    if (ex.type === "comprehension") return "Reading comprehension";
    return "Select the correct translation";
  }

  function promptBlock(ex) {
    if (ex.type === "comprehension") {
      return `<p class="prompt-en">${ex.question}</p>`;
    }
    if (ex.direction === `${course.lang}-en` && ex.type !== "word-bank") {
      const toggle = ex.translit
        ? `<button class="translit-toggle" id="translitToggle">Show transliteration</button>
           <p class="translit hidden" id="translitText">${ex.translit}</p>`
        : ex.farsi
        ? `<button class="translit-toggle" id="translitToggle">Show in Farsi</button>
           <p class="translit translit-fa hidden" id="translitText" dir="rtl" lang="fa">${ex.farsi}</p>`
        : "";
      return `<p class="prompt-native" dir="${course.dir}" lang="${course.lang}">${tapWordsHtml(ex.prompt)}</p><p class="tap-hint">Tap a word for a hint</p>${toggle}`;
    }
    return `<p class="prompt-en">${ex.prompt}</p>`;
  }

  function wireTranslitToggle() {
    const btn = document.getElementById("translitToggle");
    if (!btn) return;
    btn.addEventListener("click", () => {
      const t = document.getElementById("translitText");
      t.classList.toggle("hidden");
      btn.textContent = t.classList.contains("hidden") ? "Show transliteration" : "Hide transliteration";
    });
  }

  function passagePanel() {
    const lesson = currentExercise()._sourceLesson || session.lesson;
    if (!lesson.readingPassage) return "";
    const rows = lesson.readingPassage.paragraphs.map((p, i) => `
      <div class="passage-line" data-line="${i}">
        ${p.sp ? `<span class="dialogue-speaker">${p.sp}</span>` : ""}
        <p class="passage-native" dir="${course.dir}" lang="${course.lang}">${p.native}</p>
        <p class="passage-en hidden">${p.en}</p>
      </div>
    `).join("");
    const context = lesson.readingPassage.context
      ? `<p class="context-note">${lesson.readingPassage.context}</p>` : "";
    return `
      <details class="passage-panel" open>
        <summary>${lesson.title}${lesson.titleNative ? ` <span class="ar">${lesson.titleNative}</span>` : ""}</summary>
        ${context}
        <div class="passage-controls">
          <button class="translit-toggle" id="passageToggle">Show English</button>
          <button class="passage-listen-btn" id="passageListenBtn" title="Listen to the passage" aria-label="Listen to the passage">${ICON_SPEAKER} Listen</button>
        </div>
        <p class="audio-diag hidden" id="passageAudioDiag"></p>
        ${rows}
      </details>
    `;
  }

  function wirePassageToggle() {
    const btn = document.getElementById("passageToggle");
    if (!btn) return;
    btn.addEventListener("click", () => {
      const lines = document.querySelectorAll(".passage-en");
      const hide = !lines[0].classList.contains("hidden");
      lines.forEach(l => l.classList.toggle("hidden", hide));
      btn.textContent = hide ? "Show English" : "Hide English";
    });
  }

  let _passagePlaying = false;
  let _passageToken = 0;
  // iOS/Safari's SpeechSynthesis can fire onend/onerror twice — or early —
  // for the same utterance, and calling speak() again while the previous
  // one is still technically "speaking" can silently cut it off. A plain
  // recursive onend->speak() chain is therefore not reliable for reading
  // several paragraphs in strict order: duplicate/early events double-
  // advance the index and paragraphs end up skipped or overlapping.
  // Fix: a session token invalidates any callback from a stopped/replaced
  // chain, a per-step "already advanced" guard absorbs duplicate end
  // events, and a small gap between utterances avoids WebKit's glitch
  // when speak() is called immediately from inside another onend.
  //
  // Playback itself goes through the shared speak() helper (used by every
  // other audio button in the app) rather than a hand-rolled
  // SpeechSynthesisUtterance: speak() already checks the bundled-audio
  // manifest before falling back to a browser voice, which matters a lot
  // here — Urdu/Dari/Uzbek/Turkmen/Pashto/Avar (and Tajik, permanently)
  // have no real browser voice on most devices, so a version that only
  // ever tried speechSynthesis would silently do nothing for every
  // paragraph on exactly the languages reading passages were being added
  // to. This bug pre-dated this change and affected Uzbek's existing
  // reading lessons the same way, invisibly, since nothing surfaced it.
  function wirePassageListen() {
    const btn = document.getElementById("passageListenBtn");
    if (!btn) return;
    const diagEl = document.getElementById("passageAudioDiag");
    const lesson = currentExercise()._sourceLesson || session.lesson;
    if (!lesson.readingPassage) return;
    const paragraphs = lesson.readingPassage.paragraphs;
    const lineEls = Array.from(document.querySelectorAll(".passage-line"));
    const textFor = p => (course.lang === "zh" && p.nativeHanzi) || p.native;
    btn.addEventListener("click", () => {
      if (_passagePlaying) {
        _passageToken++;
        stopPassageAudio();
        _passagePlaying = false;
        btn.innerHTML = `${ICON_SPEAKER} Listen`;
        lineEls.forEach(l => l.classList.remove("speaking"));
        return;
      }
      // One last synchronous re-scan in case the background poll gave up
      // before this particular device finished loading its voice list.
      if (!_preferredVoiceTarget) refreshVoices();
      const hasAnyAudio = paragraphs.some(p => _preferredVoiceTarget || manifestEntry(textFor(p)));
      if (!hasAnyAudio) { showAudioDiag(diagEl, "no-voice"); return; }
      if (!soundEnabled) return;
      if (diagEl) diagEl.classList.add("hidden");
      stopPassageAudio();
      _passagePlaying = true;
      btn.innerHTML = `${ICON_STOP} Stop`;
      const token = ++_passageToken;
      let i = 0;
      function step() {
        if (token !== _passageToken || i >= paragraphs.length) {
          if (token === _passageToken) { _passagePlaying = false; btn.innerHTML = `${ICON_SPEAKER} Listen`; }
          lineEls.forEach(l => l.classList.remove("speaking"));
          return;
        }
        lineEls.forEach(l => l.classList.remove("speaking"));
        if (lineEls[i]) lineEls[i].classList.add("speaking");
        const speakText = textFor(paragraphs[i]);
        let advanced = false;
        function advance() {
          if (advanced || token !== _passageToken) return;
          advanced = true;
          i++;
          setTimeout(step, 150);
        }
        speak(speakText, _preferredVoiceTarget, advance, SPEECH_RATE, err => {
          if (i === 0) showAudioDiag(diagEl, err || "unknown");
        });
      }
      step();
    });
  }

  function grammarPanel() {
    if (session && session.noGrammar) return "";
    if (session && session.noticeTopic && !session.noticeShown) return "";
    const lesson = currentExercise()._sourceLesson || session.lesson;
    const topic = lesson.topicId && course.grammarTopics[lesson.topicId];
    if (!topic) return "";
    return `
      <details class="grammar-panel">
        <summary>Grammar note <span class="ar">${(course.uiStrings && course.uiStrings.grammarNote) || ""}</span></summary>
        <h4>${topic.title}</h4>
        <p class="grammar-pattern">${topic.pattern}</p>
        <p class="grammar-explanation">${topic.explanation}</p>
        <div class="fact-box">
          <span class="fact-label">Did you know? <span class="ar">${(course.uiStrings && course.uiStrings.didYouKnow) || ""}</span></span>
          <p>${topic.fact}</p>
        </div>
        ${topic.dialogue && topic.dialogue.length ? `<button class="btn btn-ghost btn-small" id="dialogueBtn">View example dialogue</button>` : ""}
      </details>
    `;
  }

  function wireGrammarPanel() {
    const btn = document.getElementById("dialogueBtn");
    if (!btn) return;
    const lesson = currentExercise()._sourceLesson || session.lesson;
    const topic = course.grammarTopics[lesson.topicId];
    btn.addEventListener("click", () => showDialogue(topic));
  }

  // Before a new lesson's exercises: meet each new sentence once, with audio.
  function renderIntroCard() {
    const pr = session.intro[session.introIdx];
    const hasAudio = !!manifestEntry(pr.native) || !!resolveSpeech(false, pr.native, null);
    const listenFirst = featureOn("listenFirst") && hasAudio && !session.introRevealed;
    const canRec = featureOn("shadow") && hasAudio && !!(navigator.mediaDevices && window.MediaRecorder);
    renderLessonChrome(`
      <div class="card intro-card">
        <p class="q-kicker">${listenFirst ? "Listen first" : "New phrase"} ${session.introIdx + 1} of ${session.intro.length}</p>
        <button class="intro-say" id="introSay" aria-label="Play">${ICON_SPEAKER}</button>
        ${listenFirst ? `<p class="intro-hidden">Listen, then try to catch the words before you look.</p>
          <button class="btn btn-primary btn-block" id="introReveal">Show the text</button>` : `
        <p class="intro-native" dir="${course.dir}" lang="${course.lang}">${tapWordsHtml(pr.native)}</p>
        <p class="intro-en">${pr.en}</p>
        ${canRec ? `<button class="shadow-btn" id="shadowBtn" type="button"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3" fill="currentColor"/><path d="M5.5 11a6.5 6.5 0 0013 0M12 17.5V21" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span>Say it aloud</span></button><p class="shadow-note" id="shadowNote"></p>` : ""}
        <button class="btn btn-primary btn-block" id="introNext">${session.introIdx < session.intro.length - 1 ? "Next" : "Start the lesson"}</button>`}
        <button class="intro-skip" id="introSkip">Skip intro</button>
      </div>`);
    const say = () => { const sp = resolveSpeech(false, pr.native, null); if (sp) speak(sp.text, sp.voice); };
    if (!session.introRevealed || !featureOn("listenFirst")) say();
    document.getElementById("introSay").addEventListener("click", say);
    const rv = document.getElementById("introReveal");
    if (rv) rv.addEventListener("click", () => { session.introRevealed = true; renderIntroCard(); });
    const sb = document.getElementById("shadowBtn");
    if (sb) sb.addEventListener("click", () => recordShadow(sb, pr.native));
    const nx = document.getElementById("introNext");
    if (nx) nx.addEventListener("click", () => { session.introIdx++; session.introRevealed = false; renderExercise(); });
    document.getElementById("introSkip").addEventListener("click", () => { session.introIdx = session.intro.length; renderExercise(); });
  }

  function renderExercise() {
    if (session.intro && session.introIdx < session.intro.length) return renderIntroCard();
    if (session.mode === "placement" && (session.placementStop != null || session.queue.length === 0)) return renderPlacementResult();
    if (session.queue.length === 0 || session.jumpFailed) return renderSummary();

    if (session.noticeTopic && !session.noticeShown && session.solved.size >= 3) return renderNoticeCard();
    const ex = currentExercise();

    if (shouldType(ex)) return renderTyped(ex);
    if (ex.type === "multiple-choice" || ex.type === "comprehension") return renderMultipleChoice(ex);
    if (ex.type === "word-bank") return renderWordBank(ex);
    if (ex.type === "listening") return renderListening(ex);
    if (ex.type === "listening-tap") return renderListeningTap(ex);
    if (ex.type === "fill-blank") return renderFillBlank(ex);
    if (ex.type === "matching") return renderMatching(ex);
  }

  const PRAISE = ["Excellent!", "Well done!", "Beautiful!", "Exactly right!", "Masterful!", "Correct!"];
  function renderFeedback(correct, correctText, opts) {
    const delay = (opts && opts.delay) || (correct ? ADVANCE_DELAY_CORRECT : ADVANCE_DELAY_WRONG);
    const showSpeak = !!(opts && opts.spoken);
    const farsi = opts && opts.farsiHint;
    return `
      <div class="feedback ${correct ? "correct" : "incorrect"}" role="status">
        <span class="feedback-band" aria-hidden="true"></span>
        <span class="feedback-icon">${correct ? ICON_CHECK_BIG : ICON_X_BIG}</span>
        <div class="feedback-text">
          <div class="title">${correct ? PRAISE[Math.floor(Math.random() * PRAISE.length)] : "Not quite"}</div>
          ${correct ? "" : `<div class="detail">${correctText}${farsi ? `<span class="farsi-hint" dir="rtl" lang="fa">${farsi}</span>` : ""}</div>`}
          ${opts && opts.why ? `<div class="why">${opts.why}</div>` : ""}
        </div>
        ${showSpeak ? `<button class="speak-btn" id="feedbackSpeakBtn" title="Play pronunciation" aria-label="Play pronunciation">${ICON_SPEAKER}</button>` : ""}
        <div class="feedback-timer" style="animation-duration:${delay}ms"></div>
      </div>
    `;
  }
  function wireFeedbackReplay(spoken) {
    const btn = document.getElementById("feedbackSpeakBtn");
    if (btn) btn.addEventListener("click", () => speak(spoken.text, spoken.voice));
  }

  // Simplified SM-2: binary correct/incorrect in place of SM-2's 0-5 quality
  // score. A correct answer grows the interval (1 day -> 3 days -> interval
  // * ease from then on, ease nudged up slightly each time); a miss resets
  // the streak to a 1-day interval and nudges ease down, same as SM-2's
  // "reset repetitions on a failed recall" rule.
  function updateSrs(gid, correct) {
    if (!progress.srs) progress.srs = {};
    const prev = progress.srs[gid];
    const reps = prev ? prev.reps : 0;
    const ease = prev ? prev.ease : 2.5;
    let nextReps, nextEase, nextInterval;
    if (correct) {
      nextReps = reps + 1;
      nextEase = Math.min(3, ease + 0.1);
      nextInterval = nextReps === 1 ? 1 : nextReps === 2 ? 3 : Math.round((prev ? prev.interval : 1) * nextEase);
    } else {
      nextReps = 0;
      nextEase = Math.max(SRS_MIN_EASE, ease - 0.2);
      nextInterval = 1;
    }
    const today = new Date().toDateString();
    let days = prev && prev.days ? prev.days : 0, lastDay = prev && prev.lastDay ? prev.lastDay : "";
    if (correct && lastDay !== today) { days++; lastDay = today; }
    progress.srs[gid] = { reps: nextReps, ease: nextEase, interval: nextInterval, due: Date.now() + nextInterval * SRS_DAY_MS, days, lastDay };
  }

  function comboBurst(n) {
    const el = document.createElement("div");
    el.className = "combo-burst";
    el.innerHTML = `<span>&times;${n}</span><small>in a row!</small>`;
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 1400);
  }

  function afterAnswer(correct) {
    const ex = currentExercise();
    correct ? playCorrectSound() : playIncorrectSound();
    haptic(correct ? 12 : 35);
    // generated repeat steps (MSA) have no stored exercise behind them: keep them out of SRS / mistakes
    if (!ex._synthetic) updateSrs(ex._gid, correct);
    if (featureOn("wordSrs") && !ex._synthetic) updateWordSrs(ex, correct);
    recordStat(ex, correct);
    if (correct) {
      session.solved.add(ex._idx);
      session.combo++;
      session.maxCombo = Math.max(session.maxCombo || 0, session.combo);
      if (session.combo >= 5 && session.combo % 5 === 0) comboBurst(session.combo);
      session.queue.shift();
      harvestWords(ex);
      const pos = progress.missedBank.indexOf(ex._gid);
      if (pos !== -1) progress.missedBank.splice(pos, 1);
    } else {
      session.mistakes++;
      session.combo = 0;
      session.missedList = session.missedList || [];
      if (session.missedList.length < 8) {
        const corr = ex.options ? ex.options[ex.answerIndex] : Array.isArray(ex.answer) ? ex.answer.join(" ") : (ex.answer || ex.native || "");
        const ask = ex.question || ex.prompt || ex.native || "";
        if (!session.missedList.some(m => m.ask === ask)) session.missedList.push({ ask, corr, say: targetLangText(ex), gid: ex._gid, synthetic: !!ex._synthetic });
      }
      if (!ex._synthetic && !progress.missedBank.includes(ex._gid)) {
        progress.missedBank.push(ex._gid);
        if (progress.missedBank.length > MAX_MISSED) progress.missedBank.shift();
      }
      const [wrong] = session.queue.splice(0, 1);
      session.queue.push(wrong);
      const inkEl = document.querySelector(".ink-badge");
      if (inkEl) { inkEl.outerHTML = inkBadgeHtml(); const n = document.querySelector(".ink-badge"); if (n) n.classList.add("ink-drop"); }
      if (session.mode === "placement") {
        session.queue.pop();
        const lv = ex._placeLvl;
        session.placeMiss[lv] = (session.placeMiss[lv] || 0) + 1;
        if (session.placeMiss[lv] >= 2) session.placementStop = lv;
      }
      if (session.mode === "jump" && session.mistakes > session.inkMax) {
        session.jumpFailed = true;
      }
    }
    saveProgress();
    refreshTopStats();
  }

  // ---- multiple choice / comprehension ----
  const OPTION_LETTERS = ["A", "B", "C", "D", "E", "F"];
  function renderMultipleChoice(ex) {
    const options = ex.options.map((opt, i) =>
      `<button class="option" data-i="${i}"><span class="option-letter">${OPTION_LETTERS[i] || i + 1}</span><span class="option-text">${opt}</span></button>`
    ).join("");

    renderLessonChrome(`
      ${ex.type === "comprehension" ? "" : grammarPanel()}
      <div class="card">
        <p class="q-kicker">${kicker(ex)}</p>
        ${ex.type === "comprehension" ? passagePanel() : ""}
        ${promptBlock(ex)}
        <div class="options">${options}</div>
        ${kbdHintHtml()}
        <div id="feedbackSlot"></div>
      </div>
    `);
    wireTranslitToggle();
    wirePassageToggle();
    wirePassageListen();
    wireGrammarPanel();

    const optionEls = Array.from(screenEl.querySelectorAll(".option"));
    optionEls.forEach(btn => {
      btn.addEventListener("click", () => {
        optionEls.forEach(b => b.disabled = true);
        const i = Number(btn.dataset.i);
        const correct = i === ex.answerIndex;
        btn.classList.add(correct ? "correct" : "incorrect");
        if (!correct) optionEls[ex.answerIndex].classList.add("correct");

        afterAnswer(correct);
        const spokenText = targetLangText(ex);
        const spoken = spokenText ? resolveSpeech(false, spokenText, ex) : null;
        const fallback = correct ? ADVANCE_DELAY_CORRECT : ADVANCE_DELAY_WRONG;
        document.getElementById("feedbackSlot").innerHTML =
          renderFeedback(correct, `Correct answer: ${ex.options[ex.answerIndex]}`, { spoken, delay: visualDelay(correct, spoken) + (!correct && featureOn("why") ? 1500 : 0), farsiHint: ex.farsi, why: correct ? "" : explainChoice(ex, ex.options[i]) });
        if (spoken) wireFeedbackReplay(spoken);
        advanceAfterSpeech(spoken, fallback + (!correct && featureOn("why") ? 1500 : 0));
      });
    });
  }

  // ---- word bank ----
  // Pool tiles are rendered once in fixed positions and never reordered —
  // a tapped tile fades in place (space reserved) instead of the pool reflowing.
  // Arabic (and others) often allow more than one order; `alts` lists the other correct ones.
  function bankCorrect(ex, ws) {
    return [ex.answer, ...(ex.alts || [])].some(a => a.length === ws.length && a.every((w, i) => w === ws[i]));
  }

  function renderWordBank(ex) {
    const tiles = shuffled(ex.bank.map((word, i) => ({ id: i, word })));
    const placedOrder = [];
    let evalTimer = null;

    renderLessonChrome(`
      ${grammarPanel()}
      <div class="card">
        <p class="q-kicker">${kicker(ex)}</p>
        ${promptBlock(ex)}
        <div class="bank-target" id="bankTarget"></div>
        <div class="bank-pool" id="bankPool">
          ${tiles.map(t => `<button class="tile" data-id="${t.id}">${t.word}</button>`).join("")}
        </div>
        <button class="btn btn-primary btn-block check-btn" id="checkBtn" disabled>Check</button>
        <div id="feedbackSlot"></div>
      </div>
    `);
    wireTranslitToggle();
    wireGrammarPanel();

    const targetEl = document.getElementById("bankTarget");
    const poolEl = document.getElementById("bankPool");
    targetEl.setAttribute("dir", course.dir);
    poolEl.setAttribute("dir", course.dir);
    const poolTileEls = new Map();
    const checkBtn = document.getElementById("checkBtn");
    function syncCheck() {
      if (checkBtn) checkBtn.disabled = placedOrder.length === 0;
      // All the words in the right order: no need to press Check.
      const ws = placedOrder.map(id => tiles.find(t => t.id === id).word);
      if (checkBtn && ws.length === ex.answer.length && bankCorrect(ex, ws)) {
        checkBtn.disabled = true;
        setTimeout(() => { if (document.body.contains(checkBtn)) { checkBtn.remove(); evaluate(); } }, 250);
      }
    }
    if (checkBtn) checkBtn.addEventListener("click", () => {
      if (checkBtn.disabled) return;
      checkBtn.remove();
      evaluate();
    });

    poolEl.querySelectorAll(".tile").forEach(btn => {
      const id = Number(btn.dataset.id);
      poolTileEls.set(id, btn);
      btn.addEventListener("click", () => placeTile(id));
    });

    function placeTile(id) {
      const poolBtn = poolTileEls.get(id);
      if (poolBtn.disabled || poolBtn.classList.contains("tile-used")) return;
      poolBtn.classList.add("tile-used");
      placedOrder.push(id);

      const targetBtn = document.createElement("button");
      targetBtn.className = "tile placed tile-pop";
      targetBtn.dataset.id = id;
      targetBtn.textContent = tiles.find(t => t.id === id).word;
      targetBtn.addEventListener("click", () => removeTile(id, targetBtn));
      targetEl.appendChild(targetBtn);

      syncCheck();
    }

    function removeTile(id, targetBtn) {
      if (targetBtn.disabled) return;
      if (evalTimer) { clearTimeout(evalTimer); evalTimer = null; }
      const idx = placedOrder.indexOf(id);
      if (idx === -1) return;
      placedOrder.splice(idx, 1);
      syncCheck();
      targetBtn.classList.add("tile-remove");
      targetBtn.addEventListener("animationend", () => targetBtn.remove(), { once: true });
      poolTileEls.get(id).classList.remove("tile-used");
    }

    function evaluate() {
      const words = placedOrder.map(id => tiles.find(t => t.id === id).word);
      const correct = bankCorrect(ex, words);
      poolTileEls.forEach(b => b.disabled = true);
      targetEl.querySelectorAll(".tile").forEach(b => b.disabled = true);

      afterAnswer(correct);
      const spokenText = targetLangText(ex);
      const spoken = spokenText ? resolveSpeech(false, spokenText, ex) : null;
      const fallback = correct ? ADVANCE_DELAY_CORRECT : ADVANCE_DELAY_WRONG;
      document.getElementById("feedbackSlot").innerHTML =
        renderFeedback(correct, `Correct order: ${ex.answer.join(" ")}`, { spoken, delay: visualDelay(correct, spoken) + (!correct && featureOn("why") ? 1500 : 0), farsiHint: ex.farsi, why: correct ? "" : explainOrder(words, ex.answer) });
      if (spoken) wireFeedbackReplay(spoken);
      advanceAfterSpeech(spoken, fallback + (!correct && featureOn("why") ? 1500 : 0));
    }
  }

  // ---- listening ----
  // A shared audio "stage": a big play button with pulsing rings that
  // animate only while the TTS is actually speaking (driven by speak()'s
  // real onEnd callback, not a fixed timer), plus a slow-motion (turtle)
  // replay for catching words you missed the first time.
  function audioStageHtml(big) {
    return `
      <div class="audio-stage${big ? " audio-stage-lg" : ""}">
        <button class="listen-play-btn" id="listenPlayBtn" type="button" aria-label="Listen">
          <span class="audio-rings"><span></span><span></span><span></span></span>
          <span class="audio-icon">${ICON_SPEAKER}</span>
        </button>
        <button class="listen-slow-btn" id="listenSlowBtn" type="button" title="Slow" aria-label="Listen slowly">${ICON_SLOW}</button>
      </div>
      <p class="audio-diag hidden" id="audioDiag"></p>
    `;
  }
  // Human-readable, actionable message per failure mode, so a device with
  // broken TTS shows something explainable instead of a button that just
  // silently does nothing.
  function audioDiagMessage(kind) {
    if (kind === "no-voice") {
      return "No Arabic voice found on this device. On Android: Settings → System → Languages & input → Text-to-speech output → (gear icon) → Install voice data → Arabic. Then reload this page.";
    }
    if (kind === "silent-timeout") {
      return "Nothing played. Your device lists an Arabic voice but its Text-to-Speech engine may not actually have the voice data installed — check Settings → Text-to-speech output → Install voice data.";
    }
    return `Playback error (${kind}). Try reloading the page, or check your phone's Text-to-Speech settings.`;
  }
  function showAudioDiag(el, kind) {
    if (!el) return;
    el.textContent = audioDiagMessage(kind);
    el.classList.remove("hidden");
  }
  function wireAudioStage(text) {
    const stage = document.querySelector(".audio-stage");
    const playBtn = document.getElementById("listenPlayBtn");
    const slowBtn = document.getElementById("listenSlowBtn");
    const diagEl = document.getElementById("audioDiag");
    function play(rate) {
      // One last synchronous re-scan in case the background poll gave up
      // before this particular device finished loading its voice list.
      if (!_preferredVoiceTarget) refreshVoices();
      // Bundled audio (Uzbek) is speakable even with no browser voice at
      // all -- speak() checks the manifest before it ever looks at the
      // voice argument, so only bail out here if neither exists.
      if (!_preferredVoiceTarget && !manifestEntry(text)) { showAudioDiag(diagEl, "no-voice"); return; }
      if (diagEl) diagEl.classList.add("hidden");
      stage.classList.add("playing");
      speak(text, _preferredVoiceTarget, () => stage.classList.remove("playing"), rate,
        kind => showAudioDiag(diagEl, kind));
    }
    playBtn.addEventListener("click", () => play());
    slowBtn.addEventListener("click", () => play(SPEECH_RATE_SLOW));
    return play;
  }

  // Plays the target-language sentence and asks the learner to pick its
  // English meaning — multiple-choice rather than free-text, since typing
  // Arabic/Tajik script accurately isn't a reasonable ask for most learners.
  function renderListening(ex) {
    renderLessonChrome(`
      ${grammarPanel()}
      <div class="card">
        <p class="q-kicker">Listen and choose the meaning</p>
        ${audioStageHtml(true)}
        <button class="translit-toggle" id="listenRevealToggle">Show text</button>
        <p class="translit hidden" id="listenRevealText" dir="${course.dir}" lang="${course.lang}">${ex.native}</p>
        <div class="options">
          ${ex.options.map((opt, i) => `<button class="option" data-i="${i}">${opt}</button>`).join("")}
        </div>
        ${kbdHintHtml()}
        <div id="feedbackSlot"></div>
      </div>
    `);
    wireGrammarPanel();
    // Deliberately no autoplay: audio.play()/speechSynthesis.speak() called
    // from a setTimeout (i.e. outside the click that rendered this screen)
    // has no user gesture behind it, which iOS Safari in particular will
    // often silently refuse -- exactly the kind of "audio just doesn't
    // work" failure this app kept running into. The big audio-stage play
    // button is the real, reliable entry point; tapping it always works.
    wireAudioStage(hanziIfChinese(ex.native, ex.nativeHanzi));
    const revealToggle = document.getElementById("listenRevealToggle");
    revealToggle.addEventListener("click", () => {
      const t = document.getElementById("listenRevealText");
      t.classList.toggle("hidden");
      revealToggle.textContent = t.classList.contains("hidden") ? "Show text" : "Hide text";
    });

    const optionEls = Array.from(screenEl.querySelectorAll(".option"));
    optionEls.forEach(btn => {
      btn.addEventListener("click", () => {
        optionEls.forEach(b => b.disabled = true);
        const i = Number(btn.dataset.i);
        const correct = i === ex.answerIndex;
        btn.classList.add(correct ? "correct" : "incorrect");
        if (!correct) optionEls[ex.answerIndex].classList.add("correct");
        afterAnswer(correct);
        const fallback = correct ? ADVANCE_DELAY_CORRECT : ADVANCE_DELAY_WRONG;
        document.getElementById("feedbackSlot").innerHTML =
          renderFeedback(correct, `Correct answer: ${ex.options[ex.answerIndex]}`, { delay: fallback });
        scheduleAdvance(fallback);
      });
    });
  }

  // Hear the target-language sentence, then tap its own words (in the
  // target script) back into order — no text shown upfront. Unlike free
  // typing, tapping pre-existing tiles doesn't demand producing Arabic
  // script from scratch, just recognizing and sequencing what was heard.
  function renderListeningTap(ex) {
    const bank = shuffled(ex.answer.map((word, i) => ({ id: i, word })));
    const placedOrder = [];
    let evalTimer = null;

    renderLessonChrome(`
      ${grammarPanel()}
      <div class="card">
        <p class="q-kicker">Listen and tap the words in order</p>
        ${audioStageHtml(false)}
        <div class="bank-target" id="bankTarget"></div>
        <div class="bank-pool" id="bankPool">
          ${bank.map(t => `<button class="tile" data-id="${t.id}">${t.word}</button>`).join("")}
        </div>
        <button class="btn btn-primary btn-block check-btn" id="checkBtn" disabled>Check</button>
        <div id="feedbackSlot"></div>
      </div>
    `);
    wireGrammarPanel();
    // No autoplay here either -- see the matching note in renderListening().
    wireAudioStage(hanziIfChinese(ex.native, ex.nativeHanzi));

    const targetEl = document.getElementById("bankTarget");
    const poolEl = document.getElementById("bankPool");
    targetEl.setAttribute("dir", course.dir);
    poolEl.setAttribute("dir", course.dir);
    const poolTileEls = new Map();
    const checkBtn = document.getElementById("checkBtn");
    function syncCheck() {
      if (checkBtn) checkBtn.disabled = placedOrder.length === 0;
      // All the words in the right order: no need to press Check.
      const ws = placedOrder.map(id => bank.find(t => t.id === id).word);
      if (checkBtn && ws.length === ex.answer.length && bankCorrect(ex, ws)) {
        checkBtn.disabled = true;
        setTimeout(() => { if (document.body.contains(checkBtn)) { checkBtn.remove(); evaluate(); } }, 250);
      }
    }
    if (checkBtn) checkBtn.addEventListener("click", () => {
      if (checkBtn.disabled) return;
      checkBtn.remove();
      evaluate();
    });

    poolEl.querySelectorAll(".tile").forEach(btn => {
      const id = Number(btn.dataset.id);
      poolTileEls.set(id, btn);
      btn.addEventListener("click", () => placeTile(id));
    });

    function placeTile(id) {
      const poolBtn = poolTileEls.get(id);
      if (poolBtn.disabled || poolBtn.classList.contains("tile-used")) return;
      poolBtn.classList.add("tile-used");
      placedOrder.push(id);

      const targetBtn = document.createElement("button");
      targetBtn.className = "tile placed tile-pop";
      targetBtn.dataset.id = id;
      targetBtn.textContent = bank.find(t => t.id === id).word;
      targetBtn.addEventListener("click", () => removeTile(id, targetBtn));
      targetEl.appendChild(targetBtn);

      syncCheck();
    }

    function removeTile(id, targetBtn) {
      if (targetBtn.disabled) return;
      if (evalTimer) { clearTimeout(evalTimer); evalTimer = null; }
      const idx = placedOrder.indexOf(id);
      if (idx === -1) return;
      placedOrder.splice(idx, 1);
      syncCheck();
      targetBtn.classList.add("tile-remove");
      targetBtn.addEventListener("animationend", () => targetBtn.remove(), { once: true });
      poolTileEls.get(id).classList.remove("tile-used");
    }

    function evaluate() {
      const words = placedOrder.map(id => bank.find(t => t.id === id).word);
      const correct = bankCorrect(ex, words);
      poolTileEls.forEach(b => b.disabled = true);
      targetEl.querySelectorAll(".tile").forEach(b => b.disabled = true);
      afterAnswer(correct);
      const fallback = correct ? ADVANCE_DELAY_CORRECT : ADVANCE_DELAY_WRONG;
      document.getElementById("feedbackSlot").innerHTML =
        renderFeedback(correct, `Correct order: ${ex.answer.join(" ")}`, { delay: fallback });
      scheduleAdvance(fallback);
    }
  }

  // ---- fill in the blank ----
  // Blanks stay on the English side even for the Arabic/Tajik courses —
  // blanking a single word out of vocalized Arabic/Tajik script reliably
  // is much harder to get right mechanically than English, and the native
  // sentence is still shown in full for context.
  function renderFillBlank(ex) {
    const options = shuffled(ex.options.slice());
    renderLessonChrome(`
      ${grammarPanel()}
      <div class="card">
        <p class="q-kicker">Fill in the blank</p>
        <p class="prompt-native" dir="${course.dir}" lang="${course.lang}">${ex.native}</p>
        <div class="fill-blank-sentence">${ex.blankedEn}</div>
        <div class="options">
          ${options.map(opt => `<button class="option" data-word="${opt}">${opt}</button>`).join("")}
        </div>
        ${kbdHintHtml()}
        <div id="feedbackSlot"></div>
      </div>
    `);
    wireGrammarPanel();
    const optionEls = Array.from(screenEl.querySelectorAll(".option"));
    optionEls.forEach(btn => {
      btn.addEventListener("click", () => {
        optionEls.forEach(b => b.disabled = true);
        const correct = btn.dataset.word === ex.answer;
        btn.classList.add(correct ? "correct" : "incorrect");
        if (!correct) optionEls.find(b => b.dataset.word === ex.answer).classList.add("correct");
        afterAnswer(correct);
        const fallback = correct ? ADVANCE_DELAY_CORRECT : ADVANCE_DELAY_WRONG;
        document.getElementById("feedbackSlot").innerHTML =
          renderFeedback(correct, `Correct answer: ${ex.answer}`, { delay: fallback });
        scheduleAdvance(fallback);
      });
    });
  }

  // ---- matching pairs ----
  function renderMatching(ex) {
    const leftOrder = shuffled(ex.pairs.map((p, i) => i));
    const rightOrder = shuffled(ex.pairs.map((p, i) => i));
    renderLessonChrome(`
      <div class="card">
        <p class="q-kicker">Match the pairs</p>
        <div class="matching-grid">
          <div class="matching-col" id="matchLeft" dir="${course.dir}">
            ${leftOrder.map(i => `<button class="match-card" data-i="${i}" data-side="native" lang="${course.lang}">${ex.pairs[i].native}</button>`).join("")}
          </div>
          <div class="matching-col" id="matchRight">
            ${rightOrder.map(i => `<button class="match-card" data-i="${i}" data-side="en">${ex.pairs[i].en}</button>`).join("")}
          </div>
        </div>
      </div>
    `);
    let selectedLeft = null, selectedRight = null, matchedCount = 0, mistakes = 0;
    const total = ex.pairs.length;
    function tryMatch() {
      if (selectedLeft === null || selectedRight === null) return;
      const leftBtn = document.querySelector(`.match-card[data-side="native"][data-i="${selectedLeft}"]`);
      const rightBtn = document.querySelector(`.match-card[data-side="en"][data-i="${selectedRight}"]`);
      if (selectedLeft === selectedRight) {
        leftBtn.classList.add("matched");
        rightBtn.classList.add("matched");
        leftBtn.disabled = true;
        rightBtn.disabled = true;
        matchedCount++;
        if (matchedCount === total) {
          const correct = mistakes === 0;
          afterAnswer(correct);
          screenEl.insertAdjacentHTML("beforeend", renderFeedback(correct, "All pairs matched", { delay: correct ? ADVANCE_DELAY_CORRECT : ADVANCE_DELAY_WRONG }));
          scheduleAdvance(correct ? ADVANCE_DELAY_CORRECT : ADVANCE_DELAY_WRONG);
        }
      } else {
        mistakes++;
        [leftBtn, rightBtn].forEach(b => { b.classList.add("mismatch"); setTimeout(() => b.classList.remove("mismatch"), 350); });
      }
      selectedLeft = null; selectedRight = null;
      document.querySelectorAll(".match-card.selected").forEach(b => b.classList.remove("selected"));
    }
    document.querySelectorAll('.match-card[data-side="native"]').forEach(btn => {
      btn.addEventListener("click", () => {
        document.querySelectorAll('.match-card[data-side="native"]').forEach(b => b.classList.remove("selected"));
        btn.classList.add("selected");
        selectedLeft = Number(btn.dataset.i);
        tryMatch();
      });
    });
    document.querySelectorAll('.match-card[data-side="en"]').forEach(btn => {
      btn.addEventListener("click", () => {
        document.querySelectorAll('.match-card[data-side="en"]').forEach(b => b.classList.remove("selected"));
        btn.classList.add("selected");
        selectedRight = Number(btn.dataset.i);
        tryMatch();
      });
    });
  }

  // ---------- SUMMARY / FAIL ----------
  let _justCompletedId = null;
  function renderSummary() {
    const perfect = session.mistakes === 0;
    const inkBonus = session.mode === "lesson" ? inkLeft() : (perfect ? 5 : 0);
    const jumpPassed = session.mode === "jump" && !session.jumpFailed;
    const xpEarned = (session.mode === "jump" ? (jumpPassed ? 20 : 0) : 10 + inkBonus) * xpMult();
    const answered = session.solved.size + session.mistakes;
    const accuracy = answered ? Math.round((session.solved.size / answered) * 100) : 100;
    const secs = session.startedAt ? Math.round((Date.now() - session.startedAt) / 1000) : 0;
    const timeText = `${Math.floor(secs / 60)}:${String(secs % 60).padStart(2, "0")}`;
    // XP/streak/completedLessons are awarded as a side effect of
    // rendering, not from a single guarded call site -- renderExercise()
    // reaches this function every time its queue is empty, and while every
    // path that could plausibly call it twice for the same session (the
    // Enter-key skip-advance shortcut in particular) already appears
    // self-guarded by advanceTimer's own truthiness check, this flag makes
    // double-awarding structurally impossible regardless, rather than
    // relying on every future code path continuing to get that guard
    // right on its own.
    let justCompletedLevelId = null;
    let sealEarned = null;
    if (!session.summarized && session.mode === "lesson" && session.mistakes === 0) {
      progress.perfectLessons = progress.perfectLessons || [];
      if (!progress.perfectLessons.includes(session.lesson.id)) progress.perfectLessons.push(session.lesson.id);
    }
    if (!session.summarized) {
      session.summarized = true;
      progress.xp += xpEarned;
      addDayXp(xpEarned);
      bumpQuests({
        lessons: session.mode === "lesson" ? 1 : 0,
        xp: xpEarned,
        perfect: session.mode === "lesson" && session.mistakes === 0 ? 1 : 0,
        reviews: session.mode === "mistakes" || session.mode === "revision" ? 1 : 0,
        combo: session.maxCombo || 0,
      });
      if (jumpPassed && session.legendKey) {
        progress.legendary = progress.legendary || [];
        if (!progress.legendary.includes(session.legendKey)) progress.legendary.push(session.legendKey);
      }
      if (jumpPassed) {
        session.jumpMark.forEach(id => { if (!progress.completedLessons.includes(id)) progress.completedLessons.push(id); });
        justCompletedLevelId = checkLevelComplete(session.lesson.levelId);
      }
      if (session.mode === "lesson" && !progress.completedLessons.includes(session.lesson.id)) {
        progress.completedLessons.push(session.lesson.id);
        justCompletedLevelId = checkLevelComplete(session.lesson.levelId);
        sealEarned = chapterJustSealed(session.lesson);
        _justCompletedId = session.lesson.id;
      }
      updateStreakOnCompletion();
      refreshTopStats();
    }

    const summaryTitle = session.mode === "jump"
      ? (jumpPassed ? (session.jumpKind === "lesson" ? "Jumped ahead!" : session.jumpKind === "chapter" ? "Chapter skipped!" : session.jumpKind === "legendary" ? "Legendary!" : "Level complete!") : "Not this time")
      : perfect
      ? "Perfect run"
      : session.mode === "mistakes" ? "Review complete"
      : session.mode === "revision" ? "Revision complete"
      : "Lesson complete";

    screenEl.innerHTML = `
      <div class="summary">
        <svg class="medal" viewBox="0 0 120 120" aria-hidden="true"><g class="medal-spin" fill="var(--gold-wash)" stroke="var(--gold)" stroke-width="1.2"><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(0.0 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(22.5 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(45.0 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(67.5 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(90.0 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(112.5 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(135.0 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(157.5 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(180.0 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(202.5 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(225.0 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(247.5 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(270.0 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(292.5 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(315.0 60 60)"/><ellipse cx="60" cy="22" rx="8" ry="20" transform="rotate(337.5 60 60)"/></g><circle cx="60" cy="60" r="40" fill="var(--gold)"/><polygon points="60.00,23.00 70.84,33.84 86.16,33.84 86.16,49.16 97.00,60.00 86.16,70.84 86.16,86.16 70.84,86.16 60.00,97.00 49.16,86.16 33.84,86.16 33.84,70.84 23.00,60.00 33.84,49.16 33.84,33.84 49.16,33.84" fill="var(--paper-raised)" stroke="var(--gold-bright)" stroke-width="1.5"/><circle cx="60" cy="60" r="17" fill="none" stroke="var(--gold)" stroke-width="1.5"/><polygon points="60.00,48.00 63.51,51.51 68.49,51.51 68.49,56.49 72.00,60.00 68.49,63.51 68.49,68.49 63.51,68.49 60.00,72.00 56.49,68.49 51.51,68.49 51.51,63.51 48.00,60.00 51.51,56.49 51.51,51.51 56.49,51.51" fill="var(--gold)"/><circle cx="60" cy="60" r="3.2" fill="var(--paper-raised)"/></svg>
        <h2>${summaryTitle}</h2>
        <p>${session.lesson.title}${session.lesson.titleNative ? ` &middot; ${session.lesson.titleNative}` : ""}</p>
        <div class="summary-cards">
          <div class="summary-card gold"><span class="lbl">${xpMult() > 1 ? "XP · 2×" : "XP"}</span><span class="num">+<b data-count="${xpEarned}">0</b></span></div>
          <div class="summary-card teal"><span class="lbl">Accuracy</span><span class="num"><b data-count="${accuracy}">0</b>%</span></div>
          <div class="summary-card ink"><span class="lbl">Time</span><span class="num">${timeText}</span></div>
        </div>
        ${session.mode === "jump" ? `<p class="summary-ink">${jumpPassed ? `${session.jumpMark.length} lesson${session.jumpMark.length === 1 ? "" : "s"} marked as done` : "The ink ran dry — keep practising and try again any time."}</p>` : ""}
        ${(session.missedList || []).length ? `
          <details class="summary-mistakes">
            <summary>Review your mistakes (${session.missedList.length})</summary>
            <button class="btn btn-block recap-practice" id="recapPractice">Practice these now</button>
            ${session.missedList.map((m, i) => `<div class="sm-row"><button class="sm-say" data-i="${i}" aria-label="Play">${ICON_SPEAKER}</button><div><span class="sm-ask" dir="auto">${m.ask}</span><span class="sm-corr" dir="auto">${m.corr}</span></div></div>`).join("")}
          </details>` : ""}
        ${sealEarned ? `<div class="summary-seal">${PATH_SEAL}<div><b>Chapter seal earned</b><span>${sealEarned} — every lesson complete</span></div></div>` : ""}
        ${inkBonus && session.mode === "lesson" ? `<p class="summary-ink">+${inkBonus} XP for ink left in the well</p>` : ""}
        <div class="summary-lamp">
          <span class="summary-lamp-icon">${ICON_FLAME}</span>
          <div><b>${progress.streak}-day streak</b><span>${todayXp() >= dailyGoal() ? "You reached today's goal" : `${Math.max(0, dailyGoal() - todayXp())} XP to today's goal`}</span></div>
        </div>
        <button class="btn btn-primary" id="continueHome">Continue</button>
      </div>
    `;
    animateCountUps(screenEl);
    if (!sealEarned && !(session.mode === "jump" && jumpPassed)) setTimeout(playFinishSound, 150);
    const missed = session.missedList || [];
    const rp = document.getElementById("recapPractice");
    if (rp) rp.addEventListener("click", () => {
      const items = missed.filter(m => m.gid && exerciseIndex.get(m.gid));
      if (!items.length) return;
      cancelAdvance();
      session = {
        lesson: { id: "__revision__", title: "Mistake drill", titleNative: "" },
        mode: "mistakes",
        queue: items.map((m, i) => { const e = exerciseIndex.get(m.gid); return buildQueueItem(e.exercise, m.gid, i, e.lesson); }),
        total: items.length, solved: new Set(), mistakes: 0, combo: 0, startedAt: Date.now(),
      };
      renderExercise();
    });
    screenEl.querySelectorAll(".sm-say").forEach(b => b.addEventListener("click", () => {
      const m = missed[+b.dataset.i]; if (!m || !m.say) return; const sp = resolveSpeech(false, m.say, null); if (sp) speak(sp.text, sp.voice);
    }));
    document.getElementById("continueHome").addEventListener("click", () => {
      session = null;
      renderHome();
    });
    if (sealEarned || jumpPassed) playSealSound();
    if (justCompletedLevelId) showLevelCompleteCelebration(justCompletedLevelId);
  }

  // Fires once the first time every lesson in a level is completed (never
  // again for that level -- see progress.celebratedLevels below). Returns
  // the level's id if this lesson was genuinely the one that finished it,
  // so the caller can show the celebration overlay -- or null otherwise,
  // covering both "this level was already complete/celebrated" and "this
  // lesson wasn't the last one needed".
  // The chapter (consecutive lessons sharing a title stem, as drawn on the
  // path) that this lesson just finished, or null.
  function chapterJustSealed(lesson) {
    if (!lesson) return null;
    if (lesson.unit) {
      const u = flatLessons.filter(l => l.unit === lesson.unit);
      return course.units && course.units[lesson.unit] && u.every(l => progress.completedLessons.includes(l.id)) ? course.units[lesson.unit].title : null;
    }
    if (lesson.readingPassage) return null;
    const stemOf = s => (s || "").replace(/\s*\d+\s*$/, "").trim();
    const stem = stemOf(lesson.title);
    const lv = flatLessons.filter(l => l.levelId === lesson.levelId);
    const i = lv.indexOf(lesson);
    if (i < 0) return null;
    let a = i, b = i;
    while (a > 0 && !lv[a - 1].readingPassage && stemOf(lv[a - 1].title) === stem) a--;
    while (b < lv.length - 1 && !lv[b + 1].readingPassage && stemOf(lv[b + 1].title) === stem) b++;
    const ch = lv.slice(a, b + 1);
    return ch.length > 1 && ch.every(l => progress.completedLessons.includes(l.id)) ? stem : null;
  }

  function checkLevelComplete(levelId) {
    if (!levelId) return null;
    progress.celebratedLevels = progress.celebratedLevels || [];
    if (progress.celebratedLevels.includes(levelId)) return null;
    const levelLessons = flatLessons.filter(l => l.levelId === levelId);
    if (!levelLessons.length) return null;
    if (!levelLessons.every(l => progress.completedLessons.includes(l.id))) return null;
    progress.celebratedLevels.push(levelId);
    return levelId;
  }

  // Same one-shot canvas confetti approach as Wird's achievement overlay
  // (this app's sibling, same zero-dependency/no-build-step philosophy) --
  // ported rather than shared since the two apps don't share any code.
  function fireConfetti() {
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const canvas = document.createElement("canvas");
    canvas.className = "confetti-canvas";
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    document.body.appendChild(canvas);
    const ctx = canvas.getContext("2d");
    if (!ctx) { canvas.remove(); return; }
    const colors = ["#a67812", "#d6a33a", "#1f4a7c", "#13756c", "#5fcbbb", "#a3392b"];
    const particles = Array.from({ length: 70 }, () => ({
      x: canvas.width / 2 + (Math.random() - 0.5) * 140,
      y: canvas.height * 0.32 + (Math.random() - 0.5) * 40,
      vx: (Math.random() - 0.5) * 9,
      vy: -Math.random() * 9 - 4,
      size: 4 + Math.random() * 4,
      color: colors[Math.floor(Math.random() * colors.length)],
      rot: Math.random() * Math.PI * 2,
      vrot: (Math.random() - 0.5) * 0.3,
    }));
    const gravity = 0.28;
    const duration = 1700;
    const start = performance.now();
    function frame(now) {
      const elapsed = now - start;
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      particles.forEach(p => {
        p.vy += gravity;
        p.x += p.vx;
        p.y += p.vy;
        p.rot += p.vrot;
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate(p.rot);
        ctx.fillStyle = p.color;
        ctx.globalAlpha = Math.max(0, 1 - elapsed / duration);
        ctx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size * 0.6);
        ctx.restore();
      });
      if (elapsed < duration) requestAnimationFrame(frame);
      else canvas.remove();
    }
    requestAnimationFrame(frame);
  }

  function showLevelCompleteCelebration(levelId) {
    const level = course.levels.find(lv => lv.id === levelId);
    if (!level) return;
    const modal = document.getElementById("levelCompleteModal");
    if (!modal) return;
    const levelLessons = flatLessons.filter(l => l.levelId === levelId);
    document.getElementById("levelCompleteBadge").textContent = level.cefr;
    document.getElementById("levelCompleteTitle").textContent = "Level Complete";
    document.getElementById("levelCompleteSub").textContent =
      `${level.label}${level.labelNative ? ` · ${level.labelNative}` : ""} — ${levelLessons.length} lessons, done.`;
    const badge = document.getElementById("levelCompleteBadge");
    if (badge && !badge.parentElement.querySelector(".level-rosette")) {
      badge.insertAdjacentHTML("beforebegin", `<svg class="level-rosette" viewBox="0 0 120 120" aria-hidden="true"><g class="rosette-petals">${Array.from({ length: 16 }, (_, i) => `<ellipse cx="60" cy="18" rx="7" ry="17" transform="rotate(${i * 22.5} 60 60)"/>`).join("")}</g><circle class="rosette-disc" cx="60" cy="60" r="34"/><polygon class="rosette-star" transform="translate(38 38) scale(1.375)" points="16,1 20.4,5.4 26.6,5.4 26.6,11.6 31,16 26.6,20.4 26.6,26.6 20.4,26.6 16,31 11.6,26.6 5.4,26.6 5.4,20.4 1,16 5.4,11.6 5.4,5.4 11.6,5.4"/></svg>`);
    }
    modal.classList.remove("hidden");
    playSealSound();
    fireConfetti();
    haptic([20, 40, 20, 40, 40]);
    const closeBtn = document.getElementById("levelCompleteCloseBtn");
    const close = () => modal.classList.add("hidden");
    closeBtn.onclick = close;
    modal.onclick = e => { if (e.target === modal) close(); };
  }

  window.__appReady = boot;
})();
