# Authentication, proposals and crypto policy

Validate peer identity against configured ID and certificate trust/name constraints; PSK identity and key strength are separate from transport reachability. Verify selected EAP/auth methods and plugin support. Distinguish IKE proposal, ESP proposal, integrity/AEAD, DH/PFS and negotiated values. Use RFC 8221/8247 as updated by RFC 9395, current applicable IANA registry and organizational requirements. Never automatically fall back to deprecated algorithms or log keys/PSKs. Handle secrets via approved storage and record only safe negotiation metadata.

Verify the actual selected version and [primary sources](official-sources.md).
