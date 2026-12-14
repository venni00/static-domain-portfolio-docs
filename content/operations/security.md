+++
title = "Security and privacy"
description = "Threat model, public/private boundary and Cloudflare controls."
weight = 1
+++

## Trust model

The operator controls configuration, themes, package dependencies and the Cloudflare account. Visitors and email senders are untrusted. Static content is deliberately public. Private materials include deployment credentials, signing key, destination mailbox, unpublished inventory and private build artifacts. A malicious theme or dependency can undermine build-time isolation; use reviewed releases and lockfiles, and restrict access to private GitHub workflows.

## Implemented protections

- Host allowlist and Worker-first routing; only explicit root, robots, portfolio sitemap and approved asset paths are served.
- Configuration data passed to portfolio templates excludes structured asking price, currency and email fields. Only parking price is intended public. Text written by the operator can still contain sensitive values, so review descriptions and assets.
- Escaped template interpolation, constrained filenames, and content security policy on static responses. CSP allows same-origin assets, Turnstile script/frame/connect, inline styles, local/data images, and disallows objects, framing, base URL and forms. Other security headers include `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options` and restrictive `Permissions-Policy`.
- Same-origin contact POST, body limits, rate-limit binding and server-side CAPTCHA hostname/action verification, no-store API responses.
- HMAC-signed expiring email aliases, rejected when invalid or inactive; no stored alias database.

## Cloudflare zone settings (manual)

| Area | Recommended action |
|---|---|
| HTTPS | Confirm certificate and enable HTTP-to-HTTPS redirect |
| DNSSEC | Enable only with correct registrar DS procedure |
| WAF | Enable appropriate managed rules for your plan; tune false positives |
| Bots | Enable bot controls if useful; test normal browsing and challenge behavior |
| AI crawlers | Configure provider crawler settings per zone |
| Search | Permit desired search engine indexing; monitor verified crawler challenges |
| Cache | Do not globally cache contact responses; honor no-store |
| Access | Do not enable private authentication on public sales sites unintentionally |

The `site.yml.security` block is policy documentation, not automation. Provider capabilities differ by plan. Robots directives are advisory, and public HTML cannot be made fully scrape-proof. CAPTCHA protects contact reveal, not ordinary browsing. Native rate-limit counters are approximate and local; they do not enforce a global per-user daily quota. Do not add intrusive fingerprinting or collect personal data just to try to stop every scraper.

## Privacy considerations

Turnstile processes verification data with Cloudflare; review its privacy terms and your own applicable disclosures. Appearance preference is stored locally if enabled. SDP does not include its own analytics SDK, but Cloudflare and GitHub may collect operational logs, and you may enable observability. Limit log access and retention; avoid logging tokens, signing keys or full personal email content. A disclosed address is a bearer alias, and the buyer's message is forwarded to your mailbox. Replying from a private address exposes it; arrange a separate outbound alias if required. This documentation is technical, not jurisdiction-specific legal advice.

## Incident response

For a leaked deployment token, revoke it and update GitHub; review Cloudflare changes. For a leaked signing key, rotate it immediately (invalidating old aliases) and review mail routing. For exposed static content, remove it from source, rebuild, purge applicable caches and review Git history/artifacts; a public copy may already exist. Never rely on repository visibility to retract previously published data. When a Worker is compromised, disable deployment, investigate and roll back only to reviewed code/configuration.
