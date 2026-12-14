+++
title = "Maintenance and rollback"
description = "Releases, operational checks, backups and safe recovery."
weight = 3
+++

## Routine maintenance

Keep your Git repositories and lockfiles backed up, review dependency advisories, and test new core/theme versions before changing production. Use the private deployment repository as the source of truth. Do not edit generated assets on Cloudflare because the next deploy replaces them. Separate changes to inventory, runtime and DNS where possible so failures are easier to isolate.

| Event | Action |
|---|---|
| Domain description or price change | Update deployment YAML, build/test/deploy |
| New theme | Release themes, bootstrap new dependency, preview then deploy |
| Runtime change | Release core, verify compatible themes, bootstrap and deploy |
| Cloudflare token nearing expiration | Replace scoped token in GitHub and verify CI |
| New contact widget | Add dashboard widget, secret and YAML coverage |
| Domain sold | Mark sold or remove after handover plan; consider existing aliases |
| Contact key compromise | Rotate key and notify relevant correspondents |
| Docs update | Edit public Zola content, check/build and publish independently |

Monitor Worker usage, errors, contact 429/503 rates, Email Routing delivery, DNS/certificate status and GitHub Actions consumption. The starter has observability enabled with 0.1 sampling; check provider retention and quotas. There is no database to back up; the signing key and verified destination configuration are operational state outside Git. Back up safely according to your policy. No alias history can be recovered from a missing signing key.

## Rollback

1. Set `ENABLE_DEPLOY=false` if you need to stop new automated production publishes. Do not confuse this with taking the current site offline.
2. Identify the last known-good source commit and dependency lockfile; review the inventory and contact configuration changes since then.
3. Revert the bad change via Git, run the complete validation/build pipeline and review affected hostname routes before deploying.
4. Where supported, Cloudflare Worker deployment history can roll back code versions for faster recovery. DNS, custom domains, mail routing and secret state are external and may not roll back with code. Reconcile them separately and test all affected hostnames.
5. Re-enable deployment only after smoke tests, including protected contact and email where applicable.

A rollback cannot unsend messages or restore expired aliases, and restoring an old signing key may resurrect addresses that were previously invalidated. Treat secret changes as distinct from code rollback. Avoid exposing a previous private price or inventory by blindly redeploying stale artifacts.

## Costs and capacity

SDP targets small free-tier deployments. Review account-specific request quotas, static asset limits, native rate-limiter availability, Turnstile widget counts/host limits, email message limits and GitHub Actions minutes. Worker-first serving means request volume includes ordinary page and asset requests. Protect contact endpoint without blocking search engines unnecessarily; no configuration eliminates all abuse. A larger portfolio may require more widgets, increased CI runtime and higher account limits. Do not assume an exact monthly bill without observing real traffic and provider pricing.
