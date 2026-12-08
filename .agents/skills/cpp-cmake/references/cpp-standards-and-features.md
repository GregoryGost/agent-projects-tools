# C++ dialect and compile features

- Determine actual target CXX_STANDARD/CXX_STANDARD_REQUIRED/CXX_EXTENSIONS, transitive cxx_std_* or individual features, compiler flags and supported standard library. CMAKE_CXX_STANDARD initializes target properties when created; it is not proof of effective per-target dialect.
- A public header using newer language features may require PUBLIC/INTERFACE compile features, even if implementation compiles privately. A feature requirement specifies a minimum, not an exact -std flag. CXX_STANDARD alone can decay; preserve selected required/extension settings.
- Verify compiler and library capabilities separately, especially C++20/23 features, stdlib ABI/runtime and implementation-defined options. Do not impose C++17 from cpp-core as a mandatory downgrade.
- Avoid globally setting flags or moving consumers to a new dialect without a verified requirement. Validate actual compile commands for targets and public-header consumers.
Sources: [CXX_STANDARD](https://cmake.org/cmake/help/latest/prop_tgt/CXX_STANDARD.html), [CXX_STANDARD_REQUIRED](https://cmake.org/cmake/help/latest/prop_tgt/CXX_STANDARD_REQUIRED.html), [CXX_EXTENSIONS](https://cmake.org/cmake/help/latest/prop_tgt/CXX_EXTENSIONS.html), [compile features](https://cmake.org/cmake/help/latest/manual/cmake-compile-features.7.html).
