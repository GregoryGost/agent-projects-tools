# HTTP and REST semantics

Use consistent resource identity, safe method semantics, status codes, content negotiation, cache controls and conditional requests. Check `Location` on creation where promised, empty 204 bodies, `ETag` validators and `If-Match` conflict semantics. Use stable ordering and opaque cursors with clear invalidation rules.

For non-idempotent operations scope replay keys by principal and operation. Persist outcome and request fingerprint under a documented window. Define concurrent duplicate behavior. Map failures to RFC 9457 Problem Details where selected. Keep stable problem types and avoid exposing internal messages.
