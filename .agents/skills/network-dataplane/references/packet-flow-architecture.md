# Packet flow contract and architecture

Reconstruct the real path from source, config, interfaces and tests; an architecture component diagram alone is insufficient. For each packet class record entry, direction, format, stage, state owner, next action, exit or re-entry, failure and trust transition. Use a stage table and scenario traces; document in existing architecture or an authorized docs/architecture/PACKET-FLOW.md equivalent only if needed. No new file on read-only review. Explicitly show return path (not presumed symmetric), inner/outer packets, local services and locally generated traffic. L3 forwarding, local host I/O, and transport relay have different packet/TTL/state semantics. RouterOS is conceptual inspiration, not a fixed chain contract.

Use the actual project contract and version-matched [primary sources](official-sources.md).
