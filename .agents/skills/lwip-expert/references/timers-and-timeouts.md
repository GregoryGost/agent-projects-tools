# Timeouts and clock integration

Verify sys_now monotonic wrapping contract, timeout execution and actual port timer mode. In NO_SYS periodically invoke sys_check_timeouts as specified; threaded mode uses core scheduling. Pair sys_timeout with cancellation when associated owner dies; avoid duplicate scheduling and callbacks after free. Handle sleep/long gaps and timer overflow per stack API. Test delay, retry, callback reentry and shutdown without fake time assumptions.

Verify the actual selected version and [primary sources](official-sources.md).
