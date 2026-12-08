# Evidence-based C review checklist

- [ ] Verify authorized scope, applicable active materials, actual C standard/dialect, compiler/libc, TU config, target ABI and callers.
- [ ] Trace requirements and observable API/error behavior; distinguish necessary safeguards from speculative feature additions.
- [ ] Establish object lifetime, nullability, alignment, effective type/aliasing, pointer bounds, ownership and every partial-failure cleanup.
- [ ] Check integer promotions/size arithmetic, buffers, string termination, library/format/variadic preconditions and reachable UB.
- [ ] Check data structure invariants, allocation/resize failure, invalidation, resource release and public layout/symbol compatibility.
- [ ] For shared state verify synchronization, lifetime, shutdown and platform contract; use c-concurrency only when independently active. Its absence does not waive data-race correctness.
- [ ] Check actual project-selected build/IDE/static/test gates and final stable snapshot. Use optional overlays only when active; mark required missing/stale/mismatched results NOT VERIFIED.
- [ ] If comment-quality pair is active, explain every affected authored declaration with truthful contracts, units and ownership as required.
- [ ] Classify CORRECTNESS, SECURITY, COMPATIBILITY/ABI, CONCURRENCY, RESOURCE, DESIGN, PERFORMANCE or STYLE. Give file/line, verified failing path/contract, consequence, smallest correction, validation and uncertainty; do not present stylistic preference as UB.
- [ ] Confirm owned temporary resources are released; report unresolved resources. No automatic broad fixes, unapproved installs, upgrades or new dependencies.
