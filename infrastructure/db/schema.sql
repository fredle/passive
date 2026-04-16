-- Autonomous Income System database schema.
-- Supabase-compatible (vanilla Postgres 14+).

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Per-module KPI time series.
CREATE TABLE IF NOT EXISTS module_metrics (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ts          TIMESTAMPTZ NOT NULL DEFAULT now(),
    module      TEXT NOT NULL,
    name        TEXT NOT NULL,
    value       DOUBLE PRECISION NOT NULL,
    tags        JSONB NOT NULL DEFAULT '{}'::jsonb
);
CREATE INDEX IF NOT EXISTS module_metrics_module_ts_idx
    ON module_metrics (module, ts DESC);
CREATE INDEX IF NOT EXISTS module_metrics_name_idx
    ON module_metrics (name);

-- Claude supervisor recommendations awaiting human review.
CREATE TABLE IF NOT EXISTS review_queue (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ts              TIMESTAMPTZ NOT NULL DEFAULT now(),
    module          TEXT NOT NULL,
    priority        TEXT NOT NULL CHECK (priority IN ('low', 'medium', 'high')),
    recommendations JSONB NOT NULL,
    revised_script  TEXT,
    status          TEXT NOT NULL DEFAULT 'pending'
                    CHECK (status IN ('pending', 'approved', 'rejected', 'applied')),
    reviewed_at     TIMESTAMPTZ,
    reviewer        TEXT
);
CREATE INDEX IF NOT EXISTS review_queue_status_idx
    ON review_queue (status, ts DESC);

-- Candidate expiring domains surfaced by domain_flipping.
CREATE TABLE IF NOT EXISTS domain_watchlist (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ts                  TIMESTAMPTZ NOT NULL DEFAULT now(),
    domain              TEXT NOT NULL UNIQUE,
    source              TEXT NOT NULL,
    domain_authority    INTEGER,
    backlinks           INTEGER,
    traffic             INTEGER,
    score               DOUBLE PRECISION,
    auction_end         TIMESTAMPTZ,
    status              TEXT NOT NULL DEFAULT 'candidate'
                        CHECK (status IN ('candidate', 'bidding', 'won', 'lost', 'ignored'))
);
CREATE INDEX IF NOT EXISTS domain_watchlist_status_idx
    ON domain_watchlist (status, score DESC);

-- Crypto trades placed by crypto_arbitrage.
CREATE TABLE IF NOT EXISTS trade_history (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ts              TIMESTAMPTZ NOT NULL DEFAULT now(),
    symbol          TEXT NOT NULL,
    buy_exchange    TEXT NOT NULL,
    sell_exchange   TEXT NOT NULL,
    buy_price       DOUBLE PRECISION NOT NULL,
    sell_price      DOUBLE PRECISION NOT NULL,
    size_usd        DOUBLE PRECISION NOT NULL,
    fees_usd        DOUBLE PRECISION NOT NULL DEFAULT 0,
    pnl_usd         DOUBLE PRECISION,
    status          TEXT NOT NULL DEFAULT 'pending'
                    CHECK (status IN ('pending', 'executed', 'failed', 'cancelled'))
);
CREATE INDEX IF NOT EXISTS trade_history_ts_idx ON trade_history (ts DESC);

-- Published affiliate pages and their performance over time.
CREATE TABLE IF NOT EXISTS affiliate_page_performance (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ts              TIMESTAMPTZ NOT NULL DEFAULT now(),
    keyword         TEXT NOT NULL,
    url             TEXT NOT NULL,
    impressions     INTEGER NOT NULL DEFAULT 0,
    clicks          INTEGER NOT NULL DEFAULT 0,
    conversions     INTEGER NOT NULL DEFAULT 0,
    revenue_usd     DOUBLE PRECISION NOT NULL DEFAULT 0,
    search_position DOUBLE PRECISION
);
CREATE INDEX IF NOT EXISTS affiliate_page_performance_keyword_idx
    ON affiliate_page_performance (keyword, ts DESC);
