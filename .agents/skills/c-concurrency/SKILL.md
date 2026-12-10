---
name: c-concurrency
description: "Use for C threads, synchronization, atomics, memory ordering, shared-state invariants and thread lifecycle/shutdown."
---

# C Concurrency — version-aware C engineering

## Activation

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/config. Use c_concurrency.md only when independently active. File presence or mentioning C is not activation; this skill does not activate rules or other overlays. Respect request routing and declared dependency validation.
## Required Dependencies

- c-core
- .agents/rules/c_core.md

## Workflow

1. Establish real ISO C/POSIX/Win32 or other selected thread/atomic API, compiler/libc/target and actual shared objects, owners, accesses and lifecycle.
2. Reconstruct happens-before, synchronization, atomic orders, protected invariants and publication/reclamation; distinguish thread safety, atomicity and object lifetime. Check lock ordering, wait predicates and cleanup.
3. Prefer smallest correct synchronization; do not weaken memory order or invent lock-free algorithms without a proof and measured need. Verify operation-specific semantics against selected edition.
4. Check startup failure, stop/wakeup, join/detach, callback lifetime and cleanup. Use project-authorized validation; coordinate with c-testing only if independently active. Report exact interleaving, contract, correction and limits.

## Reference routing

- references/memory-model.md — memory model.
- references/atomic-operations.md — atomic operations.
- references/memory-ordering.md — memory ordering.
- references/threads-and-synchronization.md — threads and synchronization.
- references/concurrent-data-structures.md — concurrent data structures.
- references/thread-lifecycle-and-shutdown.md — thread lifecycle and shutdown.
- references/posix-and-windows.md — posix and windows.
- references/review-checklist.md — review checklist.
- references/official-sources.md — official sources.

Load only relevant references; use official-sources.md for version-sensitive or disputed contracts.
