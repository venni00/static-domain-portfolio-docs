+++
title = "Daily workflow"
description = "Maintain inventory, changes, prices and availability from Git."
weight = 3
+++

## Editing and publishing

1. Pull the latest deployment branch. This is especially important after a workflow commits lockfiles.
2. Edit `config/domains.yml`, `config/site.yml` or `config/contact.yml`; review the diff.
3. Commit and push. The deployment workflow builds on `main` and PRs. Only `main` can deploy, and only when `ENABLE_DEPLOY=true`.
4. Check the build result and, if publishing is enabled, the deployment job. Test the affected domain in a browser.

An inventory or price change does not require a new release of the engine or themes. A code or theme change does.

## Add a domain

Confirm registration/control and existing DNS, add an inventory entry, choose a theme and tags. In protected modes, add the hostname exactly once to the correct widget in both YAML and Turnstile. If a widget has ten hostnames, create another widget and unique Worker secret reference; store its secret in the Worker before making contact available. Ensure the deployment token covers the new zone. The build derives the new Custom Domain route.

## Reserve, sell or remove

- `reserved`: remains listed, parking page says reserved, asking price hidden, new contact still available.
- `sold`: omitted from the portfolio, keeps a sold parking page, no new aliases and previously issued domain-specific aliases are rejected.
- Remove the row: route disappears from generated configuration; old aliases for that hostname are rejected. Review domain route removal and DNS behavior at deployment.

In protected modes, removing a row also requires removing its hostname from the YAML widget list (the validator rejects unknown hosts). A sold row still requires widget coverage. Coordinate handover before changing DNS or marking a domain sold, especially if an active negotiation depends on an existing address.

## Updating releases

Increment `package.json` version in the core or themes repo, run CI, publish a new immutable tag with **Initialize or publish release**. Themes CI selects the core ref using `SDP_CORE_REF` (default `v1.0.0`). Update the deployment repository through **Initialize or update dependencies** with the new tested tags. Pull the resulting commit and manually run **Validate, build and deploy**: changes pushed with the workflow's `GITHUB_TOKEN` do not normally trigger another push workflow.
