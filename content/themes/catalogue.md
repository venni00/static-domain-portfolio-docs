+++
title = "Built-in themes"
description = "Available design IDs and how to choose them."
weight = 1
+++

## Portfolio themes

| ID | Design | Appearance |
|---|---|---|
| `anemone` | Compact, monospaced, single-column, retro-inspired | Light, dark, auto |
| `risotto` | Monospaced, two-column layout with about panel | Light, dark, auto; Gruvbox/Nord/Dracula dark palettes |

These are original adaptations inspired by the Zola Anemone and Hugo Risotto designs, not copies of those themes. Their underlying engine is Tinyjam. Set `portfolio.theme` in `site.yml`; use `portfolio.appearance` and `palette` as explained in the [site reference](@/configuration/site.md).

## Parking themes

| ID | Design | Typical use |
|---|---|---|
| `blueprint` | Dark blue grid, technical monospace | Networking, infrastructure |
| `brandable` | Purple palette, centered mark | Brand names and creative projects |
| `brutalist` | Bold yellow, strong borders | Short, attention-oriented names |
| `editorial` | Warm paper-like background, serif | Editorial or mission-led projects |
| `minimal` | Neutral white, centered content | General-purpose sales page |
| `security` | Dark neutral background, green accent | Security and privacy |
| `terminal` | Green-on-dark console-inspired frame | Developer tools and sysadmin names |

These mappings are suggestions, not restrictions. A parking theme accepts any valid inventory entry. The default is `minimal` when the row does not specify a theme. Each supplied parking design renders shared detail and contact components; optional logo, tagline, description, price and status remain data-driven.

## Preview the library

Run `npm run themes` locally, or download the `theme-gallery` artifact from **Preview websites**. The gallery includes both portfolio themes and every discovered parking theme, using the first inventory row as its parking sample and an example price if that row has no price. It is intentionally not published to the live portfolio. Test both portrait mobile and wide desktop layouts; use actual long domain names, long descriptions and special characters in local test data.
