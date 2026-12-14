+++
title = "Troubleshooting"
description = "Common failure modes, diagnostic sequence and remediation."
weight = 2
+++

## Start with the failing layer

Check the exact workflow step, not just the overall check mark. A workflow can be green because a deploy/build job was skipped. Check GitHub logs, generated artifact, Cloudflare deployment and domain/Email Routing status separately. Redact credentials and personal addresses before sharing logs.

| Symptom | Likely cause / next check |
|---|---|
| Themes CI fails at checkout pinned core | Core tag missing or inaccessible; publish core and verify `SDP_CORE_REF` |
| `npm ci` fails or no lockfile | Run dependency initialization and pull committed lockfile; verify dependency refs and access |
| `Unknown portfolio theme` / parking theme | Wrong ID or incompatible package; inspect installed manifests |
| `No Turnstile widget for ...` | Add exact missing hostname to YAML and dashboard; sold hosts also require coverage |
| Unknown or duplicate widget host | Inventory/portfolio and widget lists differ; remove stale entries and duplicates |
| Invalid asking price | Use unquoted positive finite number or null, not currency string/zero |
| Missing asset | Check filename, extension, directory and case |
| JSON parse error in Wrangler source | Remove comments and trailing commas |
| `Replace portfolio.example.com` | Set actual HTTPS canonical hostname |
| `Replace test/placeholder Turnstile keys` | Use genuine public site keys; production validation catches placeholders |
| Build green, deploy skipped | `ENABLE_DEPLOY` unset/false, PR branch, or missing initialized lockfile |
| Wrangler authentication/permission failure | Check secret, account ID, token expiry, account and zone scope |
| Custom domain attachment fails | Check zone activation, account ownership, conflicting CNAME/hosting binding and route permissions |
| DNS/TLS not working | Check registrar nameservers, zone status, DNSSEC, certificate and existing records |
| 404 on `www` | Not in generated hostname map; configure a redirect or supported route explicitly |
| Wrong site or missing assets | Verify requested hostname, generated route, root and Worker-first configuration |
| Contact 403 | Origin mismatch or Siteverify rejected token/hostname/action; inspect correct site/secret pairing |
| Contact 429 | Too many requests reached limiter; retry after a minute with fresh token, review configured threshold |
| Contact 503 | Missing Worker secret/limiter/IP, invalid signing key or unavailable Siteverify |
| Email alias revealed but no email | Check catch-all action, MX, verified destination, alias expiry, key stability, active status, routing logs |
| Old alias stops working | Expired, domain removed/sold, key or alias domain changed, or contact mode changed |
| Preview UI not interactive on iOS | Quick Look may not execute JS; use a linked-file HTML preview app or desktop local server |

## Validate from source

```bash
npm ci
npm run validate
npm test
npm run themes -- --build-only
npm run preview -- --build-only
npm run validate -- --production
```

Use the last command only with production values. Inspect `dist/portfolio/index.html` and parking root(s) locally; verify expected metadata, stylesheet and price display. Inspect `.sdp/wrangler.json` for generated routes and bindings without publishing it. Do not expose `.sdp/worker/runtime.js` if it contains protected reveal addresses.

## Verify live routing

From a trusted terminal or browser, use your actual hosts:

```bash
curl -I https://portfolio.example.com/
curl -I https://alpha.example/assets/common.css
curl -I https://alpha.example/portfolio/index.html
curl -I https://alpha.example/config/site.yml
```

The first two should succeed; the last two should be 404 under the supplied Worker. Substitute real domains. Use a real browser for CAPTCHA, as a shell request without a valid token cannot test successful verification. An unknown hostname or generic worker preview URL should not reveal another site's content.

## Workflow investigation

Release workflow commits the lockfile then publishes a tag. If a tag already exists, do not move it to force a release: increment the version and publish a new one. If a workflow-created commit does not launch another workflow, run the relevant downstream workflow manually. If a repository's policy prevents writes, use a reviewed PR approach. If the first build after an inventory change fails, fix the input rather than removing the validator or deploying stale output.
