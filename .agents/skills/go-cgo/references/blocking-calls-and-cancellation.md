# Blocking native calls, cancellation and resource bounds

Determine whether each C call may block (I/O, mutex, callback, vendor wait), how the native API interrupts it and which thread may request interruption. A Go context cancellation or timeout does not terminate a C invocation. Moving a blocking call to a goroutine and returning early does not stop that call or release its buffers, handle, OS thread or descriptor. Even with cancellation, keep resources alive until the call and all retained accesses complete.

Bound admission/concurrency when actual load warrants it. cgo may release scheduler capacity for other goroutines, but a blocked native call still occupies an OS thread; GOMAXPROCS is not a native thread limit. Follow native timeout/stop/interrupt protocols and thread-affinity requirements. Avoid pthread_cancel, forced thread termination or closing a borrowed FD as a universal way to interrupt native work. Do not use a signal to arbitrarily unwind a Go stack.

**Bad:** select on ctx.Done(), defer free(buffer), while a goroutine remains inside C with buffer.
**Good:** request documented cancellation, keep ownership until acknowledgement and join; when the deadline expires report incomplete stop and preserve resources until safe release. If a truly uninterruptible library must have a hard kill deadline, consider process isolation only under the actual project contract.

Test deterministic block/unblock and cancellation before/during/after submission; check late completion, no premature free, resource ceilings and actual shutdown latency. Sources: [context](https://pkg.go.dev/context), [runtime](https://pkg.go.dev/runtime), [cgo implementation](https://go.dev/src/runtime/cgocall.go), selected native API.
