# C-to-Go callbacks and foreign threads

Use supported //export entrypoints and the generated C declarations (with a deliberate public wrapper if needed). The runtime supports callbacks on threads created by the native host on supported cgo targets; do not manually call internal runtime entrypoints, assume a native thread is a Go goroutine, cache runtime-internal thread structures or require LockOSThread for every callback. Check loader initialization and the target build mode, and do not call Go from unsupported contexts (e.g. ordinary POSIX signal handlers, unsafe loader-lock contexts). Do not rely on implementation-specific initialization timing.

Identify whether the callback can be concurrent, synchronous/reentrant, asynchronous, invoked during registration or cleanup, or tied to a native thread. Keep callback input valid only for the documented scope. On asynchronous dispatch copy or retain resources legally before returning; do not block a host thread unexpectedly. Use bounded queues and explicit overflow/backpressure policy only if asynchronous dispatch is part of the design. Make thread attachment requirements for other runtimes explicit; Go attachment does not attach a JVM or grant an arbitrary JNIEnv.

**Bad:** assume callback invocation is serialized because the Go caller used one goroutine; call exported Go code from a native signal handler; hold a borrowed native argument after the callback.
**Good:** check actual C library callback contract and test using real pthread/Win32 threads or host equivalent. Exercise nested callbacks and state lifetime. Translate routine errors at the boundary, and follow error-and-panic-boundaries.md.

See [cmd/cgo](https://pkg.go.dev/cmd/cgo), [runtime/cgocall.go](https://go.dev/src/runtime/cgocall.go) and Go source under misc/cgo/test or src/cmd/cgo/internal/test for the actual tag. Runtime implementation/tests are diagnostic evidence, not a public ABI.

## Native host test example (POSIX target supporting c-shared)

This is a minimal single-process test of the actual exported ABI and a callback into Go on a native pthread, not a mandatory application architecture. Use a disposable Go package containing only the library source, with the C host source outside that package so it is not compiled into the Go library.

library.go:

```go
package main

/*
#include <stdint.h>
*/
import "C"

//export Answer
func Answer() C.int32_t {
    return 42
}

func main() {}
```

host.c (separate directory, generated libboundary.h from this build):

```c
#include <pthread.h>
#include "libboundary.h"

static void *worker(void *arg) {
    int32_t *result = arg;
    *result = Answer();
    return NULL;
}

int main(void) {
    pthread_t thread;
    int32_t result = 0;
    if (pthread_create(&thread, NULL, worker, &result) != 0)
        return 1;
    if (pthread_join(thread, NULL) != 0)
        return 2;
    return result == 42 ? 0 : 3;
}
```

On a compatible Linux toolchain, set out and host_src to the actual authorized absolute paths (the output directory must already exist and host_src must point to the separate host.c). Run from the directory with library.go. The named Go file is self-contained and does not require adding a module; a real multi-file binding should use its existing project build instead.

```sh
CGO_ENABLED=1 go build -buildmode=c-shared -o "$out/libboundary.so" library.go
cc -pthread -I"$out" "$host_src" -L"$out" -lboundary -o "$out/host"
LD_LIBRARY_PATH="$out" "$out/host"
```

Use the selected compiler and run these in sequence, stopping on failure. Where the toolchain supports it, set GOEXPERIMENT=cgocheck2 for a separate pointer-check build. Do not change global loader configuration or unload the library; process exit ends this fixture. A successful single call does not establish production drain or repeated-load safety.
