# Import/export policy and defaults

RFC 8212 specifies no eBGP route acceptance/advertisement absent explicit import/export policy. Verify actual speaker defaults and configured peer roles. Apply prefix/AS-path/community rules and authorized default-route behavior; deny unintended redistribution and route leaks. Use documented validation and exact policy order, avoid silently replacing project decisions. RFC 9234 BGP Roles/OTC applies where negotiated/implemented; it is not a replacement for filters. Test allowed, denied and ambiguous candidates and export observations.

Verify the actual selected version and [primary sources](official-sources.md).
