---
name: skiii-bug-triage
description: Handle a bug report on any SKIII app (from his message, a "Report a bug" email, a failing job) - reproduce, find the root cause before fixing, regression test, preview, ship, tell the reporter.
---
# SKIII bug triage

## Intake (write these 6 lines first)
1. App + version + platform (web/APK, Android version, phone model if known).
2. What the person did, what they expected, what happened (their words).
3. When, and how often (always / sometimes / once).
4. Severity: **P0** app unusable or data lost/leaked, download broken · **P1** a core behaviour broken · **P2** something wrong with a workaround · **P3** cosmetic.
5. Who reported (him, a user email, Control Room alert).
6. Core behaviours that could be touched by the fix.

## Steps
1. **Reproduce** on the live version (same width/device class; throttle to 3G; Android WebView if APK). Can't reproduce = list what you tried and ask for ONE missing detail.
2. **Root cause before fix** (see community superpowers/systematic-debugging): read the error/log, find the exact line, explain why it happens in one sentence. No guess-fixes.
3. **Regression test first:** a test that fails now and will pass after the fix (add to the app's suite).
4. **Fix the smallest thing** that removes the cause. Don't refactor around it. Don't drop features.
5. **Run the full suite + parity** (skiii-qa-gates): 0 failed, not slower, core behaviours ticked.
6. **Preview deploy**, verify the bug is gone there, screenshots. P0 with a standing go-ahead for that app can go straight to production after preview verification; otherwise show him first.
7. **Ship**, record deploy + rollback ids; if an APK is needed follow skiii-android-release (new versionCode).
8. **Close the loop:** reply/draft to the reporter (drafts to outsiders need his OK), note the fix in the app notes ("bug → cause → fix → test name") and the daily log.

## Common SKIII causes to check first
- Service worker serving an old cache (bump the SW version string).
- Production deploy without the APK or verification file (404 download, lost Search Console).
- `_headers`/`_redirects` not sent by the shared deploy script.
- Free Cloudflare KV daily write cap hit (shared by several apps) → features silently fail; move to static files or Durable Objects.
- Notification/mic/location permission never granted on Android 13+ (ask at the right moment, show a Settings pill when off).
- Audio focus fights on Android (DJ.ski must never request native audio focus).
- Old Android WebView missing a modern JS/CSS feature.
- Time zone (browser in US Eastern vs user in Lagos).

## Never
Ship a fix without a test · "fix" by removing the feature · close a P0/P1 without verifying on the live link · blame the user's phone without proof.
