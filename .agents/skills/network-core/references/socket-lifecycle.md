# Socket lifecycle and options

Identify family/type/protocol, bind address/port/interface semantics, nonblocking connect completion (e.g. Linux SO_ERROR), listen backlog and accepted socket ownership. Distinguish shutdown from close, duplicated descriptors and concurrent I/O. Verify platform-specific SO_REUSEADDR/SO_REUSEPORT, buffer sizes and keepalive; no assumption of portability. Timeouts and cancellation must actually wake/drain blocked I/O; no close-by-number after ownership transfer. Capture errno or equivalent at the failing call; test resource exhaustion, bind conflicts and repeated stop/start.

Use the actual project contract and version-matched [primary sources](official-sources.md).
