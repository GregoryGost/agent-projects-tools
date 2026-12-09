# NDK toolchains and native API levels

- Use selected Android NDK Clang/sysroot and Bionic public APIs, not host glibc or desktop Linux assumptions. Verify actual NDK release, compiler target triple, API level, ABI, libc++ if used and linker settings.

- Native compile API controls symbol availability; match supported minSdk/native API and check conditional APIs/weak or dynamic symbol lookup only as documented. A Java SDK_INT guard does not prevent loader failures for unconditionally linked unavailable symbols.

- Inspect actual commands and linked undefined symbols/DT_NEEDED. Keep host and target artifacts separate; avoid copying host binaries or private platform libraries.

- Build and load on required oldest/newest supported APIs and ABIs; report missing device coverage.

## Primary sources

- https://developer.android.com/ndk/guides/stable_apis
- https://developer.android.com/ndk/guides/other_build_systems
- https://developer.android.com/ndk/guides/sdk-versions
