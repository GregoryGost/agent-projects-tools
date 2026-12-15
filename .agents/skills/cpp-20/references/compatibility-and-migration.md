# C++17 and C++20 at the same boundary

## Map the consumers first

| Situation | Evidence to collect |
| --- | --- |
| C++17-only target beside a C++20 library | Verify its own effective dialect and all included interfaces. Keep any authorized edits compatible with its C++17 minimum. |
| C++20 implementation with C++17 clients | Check public headers, generated declarations, template definitions, default arguments and inline functions in a real C++17 client. Link against the C++20 library using the supported ABI. |
| C++20-only public contract | Verify the actual C++20 consumer and its runtime. Do not invent a C++17 fallback requirement. |
| Same header used under multiple modes | Compare preprocessed definitions, lookup, overload selection, layout, type identity and instantiations across translation units forming a program. |

A private implementation may build a `std::span` over an existing validated pointer and count. Exposing `std::span` unconditionally in the shared declaration would require C++20 from callers. Even an unused template can fail when a C++17 parser encounters `requires`. A discarded `if constexpr` branch still has to parse.

Treat conditional declarations and definitions separately. A guarded additional overload can alter lookup. Different bodies of the same inline function or different definitions of a class across translation units can violate the ODR without a diagnostic. Check the actual tokens and bindings. Preserve the existing exported ABI, allocator ownership, exception boundaries and host/plugin contract.

## Examine behavioral changes during an authorized migration

- A UTF-8 literal such as `u8"ok"` has `const char` elements in C++17 and `const char8_t` elements in C++20. Trace overloads, pointer types, encoding and API expectations. A later defect fix for certain array initializations does not restore implicit pointer conversion to `const char*`.
- Look for identifiers that became keywords, including `concept` and `requires`. Revisit aggregates with user-declared constructors and initializers that relied on extensions.
- Check rewritten comparisons and reversed candidates with both operand orders. Rerun boundary cases for equality and ordering.
- Identify removed facilities, for example `std::result_of`. Check the exact replacement semantics and vendor compatibility switches before changing shared code.
- Review affected atomic protocols if they depend on release sequences. C++20 changed which following operations can extend a release sequence. A later plain relaxed store by the same thread no longer extends it.

For each changed interface, distinguish source compatibility, binary compatibility and observable behavior. Keep the affected checks separate. Passing a link does not establish a consistent ODR or ABI. Report the first failing consumer and the smallest remedy that preserves its contract.
