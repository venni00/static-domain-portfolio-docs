+++
title = "Create a theme"
description = "Manifest, template API, local assets and release workflow."
weight = 2
+++

## Directory contract

```text
static-domain-portfolio-themes/
├── index.js
├── package.json
├── portfolio/
│   ├── anemone/
│   └── risotto/
├── parking/
│   └── my-parking/
│       ├── theme.yml
│       ├── index.ejs
│       ├── style.css
│       └── assets/            # optional
└── shared/
    ├── head.ejs
    ├── footer.ejs
    ├── contact.ejs
    ├── price.ejs
    ├── filters.ejs
    ├── domain-list.ejs
    └── parking-details.ejs
```

Each immediate non-hidden theme directory is discovered by the core. Its manifest must contain matching `id`, `type`, and `api_version: 1`; IDs use lowercase letters, digits and hyphens. `name` is documented theme metadata. `index.ejs` and `style.css` must exist. Avoid extra manifest keys that imply unsupported capabilities.

```yaml
id: my-parking
name: My Parking Theme
type: parking
api_version: 1
```

## Minimal parking template

```ejs
<%- include('_shared/head.ejs') %>
<body class="parking my-parking">
  <main class="shell">
    <%- include('_shared/parking-details.ejs') %>
  </main>
  <%- include('_shared/footer.ejs') %>
```

The head include opens HTML and provides stylesheet/script metadata; your template opens body; footer closes body and HTML. Shared `parking-details` includes price and contact. Use static literal include paths; the core stages underscore-prefixed include basenames to avoid Tinyjam 0.4 treating partials as standalone pages. Do not rename source shared files to generated filenames. Directly include only existing shared components; custom includes outside the staged shared folder are not automatically copied. Use `<%= ... %>` for escaped data and `<%- ... %>` for trusted include output only. Never render untrusted config via raw HTML.

## CSS

```css
:root {
  --bg: #f7f7f4;
  --fg: #242424;
  --accent: #345d70;
  --muted: #606060;
  --line: #bcbcbc;
  --panel: #ffffff;
  font-family: system-ui, sans-serif;
}
.shell {
  max-width: 760px;
  margin: 4rem auto;
  padding: 1rem;
}
h1 { overflow-wrap: anywhere; font-size: clamp(2rem, 7vw, 4rem); }
```

Shared CSS provides basic body, links, buttons, focus outlines, filter controls and contact styling. A per-domain accent is appended after your CSS, so use `var(--accent)` where meaningful. Do not depend on third-party fonts/scripts; the Worker CSP limits external resources. Place theme media under `assets/`, copied to public `assets/theme/assets/`. In theme CSS use `url(assets/file.svg)`; in templates use `./assets/theme/assets/file.svg`. Use allowed Worker asset extensions and safe filenames.

## Portfolio template contract

For a new portfolio theme, use type `portfolio` and keep the three shared functionality includes:

```ejs
<%- include('_shared/head.ejs') %>
<body class="my-portfolio">
  <main>
    <h1><%= view.siteTitle %></h1>
    <p><%= view.description %></p>
    <%- include('_shared/contact.ejs') %>
    <%- include('_shared/filters.ejs') %>
    <%- include('_shared/domain-list.ejs') %>
  </main>
  <%- include('_shared/footer.ejs') %>
```

Preserve the `data-*` attributes in shared elements used by `filters.js`, `appearance.js` and `contact.js`. See [view model](@/themes/view-model.md) for exact inputs. If you replace shared layout markup, keep accessibility, no-script content and event bindings functional. Do not add price fields to portfolio data.

## Test and publish

From the deployment repo with the themes repo checked out alongside it:

```bash
npm run themes -- --themes ../static-domain-portfolio-themes
npm run validate -- --themes ../static-domain-portfolio-themes
npm test -- --themes ../static-domain-portfolio-themes
```

The `--themes` option allows an unpublished local theme library. To select the new theme in `domains.yml`, use `theme: my-parking`; for portfolio, update `portfolio.theme`. Run theme repository `npm test` and CI to render all designs against the pinned core. Check all status states, direct/disabled/protected modes, optional price, accessibility, long labels and mobile overflow. The gallery tests rendering, not all browser interactions.

Increment the themes package version, commit and push, run the release workflow, then bootstrap the deployment repo with the new version. Keep the theme API version aligned with the core; do not move published tags. Use a new release for changes, not an unpinned main dependency.
