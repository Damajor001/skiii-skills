---
name: skiii-motion
description: SKIII's own motion system for every site, PWA, WebView app and the three.js game - timing and easing tokens, entrances and exits, scroll reveals, micro-interactions, sheets and toasts, plain CSS / WAAPI / GSAP patterns with tested copy-paste code, a low-end Android tier, prefers-reduced-motion and a 60fps budget. Load before adding or changing any animation.
---

# skiii-motion

Written for SKIII (31 Dec 2026). He loves animation most, and his users are mostly on mid and low-end Androids on slow data. So motion here has two jobs at once: feel premium, and never cost a frame or a kilobyte it has not earned.

Every snippet below is lifted from `demo/index.html`, which was run in headless Chromium at 360px and 1280px, in full, low-end (4x CPU throttle) and reduced-motion modes: 0 console errors, 0 long frames (>34ms) in 6 of 7 runs and 1 in the other (out of ~230 frames), no horizontal scroll, focus moved into and back out of the sheet. Hallmark's `sloplint` passes it except its own stamp rule. Re-run it with `python3 demo/test_demo.py` after changing anything (needs `pip install playwright && python3 -m playwright install chromium`; if Chromium fails on a missing libatk/libnss, point `LD_LIBRARY_PATH` at extracted copies of those libs). The demo loads GSAP from a CDN; offline it falls back to static bars, which is the tested no-GSAP path.

## When to use
- Any new animation, transition, hover/press state, loader, splash, scroll effect or game UI tween.
- Reviewing motion that "feels off", janky, slow or cheap.
- Not for promo videos (use `remotion-video` / `skiii-promo-clips`) or a breathing hero picture (use `living-picture-animation`).

## The rules (non-negotiable)
1. **Motion must have a job.** Acknowledge a tap, show where something came from or went, explain a state change, or give the page ONE authored moment. Decoration that does none of these gets cut.
2. **Animate `transform` and `opacity` only** in anything that runs often (scroll, pointer, loops). `clip-path` and `filter` are allowed for a one-off focal moment on the full tier. Never animate `width/height/top/left/margin`, never `transition: all`.
3. **Use the tokens.** No raw `300ms` or `ease-in-out` in components.
4. **Exit faster than you enter.** Arrivals decelerate (ease-out), departures accelerate (ease-in).
5. **Reduced motion = no movement**, not "slower movement". Content still appears, state still changes, instantly or with a plain fade.
6. **Content is visible with JS off.** Hide-before-reveal styles only apply under `html.js`.
7. **Three tiers**: `full`, `lite` (low-end phone or Data Saver), `off` (reduced motion). Decide once in `<head>`, read it everywhere.
8. **One authored moment per page.** Not every section gets a reveal; not every list gets a stagger.
9. **The "Built by SKIII" splash is motion too**: max ~600ms visible, never blocks the app, skipped under reduced motion.

## Tokens (copy into every project)
```css
:root {
  --dur-instant: 100ms;   /* press feedback */
  --dur-fast: 160ms;      /* hover, toggles, exits */
  --dur-base: 240ms;      /* routine state change */
  --dur-slow: 400ms;      /* sheets, overlays, page change */
  --dur-hero: 640ms;      /* the one authored entrance */
  --ease-out: cubic-bezier(.16, 1, .3, 1);     /* arrivals */
  --ease-in: cubic-bezier(.7, 0, .84, 0);      /* departures */
  --ease-inout: cubic-bezier(.65, 0, .35, 1);  /* A to B moves */
  --ease-spring: linear(0, .21 7%, .62 17%, .92 27%, 1.04 37%, 1.05 45%, 1.01 61%, .995 76%, 1); /* one soft overshoot */
  --stagger: 40ms;
  --rise: 16px;
}
html[data-motion="lite"] { --dur-hero: 400ms; --rise: 8px; --stagger: 24ms; }
html[data-motion="off"]  { --dur-instant: 0ms; --dur-fast: 0ms; --dur-base: 0ms; --dur-slow: 0ms; --dur-hero: 0ms; --stagger: 0ms; --rise: 0px; }
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 1ms !important; animation-iteration-count: 1 !important;
    transition-duration: 1ms !important; scroll-behavior: auto !important; }
}
```
Timing scale, by distance and consequence: 100ms press · 160ms hover/exit · 240ms toggle, tab, toast · 400ms sheet, modal, route · 500-800ms only for the single hero moment. Anything a user waits on more than once a session stays at or under 240ms.

`linear()` springs work in Chrome 113+ (most Android WebViews update with Chrome). Older WebViews ignore that declaration; keep a cubic-bezier fallback line above it if the app targets Android 7-9 without WebView updates.

