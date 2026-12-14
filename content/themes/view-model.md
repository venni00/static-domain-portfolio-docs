+++
title = "Template view model"
description = "Fields, shared partials and frontend data attributes."
weight = 3
+++

## Common fields

Templates receive one `view` object from staged `view.yml`. Do not read raw project configuration or attempt dynamic template selection inside an EJS file.

| Field | Meaning |
|---|---|
| `title`, `description`, `canonical`, `language` | Document metadata |
| `siteTitle`, `portfolioHref` | Brand and portfolio link |
| `appearance`, `palette`, `appearanceToggle` | Portfolio theme styling controls; toggle false for parking |
| `showPortfolioLink` | Whether parking should link back |
| `preview` | True for gallery/local preview |
| `isPortfolio` | Identifies portfolio vs parking |
| `logo`, `favicon` | Public relative asset paths or empty strings |
| `priceText` | Formatted parking price or empty string; empty in portfolio |
| `contact` | Sanitized display model |

Parking also receives `name`, `status`, `statusText`, `tagline`, `tags`. `description` defaults to a generic acquisition message if omitted, even for a sold/reserved entry; theme status is the authoritative availability signal. If you want custom sold copy, change the entry description or extend the theme.

Portfolio adds `domains`, `tags`, `tlds`, and `filters`. Each domain object has `name`, `tld`, `tags`, `status`, `searchText`, `href` (no structured price, raw email or currency). `tlds` contains `{name,count}`. Search text combines name, description and tags. Preview links are relative and production links canonical. The gallery maps links to theme sample roots rather than every real domain.

## Contact view

Common contact fields are `enabled`, `protected`, `siteKey`, `label`, `copyButton`, `mailto`, `email`, `href`. Direct mode exposes email and href; protected modes expose the public site key but no address at build time. Sold pages use a minimal disabled contact object. Check `enabled` before accessing optional fields. `view.preview` suppresses the live protected widget. Never insert the destination secret into a template.

## Shared components

| Partial | Contract |
|---|---|
| `head.ejs` | Document head, canonical and SEO metadata, local CSS/JS loading |
| `footer.ejs` | Portfolio backlink for parking when enabled; closes body/html |
| `parking-details.ejs` | Logo, status, title, tagline, description, includes price/contact |
| `price.ejs` | Renders nonempty `priceText` with `.asking-price` marker |
| `contact.ejs` | Disabled/direct/protected UI and JS data bindings |
| `filters.ejs` | Filter count, details, search, selectors, reset/done |
| `domain-list.ejs` | Public sanitized inventory and filter metadata |

## Frontend contracts

`appearance.js` expects `data-appearance-toggle` and document `data-appearance`. `filters.js` uses `data-filters`, `data-entry`, `data-tld`, `data-tags` (JSON), `data-search-text`, `data-count`, `data-empty`, `data-selected`, optional `data-search`, `data-tld-filter`, `data-tag-filter`, `data-active`, `data-reset` and `data-done`. Preserve the empty-state element and required count/selected elements even when controls are disabled. `contact.js` expects a `data-contact` container, `data-site-key`, `data-label`, `data-copy`, `data-mailto`, and reveal/challenge/status/address/email/copy/expiry hooks from the supplied partial. It dynamically loads Turnstile on click, then posts a token to the same origin. Browser DOM updates use text content for addresses and status.

Do not change these hooks casually. New functionality should be covered by engine and theme tests, then verified in a real browser. The present automated theme checks do not simulate all JavaScript interactions.
