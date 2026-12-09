# CGO architecture and boundary contracts

Identify the direction (Go calling C, host calling Go, or both), process/loader owner, C translation units and external consumers, toolchain and supported target matrix. Inspect the actual generated and public headers, call sites, native dependency documentation and shutdown path. A transitive cgo dependency or CGO_ENABLED=1 alone is not evidence that the project owns an FFI boundary.

Keep the language boundary narrow where it helps the actual contract. Keep C-specific types internal to the binding package; expose ordinary Go APIs to Go callers. For native consumers use a deliberate C ABI; do not make a generated Go representation a stable cross-toolchain or cross-version protocol by accident. Prefer existing native wrappers over new layers when they already provide the contract.

For each affected entrypoint/callback, establish a small contract from source or consumer agreement:
- Caller, allowed state/thread, direction, blocking/reentrancy and synchronization.
- Data types, valid lengths/ranges, encoding, nullability, mutability, ownership and retained addresses.
- Return/status/error semantics, success/failure transfer point, callback registration and drain, cancellation/timeout behavior.
- ABI/version/target and evidence from real consumers; what remains unresolved.

A wrapper is not necessarily a separate package, service, state machine or versioned ABI. Add only what the task and actual contract need. If the requirements include true native unload or crash isolation, compare a separate process with in-process integration; do not implement a process boundary without authorization.

**Bad:** add a generic handle registry, worker pool and C ABI version handshake just because cgo is present.
**Good:** preserve existing synchronous copy-in/copy-out calls when sufficient; introduce a retained handle only for an actual retained callback context.

Verify the full call graph, including implicit callbacks and destructors, and test the changed real boundary. See [cmd/cgo](https://pkg.go.dev/cmd/cgo) and [build modes](https://pkg.go.dev/cmd/go#hdr-Build_modes).
