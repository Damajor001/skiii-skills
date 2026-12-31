---
name: reference-first-design
description: Start every new page or app look from six real design references; pick one material, one light, one signature interaction; show 3 directions before code.
---
> Exported 31 Dec 2026 from the agent's custom skills.

# Reference-first design (user, 2026-12-28, from @dariosolenne: "it looks like a template because you gave words instead of references")

## The six references (study before writing a prompt or code)
- Motion: https://60fps.design (2,219 animations from 509 real apps). Pair with open-ui-interactions.
- Components: https://component.gallery (60 components, 2,563 examples from 91 design systems).
- Colour + fonts: https://realtimecolors.com (try the palette and type on a real page; check contrast there).
- Backgrounds: https://shadergradient.co (moving 3D gradients). On his builds use sparingly: a still frame or a light CSS/WebGL version, paused off-screen, since his users are on mobile data. Never the default purple-pink gradient (skiii-design-spec ban).
- Layout: https://bentogrids.com (bento grid ideas).
- Footers: https://footer.design (keep the Built by SKIII wordmark and bug/feedback buttons in whatever footer you choose).

## Process
1. For each reference, write the single idea worth taking for this project (one line each).
2. Pick ONE material (paper, glass-free metal, fabric, ink, concrete, wood...), ONE light source (top-left soft, neon rim, sunset back-light...), ONE signature interaction (price tags that tear, phone frames that straighten, a living picture...).
3. Show him 3 directions that could not be mistaken for each other (name, palette, type pair, signature interaction, one-sentence mood) before building. When he says "your pick", pick one and say why in a line.
4. Build the chosen one with skiii-design-spec (tokens, 44px targets, contrast, no AI slop), copywriting, and living-picture-animation if a hero picture fits. Preview first, production on his OK.

## Their prompt (adapt)
"Study these 6 references first. For each one, tell me the single idea worth taking for my project. Then pick one material, one light source and one signature interaction, and build the whole page around them. Show me 3 directions that could not be mistaken for each other before you write any code."

## When to suggest
Any new page or app idea he shares (with his idea rule: brainstorm a fuller version), client demo sites, offer pages, launch pages. Not for DJ.ski or SKI CHAT layout changes (he keeps their current spacing).