## Tier detection (top of `<head>`, before CSS paints)
```html
<script>
  document.documentElement.classList.add('js');
  (function () {
    var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var cores = navigator.hardwareConcurrency || 4, mem = navigator.deviceMemory || 4;
    var saveData = navigator.connection && navigator.connection.saveData;
    document.documentElement.dataset.motion = reduce ? 'off' : (cores <= 4 || mem <= 2 || saveData) ? 'lite' : 'full';
  })();
</script>
```
In the lite tier: shorter durations, smaller travel, no blur/backdrop-filter, no parallax, no infinite loops, at most one GSAP timeline live at a time. In the three.js game, the same flag lowers pixel ratio (`renderer.setPixelRatio(Math.min(devicePixelRatio, tier==='full'?2:1))`) and particle counts.

## Patterns (all tested in demo/)

### Entrance (the hero moment)
```css
.js .enter > * { opacity: 0; transform: translateY(var(--rise)); }
.js .enter.is-in > * { opacity: 1; transform: none;
  transition: opacity var(--dur-hero) var(--ease-out), transform var(--dur-hero) var(--ease-out);
  transition-delay: calc(var(--i, 0) * var(--stagger)); }
```
Children get `style="--i:0"`, `--i:1`... Add `is-in` after the splash (or on load). Headline first, sentence, then action; total under ~800ms.

### Scroll reveal (once, then stop watching)
```js
var io = new IntersectionObserver(function (entries) {
  entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
}, { rootMargin: '0px 0px -10% 0px', threshold: 0.1 });
document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });
```
Under reduced motion or without IntersectionObserver, add `is-in` to everything immediately. Never reveal on scroll-up again; never reveal text the user needs to read first.

### Capped list stagger
```css
.js .list.is-in li { animation: rise var(--dur-base) var(--ease-out) both;
  animation-delay: calc(min(var(--i, 0), 6) * var(--stagger)); }
@keyframes rise { from { opacity: 0; transform: translateY(var(--rise)); } }
```
Delay stops growing after item 6, so a 50-item list never makes anyone wait.

### Press feedback (every button)
```css
.btn { min-height: 44px; touch-action: manipulation; -webkit-tap-highlight-color: transparent;
  transition: transform var(--dur-fast) var(--ease-out), background-color var(--dur-fast) linear; }
.btn:active { transform: scale(.97); transition-duration: var(--dur-instant); }
@media (hover: hover) { .btn:hover { /* colour change only; hover never moves neighbours */ } }
```
Hover effects live behind `(hover: hover)` so phones never get stuck hover states.

### Toast with WAAPI (enter 240 ease-out, exit 160 ease-in)
```js
// read tokens so tiers apply: ms('--dur-base') -> 240 (0 when tier is off)
var ms = function (n) { return parseFloat(getComputedStyle(document.documentElement).getPropertyValue(n)) || 0; };
toast.hidden = false;
toast.animate([{ opacity: 0, transform: 'translate(-50%, 8px)' }, { opacity: 1, transform: 'translate(-50%, 0)' }],
  { duration: ms('--dur-base'), easing: 'cubic-bezier(.16,1,.3,1)' });
// later
var a = toast.animate([{ opacity: 1 }, { opacity: 0, transform: 'translate(-50%, 8px)' }],
  { duration: ms('--dur-fast'), easing: 'cubic-bezier(.7,0,.84,0)' });
a.onfinish = function () { toast.hidden = true; };
```
Toast container has `role="status" aria-live="polite"`. Skip `.animate` when tier is `off` or `toast.animate` is missing.

### Bottom sheet (asymmetric, focus-safe)
```css
.sheet { transform: translateY(100%); visibility: hidden;
  transition: transform var(--dur-base) var(--ease-in), visibility 0s linear var(--dur-base); }
.is-open .sheet { transform: none; visibility: visible;
  transition: transform var(--dur-slow) var(--ease-out), visibility 0s; }
```
Open: add `is-open`, move focus to the sheet after two `requestAnimationFrame`s (one is not enough under reduced motion: the element is still `visibility:hidden`). Close on Esc, scrim tap and the Close button; return focus to the opener. Android back button in WebView apps should close the sheet first (push a history state on open).

### Spring toggle
```css
.switch::after { transition: transform var(--dur-base) var(--ease-spring); }
.switch[aria-checked="true"]::after { transform: translateX(20px); }
```
`role="switch"` + `aria-checked`; the 52x32 track sits in a 44px-high row.

### Scroll progress: CSS first, JS fallback
```css
@supports (animation-timeline: scroll()) {
  html:not([data-motion="off"]) .progress { animation: grow linear both; animation-timeline: scroll(root); }
  @keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
}
```
Fallback: a passive scroll listener that does one `requestAnimationFrame` write per frame (see demo). Never read layout inside the scroll handler without rAF.

