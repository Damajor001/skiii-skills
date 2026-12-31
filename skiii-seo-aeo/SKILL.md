---
name: skiii-seo-aeo
description: SEO + AI-answer optimisation (AEO/GEO) for SKIII sites as done for builtbyskiii and DJ.ski - robots, sitemap, llms.txt, JSON-LD, head tags, guides, Search Console, Web Analytics, and a real-results-only log.
---
# SKIII SEO + AEO

## Goal
Real, measured organic and AI-answer results on his sites (first DJ.ski and builtbyskiii.pages.dev) that he can show employers. **Never invent a number; "unknown" when not measured.**

## What was already done (Dec 2026) - reuse, don't redo
- Baseline (30 Dec): no robots.txt / sitemap / llms.txt / canonical / JSON-LD; missing URLs answered 200 with the homepage; no AI citations. Kept in the SEO BASELINE file.
- Portfolio SEO live in production 30 Dec (Search Console verified with the HTML meta tag; sitemap submitted - Google first said "Couldn't fetch", which is a normal delay when the file is valid 200 application/xml).
- DJ.ski: Search Console verified with an HTML file (keep that exact file in EVERY release); SEO build with 4 guides + hub on preview `seo.dj-ski.pages.dev`, production only on his OK.
- Generators: `seo/djski/gen_pages.py` (apply on top of the current DJ.ski build; deploy with DJ.ski's uploader so `_redirects` is sent) and `seo/builtbyskiii/gen_portfolio.py` + `update_1230_night.py` (rerun both, in that order, or newer app facts are lost). Copy kept in this repo's `seo` branch.
- Cloudflare Web Analytics sites for both hosts (snippet only counts on the production hostname).
- Control Room SEO tab: `ops/seo.json`, `ops/seo.py` (live checks every 6 h, weekly rows).

## Checklist for any SKIII site
1. **Baseline first** (write it down): robots, sitemap, canonical, titles/descriptions, JSON-LD, 404 behaviour, Core Web Vitals (PageSpeed), indexed count (Search Console, or "unknown"), AI citations for 3-4 target questions.
2. **Technical:** `robots.txt` (allow all, sitemap line); `sitemap.xml` with real `lastmod`; one canonical per page; unique `<title>` (≤60 chars) and meta description (≤155); Open Graph + Twitter image (1200x630, real screenshot); `lang` attribute; real 404 (except where it breaks a verification file); fast LCP on 3G; images with width/height + alt.
3. **Structured data (JSON-LD):** Person (Neenaa Emmanuel, SKIII, sameAs his real profiles) on the portfolio; SoftwareApplication / MobileApplication for each app (name, operatingSystem Android/Web, applicationCategory, url, downloadUrl, softwareVersion); FAQPage only for real Q&A on the page; BreadcrumbList on guides. Validate (Rich Results test / schema validator). No fake ratings or reviews.
4. **llms.txt** at the root: one-paragraph who/what, then links to the key pages and guides with one line each. Update `lastmod` dates when facts change.
5. **Answer-first content:** guides that answer the real questions people ask ("how to mix songs on my phone", "free AI DJ app for Afrobeats / amapiano", "who built DJ.ski"), the answer in the first 2 sentences, then steps, then a short FAQ. True facts of the live app only. Case studies on the portfolio (/work/<app>/).
6. **Search Console:** add property, verify (HTML file or meta tag - keep it in every deploy), submit sitemap, request indexing for key pages. Bing Webmaster Tools can import from Search Console.
7. **Measure weekly (Mondays):** indexed pages, clicks, impressions (Search Console, last 7 days), visits by source (Web Analytics), AI citations (ask 2-3 answer engines the target questions, count answers that cite/link the site). Log with `python3 ops/seo.py week <site> --indexed N --clicks N --impressions N --ai N --note "..."` and the RESULTS log. Unmeasured = "unknown".
8. Preview first, production on his OK (skiii-cloudflare-pages-deploy).

## Quality gate
- [ ] baseline recorded  - [ ] robots/sitemap/llms/canonical/JSON-LD valid  - [ ] verification file/tag kept
- [ ] every claim true for the live app  - [ ] no horizontal scroll 360/1280  - [ ] results log has only measured values

## Never
Invent rankings, traffic or citations · keyword-stuff · add fake reviews/ratings in schema · drop the Search Console verification file in a deploy · add a 404.html to DJ.ski without re-checking the verification URL.

See also community skills: AgriciDaniel-claude-seo (seo-geo, seo-technical, seo-schema, seo-sitemap), coreyhaines31-marketingskills (ai-seo, schema, programmatic-seo, site-architecture), addyosmani-web-quality-skills (core-web-vitals, seo).
