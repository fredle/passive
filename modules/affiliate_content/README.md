# affiliate_content

Generates SEO-optimised product comparison articles, backed by live Amazon
product data, and publishes them to WordPress or as static markdown for
Cloudflare Pages.

## What it does

- Iterates through a configurable keyword list (`AFFILIATE_KEYWORDS`).
- For each keyword, queries Amazon PA-API for current product data.
- Asks Claude (Anthropic API) to produce a long-form comparison article with a
  comparison table, pros/cons, and a buying verdict.
- Publishes the result either to a WordPress site via the REST API or as
  static markdown to a Cloudflare Pages repo.
- Records `affiliate_page_performance` rows over time to track clicks and
  conversions.

## Required API keys

| Variable                       | Purpose                              |
| ------------------------------ | ------------------------------------ |
| `ANTHROPIC_API_KEY`              | Article generation                   |
| `AMAZON_PAAPI_ACCESS_KEY`        | Product lookup                       |
| `AMAZON_PAAPI_SECRET_KEY`        | Product lookup                       |
| `AMAZON_PAAPI_PARTNER_TAG`       | Commission attribution               |
| `AWIN_API_TOKEN`                 | Optional alternative affiliate network |
| `WORDPRESS_URL`                  | WP REST API endpoint                 |
| `WORDPRESS_USERNAME`             | WP auth                              |
| `WORDPRESS_APP_PASSWORD`         | WP auth                              |
| `CLOUDFLARE_PAGES_TOKEN`         | Static deploy target                 |

## Supervision cadence

**Weekly.** The supervisor reviews search rank, click-through, and conversion
data, and may recommend keyword changes, article length tuning, or prompt
updates.

## Run locally

```bash
python -m modules.affiliate_content.main
```
