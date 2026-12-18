# 2-friends-landscaping
Our new website for our Landscaping company 

Run python3 build.py in this folder to regenerate 12 HTML pages. Serve dist at the domain root. Run mkdir -p ../outputs && python3 preview.py for the standalone offline copy. Edit sections.py for custom headline paths, reviews and gallery captions, build.py for services and shared content, and dist/style.css and dist/app.js for presentation and behavior. Photos come from the Two Friends gallery, stored locally in AVIF. The hero and patio tile are illustrative AI artwork. Google profile https://share.google/gUWRoX1sQpq8Z5ZCP checked Dec 16, 2026. Rating and excerpts are static. Refresh in sections.py. Contact opens an email draft. No CRM or form storage is connected.

## Cloudflare Pages deployment

This repository contains the editable website code. Connect it to Cloudflare Pages via Git integration. Use the Free plan. Settings:

- Production branch: `main`
- Framework preset: None
- Root directory: repository root
- Build command: `python3 build.py`
- Build output directory: `dist`

The build regenerates all 12 pages; no dependencies or secrets are required. Cloudflare supports the original directory-based URL paths (e.g. `/services/`). Use a preview branch for edits and review its deployment before merging to `main`.

## Domain migration

After verifying the Pages deployment, add `twofriendslandscaping.com` as a Cloudflare DNS zone and verify that existing email and other service records are preserved. Connect the apex and `www` custom domains in Pages and use Cloudflare's assigned nameservers in Wix. Keep the domain registered with Wix; do not cancel the Wix hosting subscription until the custom domain, SSL, contact links and mail behavior are verified. The contact form still opens the visitor's email app; Wix Bookings is not integrated.
