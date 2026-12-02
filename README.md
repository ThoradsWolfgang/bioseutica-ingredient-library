# Egg White Science

Science and applications site for egg-white proteins and enzymes (eggwhitescience.com). It is published by Bioseutica and built and maintained by Ferrari Digital Studio.

**Positioning:** it explains the science and uses, and sends product, spec and ordering intent to bioseutica.com. It does not compete with bioseutica.com: H1s, URLs and titles lead with the science, and brand names appear only as labels. See `content/positioning.py`.

## Structure

- `content/`: all copy as Python data (`products_*.py`, `applications.py`, `guides.py`, `science.py`), positioning (`positioning.py`), search titles (`seo.py`), plus `about.html` and `privacy.html`
- `illustrations.py`: SVG icons, the egg ring chart, and the diagrams (mechanism, tryptophan, late blowing). Put `[[diagram:NAME]]` in body copy to embed one.
- `templates/`: Jinja2 templates
- `static/`: CSS, JS and favicon
- `build.py`: renders everything into `public/`, including `sitemap.xml`, `robots.txt` and `llms.txt`
- `public/`: built output. It is committed, and Vercel serves it as-is with no build step.

## Edit and publish

```bash
pip install jinja2
python3 build.py --base https://eggwhitescience.com
git add -A && git commit -m "..." && git push   # Vercel deploys on push
```

The base URL sets canonical tags, the sitemap and `llms.txt`. Change it if the production domain changes.

## Request form

The form posts to the Supabase edge function `ingredient-hub-request` in the Agency-OS project. Each submission:
- inserts a row into `outbound.inbound_requests` (service-role only, RLS on, no public policies)
- adds an `inbound_request` row to `outbound.signals` when a company domain is known
- POSTs to `NOTIFY_WEBHOOK_URL`, if that function secret is set (used for the email ping)

The function's CORS allowlist is `eggwhitescience.com`, the project's `*.vercel.app` URLs and localhost. Add other origins with the `ALLOWED_ORIGINS` secret (comma-separated).

## Content rules

- Copy is original. Do not paste text from bioseutica.com, because duplicate content undercuts the point of the site.
- Every factual claim must trace to a Bioseutica product page or a well-established reference.
- Claims about health or efficacy stay at the level Bioseutica publishes, are framed as study results, and carry the B2B disclaimer.
