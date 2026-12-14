+++
title = "Static-only hosting"
description = "Use generated site roots with another static hosting provider."
weight = 5
+++

## Build with a compatible contact mode

Configure `disabled` or `direct` contact. Generate the production build using real canonical URLs:

```bash
npm ci
npm run validate -- --production
npm run build
npm test
```

The CLI's production validation is useful even when not using Wrangler. A successful test does not prove DNS or HTTPS readiness. The generated `.sdp/` directory is not needed for this deployment.

## Map each host to its own root

| Host | Document root |
|---|---|
| portfolio.example.com | `dist/portfolio/` |
| alpha.example | `dist/alpha.example/` |
| beta.example | `dist/beta.example/` |

These names are illustrative. Each root includes `index.html`, `assets/` and `robots.txt`; the portfolio also includes `sitemap.xml`. Preserve the directory structure. Do not serve `dist/` as a single shared webroot across all hosts because it contains every site's content. The Cloudflare Worker normally enforces host isolation; a static host must enforce its own mapping.

On a VPS, point independent HTTPS virtual hosts at the corresponding roots. A static hosting platform can use separate projects or another explicitly supported host-to-directory routing feature. Cloudflare Pages can serve individual roots, but the SDP Worker-based dynamic contact system is not automatically available there.

## Example Caddy virtual hosts

```caddyfile
portfolio.example.com {
    root * /srv/sdp/dist/portfolio
    file_server
}
alpha.example {
    root * /srv/sdp/dist/alpha.example
    file_server
}
```

Replace names with domains you control, install Caddy, configure DNS, ensure port 80/443 and certificate issuance, and copy the complete built roots with appropriate permissions. Do not copy private YAML, `.sdp/`, `node_modules/` or the full deployment archive to the public webroot. Add security headers, logging and rate controls appropriate to your server. This is an alternative hosting example, not a CI-verified SDP production target.

## Limitations

Direct contact exposes a permanent address. A static host cannot issue signed aliases or validate Turnstile tokens without an additional backend. Serving preview/gallery output is not a production alternative: relative links, demo values and robots exclusion are deliberately different. Update DNS/TLS and webroot mapping independently each time you add or remove domains.
