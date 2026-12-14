# Static Domain Portfolio — documentation

Public technical documentation for SDP v1.0.0. Built with **Zola 0.23.6** and the upstream **Tanuki** theme in documentation mode. The documentation generator is independent from SDP's Tinyjam generator.

## Start here (Working Copy / iOS)

1. Create the public GitHub repository `static-domain-portfolio-docs` (owner `venni00` for the provided configuration).
2. Clone it in Working Copy and import this archive at the repository root, including `.github/workflows/`. Commit and push to `main`.
3. Open Actions → **Build and publish documentation**. Inspect the build and download `documentation-site` to preview. No local Node.js or Zola installation is needed for the iOS workflow.
4. To publish on GitHub Pages: Settings → Pages → Source → GitHub Actions. Under Settings → Secrets and variables → Actions → Variables, create repository variable `DOCS_DEPLOY=true`. Run the workflow manually on `main`.
5. The configured Pages URL is `https://venni00.github.io/static-domain-portfolio-docs/`. For another owner or custom hostname, update `zola.toml` and set `DOCS_BASE_URL` to the matching canonical URL. For a custom domain, configure GitHub Pages DNS separately.

CI builds pull requests but only publishes `main` with the deployment switch enabled. GitHub Pages is optional. The built `public/` directory is portable static output; alternatively build and deploy it with Cloudflare Pages (see documentation hosting guide). Do not enable both publishers unintentionally.

## Local development

Install Zola 0.23.6 for your platform. Fetch the exact theme commit using `bash scripts/install-theme.sh`, then run `zola serve` from the repository root. On Linux x86-64, `bash scripts/build.sh` downloads the pinned Zola release, checks its published SHA-256, obtains the theme and builds the site. Other platforms can use their own Zola binary. The theme is not vendored; CI fetches it from upstream by commit. Internet access is required for initial installation.

## Source layout

- `zola.toml`: Tanuki docs mode, search, highlighting, canonical base URL.
- `content/`: sections and Markdown pages; `weight` orders sidebar entries.
- `static/examples/`: sanitized, copyable SDP sample config files.
- `scripts/`: pinned installation, build and source checks.
- `.github/workflows/docs.yml`: CI, build artifact and optional Pages deployment.

## Scope and provenance

Documentation reflects SDP core/themes v1.0.0 and the deployment template's configuration and workflows inspected on 2026-12-14. The public docs contain fictional example domains and no actual owner inventory, asking prices, inboxes, tokens or signing keys. See the architecture and limitations pages for code-vs-policy distinctions. Update the docs and examples when the configuration contract changes. The docs source is MIT licensed; Tanuki remains MIT licensed by its upstream author.

Source checks can run offline (`python3 scripts/check-content.py`). A complete Zola build requires the pinned binary and upstream theme; CI is the definitive build verification.
