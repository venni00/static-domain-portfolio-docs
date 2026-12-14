+++
title = "Hosting the documentation"
description = "Build and publish this independent Zola + Tanuki site."
weight = 6
+++

## Separate documentation and application stacks

The documentation site lives in `static-domain-portfolio-docs`. Zola renders Markdown using Tanuki's `docs` mode. SDP's portfolio itself uses Tinyjam and EJS-style templates; the two builds do not share a runtime. Documentation is public, so all examples are synthetic and no private deployment repository access is needed.

`zola.toml` defines title, base URL, theme, search and syntax highlighting. The checked-in installation script fetches Tanuki at a specific Git commit (`6c0d798ee04deec471b441055fefd762b3b4519c`); the Linux build script verifies the published checksum of Zola 0.23.6. Tanuki requires Zola 0.23 or later at the pinned revision. Upstream theme source and font assets are not bundled in this repository. A network connection is necessary for initial installation.

## GitHub Pages (included)

1. Create a public repo `static-domain-portfolio-docs`, import the docs source and push to `main`.
2. Open Actions → **Build and publish documentation**. The workflow checks source, fetches the theme and binary, builds Zola and verifies generated pages. Inspect the `documentation-site` artifact.
3. Under Settings → Pages choose GitHub Actions as the source. Create Actions repository variable `DOCS_DEPLOY=true` only when ready to publish.
4. Run the workflow on `main`. The publish job needs `pages: write` and `id-token: write`; it uses the `github-pages` environment. The workflow only publishes main, never a PR.
5. Default URL for the original owner is `https://venni00.github.io/static-domain-portfolio-docs/`. For another owner or a custom domain, update the `base_url` and repository variable `DOCS_BASE_URL`. Configure Pages custom domain/DNS if appropriate. Check internal links and search on the published URL.

## Cloudflare Pages (alternative)

This is a static documentation site, so Pages is a reasonable target even though SDP's application uses Workers. Create a Pages project connected to the public docs repository. Set build command `bash scripts/build.sh`, output directory `public`, and environment variable `DOCS_BASE_URL` to the assigned production URL (or intended custom domain). The script expects a Linux x86-64 build environment with Git, curl, tar and sha256sum. It installs the pinned Zola version itself rather than relying on the provider's preinstalled version. If Pages' build environment changes, use the GitHub artifact and a compatible direct-upload deployment instead.

Keep `DOCS_DEPLOY` false/unset to avoid publishing to GitHub Pages simultaneously. Preview deployments may have links pointing to the production canonical URL unless you provide an environment-specific base URL. Cloudflare Pages does not need the portfolio's contact secrets or deployment token when using native Git integration. Review [Pages build configuration](https://developers.cloudflare.com/pages/configuration/build-configuration/) for current settings.

## Local authoring

```bash
bash scripts/install-theme.sh
zola serve
```

Install a matching Zola binary first. `zola serve` hosts a local preview. Use `bash scripts/build.sh` on Linux x86-64 for the pinned production build. Edit `content/<section>/<page>.md` and give pages unique numeric weights within their section. Use internal Zola links (`@/configuration/contact.md`) so link checking resolves source paths. Keep public sample data in `static/examples/` and update references if filenames change. Do not copy confidential production logs into public Markdown.

[Zola documentation](https://www.getzola.org/documentation/) · [Tanuki upstream](https://github.com/raskell-io/tanuki) · [GitHub Pages custom workflow](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
