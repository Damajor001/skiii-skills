# Source

- Repo: https://github.com/kaankiziltug/logo-design-skill
- Commit: 9e92d677c1c4b971c13f492d62d81a3de7d27442 (last commit 2026-12-07)
- Fetched: 2026-12-31
- License: MIT for the skill text and scripts. TRADEMARKS.md kept: the repo's 1,432 reference logos are trademarks of their owners and are NOT under MIT, so they were not copied.
- Copied: skills/logo-design: SKILL.md, references/ (process, principles, mark-types, svg-construction, testing-checklist, presentation-delivery, identity-system, critique, redesign, colour, typography...), scripts/ (dependency-free Python: svg_audit, preview_sheet, concept_sheet, export_variants, presentation_board, render_png, search_library), templates/
- Left out: assets/library (the 1,432 trademarked reference SVGs, catalog and gallery), docs images, evals/tests
- Changes made here: none to the upstream text, apart from a short SKIII pointer appended to the main SKILL.md

## Verdict

**Score: 8.5/10** (originality, depth, working examples, fit for static HTML/PWA sites, the three.js game, Android WebView apps, low-end phones). A real identity-design process (brief, concepts, mark types, optical refinement, 16px/one-colour/reversed tests, delivery kit) with working, dependency-free Python tools. Original and deep. Ran `svg_audit.py` on a test mark with plain Python 3.12: works, no dependencies. Gap after our copy: `search_library.py` needs the trademarked library we left out (clone the repo locally to use it, never redistribute it).

## SKIII notes

- This is the answer to his rejected 'made-up logos / letter boxes': a logo is designed through this process (brief, 3 concepts, tests at 16px, one colour, reversed) or the real existing logo is used. Never a letter in a rounded square as a placeholder.
- Concept checkpoint = show him the concept sheet before building the kit (matches his preview-first rule).
- Export set for his apps: Android adaptive icon (108dp layers = 432px at xxxhdpi, 72dp visible, keep the mark inside the central 66dp), Play Store icon 512x512, PWA icons 192/512 + maskable, favicon.ico 32/16 + favicon.svg, apple-touch-icon 180, Telegram/X avatar 400-1000px. `scripts/export_variants.py` does most of these from one SVG.
- No live text in final SVGs, no raster inside SVG; run `scripts/svg_audit.py` before delivery.
- Reference library: clone the upstream repo into a scratch folder when a library search is needed; study only, never trace or imitate.
