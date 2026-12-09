# Memory ownership across allocators

Record allocator/domain, owner, borrow scope, mutability, transfer point, deallocator and failure cleanup for each pointer, buffer or resource. Ownership and pinning are separate: pinning is a GC/address guarantee, not a transfer of ownership or permission to write. Treat borrowed native memory as invalid after the native API's documented lifetime, even when a Go object still refers to it.

C.CString and C.CBytes allocate native copies to be freed with the corresponding C allocator (normally C.free via a compatible wrapper). C.GoString, C.GoStringN and C.GoBytes copy into Go-owned memory. cgo's special C.malloc wrapper terminates on allocation failure, unlike ordinary C malloc; where recoverable OOM is actually required, use a native function with an explicit failure contract. Do not pass Go allocation to free/realloc; do not free a vendor allocation with an unrelated allocator/CRT. For DLL boundaries, keep allocation and release in the owning domain unless a documented compatible allocator is shared.

Use deterministic cleanup for owned resources on every path including partially successful initialization, failed transfer and panic policy. Finalizers and runtime.AddCleanup (Go 1.24+) are nondeterministic fallback mechanisms, not a timely release guarantee, a join or a substitute for explicit Close. Avoid self-retention in cleanup arguments and check reachability where a finalizer could race a native borrow.

**Bad:** free an input after a failed call without checking whether the callee consumed it; free a buffer returned from an SDK using C.free by name alone.
**Good:** derive the exact success/failure contract from the SDK; call its release function once and clear the owner's reference only at the agreed transfer point.

Verify partial-init unwind in reverse dependency order, zero-size/null semantics, allocator failure where supported, repeated cleanup according to API, and allocation/free balance with native tooling where applicable. See [cmd/cgo](https://pkg.go.dev/cmd/cgo), [runtime](https://pkg.go.dev/runtime) and the independently active C core ownership references.
