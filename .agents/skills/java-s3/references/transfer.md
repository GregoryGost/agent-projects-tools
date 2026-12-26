# Streaming and multipart

For known lengths provide the exact byte count. For unknown lengths avoid full in-memory buffering and choose a supported streaming or multipart mechanism. Budget part size times concurrent transfers plus buffers and retries. Record upload ID and part numbers and verify completion results. Multipart ETags are not a general full-object MD5 guarantee.

For failures stop scheduling, account for in-flight parts, abort owned incomplete uploads when appropriate and verify cleanup. Reconcile ambiguous completion by object identity, version and checksum. Use an approved lifecycle cleanup policy for orphaned parts. Close or explicitly abort incomplete download streams according to transport semantics.
