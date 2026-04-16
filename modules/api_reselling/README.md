# api_reselling

A thin metered wrapper around one or more upstream APIs. Issues per-customer
API keys, enforces quotas, and records usage so it can be billed.

## What it does

- Accepts HTTP POST requests with an `x-api-key` header.
- Validates the key against `API_RESELLING_KEYS`.
- Looks up the upstream URL for the requested endpoint via
  `API_RESELLING_UPSTREAMS` (a JSON object of `endpoint -> URL`).
- Forwards the payload, meters the call into `module_metrics`, and returns
  the upstream response.
- Intended deployment: Vercel or Railway as a serverless function, but the
  module also runs as a long-lived service for local development.

## Required API keys

Keys are defined per upstream by the operator. Configure:

| Variable                   | Purpose                                   |
| -------------------------- | ----------------------------------------- |
| `API_RESELLING_KEYS`         | Comma-separated list of customer keys     |
| `API_RESELLING_UPSTREAMS`    | JSON map of `endpoint -> upstream URL`    |
| `API_RESELLING_PORT`         | Listen port (default `8080`)              |

## Supervision cadence

Every **3–5 days.** The supervisor reviews per-endpoint margin, error rates,
and quota violations, and may recommend new pricing tiers or endpoint
additions.

## Run locally

```bash
python -m modules.api_reselling.main
```

## Deploy

```bash
npm run deploy:api-reselling:vercel
```
