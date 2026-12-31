---
name: skiii-app-launch-checklist
description: The end-to-end checklist for launching a new SKIII app or a big version - from brainstorm to live site, APK, download page, health checks, Control Room, portfolio, channel post and LinkedIn post.
---
# SKIII app launch checklist

Use for a NEW app or a major version. Each block links to the skill that does it. Tick every line; a skipped line is written down with the reason.

## 1. Idea and plan
- [ ] skiii-brainstorm done: 3+ options, strongest version, real-user scene, who-can't-use-this, core behaviours
- [ ] stage plan with honest time estimate; previous stage kept as rollback each time

## 2. Build
- [ ] skiii-design-spec tokens (not for DJ.ski / SKI CHAT spacing) and reference-first-design direction
- [ ] skiii-naija-first-global checklist (5 languages, ₦, offline, Android 7, path for non-Nigerians)
- [ ] "Built by SKIII" on the loading/splash screen (wordmark always animates) and in the footer → builtbyskiii.pages.dev
- [ ] visible Android APK button → /download/ (hidden inside the native app and on iPhone/iPad)
- [ ] "Report a bug" + "Send feedback" → pre-filled email to hello.majorsdynastyhub@gmail.com (app, version, page, device, time) + "Copy address" fallback
- [ ] privacy line if any data is stored; no tracking beyond cookie-free analytics

## 3. Quality
- [ ] skiii-qa-gates: suite 0 failed, never slower, screenshots 360/412/1280, edge cases, fresh eyes, score ≥89

## 4. Ship
- [ ] skiii-cloudflare-pages-deploy: preview → his OK → production; rollback id recorded; clean `<name>.pages.dev`
- [ ] skiii-android-release: same key forever, versionCode up, Play Protect-safe, sha256 + size on /download/
- [ ] skiii-seo-aeo basics: title/description, OG image, sitemap, robots, llms.txt line, JSON-LD SoftwareApplication

## 5. Keep it running
- [ ] URL added to `autopilot/sites.txt` + `INDEX.md` (+ apps.json for Actions deploys) - skiii-github-autopilot
- [ ] jobs and deploys show in the Control Room - skiii-control-room-ops
- [ ] app notes file updated (version, versionCode, deploy + rollback ids, core behaviours) - backup brain picks it up tonight

## 6. Tell people (each needs his OK on exact text unless a standing go-ahead covers it)
- [ ] portfolio card / case study updated (true facts, real screenshot)
- [ ] promo clip (skiii-promo-clips, music only) + Telegram pair (skiii-telegram-channel, Muse's lane)
- [ ] LinkedIn post (skiii-linkedin-posts) once live and he is happy with it
- [ ] X post draft for Muse (no AI/agent mentions, no invented numbers)

## Never
Launch without the download page working · announce before production is verified · skip the Built by SKIII splash · count downloads/users you have not measured.
