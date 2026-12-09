# Rekey, reauthentication and SA lifetime

Rekey replaces keys/SA without necessarily authenticating identity again; reauthentication repeats authentication and may recreate CHILD SAs. Respect soft/hard lifetimes, peer-initiated events, jitter and overlapping old/new SAs. strongSwan IKEv2 make-before-break can reduce interruption but requires peer support for overlap; defaults vary by release. Do not delete the still-required old SA prematurely or treat overlap as leak. Test simultaneous rekey, peer failure, expiration and data transfer across renewal; preserve policy throughout.

Verify the actual selected version and [primary sources](official-sources.md).
