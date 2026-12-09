# L2TP and IPsec boundaries

IPsec protects L2TP control/data according to negotiated selectors; lwIP handles PPP/L2TP, not ESP/IKE. Define which engine owns UDP transport, where inner PPP frames/IP packets cross and which buffers are retained. Ensure L2TP traffic cannot escape unprotected when SA disappears; do not use direct UDP fallback. Verify negotiated ports, PPP readiness, MTU overhead and shutdown order across engines; no assumed generic raw socket capability.

Verify the actual selected version and [primary sources](official-sources.md).
