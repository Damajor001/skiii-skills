---
name: skiii-design-review
description: The self-review every SKIII page, app screen or client demo passes before he sees it - an AI-slop checklist, the four-states test, real-content test, phone and slow-data test, an automated lint, and a scored verdict that feeds the 89/100 rubric. Load right before showing or shipping any UI.
---

# skiii-design-review

Written for SKIII (31 Dec 2026), after reading ThinkUI, Hallmark, Impeccable and UI UX Pro Max side by side. What they share, and what this skill keeps: generated UI rarely looks broken, it looks **undecided** - every block the same weight, numbers nobody measured, states nobody designed. This review forces the decisions, then proves them on a phone.

Run it after `skiii-design-spec` and `skiii-motion` have been applied, before `skiii-qa-gates` scores the build.

## Inputs
- The built page/app (local file or preview URL).
- The brief: who it is for, the ONE job of each screen, what he said he loves (brain/MUSE-PLAYBOOK.md section 6) and what he rejected (section 7).

## Step 1 - Name the job (2 minutes, written down)
For each screen write one line: **"This screen exists so that ___ can ___."** Then name the one element that answers it. If you cannot, the screen is undecided; fix the content before touching pixels.

## Step 2 - Automated pass
```bash
node brain/skills/community/Nutlope-hallmark/hallmark/scripts/sloplint.mjs path/to/index.html
```
Fix every FAIL except its stamp rule (20, Hallmark-only). Treat REFLEX lines as questions: keep the choice only with a one-line reason in the build notes. Then run the browser checks from `skiii-qa-gates` (screenshots at 360 / 412 / 768 / 1280, console clean).

## Step 3 - Slop checklist (any "yes" is a fix)
Layout and hierarchy
- [ ] Centered hero + three feature cards + testimonial strip, regardless of content?
- [ ] Heading, card and button all the same visual weight (squint test: nothing wins)?
- [ ] A card inside a card, or a box around every block?
- [ ] Tracked-caps "eyebrow" labels over every heading?
- [ ] One-off spacing values outside the 8px scale?

Colour, type, imagery
- [ ] Purple/pink or purple/blue gradient, glow behind every section, neon on dark by default?
- [ ] More than two font families, or a fake handwritten font?
- [ ] Emoji used as icons, or icons with no label on primary actions?
- [ ] Stock 3D blobs, invented app screenshots, a drawn fake phone/browser frame?
- [ ] A made-up logo or letter-in-a-box mark? (He rejected these. Use the real logo, or `community/kaankiziltug-logo-design-skill` to design one properly.)

Truth
- [ ] Any number, rating, user count, client logo, testimonial or "live" indicator not backed by a real source? Remove or source it.
- [ ] Copy that could sit on any product ("Supercharge your workflow", "Unlock the power of")?
- [ ] Mentions of AI tools, Hark, or school in public copy?

Motion
- [ ] Every section fading up the same way, endless pulses, bounce on everything? (See `skiii-motion` anti-slop.)

## Step 4 - The four states (every screen that loads or saves data)
| State | Pass when |
|---|---|
| Empty | The first action is obvious and one tap away, not a grey "No data". |
| Loading | Layout holds (skeleton or reserved space), no jump when data lands, CLS 0. |
| Error | Says what failed in plain words, offers Retry, keeps what the user typed. |
| Overflow | A 40-character Nigerian name, ₦12,500,000, 60 rows, Pidgin text 30% longer than English - nothing clips or overlaps at 360px. |
Add **Offline** for PWAs and WebView apps: cached shell loads, actions queue or say clearly they need data.

## Step 5 - Real content, real phone
- Swap every placeholder for real content from the project (real app names, real prices he approved, real Lagos place names). No "John Doe", "Acme", "$1,234.56".
- Throttle to Slow 3G + 4x CPU: first useful paint under ~3s, no image over ~200KB above the fold, fonts `font-display: swap`.
- Thumb test at 360px: primary action in the bottom two-thirds or sticky, every target at least 44px, nothing needs hover.
- Contrast: body text 4.5:1, large text and control edges 3:1, including text on photos.
- Keyboard and screen reader basics: visible `:focus-visible`, labels on inputs, alt text, `lang` set, dialogs trap and return focus.

## Step 6 - SKIII rules present
- [ ] "Built by SKIII" on the loading/splash screen (apps) or footer (sites)
- [ ] APK download button to /download/ (apps that have one), "Report a bug" + "Send feedback" (hello.majorsdynastyhub@gmail.com)
- [ ] His loved directions kept (playbook section 6); nothing from the rejected list (section 7)
- [ ] Works for the people the build could quietly leave out (no data, old Android, iPhone, Pidgin speaker, someone who only wants to look)

## Step 7 - Verdict (paste into the build notes)
```
Screen job:   <one line per screen>
Lint:         sloplint <n> FAIL / <n> REFLEX (reasons for kept reflexes)
Slop checks:  <items fixed>
States:       empty / loading / error / overflow / offline - pass|fix
Phone:        360px ok, slow-3G first paint <x>s, contrast ok
SKIII rules:  credit, APK, bug/feedback - present
Design score: <0-20> for the rubric's "looks premium + design spec" line
Fix next:     <the one change that would lift it most>
```
Design score guide: 18-20 decided, distinct, real content, all states; 15-17 clean but one area generic; under 15 a reviewer could call it a template - fix before he sees it (the whole build cannot reach 89 with under 15 here).

## Never
- Never "fix" slop by adding more decoration; remove or decide instead.
- Never describe a screenshot you did not take, or claim a check you did not run.
- Never change his approved copy, prices or loved directions during review; flag them instead.

## Related
`skiii-design-spec`, `skiii-motion`, `skiii-taste`, `skiii-qa-gates`, `community/Nutlope-hallmark` (gates.md, review-finish.md), `community/pbakaus-impeccable/impeccable/reference/critique.md` and `critique-rubric.md`, `community/addyosmani-web-quality-skills`.
