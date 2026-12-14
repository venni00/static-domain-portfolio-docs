+++
title = "Architecture and technologies"
description = "Repository boundaries, data flow and rationale."
weight = 1
+++

## Repository model

| Repository | Responsibility |
|---|---|
| [core](https://github.com/venni00/static-domain-portfolio-core) | CLI, configuration validation, build engine, Worker, frontend assets, tests |
| [themes](https://github.com/venni00/static-domain-portfolio-themes) | Theme packages, manifests, EJS-style templates, CSS, release tests |
| Private deployment project | Site/contact/domain configuration, custom images, pinned dependencies, CI and Wrangler source |
| [docs](https://github.com/venni00/static-domain-portfolio-docs) | Public technical manual and sanitized examples (Zola/Tanuki) |

The deployment package depends on tagged versions of both public packages. The themes library exports a root locator, and the core resolves it from the deployment project's package context unless a local theme path is given. Core and theme release lifecycles are independent. The deployment's lockfile captures resolved dependency commits. Separate visibility protects unpublished inventory while keeping the reusable engine and designs public.

## Build-time vs runtime

```text
GitHub push / local build
   YAML config + installed themes + core assets
       -> validate and normalize (Node.js)
       -> stage per-host templates and view.yml
       -> Tinyjam (EJS-style templates + YAML data)
       -> dist/portfolio/, dist/<hostname>/ ...
       -> .sdp/worker/ + .sdp/wrangler.json
       -> CI tests -> Wrangler -> Cloudflare

HTTPS requests -> Worker hostname allowlist -> ASSETS binding
Contact POST   -> rate limiter -> Turnstile Siteverify -> HMAC alias
Inbound email  -> Email Routing -> Worker signature/expiry check -> mailbox
```

Most work happens during a build rather than rendering per request. The runtime only routes paths and handles protected contact. This minimizes external state and makes HTML portable, but all hostnames share a Worker version and quota.

## Stack

| Technology | Role |
|---|---|
| Node.js (>=22, CI 24) | CLI, filesystem staging and tests |
| YAML (`yaml` package 2.8.2) | Human-editable source configuration |
| Tinyjam 0.4.0 | Static rendering |
| yeahjs via Tinyjam | EJS-style template compilation; not full EJS package API |
| HTML, CSS, browser JS | Content and progressive enhancement |
| Wrangler 4.x in deployment | Worker bundling and publication |
| Cloudflare Workers / Static Assets | Host isolation and hosting |
| Cloudflare rate-limit binding | Approximate per-IP contact request limits |
| Turnstile | Bot/human verification |
| Web Crypto HMAC-SHA256 | Stateless alias authentication |
| Cloudflare Email Routing | Inbound email dispatch and forwarding |
| GitHub Actions | Releases, dependency initialization, tests and deployment |
| Zola/Tanuki | Separate documentation site only |

Methodologies: configuration as code, docs as code, separation of build and runtime, least-privilege credentials, explicit allowlists, progressive enhancement, immutable release tags and reproducible installs. The configuration is validated by code, not a published formal schema. The build is repeatable from locked inputs; bit-for-bit determinism across different runtimes and environments is not guaranteed.

## Source references

Core [config](https://github.com/venni00/static-domain-portfolio-core/blob/v1.0.0/src/config.mjs), [build](https://github.com/venni00/static-domain-portfolio-core/blob/v1.0.0/src/build.mjs), [CLI](https://github.com/venni00/static-domain-portfolio-core/blob/v1.0.0/src/cli.mjs), [handler](https://github.com/venni00/static-domain-portfolio-core/blob/v1.0.0/worker/handler.js), [aliases](https://github.com/venni00/static-domain-portfolio-core/blob/v1.0.0/worker/aliases.js); [themes v1.0.0](https://github.com/venni00/static-domain-portfolio-themes/tree/v1.0.0). These tagged sources are the basis for the behavior described in this manual.
