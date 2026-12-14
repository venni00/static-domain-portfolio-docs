+++
title = "contact.yml"
description = "Contact modes, CAPTCHA widgets, signed aliases and rate limiting."
weight = 3
+++

## Full protected-alias example

```yaml
enabled: true
mode: protected_alias
domain: example.com

display:
  portfolio: true
  parking: true
  label: Reveal contact email
  copy_button: true
  mailto: true

captcha:
  mode: managed
  widgets:
  - site_key: REPLACE_WITH_SITE_KEY
    secret: TURNSTILE_SECRET
    hosts:
    - portfolio.example.com
    - alpha.example
    - beta.example
    - gamma.example

alias:
  expires_in_days: 30

rate_limiting:
  namespace_id: '1001'
  max_per_ip_minute: 2
```

This is a complete non-production example matching the [sample inventory](@/configuration/examples.md). The real contact domain is the suffix of generated email addresses, not the private mailbox. Configure one permanent apex email-routing domain you control. It may be the portfolio's zone if its MX records are not used by another mail service.

## Mode selection

| Setting | Accepted values | Default / requirement |
|---|---|---|
| `enabled` | Boolean | `false` forces `disabled`; otherwise mode is used |
| `mode` | `disabled`, `direct`, `protected`, `protected_alias` | Required unless disabled via `enabled: false` |
| `domain` | Valid lowercase hostname | Required in protected_alias; unused in other modes |
| `public_email` | Valid email string | Required for direct, public in HTML |
| `reveal_email` | Valid email string | Required for protected; stored in Worker runtime, revealed after CAPTCHA |

| Mode | Browser behavior | Cloudflare runtime requirements |
|---|---|---|
| disabled | No contact UI | None for contact |
| direct | Permanent mailto link | None for contact |
| protected | CAPTCHA then fixed address | Turnstile and limiter; you separately provision mailbox/alias |
| protected_alias | CAPTCHA then random, signed expiring address | Turnstile, limiter, signing key, Email Routing and verified destination |

For direct mode, a domain row's `email` overrides `public_email`; the portfolio always uses the global address. Do not put a private mailbox into `public_email` unless you want it published. In protected mode use a public-facing forwarding alias, not your private inbox. Although `reveal_email` is excluded from public HTML, it is in the private repository and generated Worker runtime/deployment artifact. The `domain` field is not a mailbox or forwarding destination. The Worker secret `CONTACT_DESTINATION` holds the private verified destination.

## Display settings

| Key | Default | Effect |
|---|---|---|
| `display.portfolio` | True unless false | Show contact on portfolio; controls API availability for that host |
| `display.parking` | True unless false | Show contact on parking pages; sold sites suppress it regardless |
| `display.label` | `Reveal contact email` | Button text for protected modes |
| `display.copy_button` | True unless false | Reveal a copy button after verification |
| `display.mailto` | True unless false | Make protected revealed address a clickable mailto with subject |

The supplied direct-contact template always uses a mailto link and does not use the copy/reveal controls. In preview/gallery, protected contact is replaced by an explanatory message; direct contact is rendered as a mailto. The display booleans do not relax widget validation: every configured hostname, even sold or display-disabled, still needs coverage in protected modes.

## CAPTCHA and widgets

`captcha.mode: managed` describes the desired Cloudflare widget mode. Managed, Non-interactive and Invisible are configured **in Turnstile dashboard**, not changed by this YAML. The application requires `captcha.widgets`, a nonempty sequence. For each widget:

| Key | Rule | Example |
|---|---|---|
| `site_key` | Nonempty public site key | Value from dashboard |
| `secret` | Uppercase environment variable identifier, unique per widget | `TURNSTILE_SECRET_2` |
| `hosts` | 1–10 exact known hostnames, each assigned once across all widgets | `portfolio.example.com` |

Secret identifiers match uppercase letter followed by uppercase letters, digits or underscores. `CONTACT_DESTINATION` and `ALIAS_SIGNING_KEY` cannot be widget secret references. They are reserved. Never insert the private Turnstile key as `secret` or `site_key`. Create the matching Worker secret with the dashboard-generated private value. Production validation rejects recognizable test or placeholder keys (`REPLACE`, `1x000`, `2x000`, `3x000` prefixes as implemented); it cannot verify whether a real key is correctly assigned.

The current SDP validator limits each widget to ten hostnames. Cloudflare's Free plan has supported that limit; verify current plan quotas in [Turnstile hostname management](https://developers.cloudflare.com/turnstile/additional-configuration/hostname-management/). With 13 hosts, group ten in the first and three in a second widget. Example extension:

```yaml
  - site_key: REPLACE_WITH_SECOND_SITE_KEY
    secret: TURNSTILE_SECRET_2
    hosts:
    - delta.example
    - epsilon.example
```

This is an additional list item under `captcha.widgets`; add these example names to the inventory first. Every portfolio and parking hostname must appear exactly once in YAML and be permitted by its real dashboard widget. Unknown names and duplicate assignments fail validation. The Worker verifies token success, exact hostname and the action `reveal_contact`; a token from another host or action cannot be reused. Siteverify also enforces token freshness and single use.

## Expiring aliases

`alias.expires_in_days` is a required integer from 1 to 365 for `protected_alias`. The starter uses 30. A value of 90 is a reasonable alternative for slower negotiations; longer validity increases the time a copied address can be abused. Expiry is calculated at issuance, as UTC epoch seconds plus the configured number of 24-hour days. Changing the setting affects new aliases only, not those previously issued. A bearer of an address can email it until expiry. Changing signing key, alias domain or removing/selling the hostname invalidates affected existing aliases. No individual revoke list exists.

## Rate limiting

`rate_limiting.namespace_id` is a positive decimal identifier, represented as a string in generated Wrangler config. Use a distinct identifier if another application shares the account namespace. Wrangler declares the binding; no manual KV creation is needed. `max_per_ip_minute` must be a positive integer. The starter uses 2; 5 may be more forgiving for retries. The Worker uses a 60-second native rate-limit window, keyed by `CF-Connecting-IP`, shared among this application's hosts at a Cloudflare location. It is location-local and approximate, not a global strict quota. Requests that reach the limiter count even if later verification fails; origin/method checks occur first.

## Alternative configurations

Disabled:

```yaml
enabled: false
mode: disabled
```

Direct:

```yaml
enabled: true
mode: direct
public_email: sales@example.com
display:
  portfolio: true
  parking: true
```

Protected: use the full example, replace `mode` with `protected`, add `reveal_email: sales@example.com`, and omit `domain` and `alias`. Keep complete CAPTCHA coverage and rate limiting. The fixed alias must be provisioned outside SDP. Protected_alias is the only mode that uses SDP's inbound Email Worker alias validation.

## What to change before deployment

Replace the example portfolio hostname in both `site.yml` and widget hosts, use real inventory, choose a real alias domain, enter the real **public** site keys and provision corresponding Worker secrets. Keep the named secret references. For setup see [contact deployment](@/deployment/contact-setup.md); for the API protocol see [HTTP API](@/internals/http-api.md).
