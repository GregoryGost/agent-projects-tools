# UDP datagram and congestion semantics

Preserve datagram boundaries; detect truncation with the actual recv API and do not concatenate fragments of independent messages. A zero-length UDP datagram is valid; it is not TCP EOF. UDP does not promise delivery, ordering or duplicate suppression. Design application retries and congestion control only as the protocol requires; bound size, amplification, queues and retries (RFC 8085). Separate connected UDP socket peer filtering from a reliable session. Test loss, reorder, duplicates, oversized datagrams and ICMP errors.

Use the actual project contract and version-matched [primary sources](official-sources.md).
