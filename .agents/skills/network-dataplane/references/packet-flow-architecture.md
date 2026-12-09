# Packet flow contract and architecture

Reconstruct the real path from source, config, interfaces and tests; an architecture component diagram alone is insufficient. For each packet class record entry, direction, format, stage, state owner, next action, exit or re-entry, failure and trust transition. Use a stage table and scenario traces; document in existing architecture or an authorized docs/architecture/PACKET-FLOW.md equivalent only if needed. No new file on read-only review. Explicitly show return path (not presumed symmetric), inner/outer packets, local services and locally generated traffic. L3 forwarding, local host I/O, and transport relay have different packet/TTL/state semantics. RouterOS is conceptual inspiration, not a fixed chain contract.

## Illustrative stage contract (userspace L3 path)

| Stage | Input / owner | Decision and next stage | Failure / ownership |
| --- | --- | --- | --- |
| Ingress | One owned IP packet; trusted endpoint/session context | Validate using selected parser; classify origin and direction | Reject malformed/unsupported input and release |
| Policy | Validated packet and applicable session/policy state | Local service, forward, relay or deny; required gates precede use of a cached decision | Deny/reject according to actual policy, release or transfer error generation |
| Lookup | Destination plus selected policy context and coherent FIB generation | Resolve eligible action/next hop, retain required snapshot lifetime | No allowed route: explicit failure action; never an implicit bypass |
| Engine/relay | Packet or flow accepted by selected egress adapter | Engine may transform/encapsulate; relay may terminate and originate a distinct transport | Define transfer success, rejected enqueue and error release |
| Egress | Actual output and current effective eligibility | Final protection check at defined enforcement boundary, then authorized send | Denied/stale: reclassify only if permitted or release; no send after restrictive cutoff |

Use the actual stage order and ownership API, not this table as a universal pipeline. A local reply or generated ICMP error is new origin traffic; the reverse path has its own ingress, trust checks and destination/flow decision. Record where transformation changes packet identity and when re-entry is permitted.

Use the actual project contract and version-matched [primary sources](official-sources.md).
