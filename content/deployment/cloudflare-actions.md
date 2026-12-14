+++
title = "Cloudflare via GitHub Actions"
description = "Complete production setup from browser or Working Copy."
weight = 2
+++

## 1. Initialize source packages

The core and themes must be published at compatible tags. In their repositories run **Initialize or publish release** if a required tag is absent. Publish core before themes. Run **Initialize or update dependencies** in the deployment repo with the owner and release tags, then pull the bot commit containing `package-lock.json`. The original v1.0.0 releases already exist. CI should be green before you configure production.

If you are creating a new deployment project without the private template, use the [standalone starter guide](@/deployment/local.md). Its CLI and sample config are public and reusable.

## 2. Configure the domains

In the Cloudflare dashboard, add the portfolio and every parking domain's zone to the same account; select an appropriate plan, review imported DNS records and update nameservers at the registrar. Wait for zone activation. Preserve existing email and unrelated service records. If existing DNSSEC is enabled, coordinate DS updates with the registrar; an incorrect DS can cause validation failure. Keep a backup of the previous DNS configuration.

The generated Wrangler config creates Custom Domain routes for every hostname. Do not create redundant A records or separate Pages applications. Existing CNAMEs, Pages/Worker bindings, and other hosting associations may conflict and require an intentional cutover. Confirm all hostnames before deploying. `www` is not included unless explicitly designed; use a separately configured redirect rule or supported alternative, not an inventory row that duplicates the listing.

## 3. Configure source

Edit `config/site.yml` to set the canonical HTTPS portfolio host. Review every entry in `config/domains.yml`; do not accidentally deploy domains in active use. Use [contact.yml](@/configuration/contact.md) to choose a contact mode. Start disabled if you prefer to validate DNS/hosting before adding contact. For protected mode create the Turnstile widgets and public key assignments before publishing. A real alias domain is required for protected_alias.

Review `wrangler.jsonc`: a stable Worker name and `workers_dev: false`, `preview_urls: false` are the supplied defaults. Do not create a Worker manually just to reserve its name unless you have a specific reason.

## 4. Create the Cloudflare token

Open [API Tokens](https://dash.cloudflare.com/profile/api-tokens). Start from the Edit Cloudflare Workers template. Restrict the token to the intended account and zones. Required deployment capabilities include Workers Scripts Edit (account) and Workers Routes Edit (zone); give the account/zone read permissions needed for discovery. Provider permission names and requirements may change. Check [Wrangler CI authentication](https://developers.cloudflare.com/workers/ci-cd/external-cicd/github-actions/) and [token permissions](https://developers.cloudflare.com/fundamentals/api/reference/permissions/) if the deployment reports missing permission. Store the token in your password manager. Copy the account ID, not the zone ID.

## 5. Configure GitHub

In the deployment repository, create repository Actions **variable** `ENABLE_DEPLOY=false`. Under Settings → Environments, create `production` and restrict deployment to `main` if supported by your plan. Add environment secret `CLOUDFLARE_API_TOKEN` and variable `CLOUDFLARE_ACCOUNT_ID`. If private-repository environment secrets are unavailable on your plan, configure those two names at repository Actions level and rely on the workflow's main-only gate; environment-level protections may not be available. The pipeline does not need Turnstile private keys or mailbox secrets.

Do not connect the same project to Workers Builds as well. Two independent publishers can race or overwrite the same Worker configuration.

## 6. Preview and validate

Commit and push the configuration with deployment disabled. Run **Preview websites** and inspect artifacts. Then check **Validate, build and deploy**. The workflow should report successful validation, `npm test`, all theme renders and a deployment artifact. If the initialization job skips because no lockfile exists, run bootstrap first. The deploy job should be skipped while the switch is false. This is expected.

Review domain URLs, prices, filter behavior, contact labels, status and responsive design. If protected mode is enabled, the preview will not actually call Siteverify or issue mail aliases. Never bypass a failing test just to publish.

## 7. Publish

Set `ENABLE_DEPLOY=true` at repository level and manually run **Validate, build and deploy** on `main`. It installs from the lockfile, validates, builds, tests and packages, then deploys the exact artifact after production validation. Review the deployment log for the Worker name and custom domain routes. Verify that Cloudflare lists the Worker and its hostnames. Allow DNS/certificate propagation and inspect errors rather than assuming a fixed completion time.

For disabled/direct mode, no contact runtime secrets are needed. For protected modes, add the Worker secrets after the initial deployment as described in [contact setup](@/deployment/contact-setup.md). Until they are present, protected contact fails closed; if you want no broken visible contact, deploy disabled first and then configure the final mode.

## 8. Acceptance checklist

- Load the portfolio root and each parking root over HTTPS; confirm correct hostname and canonical URL.
- Open a CSS/JS asset and verify it serves from that host's own site root. Requests for sibling site roots and source files should fail.
- Check inventory search, status visibility, mobile layout and price display. Verify there are no prices inserted into portfolio descriptions accidentally.
- For protected mode, complete the real challenge, reveal an address, send a test email and check the private mailbox. Test a deliberately invalid alias and verify rejection. Never use real customer emails as test data.
- Confirm no credentials, private mailbox, or YAML are exposed. Check Worker observability and browser console for errors.
- Configure zone-level HTTPS, WAF, AI crawler, and DNSSEC settings where appropriate; see [security](@/operations/security.md).

After acceptance, future pushes to `main` publish automatically. Keep the token scoped, monitor CI and pull bot-generated commits into Working Copy.

## References

[Custom Domains](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/) · [Static Assets](https://developers.cloudflare.com/workers/static-assets/) · [GitHub Actions](https://docs.github.com/en/actions) · [Worker deployment](https://developers.cloudflare.com/workers/ci-cd/external-cicd/github-actions/)
