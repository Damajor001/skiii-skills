# Source

- Repo: https://github.com/greensock/gsap-skills
- Commit: aed9cfd3277740755f6bfc1155c7aa645403b760 (last commit 2026-04-21)
- Fetched: 2026-12-31
- License: MIT (GreenSock). The skills text is MIT; the GSAP library itself is free under GreenSock's standard license and is not included here.
- Copied: skills/ (gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-plugins, gsap-performance, gsap-utils, gsap-react, gsap-frameworks), examples/README.md, examples/vanilla/
- Left out: react/vue/nuxt examples, brand SVG assets
- Changes made here: none to the upstream text, apart from a short SKIII pointer appended to the main SKILL.md

## Verdict

**Score: 9/10** (originality, depth, working examples, fit for static HTML/PWA sites, the three.js game, Android WebView apps, low-end phones). Official skills from the GSAP team. Original (written by the library's makers), deep (8 skills, ~92KB, every API with correct usage and pitfalls), real working examples (vanilla, React, Vue, Nuxt). Fit: high for his static sites and game HUDs; React/Vue parts mostly unused. Only gap: no low-end-phone or Nigeria-data guidance, which skiii-motion adds.

## SKIII notes

- Load `skiii-motion` first: it decides WHETHER a moment deserves GSAP (sequenced/scrubbed/physics work) or plain CSS/WAAPI. These skills then cover HOW.
- Self-host `gsap.min.js` and plugins in PWAs and Android WebView apps (offline + slow data). The vanilla example loads from a CDN; fine for testing only.
- Always wrap timelines in `gsap.matchMedia()` with a `prefers-reduced-motion: reduce` branch that leaves the final state static, and read the `data-motion` tier (full/lite/off) from skiii-motion.
- Phones: `scrub: 1` not `true`, pin only what must pin, `gsap.quickTo` for pointer/gyro followers, kill timelines on page leave.
- Built by SKIII splash tweens stay under ~600ms and never block the app.
