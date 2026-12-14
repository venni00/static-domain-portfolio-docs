+++
title = "site.yml"
description = "Site identity, portfolio UI, defaults, currencies and security policy."
weight = 1
+++

## Complete starter configuration

```yaml
title: Domain Portfolio
url: https://portfolio.example.com
language: en
description: An independent collection of domain names available for acquisition.
portfolio:
  theme: anemone
  appearance: auto
  theme_toggle: true
  palette: gruvbox
  filters:
    collapsed: true
    search: true
    tlds: true
    tags: true
parking:
  default_theme: minimal
  show_portfolio_link: true
defaults:
  status: available
currency:
  default: USD
  overrides:
    ch: CHF
    li: CHF
security:
  bot_protection: true
  block_ai_crawlers: true
  allow_search_engines: true
  rate_limiting: true
```

The example reflects the starter's values. Replace the URL for production. Explicit starter values and code fallbacks are not always identical; required fields cannot simply be omitted.

## Identity

| Key | Type / accepted values | Required / fallback | Effect |
|---|---|---|---|
| `title` | Nonempty string | Required | Brand name, portfolio title and footer |
| `url` | Absolute HTTPS URL at hostname root | Required | Canonical URL, hostname route, portfolio backlinks |
| `language` | Language tag string | `en` | HTML `lang`; no translation system |
| `description` | Nonempty string | Required | Portfolio text and SEO description |

`url` must have no non-root path, query, fragment, username, password or port. A trailing slash is fine. Hostnames follow the same ASCII validation as inventory. Use `https://domains.your-domain.tld/` rather than `https://your-domain.tld/portfolio/`. Do not list the portfolio hostname again as a parking site.

## Portfolio and appearance

| Key | Values | Required / fallback |
|---|---|---|
| `portfolio.theme` | Discovered portfolio theme ID: `anemone`, `risotto`, custom IDs | Required |
| `portfolio.appearance` | `auto`, `light`, `dark` | Required |
| `portfolio.theme_toggle` | Boolean | True unless explicitly false |
| `portfolio.palette` | `gruvbox`, `nord`, `dracula` for Risotto | `gruvbox` |

The palette is interpreted by theme CSS, not rigorously enumerated by the validator. An unknown palette has no matching styling. Risotto's light appearance uses its light palette even when Nord or Dracula was selected; those palettes apply primarily to dark appearance. `auto` follows OS color scheme. The appearance toggle persists the explicit selection in local storage under `sdp-appearance` on that origin. Existing stored preferences may override a new configured default. Parking themes have their own fixed styling and no appearance toggle, even though a base appearance value is passed to the template.

```yaml
portfolio:
  theme: risotto
  appearance: dark
  theme_toggle: true
  palette: nord
  filters:
    collapsed: false
    search: true
    tlds: true
    tags: true
```

## Filters

| Key | Default | Effect |
|---|---|---|
| `portfolio.filters.collapsed` | `true` | Filter controls initially closed |
| `portfolio.filters.search` | `true` | Text search over name, description and tags |
| `portfolio.filters.tlds` | `true` | Extension selector, with counts |
| `portfolio.filters.tags` | `true` | Multiple tag selection |

Search is case-insensitive substring matching; selected tags are matched exactly and combined using AND. TLD selection, tags and search are also ANDed. Reset returns to all entries; Done collapses controls. Counts on extension buttons reflect the full unsold inventory, not a dynamically recomputed facet intersection. All four values are merged with defaults. To hide all interactive filter controls, set search, tlds and tags false. The count and list remain.

## Parking and availability defaults

`parking.default_theme` must be a discovered parking ID; the starter uses `minimal`. It applies only to entries that omit `theme`. `parking.show_portfolio_link` defaults true unless explicitly false; it controls backlinks in supplied themes (not the portfolio's outbound domain links).

`defaults.status` supplies the status for inventory rows without an explicit status. Fallback is `available`; valid effective values are `available`, `reserved`, `sold`. A default changes every row without its own override, so prefer per-domain overrides for sales.

## Currency resolution

If `currency` is absent entirely, the engine uses USD and overrides for `ch` and `li` to CHF. If supplied, `currency.default` is required and must be a supported uppercase currency code (checked using Node's `Intl.supportedValuesOf('currency')`). `currency.overrides` maps final domain label to currency. A row's own `currency` wins, then the final-label mapping, then global default. There is no conversion, exchange-rate lookup or implicit valuation.

```yaml
currency:
  default: EUR
  overrides:
    ch: CHF
    li: CHF
    com: USD
```

A `2500` price with `currency: CHF` is simply formatted as CHF 2’500 using the engine's `de-CH` number formatting; it is not a conversion of USD 2,500.

## Security policy block

All four settings below are descriptive in v1.0.0; **they do not change Cloudflare zone settings or the Worker rate limiter**.

| Setting | Operator action |
|---|---|
| `security.bot_protection` | Configure bot protection per zone |
| `security.block_ai_crawlers` | Configure Cloudflare AI crawler controls |
| `security.allow_search_engines` | Review crawler controls and verified search engine access |
| `security.rate_limiting` | Configure zone WAF/rate-limit rules separately |

The actual application limiter is in `contact.yml`, generated only for protected modes. Robots rules are generated independently of this policy. See [security and privacy](@/operations/security.md).
