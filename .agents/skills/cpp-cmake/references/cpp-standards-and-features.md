# C++ dialect and compile features

- Determine actual target CXX_STANDARD/CXX_STANDARD_REQUIRED/CXX_EXTENSIONS, transitive cxx_std_* or individual features, compiler flags and supported standard library. CMAKE_CXX_STANDARD initializes target properties when created; it is not proof of effective per-target dialect.
- A public header using newer language features may require PUBLIC/INTERFACE compile features, even if implementation compiles privately. A feature requirement specifies a minimum, not an exact -std flag. CXX_STANDARD alone can decay; preserve selected required/extension settings.
- Verify compiler and library capabilities separately, especially C++20/23 features, stdlib ABI/runtime and implementation-defined options. Do not impose C++17 from cpp-core as a mandatory downgrade.
- Avoid globally setting flags or moving consumers to a new dialect without a verified requirement. Validate actual compile commands for targets and public-header consumers.

## C++20 implementation with C++17 consumers

This example separates the requirements of a C++20 implementation and its C++17 public interface on a supporting CMake/toolchain.

```cmake
target_compile_features(mylib PUBLIC cxx_std_17 PRIVATE cxx_std_20)
```

Use the existing target and project policy. Here the library needs at least C++20 and consumers inherit a minimum of C++17 from this declaration. Inspect the full transitive graph. A dependency, preset or compiler default can still raise a consumer's actual mode. Check a real C++17 translation unit, including template instantiation, and link it to the built library when binary compatibility matters.

An unguarded public `std::span` parameter breaks that C++17 promise. Keep such use private unless changing the interface is authorized. Where consumers already require C++20, express that minimum via `PUBLIC` on a compiled library or `INTERFACE` on a header-only target. Test installed/exported usage when supported. Check the actual library facility separately from the language mode.

Sources: [CXX_STANDARD](https://cmake.org/cmake/help/latest/prop_tgt/CXX_STANDARD.html), [CXX_STANDARD_REQUIRED](https://cmake.org/cmake/help/latest/prop_tgt/CXX_STANDARD_REQUIRED.html), [CXX_EXTENSIONS](https://cmake.org/cmake/help/latest/prop_tgt/CXX_EXTENSIONS.html), [compile features](https://cmake.org/cmake/help/latest/manual/cmake-compile-features.7.html).
