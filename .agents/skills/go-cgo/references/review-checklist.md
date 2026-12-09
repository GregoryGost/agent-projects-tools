# CGO critical review checklist

Apply only relevant entries to the affected boundary. Mark each applicable item verified with evidence, failed with exact path/contract, or NOT VERIFIED; distinguish a truly inapplicable item from a missing test. Do not treat checklist completion as a substitute for evidence.

- [ ] Effective Go and C toolchain/dialect/SDK, CGO, tags, native dependencies, build mode, loader and target consumers established.
- [ ] Public ABI, widths, layout/alignment, lengths, error/output/encoding contracts and actual generated header/consumer agree.
- [ ] Every cross-language pointer's allocation origin, accessible region, nested pointers, retention and lifetime are legal for the actual Go version; no uintptr evasion.
- [ ] Pinner alive through native access, balanced pins; no C retention of Go descriptors; no premature Unpin or invalid Go-pointer writes.
- [ ] Allocator/release pair, ownership and partial-success transfer/rollback explicit; no native free of Go allocation or stale borrowed memory.
- [ ] Handle context and registration lifecycle clear; all token copies/users removed before Delete.
- [ ] Foreign thread, callback reentrancy, synchronization, signal and TLS contracts respected; no unsupported unwinding.
- [ ] Native cancellation and drain truly complete before releasing resources; timeout is not proof of stop; bounds justified.
- [ ] FD/OS handle borrow/duplicate/transfer correct; no stale number, double close, uncoordinated flags or unsupported close-as-cancel.
- [ ] Go runtime remains resident; logical Stop is not unload/reinit; no unsupported loader behavior.
- [ ] Optimization annotations, zero-copy and batching justified by proof and measurements if changed.
- [ ] Project-selected pointer checks, real native caller, required target builds/runs, failure/concurrency and sanitizer/leak checks have exact evidence and gaps.
- [ ] No unauthorized dependency, compiler/SDK install, profile change, instrumentation, unrelated redesign or persistent task resource.

Classify findings CORRECTNESS / SECURITY / COMPATIBILITY / DESIGN / STYLE. Include actual path/line or ABI symbol, violated contract, failing sequence and minimal correction, applicable source/version and verification. Try to disprove findings with real callers and native docs; don't mandate a new wrapper or test tool for every CGO task.
