# C++20 sources and applicability

Establish the project's supported modes and actual implementation first. Use the applicable language and library wording for guarantees, the vendor's release documentation for availability, and guidelines for review questions. A live draft may include later standards.

## Standard and changes since C++17

- [ISO/IEC 14882:2020](https://www.iso.org/standard/79358.html) identifies the published edition.
- [WG21 editor's report N4859](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2020/n4859.html) explains the relationship between the C++20 DIS and [N4861](https://github.com/cplusplus/draft/releases/tag/n4861). Use the [searchable draft rendering](https://timsong-cpp.github.io/cppwp/n4861/) for navigation. Check subsequent corrections separately.
- [WG21 P2131R0](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2020/p2131r0.html) surveys changes. [Annex C, differences from C++17](https://timsong-cpp.github.io/cppwp/n4861/diff.cpp17) helps locate source incompatibilities.

## Focused reading

| Area | Draft clauses and related material |
| --- | --- |
| Constraints and constant evaluation | [Requirements](https://timsong-cpp.github.io/cppwp/n4861/expr.prim.req), [subsumption](https://timsong-cpp.github.io/cppwp/n4861/temp.constr.order), [constant expressions](https://timsong-cpp.github.io/cppwp/n4861/expr.const), [constinit](https://timsong-cpp.github.io/cppwp/n4861/dcl.constinit) |
| Ranges and span | [Borrowed ranges](https://timsong-cpp.github.io/cppwp/n4861/range.range), [dangling results](https://timsong-cpp.github.io/cppwp/n4861/range.dangling), [span constructors](https://timsong-cpp.github.io/cppwp/n4861/span.cons), [P2415R2 on views](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2021/p2415r2.html) |
| Coroutines | [Function body](https://timsong-cpp.github.io/cppwp/n4861/dcl.fct.def.coroutine), [await expressions](https://timsong-cpp.github.io/cppwp/n4861/expr.await), [handle preconditions](https://timsong-cpp.github.io/cppwp/n4861/coroutine.handle.resumption) |
| Cancellation and synchronization | [Stop states](https://timsong-cpp.github.io/cppwp/n4861/thread.stoptoken), [callbacks](https://timsong-cpp.github.io/cppwp/n4861/stopcallback), [jthread](https://timsong-cpp.github.io/cppwp/n4861/thread.jthread.class), [memory model](https://timsong-cpp.github.io/cppwp/n4861/intro.races), [atomic waits](https://timsong-cpp.github.io/cppwp/n4861/atomics.wait), [atomic references](https://timsong-cpp.github.io/cppwp/n4861/atomics.ref.generic) |
| Comparisons and library behavior | [Default comparisons](https://timsong-cpp.github.io/cppwp/n4861/class.compare.default), [P2468R2 on equality](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2022/p2468r2.html), [P2513R4 on char8_t](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2022/p2513r4.html), [P2216R3 on formatting](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2021/p2216r3.html), [bit_cast](https://timsong-cpp.github.io/cppwp/n4861/bit.cast), [time zones](https://timsong-cpp.github.io/cppwp/n4861/time.zone.db) |
| Modules | [Units](https://timsong-cpp.github.io/cppwp/n4861/module.unit), [imports](https://timsong-cpp.github.io/cppwp/n4861/module.import), [reachability](https://timsong-cpp.github.io/cppwp/n4861/module.reach) |

## Implementation and practice

- [GCC language status](https://gcc.gnu.org/projects/cxx-status.html) and [libstdc++ status](https://gcc.gnu.org/onlinedocs/libstdc++/manual/status.html).
- [Clang language status](https://clang.llvm.org/cxx_status.html) and [libc++ C++20 status](https://libcxx.llvm.org/Status/Cxx20.html).
- [MSVC language and library conformance](https://learn.microsoft.com/en-us/cpp/overview/visual-cpp-language-conformance) and [MSVC language version reporting](https://learn.microsoft.com/en-us/cpp/build/reference/zc-cplusplus).
- [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), especially CP.51–CP.53 for coroutine review. These are engineering recommendations.
- For CMake targets consult the matching version's [compile features](https://cmake.org/cmake/help/latest/manual/cmake-compile-features.7.html) and [module support](https://cmake.org/cmake/help/latest/manual/cmake-cxxmodules.7.html). The latest manual may describe capabilities absent from the project's version.
