---
name: skiii-naija-first-global
description: Build everything for the world with Nigeria as first-class default - English + Pidgin/Yoruba/Igbo/Hausa, naira, Lagos/West Africa time, low data, old Androids, power cuts - while working anywhere.
---
# SKIII Naija-first, global

His rule (29 Dec 2026): "Everything I build is for the world but my immediate environment first." Never Nigeria-only, never Nigeria-last.

## Language
- UI language picker with **English, Nigerian Pidgin, Yoruba, Igbo, Hausa** as first-class choices, then any language the device reports (`navigator.languages`) with English fallback.
- Pidgin is a real language, written naturally ("Wetin you wan play?"), not a joke voice. Get native-speaker phrasing where possible; mark machine-translated strings for review.
- Yoruba/Igbo diacritics must render (fonts with full Latin Extended; test ẹ ọ ṣ ń).
- Voice features: accept accented English and Pidgin; never fail silently on a language - show a clear message and a text path.
- No apologetic or playful disclaimers about being Nigerian.

## Money and units
- Naira (₦, NGN) as default for Nigerian users with correct formatting (₦450,000), the user's own currency elsewhere (`Intl.NumberFormat`). Never hard-code $ for local prices.
- Time: Africa/Lagos (WAT) by default for NG, device time zone otherwise. Dates "31 Dec 2026" style.
- Phone numbers: accept +234 and local 0-prefixed formats; never require a phone number to use the app unless essential.

## Network, power, device
- **Low data:** first load small (aim <300 KB for web apps before media), lazy-load media, cache with a service worker, show cached content offline, retry with backoff, an honest "you're offline" banner. Never stream big video by default.
- **Power cuts:** save state often (localStorage/IndexedDB), resume after the phone dies, never lose a typed message.
- **Old/low-RAM Android** (Android 7+, Infinix/Tecno class, old WebView): no heavy 3D by default, transforms/opacity animations only, test at 360 px, avoid features that need the newest Chrome.
- **Sideloaded APKs:** Play Protect rules (skiii-android-release) - no Accessibility/notification-listener/SMS in public builds.
- **Shared phones and no accounts:** let people try without sign-up; codes or links instead of phone numbers where possible.

## Local life, global path
- Design for local realities (NEPA/generator/solar/inverter, DisCo bands, danfo, WhatsApp-first sharing, mobile money) but always give a path for people without them (no generator, not in Lagos, not in Nigeria). Example he rejected: a Gen Meter that assumed everyone owns a generator.
- Share flows: WhatsApp first, then Telegram, X, copy link.
- Copy: no Lagos in his personal bio; app copy may name real local things when the feature is local.

## Checklist (add to every stage plan)
- [ ] 5 Nigerian languages + device language fallback  - [ ] ₦ and local currency formatting  - [ ] WAT + device time
- [ ] works offline / on 3G  - [ ] survives a power cut mid-task  - [ ] Android 7 + 360 px  - [ ] a path for users outside Nigeria
- [ ] no Nigeria-only assumption  - [ ] no Play Protect-blocked permissions

## Never
Ship English-only when the app talks to people · assume a generator, a bank app or fast data · treat Pidgin as comedy · make Nigeria the only market.
