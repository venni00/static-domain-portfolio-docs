+++
title = "Overview"
description = "Purpose, rationale, capabilities and boundaries of SDP."
weight = 1
+++

## What SDP is

SDP publishes one portfolio website that lists domain names and independent landing pages at each domain's own hostname. A visitor can browse an inventory, search, filter by extension and tags, open a parking page and contact the owner. A portfolio can contain a domain without an asking price. The owner chooses the visual design of each domain rather than using a generic marketplace template.

The portfolio is a catalogue, not a registrar, marketplace or escrow service. SDP does not list domains on third-party exchanges, transfer registrations, process payments, appraise domains, or automate negotiation. A domain must already be controlled by the operator and available to configure at its DNS provider.

## Why this architecture?

| Concern | Design decision | Trade-off |
|---|---|---|
| Repeated site maintenance | One YAML inventory; rebuild all roots | Changes require a build |
| Presentation | Independently versioned themes | Theme/core contracts must remain compatible |
| Availability | Static HTML and local assets | Contact protection needs a runtime |
| Infrastructure | One Cloudflare Worker for many hostnames | A shared deployment is a shared failure domain |
| Contact privacy | Signed expiring aliases and optional CAPTCHA | No anonymous outbound replies or per-alias revocation |
| Operational cost | Free-tier-compatible components | Quotas, registrations and mailbox costs remain |
| Portability | Static output independent of Worker | Full protected contact workflow is Cloudflare-specific |
| Change control | Git, pinned dependencies, CI tests | Release and dependency update steps matter |

## Capabilities

- Two portfolio styles (`anemone`, `risotto`) and seven original parking styles. Select per domain, with optional logos, favicons and accent overrides.
- Alphabetical inventory, substring search over name, description and tags, single TLD selector and multi-tag AND filtering. Static content remains visible without JavaScript; interactive filtering and protected contact require JavaScript.
- Optional price visible only on an available domain's parking page; configurable currency resolution without FX conversion. Reserved and sold states are supported.
- Independent HTTPS hostnames, canonical metadata, description and Open Graph tags, robots rules, portfolio sitemap.
- Four contact modes, including no contact and direct email. Optional Cloudflare Turnstile, per-IP rate limiting and signed email forwarding through one dedicated domain.
- Local website preview, local theme gallery, automated GitHub releases, builds, tests and production deployment.

## What SDP intentionally does not include

There is no database, user login, inquiry form, payment checkout, analytics SDK, tracking cookie system or mail server. Appearance preferences may be kept in browser local storage. Public content remains public: anti-bot measures cannot make a website scrape-proof. Alias forwarding is inbound only. The code does not configure zone-level WAF, DNSSEC or AI crawler switches from YAML.

## Choosing a starting point

If you want an entirely static site, begin with `disabled` or `direct` contact. If you need a stable mailbox alias hidden until a CAPTCHA is solved, choose `protected`. For expiring bearer addresses without an alias database, choose `protected_alias` and operate Cloudflare Email Routing. See [contact.yml](@/configuration/contact.md) before selecting a mode.

## Version scope

This manual describes the released core and themes v1.0.0 and corresponding deployment template. The first full Tinyjam builds and theme renders have passed GitHub CI. Live production behavior depends on your own Cloudflare credentials, zones, quotas and mailbox verification; CI tests do not prove delivery of real email.
