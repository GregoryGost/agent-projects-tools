# Route update and BGP tests

Use isolated peers and test prefixes/ASNs, explicit import/export and no production announcements. Verify received/accepted/selected RIB and effective FIB, actual packet path for overlap/default/exclusion, equal prefix and source-specific withdrawal with static alternative. Test reconnect, stale/graceful-restart policy, update during initial snapshot, concurrent FIB lookup and restrictive route change with paused old flow/queue. Session Established alone is insufficient.

Verify the actual selected version and [primary sources](official-sources.md).
