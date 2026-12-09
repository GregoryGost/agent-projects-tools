# Native build integration

- Read externalNativeBuild, NDK version, CMake/ndk-build settings, ABI filters, native target API, prefab or prebuilt SO inputs. Distinguish compile target, package filter and runtime device ABI.

- Use supported Android toolchain and per-ABI outputs; coordinate independently active C/C++/CMake/native skills. Do not package the same library through both external build and jniLibs unless documented by actual pipeline; resolve duplicates by provenance, not pickFirst blindly.

- Verify transitive native dependency closure, ELF machine/LOAD alignment and ZIP packaging for required ABIs and page-size matrix. 16-KB compatibility is not an AGP flag alone.

- Check actual final APKs generated from bundle, load symbols and runtime separately; no tool installation without authorization.

## Primary sources

- https://developer.android.com/studio/projects/gradle-external-native-builds
- https://developer.android.com/ndk/guides/cmake
- https://developer.android.com/guide/practices/page-sizes
