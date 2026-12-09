# Ingress, classification and egress gates

Ingress identifies trusted interface/endpoint, direction, family, session and configuration generation. Validate lengths, IP version, extension chain and fragmentation at the real parser boundary; do not redo verified stack validation. Classify local/forward/relay/unsupported and identify flow lookup, applicable security and routing checks in architecture-specific order. A cached or local handler must not skip required gates. Revalidate actual egress eligibility including session/route policy and socket protection; explicitly handle unavailable endpoints. Never treat packet DSCP, source, tag or payload as a trusted internal permission. Record each failure action and resource release.

Use the actual project contract and version-matched [primary sources](official-sources.md).
