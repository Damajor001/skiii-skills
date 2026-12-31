# Source

- Repo: https://github.com/pbakaus/impeccable
- Commit: 98b3a9d307d5e2477bac5fba66b557c8728bf3ad (last commit 2026-12-29)
- Fetched: 2026-12-31
- License: Apache-2.0 (LICENSE and NOTICE.md kept; NOTICE credits ehmo/platform-design-skills (MIT) for ios.md/android.md).
- Copied: plugin/skills/impeccable/SKILL.md and reference/*.md (46 playbooks: animate, polish, critique, critique-rubric, audit, layout, typeset, colorize, android, ios, harden, optimize, new-work and more)
- Left out: the `scripts/` launcher and its downloaded binary engine, the 1.1MB font index, browser extension, demos, tests. SKILL.md still names `scripts/impeccable` commands: those need the engine (`npx impeccable` / its installer); the reference playbooks work on their own as reading.
- Changes made here: none to the upstream text, apart from a short SKIII pointer appended to the main SKILL.md

## Verdict

**Score: 8.5/10** (originality, depth, working examples, fit for static HTML/PWA sites, the three.js game, Android WebView apps, low-end phones). Original and the deepest design skill of the batch: a director-level method with mode-aware ambition (persuade vs operate), real timing/easing guidance, native Android/iOS rules, critique rubric. Weak spots: heavy tooling (Rust engine, hooks) that our sandbox and Muse do not need, and long, dense instructions. Copied for the reference playbooks, which stand alone.

## SKIII notes

- Read the playbooks directly, no engine needed: `reference/animate.md` (pairs with skiii-motion), `reference/polish.md`, `reference/critique.md` + `critique-rubric.md` (pairs with skiii-design-review), `reference/android.md` (his WebView/Capacitor apps), `reference/harden.md`, `reference/optimize.md`.
- His rules win over Impeccable's: skiii-design-spec spacing/type, 44px targets (Impeccable's 48dp for native Android screens is fine to adopt inside APK-only UI), Built by SKIII credit, no AI/Hark mentions, no invented numbers.
- "Looks before code" matches his 3-directions rule (reference-first-design). Show directions in chat with screenshots, not on Impeccable's decision page.
- Respect reduced motion and the lite tier from skiii-motion on every animate/overdrive suggestion; skip shader/blur ideas on low-end phones.
