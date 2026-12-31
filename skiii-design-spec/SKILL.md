---
name: skiii-design-spec
description: The SKIII design system for every web app/page - 8px spacing tokens, type scale, 44px targets, contrast, APK + bug/feedback buttons, no AI slop. Not for DJ.ski or SKI CHAT spacing.
---
> Exported 31 Dec 2026 from the agent's custom skills.

# SKIII design spec (adopted 2026-12-24)

App rules (user, 2026-12-26, for every web app/page where it fits): (1) a visible download button for the real signed Android APK (hidden inside the native app and on iPhone/iPad), linking to a /download/ page on the same Cloudflare site; (2) "Report a bug" and "Send feedback" buttons that open a pre-filled email to hello.majorsdynastyhub@gmail.com (app, version, page, device, time), with a "Copy address" fallback when no email app opens. Reference: LightCover site/feedback.js.

Source: Apple HIG (primary, for usability and accessibility), Material 3 layout, Fluent 2, IBM Carbon spacing, Atlassian spacing, Ant Design layout. One system, no mixed scales.

## Spacing
- Base unit 4px; use the 8px scale for layout: 4, 8, 12, 16, 24, 32, 40, 48, 64, 80, 96. No other values (no 10, 15, 18, 20px paddings).
- Define as CSS tokens (--s-1:4px … --s-11:96px) and use only tokens.
- Inside a component: 4–16. Between components: 16–32. Between sections: 48–96 (mobile 48–64).
- Related things closer than unrelated things (proximity drives hierarchy).

## Grid and responsive
- Mobile (<600px): 4 columns, 16px side margins, 16px gutters.
- Tablet (600–1023): 8 columns, 24px margins, 24px gutters.
- Desktop (≥1024): 12 columns, max content width 1200–1280px, 24–32px gutters. Dashboards may use a 24-column grid (Ant).
- Design mobile-first; test at 360, 412, 768, 1280 widths. No horizontal scroll.

## Type
- Scale (px): 12, 14, 16 (body, never smaller on mobile), 20, 24, 32, 40, 48/56 (hero only).
- Line height: body 1.5, headings 1.2–1.3. Line length 45–75 characters.
- Max two font families; weights 400/500/600/700 only. One H1 per page.

## Touch and accessibility
- Tap targets at least 44×44px (Apple), 48 where space allows, 8px apart.
- Text contrast at least 4.5:1 (large text 3:1). Never colour alone for meaning.
- Visible focus states; labels on every input; alt text on images.
- Keep motion purposeful; the Built by SKIII wordmark animation always plays (his rule), even with reduced motion.

## Components
- Corner radius scale: 4, 8, 12, 16, pill. Pick one per project and keep it.
- Elevation: at most 3 shadow levels.
- Buttons: one primary per screen area; 44–48px high; 16–24px horizontal padding.
- Cards: 16–24px padding, 16–24px gap.

## No AI slop (user, 2026-12-25, from @gkurttech "unslop your UI")
- No default purple/indigo-to-pink gradients; pick a brand colour on purpose.
- No emoji as icons; use one real icon set (e.g. Lucide) at one stroke weight.
- No fake "live" pulsing dots, fake counters, fake activity feeds or made-up numbers/testimonials. Only show real data; empty states say so honestly.
- No glassmorphism-everything, centered-hero-plus-3-cards template, or generic "Supercharge your workflow" copy. Plain, specific words.
- Check every screen against this list before delivering.

## Ready-made components (React builds only; don't hand-roll these)
- Toasts: sonner · Command/search palette: cmdk · OTP input: input-otp · Animated numbers: number-flow · Carousel: embla-carousel · Drag and drop: dnd-kit · Date picker: react-day-picker · File upload: react-dropzone · Tables: TanStack Table · Tooltips/popovers: floating-ui.
- For plain static HTML sites, keep them light; don't pull React in just for these.

## Process for every build
1. Put the token set above into a single :root block before writing components.
2. Build, then review screenshots at 360/412/1280 for off-scale spacing, cramped targets, contrast and alignment; fix before delivering.
3. Keep the Built by SKIII credit, Cloudflare Pages hosting, and app-lightness rules.

## Retrofitting existing apps
- EXCLUDED (user, 2026-12-24: "I don't want the new spacing stuff on dj ski and ski chat"): never retrofit DJ.ski or SKI CHAT with this spacing; keep their current layout.
- Do one app at a time as a preview deploy; production only on his OK.
- Swap hard-coded spacing/type to tokens; don't change features, data flows or (for DJ.ski) YouTube routes; run that app's tests/guards.
- Before/after screenshots at 360 and 412 width so he can compare.
