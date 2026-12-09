# Opaque handles and callback context

runtime/cgo.Handle (Go 1.17+) preserves a Go value while native code holds an integer token; it does not pin memory or synchronize access to the value. Pass through a compatible uintptr_t ABI, with zero reserved as invalid when appropriate. NewHandle creates an owned resource; Value and Delete panic on invalid handles. Delete exactly once after native registration has been removed, token copies discarded and all in-flight/queued users drained. If registration fails, establish whether a callback/token could already have escaped before cleanup. Validate external token provenance when the API permits untrusted callers; a raw handle is not an authorization credential.

For a void* user-data API do not cast an integer handle to unsafe.Pointer. For a strictly synchronous callback a pointer to a Go handle variable can be valid if its region satisfies pointer rules and no copy is retained. For retained contexts use C-owned storage holding the integer token, or an explicitly pinned suitable Go object with a live Pinner. Free that storage only after the actual unregister/drain barrier. C function pointer signatures must match exactly; use a typed C trampoline rather than calling a C function pointer directly from Go.

**Bad:** defer h.Delete() in register() when native code retains the token; remove the registration but leave a callback queued; recover an invalid token and continue with stale state.
**Good:** have a single owner of the registration, store a valid token while active, close callback admission and wait for the real native quiescence guarantee before invalidating it. A native API without a drain guarantee requires an explicit lifetime strategy, not an assumed sleep or forced free.

Exercise failed registration, simultaneous callbacks, unregister racing with callbacks, repeated stop if supported and stale/invalid input according to the public API. Sources: [Handle](https://pkg.go.dev/runtime/cgo#Handle), [cgo](https://pkg.go.dev/cmd/cgo), [Go 1.17](https://go.dev/doc/go1.17).

## Registration lifetime example (contract sketch, not a complete API)

For a native API that promises synchronous register failure with no retained context, and unregister that guarantees no future callback and joins all running callbacks:

1. Go creates h := cgo.NewHandle(state); C receives C.uintptr_t(h), not a pointer to state.
2. On register success the registration owner retains h. On the specified no-retention failure it deletes h immediately.
3. The exported Go callback resolves cgo.Handle(token).Value() under the state's actual synchronization; it does not delete the registration token.
4. During stop, native unregister/drain discards all token copies and finishes all callback uses; only after success does the owner call h.Delete().
5. If unregister can fail or return before callbacks finish, keep h and any native user-data box alive until a different documented completion barrier; report stop as incomplete.

If user-data must be void*, allocate a C-owned box containing uintptr_t, not an integer disguised as a pointer. If the registration API can invoke callbacks before returning, make state valid before the register call.
