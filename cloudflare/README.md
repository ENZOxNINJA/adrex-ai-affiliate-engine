# Cloudflare Infrastructure

ADREX uses Cloudflare as the edge and infrastructure layer rather than placing the complete AI engine at the edge.

## Current

- Cloudflare Worker entry point
- Wrangler configuration
- `/health` endpoint
- `/` service metadata endpoint
- Development environment variable

## Planned

- DNS + custom domain
- WAF
- Rate limiting
- Queues for asynchronous agent jobs
- Cron Triggers for scheduled workflows
- R2 for generated assets
- Zero Trust for private admin services
- Turnstile where public forms require bot protection

## Deployment

Install Wrangler:

```bash
npm install -g wrangler
```

Authenticate locally:

```bash
wrangler login
```

From the repository root, deploy with:

```bash
wrangler deploy --config cloudflare/wrangler.toml
```

Do not place API keys or affiliate credentials in `wrangler.toml`. Use Cloudflare secrets or another approved secret manager.

## Architecture

```text
Internet
   |
Cloudflare DNS / WAF / TLS
   |
ADREX Worker
   |
   +--> API / routing
   +--> Queue jobs
   +--> R2 assets
   +--> scheduled workflows
   |
ADREX application services
   |
OpenAI + PostgreSQL/Supabase
```
