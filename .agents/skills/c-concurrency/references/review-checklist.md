# Concurrency review checklist

- [ ] Confirm c-core dependency closure, actual target and active thread/atomic API version.
- [ ] Map shared objects, readers/writers, ownership, lifetime, synchronization and initialization/publication/reclamation.
- [ ] Check all conflicting accesses, lock ordering, predicates, wait loops, callback reentrancy and error paths.
- [ ] Check atomic types/alignment, legal operation-specific orders, CAS expected value/failure and actual reads-from/happens-before edges. Justify weaker orders.
- [ ] Check queue topology, invariants, ABA/reclamation where relevant, cancellation, join/detach and partial startup/shutdown.
- [ ] Compare smallest correct synchronization design before proposing complex lock-free solutions. Require evidence for progress/performance claims.
- [ ] Run authorized project gates on final configuration and controlled concurrency checks where applicable. Required missing checks NOT VERIFIED; clean stress/TSan does not prove correctness.
- [ ] Report concrete path/interleaving, contract, consequence, smallest correction and uncertainty. Verify task-owned cleanup.
