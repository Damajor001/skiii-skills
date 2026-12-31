---
name: skiii-taste
description: How SKIII makes design decisions from real references instead of guesses - which galleries to study for which decision (recent.design, motionin.design, landdding.com, cta.gallery, wedoflow.com, plus the brand DESIGN.md library), how to borrow a relationship without copying a surface, and how to log a taste decision. Load when choosing a look, a hero, a CTA, a motion idea or a palette.
---

# skiii-taste

Written for SKIII (31 Dec 2026). Taste is not a mood; it is a set of decisions you can point at. This skill turns "make it premium" into: which real page did the thing well, what exactly made it work, and how that idea fits *this* product for *these* users. It sits on top of `reference-first-design` (the six component/motion references and the 3-directions step): use that for the build process, this for where to look and how to judge.

## When to use
- Choosing the look of a new page, app screen, client demo or launch page.
- He says "make it look premium / not like a template / like that site".
- Picking a single element well: a hero, a CTA, a pricing block, a footer, a scroll moment.

## Where to look, by decision
| Decision | Look at | Take from it |
|---|---|---|
| Overall direction, type pairing, composition | https://recent.design (curated sites; godly.website now redirects here) | How one idea dominates the first screen; type scale jumps |
| Daily fresh layouts, what designers upvote now | https://landdding.com | Section order and pacing on real launches |
| The call to action | https://cta.gallery | CTA wording, placement and contrast; how the ask is framed |
| Interactive / physics motion ideas | https://motionin.design | The interaction idea only (cursor, drag, physics). Rebuild it with `skiii-motion` tokens; its "copy the prompt" sections are a starting point, not a deliverable |
| Section patterns for business sites (client work) | https://wedoflow.com | Section structures for agencies, SaaS, local business. It sells Webflow templates: study structure, never reproduce a template |
| A named brand's exact tokens (colour, type, radii) | `community/VoltAgent-awesome-design-md/design-md/<brand>/DESIGN.md` | How a real system scales type and spacing; never ship a brand's palette + font together |
| Motion in real apps, components | https://60fps.design, https://component.gallery (see `reference-first-design`) | Timing and component anatomy |

All links checked live on 31 Dec 2026.

## Steps
1. **Write the decision as a question** before opening any gallery: "How does a launch page make a free download feel safe?" not "landing page inspiration".
2. **Collect 3 references per decision, max 15 minutes.** For each, one line: *what it does* and *why it works for its audience*. Screenshot them into the project's notes folder for him to see.
3. **Borrow a relationship, not a surface.** Good borrowings: "headline is the only big thing above the fold", "CTA repeats the exact promise of the headline", "price sits next to the proof". Bad borrowings: their colours, their illustration style, their exact layout.
4. **Translate to his world.** Check each borrowing against: his users (Nigeria-first, phones, data cost), his loved directions (playbook section 6) and rejected list (section 7), and `skiii-design-spec`. Drop anything that needs heavy video, blur or WebGL on the lite tier.
5. **Pick and commit.** One material, one light, one signature interaction (as in `reference-first-design`), plus ONE borrowed relationship per major section. Show him 3 directions only for new products; for small changes pick and say why in a line.
6. **Log the decision** in the project notes:
```
Decision:   <question>
References: <url> - <what it does>  (x3)
Borrowed:   <the relationship>
Changed for SKIII: <how it fits his users / rules>
Rejected:   <what looked good but did not fit, and why>
```
7. **Review** with `skiii-design-review` before he sees it.

## Judging taste (quick test)
A choice has taste when you can answer all four:
- **Specific**: could this only belong to this product? (A DJ app's controls feel like decks; a power-tracking app feels like the grid at night.)
- **Restrained**: what did we leave out on purpose?
- **Consistent**: does the same idea carry from splash to footer?
- **True**: does every number, face and logo on the page exist?
If any answer is vague, the choice is a default, not a decision.

## Never
- Never copy a gallery site's layout, illustration, copy or code wholesale, or clone a brand from the DESIGN.md library.
- Never use a reference as proof of a claim (references inspire design, not facts).
- Never let a trend (glass, bento, neon, AI-gradient) override the product's own world.

## Related
`reference-first-design`, `frontend-design`, `skiii-design-spec`, `skiii-motion`, `skiii-design-review`, `open-ui-interactions`, `community/Nutlope-hallmark/hallmark/references/direction.md`, `community/pbakaus-impeccable/impeccable/reference/new-work.md`.
