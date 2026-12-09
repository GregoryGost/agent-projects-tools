# Packet and state ownership

For each stage identify creator, owner, mutable region, reference/copy/borrow, transfer success/failure and final free. A pooled slice or native pointer cannot survive recycle; a ref-counted packet is not automatically writable. Define owner on overflow, cancellation, enqueue error and endpoint failure. Include FIB snapshot lifetime, FD and worker ownership; never free native resources before callbacks/I/O stop. Prefer existing stack queues and pool semantics; measure cross-language copies without inventing unsafe zero-copy.

Use the actual project contract and version-matched [primary sources](official-sources.md).
