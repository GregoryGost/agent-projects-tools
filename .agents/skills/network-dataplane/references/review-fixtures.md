# Static review fixtures and expected conclusions

Use these as reasoning cases; require explanation and a counterexample, not keyword matching. Not runtime tests.

| Fixture | Given contract and expected finding |
| --- | --- |
| Minimal L3 | No BGP/VPN; validate IP, route and allowed egress; no new state table or overlay |
| Kernel router | Existing kernel FIB/filter handles forwarding; inspect hooks, no mandatory userspace stack |
| Relay | TCP terminates locally and new socket connects; describe distinct transport and reverse, not raw NAT |
| Overlap | Policy selects table first; /24 in that table beats /16; equal prefix uses declared priority, not insertion order |
| Withdrawal | Same prefix static and BGP; withdraw BGP only, recompute static if eligible |
| Concurrent update | Policy pointer updated before FIB independently; mixed view possible, need coherent read/lifetime |
| Tighter protection | Old DIRECT writer paused before send; new VPN-only effective, old send must be prevented/revalidated, queue addressed |
| Protect failure | Only authorized VPN or protected direct; protect fails, do not send unprotected |
| Bootstrap | BGP inside VPN but FIB depends on peer; preconfigured permitted inside path required, no physical bypass |
| DNS/IPv6 | v4 route only with unobserved IPv6, DNS outside policy; leak claim not proved |
| Malformed | Non-first fragment lacks ports; no unchecked L4 parse; actual stack handles fragmentation/MTU |
| Overflow/stop | Queue rejects ownership; producer releases; cancel/wake/drain then close, reject stale session |
| Fast path | Cached next hop changes; invalidate or verify current eligibility before final egress |
| Unknown failure policy | Missing allowed fallback; flag unresolved, do not choose DIRECT |
| Inactive dependency | network-core missing/inactive; cannot apply dataplane, no silent activation |

Review actual implementation separately; a correct fixture conclusion alone does not establish a real product's safety.

Use the actual project contract and version-matched [primary sources](official-sources.md).
