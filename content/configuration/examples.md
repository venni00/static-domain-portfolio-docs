+++
title = "Default and sample configurations"
description = "Download coherent example files and choose a starting mode."
weight = 6
+++

## Downloadable starter files

These files use reserved demonstration names and placeholder public keys; they are meant for preview or adaptation, not live deployment. Download and rename the chosen contact sample to `config/contact.yml`.

| File | Purpose |
|---|---|
| [site.yml](../../examples/site.yml) | Complete site defaults |
| [domains.yml](../../examples/domains.yml) | Three demo domain entries with price/status examples |
| [contact.yml](../../examples/contact.yml) | Protected alias mode with all demo hosts |
| [contact-disabled.yml](../../examples/contact-disabled.yml) | No contact |
| [contact-direct.yml](../../examples/contact-direct.yml) | Direct email |
| [contact-protected.yml](../../examples/contact-protected.yml) | Stable address after CAPTCHA |
| [wrangler.jsonc](../../examples/wrangler.jsonc) | Base Worker settings |
| [theme.yml](../../examples/theme.yml) | Minimal custom theme manifest |
| [package.json](../../examples/package.json) | Standalone deployment package definition |
| [deploy.yml](../../examples/deploy.yml) | Minimal example CI workflow for an independent deployment |

## Build profiles

| Profile | `contact.mode` | Requirements |
|---|---|---|
| Demo / offline preview | disabled | Node and packages, no Cloudflare credentials |
| Public catalogue | direct | Web hosting, actual public mailbox |
| Protected stable address | protected | Worker, Turnstile, provisioned email address |
| Expiring privacy-preserving contact | protected_alias | Worker, Turnstile, Email Routing, signing key, verified destination |

## Adapting the sample

Replace example hostnames in the site and inventory. If using protected contact, rewrite widget hosts to exactly match the new site plus all inventory rows. Replace public keys and alias domain. Keep actual secret values outside Git. Validate with `npm run validate`, then `npm test`, and run `npm run validate -- --production` before live deployment. Production validation explicitly rejects example portfolio/alias hostnames and known placeholder keys; it does not prove registration, DNS ownership or real key validity.

See [site.yml](@/configuration/site.md), [domains.yml](@/configuration/domains.md), [contact.yml](@/configuration/contact.md) and [Wrangler configuration](@/configuration/wrangler.md) for complete field reference. The sample price is fictional.
