---
name: remotion-video
description: Make MP4 videos from React with Remotion in the sandbox - scaffold, frame-driven animation, render stills to check, render, ffmpeg check.
---
> Exported 31 Dec 2026 from the agent's custom skills. The upstream remotion-dev/skills repo is under the Remotion License (not MIT), so it is NOT copied into community/; fetch its files raw as below.

# Remotion video (source: github.com/remotion-dev/skills, skill remotion-best-practices)

Remotion builds MP4s from React components. Reference files live in the repo; fetch the one you need raw from
https://raw.githubusercontent.com/remotion-dev/skills/main/skills/remotion-best-practices/<sub>/REFERENCE.md
Subfolders: remotion-create (new project/video, video-layout.md, tailwind.md), remotion-markup (React markup best practices, matting), remotion-captions (display, import SRT, transcribe), remotion-elements, remotion-maps, remotion-multimedia (trim/crop/metadata), remotion-render, remotion-studio, remotion-saas, remotion-docs, remotion-license, remotion-upgrade, remotion-interactivity.

## Workflow in the sandbox
1. New video: load remotion-create REFERENCE.md first, then scaffold (e.g. `npx create-video@latest --yes --blank <dir>`), install deps.
2. Write compositions following remotion-markup guidance: frame-driven animation with useCurrentFrame/interpolate/spring, no CSS transitions; set width/height/fps/durationInFrames per platform (Telegram/X/Shorts 1080x1920 vertical, X landscape 1920x1080, 30fps).
3. Captions: remotion-captions REFERENCE.md.
4. Render stills to check frames (`npx remotion still <id> --frame=N out.png`) and look at them.
5. Render the MP4 (`npx remotion render <id> out/video.mp4`); check it with ffprobe/ffmpeg; long clips use the chunked runner in skiii-promo-clips.
6. Preserve his edits made outside the conversation.

## Sandbox quirks (learned 2026-12-07)
- Chrome headless needs: export LD_LIBRARY_PATH=/workspace/work/pwlibs/usr/lib/aarch64-linux-gnu:/workspace/work/pwlibs/lib/aarch64-linux-gnu before npx remotion.
- Only 2 cores: --concurrency=2 max; add --timeout=90000 (or 120000). 20 s at 1080x1920 renders in ~2 min.
- Reuse node_modules from /workspace/work/sc-promo20 (remotion 4.0.380, react 19) instead of fresh installs.
- Edge-TTS (pip edge-tts) only connects with proxy env removed: env -u HTTP_PROXY -u HTTPS_PROXY -u http_proxy -u https_proxy -u ALL_PROXY -u all_proxy python3 ... (Channel clips are music only now: no voiceover.)

## Notes
- Remotion is free for individuals and companies up to 3 people; check remotion-license before client/commercial work at larger scale.
- Use original visuals and each app's real logo/font (see skiii-promo-clips).
- Pair with frontend-design and copywriting for look and on-screen text.
