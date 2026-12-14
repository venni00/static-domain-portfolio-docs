+++
title = "Quick start"
description = "Build a minimal portfolio and preview it locally or through Actions."
weight = 2
+++

## 1. Obtain the three repositories

Use [core](https://github.com/venni00/static-domain-portfolio-core) and [themes](https://github.com/venni00/static-domain-portfolio-themes) as versioned packages. Create a separate deployment project using the deployment template. The original owner's deployment repository is private, not a public distribution endpoint. The [sample configurations](@/configuration/examples.md) and instructions below are safe starting data.

In the supplied template, run **Initialize or publish release** on core, then themes, only if the desired release tags do not exist. Run **Initialize or update dependencies** in deployment with the owner and tags (`v1.0.0` for this guide). The workflow resolves dependencies, creates the lockfile, runs build tests and commits configuration. The original repositories already have their initial releases; do not recreate or move tags.

## 2. Start with contact disabled

Copy the [site sample](@/configuration/site.md) and [domain sample](@/configuration/domains.md) into `config/site.yml` and `config/domains.yml`. Create `config/contact.yml`:

```yaml
enabled: false
mode: disabled
```

Set `site.url` to your portfolio hostname, or keep `https://portfolio.example.com` only for local testing. Add at least one sample domain so the theme gallery has data to render. The portfolio hostname must not appear as a parking entry. Include a JSON-compatible `wrangler.jsonc` (see [Wrangler reference](@/configuration/wrangler.md)).

## 3. Build

For a local checkout with the package scripts and lockfile from initialization:

```bash
npm ci
npm run validate
npm run build
npm test
npm run preview
```

Visit `http://127.0.0.1:4173/` for a preview index. Stop the server before starting `npm run themes` on the same port. `npm run themes -- --port 4174` uses an alternate port. Preview outputs contain relative links; production builds contain canonical public links. A preview is not a live protected-contact test.

For iOS: run **Preview websites** in the deployment repository. Download the `website-preview` and `theme-gallery` artifacts. Extract the outer archive and inner ZIP. Open the root `index.html` in an HTML preview app that supports linked assets and scripts; Files Quick Look may not.

## 4. Move to production

Keep `ENABLE_DEPLOY` unset or `false` until all DNS, configuration and credential prerequisites are ready. Choose the [GitHub Actions and Cloudflare guide](@/deployment/cloudflare-actions.md). You can add protected contact later by following [contact setup](@/deployment/contact-setup.md).

The first production deploy can attach hostnames and overwrite conflicting web bindings if you approve the cutover. Review generated routes, not just the HTML.
