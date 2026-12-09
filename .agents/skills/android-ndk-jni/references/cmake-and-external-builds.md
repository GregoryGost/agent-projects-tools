# CMake and external native builds

- Use actual AGP externalNativeBuild/CMake or ndk-build/external build pipeline. Specify selected NDK toolchain, ANDROID_ABI/ANDROID_PLATFORM and separate per-ABI build dirs when configuring outside AGP; AGP supplies its own target settings.

- Use public supported toolchain file and target-scoped flags, correct sysroot/compiler/target, existing CMake profiles. Do not override AGP-owned values or mix host and target caches. For external builds check compiler triple/API level, linker and packaging.

- Preserve per-target generated headers, symbols and dependency paths. CMake does not imply C++ or Go, and JNI does not require CMake.

- Verify actual compile/link commands, output ELF and final APK/AAB plus runtime per required ABI.

## Primary sources

- https://developer.android.com/ndk/guides/cmake
- https://developer.android.com/ndk/guides/other_build_systems
- https://developer.android.com/studio/projects/gradle-external-native-builds
