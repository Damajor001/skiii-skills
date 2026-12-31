# Source

- Repo: https://github.com/Nutlope/hallmark
- Commit: 04977e15f3dfd6ee4b74c887dac3eb52665d6c92 (last commit 2026-11-11)
- Fetched: 2026-12-31
- License: MIT (LICENSE kept, also inside hallmark/).
- Copied: skills/hallmark: SKILL.md, references/ (gates, craft, layout, interaction-and-states, microinteractions, responsive, review-finish, genres, 21 macrostructures, themes text), scripts/*.mjs including sloplint.mjs and fixtures, agents/openai.yaml
- Left out: theme preview photos (.jpg/.webp) and scripts/photos.json (photo index) - text files only
- Changes made here: none to the upstream text, apart from a short SKIII pointer appended to the main SKILL.md

## Verdict

**Score: 8.5/10** (originality, depth, working examples, fit for static HTML/PWA sites, the three.js game, Android WebView apps, low-end phones). Original, concrete and testable: a 16-point 'floor' against model defaults (no transition:all, reduced-motion fallback, no invented metrics, no purple gradient, no emoji icons) plus a working linter. Ran sloplint.mjs on our skiii-motion demo with plain Node 22: it caught 6 real issues (colour literals, pure white, no text-wrap balance), all fixed. Some rules are house style (its own stamp, no eyebrows, 80 words per screen) rather than universal truth.

## SKIII notes

- Use `node hallmark/scripts/sloplint.mjs <file.html>` as the automated step of skiii-design-review on every page. Ignore rule 20 (the Hallmark stamp) - it is their branding, not a quality rule. `--render` needs a browser; the plain run needs only Node.
- Hallmark's floor agrees with skiii-design-spec on most points; where they differ (e.g. its 80-words-per-screen), his spec and his approved copy win.
- Photos: Hallmark's photo index was left out. Use real photos of his apps/clients, never stock pretending to be a client.
- Keep "Built by SKIII" in the footer/splash even where Hallmark's minimal footer patterns suggest dropping credits.
