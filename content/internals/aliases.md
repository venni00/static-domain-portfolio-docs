+++
title = "Signed alias protocol"
description = "Stateless email addressing, HMAC, expiry and trust boundaries."
weight = 4
+++

## Why stateless aliases?

A database-backed mailbox alias system needs writes, expiration cleanup, lookup and backups. SDP embeds an authenticated expiry and domain identifier in the address itself. The Worker can validate a received address without remembering who requested it. This reduces state and cost; it also prevents individual revocation and usage tracking without additional infrastructure.

## Format

The local part uses this conceptual format:

```text
sdp-<10 hex host id>-<base36 expiry>-<16 hex nonce>-<24 hex tag>@<alias-domain>
```

- Host ID: first ten hex characters of SHA-256 of the lowercase hostname (40 bits). The build checks collisions across configured hosts.
- Expiry: epoch seconds, encoded base36; calculated at issuance from `expires_in_days`.
- Nonce: eight random bytes via Web Crypto, rendered as sixteen hex digits; new value per issuance.
- Tag: first twelve bytes (96 bits) of HMAC-SHA256 over the prefix, hostname and alias domain, using the private 256-bit key. The prefix contains the ID, expiry and nonce. The delimiter between prefix/host/domain is `|`.

The Worker enforces a maximum 64-character local part. Address syntax and suffix are validated before checking MAC. Verification lowercases incoming address, parses fields, checks future expiry, finds an active matching host, recomputes HMAC and compares equal-length tag strings without early exit per character. This is authentication, not encryption: the address contains publicly visible expiry/identifier components. It is not a user credential or proof of buyer identity.

## Inbound routing

Cloudflare Email Routing dispatches catch-all messages to `email(message, env)`. The handler is active only in `protected_alias` mode. It rejects invalid, expired, unknown-host and inactive-host addresses, requires the verified destination secret and forwards using `message.forward()`, adding header `X-SDP-Domain`. A valid alias can accept multiple messages. A recipient can identify the domain using this header, but do not trust arbitrary mail content as authorization for an account action.

## Lifecycle and limitations

Changing the expiry configuration affects only new addresses. An existing alias expires at its embedded timestamp. Removing a host, marking it sold, changing the alias domain, switching away from protected_alias or rotating the signing key invalidates affected aliases. Reserved domains remain active. Disabling display for a host prevents new reveals but does not by itself revoke an existing valid address. A copied alias remains usable until expiry; the inbound route does not run another CAPTCHA or bind to the visitor's IP/email. Contact HTTP rate limiting does not limit SMTP delivery to a previously revealed alias. No sender-specific spam filtering or reply rewriting is implemented by SDP; provider mail controls still apply.

Keep the key secret and stable, with a secure backup if your operational policy permits it. If compromised, rotate it, communicate to parties with active negotiations and accept invalidation of old addresses. Do not use signed aliases as a mechanism to authenticate payment, ownership or transfer instructions. The system does not process sales or escrow.
