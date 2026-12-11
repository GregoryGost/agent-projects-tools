---
name: go-cgo
description: "Use for Go/C interop, pointer and allocator safety, native callbacks and threads, FD/handle ownership, C ABI, runtime lifecycle, cgo build and measured boundary performance."
---

# Go CGO — cross-language boundary engineering

Own Go/C boundary correctness and review, not general Go or ISO C engineering. Applicable to owned cgo interfaces, native consumers of Go libraries and relevant integration diagnostics; a transitive native dependency or enabled CGO is not activation.

## Required Dependencies

- go-core
- c-core
- .agents/rules/go_core.md
- .agents/rules/c_core.md

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/config. Use go_cgo.md only when independently active. Validate full material dependency closure before use; file presence does not activate materials.

## Required workflow

1. Establish actual Go language/toolchain, cgo and build mode, native compiler/dialect/SDK, target ABI/matrix, host/loader, library versions and real consumers.
2. Read affected Go/C declarations, implementations, callers, generated headers, registration/shutdown paths and tests. Identify each affected pointer/resource's origin, owner, transfer/borrow and failure contract, accessible region, concurrency and final use.
3. Prove retention/pin/handle validity, allocator pairing, callback/thread/reentrancy and native cancellation/drain semantics before implementing or reviewing. Check FD/OS handle ownership and runtime residence when relevant. Never assume a context timeout proves C stopped.
4. Load focused references. Verify version-specific and disputed contracts in primary sources matching the actual environment; distinguish public guarantees from runtime implementation. Keep the smallest design meeting the real API. No extra layers, state machine, IPC, dependency, tool installation or ABI/toolchain migration by default.
5. Apply the project's allowed checks to the saved affected snapshot. Verify the actual CGO boundary, native consumers/threads and required target matrix as relevant. Report unavailable required checks as NOT VERIFIED; a pure-Go fallback or cross-build is not runtime acceptance.
6. Classify review findings as CORRECTNESS, SECURITY, COMPATIBILITY, DESIGN or STYLE with exact path/ABI symbol, violated invariant, failing sequence, smallest correction, source/version and performed verification. Attempt to disprove each finding against the real callers.

## Reference routing

- references/architecture-and-boundaries.md
- references/pointer-passing-and-pinning.md
- references/memory-ownership.md
- references/buffers-and-zero-copy.md
- references/handles-and-callback-context.md
- references/callbacks-and-native-threads.md
- references/synchronization-and-reentrancy.md
- references/blocking-calls-and-cancellation.md
- references/file-descriptors-and-os-handles.md
- references/runtime-and-library-lifecycle.md
- references/signals-and-thread-local-state.md
- references/c-abi-and-type-mapping.md
- references/error-and-panic-boundaries.md
- references/build-linking-and-cross-compilation.md
- references/performance-engineering.md
- references/native-memory-and-resource-leaks.md
- references/testing-and-sanitizers.md
- references/review-checklist.md
- references/official-sources.md

Load only relevant references, official-sources.md for version-sensitive/disputed contracts and review-checklist.md for broad review. The binding-specific requirements remain applicable even when testing/build overlays are inactive.

## Optional coordination

When independently active, go-testing and c-testing own their language test engineering; c-concurrency owns deeper native synchronization; c-build and cmake-core own their build domains; cpp-core handles actual C++ implementation; go-security and go-observability own their selected project policies. None is a hard dependency here. Platform-specific JNI/Android/Windows guidance applies only to actual selected APIs; no platform or dependency is implied.

When independently active, android-ndk-jni owns JNI/ART references and attachment, Android NDK/ABI/ELF, page-size and Android FD semantics; android-vpn owns TUN and session policy. Keep Go pointer/allocator/runtime lifecycle guarantees here. Never infer Android, JNI or VPN activation from cgo alone.

When independently active, network-core and selected ipsec-strongswan/lwip-expert/wireguard-go/gvisor-netstack own their actual packet I/O and engine contracts; network-dataplane owns end-to-end processing. Go CGO retains pointer/allocator, callback/FD transfer and Go runtime guarantees. No networking stack or VPN activation is implied.
