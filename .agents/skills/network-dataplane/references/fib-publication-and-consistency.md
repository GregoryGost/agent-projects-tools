# FIB publication and concurrent updates

Choose consistency appropriate to architecture: immutable snapshot + atomic pointer, RCU/read epoch, lock or transactional incremental update. Readers must observe a coherent applicable generation; independently atomic policy and FIB pointers can still yield mixed state. Retain old snapshots until last reader finishes, including nested mutable values; account for queued packets. Reconcile initial snapshot with event stream using documented ordering/barrier/version or resync; stale callbacks from previous sessions must be rejected. Define effective time of a restrictive policy and synchronize final send/queue/worker behavior; publication alone does not revoke a decision already made. Already transmitted packets cannot be recalled.

Use the actual project contract and version-matched [primary sources](official-sources.md).
