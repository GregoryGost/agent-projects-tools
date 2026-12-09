# DoH transport

RFC 8484 uses HTTPS and DNS wire messages with application/dns-message; GET encodes query using base64url without padding, POST carries message body. Verify endpoint URI, HTTP status, content type, size, DNS response semantics and TLS server identity. HTTP cache policy and DNS TTL must remain consistent; don't let HTTP redirects or proxy changes silently alter trusted endpoint/route. Bound requests, body size and deadlines. DoH is encrypted transport to resolver, not proof of DNSSEC or absence of all leaks.

Verify the actual selected version and [primary sources](official-sources.md).
