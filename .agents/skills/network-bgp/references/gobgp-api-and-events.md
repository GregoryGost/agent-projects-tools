# Snapshot and route-event reconciliation

ListPath or equivalent snapshot plus watch events need documented initial state and ordering. Establish subscription/barrier or buffer/reconcile deltas with verified identifiers; if no loss-free contract resync rather than assuming atomic list+watch. Track family, peer/path ID and session generation; dedup and handle withdrawal/replacement. Ignore late events from previous sessions. Apply policy before publishing coherent effective view; test update during initial sync, event loss, cancellation and reconnect.

Verify the actual selected version and [primary sources](official-sources.md).
