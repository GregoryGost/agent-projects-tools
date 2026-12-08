# C Core rules

Activate only via exact c_core.md Active Rules entry, c-core Active Stack Profiles entry, or enabled C Core Profile naming the exact rule/skill pair. Merely mentioning C or having tools installed does not activate materials.

## Required skills

- c-core

## Engineering constraints

- Resolve actual per-TU C edition/dialect, compiler/version, libc/SDK, target ABI and hosted/freestanding context. No automatic standard upgrade, assumed extension or optional library support.
- Establish live objects, ownership/borrow/transfer, alignment, effective type, aliasing and bounds before pointer formation/access. Check arithmetic, conversions, format/variadic and library preconditions; distinguish UB, unspecified and implementation-defined behavior.
- Validate size/capacity/offset units and string termination, including checked arithmetic before allocation/pointer arithmetic. Check allocation and I/O/error results; guarantee specified partial-init rollback and release owned resources with correct allocator/API. Preserve valid input/output ownership on failure.
- Preserve data structure invariants, invalidation, public API/ABI, callback/FFI and synchronization/lifetime contracts; data races are UB. No default wrappers, allocators, lock-free algorithms, new dependency or extra feature without verified need and authorization.
- Use existing project style, diagnostics and validation commands on final snapshot. No blanket suppressions, broad formatting, installs, upgrades or debugger attachment without authority. Required unavailable/stale/mismatched results NOT VERIFIED.
- Apply optional C overlays only when independently active and dependency-valid; no cpp-core dependency or automatic C++/Go/JNI activation. If the code-comment-quality pair is independently active, honor full documentation coverage.
- Use relevant c-core references and report concrete evidence, consequence, smallest correction and uncertainty; respect request-routing and resource/agent ownership gates.
