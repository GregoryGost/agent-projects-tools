# C ABI, shared libraries and foreign interfaces

- Identify real caller/callee targets, ABI, calling convention, data model, exported symbols, alignment, layout, packing, library/CRT and allocator. API compatibility is not binary compatibility; a C signature alone does not promise universal cross-compiler compatibility.
- Prefer documented ABI types, explicit sizes/versions only if the interface needs them, opaque handles where appropriate, and release functions in the owning allocator domain. Do not return stack storage or require callers to free an unknown heap.
- Preserve callbacks' prototype, context lifetime, calling thread, unregister/drain contract, error propagation and thread attachment when needed. Do not unwind C++ exceptions or foreign panic/error across unsupported C boundaries; adapt using existing boundary contract.
- For C++ consumers distinguish C/C++ translation units, guarded extern "C", header compatibility and C++ object ownership. Never assume C++ RAII, references, overloads or atomic layout are portable C equivalents.
- For cgo/JNI use their version-matched official contracts: cgo pointer retention/pinning and Go pointer restrictions, JNI local/global references, thread-specific JNIEnv and attach/detach rules, ownership of borrowed native buffers. Do not add a Go/JVM/Android dependency to a pure C target.
- Validate sizes/offsets and calling/linkage with supported toolchains and actual boundary tests when contract changes. Static asserts may encode established ABI invariants; do not invent one. Do not change exports, calling convention, packing or allocator across consumers silently.
- For ABI serialization separate external byte representation from in-memory struct layout; check length, encoding and endianness. Sources in official-sources.md.

For actual Go/C boundaries, coordinate with independently active go-cgo and its c-abi-and-type-mapping.md, pointer-passing-and-pinning.md and handles-and-callback-context.md references as relevant. General C ABI correctness does not replace the Go runtime's additional pointer/retention contracts. No implicit Go activation.
