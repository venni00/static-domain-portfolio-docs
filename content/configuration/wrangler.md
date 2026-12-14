+++
title = "Wrangler configuration"
description = "Source JSON, generated runtime bindings and host routes."
weight = 4
+++

## Base config

Despite its `.jsonc` extension, SDP reads this file with `JSON.parse`. **Use strict JSON**: no comments or trailing commas.

```json
{
  "name": "static-domain-portfolio",
  "compatibility_date": "2026-12-14",
  "workers_dev": false,
  "preview_urls": false,
  "observability": {
    "enabled": true,
    "head_sampling_rate": 0.1
  },
  "keep_vars": true
}
```

| Key | Meaning |
|---|---|
| `name` | Cloudflare Worker identity, used for routing, secrets and Email Routing catch-all |
| `compatibility_date` | Pins runtime behavior; review Cloudflare changelog before changing |
| `workers_dev` | False disables the generic workers.dev entry point |
| `preview_urls` | False disables preview URLs |
| `observability.enabled` | Enables supported Worker observability |
| `observability.head_sampling_rate` | Configured sample fraction (0.1 means 10%); platform limits apply |
| `keep_vars` | Preserves dashboard-managed variables according to Wrangler semantics; verify bindings after deploy |

These are passed through to Wrangler. Additional Wrangler keys are not comprehensively validated by SDP; Cloudflare's schema and deployment checks apply. Avoid modifying `name` without a migration plan: a new Worker does not inherit old secrets or mail routing automatically.

## Generated `.sdp/wrangler.json`

The build spreads the base settings then replaces `main`, `assets`, and `routes`; it also sets `ratelimits` in protected modes. Do not maintain a separate static list of custom domain routes in the base file.

```json
{
  "main": "worker/index.js",
  "assets": {
    "directory": "../dist",
    "binding": "ASSETS",
    "run_worker_first": true,
    "html_handling": "none",
    "not_found_handling": "none"
  },
  "routes": [
    { "pattern": "portfolio.example.com", "custom_domain": true },
    { "pattern": "alpha.example", "custom_domain": true }
  ],
  "ratelimits": [
    {
      "name": "CONTACT_LIMITER",
      "namespace_id": "1001",
      "simple": { "limit": 2, "period": 60 }
    }
  ]
}
```

This excerpt illustrates generated protected-mode settings; the real output includes all inventory hosts, including sold domains, and all base fields. Paths are relative to `.sdp/wrangler.json`. Worker-first routing is intentional; the same static asset bundle contains every site and direct asset serving without hostname checks risks cross-site exposure. HTML handling `none` keeps explicit `/index.html` lookup under Worker control.

The generated config contains no secret values. `.sdp/worker/runtime.js` contains runtime host mappings, mode, alias domain, widget secret names and, in `protected` mode, the reveal address. Treat `.sdp/` and the private deployment archive as server-side materials. Only `dist/` is the static asset root.

## Deployment commands

```bash
npm run build
npm run validate -- --production
npm run deploy
```

`npm run deploy` calls the SDP CLI, which requires the generated config and runs local Wrangler with `--config .sdp/wrangler.json`. Do not run plain `wrangler deploy` against the base source file. Deployment uses environment credentials or local Wrangler login; the CI workflow builds and deploys a tested archive instead of rebuilding at publish time.

See [Wrangler configuration documentation](https://developers.cloudflare.com/workers/wrangler/configuration/) for additional supported fields. The SDP Worker has not been verified for arbitrary combinations of Wrangler environments and overrides.
