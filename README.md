# Bioseutica Ingredient Library

Static SEO knowledge hub for the Bioseutica group's ingredients. It is published by Bioseutica and built and maintained by Ferrari Digital Studio.

## Structure

- `content/`: all copy as Python data (`products_*.py`, `applications.py`, `guides.py`) plus `about.html` and `privacy.html`
- `templates/`: Jinja2 templates
- `static/`: CSS, JS and favicon
- `build.py`: renders everything into `public/`, including `sitemap.xml`, `robots.txt` and `llms.txt`
- `public/`: built output. It is committed, and Vercel serves it as-is with no build step.

## Edit and publish

```bash
pip install jinja2
python3 build.py --base https://bioseuticaingredients.com
git add -A && git commit -m "..." && git push   # Vercel deploys on push
```

The base URL sets canonical tags, the sitemap and `llms.txt`. Change it if the production domain changes.

## Request form

The form posts to the Supabase edge function `ingredient-hub-request` in the Agency-OS project. Each submission:
- inserts a row into `outbound.inbound_requests` (service-role only, RLS on, no public policies)
- adds an `inbound_request` row to `outbound.signals` when a company domain is known
- POSTs to `NOTIFY_WEBHOOK_URL`, if that function secret is set (used for the email ping)

The function's CORS allowlist is `bioseuticaingredients.com`, `bioseutica-ingredient-library*.vercel.app` and localhost. Add other origins with the `ALLOWED_ORIGINS` secret (comma-separated).

## Content rules

- Copy is original. Do not paste text from bioseutica.com, because duplicate content undercuts the point of the site.
- Every factual claim must trace to a Bioseutica product page or a well-established reference.
- Claims about health or efficacy stay at the level Bioseutica publishes, are framed as study results, and carry the B2B disclaimer.
