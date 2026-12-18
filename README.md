Run python3 build.py in this folder to regenerate 12 HTML pages. Serve dist at the domain root. Run mkdir -p ../outputs && python3 preview.py for the standalone offline copy. Edit sections.py for custom headline paths, reviews and gallery captions, build.py for services and shared content, and dist/style.css and dist/app.js for presentation and behavior. Photos come from the Two Friends gallery, stored locally in AVIF. The hero and patio tile are illustrative AI artwork. Google profile https://share.google/gUWRoX1sQpq8Z5ZCP checked Dec 16, 2026. Rating and excerpts are static. Refresh in sections.py. The estimate form sends requests directly to the business email through a Cloudflare Pages Function and a private email Worker; no CRM or form database is used.

## Cloudflare Pages deployment

Create a **private** GitHub repository, commit the contents of this folder at its root, and connect it to Cloudflare Pages via Git integration. Use the Free plan. Settings:

- Production branch: `main`
- Framework preset: None
- Root directory: repository root
- Build command: `python3 build.py`
- Build output directory: `dist`

The build regenerates all 12 pages; the only form build variable is the public TURNSTILE_SITE_KEY. No secrets belong in Git. Cloudflare supports the original directory-based URL paths (e.g. `/services/`). Use a preview branch for edits and review its deployment before merging to `main`.

## Domain migration

After verifying the Pages deployment, add `twofriendslandscaping.com` as a Cloudflare DNS zone and verify that existing email and other service records are preserved. Connect the apex and `www` custom domains in Pages and use Cloudflare's assigned nameservers in Wix. Keep the domain registered with Wix; do not cancel the Wix hosting subscription until the custom domain, SSL, contact links and mail behavior are verified. The contact form still opens the visitor's email app; Wix Bookings is not integrated.


## Estimate request form
The form submits to /api/estimate in the Pages Functions directory. Configure the production Pages service binding ESTIMATE_MAILER to the private Worker two-friends-estimate-mailer, and set the public TURNSTILE_SITE_KEY as a build variable. Configure Cloudflare Turnstile for the apex, www and Pages production host with action estimate. Set TURNSTILE_SECRET as a Worker secret and restrict EMAIL to the verified company email. Enable outbound email for forms.twofriendslandscaping.com. Worker deployment configuration and source are in worker/. Keep workers.dev and preview URLs disabled so the Worker is only called by the Pages service binding. A submission succeeds only after Cloudflare accepts its email, and failed submissions preserve the entered fields. Check the company inbox with a labeled end-to-end test before enabling the form in production.
