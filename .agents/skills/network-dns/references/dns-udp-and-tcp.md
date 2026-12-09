# UDP, TCP fallback and EDNS

UDP DNS response may be truncated (TC); use applicable TCP retry with same query semantics and bounded deadline. TCP uses length-prefixed messages; support pipelining/connection reuse only per actual API and RFC 7766. EDNS(0) advertises UDP payload size, not guaranteed path MTU; account for fragmentation, EDNS errors and compatible retry without downgrading DNSSEC/security policy. Do not cache a truncated answer as complete. Test oversized responses, UDP loss, TCP failure and wrong response.

Verify the actual selected version and [primary sources](official-sources.md).
