# Mixed C and C++ targets

- Verify each source's actual language (extension or explicitly set LANGUAGE), C and C++ standards, toolchain and flags. Do not compile C as C++ merely to resolve a build error; preserve C-only targets and project-selected language set.
- Isolate C/C++ options using appropriate generator expressions/targets; cmake-core owns generator restrictions and effective command verification. Do not pass C++ warnings or RTTI/exception flags to C sources.
- Check C ABI declarations/extern "C", exported symbols, calling conventions, allocator boundaries and exception containment through cpp-core and independently active C materials where applicable.
- CMake selects linker language from target/source/dependency properties; inspect actual driver and required C++ runtime when linking C entrypoints against C++ objects/libraries. Override LINKER_LANGUAGE only for a documented need, never universally.
- Validate mixed target and consumer link on the actual matrix; successful C compile alone does not prove mixed-language ABI/runtime behavior.
Sources: [LANGUAGE](https://cmake.org/cmake/help/latest/prop_sf/LANGUAGE.html), [LINKER_LANGUAGE](https://cmake.org/cmake/help/latest/prop_tgt/LINKER_LANGUAGE.html), [generator expressions](https://cmake.org/cmake/help/latest/manual/cmake-generator-expressions.7.html).
