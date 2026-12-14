+++
title = "Deployment types"
description = "Supported and alternative hosting models and their limitations."
weight = 1
+++

## Choose the right model

| Model | Static portfolio and parking | Protected contact | Status |
|---|---|---|---|
| GitHub Actions → Cloudflare Worker + Static Assets | Yes | All modes | Supplied production workflow |
| Local build → Wrangler → Cloudflare | Yes | All modes | Supplied CLI, manual publish |
| Cloudflare Workers Builds | Yes, with adapted build/deploy commands | All modes if correctly configured | Alternative, not supplied CI |
| Static-only per-host hosting (Pages, nginx, Netlify, etc.) | Yes | disabled/direct only without additional backend | Portable output, manual host mapping |
| Local preview/gallery | Relative preview links | Protected reveal simulated/disabled | Development only |

The Worker is not required to generate HTML. It is required by the supplied multi-host production routing, CAPTCHA verification and signed-email flow. Cloudflare Pages is not the same thing as Workers Static Assets. A Pages-only deployment of `dist/` does not implement the HTTP or email handler.

## Recommended architecture

GitHub Actions runs the build and uploads an exact deployment package. The deployment job installs pinned dependencies, extracts the package, validates production settings and invokes Wrangler. Cloudflare serves the generated static assets through the Worker. One zone per registered domain can share the same account and Worker. The portfolio host is an independent entry point.

One Worker means every website is deployed together. A bad runtime or configuration change can affect every host. Test before publish, inspect the route diff, and keep a previous version or Git commit available for rollback.

## Static-only alternatives

With contact disabled or direct, publish the **contents of each individual root**, e.g. `dist/portfolio/` to the portfolio host and `dist/alpha.example/` to the alpha host. Do not publish the complete multi-root tree to every host. Preserve asset paths and canonical URLs. Provide HTTPS and DNS independently on your platform. The protected UI sends a same-origin POST to `/api/contact`; without a compatible runtime it will fail. The `.sdp/worker/` package is not portable to a plain static web server. Other backends would require a separate implementation, not just an environment variable.

## Free-tier considerations

The architecture is designed to fit small portfolios on free plans, not to guarantee zero cost for every workload. Domain registrations and your destination mailbox are separate costs. Worker requests, static asset counts/sizes, rate-limit bindings, Email Routing and GitHub Actions usage have provider limits. Because `run_worker_first` is true, public page and asset traffic invokes the Worker and can consume request quota even though the content is static. Monitor the account and [Worker limits](https://developers.cloudflare.com/workers/platform/limits/) rather than assuming unlimited traffic. Public repository Actions and private repository Actions may have different billing rules.
