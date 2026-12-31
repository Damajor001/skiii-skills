---
name: skiii-qa-gates
description: The checks every SKIII build passes before he sees it - test suites, never-slower parity, screenshots at 360/412/1280, the 89/100 rubric, edge cases and a fresh-eyes pass.
---
# SKIII QA gates

## When to use
Before showing ANY build, stage, page, clip, post or APK. Nothing under 89/100 reaches him.

## Gate 1 - Tests (code)
- Run the app's full suite, not only the new tests. Record "passed / failed" counts (e.g. "suite 4759 passed / 0 failed"). 0 failed is required; a known-flaky test is named, not hidden.
- Apps with guards keep them green: DJ.ski `tests/guard/yt_guard.py` (YouTube routes), `tests/automix`; SUPERCHAT suite + exam (score must not go lower than the last release); LightCover proof pack.
- Add tests for every bug you fix (a test that fails before the fix).
- Long suites: split into batches so each command finishes in time; log to a file.

## Gate 2 - Parity / never slower
- The new version keeps every core behaviour (list them; tick each) and is never slower than the old one: compare first load (bytes and time on throttled 3G), time to first interaction, APK size, memory where measurable. Slower = fix or justify to him.

## Gate 3 - Screens
- Screenshots at **360, 412 and 1280** px wide (768 for big layouts), light and dark if the app has both. Look at every one: no horizontal scroll, no clipped text, no overlap, 44 px tap targets, contrast ≥4.5:1, spacing on the 8 px scale (except DJ.ski and SKI CHAT), Built by SKIII visible, APK button + Report a bug + Send feedback present where they fit.
- Reduced motion: the page still works; the Built by SKIII wordmark still animates.
- Slow data: page usable on throttled 3G; no blank screen while loading.

## Gate 4 - Facts and links
- Every number, name, version, price and claim checked against a real source. Every link curled (200). APK size + sha256 on the page = the file.
- No invented users, reviews, clients, numbers. No AI-tool/agent mentions in public copy.

## Gate 5 - Edge cases
Run the "who can't use this?" list (skiii-brainstorm step 6) plus: offline, permission denied, empty state, very long names, Pidgin text, interrupted action, double tap, back button, old Android WebView, first run vs returning user.

## Gate 6 - Fresh eyes
Re-open it as a first-time user who knows nothing: is it clear in 5 seconds what it is and what to tap? Fix anything confusing.

## Score (out of 100)
| Item | Points |
|---|---|
| Does what was asked, fully, nothing broken | 25 |
| Facts true, nothing invented | 20 |
| Looks/reads premium, design spec | 20 |
| Works on his Android, loads on slow data | 15 |
| His standing rules met (credit, hosting, buttons, no AI mentions) | 10 |
| Edge cases handled | 10 |
Under 89 → fix the weakest lines → re-score. Report: the score, one line on what was tested (and what was NOT, e.g. "not phone-tested"), and the one thing that would push it higher.

## Never
Report a score you did not earn · say "tested" for something not run · ship with a failed test · skip screenshots because "it is a small change".
