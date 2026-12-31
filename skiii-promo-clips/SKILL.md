---
name: skiii-promo-clips
description: Make official full-frame 1080x1920 promo clips for SKIII apps - real app logos and fonts, music only (no voice), blur private/location text, chunked Remotion rendering, contact-sheet check, size/length limits.
---
# SKIII promo clips

## What he loves (match this)
Official-looking, full-frame vertical clips: each app's REAL logo and its OWN font, real screen recordings of the live app, confident pace, **music only - NO voiceover** (31 Dec 2026: "Don't add voice").

## What he rejected (never repeat)
Made-up logos or letter boxes, handwritten/fake fonts, silent GIF-like clips, flat or weak voiceover, any voiceover on channel clips, letterboxed small recordings.

## Specs
- 1080x1920, 30 fps, H.264 high profile, yuv420p, `-movflags +faststart`, AAC music (~-14 LUFS, no clipping).
- Length 24-32 s per app (Telegram/X/Status friendly). File size target ≤8 MB (WhatsApp/Telegram preview friendly; Oasis-type 3D footage may go to ~10 MB, say so).
- Structure: 0-2 s logo + app name in its font / 2-24 s real app in use (full-frame, phone UI scaled to fill, never tiny) with 3-5 short on-screen lines (true features) / last 3-4 s end card: logo, app name, "Download page" URL, Built by SKIII wordmark.

## Inputs
- Real logo files (PNG/SVG at ≥512 px; a 192 px icon looks soft on end cards - find the source asset).
- The app's real font files (from its site CSS); fallback Inter only if the app has none.
- Fresh screen recordings of the LIVE app (Playwright recorder like `rec.py <app>`), or existing official app footage.
- Licensed/royalty-free music track per clip.

## Privacy pass (mandatory)
Before render, scan every recorded frame for private or location text: names, phone numbers, emails, his area/street, "Lagos" near his own info, notification content, invite codes. Blur or crop it (OCR frames, then a blur mask script such as `*_blur.py` per app). Check the blurred frames by eye.

## Chunked rendering (sandbox has 2 cores and short command time)
Render each clip in frame chunks so no single command runs too long:
- `chunks.txt`: lines `<key> <startFrame> <endFrame>` (e.g. 150-frame chunks).
- `rc.sh <key> <s> <e>`: one chunk → `out/<key>/p_<start>.mp4` with
  `npx remotion render build Promo <tmp>.mp4 --props=props/<key>.json --frames=<s>-<e> --concurrency=2 --muted --crf=16 --timeout=120000 --image-format=jpeg --jpeg-quality=90`, set `LD_LIBRARY_PATH` to the pwlibs folders first, write to `.tmp.mp4` then `mv` (so a killed render never leaves a half file).
- `next.sh`: kills stray chrome, removes `*.tmp.mp4`, loops chunks.txt skipping finished parts, stops before ~56 s elapsed and prints the next chunk; prints ALL_DONE at the end. Run it again and again until ALL_DONE.
- `mux.sh <key>`: concat the parts (`ffmpeg -f concat`) + add `audio/<key>.m4a`, `-c:v libx264 -preset veryfast -crf 22 -maxrate 3600k -bufsize 7200k -pix_fmt yuv420p -profile:v high -r 30 -shortest -movflags +faststart`.

## Check every clip (before showing him)
1. `ffprobe`: 1080x1920, 30 fps, duration in range, has audio stream, size in range.
2. **Contact sheet:** 12 frames tiled 6x2 + waveform strip (`sheet.sh <key>`). Look at it: logo real and sharp, font right, no letterbox, no private text, end card readable, no black frames, music waveform present the whole way.
3. Watch first and last 3 s at full size (frames) for cut-offs.
4. Facts on screen = features in that app version (same rule as captions).
5. Score with skiii-qa-gates; list any weak points honestly (e.g. "icon only 192 px, soft on end card").

## Never
Voiceover on channel clips · invented logos · fake UI or fake numbers on screen · private/location text left visible · posting before his OK.
