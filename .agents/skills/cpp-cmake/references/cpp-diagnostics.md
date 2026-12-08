# C++ diagnostic context

- Use cmake-core compilation-database and diagnostic workflows for real build/provider context. C++ checks must additionally match effective dialect, stdlib/runtime, compiler driver/frontend, template instantiations and macro/conditional header contexts.
- Use cpp-core's selected VS Code/clangd/clang-tidy diagnostic semantics. Header inference may pick another translation unit or language; verify public templates and consumers in relevant targets. Missing generated Qt moc/uic headers require correct generated-input evidence, not automatic source fixes.
- Do not claim C++-specific checks from a C-only invocation, another target/configuration or unsupported IDE interface. Inspect effective compiler/link lines and run approved checks on final saved snapshot; required mismatches are NOT VERIFIED.
- No generator switch, invented DB, blanket suppression, arbitrary check installation or changing editor settings to achieve a clean result.
Sources: [clangd compile commands](https://clangd.llvm.org/design/compile-commands), [clang-tidy](https://clang.llvm.org/extra/clang-tidy/), [VS Code CMake](https://code.visualstudio.com/docs/cpp/cmake-linux).
