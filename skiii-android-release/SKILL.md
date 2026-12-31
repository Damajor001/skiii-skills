---
name: skiii-android-release
description: Build, sign, verify and publish a SKIII Android APK (Capacitor/WebView apps) - versionCode bump, same keystore forever, Play Protect-safe permissions, sha256 + size check, /download/ page, Built by SKIII splash.
---
# SKIII Android release

## When to use
Any new APK for a SKIII app (DJ.ski, SKI CHAT, SUPERCHAT, KAMIKAZE, LightCover, CoverChat, Feng, Ski's Desert Oasis, Control Room) or any change to a /download/ page.

## Inputs you need before starting
- The app's notes file (brain/apps/<app>.md) and its project brief: current public version, current **versionCode**, package name, keystore folder, cert fingerprint prefix, build script.
- What changed (changelog in plain words, true facts only).
- Whether this is a PREVIEW APK (private link) or a RELEASE (public /download/). Release needs his OK or a standing go-ahead for that app.

## Hard rules (never break)
1. **Never create, change, rotate or re-generate a keystore.** Every build of an app is signed with that app's existing key (each app has its own folder, e.g. `android-keystore/` or `keystore/<app>-release.jks`). A new key = users cannot update = broken app. If the key is missing, STOP and tell him.
2. **versionCode only goes up.** Read the last code from the app notes (they say "next versionCode >= N"). Never reuse a code, even for a private preview, because a preview someone installed blocks a lower release.
3. **Play Protect-safe permissions (Nigeria).** The main/public edition must NOT declare: an AccessibilityService, a NotificationListenerService, READ_SMS / RECEIVE_SMS / SEND_SMS. Google Play Protect's enhanced fraud protection blocks sideloaded APKs with these in Nigeria. Anything needing them lives in a separate private edition (e.g. SUPERCHAT "Hands") that only goes on his own phone, with a HIGHER versionCode plan noted.
4. **No keystores, APKs, .env or signing passwords in git.** APKs are hosted on Cloudflare Pages, never committed.
5. **"Built by SKIII"** shows on the app's native loading/splash screen (gold sound-wave wordmark, animation always plays).
6. Never re-add something the notes say broke a build (example: DJ.ski must never request native audio focus; it broke vc19).

## Steps
1. **Read** the app notes; write the core-behaviour checklist (skiii-build-procedure 7a) and the target versionName + versionCode.
2. **Bump** versionName/versionCode in the build config or env (many SKIII build scripts read env vars, e.g. `CC_VERSION_CODE=2 CC_VERSION_NAME=1.1 scripts/build.sh`).
3. **Environment** (agent sandbox): `JAVA_HOME=/workspace/work/androidsdk/jdk-21.0.13.1+2`, `ANDROID_HOME=/workspace/work/androidsdk/sdk`, `GRADLE_USER_HOME=/workspace/work/gradle-home`; build-tools `36.1.0`. Build with `./gradlew assembleRelease`, log to build/build.log, fail loudly if not "EXIT 0".
4. **Copy** the release APK to `dist/<app>-v<version>.apk`. Never publish a `*-preview.apk` to the public link.
5. **Verify signature and cert:**
   `apksigner verify --verbose --print-certs dist/<file>.apk` → v2 (+v3) verified, and the SHA-256 cert digest starts with the prefix in the app notes. Different cert = STOP.
6. **Verify package + version:** `aapt2 dump badging <apk>` → package name, versionCode, versionName exactly as planned.
7. **Permission audit:** `aapt2 dump permissions <apk>` and `aapt2 dump xmltree <apk> --file AndroidManifest.xml | grep -i -E "accessibility|notificationlistener|SMS"` → must be empty for the public edition.
8. **Size + hash:** `stat -c %s` and `sha256sum`. Compare size with the last release; a jump of more than ~30% needs a reason (DJ.ski lean build is ~5 MB, small WebView apps 40-250 KB).
9. **Splash check:** install on an emulator if available, or unzip and check the splash layout/asset contains the Built by SKIII wordmark. If not phone-tested, say "not phone-tested" in the report. Never claim it was.
10. **Preview first:** deploy the site with the APK to a preview branch (skiii-cloudflare-pages-deploy), give him the preview APK link.
11. **Release (on OK):** publish to `/download/`: the page shows version, versionCode, size (KB/MB), SHA-256, date (Lagos), "Android 7 or newer" (or the real minSdk), install steps and Play Protect help. Use the app's publish script when it has one (e.g. Feng `scripts/publish_to_site.sh dist/<apk> <code>` refuses preview APKs, fills the template and fails on any unfilled `{{`).
12. **Every later production deploy of that site must carry the current APK** (the deploy uploads the whole folder; a missing APK = 404 download link). Note in the app file: "every production deploy carries vcN; next versionCode >= N+1".
13. **Record** in the app notes: version, versionCode, bytes, sha256, cert prefix, deploy id + rollback id, tested or not.

## Install-help text (reuse on download pages and posts)
- "App not installed": uninstall the old version first, then install again.
- "Blocked" or "unknown apps": Settings > Apps > (browser or Telegram) > Install unknown apps > Allow.
- Play Protect warning: tap More details, then Install anyway.
- "There was a problem parsing the package": the download did not finish, download again.

## Quality gate (score with skiii-qa-gates, 89+)
- [ ] same cert as before  - [ ] versionCode higher than every earlier build  - [ ] no blocked permissions in public edition
- [ ] sha256 + size on the page match the file served (`curl -sI` size, download and `sha256sum`)
- [ ] download link returns 200 with `application/vnd.android.package-archive`
- [ ] Built by SKIII on splash  - [ ] core behaviours still work  - [ ] app works offline/slow data as before

## Never
Change a keystore · lower or reuse a versionCode · put an APK or key in git · ship Accessibility/notification-listener/SMS in a public APK · say "tested on phone" when it was not · post the APK publicly without his OK.
