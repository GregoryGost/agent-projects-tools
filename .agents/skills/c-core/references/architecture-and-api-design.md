# Architecture, API and module boundaries

- Read requirements, existing module ownership, public headers, call paths, build/ABI and tests. Preserve observable behavior and dependency direction; no mandatory layer, generic framework, health check, global registry or configuration knob without a verified requirement.
- Prefer explicit inputs, outputs, state and dependency lifetimes. Use context structs and opaque handles when they solve a real encapsulation/ABI problem; not every struct needs an opaque wrapper. Private helpers use narrow linkage.
- Define pointer nullability, readable/writable range and units, ownership/transfer, output initialization on success/failure, error conventions, callback context, reentrancy/thread policy and lifecycle where applicable.
- Keep state invariants and transition ownership clear. Validate at appropriate boundaries; do not add redundant internal validation or startup scans merely to hedge hypothetical failures. Compare smallest sufficient alternatives.
- Ensure init/start/stop/destroy ordering, rollback and compatible release functions where the API owns resources. Keep error and cleanup contracts consistent across modules and FFI.
- Preserve API/source/ABI distinctions, avoid public layout/symbol changes unless authorized, and test actual consumers when a boundary changes. See abi-and-ffi.md and resource-ownership-and-lifecycle.md.
- Use project comment-quality pair only when independently active; explain real behavior rather than generic labels. Review evidence, not design preference.
