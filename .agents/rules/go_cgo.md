# Go CGO rules

Activate only through exact go_cgo.md Active Rules entry, go-cgo Active Stack Profiles entry or enabled Go CGO Profile naming the exact rule/skill pair. CGO_ENABLED=1, import "C", a dependency or mention alone does not activate materials.

## Required skills

- go-cgo
- go-core
- c-core

Required rules (independently active): .agents/rules/go_core.md and .agents/rules/c_core.md.

## Boundary invariants

- Establish actual toolchain, C dialect/compiler/SDK, CGO configuration, native dependencies, ABI, build mode, loader and consumers; consult go-cgo/references/ for affected contracts.
- Apply version-matched cgo pointer rules, including allocation origin, accessible region, nested pointers and retained addresses. No unpinned Go pointers retained across a call, retained Go descriptors or uintptr tricks; synchronous eligible Go arguments are implicitly pinned for the call; for retained Go addresses require explicit legal pinning and a live Pinner until C discards pointers and all access ends. KeepAlive is not pinning or synchronization.
- Establish allocator, borrow/transfer point, mutability, bounds and exactly-once release on all relevant paths; never free Go memory through C or mix incompatible allocators. Check sizes/overflow before type conversion. Zero-copy only with a valid lifetime and measured justification when selected.
- Use valid opaque handles/context storage; no integer-to-pointer coercion of cgo.Handle. Delete only after native copies and all in-flight/queued uses are gone. Verify callback registration, reentrancy, native thread/TLS and signal constraints, including failure/stop paths.
- Do not hold conflicting locks across reentrant calls or assume Go context cancellation interrupts C. Bound blocking operations where required and prove actual completion/drain before releasing memory, pins, handles, FDs or workers.
- Record FD/OS-handle borrowing, duplication or transfer and failure behavior; no double close, stale/reused number or unsupported close-as-cancel. Honor actual platform APIs, shared open-file state and deadlines.
- Do not unload or rely on reinitialization of an in-process Go runtime. Keep the library resident; stop owned components and verify quiescence. Do not exit the host to stop a library component or invent restart/IPC requirements.
- Preserve C ABI and actual consumers, use matching headers/calling conventions/types/layout, handle errno/status only according to actual native contract, contain unsupported foreign unwinding. Recover Go panic only according to defined boundary failure policy; fatal errors are not recoverable.
- Verify performance with representative measurements and exact build conditions. #cgo noescape/nocallback require version support, proof of full relevant native behavior and measured benefit; do not weaken safety checks for speed.
- Run authorized relevant checks on actual CGO-enabled paths; use version-compatible pointer checks and real Go-to-C integration tests for affected imports, and real native host/target tests for affected exported ABI, foreign-thread and host-lifetime contracts, and selected native diagnostics where applicable. Go race/vet/test alone are not proof of native safety. Do not disable cgocheck or suppress findings merely to pass. Report unavailable required checks as NOT VERIFIED.
- Follow project authorization, comment/diagnostic policy, dependency validation and owned-resource cleanup. Do not add a build system, platform, dependency, profiling endpoint or implementation layer beyond the requested scope.
