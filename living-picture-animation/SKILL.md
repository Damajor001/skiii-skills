---
name: living-picture-animation
description: Make a single image breathe, blink and turn toward the visitor with light CSS + ~60 lines of JS (heroes, mascots, splash screens). Works on low-end Androids.
---
> Exported 31 Dec 2026 from the agent's custom skills.

# Living picture animation (user, 2026-12-28: loves the video-like animations on vbase.studio; "their links are most times just click bait", so this is our own method, not their download)

Effect: a single image (not video, not 3D) that breathes, blinks, and turns toward you as you move near it. Light, works on low-end Androids.

## When to use / suggest
- Hero of landing or offer pages (Major's Dynasty Hub, client sites, app launch pages), mascots/avatars (his Ski avatar, Oasis), splash screens.
- Suggest it when he shares an idea that needs a memorable first screen. Max one living picture per page.

## Picture
- One sharp image of a character/object with clear parts (head, eyes, chest, hair). Use his original or approved art; NEVER AI-edit his real face (photo rule). Generated art only for non-real characters and labelled where needed.
- Cut layers with ImageMagick or a simple mask: base, head, eyelids (closed-eye patch), chest/belly region, loose bits (hair/feathers). Export WebP, keep total under ~400 KB.

## Motion recipe (CSS + ~60 lines JS, no libraries)
- Breathe: chest layer `transform: scale(1, 1.02)` on a 3.5-4.5s ease-in-out loop, transform-origin at the bottom of the region.
- Blink: eyelid layer opacity 0 -> 1 -> 0 over ~140ms at random 2.5-6s gaps; sometimes a double blink.
- Look at you: pointermove/touchmove -> target angle; head layer rotates up to ±6deg and translates ±4px, eyes/pupils ±3px; smooth with lerp (0.08 per frame) in requestAnimationFrame; ease back to centre after 1.5s idle. On phones use touch position, and deviceorientation (tilt) only if allowed.
- Asleep/awake state (optional): eyes closed until the pointer comes near (distance < 30% of width), then open and turn; drift back to sleep after 4s idle.
- Loose bits: hair/feathers sway 1-2deg with a slower offset loop.
- Depth: 2-3 layers parallax ±8px for a 2.5D feel.
- Performance: transforms/opacity only, will-change on moving layers, pause when off-screen (IntersectionObserver) and when tab hidden. Reduced motion: keep blink + slow breathe, drop the follow (wordmark animation still always plays).

## Page story first
Before building, write the page's story: who it's for, the one action, 3 headlines to show him. Then build. Follow copywriting + skiii-design-spec (tokens, 44px targets, no fake numbers), Built by SKIII credit, Cloudflare preview first.

## Check
Test at 360/412/1280, touch and mouse, low-end Android (Infinix) for jank; no layout shift; image loads fast on mobile data.
