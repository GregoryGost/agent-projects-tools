# Cross compilation and portability matrix

- Distinguish build machine, host and target using the selected build system's terminology, actual compiler target/sysroot/SDK, ABI, architecture, endianness, libc and runtime features. Host probes do not prove target capability.
- Inspect project toolchain/cross files, feature-test and pkg-config/sysroot paths; prevent accidental host includes/libraries in target output. Check supported C dialect, atomics/thread linkage, compiler builtins and library ABI separately.
- Compile/link probes cannot prove runtime behavior; target execution needs authorized device/emulator/runner and representative configuration. Do not run unknown foreign binaries on host or claim an unexecuted target passed.
- Preserve target architecture, ABI, debug symbols, exported API and deployment constraints. No toolchain install, SDK download, emulator creation or deployment without request scope.
- Record each matrix configuration separately (compile/link/test/diagnostics), report unavailable target/runtime NOT VERIFIED when required.
