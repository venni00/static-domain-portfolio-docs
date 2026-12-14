+++
title = "Local and standalone deployment"
description = "Build using public packages without access to the original private deployment repository."
weight = 3
+++

## Create a deployment project from scratch

Install Git, Node 24 and npm. Create a private repository or local working directory. Public core/themes releases are sufficient; the original deployment repository is not required. Add this `package.json`:

```json
{
  "name": "my-domain-portfolio",
  "private": true,
  "type": "module",
  "engines": { "node": ">=22" },
  "scripts": {
    "build": "sdp build",
    "validate": "sdp validate",
    "preview": "sdp preview",
    "themes": "sdp gallery",
    "test": "sdp test",
    "deploy": "sdp deploy"
  },
  "dependencies": {
    "static-domain-portfolio-core": "git+https://github.com/venni00/static-domain-portfolio-core.git#v1.0.0",
    "static-domain-portfolio-themes": "git+https://github.com/venni00/static-domain-portfolio-themes.git#v1.0.0"
  },
  "devDependencies": { "wrangler": "^4.50.0" }
}
```

Create `config/` and copy the four sample files from [configuration examples](@/configuration/examples.md): site, domains, chosen contact and base Wrangler (the last belongs at the project root). Add `assets/logos/` and `assets/favicons/` as needed. Start with disabled contact. Create `.gitignore` containing `node_modules/`, `.sdp/`, `dist/`, `.gallery/`, `.wrangler/`, `.env*`, `.dev.vars*` and deployment archives. Never ignore `package-lock.json`.

```bash
npm install
npm run validate
npm test
npm run preview
```

Commit source and the generated lockfile. Use `npm ci` thereafter for reproducible installs. Review dependency updates intentionally; the tags name a release and the lockfile resolves the commit and transitive package versions.

## Direct Wrangler publishing

Complete DNS and contact setup first. For a local developer, authenticate with Wrangler using `npx wrangler login`, or provide a scoped `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` in your shell environment without writing them into Git. Avoid recording real secrets in shell history. Then run:

```bash
npm ci
npm run validate -- --production
npm test
npm run build
npm run deploy
```

The `sdp deploy` script checks production config and uses `.sdp/wrangler.json`. It does not automatically rebuild, so do not deploy stale generated files. It invokes the local Wrangler executable. This pathway bypasses the supplied CI approval/deploy switch, so use only when authorized and disable competing automation if necessary.

## Minimal CI for an independent project

The original deployment template has separate build/deploy jobs, artifact packaging, bootstrap and key initialization. The following example is intentionally simpler; it assumes an existing lockfile, real config, active zones and credentials. It uses one job and only deploys main when explicitly enabled.

{% raw %}
```yaml
name: Build and deploy
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
concurrency:
  group: sdp-${{ github.ref }}
  cancel-in-progress: true
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - uses: actions/setup-node@v4
        with:
          node-version: 24
      - run: npm ci
      - run: npm run validate
      - run: npm test
      - run: npm run themes -- --build-only
      - run: npm run build
      - name: Deploy
        if: github.ref == 'refs/heads/main' && github.event_name != 'pull_request' && vars.ENABLE_DEPLOY == 'true'
        run: npm run deploy
        env:
          CLOUDFLARE_API_TOKEN: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          CLOUDFLARE_ACCOUNT_ID: ${{ vars.CLOUDFLARE_ACCOUNT_ID }}
```
{% endraw %}

This example expects repository-level variables and secret, not the separate production environment. For stricter isolation, move deployment into its own environment-bound job and transfer the tested build artifact. Use environment restrictions if your plan supports them. This is a documented alternative, not a verbatim copy of the original workflow.

## Workers Builds alternative

An experienced operator may connect the deployment repository to Cloudflare Workers Builds instead of GitHub Actions. Configure Node 24, install via `npm ci`, use a build command that validates/tests/builds, and deploy using `npm run deploy` so the generated config is used. Check the current provider integration requirements and generated-config discovery. Do not use the base `wrangler.jsonc` directly. Disable GitHub's production publisher to avoid double deployment. This alternative is not the tested supplied workflow; validate permissions and a non-production copy before cutover.
