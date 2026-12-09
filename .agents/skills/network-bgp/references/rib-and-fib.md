# RIB/FIB and route-source reconciliation

Track Adj-RIB-In/selected local RIB/export view as supported by implementation; FIB includes effective actions after project policy and next-hop resolution. Preserve separate contributions from BGP, static and other sources. WITHDRAW removes specific advertised path, not every route at prefix; recompute alternatives. Equal prefixes and table policy require explicit priority. A FIB lookup uses LPM within selected table, not full BGP best path per packet. Initial readiness requires complete eligible view, not session state.

Verify the actual selected version and [primary sources](official-sources.md).
