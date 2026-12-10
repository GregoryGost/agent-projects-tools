# C Concurrency rules

Activate only via exact c_concurrency.md Active Rules entry, c-concurrency Active Stack Profiles entry, or enabled C Concurrency Profile naming the exact rule/skill pair. Merely mentioning C or having tools installed does not activate materials.

## Required skills

- c-concurrency
- c-core

Required rule: .agents/rules/c_core.md (must be independently active).

## Engineering constraints

- Use actual selected thread/atomic APIs and platform version; ISO C, POSIX and Win32 are not interchangeable.
- Establish shared-object lifetime, synchronization and happens-before for conflicting accesses; volatile is not thread synchronization. Use lock ordering, predicate loops, verified wakeup and cleanup; no arbitrary sleeps as synchronization.
- Use legal atomic operations/orders, correct CAS expected and failure semantics, and explicit proof of publication/reclamation. Prefer mutex or simple seq_cst where appropriate; weaker ordering and lock-free algorithms require evidence and need.
- Define worker/context owner, partial startup failure, cooperative stop, join/detach, callback drain and release. A timeout is not proof of stopped execution. Never destroy live synchronization state or stop borrowed resources.
- Verify relevant interleavings and actual selected project checks; use c-testing only when independently active. Clean stress/TSan results do not prove absence of races. Report missing required checks NOT VERIFIED.
