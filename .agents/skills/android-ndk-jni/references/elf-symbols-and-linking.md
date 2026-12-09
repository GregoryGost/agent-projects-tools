# ELF symbols, visibility and linker

- Inspect ELF headers/program headers, dynamic section, undefined/exported symbols and build ID with target llvm-readelf/llvm-nm. Confirm exact library names, DT_NEEDED closure, runtime namespaces and public APIs for target API.

- Keep public ABI exports narrow using supported visibility/version scripts; explicit RegisterNatives may require only JNI_OnLoad as exported entrypoint, but actual native consumers/callbacks define required exports. Do not strip required symbols or hide loader errors with broad flags.

- Use selected compatible C++ runtime consistently if needed; avoid private system libraries and host ABI. Analyze relocation/availability issues separately from Java lookup/R8 errors.

- Preserve unstripped symbols for ndk-stack/LLDB and compare final packaged stripped ELF to expected ABI; runtime load and native calls required.

## Primary sources

- https://developer.android.com/ndk/guides/symbol-visibility
- https://developer.android.com/ndk/guides/stable_apis
- https://developer.android.com/ndk/guides/ndk-stack
- https://developer.android.com/ndk/guides/cpp-support
