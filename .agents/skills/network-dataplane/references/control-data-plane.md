# Control plane and data plane

Control plane receives and validates routes/policy, runs appropriate best-path/next-hop processing, and publishes effective forwarding state. RIB may hold candidates and selected paths; FIB stores effective forwarding actions. Import policy is applied before route eligibility/best-path as required by the implementation, not universally after RIB. Data plane performs bounded lookup, not BGP best-path or controller RPC per packet. Initial readiness must represent a complete allowed effective view, not merely a connected peer. On update error preserve a prior still-permitted coherent state or fail according to policy; do not silently publish a half table.

Use the actual project contract and version-matched [primary sources](official-sources.md).
