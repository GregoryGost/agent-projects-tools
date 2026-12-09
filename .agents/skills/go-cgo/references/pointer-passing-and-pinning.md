# Pointer origin, retention and pinning

Determine allocation origin at runtime; a cast to unsafe.Pointer, a C typedef or uintptr does not turn Go storage into native storage. Check the pointer graph and the accessible memory region. For a struct field the relevant region is that field; for an array/slice element it is the entire array/backing array, including other elements. A pointer passed to C is implicitly pinned for the call, not for asynchronous retention. Memory containing references to unpinned Go memory cannot be passed; pin nested Go objects separately when they need to be accessible. Do not let native code write Go pointer-bearing slots as if they were plain bytes; pinning does not implement Go GC write barriers. Prefer Go-side typed assignments or pointer-free native data, and verify any exceptional shared-pointer design against the exact runtime contract.

Go 1.21+ runtime.Pinner allows retained addresses of eligible pinned Go objects. Retain the Pinner itself for the whole interval; Pin is not synchronization and does not recursively pin referents. Match pin/unpin counts; Unpin releases all pins owned by that Pinner. Do not copy an in-use Pinner. Clear native copies and wait for every actual access (including queued work and callbacks) before unpinning. On older Go use supported alternatives (e.g. C-owned storage); never assume current docs apply retroactively.

C may not retain ordinary Go slice/string/channel descriptors or _GoString_ after the call. A Go function exported to C may return or write a pointer to correctly pinned Go memory under the same rules; it cannot return a Go slice/string descriptor as a retained object. Never hide an unpinned pointer in uintptr or C memory to evade checking. A handle is a token, not an address. KeepAlive establishes reachability, not pinning, locking or protection from explicit close/free. Follow unsafe.Pointer conversion patterns precisely.

For a synchronous C reader of a byte array, first check len > 0 before taking &b[0]; pass a length representable in the actual C type and keep C from retaining the pointer. For a retained buffer, use a C-owned copy with matching release or a dedicated live Pinner and an explicit completion protocol. A defer Unpin immediately after asynchronous submission is wrong. If Go writes pointer fields in native memory, initialize that memory on the C side; current cgo checks can misinterpret uninitialized contents. See version-specific restrictions.

**Verify:** positive and isolated negative pointer cases, nested references, empty buffers, failed submission, cancellation and release after actual completion. Passing cgocheck is not proof of pointer safety.

Sources: [pointer rules](https://pkg.go.dev/cmd/cgo#hdr-Passing_pointers), [Pinner](https://pkg.go.dev/runtime#Pinner), [KeepAlive](https://pkg.go.dev/runtime#KeepAlive), [unsafe](https://pkg.go.dev/unsafe), [Go 1.21](https://go.dev/doc/go1.21).

## Minimal retained-pointer example (Go 1.21+, single caller)

This deliberately small program demonstrates retention across two calls, not a thread-safe production API. The native second call consumes and clears the pointer synchronously; it never retains any other copy. In an asynchronous implementation replace this completion point with the real unregister/drain/join contract, including failure paths. Do not copy this pattern as a deferred Unpin if native access might continue.

```go
package main

/*
#include <stddef.h>
static unsigned char *retained;
static void retain_byte(unsigned char *p) { retained = p; }
static unsigned char consume_and_clear(void) {
    unsigned char v = *retained;
    retained = NULL;
    return v;
}
*/
import "C"

import "runtime"

func main() {
    b := []byte{42}
    var pin runtime.Pinner
    pin.Pin(&b[0])
    C.retain_byte((*C.uchar)(&b[0]))
    v := C.consume_and_clear() // all native access and retention ends
    pin.Unpin()
    if v != 42 {
        panic("unexpected byte")
    }
}
```

For a synchronous, non-retaining C call, pass an eligible pointer and validated length only for that call; no explicit Pinner is required for the implicit pin. For an empty byte slice, avoid taking its first element. For an async submission without proof of a release barrier, neither a deferred Unpin nor a C-owned copy with deferred free is safe.
