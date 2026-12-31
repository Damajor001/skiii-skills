# SKIII skills pack

Step-by-step skills for every kind of SKIII job. Each folder has a SKILL.md (front matter name + description, then when to use, inputs, numbered steps, checklists, gotchas, quality gate, never-do list). Built for any agent (Muse included) picking up the work when the main agent is out of usage.

Pack score: 91/100 (see []()). 31 Dec motion/design batch: 92/100.

**Start with:** `skiii-build-procedure` (the 89/100 bar), then the skill for the job. Community skills keep their original LICENSE and SOURCE.md.

Updated 31 Dec 2026. Paths under /workspace/ in some skills are the main agent's sandbox; use the same steps with your own copies if you work elsewhere.

## SKIII skills (written from his real workflows)

| Skill | What it is for | When to use |
|---|---|---|
| [skiii-brainstorm](skiii-brainstorm/SKILL.md) | Turn any idea he shares into its strongest version - 3+ options, a bold pick, the real-user scene test, the "who can't use this?" pass and the core-behaviour lock, before any plan or code. | He shares any idea or feature |
| [skiii-motion](skiii-motion/SKILL.md) | SKIII's own motion system - duration/easing tokens, full/lite/off tiers for low-end phones and reduced motion, entrances, scroll reveals, press feedback, toasts, sheets, springs, GSAP and three.js patterns, a 60fps budget. Tested demo in `skiii-motion/demo/`. | Any animation, transition, splash or game UI tween |
| [skiii-design-review](skiii-design-review/SKILL.md) | The pre-ship self-review for any UI - screen-job line, sloplint run, AI-slop checklist, four states (+offline), real content, slow-phone test, SKIII rules, a scored verdict. | Right before showing or shipping any UI |
| [skiii-taste](skiii-taste/SKILL.md) | References-first design decisions - which gallery for which decision (recent.design, landdding, cta.gallery, motionin.design, wedoflow, the brand DESIGN.md library), borrow a relationship not a surface, log the decision. | Choosing a look, hero, CTA, motion idea or palette |
| [skiii-qa-gates](skiii-qa-gates/SKILL.md) | The checks every SKIII build passes before he sees it - test suites, never-slower parity, screenshots at 360/412/1280, the 89/100 rubric, edge cases and a fresh-eyes pass. | Before showing him anything |
| [skiii-android-release](skiii-android-release/SKILL.md) | Build, sign, verify and publish a SKIII Android APK (Capacitor/WebView apps) - versionCode bump, same keystore forever, Play Protect-safe permissions, sha256 + size check, /download/ page, Built by SKIII splash. | Any new APK or /download/ change |
| [skiii-app-launch-checklist](skiii-app-launch-checklist/SKILL.md) | The end-to-end checklist for launching a new SKIII app or a big version - from brainstorm to live site, APK, download page, health checks, Control Room, portfolio, channel post and LinkedIn post. | Launching a new app or big version |
| [skiii-bug-triage](skiii-bug-triage/SKILL.md) | Handle a bug report on any SKIII app (from his message, a "Report a bug" email, a failing job) - reproduce, find the root cause before fixing, regression test, preview, ship, tell the reporter. | Any bug report or failing job |
| [skiii-cloudflare-pages-deploy](skiii-cloudflare-pages-deploy/SKILL.md) | Deploy a SKIII site or app to Cloudflare Pages - preview branch first, production only on OK, record the rollback deployment id, send _headers/_redirects correctly, verify every link with curl. | Any site/app deploy |
| [skiii-naija-first-global](skiii-naija-first-global/SKILL.md) | Build everything for the world with Nigeria as first-class default - English + Pidgin/Yoruba/Igbo/Hausa, naira, Lagos/West Africa time, low data, old Androids, power cuts - while working anywhere. | Every build that talks to people |
| [skiii-promo-clips](skiii-promo-clips/SKILL.md) | Make official full-frame 1080x1920 promo clips for SKIII apps - real app logos and fonts, music only (no voice), blur private/location text, chunked Remotion rendering, contact-sheet check, size/length limits. | A promo/launch clip for an app |
| [skiii-seo-aeo](skiii-seo-aeo/SKILL.md) | SEO + AI-answer optimisation (AEO/GEO) for SKIII sites as done for builtbyskiii and DJ.ski - robots, sitemap, llms.txt, JSON-LD, head tags, guides, Search Console, Web Analytics, and a real-results-only log. | SEO or AI-search work on a site |

## His exported skills (the agent's custom skills, 31 Dec 2026)

