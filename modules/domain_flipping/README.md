# domain_flipping

Discovers expiring domains that match quality thresholds and flags them to a
human review queue for potential purchase and resale.

## What it does

- Queries expireddomains.net (authenticated) and the GoDaddy Auctions API.
- Optionally enriches candidates with DataForSEO or SEMrush traffic/backlink
  metrics.
- Filters by:
  - `DOMAIN_MIN_DA` — minimum domain authority
  - `DOMAIN_MIN_BACKLINKS` — minimum referring backlink count
  - `DOMAIN_MIN_TRAFFIC` — minimum monthly traffic estimate
- Scores each passing domain and writes a candidate row into the
  `domain_watchlist` table for human review.

## Required API keys

| Variable                                   | Purpose                        |
| ------------------------------------------ | ------------------------------ |
| `EXPIREDDOMAINS_USERNAME/PASSWORD`           | Authenticated scraping         |
| `GODADDY_API_KEY/SECRET`                     | Auction listings               |
| `NAMECHEAP_API_USER/KEY`                     | Optional alternative registrar |
| `DATAFORSEO_LOGIN/PASSWORD`                  | Traffic + backlinks data       |
| `SEMRUSH_API_KEY`                            | Alternative traffic data       |

## Supervision cadence

**Monthly.** The supervisor reviews candidate hit rate, resale outcomes, and
may recommend threshold tuning.

## Run locally

```bash
python -m modules.domain_flipping.main
```
