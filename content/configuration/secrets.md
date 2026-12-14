+++
title = "Secrets and CI variables"
description = "Where each credential, public key and deployment flag belongs."
weight = 5
+++

## GitHub deployment controls

| Name | Location | Value / use |
|---|---|---|
| `ENABLE_DEPLOY` | Deployment repository Actions **variable** | Exact string `true` enables main-branch deploy; unset/false disables |
| `CLOUDFLARE_API_TOKEN` | `production` environment secret | Least-privilege Cloudflare deployment API token |
| `CLOUDFLARE_ACCOUNT_ID` | `production` environment variable | Cloudflare account identifier, not zone ID |
| `SDP_CORE_REF` | Themes repository Actions variable | Compatible core ref, default `v1.0.0` |

The `production` environment is referenced by deployment and contact-key jobs. Public documentation CI has separate optional `DOCS_DEPLOY` and `DOCS_BASE_URL` variables; it must not receive the portfolio's mail or deployment secrets. GitHub environment features vary by plan: private repositories on plans without environment secrets can use repository-level Actions secret and variable of the same names, but do not assume environment-level branch approvals exist. The workflow's own main-branch conditions remain essential.

## Worker runtime secrets

| Name | Value | Required when |
|---|---|---|
| `CONTACT_DESTINATION` | Verified forwarding mailbox | protected_alias |
| `ALIAS_SIGNING_KEY` | Exactly 64 hexadecimal characters (32 random bytes) | protected_alias |
| `TURNSTILE_SECRET` | Private key of first widget | protected / protected_alias using that name |
| `TURNSTILE_SECRET_2` | Private key of second widget | If referenced |
| Additional widget names | Corresponding private widget key | If referenced |

The `secret` YAML field is a lookup name, not secret material. Site keys are public. Do not use the same secret value for alias signing and CAPTCHA; their purpose is different.

## Setup and rotation

The first deployment creates the Worker. Add runtime secrets in **Worker → Settings → Variables and Secrets**. Use **Initialize contact signing key** to generate a key if absent. The workflow checks existing secret names and refuses an unexpected list response; it masks the generated value. Do not change secrets concurrently. To use a locally generated key instead, securely generate `openssl rand -hex 32` and enter it directly into the Worker secret interface without committing it. No key recovery is provided; rotating or losing the key invalidates all old aliases, including those used in active conversations.

Rotate a compromised API token immediately and update GitHub; it does not itself invalidate mail aliases. Rotate a widget secret in Cloudflare and update the matching Worker secret. Check whether the provider permits a transition period. A wrong widget secret causes contact verification failure. Verify the actual Worker after deploy; no secrets should appear in artifact contents or logs.

## Credential scope

Give the API token Worker script write access for the intended account and Worker route write access for affected zones, plus required account/zone reads. Consult [Cloudflare API token permissions](https://developers.cloudflare.com/fundamentals/api/reference/permissions/) and the [Wrangler CI guide](https://developers.cloudflare.com/workers/ci-cd/external-cicd/github-actions/). Scope to controlled zones, not all accounts. Do not use the global API key. The runtime signing key is not a GitHub secret; it is used by the Worker for HTTP issuance and inbound email validation.
