# MTU, fragmentation and IPv4/IPv6

Build asymmetric MTU/overhead scenarios based on target topology; test just below/at/above effective MTU, PMTUD/PTB, black-hole recovery and fragments. IPv4 DF and IPv6 forwarding differ; test only supported families/protocols and actual error semantics. Validate route exclusions, default routes, link-local scope and separate DNS AAAA reachability. Capture on inner/outer links; distinguish offload aggregated size from wire size. No universal MTU setting.

Verify the actual selected version and [primary sources](official-sources.md).
