# Primary sources and version boundaries

Check the selected tag/module version, applicable RFC updates/errata, platform and build options. A moving upstream branch is not a compatibility guarantee. Additional authoritative lookup points are not proof that all sections have been reviewed or the target has been tested. Do not install or upgrade dependencies implicitly.

- [RFC 4271](https://www.rfc-editor.org/rfc/rfc4271), [4760](https://www.rfc-editor.org/rfc/rfc4760), [7606](https://www.rfc-editor.org/rfc/rfc7606), [4724](https://www.rfc-editor.org/rfc/rfc4724), [8212](https://www.rfc-editor.org/rfc/rfc8212), [9234](https://www.rfc-editor.org/rfc/rfc9234), [7454](https://www.rfc-editor.org/rfc/rfc7454): BGP FSM, MP, updates/error handling, restart, default policy, roles/leak prevention and operational security. 4271, 8212 and 9234 retrieved; check applicable updates and capability support.
- [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632) for CIDR/LPM, not best-path selection.
- [GoBGP upstream and docs](https://github.com/osrg/gobgp), [BART upstream](https://github.com/gaissmai/bart), [BART Go API](https://pkg.go.dev/github.com/gaissmai/bart): inspected upstream overview and BART concurrency/snapshot value warning. Check exact GoBGP major/generated API and BART table version, license and examples; no exhaustive version or API audit.
