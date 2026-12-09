# C-to-Go callbacks and foreign threads

Use supported //export entrypoints and the generated C declarations (with a deliberate public wrapper if needed). The runtime supports callbacks on threads created by the native host on supported cgo targets; do not manually call internal runtime entrypoints, assume a native thread is a Go goroutine, cache runtime-internal thread structures or require LockOSThread for every callback. Check loader initialization and the target build mode, and do not call Go from unsupported contexts (e.g. ordinary POSIX signal handlers, unsafe loader-lock contexts). Do not rely on implementation-specific initialization timing.

Identify whether the callback can be concurrent, synchronous/reentrant, asynchronous, invoked during registration or cleanup, or tied to a native thread. Keep callback input valid only for the documented scope. On asynchronous dispatch copy or retain resources legally before returning; do not block a host thread unexpectedly. Use bounded queues and explicit overflow/backpressure policy only if asynchronous dispatch is part of the design. Make thread attachment requirements for other runtimes explicit; Go attachment does not attach a JVM or grant an arbitrary JNIEnv.

**Bad:** assume callback invocation is serialized because the Go caller used one goroutine; call exported Go code from a native signal handler; hold a borrowed native argument after the callback.
**Good:** check actual C library callback contract and test using real pthread/Win32 threads or host equivalent. Exercise nested callbacks and state lifetime. Translate routine errors at the boundary, and follow error-and-panic-boundaries.md.

See [cmd/cgo](https://pkg.go.dev/cmd/cgo), [runtime/cgocall.go](https://go.dev/src/runtime/cgocall.go) and Go source under misc/cgo/test or src/cmd/cgo/internal/test for the actual tag. Runtime implementation/tests are diagnostic evidence, not a public ABI.
