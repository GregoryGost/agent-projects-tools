# Prebuilt SOs and packaging

- Inventory every direct/transitive .so from local jniLibs, AARs, external builds, prefab and other packaging. Verify provenance/version, ABI, native API, dependencies including libc++ and page-size compatibility for each delivered artifact.

- Choose one packaging owner for each library; do not use pickFirst to hide incompatible copies. Preserve required SONAME and transitive dependencies; avoid duplicate C++ runtimes or inaccessible private platform libs.

- Inspect final APKs and bundle-generated splits, compression/extraction/alignment and release stripping. Keep symbols indexed to exact build IDs; debug artifact contents do not prove release delivery.

- Install/load actual target artifacts on supported runtime combinations, including 16 KB where required; report uncovered SO/ABI.

## Primary sources

- https://developer.android.com/studio/projects/gradle-external-native-builds
- https://developer.android.com/guide/practices/page-sizes
- https://developer.android.com/ndk/guides/cpp-support
- https://developer.android.com/tools/bundletool
