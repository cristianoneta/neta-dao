# NETA Exodus routing

The public entry is https://cosmoot.com/exodus/. Its fixed upstream is the existing
independent NETA application. The same application supports its previous hostname
and `/exodus/`, using the same persisted registration records. No main navigation
link is added. HTML and HTTP responses exclude indexing; this is not access control.

## Request boundaries

Only the cosmoot.com origin receives this route. Six page paths, nine bundled
assets, robots.txt and four specific API routes are allowlisted. GET and HEAD are
read-only. POST is limited to `/exodus/api/register`, requires an exact same-origin
Origin header and JSON content, and is bounded to 12,000 bytes including streamed
bodies. The downstream app must independently verify the signed wallet proof,
campaign, origin, revision and expiry. Header checks alone never establish ownership.

No visitor Cookie, Authorization, Referer or forwarding headers reach the upstream.
The destination is a source constant, not a URL supplied by a visitor. Responses
must carry `X-Neta-Exodus: migration-v1`; redirects and unexpected login HTML are
rejected. API errors retain their status. Responses are bounded to 4 MiB and use
no-store. A timeout does not establish that a registration failed; the UI must query
the stored receipt before offering another signature.

## Release and rollback

Publish compatible application source first, then pass the repository checks and
run the deliberate Cloudflare release with the exact current main commit. Verify
all six pages, versioned assets, the pending snapshot status and the supported
registration path using synthetic local proofs. Do not write to real wallets for
release validation. Preserve the existing R2 records and historical signature bytes.

Revert only this route and invocation additions to roll back. The previous
independent hostname remains available. Do not roll back registration storage,
change snapshot policy or copy stale data over current observations.

## Validation

Focused tests cover route/host isolation, request and response size bounds,
credential stripping, Origin checks, redirect/login rejection and ambiguous errors.
The compiled Pages Worker and real workerd checks exercise the prefix and synthetic
registration forwarding in addition to the existing data and governance routes.
No live load, transaction or destructive security test is part of this change.
