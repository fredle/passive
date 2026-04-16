# ai_content_licensing

Bulk generates images from prompt templates and uploads them to stock
marketplaces as AI-generated content.

## What it does

- Expands a set of prompt templates across a list of variants to produce
  batches of candidate prompts.
- Generates an image per prompt using Replicate or fal.ai (configurable via
  `AI_IMAGE_PROVIDER`).
- Uploads each image to both Adobe Stock and Shutterstock contributor APIs.
- Always tags assets as `ai-generated` per each marketplace's policy.
- Records `asset_uploaded` metric rows keyed by marketplace asset IDs.

## Required API keys

| Variable                         | Purpose                           |
| -------------------------------- | --------------------------------- |
| `REPLICATE_API_TOKEN`              | Image generation (default)        |
| `FAL_KEY`                          | Alternative image generation      |
| `STABILITY_API_KEY`                | Optional third provider           |
| `ADOBE_STOCK_API_KEY`              | Contributor uploads               |
| `ADOBE_STOCK_CONTRIBUTOR_ID`       | Contributor uploads               |
| `SHUTTERSTOCK_API_TOKEN`           | Contributor uploads               |
| `SHUTTERSTOCK_CONTRIBUTOR_ID`      | Contributor uploads               |

## Supervision cadence

**Weekly.** The supervisor reviews acceptance rate per marketplace and per
template, and may recommend prompt/template changes.

## Run locally

```bash
python -m modules.ai_content_licensing.main
```
