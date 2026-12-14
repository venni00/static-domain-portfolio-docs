+++
title = "Turnstile and Email Routing"
description = "Configure runtime credentials and receive signed contact emails."
weight = 4
+++

## Select mode and domain

Direct mode needs a public mailbox only. Protected mode needs a stable public-facing alias which you provision with your mail provider; no SDP alias routing is involved. Protected_alias needs a dedicated, durable domain for generated addresses and Cloudflare Email Routing. Use a domain you plan to retain even if portfolio inventory changes. A contact suffix should not be a domain you expect to sell soon.

An alias domain can be separate from the portfolio domain. It needs active Cloudflare DNS for Email Routing but no HTTP route unless it is separately your portfolio or an inventory entry. Do not replace a live mail provider's MX records without planning a migration.

## Create Turnstile widgets

1. Open [Turnstile dashboard](https://dash.cloudflare.com/?to=/:account/turnstile). Add a widget named, for example, `SDP Primary`.
2. Add the exact portfolio hostname and up to nine parking names (maximum ten per widget in SDP). Select Managed mode for a visible, adaptive challenge. If you prefer Invisible or Non-interactive, choose it in the dashboard and test the frontend behavior.
3. Leave pre-clearance disabled unless you intentionally need that additional Cloudflare WAF integration. SDP does not use clearance cookies to authorize the contact endpoint.
4. Copy the public Site Key to `captcha.widgets[].site_key`. Save the private Secret Key securely for the Worker secret named by `captcha.widgets[].secret`.
5. Repeat for additional hostnames, creating a different secret name per widget. All portfolio and inventory hosts, including sold/hidden hosts, must appear exactly once in YAML.

The YAML `captcha.mode` is descriptive. It does not create widgets. Verify actual hostname configuration in Cloudflare. Siteverify is called server-side; client callbacks alone are not trusted.

## First deployment and secrets

Deploy a correctly configured Worker using the [production guide](@/deployment/cloudflare-actions.md). In **Workers & Pages → Worker → Settings → Variables and Secrets**, add `TURNSTILE_SECRET` and any additional configured secret names. For protected_alias, add `CONTACT_DESTINATION` with the actual private address and run **Initialize contact signing key** on `main` (the Worker must exist). The workflow creates a random 32-byte key, represented in 64 hex characters, only if not already present. Alternatively provide the key securely yourself. Do not share it or rotate it as a routine test.

If starting with contact disabled, deploy that version first, create the runtime secrets, then commit protected settings and deploy the new version. Verify secrets survive deployment. No runtime secrets belong in the public docs, GitHub files or static HTML.

## Enable Email Routing for protected_alias

1. In Cloudflare, open the contact domain → Email Routing. Enable routing and review the DNS records it requires. Preserve the existing mail system; choose another domain if MX conflicts cannot be resolved safely.
2. Add the private destination address and complete the verification email.
3. Open routing rules and enable the catch-all rule. Choose **Send to a Worker**, then the SDP Worker name from `wrangler.jsonc` (default `static-domain-portfolio`).
4. Verify the catch-all is active and the Worker has its `email` handler deployed. The Worker rejects invalid addresses instead of forwarding every random local part. Existing explicit address rules may take precedence; inspect them.
5. Test the complete browser challenge and mail delivery. A revealed address is not proof that SMTP forwarding is working. Check the recipient and Email Routing logs, and test rejection of an invalid alias.

## How an inquiry travels

Browser loads parking HTML → user clicks reveal → Turnstile callback supplies token → same-origin POST `/api/contact` → Worker validates host, origin, rate limit and Siteverify → Worker issues signed address → visitor sends email → Cloudflare catch-all invokes `email()` → signature and expiry verified → message forwarded to verified destination. Forwarded messages include `X-SDP-Domain` to identify the originating site. Portfolio-generated aliases identify the portfolio hostname; a buyer can specify the desired domain in the message.

No database stores generated aliases. Aliases are not bound to the buyer's mailbox or device; possession is enough. They can receive multiple messages until expiry. Outbound anonymous replies are not implemented. Replying from your destination mailbox may reveal it; use a separately provisioned outbound alias if necessary. For exact format and expiry behavior see [alias protocol](@/internals/aliases.md).

## References

[Turnstile setup](https://developers.cloudflare.com/turnstile/get-started/) · [Server-side validation](https://developers.cloudflare.com/turnstile/get-started/server-side-validation/) · [Email Routing](https://developers.cloudflare.com/email-service/get-started/route-emails/) · [Email Worker handler](https://developers.cloudflare.com/workers/runtime-apis/handlers/email/)
