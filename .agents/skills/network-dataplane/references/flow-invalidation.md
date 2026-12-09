# Route changes and existing flows

Define new packet/flow and existing flow behavior per event:
| Event | Required contract |
| --- | --- |
| UPDATE / new route | Effective policy and new lookup; existing flow pin/revalidate/terminate |
| WITHDRAW | Remove source contribution; recompute alternative; handle cached/queued decisions |
| DIRECT to protected VPN/DROP | Enforce tighter rule at specified egress boundary; invalidate/revalidate/terminate and handle queue |
| VPN to DIRECT | Only explicitly allowed migration/pinning/termination; do not silently weaken |
| Concurrent FIB update | Coherent read, retained snapshot and allowed final send |
| Network, tunnel or peer loss | Declared stale/failure/recovery semantics |
| Session/profile switch | Reject old events, flows, sockets, queued work and generations |

Good: serialize restrictive publication with final eligible submission or revoke/wait for old senders before declaring the application-side cutoff effective; account for downstream ownership and in-flight operations at the specified enforcement boundary. Bad: load new atomic FIB while an existing DIRECT writer continues using old decisions. Also bad: assert physical leak prevention based only on a successful socket close while old TCP data or device-queued traffic may still be sent. TCP endpoint migration can change source IP and transport state; no transparency guarantee. Already transmitted packets cannot be recalled. Previously submitted packets require a verified downstream policy/queue contract if physical egress is the claimed boundary; do not promise revocation that the platform cannot enforce.

Use the actual project contract and version-matched [primary sources](official-sources.md).
