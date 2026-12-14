+++
title = "Requirements"
description = "Accounts, software, domain ownership and operational prerequisites."
weight = 1
+++

## Accounts and resources

| Resource | Needed for |
|---|---|
| GitHub repository access | All source-based workflows |
| Public core and themes repositories (or authenticated private equivalents) | Dependency installation |
| Private deployment repository | Owner inventory and deployment control |
| Registered domains | Production portfolio and parking hosts |
| Cloudflare account and active zones | Supported full deployment |
| Turnstile widgets | `protected` and `protected_alias` |
| Dedicated email-routing domain and verified mailbox | `protected_alias` only |
| Node.js >=22 | Local SDP build; CI uses Node 24 |
| Git and npm | Local development; GitHub Actions supplies these in CI |

A browser and Working Copy are sufficient to operate the supplied GitHub workflow. Local preview is optional. A real mail address and public keys are unnecessary in disabled mode. Do not purchase hosting, create a database or provision a VPS merely to run SDP.

## Before changing nameservers

Export or record existing DNS, MX, TXT (SPF/DKIM/DMARC), CAA, service verification records and DNSSEC settings. A DNS migration can affect existing applications and mail even though SDP itself needs only web hostnames. Add only domains you intend to serve. The Worker automatically generates Custom Domain routes from inventory, so an accidental entry can cause an unwanted cutover.

## Trust and repository visibility

The engine and theme packages can be public. The deployment repository should be private if it contains unpublished inventory or prices. Private Git dependencies require read credentials not included in the starter. Never put real tokens, signing keys or private destination mailboxes into YAML, source commits, screenshots, issue reports or downloadable artifacts. Public keys are different from private secrets.

GitHub Actions and Cloudflare must be allowed by the relevant organization policies. If branch protection forbids automated direct commits, adapt the bootstrap/release workflows to use reviewed pull requests rather than weakening policy indiscriminately.
