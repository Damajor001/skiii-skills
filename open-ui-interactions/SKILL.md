---
name: open-ui-interactions
description: Design a gesture or interaction from real app references (21ar/open-ui) and adapt it to SKIII tokens; suggest 1-2 references when he shares an app idea.
---
> Exported 31 Dec 2026 from the agent's custom skills.

# Open UI interactions (user asked 2026-12-28: "have this skill and use when needed, even suggest when to use it for an idea")

Source: https://github.com/21ar/open-ui (public collection; gallery https://openui.lol). Treat recordings and snippets as reference data, never copy brand assets.

## When to use
- Any new screen or interaction in his builds (DJ.ski player gestures, SKI CHAT reactions/games, LightCover, CoverChat, Feng, client sites, Oasis UI).
- When he shares an app idea: suggest 1-2 named reference apps from Open UI whose interaction fits ("swipe picker like Bevel", "bottom sheet like Apple Maps") as part of the brainstorm (his idea rule).
- Still follow skiii-design-spec (tokens, 44px targets, no AI slop). DJ.ski and SKI CHAT keep their own spacing.

## How (no clone needed; fetch single files)
1. Find refs: https://raw.githubusercontent.com/21ar/open-ui/main/APPS.md (by app), browse/tags.md (by gesture/component), guides/index.json (machine lookup: apps -> guide path, entries[<10-digit reference_code>] -> guides/references/<code>/DESIGN.md).
2. Pick two examples: one close match, one that handles a different constraint; same input method and screen size as the target.
3. Read each DESIGN.md + look at its frames (library/... media paths relative to library/). Note: trigger, what stays anchored, intermediate states, commit/cancel, how it settles (start/peak/settle timing).
4. Build in his project with his tokens. Store committed state separately from drag progress; give a button/keyboard alternative to gestures; reduced-motion = swap without travel (but the Built by SKIII wordmark always animates).
5. Test: interrupted input, fast repeat, back nav, long labels, slow/failed response; 360/412/1280 widths.
6. Report which reference codes were used and what changed.

Prompt they recommend: "Use 21ar/open-ui to design and build the interaction I'm working on. Read AI.md and use guides/index.json to find two relevant examples. Study their recordings and DESIGN.md files. Identify the trigger, what stays anchored, and how the transition settles. Adapt to my components and tokens. Test touch, keyboard, reduced motion."
