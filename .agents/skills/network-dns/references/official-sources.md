# Primary sources and version boundaries

Check the selected tag/module version, applicable RFC updates/errata, platform and build options. A moving upstream branch is not a compatibility guarantee. Additional authoritative lookup points are not proof that all sections have been reviewed or the target has been tested. Do not install or upgrade dependencies implicitly.

- [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034), [1035](https://www.rfc-editor.org/rfc/rfc1035), [6891](https://www.rfc-editor.org/rfc/rfc6891), [7766](https://www.rfc-editor.org/rfc/rfc7766): DNS architecture/wire, EDNS and TCP. Check updating RFCs for actual role.
- [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308), [9520](https://www.rfc-editor.org/rfc/rfc9520) (updates 2308, 4035 and 4697; section 3.2 and 3.4 failure caching), [4033](https://www.rfc-editor.org/rfc/rfc4033), [4035](https://www.rfc-editor.org/rfc/rfc4035): TTL, negative caching and DNSSEC.
- [RFC 7858](https://www.rfc-editor.org/rfc/rfc7858), [8310](https://www.rfc-editor.org/rfc/rfc8310), [8484](https://www.rfc-editor.org/rfc/rfc8484), [9250](https://www.rfc-editor.org/rfc/rfc9250), [6147](https://www.rfc-editor.org/rfc/rfc6147): DoT/auth profiles, DoH, DoQ and DNS64. 8310 and 8484 retrieved.
- [miekg/dns upstream](https://github.com/miekg/dns), [Go API Client.Exchange](https://pkg.go.dev/github.com/miekg/dns#Client.Exchange): inspected no retry/TCP fallback behavior; verify exact selected version, server lifecycle, TLS API and LICENSE.
- RFC 9520, 8484, 8310 and miekg/dns API retrieved; other links are version-aware lookup points. No exhaustive DNS resolver source audit or verification of target upstream.
