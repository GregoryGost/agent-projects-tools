# OS-thread affinity, TLS and signals

Use runtime.LockOSThread when a native API requires the same thread for a sequence or thread-local state. Establish where the thread is created, whether it must be the main thread, who owns init/cleanup and when it is safe to UnlockOSThread. It is not a generic cgo requirement or a global thread lock. If the API must run on a particular externally owned thread, locking an arbitrary goroutine is insufficient. Pair locks/unlocks according to runtime contract and do not return a thread to the scheduler with contaminated state. Capture thread-local errno or other native last-error state at the actual call boundary, not from a later unrelated Go/C call.

On Unix follow the selected os/signal documentation for Go programs with cgo and non-Go programs using Go libraries: signal masks, alternate signal stacks and different behavior on Go/non-Go threads. In a Go program with cgo, non-Go signal handlers installed with sigaction must use SA_ONSTACK; for synchronous signals preserve the Go handler and forward signals occurring while executing Go code as documented. Do not change masks of Go-runtime-created threads. A non-Go host loading c-shared/c-archive has different handler installation/chaining behavior; read that separate os/signal contract. Do not replace runtime handlers or masks indiscriminately. Ordinary exported Go functions are not async-signal-safe POSIX handlers. Native handlers must use the platform's signal-safe protocol (e.g. notify a regular worker via an appropriate mechanism) and preserve required chaining.

Where JNI is selected, JNIEnv is thread-specific; JavaVM attachment/detachment and local/global reference rules remain a separate platform contract. Do not detach a VM-owned thread merely because the Go callback ended. Other native TLS APIs may differ.

**Bad:** call TLS-dependent init and cleanup from unrelated goroutines; install a signal handler that directly calls Go.
**Good:** route the required sequence to the proper OS thread, establish cleanup and use the actual native signal protocol.

Verify thread identity where required, cancellation and cleanup, actual host signal behavior in isolation. Sources: [LockOSThread](https://pkg.go.dev/runtime#LockOSThread), [os/signal](https://pkg.go.dev/os/signal), [JNI tips](https://developer.android.com/training/articles/perf-jni), platform docs.
