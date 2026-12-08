# Undefined, unspecified and implementation-defined behavior

A successful compile, passing run, debug configuration, compiler extension or sanitizer report absence does not prove ISO-defined behavior.

| Category | Review obligation |
| --- | --- |
| Undefined | Identify violated language/library precondition and reachable path; compiler need not preserve intended behavior. |
| Implementation-defined | Establish documented implementation choice and supported target matrix. |
| Unspecified | Do not assume a particular permitted choice or evaluation order; no required documentation of the choice. |
| Constraint violation | Diagnose separately; a conforming implementation must issue at least one diagnostic if a preprocessing translation unit or translation unit violates a syntax rule or constraint; this is not a guarantee of one diagnostic per violation or for every UB. |

- Audit out-of-bounds formation/access, invalid/dangling pointers, lifetime/effective type/alignment, invalid free, reads of indeterminate values and invalid object representations.
- Audit signed overflow, invalid shifts, divide by zero and nonrepresentable signed division, incompatible format/variadic or function arguments, unsequenced conflicting accesses, library preconditions and data races.
- Distinguish unspecified argument evaluation order from unsequenced conflicting side effects. Do not rely on optimizer quirks or disable optimizations to hide an actual defect.
- Identify the actual edition's rule and relevant compiler/target evidence. C23 changes some contracts; avoid blanket claims about unions, casts, padding or all unsigned wrap.
- Correct the smallest violated invariant; retain legitimate low-level operations when their conditions are satisfied. Use independent tests and supported static/dynamic checks where authorized; report gaps.
- Sources: WG14 standard/drafts and corrections, CERT EXP/DCL/INT/ARR/MEM/CON, compiler documentation via official-sources.md.
