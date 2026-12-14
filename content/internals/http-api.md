+++
title = "HTTP routing and contact API"
description = "Host allowlist, paths, request contract and errors."
weight = 3
+++

## Static routing

`worker/handler.js` maps the lowercased URL hostname to the generated `hosts` object. Unknown hosts receive 404. `/` and `/index.html` map to the site's `index.html`; `/robots.txt` is allowed; `/sitemap.xml` is allowed only for the portfolio. Approved asset paths use `assets/` with safe directory and filename characters and these suffixes: CSS, JS, PNG, JPG/JPEG, WebP, SVG, ICO, WOFF/WOFF2, TTF, OTF. Other paths, including sibling roots and raw YAML, return 404. Static requests accept GET and HEAD; other methods return 405. Query strings are stripped before the internal asset lookup. The handler attaches security headers to asset responses.

`run_worker_first: true` is required so Cloudflare does not serve cross-host assets directly. The generated internal target is `/<root>/<path>` inside the static asset binding. No redirect to a central portfolio is needed. The public URL remains the requested host.

## Contact API

Endpoint: `POST /api/contact` on the portfolio or parking hostname. It is same-origin only; enabled protected modes and active hosts are required. The body must be JSON, with a valid `Content-Type` prefix and matching `Origin` header. The Worker obtains the client IP from Cloudflare's `CF-Connecting-IP`, calls the limiter, then reads at most 4096 bytes. Token must be a nonempty string, max 2048 characters. It selects the widget by hostname and calls Siteverify with secret, response token and remote IP; verification must succeed with exact hostname and action `reveal_contact`. Outbound verification timeout is 8 seconds.

Example browser request (real token supplied by Turnstile callback):

```js
const response = await fetch('/api/contact', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ token }),
  cache: 'no-store'
});
const result = await response.json();
```

A protected_alias success returns JSON fields `email`, `expiresAt` (ISO timestamp) and `subject` (`Domain inquiry: <hostname>`). Protected fixed-address mode returns `email` and `subject` without an expiry. All contact JSON responses have `Cache-Control: private, no-store, max-age=0` and `X-Content-Type-Options: nosniff`. No API key or user login is provided. Turnstile tokens are single-use according to the provider; retry using a fresh token.

## Status codes

| Status | Meaning |
|---|---|
| 200 | Contact successfully revealed |
| 400 | Invalid body or token, including oversized input |
| 403 | Invalid origin/content type or failed hostname/action verification |
| 404 | Unknown host, contact unavailable, disabled/sold host, or unapproved static path |
| 405 | Incorrect method |
| 429 | Native rate limiter rejected the request |
| 503 | Missing runtime configuration, IP, Siteverify failure/unavailability or internal contact exception |

Unknown-host responses are plain text rather than contact JSON. Application failures deliberately avoid exposing underlying secret or exception details. Inspect server logs and configuration rather than returning private errors to clients. Do not expose an alternative endpoint that skips the checks. CAPTCHA is a spam mitigation, not an authentication system for privileged operations.
