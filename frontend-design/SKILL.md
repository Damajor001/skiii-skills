---
name: frontend-design
description: Give every page, client site or demo a distinct, hand-made identity grounded in the subject's own world; avoid AI-design tells.
---
> Exported 31 Dec 2026 from the agent's custom skills. Source: github.com/anthropics/skills/tree/main/skills/frontend-design (full original in brain/skills/community/anthropics-skills/frontend-design/).

# Frontend Design

Act as the design lead at a studio known for giving every client a distinct identity. Make deliberate, opinionated choices about palette, type and layout specific to this brief.

## Ground it in the subject
Name the subject, audience and the page's one job first. Pull visual choices from the trade's own world: materials, vernacular, tools (a roofer's shingles and slate, a plumber's copper and brass, HVAC's thermostat dial). Use real business content (name, city, reviews, phone), never lorem ipsum.

## Principles
- Hero opens with the most characteristic thing in the subject's world. The big-number + small-label + gradient hero is a default; use only if truly best.
- One or two typefaces, clearly distinct, chosen deliberately (not Inter/Roboto by reflex). Clear type scale. Lines under ~80 characters.
- Avoid: accenting one word in a headline with a colour/italic; ALL-CAPS labels; eyebrow labels above every heading; 01/02/03 markers unless content is a real sequence.
- Motion: one orchestrated moment (a load sequence or a single reveal). No fade-up on every section or hover on every card. Respect prefers-reduced-motion (but the Built by SKIII wordmark always animates).

## AI-design tells to avoid unless the brief asks
1. Cream #F4F1EA background + serif display + terracotta #D97757 accent.
2. Near-black background with one acid-green/vermilion accent.
3. Broadsheet hairlines, zero radius, newspaper columns.
4. SaaS card kit: identical rounded cards, same soft grey shadow, gradient washes.
5. Template chrome: tracked caps eyebrows, 'A · B · C' meta strings, 'WORD — fragment' labels, #0B0B0B for black, monospace data labels, '→' on every button.

## Process
1. Plan: 4–6 named hex colours; typefaces and roles; layout concept with a quick ASCII wireframe and alignment; 2–3 principles that make this page unique.
2. Review the plan against the brief: anything you'd produce for any similar page gets revised, and say why.
3. Build. Watch CSS specificity clashes (.section vs .cta padding).
4. Critique: screenshot and look at it. Spend boldness in one place; remove one accessory before shipping. Quality floor: responsive to mobile, visible focus, accessible contrast.

## Words in the design
Plain, user-side language. Active voice. CTAs say exactly what happens ("Book a free inspection", not "Submit"); keep action names consistent through the flow. Errors explain what went wrong and how to fix it. Sentence case, no filler.

## SKIII use
Apply to the pitch demo templates (leads/templates/*.html via make_pitch2/make_pitch3) and client sites, so each demo reads hand-made for that business. Changing a pitch template's wording still needs his OK; visual-only restyles of demos are fine to propose. Always layer skiii-design-spec on top.
