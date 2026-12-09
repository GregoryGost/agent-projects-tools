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

Good: serialize restrictive publication with final eligible send or revoke/wait for old senders before declaring the new policy effective; handle in-flight operations at actual boundary. Bad: load new atomic FIB while an existing DIRECT writer continues using old decisions. TCP endpoint migration can change source IP and transport state; no transparency guarantee. Already transmitted packets cannot be revoked.

Use the actual project contract and version-matched [primary sources](official-sources.md).
