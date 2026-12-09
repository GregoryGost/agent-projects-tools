# C++ modules

- Do not migrate existing headers to modules without a requirement. CMake C++20 module dependency scanning support starts in 3.28; compiler, generator, CMake version, scanner, standard/library support and module kind are separate constraints.
- Inspect supported CXX_MODULES file sets and CXX_SCAN_FOR_MODULES/CMP0155 as applicable. Module interface units require correct file-set/visibility and producer-consumer ordering; do not manually impose a brittle build sequence or share BMI across incompatible compiler/configuration contexts.
- Distinguish named modules from header units and import std; support/experimental gates vary by version/toolchain. Verify exact version manual limitations (including install/export and generator constraints) before proposing a solution.
- Verify clean and incremental build, changed module interfaces, relevant consumers and required configurations. A successful compile of an ordinary .cpp does not prove module scanning works. Report unsupported matrix entries without raising project minimums silently.
Source: [CMake C++ modules](https://cmake.org/cmake/help/latest/manual/cmake-cxxmodules.7.html), [CXX_SCAN_FOR_MODULES](https://cmake.org/cmake/help/latest/prop_tgt/CXX_SCAN_FOR_MODULES.html).
