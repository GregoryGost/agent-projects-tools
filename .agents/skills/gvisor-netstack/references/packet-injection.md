# Packet injection and outbound delivery

Identify validated protocol number, packet format and link dispatcher entry; inject only after correct header/family and ownership checks. Trace stack outbound packet to real egress, not merely a channel read. If endpoint writes multiple packets, honor returned count/errors and caller ownership per version; do not re-send accepted datagrams. On receive error or shutdown stop ingress before freeing stack. Verify packet metadata and offload handling with synthetic and real authorized I/O.

Verify the actual selected version and [primary sources](official-sources.md).
