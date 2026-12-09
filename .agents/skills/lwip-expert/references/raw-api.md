# Raw TCP/UDP PCB contracts

Use PCB operations in core context. For TCP receive, inspect callback return ownership and when tcp_recved advances window; p==NULL indicates peer close per contract. tcp_write may copy or retain memory depending on flags; keep non-copied data valid until permitted. Handle ERR_MEM through documented retry/sent/poll behavior; tcp_close can fail, tcp_abort invalidates PCB and callback return must follow contract. UDP send/input pbuf ownership differs; inspect exact API rather than copying TCP pattern.

Verify the actual selected version and [primary sources](official-sources.md).
