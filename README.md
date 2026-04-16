# Autonomous Income System

A multi-module passive income automation platform with Claude-supervised optimisation.
Each module operates independently while a central supervisor uses the Anthropic API
to inspect metrics, propose tuning, and optionally rewrite module source on a
per-module cadence.

## Project Overview

The system runs five revenue modules concurrently. Each module logs KPIs to a
shared Postgres database. The supervisor reads those metrics, reads the module's
own `main.py`, and asks Claude for recommendations. Proposed changes land in a
`review_queue` table for human approval before anything is applied.

## Modules

| Module                  | Purpose                                                     | Supervision cadence |
| ----------------------- | ----------------------------------------------------------- | ------------------- |
| `crypto_arbitrage`      | Cross-exchange spread scanning and execution via CCXT       | Every 2–4 hours     |
| `affiliate_content`     | SEO comparison pages backed by Amazon PA-API + Anthropic    | Weekly              |
| `api_reselling`         | Thin metered wrapper around upstream APIs                   | Every 3–5 days      |
| `ai_content_licensing`  | Bulk AI image generation, uploaded to stock marketplaces    | Weekly              |
| `domain_flipping`       | Expiring domain candidate discovery and scoring             | Monthly             |

## Quick Start

```bash
git clone <this-repo>
cd autonomous-income-system
cp .env.example .env          # fill in API keys
pip install -r requirements.txt
npm install
docker compose up -d postgres
psql $DATABASE_URL -f infrastructure/db/schema.sql
python -m supervisor.schedules
```

To run a single module manually:

```bash
python -m modules.crypto_arbitrage.main
```

To bring up the full stack (Postgres + supervisor + every module container):

```bash
docker compose up --build
```

## Environment Setup

All required API keys are listed in `.env.example`. Copy it to `.env` and populate
each variable. Secrets can alternatively be managed with Doppler; the
`DOPPLER_TOKEN` variable enables that path.

The core variables are:

- `ANTHROPIC_API_KEY` — required by the supervisor and `affiliate_content`
- `DATABASE_URL` — Postgres connection string (Supabase-compatible)
- `NTFY_TOPIC` — push notification channel for errors and high-priority flags

Per-module keys are documented in each module's own README.

## Claude Supervision Loop

1. APScheduler in `supervisor/schedules.py` triggers a supervisor run for a module
   on its cadence (e.g. crypto every 3h, domains monthly).
2. `supervisor/claude_supervisor.py` pulls the latest metrics from the
   `module_metrics` table and reads the module's current `main.py`.
3. Both are sent to Claude with a prompt asking for prioritised optimisations and,
   when justified, a revised script.
4. The response is written to the `review_queue` table with a status of `pending`.
5. A human reviews, approves or rejects, and applies changes. High-priority flags
   trigger an `ntfy.sh` notification immediately.

No code change from Claude is applied without human approval. The loop is advisory
by default.

## Repository Layout

```
autonomous-income-system/
├── modules/               # independent revenue modules
├── supervisor/            # Claude-driven optimisation loop
├── infrastructure/        # db schema, secret templates
├── shared/                # logger, metrics, notifier utilities
├── docker-compose.yml
├── requirements.txt
├── package.json
└── .env.example
```