| Skill | What it is for | When to use |
|---|---|---|
| [copywriting](copywriting/SKILL.md) | Write or edit any page, pitch, post or caption copy. Diagnose first, 2-3 options per unit, no AI tells, true claims only. | Any copy: pages, pitches, captions |
| [frontend-design](frontend-design/SKILL.md) | Give every page, client site or demo a distinct, hand-made identity grounded in the subject's own world; avoid AI-design tells. | Giving a page/demo its own identity |
| [living-page](living-page/SKILL.md) | Build a premium landing/launch page with a living hero picture using the VBASE living-page kit (story, direction, hero, build, polish). | Premium page with a living hero (when needed) |
| [living-picture-animation](living-picture-animation/SKILL.md) | Make a single image breathe, blink and turn toward the visitor with light CSS + ~60 lines of JS (heroes, mascots, splash screens). Works on low-end Androids. | A hero/mascot image that breathes and looks at you |
| [open-ui-interactions](open-ui-interactions/SKILL.md) | Design a gesture or interaction from real app references (21ar/open-ui) and adapt it to SKIII tokens; suggest 1-2 references when he shares an app idea. | Designing a gesture/interaction |
| [page-story](page-story/SKILL.md) | Work out the story, section flow and every word of a landing, sales, waitlist or launch page before design (spine - love, villain, turn, new life, one action, living thing). | Story and words of a landing/launch page |
| [reference-first-design](reference-first-design/SKILL.md) | Start every new page or app look from six real design references; pick one material, one light, one signature interaction; show 3 directions before code. | Starting the look of any new page/app |
| [remotion-video](remotion-video/SKILL.md) | Make MP4 videos from React with Remotion in the sandbox - scaffold, frame-driven animation, render stills to check, render, ffmpeg check. | Making MP4s with Remotion |
| [skiii-build-procedure](skiii-build-procedure/SKILL.md) | The SKIII procedure for creating anything (apps, pages, posts, pitches, designs, AI features). Every deliverable is scored against the 89/100 rubric, built stage by stage with a rollback. | Every deliverable, always first |
| [skiii-design-spec](skiii-design-spec/SKILL.md) | The SKIII design system for every web app/page - 8px spacing tokens, type scale, 44px targets, contrast, APK + bug/feedback buttons, no AI slop. Not for DJ.ski or SKI CHAT spacing. | Any web app/page build |

The VBASE living-page + page-story kit is no longer stored here (no licence file; removed in the 31 Dec link audit). Download it from the original, https://vbase.studio/skill/, and unzip it to `living-page/kit/` when needed.

## Community skills

Public skill repos (the kind he shares from X), copied where the license allows redistribution. Each folder keeps the repo LICENSE and a SOURCE.md (repo URL, commit, what was changed). Text files only. Skills he will use most have a **SKIII notes** section at the end tying them to his rules.