### GSAP (when a timeline is worth 70KB)
Use GSAP for sequenced, scrubbed or physics-feel work: multi-step timelines, ScrollTrigger pinning, SVG morphs, game HUD tweens. Use CSS/WAAPI for everything else. Self-host `gsap.min.js` (+ plugins) next to the app so PWAs and WebView apps work offline and on slow data; a CDN link is fine only for throwaway demos. GSAP and all its plugins have been free since 2025 under GreenSock's standard license.
```js
if (window.gsap) {
  if (window.ScrollTrigger) gsap.registerPlugin(ScrollTrigger);
  var mm = gsap.matchMedia();
  mm.add({ ok: '(prefers-reduced-motion: no-preference)', reduce: '(prefers-reduced-motion: reduce)' }, function (ctx) {
    if (ctx.conditions.reduce || tier === 'off') return;        // static, final state
    var tl = gsap.timeline({ defaults: { ease: 'power3.out', duration: tier === 'lite' ? 0.35 : 0.6 } });
    tl.from('#stage .bar', { scaleY: 0, stagger: 0.06 });
    tl.pause();
    ScrollTrigger.create({ trigger: '#stage', start: 'top 85%', once: true, onEnter: function () { tl.play(); } });
    return function () { tl.kill(); };                           // cleanup when the query flips
  });
}
```
- Pointer followers: `gsap.quickTo(el, 'x', { duration: .4, ease: 'power3' })`, never a new tween per mousemove.
- `scrub: 1` not `scrub: true` on phones; pin only what must pin; `ScrollTrigger.refresh()` only after layout really changes.
- The page must be complete if GSAP fails to load (tested: demo degrades to static bars with the CDN blocked).
- Deep reference: `community/greensock-gsap-skills/` (official GreenSock skills, MIT).

### three.js game (Ski's Desert Oasis and the like)
- One `renderer.setAnimationLoop` loop; tween camera/UI with time-based lerp (`1 - Math.exp(-k*dt)`), never frame-count steps.
- UI overlays (HUD, tap-for-detail cards) are HTML on top, animated with the same tokens; the canvas never re-renders for a UI tween.
- Pause the loop on `visibilitychange` hidden; cap dt at 50ms so a stall does not teleport the player.

## Performance budget (check before shipping)
- At most 1 long frame (>34ms) per pass of taps, sheet open/close and a scroll with 4x CPU throttling (the demo test does exactly this); 2+ means something is animating layout or doing work in a scroll handler.
- No more than ~3 elements carrying `will-change` at once; add it just before a big animation, remove after.
- No `backdrop-filter` or large `filter: blur()` in the lite tier; no infinite animations off-screen (pause with IntersectionObserver).
- Motion code under 5KB gzipped without GSAP; with GSAP, only load it on pages that use a timeline.
- CLS stays 0: reveals animate transform/opacity of already-laid-out boxes, never height.

## Anti-slop (what makes motion look AI-made or cheap)
- Every section fading up the same way. Fix: one hero moment, quieter supporting states.
- Bounce/elastic on everything. Fix: spring only on toggles, drags and playful game UI.
- Endless pulsing dots, fake "live" shimmer, glow loops. Never (also a design-spec rule).
- Slow page-load choreography the user must sit through on every visit. Fix: first visit only (`sessionStorage`), or none.
- Parallax that fights scroll on phones. Fix: none in lite tier; transform-only on full tier.

## Quality gate (part of the 89/100 score)
- [ ] Every animation maps to a job (feedback / continuity / state / the one moment)
- [ ] Only tokens used; exits faster than entrances
- [ ] Tier flag set in `<head>`; lite and off both checked
- [ ] Page fully readable with JS off and with reduced motion on
- [ ] Focus moves into and back out of overlays; Esc and Android back close them
- [ ] Demo-style test run: 0 console errors, at most 1 long frame at 4x throttle, no horizontal scroll at 360px
- [ ] `node community/Nutlope-hallmark/hallmark/scripts/sloplint.mjs page.html` clean apart from its stamp rule (20)
- [ ] "Built by SKIII" splash under ~600ms and skipped under reduced motion

## Related
`skiii-design-spec` (spacing, type, touch), `skiii-design-review` (pre-ship slop check), `skiii-taste` (references first), `living-picture-animation`, `open-ui-interactions`, `community/emilkowalski-skills` (improve-animations, gestures), `community/pbakaus-impeccable/impeccable/reference/animate.md`, `community/Nutlope-hallmark/hallmark/references/microinteractions.md`.
