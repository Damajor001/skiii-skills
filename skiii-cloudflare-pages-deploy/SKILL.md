---
name: skiii-cloudflare-pages-deploy
description: Deploy a SKIII site or app to Cloudflare Pages - preview branch first, production only on OK, record the rollback deployment id, send _headers/_redirects correctly, verify every link with curl.
---
# SKIII Cloudflare Pages deploy

## When to use
Every site/app release: portfolio (builtbyskiii), DJ.ski, SKI CHAT, LightCover, Feng, CoverChat, KAMIKAZE, Major's Dynasty Hub, client sites, demo sites. Hosting is ALWAYS Cloudflare Pages with a clean `<name>.pages.dev` (never github.io: blocked on his network).

## Inputs
- Pages project name and the folder to upload (the built `dist/` or `site/`).
- Current production deployment id (this becomes the rollback).
- Whether you have his OK (or a standing go-ahead) for production.

## Tools in the agent sandbox
- `python3 /workspace/work/cfpages/deploy_pages.py <project> <dir> [branch]` - direct upload, no wrangler. Branch `main` = production; any other branch = preview at `https://<branch>.<project>.pages.dev`. It refuses a preview deploy onto the production branch. It sends `_worker.js` and `_routes.json` as form fields.
- **GOTCHA: this shared script uploads `_headers` and `_redirects` as plain files, so Cloudflare ignores them.** For any site that relies on `_headers` or `_redirects` (DJ.ski: Google verification file served at its exact .html address; cache headers), use the app's own uploader that sends them as form fields: DJ.ski `scripts/pages-upload-gw.py`. Check: after deploy, `curl -sI` a redirected path and a header-controlled path.
- Outside the sandbox: Cloudflare dashboard > Workers & Pages > project > Create deployment (upload folder), or the GitHub Actions "Deploy SKIII site" job (production needs `YES` typed; it blocks when GitHub copy differs from live, would drop APK links, has secrets, or a file is over 25 MiB).

## Steps
1. **Build** and run the app's tests (skiii-qa-gates). Make sure the folder has `index.html`, the current APK (if the site serves one), the Built by SKIII credit, the feedback/bug buttons, and no secrets (`grep -rE "s[k]-[A-Za-z0-9]{16}|gh[p]_|AI[z]a|BEGIN .*PRIVATE KEY" <dir>` → empty).
2. **Get the rollback id** before anything: list deployments (dashboard or API `GET /accounts/<acct>/pages/projects/<project>/deployments`) and note the current production id.
3. **Preview deploy:** `deploy_pages.py <project> <dir> preview` (or a named branch like `seo`, `stage2`). Note the printed URL and deployment id.
4. **Verify the preview** (see Verify below) and take screenshots at 360/412/1280.
5. **Show him** the preview link + score. Wait for OK (unless a standing go-ahead covers this app/stage).
6. **Production deploy:** same folder, branch `main`. Note the new deployment id.
7. **Verify production** the same way.
8. **Record** in the app notes and the daily log: "production <new id> (rollback <old id>)", version, what changed.
9. **Rollback if anything is wrong:** dashboard > Deployments > the rollback id > "Rollback to this deployment" (or redeploy the backup folder). Then tell him what happened.

## Verify (copy these)
```
curl -s -o /dev/null -w "%{http_code} %{content_type} %{size_download}\n" https://<project>.pages.dev/
curl -s https://<project>.pages.dev/ | grep -c "Built by SKIII"          # >= 1
curl -sI https://<project>.pages.dev/download/<file>.apk | grep -i -E "HTTP|content-length|content-type"
curl -sI https://<project>.pages.dev/some-missing-page                    # know what 404 does (SPA fallbacks answer 200)
curl -sI https://<project>.pages.dev/<redirected-path>                    # 301/308 if _redirects matters
```
Check every link on the page returns 200 (a small script that pulls all href/src and curls them), the service-worker version string changed if the app has one, and the page has no horizontal scroll at 360px.

## Gotchas learned
- Files starting with `.` and `*.bak*` are skipped by the uploader (except `.well-known`).
- A production deploy replaces the WHOLE site: if the APK, Google verification file (e.g. `google3b8fb5f6ff43dd92.html` on DJ.ski) or staged demo files are not in the folder, they disappear. Always deploy from the full current folder.
- Do not add a `404.html` to DJ.ski for now: it broke the Google verification file URL.
- The free Cloudflare KV write cap (1,000/day) is shared by several apps (DJ.ski, ski-hear, SUPERCHAT relay, demos). New work should avoid KV writes; prefer static files.
- Some sites are updated only by hand (Oasis, mdh-demos, estate pages): read their `RUN_ME.md` in `apps/<name>/`.
- Previews of private tools (Control Room) stay on preview links by design; do not promote them.

## Quality gate
- [ ] preview verified before production  - [ ] rollback id written down  - [ ] all links 200  - [ ] APK link + size + sha256 correct
- [ ] _headers/_redirects actually applied (curl)  - [ ] Built by SKIII present  - [ ] no secrets in the upload

## Never
Deploy to production without OK/standing go-ahead · deploy without a rollback id · use github.io · drop the APK or verification file · commit the Cloudflare token anywhere.
