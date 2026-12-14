+++
title = "Build pipeline and CLI"
description = "Inputs, outputs, validation, commands and build invariants."
weight = 2
+++

## Input discovery and normalization

`src/config.mjs` parses the three YAML files, discovers theme manifests, checks hostnames, resolves theme/status/currency defaults, deduplicates tags, sorts inventory, creates SHA-256-derived domain identifiers and checks identifier collisions. It validates contact mode, required email/alias settings, widget coverage and rate limits. Production validation rejects example portfolio/alias domains and recognizable test keys. It cannot verify external DNS, cloud permissions or real widget behavior.

`src/build.mjs` creates an isolated staging tree, selects a portfolio theme and each parking theme before rendering, copies shared components and assets, writes sanitized `view.yml`, robots files and portfolio sitemap, then runs Tinyjam once. Tinyjam 0.4.0 treats underscore-prefixed EJS basenames as includes, so the core rewrites static include paths and stages partials accordingly; any staged `_shared` output directories are removed. This fixes accidental partial rendering without requiring theme authors to change their source paths.

## Generated layout

```text
deployment/
├── config/                       # authoritative source
├── assets/                       # optional owner assets
├── wrangler.jsonc                # source config (strict JSON)
├── .sdp/
│   ├── source/                   # transient production/preview staging
│   ├── gallery-src/              # transient gallery staging
│   ├── preview/                  # local preview output
│   ├── worker/                   # runtime + generated runtime.js
│   └── wrangler.json             # generated Worker config
├── dist/
│   ├── portfolio/
│   │   ├── index.html
│   │   ├── assets/
│   │   ├── robots.txt
│   │   └── sitemap.xml
│   └── alpha.example/
│       ├── index.html
│       ├── assets/
│       └── robots.txt
└── .gallery/                     # theme gallery output
```

The production and local-preview staging directories are rebuilt; do not store manual edits there. `dist/` is the only Worker Static Assets root. The deployment artifact includes `dist/`, `.sdp/worker/` and `.sdp/wrangler.json`; it is a private operational artifact, not a public docs download. Local preview and gallery use relative links, a preview index and robots exclusion. They do not invoke real contact verification. Direct mode may expose a configured public address in preview.

## CLI reference

| Command | Behavior |
|---|---|
| `sdp validate` | Loads and validates configuration |
| `sdp validate --production` | Adds production placeholder checks |
| `sdp build` | Generates production HTML and Worker configuration |
| `sdp test` | Rebuilds and checks expected site outputs, prices, theme CSS and root source files |
| `sdp preview` | Builds `.sdp/preview` and serves localhost |
| `sdp preview --build-only` | Writes preview without starting a server |
| `sdp gallery` | Builds `.gallery` for all themes and serves localhost |
| `sdp gallery --build-only` | Writes gallery only |
| `sdp deploy` | Validates production settings and invokes Wrangler on existing generated config |
| `sdp help` | Prints supported commands |

Global options: `--project PATH` selects config/project root (default current directory), `--themes PATH` selects local theme library instead of the installed package, `--port N` selects preview/gallery port (default 4173, localhost only). The CLI parses the command first, followed by options. Use `npm run ... -- --option` to forward options. Unknown options are not comprehensively rejected. `--build-only` applies to preview/gallery. The `build` command uses fixed output paths and does not expose arbitrary output-directory selection through the CLI.

## Tests and limits

Core Node tests exercise alias uniqueness, length, tampering, expiry, routing, contact checks, mocked Siteverify and mocked forwarding. Theme tests inspect manifests/template structure; CI renders the complete gallery with a compatible core. Deployment `npm test` checks generated roots, title, unrendered EJS, theme stylesheet, price visibility and source files at the root. This is not a complete security scanner or browser test. Custom themes may introduce bugs; add tests for new behavior. Use live smoke tests before production acceptance.
