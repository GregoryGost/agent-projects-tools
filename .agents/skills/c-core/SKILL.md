---
name: c-core
description: "Use for ISO C language correctness, pointers, ownership, memory, UB, buffers, data structures, API/ABI, portability and compiler/IDE diagnostics."
---

# C Core — version-aware C engineering

## Activation

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/config. Use c_core.md only when independently active. File presence or mentioning C is not activation; this skill does not activate rules or other overlays. Respect request routing and declared dependency validation.
## Workflow

1. Establish effective dialect, compiler/libc, target, hosted/freestanding context, ABI and per-TU build settings. Read affected headers, implementations, callers, tests and actual build/CI.
2. Trace object lifetime, bounds, alignment, effective type, aliasing, integer conversions and arithmetic before evaluating expressions; check library preconditions, resource owners, cleanup and concurrent access.
3. Preserve actual API/ABI, error and output contracts, data structure invariants, and smallest adequate design. Compare alternatives without inventing features, wrappers or dependencies.
4. Load focused references below; verify disputed/version-specific claims using applicable ISO/WG14 and version-matched vendor documents. No automatic C23 upgrade or GNU/platform assumption.
5. Run authorized project-selected compiler/IDE/static analysis and acceptance commands on final saved snapshot. Required unavailable, stale or mismatched checks are NOT VERIFIED. No automatic installation, upgrade, broad format, blanket suppression, debugger attachment or build migration.
6. Classify findings with file/line, actual failing path or violated contract, consequence, minimal correction and verification gap. Respect request routing, architecture/test ownership and resource cleanup.

Base correctness includes data races and thread safety even if c-concurrency is inactive; the overlay supplies deeper concurrency workflow. c-build, c-testing and c-style are optional and must be independently active. For mixed C/C++ or FFI coordinate only with independently active language materials; no C++ dependency. When the independent code-comment-quality pair is active, follow full documentation coverage for functions, fields, constants and local/loop variables, with verified ownership, units and API contracts.

## Reference routing

- references/standards-and-portability.md — standards and portability.
- references/type-system-and-object-model.md — type system and object model.
- references/pointers-and-aliasing.md — pointers and aliasing.
- references/memory-management.md — memory management.
- references/resource-ownership-and-lifecycle.md — resource ownership and lifecycle.
- references/undefined-behavior.md — undefined behavior.
- references/integers-and-checked-arithmetic.md — integers and checked arithmetic.
- references/floating-point.md — floating point.
- references/buffers-and-strings.md — buffers and strings.
- references/data-structures.md — data structures.
- references/preprocessor-and-headers.md — preprocessor and headers.
- references/standard-library-and-error-handling.md — standard library and error handling.
- references/architecture-and-api-design.md — architecture and api design.
- references/abi-and-ffi.md — abi and ffi.
- references/static-analysis-and-diagnostics.md — static analysis and diagnostics.
- references/runtime-debugging.md — runtime debugging.
- references/review-checklist.md — review checklist.
- references/official-sources.md — official sources.

Load only relevant references; use official-sources.md for version-sensitive or disputed contracts.

When independently active, go-cgo owns Go-specific FFI pointer/GC rules, callback/thread integration, FD ownership and Go runtime lifecycle. C core retains general C ABI, ownership and UB guidance; no Go dependency or activation for pure C.

When independently active, network-core owns network protocol and packet semantics, ipsec-strongswan/lwip-expert own their C integration contracts, and network-dataplane owns pipeline/forwarding. C core retains language lifetime, bounds, UB and API/ABI constraints; no network stack or C library is implied.
