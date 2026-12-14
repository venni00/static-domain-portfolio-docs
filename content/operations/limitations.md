+++
title = "Known limitations and FAQ"
description = "Implemented behavior, non-goals and areas for future enhancement."
weight = 4
+++

## What is implemented vs planned

| Capability | v1.0.0 |
|---|---|
| Static site generation and nine reusable themes | Implemented; CI rendered |
| YAML validation and generated routes | Implemented; live credentials/DNS require testing |
| Search and multi-tag filtering | Implemented in browser JS |
| Public per-domain asking prices | Implemented; no FX conversion |
| Turnstile and email alias logic | Implemented, tested with mocks; real account setup required |
| Zone security provisioning from YAML | Not implemented; descriptive policy only |
| Inquiry form, outbound anonymous email, checkout | Not implemented |
| Individual alias revocation or mailbox identity binding | Not implemented |
| Multiple currencies on one listing or exchange rates | Not implemented |
| `www` redirects, wildcard parking, multi-account deployment | Not implemented by starter |
| Formal JSON Schema, exhaustive unknown-key checking | Not implemented |
| Full browser end-to-end suite or live SMTP CI | Not implemented |

## Why is a static generator combined with a Worker?

Tinyjam produces static roots for every host. The Worker maps the request to exactly one root and provides optional server-side contact verification. A plain static build can use direct or disabled contact, but it cannot perform secret-bearing CAPTCHA validation and signed email generation without a backend.

## Why not Zola for the portfolio itself?

The portfolio's engine is already Tinyjam, chosen for its small EJS-style data-driven build. Zola and Tanuki are used for the public documentation because Markdown, structured sections and search fit long technical material. They are deliberately separate systems.

## Is a protected address fully anonymous?

No. Protected mode reveals a stable address after CAPTCHA; protected_alias issues a signed temporary bearer address. Neither mode hides the identity you disclose in replies or email content. The actual destination is stored as a Worker secret in alias mode. Mail operators and infrastructure may still process metadata.

## Can I omit CAPTCHA on just one domain?

The mode is global. `display` can suppress portfolio/parking contact by group, and sold domains suppress new reveals. There is no per-domain mode override; `email` is only a direct-mode override. All configured hosts require widget coverage in protected modes.

## Can I add custom settings?

The validator does not reject every unknown field. An arbitrary key may be silently ignored. To implement a new setting, update core validation, view/runtime generation, relevant templates, tests and this documentation. Version the change and verify backward compatibility. Avoid treating examples or suggested enhancements as existing features.

## How do I request improvements?

Open a public issue in the relevant core, themes or docs repository after removing private inventory, tokens, email addresses and log content. Include version tags, a minimal fictional reproduction, expected/actual behavior and the failing layer. Feature ideas are not promises; maintain the distinction between code that exists and future design proposals.