| Repo | License | Commit | Skills copied |
|---|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) → [community/anthropics-skills](community/anthropics-skills/SOURCE.md) | Apache-2.0 | `719bc4d` | frontend-design, webapp-testing, skill-creator, web-artifacts-builder, theme-factory, canvas-design, pdf, pptx, docx, mcp-builder |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) → [community/coreyhaines31-marketingskills](community/coreyhaines31-marketingskills/SOURCE.md) | MIT | `47035bb` | copywriting, copy-editing, cold-email, prospecting, launch, ai-seo, seo-audit, schema, programmatic-seo, site-architecture, social, video, aso, product-marketing, offers, pricing, onboarding, cro, lead-magnets, directory-submissions, image, marketing-psychology, customer-research, free-tools, referrals, ad-creative, content-strategy, emails |
| [obra/superpowers](https://github.com/obra/superpowers) → [community/obra-superpowers](community/obra-superpowers/SOURCE.md) | MIT | `522986d` | brainstorming, systematic-debugging, test-driven-development, verification-before-completion, writing-plans, executing-plans, requesting-code-review, receiving-code-review, writing-skills |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) → [community/addyosmani-agent-skills](community/addyosmani-agent-skills/SOURCE.md) | MIT | `abeb209` | accessibility-engineering, browser-testing-with-devtools, ci-cd-and-automation, code-review-and-quality, debugging-and-error-recovery, frontend-ui-engineering, idea-refine, performance-optimization, security-and-hardening, shipping-and-launch, spec-driven-development, planning-and-task-breakdown, incremental-implementation, git-workflow-and-versioning |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) → [community/AgriciDaniel-claude-seo](community/AgriciDaniel-claude-seo/SOURCE.md) | MIT | `63e1a59` | seo, seo-audit, seo-geo, seo-technical, seo-schema, seo-sitemap, seo-content, seo-local, seo-page, seo-images, seo-plan, seo-google, seo-hreflang |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) → [community/emilkowalski-skills](community/emilkowalski-skills/SOURCE.md) | MIT | `3ee2f06` | emil-design-eng, improve-animations, animation-vocabulary, gestures, fix-layout-shift, break-ui, choreograph, mobile-native, apple-design, learn-taste, pick-ui-library |
| [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) → [community/addyosmani-web-quality-skills](community/addyosmani-web-quality-skills/SOURCE.md) | MIT | `afa8da9` | accessibility, best-practices, core-web-vitals, performance, seo, web-quality-audit |
| [greensock/gsap-skills](https://github.com/greensock/gsap-skills) → [community/greensock-gsap-skills](community/greensock-gsap-skills/SOURCE.md) | MIT | `aed9cfd` | gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-plugins, gsap-performance, gsap-utils, gsap-react, gsap-frameworks + vanilla example |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) → [community/pbakaus-impeccable](community/pbakaus-impeccable/SOURCE.md) | Apache-2.0 | `98b3a9d` | impeccable (SKILL.md + 46 reference playbooks: animate, polish, critique, critique-rubric, android, harden, optimize...); engine left out |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) → [community/Nutlope-hallmark](community/Nutlope-hallmark/SOURCE.md) | MIT | `04977e1` | hallmark (floor, gates, 21 macrostructures, microinteractions) + `sloplint.mjs` linter; photos left out |
| [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) → [community/kaankiziltug-logo-design-skill](community/kaankiziltug-logo-design-skill/SOURCE.md) | MIT (reference logos excluded: trademarks) | `9e92d67` | logo-design (process, references, dependency-free Python tools: svg_audit, preview_sheet, export_variants...) |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) → [community/VoltAgent-awesome-design-md](community/VoltAgent-awesome-design-md/SOURCE.md) | MIT | `990a5dc` | design-md/ (134 brand DESIGN.md token files) - study library for skiii-taste, never to clone a brand |
| [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) → [community/LottieFiles-motion-design-skill](community/LottieFiles-motion-design-skill/SOURCE.md) | MIT | `d77a9fc` | motion-design (timing, easing, 12 principles) |
| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) → [community/wheresryan22-anatomy](community/wheresryan22-anatomy/SOURCE.md) | MIT | `1482e84` | anatomy (isometric how-it-works machine figures; examples left out) |
| [lucasmarkes/hairline](https://github.com/lucasmarkes/hairline) → [community/lucasmarkes-hairline](community/lucasmarkes-hairline/SOURCE.md) | MIT | `034f4bf` | hairline-create, hairline-adopt (engine via npm) |
| [annnguyentt/anatomy-reveal-skill](https://github.com/annnguyentt/anatomy-reveal-skill) → [community/annnguyentt-anatomy-reveal-skill](community/annnguyentt-anatomy-reveal-skill/SOURCE.md) | MIT | `dd01e1c` | anatomy-reveal (exploded product view + film) |
| [enesozturk/dimensional-drawing](https://github.com/enesozturk/dimensional-drawing) → [community/enesozturk-dimensional-drawing](community/enesozturk-dimensional-drawing/SOURCE.md) | MIT | `5c45743` | dimensional-drawing, dimensional-drawing-motion |
| [gwevans/skills](https://github.com/gwevans/skills) → [community/gwevans-deslop-ui](community/gwevans-deslop-ui/SOURCE.md) | MIT | `2eed0ee` | deslop-ui (the skill gkurttech pointed to for his unslop series) |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) → [community/Leonxlnx-taste-skill](community/Leonxlnx-taste-skill/SOURCE.md) | MIT | `033b4aa` | taste-skill + 15 subskills, taste-copywriting (text only; original behind skiii-taste) |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) → [community/nextlevelbuilder-ui-ux-pro-max-skill](community/nextlevelbuilder-ui-ux-pro-max-skill/SOURCE.md) | MIT | `c5bf3c9` | ui-ux-pro-max (catalog data + search scripts; original behind skiii-design-review) |

anthropics/skills also gained `algorithmic-art` (same commit) in the 31 Dec link audit.

**Link audit:** every skill/repo link he has sent was traced to its original and judged in []() (6 clickbait, 2 repackaged, 1 dead; originals only in this pack).

Best picks by job: **motion** skiii-motion first, then greensock gsap-core / gsap-scrolltrigger / gsap-performance, emilkowalski improve-animations / gestures, impeccable reference/animate.md · **design** skiii-taste + reference-first-design, anthropics frontend-design, emilkowalski emil-design-eng, hallmark · **design review** skiii-design-review + hallmark sloplint, impeccable critique-rubric · **logos/app icons** logo-design (kaankiziltug) · **testing** anthropics webapp-testing, obra test-driven-development / verification-before-completion, addyosmani browser-testing-with-devtools · **bugs** obra systematic-debugging · **security** addyosmani security-and-hardening · **speed** addyosmani performance-optimization, web-quality core-web-vitals · **SEO/AEO** claude-seo seo-geo / seo-technical / seo-schema, marketingskills ai-seo / schema · **marketing** marketingskills copywriting / launch / cold-email / social / aso · **decks/docs** anthropics pptx / pdf / docx.

### Verdicts - animation/design skills he liked on X (31 Dec 2026)

His rule: "however smart that thing is, in case whatever they share isn't as original as they portray, cook it up yourself." Each repo was cloned at the commit shown, read in full, and scored 0-10 on originality, depth, real working examples and fit for his stack (static HTML/PWA sites, the three.js game, Android WebView apps, low-end phones). Copied only when good AND the license allows it; otherwise we wrote our own.

| Repo | Commit | License | Score | Decision | Why |
|---|---|---|---|---|---|
| [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | `aed9cfd` | MIT | 9 | Copied | Official, written by GSAP's makers, 8 deep skills with working examples. Gaps (low-end phones, tiers) covered by skiii-motion. |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `98b3a9d` | Apache-2.0 | 8.5 | Copied (playbooks only) | Deepest design method of the batch (animate, critique rubric, Android rules). Its Rust engine/hooks left out; the 46 playbooks work as reading. |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | `04977e1` | MIT | 8.5 | Copied (text) | Concrete anti-default floor plus a linter that ran on Node 22 and caught 6 real issues in our demo. |
| [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | `9e92d67` | MIT (logos excluded) | 8.5 | Copied (minus trademark library) | Real identity process with tests at 16px/one-colour; `svg_audit.py` ran with no dependencies. Answers his "no made-up logos" rule. |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | `990a5dc` | MIT | 6.5 | Copied as study library | Extracted, not authored (low originality), but accurate token files for 134 brands; useful for skiii-taste. Clone risk handled by notes. |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | `033b4aa` | MIT | 6 | Rebuilt as [skiii-taste](skiii-taste/SKILL.md); original text also held since the link audit ([community/Leonxlnx-taste-skill](community/Leonxlnx-taste-skill/SOURCE.md)) | Original but locked to a 120MB Node toolchain and asset kit; terse, script-bound instructions that Muse or a phone-first workflow cannot follow without it. |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `c5bf3c9` | MIT | 5 | Rebuilt as [skiii-design-review](skiii-design-review/SKILL.md); original also held since the link audit | A searchable catalog of stock styles (glassmorphism, neon purple, hot pink) that pulls toward the average look; its useful a11y/touch priorities already live in skiii-design-spec and the review. |
| [Dionisselami/thinkui](https://github.com/Dionisselami/thinkui) | `c8ceb39` | No LICENSE file | 5 | Rebuilt as [skiii-design-review](skiii-design-review/SKILL.md) + [skiii-taste](skiii-taste/SKILL.md) | Mostly a front door to a paid MCP reference service; the free taste/anti-slop rules are sound but generic. No license file, so not copied. |
| [Dionisselami/animatix-skill](https://github.com/Dionisselami/animatix-skill) | `2200a99` | MIT | 3 | Rebuilt as [skiii-motion](skiii-motion/SKILL.md) | A 6KB wrapper for a paid animation API (needs a key, "upgrade for full code"); contains no motion knowledge of its own. |
| emilkowalski/skills | `3ee2f06` | MIT | - | Already in the pack | Copied earlier (see the Community skills table); not re-judged. |

### Skipped (license does not allow redistribution, or no license)

| Repo | Why skipped | What to do instead |
|---|---|---|
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | Remotion License (source-available, not an open redistribution license) | Fetch files raw from GitHub when needed (see remotion-video) |
| [Quegenx/agent-skills](https://github.com/Quegenx/agent-skills) (mobile: google-play, flutter; testing) | No LICENSE file in the repo | Read it online; do not copy |
| anthropics/skills doc-coauthoring | No LICENSE.txt in that skill folder | Read it online |
| VBASE living-page / page-story kit | No licence file; share-gated download | Download from https://vbase.studio/skill/ |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | MIT, but needs a local Blender 5.2+ and its 45 tools | `npx @el4cteo/blender-skills` on a machine with Blender |
| [21ar/open-ui](https://github.com/21ar/open-ui) | MIT, large media library | Fetch single files raw (open-ui-interactions) |

## Rules for every skill here
- No secrets, keys, tokens, vault ids, ID numbers, phone or card numbers in this folder.
- New skill: `brain/skills/<name>/SKILL.md` + a row in this table. The nightly brain sync keeps this folder as it is.
