+++
title = "domains.yml"
description = "Inventory entries, themes, statuses, prices, media and validation."
weight = 2
+++

## Structure

`domains.yml` is a single YAML sequence, not one Markdown file per domain and not a map keyed by hostname.

```yaml
- name: alpha.example
  theme: blueprint
  tags: [Infrastructure, Networking]
  tagline: A name for internet infrastructure.
  description: An example domain for demonstration.
  asking_price: 2500
  currency: CHF
  status: available
  accent: '#7ab8ff'
  # logo: alpha.svg
  # favicon: alpha.ico
- name: beta.example
  theme: terminal
  tags: [Developer Tools, Open Source]
- name: gamma.example
  status: reserved
  tags: [Brandable]
```

Examples use reserved demonstration names; replace them with domains you control for deployment. `logo` and `favicon` are commented because the referenced files would need to exist.

## Field reference

| Key | Type and rules | Default / behavior |
|---|---|---|
| `name` | Lowercase ASCII DNS hostname, at least one dot, maximum 253 chars; labels 1–63 chars; no leading/trailing hyphen; final label starts with a letter | Required, unique and not the portfolio host |
| `theme` | Discovered parking theme ID | `parking.default_theme` |
| `tags` | Array of nonempty strings | Empty array; duplicate exact tags removed |
| `tagline` | String | Empty; shown on parking page if present |
| `description` | String | Parking fallback if absent; contributes to portfolio search |
| `status` | `available`, `reserved`, `sold` | `defaults.status` or `available` |
| `asking_price` | Positive finite number, at most 1e12, or null | Null; not displayed |
| `currency` | Supported uppercase three-letter currency code | TLD override, then default |
| `logo` | Simple image filename | `assets/logos/` file; optional |
| `favicon` | Simple image filename | `assets/favicons/` file; optional |
| `accent` | `#` followed by six hex digits | Theme CSS accent |
| `email` | Syntactically valid email | Direct contact per-domain override only |

Unknown keys such as `featured`, `min_offer`, `price_hidden`, `category` and `redirect` are not implemented. The validator is not a complete schema and might accept ignored keys. Internationalized names must be provided as lowercase ASCII/Punycode where accepted by the hostname validator. Do not include schemes, trailing slashes, wildcard prefixes, ports or uppercase characters. The final label is simply the last DNS label, not a public-suffix-list calculation (`co.uk` is grouped under `uk`).

## Status and prices

| Status | In portfolio | Parking | New contact | Existing domain aliases |
|---|---|---|---|---|
| available | Yes | For sale; price if set | Yes if enabled | Accepted until expiry |
| reserved | Yes | Reserved; no price | Yes if enabled | Accepted until expiry |
| sold | No | Sold; no price | No | Rejected |
| Removed | No | No generated root/route | No | Rejected |

Only `available` renders asking price. No price is shown when omitted or null; `0`, negative numbers, quoted numbers and formatted currency strings are invalid. All prices are amounts in the resolved currency, formatted with up to two decimals. Price metadata is not inserted in the portfolio data model, but a human or scraper can still follow links to parking pages. Avoid writing prices in descriptions, taglines or tags if you intend to keep the portfolio price-free.

## Logo, favicon and accent

Supported suffixes are SVG, PNG, JPG/JPEG, WebP and ICO. Use simple filenames, no relative directories or remote URL. Example: place `alpha.svg` in `assets/logos/` and reference `logo: alpha.svg`. The build copies it into the site's public assets. All images are public; do not embed private metadata or unsafe SVG from untrusted sources. Quote color values such as `'#345678'`; unquoted `#` begins a YAML comment.

Accent appends a CSS `--accent` override; themes with hard-coded colors may not apply it to every element. Verify contrast on each design.

## Sorting, filtering and changes

The engine sorts domain rows alphabetically (English locale) and rejects duplicates and alias identifier collisions, including collisions with the portfolio host. All non-sold names have direct links to their canonical host. Reserved entries are not hidden. Tags are not case-normalized (`DNS` and `dns` are distinct). Descriptions may appear in public search data even where not visible as standalone text.

Adding/removing rows affects generated routes and widget hostname coverage. Consult [daily workflow](@/getting-started/workflow.md) before changing a live inventory.
