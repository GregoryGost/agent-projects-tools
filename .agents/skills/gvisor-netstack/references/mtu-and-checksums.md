# MTU, checksum and offload integration

Match NIC/link MTU and selected IP families to actual outer overhead. Verify checksum validation/offload capability, GSO metadata and packet format on each link endpoint. Do not treat aggregated packets or uncomputed TX checksums as malformed wire packets; do not accept unvalidated input merely because another interface offloads. Use stack fragmentation/PMTU facilities only as actually supported; test near-MTU, ICMP PTB, fragments and unsupported protocols.

Verify the actual selected version and [primary sources](official-sources.md).
